"""Build artworks-content.json and artworks-content.md from artworks.json + artworks_content_data.py."""
import hashlib, json, os, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from artworks_content_data import SOURCES, PHOTOS, ARTISTS, ARTWORKS  # noqa: E402

MURAL_NOTE = ("Copyright: Australian law (Copyright Act s65) lets anyone photograph sculptures and works of artistic "
              "craftsmanship permanently in public places, but this does not extend to murals or other 2D works. "
              "An openly licensed photo of a mural still needs the muralist's permission for reuse on the website.")


def commons_url(title):
    name = title.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    return f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{urllib.parse.quote(name)}"


def src(key):
    t, u, p = SOURCES[key]
    return {"key": key, "title": t, "url": u, "primary": p}


def main():
    base = json.load(open(os.path.join(ROOT, "artworks.json")))
    for plist in PHOTOS.values():
        for ph in plist:
            if "commons.wikimedia.org" in ph["page"]:
                ph["image"] = commons_url(ph["title"])
    out_art, md = [], []
    md += ["# Curtin Bentley artworks: page content draft", "",
           "Compiled 3 December 2026. Each page has an **About the work** and an **About the artist** section. "
           "Sources marked (secondary) are not from Curtin, FORM or the artist; everything else is primary. "
           "Data: artworks-content.json. Built by scripts/artworks_content_build.py.", "",
           f"> {MURAL_NOTE}", ""]
    for a in base["artworks"]:
        aid = a["id"]
        c = ARTWORKS.get(aid, dict(artists=[], about="", sources=[]))
        is_mural = "mural" in (a.get("type") or "").lower() or "ceiling" in (a.get("medium") or "").lower()
        photos = PHOTOS.get(aid, [])
        entry = dict(id=aid, title=a["title"], artist=a.get("artist"), type=a.get("type"), year=a.get("year"),
                     status=a.get("status"), location=a.get("location"), nearest_building=a.get("nearest_building"),
                     about_the_work=c["about"], about_sources=[src(k) for k in c["sources"]],
                     artist_ids=c["artists"], open_photos=photos,
                     photo_copyright_note=MURAL_NOTE if (is_mural and photos) else None,
                     curtin_photos_not_open=[i for i in a.get("images", [])])
        out_art.append(entry)

        md += [f"## {a['title']}", ""]
        meta = [x for x in [a.get("artist"), a.get("year"), a.get("type"), a.get("location")] if x]
        md += ["*" + " · ".join(str(x) for x in meta) + "*", ""]
        if a.get("status") == "removed_from_tour":
            md += ["Status: on the 2021 tour map but not the 2026 map; check it still exists.", ""]
        md += ["### About the work", ""]
        if a.get("description"):
            md += [a["description"], ""]
        if c["about"]:
            md += [c["about"], ""]
        if c["sources"]:
            md += ["Sources: " + "; ".join(f"[{SOURCES[k][0]}]({SOURCES[k][1]})" + ("" if SOURCES[k][2] else " (secondary)")
                                       for k in c["sources"]), ""]
        md += ["**Openly licensed photos**", ""]
        if photos:
            for p in photos:
                md += [f"- [{p['title']}]({p['page']}): {p['author']}, {p['date']}, {p['licence']}. Match: {p['match']}. {p['note']}"]
            if is_mural:
                md += ["", "Mural copyright applies: see note at top."]
        else:
            md += ["- None found on Wikimedia Commons, Flickr or Openverse. Curtin's own PUBLIC 2016 photos are not openly licensed."]
        md += ["", "### About the artist", ""]
        if not c["artists"]:
            md += ["No designer or artist is credited in any source found.", ""]
        for k in c["artists"]:
            ar = ARTISTS[k]
            md += [f"**{ar['name']}**", "", ar["summary"], "",
                   f"- Born: {ar['born']}", f"- Based: {ar['based']}", f"- Training: {ar['training']}",
                   f"- Curtin connection: {ar['curtin_link']}", "", "Career to date:", ""]
            for yr, txt, ks in ar["timeline"]:
                tags = ", ".join(f"[{'S' if not SOURCES[x][2] else 'P'}]({SOURCES[x][1]})" for x in ks)
                md += [f"- **{yr}**: {txt} ({tags})"]
            if ar.get("gaps"):
                md += ["", f"Gap: {ar['gaps']}"]
            md += ["", "Artist sources: " + "; ".join(f"[{SOURCES[x][0]}]({SOURCES[x][1]})" + ("" if SOURCES[x][2] else " (secondary)")
                                              for x in ar["sources_summary"]), ""]
        md += ["---", ""]
    md += ["Legend: P = primary source (Curtin, FORM, or the artist's own site or words); S = secondary."]

    artists_out = {}
    for k, ar in ARTISTS.items():
        d = {kk: v for kk, v in ar.items() if kk not in ("timeline", "sources_summary", "curtin_sources")}
        d["career_timeline"] = [dict(year=y, event=t, sources=[src(x) for x in ks]) for y, t, ks in ar["timeline"]]
        d["sources"] = [src(x) for x in ar["sources_summary"]]
        d["curtin_sources"] = [src(x) for x in ar["curtin_sources"]]
        artists_out[k] = d
    data = dict(generated="2026-12-03", description="Page content (artwork and artist sections) for artworks.json entries",
                copyright_note=MURAL_NOTE, artworks=out_art, artists=artists_out,
                sources={k: dict(title=t, url=u, primary=p) for k, (t, u, p) in SOURCES.items()})
    json.dump(data, open(os.path.join(ROOT, "artworks-content.json"), "w"), indent=2, ensure_ascii=False)
    open(os.path.join(ROOT, "artworks-content.md"), "w").write("\n".join(md) + "\n")
    missing = [a["id"] for a in base["artworks"] if a["id"] not in ARTWORKS]
    print("artworks", len(out_art), "artists", len(artists_out), "missing content:", missing)


if __name__ == "__main__":
    main()
