"""Write one Markdown page per building into pages/, plus pages/README.md.
Inputs: buildings.json, building-pages.json (photos), scripts/pages_data.py (SOURCES),
scripts/prose_context.py (EXTRA_SOURCES, GROUPS) and scripts/prose_a/b/c.py (per-building prose).
Usage (from bentley-buildings/): python3 -I scripts/pages_write.py"""
import json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here)
from pages_data import SOURCES  # noqa: E402
from prose_context import EXTRA_SOURCES, GROUPS  # noqa: E402
import prose_a, prose_b, prose_c, prose_tour  # noqa: E402

root = os.path.dirname(here)
out_dir = os.path.join(root, "pages")
os.makedirs(out_dir, exist_ok=True)

SRC = {**SOURCES, **EXTRA_SOURCES, **prose_a.PA_SOURCES, **prose_b.PB_SOURCES, **prose_tour.T_SOURCES}
NOT_CONSULTED = {"apperly-1989", "banham-1966", "frampton-1983", "venturi-1966", "jencks-1977"}
PROSE = {**prose_a.P, **prose_b.P, **prose_c.P}
buildings = json.load(open(os.path.join(root, "buildings.json")))["buildings"]
photos_by = {p["number"]: p for p in json.load(open(os.path.join(root, "building-pages.json")))["pages"]}

# Short values for the "at a glance" table, where buildings.json is empty or verbose.
DATE = {
    "004": "Opened 26 October 1997", "100": "1994-98", "105": "Opened 16 September 1972; extended 1989-91; refurbished 2020-23",
    "108": "Opened 22 February 2011", "111": "Dome 1977; Stadium 2009; Dome precinct reopened 2026", "113": "Opened 8 April 1979",
    "114": "Completed by March 1978", "200A": "1994-98 (library opened to the public 20 February 1998)",
    "201": "Opened 26 March 1971", "202": "1970s; Relife 2019-21", "203": "1970s; Relife 2019-21", "212": "1970s; Relife 2019-21",
    "204": "Opened November 1974", "205": "Opened 6 May 1977", "211": "Opened 4 August 1994", "213": "Theatre named and opened November 2009",
    "215": "Completed 2010; opened March 2011", "302": "1960s; upgrade 2020-21", "303": "1960s; refurbished 2009-10",
    "304": "Opened 7 December 2016", "305": "1960s; refurbished 2010-12", "311": "Opened 26 July 1980", "312": "Opened 15 June 1990",
    "314": "1993 (per manufacturer); laboratories upgraded 2022", "309": "Opened 26 November 1971", "401": "Opened 17 November 1972", "404": "Opened 19 April 1980", "402": "Opened 1975",
    "408": "c. 2001; officially opened 10 June 2005", "410": "Completed 2016; opened 2017", "500": "Opened 13 November 2009",
    "610": "Mid-1980s", "613": "Opened 2001",
}
ARCH = {
    "100": "Brand, Deykin and Hay", "200A": "Brand, Deykin and Hay",
    "101": "Original not confirmed; interior by Geyer Design (Curtin Connect)", "102": "Original not confirmed; interior by Geyer Design (Curtin Connect)",
    "105": "Vin Davies (PWD); stage two Brand, Deykin and Hay; refurbishment Hames Sharley with Schmidt Hammer Lassen",
    "106": "Possibly R.J. (Gus) Ferguson (unconfirmed)", "108": "The Buchan Group", "111": "Dome: Harler Dunne Group Architects; Stadium: not confirmed",
    "113": "Hobbs, Winning, Leighton and Partners", "201": "Vin Davies, PWD (per ArchitectureAU)",
    "202": "Original not confirmed; Relife by Gresley Abas", "203": "Original not confirmed; Relife by Gresley Abas", "212": "Original not confirmed; Relife by Gresley Abas",
    "215": "TRCB", "216": "TRCB", "217": "Coniglio Ainsworth Architects with Place Laboratory",
    "301": "Probably Vin Davies, PWD (unconfirmed)", "302": "Original not confirmed; upgrade by With Architecture Studio",
    "303": "Probably Vin Davies, PWD; refurbishment MPS Architects", "304": "Silver Thomas Hanley", "305": "Original not confirmed; refurbishment documented by MPS Architects",
    "314": "Philip Cox Etherington Coulter and Jones (per manufacturer)", "316": "Grimshaw with GHD Design; landscape Aspect Studios",
    "402": "Probably Cameron, Chisholm and Nicol (unconfirmed)", "410": "GHD Design", "418": "Wardle, with Christou Design Group",
    "420": "six degrees architects", "431": "Not individually confirmed", "433": "nettletontribe",
    "610": "Forbes and Fitzhardinge Woodland", "613": "Possibly Christou Casella and Jee (unconfirmed)",
}

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60].rstrip("-")

TOKEN = re.compile(r"((?:\{[a-z0-9-]+\})+)")

def cite(text, order):
    """Replace runs of {id} tokens with [n, m, bg] markers, numbering sources by first use."""
    def rep(m):
        ids = re.findall(r"\{([a-z0-9-]+)\}", m.group(1))
        labels = []
        for i in ids:
            if i == "bg":
                lab = "bg"
            else:
                if i not in SRC:
                    raise KeyError(f"unknown source id {i}")
                if i not in order:
                    order.append(i)
                lab = str(order.index(i) + 1)
            if lab not in labels:
                labels.append(lab)
        return "[" + ", ".join(labels) + "]"
    out = TOKEN.sub(rep, text)
    out = re.sub(r" +\[", " [", out)
    return out

def paras(text, order):
    return "\n\n".join(cite(p.strip(), order) for p in text.split("\n\n") if p.strip())

def credit(p):
    return f"Photo: {p['author']}, {p['licence']}, via [Wikimedia Commons]({p['commons_page']})"

def caption(p):
    return os.path.splitext(p["file"])[0]

index_rows, issues = [], []
for b in buildings:
    n, d = b["number"], PROSE[b["number"]]
    order = []
    pg = photos_by.get(n, {})
    photos = pg.get("photos", [])
    fn = f"{n}-{slug(b['name'])}.md"
    L = [f"# {b['name']}\n" if b["name"].lower().startswith("building") else f"# Building {n}: {b['name']}\n"]
    if photos:
        p = photos[0]
        L.append(f"![{caption(p)}]({p['image_url']}?width=1280)\n")
        L.append(f"*{caption(p)}. {credit(p)}.*\n")
    L.append(paras(d["lede"], order) + "\n")
    # At a glance
    date = DATE.get(n) or b.get("year_built") or "Not confirmed"
    arch = ARCH.get(n) or b.get("architect") or "Not confirmed"
    L.append("## At a glance\n")
    L.append("| | |\n|---|---|")
    L.append(f"| Building number | {n} |")
    if b.get("other_names"):
        L.append(f"| Other names | {'; '.join(b['other_names'])} |")
    L.append(f"| Date | {date} |")
    L.append(f"| Architect | {arch} |")
    if b.get("use"):
        L.append(f"| Current use | {b['use']} |")
    if b.get("zone"):
        L.append(f"| Location | {b['zone']} |")
    if b.get("heritage"):
        L.append(f"| Heritage status | {b['heritage']} |")
    L.append("")
    L.append("## The architect\n")
    L.append(paras(d["architect"], order) + "\n")
    L.append("## The building\n")
    L.append(paras(d["building"], order) + "\n")
    if n in prose_tour.T:
        L.append("### On site: what to look for\n")
        L.append(paras(prose_tour.T[n], order) + "\n")
    L.append("## Architectural and historical context\n")
    if d.get("context"):
        L.append(paras(d["context"], order) + "\n")
    for g in d.get("groups", []):
        gt, gx = GROUPS[g]
        L.append(f"### {gt}\n")
        L.append(paras(gx, order) + "\n")
    if len(photos) > 1:
        L.append("## Further photographs\n")
        for p in photos[1:4]:
            L.append(f"![{caption(p)}]({p['image_url']}?width=960)\n")
            L.append(f"*{caption(p)}. {credit(p)}.*\n")
    if pg.get("photos_note"):
        L.append(f"*Photo note: {pg['photos_note']}*\n")
    # Sources
    L.append("## Sources\n")
    groups = [("Primary sources", lambda i: SRC[i][2] and i not in NOT_CONSULTED),
              ("Secondary sources", lambda i: not SRC[i][2] and i not in NOT_CONSULTED),
              ("Further reading (cited for context; not consulted for this page)", lambda i: i in NOT_CONSULTED)]
    for head, test in groups:
        ids = [i for i in order if test(i)]
        if not ids:
            continue
        L.append(f"**{head}**\n")
        for i in ids:
            t, u, _ = SRC[i]
            if u and not u.startswith("http"):
                u = "../" + u
            L.append(f"- [{order.index(i) + 1}] " + (f"[{t}]({u})" if u else t))
        L.append("")
    L.append("**Notes on sourcing.** Numbers in square brackets refer to the sources above. "
             "[bg] marks statements drawn from the compiler's general architectural and historical knowledge, "
             "or from inference, rather than from a source consulted for this page; these should be checked before publication. "
             "Photographs are from Wikimedia Commons under the licences shown and must be credited as given. "
             "The \"On site\" notes describe only what the cited photographs, maps and plaques show; they were not checked by a site visit. "
             "Distances and directions in them are approximate, computed from OpenStreetMap footprints. "
             "The context essays under \"Architectural and historical context\" are shared by all buildings of the same period or type.\n")
    txt = "\n".join(L)
    if "—" in txt:
        issues.append(f"{fn}: em-dash")
    if "{" in txt or "}" in txt:
        issues.append(f"{fn}: unresolved brace")
    for pat in [r"\bis not\b[^.]{0,80}\.\s+It is\b", r"\bNot because\b", r"\bisn't\b[^.]{0,80}\.\s+It's\b"]:
        if re.search(pat, txt):
            issues.append(f"{fn}: banned phrasing /{pat}/")
    open(os.path.join(out_dir, fn), "w").write(txt)
    words = len(re.sub(r"\[[^\]]*\]\([^)]*\)", "", txt).split())
    has_arch = not (d["architect"].startswith(prose_a.UNKNOWN[:40]) or d["architect"].startswith(prose_a.PWD_PROBABLE[:40]) or d["architect"].startswith(prose_c.TP_UNKNOWN[:40]))
    index_rows.append((n, b["name"], fn, len(photos), has_arch, words, sum(1 for i in order if SRC[i][2])))

# Index
R = ["# Curtin Bentley building pages\n",
     "One Markdown file per building, written as draft page content in an academic architectural register. Generated by `scripts/pages_write.py` from the prose modules `scripts/prose_a.py`, `prose_b.py`, `prose_c.py` and the shared context essays in `scripts/prose_context.py`. Edit those files and rerun; do not edit the pages directly.\n",
     "## Page structure\n",
     "Each page has a lead paragraph, an \"at a glance\" table, sections on the architect, the building, and its architectural and historical context, photographs with credits, and a numbered source list split into primary sources, secondary sources and further reading. "
     "The context section opens with anything specific to the building and then includes one or more shared essays that place it in its movement or period:\n"]
for k, (t, _) in GROUPS.items():
    R.append(f"- **{t}** (`{k}`)")
R.append("\n## Sourcing conventions\n")
R.append("- Numbered references point to the page's source list. Curtin, State Library, heritage-register, government and plaque sources are treated as primary; architects', builders' and manufacturers' pages, award citations, biographical dictionaries and journalism are listed as secondary.\n"
         "- **[bg]** marks statements from the compiler's general knowledge or inference rather than a source consulted for the page. These are mostly in the context sections (for example the history of Brutalism or of geodesic domes) and in a few biographical details. They should be checked before publication.\n"
         "- The **On site: what to look for** notes under each building are a walking guide compiled from the Commons photographs (cited as the compiler's visual observation), opening plaques, OpenStreetMap footprints and named courts, walks and streets (secondary; distances and directions are approximate), and the project's artworks dataset. They were not checked on site, and interiors are described only where a source describes them. Buildings without an openly licensed photograph get a location note only.\n"
         "- Photographs are from Wikimedia Commons (mostly by Orderinchaos, CC BY-SA 4.0 or CC BY 4.0) and must be credited as shown on each page.\n"
         "- Where no source names an architect, the page says so. For WAIT-era buildings it notes that a Public Works Department design is likely but unconfirmed. The Curtin Archives' architectural plans collection is the best place to settle these.\n")
R.append("## Pages\n")
R.append("| No. | Building | Photos | Architect named | Words |\n|---|---|---|---|---|")
for n, name, fn, ph, ha, w, _ in index_rows:
    R.append(f"| {n} | [{name}]({fn}) | {ph} | {'yes' if ha else 'no'} | {w} |")
R.append("")
open(os.path.join(out_dir, "README.md"), "w").write("\n".join(R))
assert "—" not in "\n".join(R)

print(len(index_rows), "pages written;", sum(1 for r in index_rows if r[3]), "with photos;",
      sum(1 for r in index_rows if r[4]), "with a named or attributed architect;",
      "median words", sorted(r[5] for r in index_rows)[len(index_rows) // 2])
print("issues:", issues or "none")
