#!/usr/bin/env python3
"""Build the static website from the content in this repo.

Reads the content sources and writes a self-contained static site to _site/
(or the folder given as the first argument). Every link is relative, so the
output works on GitHub Pages under a project path, on any static host, or
opened from disk.

    python3 site/build.py            # writes _site/
    python3 -m http.server -d _site  # preview at http://localhost:8000

Sources (see "Content sources" in the top-level README):
  buildings-pages/<number>-<slug>/description.md and on-site.md   prose for each building
  buildings-pages/shared/*.md       passages used by several buildings, pulled in with {{include: name}}
  essays/*.md                       context essays, attached to buildings by the essays column of buildings.csv
  artwork-pages/*.md                prose for each artwork
  buildings.csv, artworks.csv       tabular data (names, dates, architects, artists, positions)
  sources.csv                       every cited source, cited as [^id] in all prose
  footprints-osm.geojson            building outlines
  the photo library                 see load_library
Nothing in the repo is written; only the output folder.
"""
from __future__ import annotations

import html
import json
import os
import math
import re
import shutil
import sys
import urllib.parse
import urllib.request
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE_SRC = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "_site"

CONFIG = json.loads((SITE_SRC / "config.json").read_text())
# UPLOAD_ENDPOINT=http://localhost:8787 python3 site/build.py points a local build at a local backend
# without touching config.json.
if os.environ.get("UPLOAD_ENDPOINT"):
    CONFIG["upload_endpoint"] = os.environ["UPLOAD_ENDPOINT"]
SITE_NAME = CONFIG.get("site_name", "Brutal Bentley")
PHOTO_SNAPSHOT = ROOT / "photos" / "library.json"
HIGH_QUALITY = 4  # visitor photos rated 4 or 5 are shown (HIGH_QUALITY in backend/src/claude.ts)

# Duotone pairs (shadow, highlight) chosen by the period essay a page carries.
TINTS = {
    "wait": ("#2b1d12", "#e9d6b4"),          # sepia
    "late20": ("#3a120c", "#efc9b4"),        # brick
    "contemporary": ("#0f2230", "#cfe0e6"),  # steel blue
    "exchange": ("#1c1c28", "#d9d6ea"),      # slate violet
    "residences": ("#16261a", "#d5e3c8"),    # eucalyptus
    "techpark": ("#101c22", "#cfe3df"),      # teal
    "services": ("#222222", "#e2ded6"),      # graphite
    "sport": ("#2a1a06", "#f1dca0"),         # ochre
    "art": ("#2a0f1e", "#f0cfd9"),           # rose, for artworks
    "garden": ("#14240f", "#dbe8c2"),        # leaf, for gardens
    "country": ("#2e1209", "#ecc8a8"),       # red ochre, for the Whadjuk Nyungar Boodja essay
}
# Stamp ink for each tint: the colours of a desk stamp pad, not the photo tints.
INKS = {
    "wait": "#a8361c", "late20": "#9c1f2e", "contemporary": "#1f4d93", "exchange": "#4a3a96",
    "residences": "#2c6a42", "techpark": "#11676b", "services": "#2b2b2b", "sport": "#b0591a",
    "art": "#b0204e", "garden": "#3b7a2a", "country": "#8a2f12",
}
TOUR_TOTAL = 0  # set in main(): every building and artwork

ESSAY_KEYS = {
    "The WAIT campus and the Brutalist tradition": "wait",
    "After Brutalism": "late20",
    "Sustainability, transparency": "contemporary",
    "Exchange and the campus": "exchange",
    "Living on campus": "residences",
    "Technology Park Bentley": "techpark",
    "The working campus": "services",
    "Sport and recreation": "sport",
    "Whadjuk Nyungar Boodja": "country",
}

# Changes whenever a static file changes, so browsers fetch the new CSS and JS after a deploy.
import csv
import hashlib
ASSET_V = hashlib.sha1(b"".join(f.read_bytes() for f in sorted((SITE_SRC / "static").iterdir()) if f.is_file())).hexdigest()[:8]
DATA_V = hashlib.sha1(b"".join((ROOT / f).read_bytes() for f in
                               ("buildings.csv", "artworks.csv", "sources.csv", "footprints-osm.geojson"))
                      + ASSET_V.encode()).hexdigest()[:8]

MD_EXT = ["tables", "footnotes", "sane_lists", "attr_list"]


def md(text: str) -> str:
    return markdown.markdown(text, extensions=MD_EXT, output_format="html5")


def md_inline(text: str) -> str:
    out = md(text).strip()
    if out.startswith("<p>") and out.endswith("</p>") and out.count("<p>") == 1:
        out = out[3:-4]
    return out


def esc(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


def json_script(ident: str, data) -> str:
    """Data for the page's scripts, as an inert JSON block (no inline JavaScript, so the CSP can forbid it).
    <, > and & are escaped so no value can close the <script> element."""
    text = json.dumps(data, separators=(",", ":"), ensure_ascii=False)
    text = text.replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    return f'<script type="application/json" id="{ident}">{text}</script>'


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def split_sections(text: str, level: str = "## "):
    """Return (preamble, [(heading, body), ...]) split on headings of one level."""
    parts = re.split(rf"^{re.escape(level)}(.+)$", text, flags=re.M)
    pre = parts[0]
    secs = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return pre, secs


def words(text: str) -> int:
    text = re.sub(r"!\[.*?\]\(.*?\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[(\d+|bg)(, ?(\d+|bg))*\]|\[\^[^\]]+\]", " ", text)
    return len(re.findall(r"[A-Za-z0-9']+", text))


def commons_width(url: str, width: int) -> str:
    if "Special:FilePath" in url:
        return re.sub(r"\?width=\d+", "", url) + f"?width={width}"
    return url


# ----------------------------------------------------------------- geometry

def ring_centroid(ring):
    # Work relative to the first vertex: raw lon/lat products lose precision on small rings.
    x0, y0 = ring[0]
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        x1, y1, x2, y2 = x1 - x0, y1 - y0, x2 - x0, y2 - y0
        f = x1 * y2 - x2 * y1
        a += f
        cx += (x1 + x2) * f
        cy += (y1 + y2) * f
    if abs(a) < 1e-15:
        xs, ys = zip(*ring)
        return sum(xs) / len(xs), sum(ys) / len(ys), 0.0
    return x0 + cx / (3 * a), y0 + cy / (3 * a), abs(a) / 2


def metres(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(math.sqrt(h))


def outer_rings(geom):
    if geom["type"] == "Polygon":
        return [geom["coordinates"][0]]
    if geom["type"] == "MultiPolygon":
        return [p[0] for p in geom["coordinates"]]
    return []


# --------------------------------------------------------------- templates

def admin_link() -> str:
    """A small pi in the footer's bottom right corner, linking to the photo backend's admin page
    (closed by Cloudflare Access on the live backend). Left out while there is no backend."""
    endpoint = CONFIG.get("upload_endpoint")
    if not endpoint:
        return ""
    return (f'<a class="pi-admin" href="{esc(endpoint.rstrip("/"))}/admin" rel="nofollow" '
            'title="Photo admin" aria-label="Photo admin">&pi;</a>')


def page(title: str, body: str, depth: int, *, desc: str = "", extra_head: str = "",
         scripts: list[str] | None = None, body_class: str = "", style: str = "") -> str:
    up = "../" * depth
    nav = (
        f'<header class="site-head"><a class="brand" href="{up}index.html">{esc(SITE_NAME)}</a>'
        f'<nav><a href="{up}map/index.html">Map</a><a href="{up}buildings/index.html">Buildings</a>'
        f'<a href="{up}artworks/index.html">Artworks</a><a href="{up}tour/index.html">Tour<span class="nav-count" data-tour-count hidden></span></a>'
        f'<a href="{up}about/index.html">About</a></nav></header>'
        # Phones: a thumb-height tab bar instead of the top links.
        f'<nav class="tabbar" aria-label="Main"><a href="{up}map/index.html#locate"><span class="ic" aria-hidden="true">&#9673;</span>Near me</a>'
        f'<a href="{up}map/index.html"><span class="ic" aria-hidden="true">&#9638;</span>Map</a>'
        f'<a href="{up}buildings/index.html"><span class="ic" aria-hidden="true">&#9635;</span>Buildings</a>'
        f'<a href="{up}artworks/index.html"><span class="ic" aria-hidden="true">&#9679;</span>Artworks</a>'
        f'<a href="{up}tour/index.html"><span class="ic" aria-hidden="true">&#10026;</span>Tour<span class="nav-count" data-tour-count hidden></span></a></nav>'
    )
    foot = (
        '<footer class="site-foot"><div class="foot-big" aria-hidden="true">Bentley</div>'
        '<p>An architectural guide to the buildings and public art of Curtin University\'s Bentley campus. '
        'Bentley campus stands on the lands of the Whadjuk Nyungar people. '
        'We pay our respects to Elders past and present as Custodians and Owners of these lands. '
        'Brutal Bentley is an independent project, not published by Curtin University. '
        'Map data &copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a> (ODbL). '
        f'Photographs are credited where they appear. <a href="{up}about/index.html">Sources and credits</a>.</p>'
        f'{admin_link()}</footer>'
    )
    js = "".join(f'<script src="{up}assets/{s}?v={ASSET_V}"></script>' for s in (scripts or []) + ["tour.js"])
    cfg = json_script("site-config", {"root": up, "uploadEndpoint": CONFIG.get("upload_endpoint"),
                                      "turnstileSitekey": CONFIG.get("turnstile_sitekey"), "v": DATA_V})
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#f5f3ee">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="stylesheet" href="{up}assets/style.css?v={ASSET_V}">
{extra_head}
{cfg}
<script src="{up}assets/site.js?v={ASSET_V}"></script>
</head>
<body class="{body_class}" style="{style}">
{nav}
<main>
{body}
</main>
{foot}
{js}
</body>
</html>
"""


LEAFLET_HEAD = (
    '<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" '
    'integrity="sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=" crossorigin="">'
    '<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js" '
    'integrity="sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=" crossorigin=""></script>'
)


# ------------------------------------------------------------ security headers

def write_headers():
    """_headers for Cloudflare Pages (developers.cloudflare.com/pages/configuration/headers/): a Content
    Security Policy and the usual hardening headers on every page. The pages run no inline JavaScript
    (page data sits in <script type="application/json"> blocks), so scripts come only from this site,
    Leaflet's pinned copy on unpkg and Cloudflare Turnstile. Inline styles stay allowed: the pages use
    style attributes for their colour tints, and Leaflet positions the map with them."""
    endpoint = CONFIG.get("upload_endpoint")
    api = ""
    if endpoint:
        u = urllib.parse.urlsplit(endpoint)
        api = f" {u.scheme}://{u.netloc}"
    csp = "; ".join([
        "default-src 'self'",
        "script-src 'self' https://unpkg.com https://challenges.cloudflare.com",
        "style-src 'self' 'unsafe-inline' https://unpkg.com",
        f"img-src 'self' data: blob: https:{api}",
        "font-src 'self'",
        f"connect-src 'self'{api}",
        "media-src 'self' blob:",
        "frame-src https://challenges.cloudflare.com",
        "worker-src 'self' blob:",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    ] + (["upgrade-insecure-requests"] if not (endpoint or "").startswith("http://") else []))
    rules = [
        "/*",
        f"  Content-Security-Policy: {csp}",
        "  X-Content-Type-Options: nosniff",
        "  X-Frame-Options: DENY",
        "  Referrer-Policy: strict-origin-when-cross-origin",
        "  Permissions-Policy: camera=(self), geolocation=(self), microphone=(), payment=(), usb=()",
        "  Cross-Origin-Opener-Policy: same-origin",
        # Keep preview deployments (<hash>.<project>.pages.dev) out of search results; Cloudflare's example.
        # The production <project>.pages.dev address stays indexable while it is the site's only address.
        "https://:version.:project.pages.dev/*",
        "  X-Robots-Tag: noindex",
    ]
    (OUT / "_headers").write_text("\n".join(rules) + "\n")


# ------------------------------------------------------------ photo library

def load_library():
    """Read the photo library: every published photo, curated and visitor, in one list.

    The library lives in the photo backend's database (backend/schema.sql). The build reads it from,
    in order: the PHOTO_LIBRARY env var (a URL, a library .json file, or a backup directory made by
    scripts/photos_backup.py); else <upload_endpoint>/library.json from the live backend; else, or
    if the backend cannot be reached, the snapshot photos/library.json committed in the repo.
    Returns {(kind, subject): {"curated": [...], "visitors": [...]}}.
    """
    endpoint = CONFIG.get("upload_endpoint")
    explicit = os.environ.get("PHOTO_LIBRARY")
    sources = [explicit] if explicit else ([endpoint.rstrip("/") + "/library.json"] if endpoint else []) + [str(PHOTO_SNAPSHOT)]
    for src in sources:
        try:
            if re.match(r"https?://", src):
                req = urllib.request.Request(src, headers={"User-Agent": "BrutalBentleySiteBuild/1.0"})
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.load(resp)
            else:
                path = Path(src).expanduser()
                data = json.loads((path / "index.json" if path.is_dir() else path).read_text())
            if data.get("format") not in ("brutal-bentley-photo-library", "bentley-built-photo-library"):
                raise ValueError("not a photo library file")
        except Exception as e:
            print(f"warning: photo library not read from {src}: {e}", file=sys.stderr)
            if explicit:
                sys.exit("error: PHOTO_LIBRARY could not be read")
            continue
        lib: dict = {}
        n = 0
        for ph in data.get("photos", []):
            if ph.get("bucket", "approved") != "approved":
                continue
            if ph.get("origin") == "visitor":
                if not ph.get("url") and endpoint:
                    ph["url"] = endpoint.rstrip("/") + "/img/" + ph["id"]
                if not ph.get("url"):
                    continue  # no backend to serve it from
            ph.setdefault("url", ph.get("image_url"))
            if not ph.get("url"):
                continue
            slot = lib.setdefault((ph["kind"], str(ph["subject"])), {"curated": [], "visitors": []})
            slot["curated" if ph.get("origin") == "curated" else "visitors"].append(ph)
            n += 1
        for slot in lib.values():
            slot["curated"].sort(key=lambda x: (x.get("position") if x.get("position") is not None else 999999, x["id"]))
            slot["visitors"].sort(key=lambda x: (-(x.get("quality") or 0), x.get("decided_at") or ""), reverse=False)
        print(f"Photo library: {n} published photos from {src}")
        return lib
    sys.exit("error: no photo library could be read (photos/library.json is missing; run scripts/photos_seed.py)")


LIBRARY: dict = {}


def library_photos(kind: str, subject: str):
    """(curated, high-quality visitor photos) for one page."""
    slot = LIBRARY.get((kind, str(subject)), {"curated": [], "visitors": []})
    return slot["curated"], [v for v in slot["visitors"] if (v.get("quality") or 0) >= HIGH_QUALITY]


def curated_caption(ph) -> str:
    """Markdown credit line for a curated building photo."""
    if ph.get("caption"):
        return ph["caption"]
    site = "Wikimedia Commons" if "wikimedia" in (ph.get("source_url") or "") else "source"
    src = f", via [{site}]({ph['source_url']})" if ph.get("source_url") else ""
    return f"{ph.get('title') or 'Photograph'}. Photo: {ph.get('credit') or 'unknown'}, {ph.get('licence') or 'licence unknown'}{src}."


def visitor_json(visitors) -> str:
    """The page's approved visitor photos as of this build, for photos.js to place."""
    keep = ("id", "url", "credit", "taken_at", "width", "height", "view", "quality")
    rows = [{**{k: v.get(k) for k in keep}, "high": True} for v in visitors]
    for r in rows:  # only the year a visitor's photo was taken is published
        if isinstance(r.get("taken_at"), str):
            r["taken_at"] = r["taken_at"][:4]
    return json_script("library-photos", rows)


def visitor_card_img(visitors) -> str:
    ext = [v for v in visitors if v.get("view") != "interior"]
    return ext[0]["url"] if ext else ""


def tint_style(key: str) -> str:
    d, l = TINTS.get(key, TINTS["services"])
    return f"--tint-dark:{d};--tint-light:{l};"


def figure(img: str, caption_html: str, *, cls: str = "", width: int = 1280, alt: str = "",
           tinted: bool = False) -> str:
    src = commons_width(img, width)
    note = ' <span class="tinted-note">Shown tinted.</span>' if tinted else ""
    return (
        f'<figure class="{cls}"><div class="img{" duo" if tinted else ""}">'
        f'<img src="{esc(src)}" alt="{esc(alt)}" loading="lazy" decoding="async"></div>'
        f"<figcaption>{caption_html}{note}</figcaption></figure>"
    )


IMG_CAPTION = re.compile(r"!\[(?P<alt>[^\]]*)\]\((?P<url>[^)]+)\)\s*\n\s*\n\*(?P<cap>.+?)\*\s*(?:\n|$)", re.S)


def extract_figures(text: str):
    figs = [m.groupdict() for m in IMG_CAPTION.finditer(text)]
    rest = IMG_CAPTION.sub("", text)
    return figs, rest


# Shown on the upload form and the About page. UPLOAD_LICENCE must match LICENCE in backend/src/index.ts;
# change both (to a new version) if the wording changes, so each photo records the terms it was sent under.
UPLOAD_LICENCE = "brutal-bentley-contributor-2"
UPLOAD_TERMS = (
    "<p>By sending a photo you confirm that you took it, or that you otherwise own the copyright in it, "
    "and that you are free to license it.</p>"
    "<p>You give Brutal Bentley a free, worldwide, non-exclusive and irrevocable licence to display, copy, "
    "edit, adapt, publish and re-use the photo, in any medium and for any purpose, including commercial "
    "purposes, without royalties or other payment, and to pass these rights on (sublicense them) to others, "
    "such as Curtin University.</p>"
    "<p>You also license the photo to everyone else under "
    '<a href="https://creativecommons.org/licenses/by-nc/4.0/">Creative Commons Attribution-NonCommercial 4.0</a> '
    "(CC BY-NC 4.0), so anyone may share and adapt it for non-commercial purposes if they credit you.</p>"
    "<p>You keep your copyright and can still use the photo however you like.</p>"
    "<p>We credit photos with the name you give, where practical. We may decide not to publish a photo, "
    "or remove it later. Please avoid photos in which people can be identified.</p>"
)


def collect_block(kind: str, ident: str, num, title: str, sub: str, ink: str) -> str:
    """The "Collect stamp" block on a tour page; tour.js draws the stamp and keeps the cookie."""
    return (f'<section class="collect" id="collect" data-key="1" data-kind="{kind}" data-id="{esc(ident)}" data-num="{esc(num or "")}" '
            f'data-title="{esc(title)}" data-sub="{esc(sub)}" data-ink="{ink}" data-total="{TOUR_TOTAL}">'
            '<div class="collect-slot"></div><div class="collect-text"><p class="label">Bentley campus tour</p>'
            '<p class="collect-msg">Seen it? Collect its stamp for your tour card.</p>'
            '<p class="collect-actions"><button type="button" class="btn collect-btn">Collect stamp</button>'
            '<a href="../../tour/index.html">Your stamp card</a></p></div></section>')


def upload_block(kind: str, ident: str, name: str, lat, lon, radius) -> str:
    loc = ""
    if lat is not None:
        loc = f' data-lat="{lat:.6f}" data-lon="{lon:.6f}" data-radius="{radius:.0f}"'
    return f"""
<section class="upload" id="add-photo" data-kind="{kind}" data-id="{esc(ident)}" data-name="{esc(name)}"{loc}>
  <h2 class="bleed-h">Add a photo</h2>
  <div class="upload-inner">
    <p class="upload-lede">Standing in front of it? Take or choose a photograph of {esc(name)}. Every photo is checked before it appears on this page.</p>
    <form class="upload-form" novalidate>
      <div class="upload-pick">
        <label class="btn" tabindex="0" role="button"><input type="file" accept="image/*" capture="environment" data-pick hidden tabindex="-1">Take a photo</label>
        <label class="btn btn-ghost" tabindex="0" role="button"><input type="file" accept="image/*" data-pick hidden tabindex="-1">Choose from library</label>
      </div>
      <div class="upload-preview" hidden>
        <img alt="Your photo">
        <p class="upload-geo" aria-live="polite"></p>
      </div>
      <div class="upload-fields" hidden>
        <label>Your name for the photo credit <input type="text" name="credit" maxlength="80" autocomplete="name"></label>
        <details class="terms"><summary>Photo terms</summary>{UPLOAD_TERMS}</details>
        <label class="check"><input type="checkbox" name="licence" value="{UPLOAD_LICENCE}" required> I took this photo or own its copyright, and I agree to the photo terms above, including a free, irrevocable licence for Brutal Bentley to publish, re-use and pass on, and CC BY-NC 4.0 for everyone else.</label>
        <div class="upload-turnstile"></div>
        <button type="submit" class="btn">Send for review</button>
      </div>
      <p class="upload-status" aria-live="polite"></p>
    </form>
  </div>
</section>"""


# ------------------------------------------------------------- load data

def load_footprints():
    gj = json.loads((ROOT / "footprints-osm.geojson").read_text())
    by_num: dict[str, list] = {}
    features = []
    for f in gj["features"]:
        p = f["properties"]
        num = p.get("list_number")
        rings = outer_rings(f["geometry"])
        if not rings:
            continue
        features.append({"n": num, "c": [[[round(y, 6), round(x, 6)] for x, y in r] for r in rings]})
        if num:
            by_num.setdefault(num, []).extend(rings)
    loc = {}
    for num, rings in by_num.items():
        tot = sx = sy = 0.0
        for r in rings:
            x, y, a = ring_centroid(r)
            a = a or 1e-12
            tot += a
            sx += x * a
            sy += y * a
        lon, lat = sx / tot, sy / tot
        far = max(metres(lat, lon, y, x) for r in rings for x, y in r)
        loc[num] = (lat, lon, far)
    return features, loc


def parse_sources(body: str):
    """Sources section of a building page -> (html, {num: 'primary'|'secondary'|'further'})."""
    kinds = {}
    out = []
    group = None
    for block in re.split(r"\n\s*\n", body.strip()):
        b = block.strip()
        m = re.match(r"\*\*(.+?)\*\*\s*$", b)
        if m:
            label = m.group(1)
            group = "primary" if label.lower().startswith("primary") else (
                "secondary" if label.lower().startswith("secondary") else "further")
            out.append(f'<h3 class="src-group src-{group}">{esc(label)}</h3>')
            continue
        if b.startswith("- "):
            items = []
            for line in b.splitlines():
                lm = re.match(r"- \[(\d+)\]\s*(.*)", line.strip())
                if not lm:
                    continue
                n = lm.group(1)
                kinds[n] = group or "primary"
                items.append(f'<li id="src-{n}" class="src-{kinds[n]}"><span class="src-n">{n}</span> {md_inline(lm.group(2))}</li>')
            out.append(f'<ol class="sources">{"".join(items)}</ol>')
            continue
        out.append(f'<div class="src-note">{md(b)}</div>')
    return "\n".join(out), kinds


CITE = re.compile(r"\[((?:\d+|bg)(?:,\s*(?:\d+|bg))*)\](?![(\[:])")


def cite(text: str, kinds: dict) -> str:
    def rep(m):
        bits = []
        for t in re.split(r",\s*", m.group(1)):
            if t == "bg":
                continue  # background flags are for the README's research notes, not the public page
            else:
                k = kinds.get(t, "primary")
                title = {"primary": "Primary source", "secondary": "Secondary source", "further": "Further reading"}[k]
                bits.append(f'<a class="c c-{k}" href="#src-{t}" title="{title}">{t}</a>')
        return ('<span class="cites">' + "".join(bits) + "</span>") if bits else ""
    return CITE.sub(rep, text)


GLANCE_ROW = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", re.M)


def parse_glance(body: str):
    rows = []
    for k, v in GLANCE_ROW.findall(body):
        if set(k + v) <= set("-:| ") or not k.strip("| "):
            continue
        rows.append((k, v))
    return rows



# ------------------------------------------------------------ content sources

BUILDING_PAGES = ROOT / "buildings-pages"
ARTWORK_PAGES = ROOT / "artwork-pages"
ESSAYS = ROOT / "essays"
INCLUDE = re.compile(r"\{\{include:\s*([a-z0-9-]+)\s*\}\}")
REFS = re.compile(r"((?:\[\^[A-Za-z0-9_-]+\])+)")  # a run of citations such as [^a][^b]
SOURCE_HEADS = (("Primary sources", "primary"), ("Secondary sources", "secondary"), ("Further reading", "further"))
ISSUES: list[str] = []  # style problems in the prose; reported at the end of the build


def read_csv(name: str) -> list[dict]:
    with open(ROOT / name, newline="") as f:
        return [{k: (v if v != "" else None) for k, v in row.items()} for row in csv.DictReader(f)]


def load_sources() -> dict:
    return {r["id"]: r for r in read_csv("sources.csv")}


def load_buildings() -> dict:
    out = {}
    for r in read_csv("buildings.csv"):
        r["other_names"] = r["other_names"].split("; ") if r["other_names"] else []
        r["lift"] = r["lift"] == "yes"
        r["essays"] = (r["essays"] or "").split()
        out[r["number"]] = r
    return out


def load_artworks() -> list:
    def num(v, kind):
        if v is None:
            return None
        try:
            return kind(v)
        except ValueError:
            return v  # e.g. a year such as "1977-78"
    arts = read_csv("artworks.csv")
    for a in arts:
        for k in ("tour_number_2026", "tour_number_2021", "osm_nearest_distance_m", "year"):
            a[k] = num(a[k], int)
        for k in ("lat", "lon"):
            a[k] = num(a[k], float)
    return arts


SHARED: dict = {}


def expand(text: str, where: str) -> str:
    def rep(m):
        if m.group(1) not in SHARED:
            sys.exit(f"error: {where}: unknown include {m.group(1)!r} (no buildings-pages/shared/{m.group(1)}.md)")
        return SHARED[m.group(1)]
    return INCLUDE.sub(rep, text)


def check_style(text: str, where: str):
    if "—" in text or "–" in text:
        ISSUES.append(f"{where}: em or en dash")
    for pat in [r"\bis not\b[^.]{0,80}\.\s+It is\b", r"\bNot because\b", r"\bisn't\b[^.]{0,80}\.\s+It's\b"]:
        if re.search(pat, text):
            ISSUES.append(f"{where}: banned phrasing /{pat}/")


def load_essays() -> dict:
    out = {}
    for f in sorted(f for f in ESSAYS.glob("*.md") if f.name != "README.md"):
        m = re.match(r"# (.+)\n+", f.read_text())
        if not m:
            sys.exit(f"error: essays/{f.name} must start with '# Title'")
        out[f.stem] = (m.group(1).strip(), f.read_text()[m.end():].strip())
    return out


def number_citations(text: str, order: list, sources: dict, where: str) -> str:
    """Replace runs of [^id] references with numbered [n, m] markers, numbering sources by first use.

    [^bg] marks background knowledge or inference: tracked in the source, never shown."""
    def rep(m):
        labels = []
        for i in re.findall(r"\[\^([A-Za-z0-9_-]+)\]", m.group(1)):
            if i == "bg":
                continue
            if i not in sources:
                sys.exit(f"error: {where}: unknown source id [^{i}] (add it to sources.csv)")
            if i not in order:
                order.append(i)
            lab = str(order.index(i) + 1)
            if lab not in labels:
                labels.append(lab)
        return ("[" + ", ".join(labels) + "]") if labels else ""
    out = REFS.sub(rep, text)
    out = re.sub(r" +\[", " [", out)
    return re.sub(r" +([.,;:])", r"\1", out)


def sources_markdown(order: list, sources: dict) -> list:
    """The numbered sources list, grouped by kind, as Markdown lines for parse_sources()."""
    L = []
    for head, kind in SOURCE_HEADS:
        ids = [i for i in order if sources[i]["kind"] == kind]
        if not ids:
            continue
        L.append(f"**{head}**\n")
        for i in ids:
            s = sources[i]
            L.append(f"- [{order.index(i) + 1}] " + (f"[{s['title']}]({s['url']})" if s["url"] else s["title"]))
        L.append("")
    return L


def building_markdown(b: dict, folder: Path, sources: dict, essays: dict) -> str:
    """Assemble one building's page, as Markdown with numbered citations, from its source files."""
    where = f"buildings-pages/{folder.name}"
    desc = expand((folder / "description.md").read_text(), where)
    onsite_f = folder / "on-site.md"
    onsite = expand(onsite_f.read_text(), where) if onsite_f.exists() else ""
    lede, secs = split_sections(desc)
    sec = {h: body.strip() for h, body in secs}
    unknown = set(sec) - {"Architect", "Building", "Context"}
    if unknown:
        sys.exit(f"error: {where}/description.md: unknown sections {sorted(unknown)} (use Architect, Building, Context)")
    order: list = []

    def paras(text):
        return "\n\n".join(number_citations(x.strip(), order, sources, where) for x in text.split("\n\n") if x.strip())

    n, name = b["number"], b["name"]
    L = [f"# {name}\n" if name.lower().startswith("building") else f"# Building {n}: {name}\n"]
    L.append(paras(lede) + "\n")
    date = b.get("date_display") or b.get("year_built") or ""
    arch = b.get("architect_display") or b.get("architect") or ""
    if re.match(r"not (stated|individually)", arch, re.I):
        arch = ""  # research notes in buildings.csv, not for the public page
    L.append("## At a glance\n")
    L.append("| | |\n|---|---|")
    L.append(f"| Building number | {n} |")
    if b.get("other_names"):
        L.append(f"| Other names | {'; '.join(b['other_names'])} |")
    if date:
        L.append(f"| Date | {date} |")
    if arch:
        L.append(f"| Architect | {arch} |")
    if b.get("use"):
        L.append(f"| Current use | {b['use']} |")
    if b.get("zone"):
        L.append(f"| Location | {b['zone']} |")
    if b.get("heritage"):
        L.append(f"| Heritage status | {b['heritage']} |")
    L.append("")
    if sec.get("Architect"):
        L.append("## The architect\n")
        L.append(paras(sec["Architect"]) + "\n")
    L.append("## The building\n")
    L.append(paras(sec.get("Building", "")) + "\n")
    if onsite.strip():
        L.append("### On site: what to look for\n")
        L.append(paras(onsite) + "\n")
    L.append("## Architectural and historical context\n")
    if sec.get("Context"):
        L.append(paras(sec["Context"]) + "\n")
    for key in b["essays"]:
        if key not in essays:
            sys.exit(f"error: buildings.csv: building {n} lists essay {key!r}, but essays/{key}.md does not exist")
        title, body = essays[key]
        L.append(f"### {title}\n")
        L.append(paras(body) + "\n")
    L.append("## Sources\n")
    L += sources_markdown(order, sources)
    L.append("**Notes.** Numbers in square brackets refer to the sources above. "
             "Photographs are from Wikimedia Commons under the licences shown. "
             "Distances and directions in the \"On site\" notes are approximate. "
             "The context essays under \"Architectural and historical context\" are shared by all buildings of the same period or type.\n")
    text = "\n".join(L)
    check_style(text, where)
    if re.search(r"[{}]", INCLUDE.sub("", text)):
        ISSUES.append(f"{where}: unresolved brace")
    if "[^" in text:
        ISSUES.append(f"{where}: unresolved citation")
    return text


ART_NOTES_INTRO = ("Primary sources are those published by Curtin University, the John Curtin Gallery or FORM, or by the artist. "
                   "Sources marked *secondary* come from others.")


def artwork_markdown(a: dict, path: Path, sources: dict) -> str:
    """One artwork's page as Markdown: title from artworks.csv, prose from its file with numbered citations,
    and a Sources section built from sources.csv, as on building pages."""
    where = f"artwork-pages/{path.name}"
    body = path.read_text().rstrip()
    check_style(body, where)
    order: list = []
    body = number_citations(body, order, sources, where)
    if "[^" in body:
        ISSUES.append(f"{where}: unresolved citation")
    out = [f"# {a['title']}", "", body, "", "## Sources", ""] + sources_markdown(order, sources)
    return "\n".join(out) + "\n"


# ------------------------------------------------------------- buildings

def bkey(num: str):
    """Building order: S-numbered structures (the Yarning Circle, S51) first, at Dylan's request, then by number."""
    return (not num.startswith("S"), len(re.sub(r"\D", "", num.split("-", 1)[0])), num)


def building_folders():
    return sorted((d for d in BUILDING_PAGES.iterdir() if d.is_dir() and re.match(r"S?\d", d.name)), key=lambda d: bkey(d.name))


def build_buildings(buildings, artworks_by_bldg, locs, art_slugs, sources, essay_texts):
    pages = []
    folders = building_folders()
    missing = set(buildings) - {d.name.split("-", 1)[0] for d in folders}
    if missing:
        sys.exit(f"error: buildings.csv has no folder in buildings-pages/ for: {', '.join(sorted(missing))}")
    for folder in folders:
        slug = folder.name
        num = slug.split("-", 1)[0]
        if num not in buildings:
            sys.exit(f"error: buildings-pages/{slug}: building {num} is not in buildings.csv")
        b = buildings[num]
        text = building_markdown(b, folder, sources, essay_texts)
        h1 = re.search(r"^# (.+)$", text, re.M)
        title = h1.group(1).strip() if h1 else b.get("name", slug)
        name = re.sub(r"^Building \w+:\s*", "", title)
        pre, secs = split_sections(text[h1.end():] if h1 else text)
        sec = {h: body for h, body in secs}

        src_html, kinds = parse_sources(sec.get("Sources", ""))

        # Photos come from the photo library; figures left in the Markdown are only stripped out.
        _, lead = extract_figures(pre)
        curated, visitors = library_photos("building", num)
        figs = [{"url": ph["url"], "alt": ph.get("alt") or ph.get("title") or "", "cap": curated_caption(ph)} for ph in curated]

        ctx_pre, essays = split_sections(sec.get("Architectural and historical context", ""), "### ")
        tint = "services"
        for eh, _ in essays:
            for k, v in ESSAY_KEYS.items():
                if eh.startswith(k):
                    tint = v
                    break
            else:
                continue
            break

        glance = parse_glance(sec.get("At a glance", ""))
        g = dict(glance)
        arch_known = bool(g.get("Architect"))

        # Richness: building-specific prose plus photos and a named architect.
        specific = words(lead) + words(sec.get("The architect", "")) + words(sec.get("The building", "")) + words(ctx_pre)
        score = specific + 120 * min(len(figs) + len(visitors), 4) + (200 if arch_known else 0)

        lat = lon = None
        radius = 0
        if num in locs:
            lat, lon, far = locs[num]
            radius = max(150.0, far + 120.0)

        pages.append({
            "num": num, "slug": slug, "name": name, "title": title, "text": text, "lead": lead.strip(),
            "sec": sec, "ctx_pre": ctx_pre, "essays": essays, "figs": figs, "visitors": visitors, "kinds": kinds,
            "src_html": src_html, "glance": glance, "tint": tint, "score": score,
            "specific_words": specific, "lat": lat, "lon": lon, "radius": radius,
            "year": g.get("Date", ""), "architect": g.get("Architect", ""),
            "zone": b.get("zone", g.get("Location", "")), "use": g.get("Current use", ""),
        })

    for p in pages:
        write_building(p, artworks_by_bldg.get(p["num"], []), art_slugs, {q["num"]: q for q in pages})
    return pages


def jump_nav(items) -> str:
    links = "".join(f'<a href="{h}">{esc(t)}</a>' for t, h in items)
    return f'<nav class="jump" aria-label="On this page">{links}</nav>'


def first_sentence(text: str, limit: int = 220) -> str:
    t = re.sub(r"\s+", " ", re.sub(r"\[[^\]]*\]\([^)]*\)|\[(\d+|bg)(, ?(\d+|bg))*\]", "", text)).strip()
    m = re.match(r"(.+?[a-z0-9)\]][.!?])(\s+[A-Z\"'(]|$)", t)
    s = m.group(1) if m else t
    return s if len(s) <= limit else s[: limit - 3].rsplit(" ", 1)[0] + "..."


def write_building(p, arts, art_slugs, all_pages):
    depth = 2
    k = p["kinds"]
    figs = list(p["figs"])
    hero = figs.pop(0) if figs else None

    def cap(f):
        return md_inline(f["cap"])

    parts = []
    # Hero: giant number bleeding right, name bleeding left, tinted photo band.
    hero_bg = ""
    if hero:
        hero_bg = (f'<div class="hero-img duo"><img src="{esc(commons_width(hero["url"], 1920))}" alt="{esc(hero["alt"])}" '
                   f'fetchpriority="high"><span class="scrim"></span></div>')
    parts.append(f"""
<section class="hero{' has-img' if hero else ''}">
  {hero_bg}
  <div class="hero-num bnum" aria-hidden="true">{esc(p['num'])}</div>
  <div class="hero-text">
    <p class="kicker">Building {esc(p['num'])} &middot; {esc(p['zone'])}</p>
    <h1 class="bleed">{esc(p['name'])}</h1>
  </div>
  {f'<p class="hero-cap">{cap(hero)} <span class="tinted-note">Shown tinted.</span></p>' if hero else ''}
</section>""")

    parts.append(f'<div class="lead">{md(cite(p["lead"], k))}</div>')
    jumps = [("On site", "#on-site")] if "### On site" in p["sec"].get("The building", "") else []
    if p["lat"] is not None or arts:
        jumps.append(("Map", "#where"))
    jumps.append(("Add a photo", "#add-photo"))
    parts.append(jump_nav(jumps))
    parts.append(collect_block("b", p["num"], p["num"], p["name"], "Building", INKS[p["tint"]]))

    rows = "".join(f"<div><dt>{esc(a)}</dt><dd>{md_inline(v)}</dd></div>" for a, v in p["glance"] if a != "Building number")
    parts.append(f'<section class="glance"><h2 class="label">At a glance</h2><dl>{rows}</dl></section>')

    def body_section(label, md_text, fig=None, flip=False):
        if not md_text.strip():
            return ""
        img = ""
        if fig:
            img = figure(fig["url"], cap(fig), cls="inline" + (" flip" if flip else ""), alt=fig["alt"], width=1280)
        return (f'<section class="prose-sec" id="{slugify(label)}"><h2 class="bleed-h">{label}</h2>'
                f'<div class="cols">{img}<div class="prose">{md(cite(md_text, k))}</div></div></section>')

    arch_md = p["sec"].get("The architect", "")
    parts.append(body_section("Architect", arch_md, figs.pop(0) if figs and arch_md.strip() else None))
    bldg, _, onsite = p["sec"].get("The building", "").partition("### On site: what to look for")
    parts.append(body_section("Building", bldg, figs.pop(0) if figs else None, flip=True))
    if onsite.strip():
        parts.append(body_section("On site", onsite, figs.pop(0) if figs else None))
    if p["ctx_pre"].strip():
        parts.append(body_section("Context", p["ctx_pre"], figs.pop(0) if figs else None))

    for eh, ebody in p["essays"]:
        bg = figs.pop(0) if figs else (hero if hero else None)
        bg_html = ""
        if bg:
            bg_html = (f'<div class="band-img duo"><img src="{esc(commons_width(bg["url"], 1600))}" alt="" loading="lazy"></div>')
        parts.append(f"""
<section class="essay{' has-img' if bg else ''}">
  {bg_html}
  <div class="essay-inner">
    <p class="kicker">Context essay</p>
    <h3>{esc(eh)}</h3>
    <div class="prose">{md(cite(ebody, k))}</div>
    {f'<p class="band-cap">Background: {cap(bg)} <span class="tinted-note">Shown tinted.</span></p>' if bg else ''}
  </div>
</section>""")

    # Gallery: photos not used above, plus visitors' high-quality photos (added by photos.js).
    g = "".join(figure(f["url"], cap(f), alt=f["alt"], width=960) for f in figs)
    parts.append(f'<section class="gallery" id="gallery"{"" if figs else " hidden"}><h2 class="bleed-h">Gallery</h2><div class="grid">{g}</div></section>')

    # Location and nearby artworks
    near = ""
    if arts:
        items = "".join(
            f'<li><a href="../../artworks/{esc(a["id"])}/index.html"><span class="t">{esc(a["title"])}</span>'
            f'<span class="m">{esc(a.get("artist") or "")}{", " + str(a["year"]) if a.get("year") else ""}</span></a></li>'
            for a in arts if a["id"] in art_slugs)
        near = f'<div class="nearby"><h3 class="label">Art at this building</h3><ul class="link-list">{items}</ul></div>'
    if p["lat"] is not None or near:
        mapdiv = ""
        if p["lat"] is not None:
            mapdiv = (f'<div class="minimap" data-num="{esc(p["num"])}" data-lat="{p["lat"]:.6f}" data-lon="{p["lon"]:.6f}"></div>')
        parts.append(f'<section class="where" id="where"><h2 class="bleed-h">Where</h2><div class="where-inner">{mapdiv}{near}</div></section>')

    parts.append(upload_block("building", p["num"], p["name"], p["lat"], p["lon"], p["radius"]))
    parts.append(f'<section class="sources-sec"><h2 class="bleed-h">Sources</h2>{p["src_html"]}'
                 '<p class="legend"><span class="c c-primary">1</span> primary source '
                 '<span class="c c-secondary">2</span> secondary source '
                 '<span class="c c-further">3</span> further reading</p></section>')

    nums = sorted(all_pages, key=bkey)
    i = nums.index(p["num"])
    prev_p, next_p = all_pages[nums[i - 1]], all_pages[nums[(i + 1) % len(nums)]]
    parts.append(f'<nav class="pager"><a href="../{esc(prev_p["slug"])}/index.html"><span>Previous</span>{esc(prev_p["num"])} {esc(prev_p["name"])}</a>'
                 f'<a href="../{esc(next_p["slug"])}/index.html"><span>Next</span>{esc(next_p["num"])} {esc(next_p["name"])}</a></nav>')

    parts.append(visitor_json(p["visitors"]))
    html_out = page(
        f"{p['title']} | {SITE_NAME}", "\n".join(x for x in parts if x), depth,
        desc=first_sentence(p["lead"]), extra_head=LEAFLET_HEAD,
        scripts=["map.js", "exifr-lite.umd.js", "upload.js", "photos.js"], body_class="tour building", style=tint_style(p["tint"]),
    )
    d = OUT / "buildings" / p["slug"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html_out)


# -------------------------------------------------------------- artworks

PHOTO_LINE = re.compile(
    r"^- \*\*(?P<name>.+?)\*\*\.\s*Photograph by (?P<by>.+?)\.\s*Licence: \[(?P<lic>[^\]]+)\]\((?P<licurl>[^)]+)\)\.\s*"
    r"Source: \[photo page\]\((?P<page>[^)]+)\); \[image file\]\((?P<img>[^)]+)\)\.\s*Match: \*(?P<match>\w+)\*\.?\s*(?P<note>.*)$",
    re.M,
)


def build_artworks(art_data, buildings_pages, sources):
    pages = []
    for path in sorted(ARTWORK_PAGES.glob("*.md")):
        if path.name == "README.md":
            continue
        aid = path.stem
        if aid not in art_data:
            sys.exit(f"error: artwork-pages/{path.name}: {aid} is not in artworks.csv")
        a = art_data[aid]
        text = artwork_markdown(a, path, sources)
        h1 = re.search(r"^# (.+)$", text, re.M)
        title = h1.group(1).strip() if h1 else a.get("title", aid)
        rest = text[h1.end():] if h1 else text
        rest = re.sub(r"<!--.*?-->", "", rest, flags=re.S)
        pre, secs = split_sections(rest)
        sec = {h: b for h, b in secs}
        src_html, kinds = parse_sources(sec.pop("Sources", ""))
        photos_md = sec.pop("Photographs", "")
        listen = sec.pop("Listen", "")
        curated, visitors = library_photos("artwork", aid)
        photos = [{"name": ph.get("title") or "Photograph", "by": ph.get("credit") or "unknown",
                   "lic": ph.get("licence") or "licence unknown", "licurl": ph.get("licence_url") or "",
                   "page": ph.get("source_url") or ph["url"], "img": ph["url"], "match": ph.get("match") or "possible"}
                  for ph in curated]
        # Sources, Photographs and Listen are drawn by write_artwork in their own sections.
        prose_secs = [(h, b) for h, b in secs if h in sec and b.strip()]
        specific = sum(words(b) for _, b in prose_secs) + words(pre)
        score = specific + 150 * min(len(photos) + len(visitors), 3)
        pages.append({"id": aid, "title": title, "a": a, "pre": pre.strip(), "secs": prose_secs, "src_html": src_html,
                      "photos": photos, "visitors": visitors, "listen": listen.strip(), "kinds": kinds,
                      "score": score, "specific_words": specific})
    for p in pages:
        write_artwork(p, buildings_pages)
    return pages


def write_artwork(p, bpages):
    a = p["a"]
    tint = "garden" if a.get("type") == "garden" else "art"
    photos = sorted(p["photos"], key=lambda x: {"confirmed": 0, "probable": 1}.get(x["match"], 2))

    def credit(ph):
        return (f'{esc(ph["name"].removesuffix(".jpg"))}. Photo: {esc(ph["by"])}, '
                f'<a href="{esc(ph["licurl"])}">{esc(ph["lic"])}</a>, via <a href="{esc(ph["page"])}">source</a>.')

    def can_tint(ph):
        return "ND" not in ph["lic"]

    hero = photos[0] if photos and photos[0]["match"] in ("confirmed", "probable") else None
    rest = [ph for ph in photos if ph is not hero]

    parts = []
    hero_bg = ""
    if hero:
        duo = " duo" if can_tint(hero) else ""
        hero_bg = f'<div class="hero-img{duo}"><img src="{esc(hero["img"])}" alt="{esc(p["title"])}" fetchpriority="high"><span class="scrim"></span></div>'
    stop = a.get("tour_number_2026")
    kicker = " &middot; ".join(esc(x) for x in [
        f"Tour stop {stop}" if stop else "",
        (a.get("type") or "").capitalize(),
    ] if x)
    parts.append(f"""
<section class="hero{' has-img' if hero else ''}">
  {hero_bg}
  <div class="hero-num" aria-hidden="true">{esc(a.get("num") or '')}</div>
  <div class="hero-text">
    <p class="kicker">{kicker}</p>
    <h1 class="bleed">{esc(p['title'])}</h1>
  </div>
  {f'<p class="hero-cap">{credit(hero)}{" <span class=tinted-note>Shown tinted.</span>" if can_tint(hero) else ""}</p>' if hero else ''}
</section>""")

    body_md = p["pre"] + "\n\n" + "\n\n".join(f"## {h}\n\n{b}" for h, b in p["secs"])
    body_html = md(cite(body_md, p["kinds"]))
    pre_html, _, rest_html = body_html.partition("<h2")
    rest_html = "<h2" + rest_html if rest_html else ""
    # Map long section names to short display heads.
    heads = {"The work": "Work", "The artist": "Artist", "The garden": "Garden", "Designers and custodians": "Makers"}
    chunks = re.split(r"<h2>(.*?)</h2>", rest_html)
    parts.append(f'<div class="lead art-lead">{pre_html}</div>')
    parts.append(jump_nav(([("Listen", "#listen")] if a.get("audio_url") else []) +
                          ([("Map", "#where")] if a.get("lat") is not None else []) +
                          ([] if a.get("type") == "mural" else [("Add a photo", "#add-photo")])))
    parts.append(collect_block("a", p["id"], a.get("num"), p["title"], (a.get("type") or "artwork").capitalize(), INKS[tint]))

    facts = [("Artist", a.get("artist")), ("Year", a.get("year")), ("Medium", a.get("medium")),
             ("Location", a.get("location")), ("Programme", a.get("program"))]
    nb = a.get("nearest_building")
    bp = bpages.get(nb) if nb else None
    if bp:
        facts.append(("Building", f'<a href="../../buildings/{esc(bp["slug"])}/index.html">{esc(nb)} {esc(bp["name"])}</a>'))
    rows = "".join(f"<div><dt>{esc(k)}</dt><dd>{v if k == 'Building' else esc(v)}</dd></div>" for k, v in facts if v)
    parts.append(f'<section class="glance"><h2 class="label">At a glance</h2><dl>{rows}</dl></section>')

    inline = list(rest)
    for i in range(1, len(chunks), 2):
        h, b = chunks[i], chunks[i + 1]
        img = ""
        if inline:
            ph = inline.pop(0)
            img = figure(ph["img"], credit(ph), cls="inline" + (" flip" if i % 4 == 3 else ""), alt=p["title"])
        parts.append(f'<section class="prose-sec"><h2 class="bleed-h">{esc(heads.get(h, h))}</h2>'
                     f'<div class="cols">{img}<div class="prose">{b}</div></div></section>')
    g = "".join(figure(ph["img"], credit(ph), alt=p["title"], width=960) for ph in inline)
    parts.append(f'<section class="gallery" id="gallery"{"" if inline else " hidden"}><h2 class="bleed-h">Gallery</h2><div class="grid">{g}</div></section>')

    if a.get("audio_url"):
        parts.append(f'<section class="listen" id="listen"><h2 class="bleed-h">Listen</h2><p class="prose">Curtin\'s own audio description of this stop: '
                     f'<a href="{esc(a["audio_url"])}">play on SoundCloud</a>.</p></section>')

    lat, lon = a.get("lat"), a.get("lon")
    where_note = ("Location approximate, read from Curtin's 2026 tour map."
                  if "tour map" in (a.get("coordinate_method") or "") else "Location approximate.")
    if lat is not None:
        parts.append(f'<section class="where" id="where"><h2 class="bleed-h">Where</h2><div class="where-inner">'
                     f'<div class="minimap" data-art="{esc(p["id"])}" data-lat="{lat}" data-lon="{lon}"></div>'
                     f'<p class="prose">{where_note}</p></div></section>')

    if a.get("type") == "mural":
        # A photo of a mural copies the muralist's work, which a visitor cannot license to us
        # (Copyright Act 1968 s65 covers sculptures in public places, not murals).
        parts.append('<section class="upload-closed" id="photos"><h2 class="bleed-h">Photos</h2><div class="upload-inner">'
                     '<p class="upload-lede">We do not take visitor photos of murals. A photograph of a mural reproduces the '
                     "artist's work, so only the artist can license it.</p></div></section>")
    else:
        parts.append(upload_block("artwork", p["id"], p["title"], lat, lon, 120.0))
    further = ' <span class="c c-further">3</span> further reading' if "further" in p["kinds"].values() else ""
    parts.append(f'<section class="sources-sec art-sources"><h2 class="bleed-h">Sources</h2>{md(ART_NOTES_INTRO)}{p["src_html"]}'
                 '<p class="legend"><span class="c c-primary">1</span> primary source '
                 f'<span class="c c-secondary">2</span> secondary source{further}</p></section>')

    parts.append(visitor_json(p["visitors"]))
    html_out = page(f"{p['title']} | {SITE_NAME}", "\n".join(parts), 2,
                    desc=first_sentence(p["pre"]), extra_head=LEAFLET_HEAD,
                    scripts=["map.js", "exifr-lite.umd.js", "upload.js", "photos.js"], body_class="tour artwork", style=tint_style(tint))
    d = OUT / "artworks" / p["id"]
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html_out)


# ------------------------------------------------------------ index pages

def card_building(p, prefix):
    img = commons_width(p["figs"][0]["url"], 800) if p["figs"] else visitor_card_img(p["visitors"])
    return {"href": f"{prefix}buildings/{p['slug']}/index.html", "num": p["num"], "title": p["name"],
            "meta": " &middot; ".join(esc(x) for x in [p["year"], p["architect"]] if x and x != "Not confirmed"),
            "img": img, "tint": p["tint"], "blurb": first_sentence(p["lead"], 160)}


def card_art(p, prefix):
    a = p["a"]
    ph = next((x for x in p["photos"] if x["match"] in ("confirmed", "probable")), None)
    return {"href": f"{prefix}artworks/{p['id']}/index.html", "num": str(a.get("num") or ""),
            "title": p["title"], "meta": " &middot; ".join(esc(x) for x in [a.get("artist"), a.get("year")] if x),
            "img": ph["img"] if ph else visitor_card_img(p["visitors"]), "tint": "garden" if a.get("type") == "garden" else "art",
            "blurb": first_sentence(p["pre"], 160)}


def write_home(bpages, apages, map_counts):
    # The pool is the richest quarter of buildings (at least 12) and richest half of artworks,
    # counting only pages whose card has an image: the home page shows illustrated picks only.
    bcards = [card_building(p, "") for p in sorted(bpages, key=lambda p: -p["score"])]
    acards = [card_art(p, "") for p in sorted(apages, key=lambda p: -p["score"])]
    pool = {"buildings": [c for c in bcards if c["img"]][: max(12, len(bpages) // 4)],
            "artworks": [c for c in acards if c["img"]][: max(8, len(apages) // 2)],
            "tints": TINTS}
    body = f"""
<section class="home-hero">
  <h1 class="bleed giant">Brutal<br>Bentley</h1>
  <p class="home-lede">A walking guide to the architecture of Curtin University's Bentley campus: {map_counts[0]} buildings, from the off-form concrete of the 1960s Western Australian Institute of Technology to the glass and timber of today, and {map_counts[1]} works of public art and gardens between them.</p>
</section>
<section class="home-map">
  <div id="campus-map" class="campus-map" data-src="assets/map-data.json"></div>
  <p class="map-key"><span><span class="k k-b"></span>Building with a tour page</span> <span><span class="k k-o"></span>Other building</span> <span><span class="k k-a"></span>Artwork or garden</span> <a href="map/index.html">Full screen map</a></p>
</section>
<section class="selected">
  <h2 class="bleed-h">Selected buildings</h2>
  <div class="cards" data-pool="buildings" data-count="4"></div>
  <p class="more"><a href="buildings/index.html">All {len(bpages)} buildings</a></p>
</section>
<section class="selected">
  <h2 class="bleed-h">Selected artworks</h2>
  <div class="cards" data-pool="artworks" data-count="4"></div>
  <p class="more"><a href="artworks/index.html">All {len(apages)} artworks and gardens</a></p>
</section>
{json_script("home-pool", pool)}
"""
    (OUT / "index.html").write_text(page(SITE_NAME, body, 0, desc="An architectural guide to Curtin University's Bentley campus.",
                                         extra_head=LEAFLET_HEAD, scripts=["map.js", "home.js"], body_class="home"))

    full = f"""<div id="campus-map" class="campus-map full" data-src="../assets/map-data.json"></div>"""
    (OUT / "map").mkdir(exist_ok=True)
    (OUT / "map" / "index.html").write_text(page(f"Map | {SITE_NAME}", full, 1, extra_head=LEAFLET_HEAD,
                                                  scripts=["map.js"], body_class="mappage"))


def write_lists(bpages, apages, buildings):
    groups: dict[str, list] = {}
    for p in bpages:
        groups.setdefault(p["zone"] or "Other", []).append(p)
    order = sorted(groups, key=lambda z: (z != "Bentley campus", z))
    rows = []
    for z in order:
        rows.append(f'<h2 class="zone">{esc(z)}</h2><ol class="index-list">')
        for p in groups[z]:
            img = commons_width(p["figs"][0]["url"], 480) if p["figs"] else visitor_card_img(p["visitors"])
            rows.append(
                f'<li style="{tint_style(p["tint"])}"><a href="{esc(p["slug"])}/index.html">'
                f'<span class="n bnum">{esc(p["num"])}</span><span class="t">{esc(p["name"])}</span>'
                f'<span class="m">{esc(p["year"] if p["year"] != "Not confirmed" else "")}</span>'
                f'<span class="m2">{esc(p["architect"] if p["architect"] != "Not confirmed" else "")}</span>'
                + (f'<span class="thumb duo"><img src="{esc(img)}" alt="" loading="lazy"></span>' if img else "")
                + "</a></li>")
        rows.append("</ol>")
    body = (f'<section class="list-head"><h1 class="bleed giant">Buildings</h1>'
            '</section>'
            f'<section class="list-body">{"".join(rows)}</section>')
    (OUT / "buildings").mkdir(exist_ok=True)
    (OUT / "buildings" / "index.html").write_text(page(f"Buildings | {SITE_NAME}", body, 1, body_class="list"))

    def akey(p):
        return (p["a"].get("num") or 999, p["title"])
    rows = ['<ol class="index-list">']
    for p in sorted(apages, key=akey):
        a = p["a"]
        tint = "garden" if a.get("type") == "garden" else "art"
        ph = next((x for x in p["photos"] if x["match"] in ("confirmed", "probable")), None)
        thumb = ph["img"] if ph else visitor_card_img(p["visitors"])
        num = a.get("num") or ""
        rows.append(
            f'<li style="{tint_style(tint)}"><a href="{esc(p["id"])}/index.html"><span class="n">{esc(num)}</span>'
            f'<span class="t">{esc(p["title"])}</span><span class="m">{esc(a.get("artist") or "")}</span>'
            f'<span class="m2">{esc((a.get("type") or "").capitalize())}{esc(", " + str(a["year"]) if a.get("year") else "")}</span>'
            + (f'<span class="thumb duo"><img src="{esc(thumb)}" alt="" loading="lazy"></span>' if thumb else "")
            + "</a></li>")
    rows.append("</ol>")
    body = (f'<section class="list-head"><h1 class="bleed giant">Artworks</h1>'
            f'<p class="home-lede">Murals, sculpture and gardens.</p></section>'
            f'<section class="list-body">{"".join(rows)}</section>')
    (OUT / "artworks").mkdir(exist_ok=True)
    (OUT / "artworks" / "index.html").write_text(page(f"Artworks | {SITE_NAME}", body, 1, body_class="list"))


def write_tour(bpages, apages):
    items = {
        "buildings": [{"k": "b", "id": p["num"], "num": p["num"], "title": p["name"], "sub": "Building",
                       "ink": INKS[p["tint"]], "href": f"../buildings/{p['slug']}/index.html"}
                      for p in sorted(bpages, key=lambda p: bkey(p["num"]))],
        "artworks": [{"k": "a", "id": p["id"], "num": p["a"].get("num") or "", "title": p["title"],
                      "sub": (p["a"].get("type") or "artwork").capitalize(),
                      "ink": INKS["garden" if p["a"].get("type") == "garden" else "art"],
                      "href": f"../artworks/{p['id']}/index.html"}
                     for p in sorted(apages, key=lambda p: (p["a"].get("num") or 999, p["title"]))],
    }
    body = f"""
<section class="list-head"><h1 class="bleed giant">Tour</h1>
<p class="home-lede">Collect the Bentley campus. Each building and artwork page has a stamp to collect when you are standing in front of it, and every stamp lands on this card with the date you found it.</p>
<div class="tour-status" aria-live="polite"></div>
</section>
<div class="tour-card">
<section><h2 class="bleed-h">Buildings</h2><p class="got-count" data-got="buildings"></p><ol class="stamps" data-grid="buildings"></ol></section>
<section><h2 class="bleed-h">Artworks</h2><p class="got-count" data-got="artworks"></p><ol class="stamps" data-grid="artworks"></ol></section>
</div>
<div class="tour-end" hidden><p>Your stamps are kept in a cookie in this browser and nowhere else.</p><button type="button" class="btn btn-ghost">End tour and clear stamps</button></div>
{json_script("tour-items", items)}
"""
    (OUT / "tour").mkdir(exist_ok=True)
    (OUT / "tour" / "index.html").write_text(page(f"Tour | {SITE_NAME}", body, 1, body_class="list tourpage",
                                                   desc="Collect a stamp for every building and artwork on the Bentley campus."))


def write_about():
    body = """
<section class="list-head"><h1 class="bleed giant">About</h1></section>
<section class="prose-sec"><div class="cols"><div class="prose">
<p>This guide collects what can be found in published sources about each building and artwork on Curtin University's Bentley campus, written as a self-guided tour you can read on site.</p>
<h3>How sources are marked</h3>
<p>Every statement carries a reference. <span class="c c-primary">1</span> marks a primary source: Curtin University, Curtin Archives, Curtin Properties, the John Curtin Gallery, heritage registers, government records and building plaques. <span class="c c-secondary">2</span> marks a secondary source, such as an architect's or builder's website, an award citation, journalism or Wikipedia. <span class="c c-further">3</span> marks further reading.</p>
<h3>Building list and outlines</h3>
<p>Building numbers, names and uses come from the Curtin Perth Campus Map v26 (19 January 2026). Building outlines on the maps are from OpenStreetMap, &copy; OpenStreetMap contributors, available under the <a href="https://www.openstreetmap.org/copyright">Open Database Licence</a>. Artwork positions are approximate, read from Curtin's 2026 audio tour map.</p>
<h3>Photographs</h3>
<p>Photographs are openly licensed images from Wikimedia Commons and Flickr, credited where they appear. Images marked "Shown tinted" are displayed with a colour filter; the original files are unaltered at their source.</p>
<h3>Type</h3>
<p>Text is set in Helvetica, or the closest font your device has. Building numbers are set in <a href="https://github.com/andrew-paglinawan/QuicksandFamily">Quicksand</a>, used under the <a href="../assets/Quicksand-OFL.txt">SIL Open Font License</a> (cut down to the characters this site needs and renamed "Bentley Sign", as the licence requires for modified copies), as a free stand-in for Curtin Sansa Soft Pro, the commercial typeface Curtin specifies for its building signs. Quicksand is a similar rounded face, not the same font.</p>
<h3 id="photo-terms">Photos sent in by visitors</h3>
""" + UPLOAD_TERMS + """
<p>Approved photos are sorted automatically into views of the outside or the inside and rated for quality. Only high-quality photos are shown: the best outside views take turns leading the page, and others appear beside the text and in each page's gallery.</p>
<h3 id="tour-cookie">The tour and its cookie</h3>
<p>The stamp tour saves your stamps, the dates you collected them and the name you give in one cookie, <code>bb_tour</code>, in your browser. It is only set when you start a tour, and there are no accounts, so clearing your cookies ends the tour. You can also end it on the tour page.</p>
<h3>Not an official site</h3>
<p>This is an independent project. It is not published or endorsed by Curtin University.</p>
</div></div></section>"""
    (OUT / "about").mkdir(exist_ok=True)
    (OUT / "about" / "index.html").write_text(page(f"About | {SITE_NAME}", body, 1, body_class="list"))


# ------------------------------------------------------------------ main

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    shutil.copytree(SITE_SRC / "static", OUT / "assets")
    write_headers()
    global LIBRARY
    LIBRARY = load_library()

    sources = load_sources()
    essays = load_essays()
    SHARED.update({f.stem: f.read_text().strip() for f in (BUILDING_PAGES / "shared").glob("*.md")})
    buildings = load_buildings()
    art_list = load_artworks()
    # Every artwork and garden gets a site number: the 2026 audio tour stops keep theirs (1-25),
    # the rest follow on, with the 2016 murals Curtin's 2026 tour leaves out numbered last (29-31).
    nxt = max((a.get("tour_number_2026") or 0) for a in art_list)
    for a in sorted(art_list, key=lambda a: a.get("status") == "removed_from_tour"):
        if a.get("tour_number_2026"):
            a["num"] = a["tour_number_2026"]
        else:
            nxt += 1
            a["num"] = nxt
    art_data = {a["id"]: a for a in art_list}
    art_slugs = {p.stem for p in ARTWORK_PAGES.glob("*.md")}
    by_bldg: dict[str, list] = {}
    for a in art_list:
        if a.get("nearest_building"):
            by_bldg.setdefault(a["nearest_building"], []).append(a)

    global TOUR_TOTAL
    TOUR_TOTAL = (len(building_folders())
                  + sum(1 for f in ARTWORK_PAGES.glob("*.md")
                        if f.name != "README.md" and f.stem in art_data))

    features, locs = load_footprints()
    bpages = build_buildings(buildings, by_bldg, locs, art_slugs, sources, essays)
    bmap = {p["num"]: p for p in bpages}
    apages = build_artworks(art_data, bmap, sources)

    main = [(p["lat"], p["lon"]) for p in bpages if p["lat"] is not None and p["zone"] == "Bentley campus"]
    map_data = {
        "bounds": [[min(a for a, _ in main), min(o for _, o in main)], [max(a for a, _ in main), max(o for _, o in main)]],
        "buildings": {p["num"]: {"name": p["name"], "href": f"buildings/{p['slug']}/index.html",
                                 "lat": p["lat"], "lon": p["lon"]} for p in bpages},
        "footprints": features,
        "artworks": [{"id": p["id"], "title": p["title"], "artist": p["a"].get("artist"),
                      "type": p["a"].get("type"), "lat": p["a"].get("lat"), "lon": p["a"].get("lon"),
                      "href": f"artworks/{p['id']}/index.html"}
                     for p in apages if p["a"].get("lat") is not None],
    }
    (OUT / "assets" / "map-data.json").write_text(json.dumps(map_data, separators=(",", ":")))

    write_home(bpages, apages, (len(bpages), len(apages)))
    write_lists(bpages, apages, buildings)
    write_about()
    write_tour(bpages, apages)
    (OUT / ".nojekyll").write_text("")

    # A machine-readable list for the photo backend: where each subject is, and how far away is acceptable.
    # Used by the photo backend: position, accepted radius, a short description and the
    # page's existing photos, which the Claude check compares a submission against.
    def art_refs(p):
        out = []
        for ph in p["photos"]:
            if ph["match"] not in ("confirmed", "probable"):
                continue
            u = ph["img"]
            if "upload.wikimedia.org" in u:  # full-size originals can be too big; ask Commons for a thumbnail
                u = "https://commons.wikimedia.org/wiki/Special:FilePath/" + u.rsplit("/", 1)[1] + "?width=800"
            out.append(u)
        return out[:5]
    subjects = {
        "buildings": {p["num"]: {"name": p["name"], "lat": p["lat"], "lon": p["lon"], "radius_m": round(p["radius"]),
                                 "href": f"buildings/{p['slug']}/index.html", "desc": first_sentence(p["lead"], 400),
                                 "photos": [commons_width(f["url"], 800) for f in p["figs"][:5]]}
                      for p in bpages},
        "artworks": {p["id"]: {"name": p["title"], "lat": p["a"].get("lat"), "lon": p["a"].get("lon"), "radius_m": 120,
                               "href": f"artworks/{p['id']}/index.html", "uploads": p["a"].get("type") != "mural",
                               "desc": " ".join(x for x in [p["a"].get("artist"), str(p["a"].get("year") or ""),
                                                            p["a"].get("medium"), p["a"].get("location")] if x),
                               "photos": art_refs(p)}
                     for p in apages},
    }
    (OUT / "assets" / "subjects.json").write_text(json.dumps(subjects, indent=1))

    rich = sorted(bpages, key=lambda p: -p["score"])
    print(f"Built {len(bpages)} building pages and {len(apages)} artwork pages into {OUT}")
    print("Richest buildings:", ", ".join(p["num"] for p in rich[:12]))
    if ISSUES:
        print("Style issues in the prose:\n  " + "\n  ".join(ISSUES), file=sys.stderr)


if __name__ == "__main__":
    main()
