"""Page content (architect, description, style) and openly licensed photos per building.
Compiled 3 Dec 2026. Run scripts/pages_build.py to produce building-pages.json and building-pages.md.
Every text block lists source ids; SOURCES marks each as primary or secondary.
"""

SOURCES = {
    # primary
    "inherit-14873": ("inHerit place 14873, Curtin University (Heritage Council of WA / Town of Victoria Park)", "https://inherit.dplh.wa.gov.au/public/inventory/printsinglerecord/de9a07a7-7eff-416d-a311-c2562798161a", True),
    "inherit-02021": ("inHerit place 02021, Technology Park", "https://inherit.dplh.wa.gov.au/public/inventory/printsinglerecord/796fcebe-c36b-46de-aa27-4dbd183de57c", True),
    "curtin-history": ("Curtin University, History and timeline (curtin.edu.au, last modified 9 Sep 2026, accessed 4 Dec 2026)", "https://www.curtin.edu.au/about/history-facts/history/", True),
    "curtin-wait-history": ("Curtin University, history: Western Australian Institute of Technology", "https://www.curtin.edu.au/about/history-facts/history/western-australian-institute-technology/", True),
    "archives-vin-davies": ("Curtin Archives 50 Years, History makers: Vin Davies", "https://www.curtin.edu.au/archives/50years/history-makers/vin-davies/", True),
    "archives-library": ("Curtin Archives, The journey of the TL Robertson Library (2023)", "https://www.curtin.edu.au/archives/journey-of-the-tl-robertson-library/", True),
    "lib40-1972": ("Curtin Library 40th anniversary history, 1972-1980: The building, facilities and spaces", "https://john.curtin.edu.au/40thanniversary/1972-1980_building.html", True),
    "lib40-1981": ("Curtin Library 40th anniversary history, 1981-1991: The building, facilities and spaces", "https://john.curtin.edu.au/40thanniversary/1981-1991_building.html", True),
    "properties-library": ("Curtin Properties, TL Robertson Library Refurbishment", "https://properties.curtin.edu.au/?p=4207", True),
    "news-library-udia": ("Curtin news, Reinvigorated architectural icon wins design honour (Sep 2024)", "https://www.curtin.edu.au/news/media-release/reinvigorated-architectural-icon-wins-design-honour/", True),
    "archives-1975": ("Curtin Archives, The roaring 70s at Curtin: flashback to 1975", "https://www.curtin.edu.au/archives/the-roaring-70s-at-curtin-flashback-to-1975/", True),
    "archives-1978": ("Curtin Archives, Recently digitised film negatives from 1978-9", "https://www.curtin.edu.au/archives/project-update-recently-digitised-film-photos-from-1978-9/", True),
    "archives-1979": ("Curtin Archives, More recently digitised negatives from 1979-1980", "https://www.curtin.edu.au/archives/project-update-2-recently-digitised-negatives-from-campus-in-1979-1980/", True),
    "archives-wait-photos": ("Curtin Archives, Digitisation of WAIT historical photographs", "https://www.curtin.edu.au/archives/wait-historical-photographs/", True),
    "archives-hockey": ("Curtin Archives, Perth Hockey Stadium opening", "https://www.curtin.edu.au/archives/perth-hockey-stadium-opening/", True),
    "archives-cas": ("Curtin Archives, NAIDOC Week: The Centre for Aboriginal Studies", "https://www.curtin.edu.au/archives/naidoc-week-for-our-elders-the-centre-for-aboriginal-studies/", True),
    "karda-building": ("Centre for Aboriginal Studies, Building and facilities", "https://karda.curtin.edu.au/about/building/", True),
    "jcpml-construction": ("John Curtin Prime Ministerial Library, Building construction", "https://jcpml.curtin.edu.au/jcpml-history/building-construction/", True),
    "properties-dome": ("Curtin Properties, Dome and Stadium Precinct", "https://properties.curtin.edu.au/project/project-dome-and-stadium-precinct/", True),
    "news-stadium": ("Curtin media release, Multi-million dollar sports stadium opens at Curtin (23 Oct 2009)", "https://www.curtin.edu.au/news/media-release/multi-million-dollar-sports-stadium-opens-at-curtin/", True),
    "news-b108": ("Curtin news, OT and Social Work centre on track (14 Oct 2010)", "https://www.curtin.edu.au/news/ot-and-social-work-centre-on-track/", True),
    "news-b108-open": ("Curtin media release, Curtin opens state-of-the-art teaching facilities (23 Feb 2011)", "https://www.curtin.edu.au/news/media-release/curtin-opens-state-of-the-art-teaching-facilities/", True),
    "news-winton": ("Curtin media release, Curtin honours graduate Tim Winton with lecture theatre tribute (2 Nov 2009)", "https://www.curtin.edu.au/news/media-release/curtin-honours-graduate-tim-winton-with-lecture-theatre-tribute/", True),
    "news-chiri": ("Curtin media release, Prime Minister opens Curtin's $35M Biosciences Research Precinct (5 Sep 2012)", "https://www.curtin.edu.au/news/media-release/prime-minister-opens-curtins-35m-biosciences-research-precinct/", True),
    "news-b304-topping": ("Curtin media release, Crop disease research facility now 'topped out' (23 Oct 2015)", "https://www.curtin.edu.au/news/media-release/crop-disease-research-facility-now-topped-out/", True),
    "news-b304-open": ("Curtin media release, New $46 million research facility to help fight crop disease (7 Dec 2016)", "https://www.curtin.edu.au/news/media-release/new-46-million-research-facility-help-fight-crop-disease/", True),
    "properties-b304": ("Curtin Properties, Building 304 Research Facility", "https://properties.curtin.edu.au/project/304-research-facility/", True),
    "news-rcp": ("Curtin media release, Research powerhouse launched at Curtin (13 Nov 2009)", "https://www.curtin.edu.au/news/media-release/research-powerhouse-launched-at-curtin/", True),
    "news-rcp-art": ("Curtin media release, Curtin Precinct takes on electro-art (23 Nov 2009)", "https://www.curtin.edu.au/news/media-release/curtin-precinct-takes-on-electro-art/", True),
    "properties-b410": ("Curtin Properties, Building 410", "https://properties.curtin.edu.au/?p=775", True),
    "properties-dap": ("Curtin Properties, Design and Art Precinct Relife", "https://properties.curtin.edu.au/project/design-art-precinct", True),
    "news-dap": ("Curtin media release, Curtin launches new Design and Art Precinct for students", "https://www.curtin.edu.au/news/media-release/curtin-launches-new-design-and-art-precinct-for-students/", True),
    "properties-connect": ("Curtin Properties, Curtin Connect", "https://properties.curtin.edu.au/project/curtin-connect/", True),
    "properties-b316": ("Curtin Properties, B316 Sciences Building", "https://properties.curtin.edu.au/?p=5476", True),
    "news-exchange-res": ("Curtin media release, Door to new era of on-campus living opens at Curtin", "https://www.curtin.edu.au/news/media-release/door-to-new-era-of-on-campus-living-opens-at-curtin/", True),
    "news-exchange-update": ("Curtin news, An update on Exchange (2022)", "https://www.curtin.edu.au/news/oasis-news/exchange-update/", True),
    "news-exchange-art": ("Curtin media release, New public artworks at Curtin's Exchange precinct reflect WA's history", "https://www.curtin.edu.au/news/media-release/new-public-artworks-at-curtins-exchange-precinct-reflect-was-history/", True),
    "aph-pwc-1999": ("Parliament of Australia, Public Works Committee, CSIRO National Centre for Petroleum and Mineral Resources Research, Bentley WA (1999)", "https://aph.gov.au/~/media/wopapub/house/committee/pwc/bentley/Bentleyreport_pdf.ashx", True),
    "wa-arrc-2000": ("WA Government media statement, New resource centre to enhance WA's research status (13 Dec 2000)", "https://www.wa.gov.au/government/media-statements/Court%20Coalition%20Government/New-resource-centre-to-enhance-WA%27s-research-status-%28with-pic%29-20001212", True),
    "plaques": ("Building plaques photographed on Wikimedia Commons (plaque text is the primary record; date read from photo or Commons description)", "https://commons.wikimedia.org/wiki/Category:Plaques_at_Curtin_University", True),
    # secondary
    "taylor-davies": ("John J. Taylor, 'Vincent Francis Ulick Davies (1928-2010)', Western Australian Architect Biographies (2021, updated 2026)", "https://www.taylorarchitects.com.au/Biographies/VFU%20Davies%20for%20AIA%20(WA).pdf", False),
    "archau-dbe": ("ArchitectureAU, School of Design and the Built Environment, Curtin University (Architecture Australia, Sep 2022)", "https://architectureau.com/articles/school-of-design-and-the-built-environment-curtin-university/", False),
    "wardle-dbe": ("Wardle, School of Design & the Built Environment (architect's project page)", "https://wardle.studio/projects/school-of-design-built-environment", False),
    "aia-library": ("Australian Institute of Architects, TL Robertson Library Refurbishment (2024 awards)", "https://www.architecture.com.au/archives/awards/tl-robertson-library-refurbishment-hames-sharley-and-schmidt-hammer-lassen-architects-in-association", False),
    "aia-brodie": ("Australian Institute of Architects, CRA Advanced Technology Building (now Brodie Hall Building), 2025 Enduring Architecture", "https://www.architecture.com.au/archives/awards/the-brodie-hall-building-previously-the-cra-advanced-technology-building", False),
    "aia-dap": ("Australian Institute of Architects, Curtin Design and Art Precinct, Gresley Abas (2021 awards entry)", "https://www.architecture.com.au/?p=40298", False),
    "aia-hayman": ("Australian Institute of Architects, Hayman Theatre Upgrade, With Architecture Studio (2021 awards entry)", "https://www.architecture.com.au/?p=40300", False),
    "aia-stcath": ("Australian Institute of Architects, Curtin University St Catherine's College, nettletontribe (2023 awards entry)", "https://www.architecture.com.au/archives/awards/curtin-university-st-catherines-college-nettletontribe", False),
    "aia-420": ("Australian Institute of Architects, Curtin Exchange Building 420, six degrees architects (awards entry)", "https://www.architecture.com.au/archives/awards/curtin-exchange-building-420-six-degrees-architects", False),
    "aia-bikehub": ("Australian Institute of Architects, Reading Architecture: Curtin Bicycle Hub (Emil Jonescu, 2021)", "https://architecture.com.au/archives/reading-architecture/curtin-bicycle-hub", False),
    "geyer-connect": ("ArchiPro, Curtin Connect, Perth, Geyer Design (designer's project listing)", "https://archipro.com.au/project/curtin-connect-perth-geyer-design", False),
    "doric-stadium": ("Doric Group, Curtin Stadium (builder's project page)", "https://www.doricgroup.com.au/Project/curtin-stadium", False),
    "doric-pavilion": ("Doric Group, Curtin Engineering Pavilion (builder's project page)", "https://www.doricgroup.com.au/Project/curtin-engineering-pavilion", False),
    "trcb-215": ("TRCB, Curtin University The Engineering Pavilion B215 (architect's project page)", "https://www.trcb.com.au/projects/curtin-university-the-engineering-pavilion-b215", False),
    "trcb-216": ("TRCB, Curtin University Engineering Building 216 (architect's project page)", "https://www.trcb.com.au/projects/curtin-university-engineering-building-216", False),
    "bge-215": ("BG&E, Curtin University Engineering Pavilion B215 (structural engineer's project page)", "https://bgeeng.com/projects/curtin-university-engineering-pavilion-b215/", False),
    "sth-304": ("Silver Thomas Hanley, Curtin University Building 304 (architect's project page)", "https://www.silverthomashanley.com/curtin-university-b304", False),
    "mps-305": ("MPS Architects, Curtin University Building 305 (consultant's project page)", "https://mpsarch.com.au/curtin-university-building-305", False),
    "ghd-410": ("GHD, Curtin University Medical School Building 410 (designer's project page)", "https://ghd.com/projects/curtin-university-medical-school-building-410", False),
    "georgiou-410": ("Georgiou, Curtin Medical Teaching Facility (Bld 410) (builder's project page)", "https://www.georgiou.com.au/project/curtin-university-building-410/", False),
    "site-theatres": ("SITE Architecture Studio, Theatre Precinct Feasibility, Curtin University", "https://www.sitearchitecture.com.au/theatre-precinct-feasibility-curtin-university", False),
    "mosqpedia-musallah": ("Mosqpedia, Curtin University Musallah", "https://mosqpedia.org/en/mosque/955", False),
    "buildings-json": ("Existing project dataset buildings.json (see its own sources per building)", "buildings.json", True),
}

# ---- shared text ----
VIN_DAVIES = (
    "Vincent Francis Ulick (Vin) Davies (1928-2010) was born in Wagin and was one of the first graduates of the "
    "architecture course at Perth Technical College (1950), a course shaped by William Robertson and post-war British "
    "modernism. He spent about 35 years with the State Public Works Department (PWD), rising to senior design architect. "
    "When Bentley was chosen for the new Western Australian Institute of Technology (WAIT) in 1962, Davies prepared the "
    "initial campus plan and designed WAIT's first buildings. Curtin describes his 'signature style' of brick and "
    "off-form concrete as setting the tone for later campus buildings. He later served as Executive Director of the "
    "RAIA (WA Chapter), 1989-1993. Building 303 is named after him."
)
VIN_DAVIES_SRC = ["curtin-wait-history", "archives-vin-davies", "taylor-davies"]

WAIT_BRUTALISM = (
    "The building belongs to the first generation of WAIT buildings, which inHerit describes as examples of the "
    "Brutalist style, built of formed (off-form) concrete and masonry, with terracotta tile roofs on some blocks. "
    "Brutalism, an international movement of the 1950s to 1970s associated with Le Corbusier's late work and British "
    "architects such as Alison and Peter Smithson, favoured exposed structure and raw, board-marked concrete. At WAIT "
    "this was tempered by Perth's red and liver-coloured face brick, giving a warmer, more domestic version of the style "
    "that ties the early campus together."
)
WAIT_BRUTALISM_SRC = ["inherit-14873", "curtin-wait-history"]

ERA_NOTE_INFERRED = "Style attribution is inferred from the building's date, materials visible in photos and inHerit's general description of early campus buildings. No building-specific source states it."

UNKNOWN_ARCH = "No source found naming the architect."


def P(name, lic, date, author="Orderinchaos"):
    return {"file": name, "licence": lic, "author": author, "date": date}

# licence codes
BYSA4, BY4, BYSA3, PD = "CC BY-SA 4.0", "CC BY 4.0", "CC BY-SA 3.0", "Public domain"

B = {}

def add(num, **kw):
    B[num] = kw

add("003", architect=None, description=None, style=None, photos=[])
add("004",
    facts=["Officially opened by Kim Beazley on 26 October 1997 (building plaque)."],
    fact_src=["plaques"], photos=[P("Curtin Radio 004 plaque.jpg", BYSA4, "2022-03-07")])
add("100",
    architect="The John Curtin Centre was designed by Brand, Deykin and Hay (project architects appointed 1994). The JCPML history describes a Chancellery as the northern building of the Centre, linked to the Prime Ministerial Library by the Whitlam Walk colonnade. Matching B100 (Chancellory) to that Chancellery is an inference from the name and site, not stated in the source.",
    arch_src=["jcpml-construction"],
    description="Part of the John Curtin Centre group on the western slopes of the campus. The Chancellery faces the John Curtin Centre (B200A) across a grassed court, joined by a colonnade (Whitlam Walk). Ground breaking took place on 21 October 1994 and the foundation stone was laid in November 1997.",
    desc_src=["jcpml-construction"],
    style="Late 1990s civic-institutional design: a formal axis, colonnade and court give the administrative heart of the university a ceremonial setting, in contrast to the more informal 1960s campus core.",
    style_src=[], style_note="Interpretation, not from a source.",
    photos=[P("Curtin Building 100 Whitlam Walk looking N 1.jpg", BYSA4, "2022-03-06"), P("Curtin Building 100 stairs to door.jpg", BY4, "2023-02-06"), P("Beazley Ave N from 200.jpg", BY4, "2023-12-06")])
CONNECT = dict(
    architect="Original architect not found. The Curtin Connect remodel of the existing building (about 6,200 m2) was designed by Geyer Design.",
    arch_src=["geyer-connect", "properties-connect"],
    description="Refurbished as a single student-services gateway ('one-stop shop'), unifying enquiry counters and contact points with pop-up meeting places, private consultation rooms and focus spaces, sized for about 100 enquiries a day and up to 1,000 at peak.",
    desc_src=["properties-connect", "geyer-connect"],
    style="The designer's listing calls the host building a 'striking brutalist space'. The building is one of the central brick and concrete blocks of the early WAIT campus.",
    style_src=["geyer-connect"])
add("101", **CONNECT, photos=[P("Curtin Building 101 from near 109 1.jpg", BY4, "2023-08-28"), P("Curtin Building 101 from Alcoa Court.jpg", BY4, "2023-08-28"), P("Curtin Building 101 from Charles Court.jpg", BYSA4, "2018-11-15")])
add("102", **CONNECT, photos=[P("Curtin Building 102 from near 104.jpg", BY4, "2023-09-11"), P("Curtin Building 102 front entrance.jpg", BY4, "2023-07-28"), P("Curtin building 102 from W.jpg", BYSA4, "2020-03-13")])
add("103", facts=["Likely the building facing Atkinson Forum built in 1977 (Archives); housed the University bookshop and served as a temporary library entrance during the 2020-2023 library refurbishment."], fact_src=["buildings-json", "archives-1978"],
    photos=[P("Curtin Building 103 from SE.jpg", BYSA4, "2022-02-08"), P("Curtin Building 103 from SE 2.jpg", BY4, "2023-09-23"), P("Curtin Building 103 temporary library entrance Feb 22.jpg", BYSA4, "2022-02-08")])
add("104", photos=[P("Curtin Building 104 from W.jpg", BYSA4, "2022-03-03"), P("View of Curtin 104 from Beazley.jpg", BYSA4, "2022-03-06"), P("Curtin Building 104 side accesses 2005.jpg", BYSA4, "2005-12-01")])
add("105",
    architect="Stage one: Vin Davies of the PWD, with input on the brief from Tom Oakley and L. McGrath, internal layout largely set by foundation Principal Librarian Geoffrey Allen, and furniture consultancy by Des Simpson. Davies's extension plans were modified around 1974 by Tony Brand, and stage two (1989-1991) was delivered by Brand's firm Brand, Deykin and Hay. The 2020-2023 refurbishment was by Hames Sharley and Schmidt Hammer Lassen Architects in association (builder Lendlease).\n\n" + VIN_DAVIES,
    arch_src=["lib40-1972", "lib40-1981", "archives-library", "properties-library", "aia-library"] + VIN_DAVIES_SRC,
    description="Opened by Premier John Tonkin in 1971-1972 and named for Thomas Logan Robertson (1901-1969), a key figure in founding WAIT. Built for about $2.3 million in red brick and off-form concrete, with concrete textured by Oregon formwork. As built it had five floors of about 1,700 m2 each plus a roof penthouse, seated 1,000 and held 250,000 volumes. It was the largest building on campus and was 'virtually windowless' except for level three, an austere facade that drew controversy. Inside, an arcade with three public entrances crossed level three, a luminous ceiling designed by Davies marked the entry level, and floors were colour-coded. Stage two (funded 1987, occupied November 1991) added an expanse of glazing to soften the facade and moved the main entry to level two. The 2020-2023 refurbishment ($115 million) added a seventh level (2,118 m2), doubled the number and size of windows, wrapped the building in a new skin of glazed openings and perforated weathering steel, and opened a central atrium with stepped study seating. It reopened in February 2023 with a 6 Star Green Star rating.",
    desc_src=["archives-library", "lib40-1972", "curtin-history", "lib40-1981", "properties-library", "news-library-udia", "aia-library"],
    style="inHerit names the Robertson Library among the original campus buildings that are examples of the Brutalist style. The 2023 refurbishment was explicitly framed by Curtin and the architects as preserving its 'iconic brutalist architecture' while opening it up ('connection, not collection'). It won the 2024 AIA WA Award for Sustainable Architecture, a commendation for Educational Architecture and the 2024 UDIA WA Social and Community Infrastructure Award.",
    style_src=["inherit-14873", "properties-library", "news-library-udia", "aia-library"],
    photos=[P("TL Robertson Library 2023 from NW.jpg", BY4, "2023-09-23"), P("TL Robertson Library 2023 from Henderson Court.jpg", BY4, "2023-08-28"), P("TL Robertson Library from S Atkinson.jpg", BYSA4, "2021-01-25"), P("OIC 2005 Curtin Robertson library from south.jpg", BYSA4, "2005-12-01"), P("Curtin T.L. Robertson Library (2005).jpg", PD, "2005-08-24", "Shinjiman")])
add("106", facts=["The Guild precinct courtyard had a nature garden installed around 1979-80 (Archives photographs)."], fact_src=["archives-1979"],
    photos=[P("Curtin Building 106 tavern and courtyard.jpg", BYSA4, "2018-11-15"), P("Curtin Building 106 western stairwell from carpark.jpg", BY4, "2024-10-02"), P("SJM 2005 Curtin Student Guild Complex.jpg", PD, "2005-08-24", "Shinjiman")])
for n in ["107", "110", "112", "117", "125A", "126", "127", "129A", "129C", "154", "155", "200B", "206", "306", "308", "400", "403", "405", "407", "502A", "502B", "502C", "601", "602", "603", "604", "605", "609", "611", "612", "614", "616", "619", "620"]:
    B.setdefault(n, {})
B["117"].update(facts=["Functional upgrade for campus heating and cooling plus a new facade screen echoing the library refurbishment materials, earmarked for completion December 2022."], fact_src=[])
B["117"]["fact_note"] = "From Curtin Properties 'B117 Upgrade' page (https://properties.curtin.edu.au/?p=3203), primary."
add("108",
    architect="Designed by The Buchan Group; built by National Projects WA (work began December 2009).",
    arch_src=["news-b108"],
    description="A $9 million, two-storey teaching and learning centre for occupational therapy and social work, with laboratories, a 100-seat lecture theatre, tutorial rooms and a library, and simulation spaces for clinical scenarios. Opened by Governor Ken Michael on 22 February 2011 (plaque).",
    desc_src=["news-b108", "news-b108-open", "plaques"],
    style="Contemporary institutional design. Photos show a bold red entrance element. No source discusses the design intent.",
    style_src=[], style_note="Observation from photos.",
    photos=[P("Curtin Building 108 red entrance.jpg", BYSA4, "2022-02-08"), P("Curtin Building 108 from S.jpg", BYSA4, "2022-05-07"), P("Curtin Building 108 from NE.jpg", BY4, "2023-09-23"), P("Curtin Building 108 plaque.jpg", BYSA4, "2021-12-08")])
add("109", photos=[P("Curtin Building 109 from Whitlam Walk.jpg", BYSA4, "2022-03-06"), P("Curtin Building 109 from east.jpg", BY4, "2023-08-28"), P("Curtin Building 109 from Alcoa Court.jpg", BY4, "2023-08-28")])
add("111",
    architect="Geodesic Dome (1977): Harler Dunne Group Architects. Graham Harler had been a WAIT student in the mid-1960s and designed the dome in the manner of Buckminster Fuller. Curtin Stadium (2009): architect not found; Doric Group built it under a construct-only contract.",
    arch_src=["properties-dome", "taylor-davies", "doric-stadium"],
    description="The Dome is an aluminium geodesic structure with tessellated panels and an external frame, used as a gymnasium from the late 1970s and reopened in April 2026 as a pavilion after the Dome and Stadium Precinct works. The $27 million Curtin Stadium was opened by Paralympian Priya Cooper on 23 October 2009. Its builder describes a white metallic building with a full-length covered walkway and a wide crescent-shaped arch, about 5,653 m2 enclosed, with a gym, studios, and a hall that converts between graduations (2,500 people), exams (1,000) and indoor sports courts.",
    desc_src=["properties-dome", "news-stadium", "doric-stadium", "buildings-json"],
    style="The Dome reflects the 1960s-70s enthusiasm for Buckminster Fuller's geodesic domes: lightweight, prefabricated, mathematically derived enclosures. Curtin describes the 2026 project as balancing heritage with contemporary use. The Stadium is a contemporary sports building of steel and cladding, which inHerit groups with later 'contemporary style' campus buildings.",
    style_src=["taylor-davies", "properties-dome", "inherit-14873"],
    photos=[P("Curtin Stadium dome from N.jpg", BY4, "2023-02-07"), P("Curtin Building 111 dusk from NE.jpg", BYSA4, "2022-02-05"), P("Curtin Building 111 from NW.jpg", BYSA4, "2022-01-30"), P("Curtin Building 111 from SE.jpg", BYSA4, "2022-02-09"), P("Curtin Building 111 plaque 2009.jpg", BYSA4, "2022-02-09")])
add("113",
    architect="Hobbs, Winning, Leighton and Partners were planning the field and facilities by June 1978.",
    arch_src=["archives-hockey"],
    description="Officially opened on 8 April 1979 as the first stadium of its type in the Southern Hemisphere (synthetic hockey pitches), with an administration building and seating for up to 6,000.",
    desc_src=["archives-hockey", "buildings-json"],
    photos=[P("Perth Hockey Centre 1.jpg", BYSA4, "2022-11-28"), P("Perth Hockey Centre from TDH 2022-08.jpg", BYSA4, "2022-08-17"), P("Perth Hockey Centre sunrise.jpg", BYSA4, "2022-05-06")])
KURR = [P("Kurrajong Village from E.jpg", BYSA4, "2022-03-19")]
add("114", facts=["Rotary International House was newly built for student accommodation by 1978-79 (Archives photograph)."], fact_src=["archives-1978", "buildings-json"], photos=KURR)
for n in ["118", "128", "136"]:
    add(n, photos=KURR, photos_note="General view of Kurrajong Village; this house is not individually identified in the photo.")
add("115", photos=[P("Curtin Building 115 Safer Community 1.jpg", BYSA4, "2022-11-28"), P("Curtin Building 115 Safer Community 2.jpg", BYSA4, "2022-11-28")])
add("116", photos=[P("Curtin Guild House from N 1.jpg", BYSA4, "2022-03-05"), P("Guild House via access road.jpg", BYSA4, "2021-04-22")])
add("119", photos=[P("Vickery House from E.jpg", BYSA4, "2021-08-26"), P("Vickery House admin building.jpg", BY4, "2023-04-23"), P("Vickery House units 1.jpg", BY4, "2023-04-23")])
add("135", photos=[P("Curtin res Erica Underwood House X1.jpg", BYSA4, "2022-01-30"), P("Erica Underwood stairs from Kent.jpg", BY4, "2023-04-29"), P("Curtin res Erica Underwood House entrance plaque.jpg", BYSA4, "2022-01-30")])
add("153", photos=[P("Curtin substation 153.jpg", BYSA4, "2021-01-29"), P("Curtin substation 153 night.jpg", BYSA4, "2022-02-22")])
add("200A",
    architect="Brand, Deykin and Hay were appointed project architects in 1994. Tony Brand, the firm's principal, had earlier reworked Vin Davies's library extension plans and led the library's stage two.",
    arch_src=["jcpml-construction", "lib40-1981"],
    description="Built on a two-hectare sloping site on the western side of campus. The John Curtin Prime Ministerial Library occupies mainly level 1 of a two-storey building on the south side, with exhibition space, a theatrette and the gallery on level 2. A colonnade (Whitlam Walk) links it north to the Chancellery across a grassed court, part of which was intended for a future great hall. Ground was broken on 21 October 1994 by Kim Beazley and Chancellor Harry Sorenson, and the foundation stone was laid in November 1997.",
    desc_src=["jcpml-construction"],
    style="A formal, axial composition of court and colonnade, giving the university a ceremonial western front. No source describes stylistic influences.",
    style_src=[], style_note="Interpretation, not from a source.",
    photos=[P("Curtin Building 200 JC entrance.jpg", BYSA4, "2022-04-06"), P("Curtin Building 200 street view John Curtin.jpg", BYSA4, "2021-04-22"), P("Curtin Building 200 Whitlam Walk looking S.jpg", BY4, "2023-12-07")])
add("201",
    architect="Vin Davies, PWD (designed 1969, per ArchitectureAU, a secondary source). Curtin sources credit Davies with WAIT's first buildings but do not name this one.\n\n" + VIN_DAVIES,
    arch_src=["archau-dbe"] + VIN_DAVIES_SRC,
    description="The Architecture and Planning building, opened on 26 March 1971 by H.D. Evans, Minister for Lands, Agriculture and Immigration (plaque). A long red-brick and concrete block on Sir Charles Court Promenade, with sculptures at the north entrance and the Robertson Lecture Theatres on level 4. It housed the architecture school until the move to B418 in 2022.",
    desc_src=["plaques", "archau-dbe"],
    style="inHerit singles out the Architecture Building as 'a strong example of the Brutalist architectural style' on campus.\n\n" + WAIT_BRUTALISM,
    style_src=["inherit-14873"] + WAIT_BRUTALISM_SRC,
    photos=[P("Curtin building 201 looking along S from near 213.jpg", BYSA4, "2020-03-13"), P("Curtin building 201 north entrance with sculptures 1.jpg", BYSA4, "2020-03-13"), P("Charles Court Promenade looking S from 201.jpg", BY4, "2023-08-28"), P("Curtin building 201 plaque.jpg", BYSA4, "2020-03-13")])
DAP = dict(
    architect="Original architect not found. The 2019-2021 'Relife' of the Design and Art Precinct (B202, B203, B212) was led by Gresley Abas Architects (builders Slatter Group and EMCO).",
    arch_src=["aia-dap", "properties-dap"],
    description="Studios, workshops and computer labs for animation and games, graphic design, digital design, fashion, fine art and visual culture at the southern end of Sir Charles Court Promenade. Stage one made minor upgrades to all three buildings. Stage two partly demolished B202 and rebuilt it with computer labs, an 'internal street' that doubles as a gallery, a main gallery (Project Research Space), a modelling workshop and prototyping yard, and a new arrival point at the north end.",
    desc_src=["properties-dap", "news-dap", "aia-dap"],
    style="The architects describe the originals as 1970s 'industrial' buildings with 'good bones'. The refurbishment kept that robust shed-like character.",
    style_src=["aia-dap"])
add("202", **DAP, photos=[P("Curtin Building 202 eastern end.jpg", BYSA4, "2020-06-13"), P("Curtin Building 202 front entrance.jpg", BYSA4, "2021-10-18"), P("Curtin Building 202 from creative quarter.jpg", BYSA4, "2020-06-13")])
add("203", **DAP, photos=[])
add("212", **DAP, photos=[P("Curtin building 212 from behind 202.jpg", BY4, "2024-07-27"), P("Curtin building 212 side entrance.jpg", BY4, "2024-07-27")])
add("204", facts=["Opened by the Federal Minister for Education, Kim E. Beazley, in November 1974 (plaque; Commons description gives 8 November)."], fact_src=["plaques"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 204 from NW.jpg", BY4, "2023-08-28"), P("Curtin Building 204 from 215 bridge.jpg", BYSA4, "2022-03-11"), P("Curtin Building 204 E from 314.jpg", BYSA4, "2022-08-19"), P("Plaque on Building 204.jpg", BYSA4, "2022-03-06")])
add("205", facts=["Opened by Hon. Andrew Mensaros on 6 May 1977 (plaque on the north side; the Commons caption mislabels it as Building 305)."], fact_src=["plaques"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 205 side view north 1.jpg", BY4, "2024-07-27"), P("Curtin building 205 from south (rear).jpg", BYSA4, "2021-03-08"), P("Curtin Building 205 plaque north.jpg", BY4, "2024-09-25")])
B["206"]["photos"] = [P("Curtin Building 206 side.jpg", BY4, "2024-07-27")]
add("207", photos=[P("Curtin Building 207 from SW.jpg", BYSA4, "2020-06-13"), P("Curtin Building 207 Spatial Sciences from N.jpg", BYSA4, "2021-08-17"), P("Curtin Building 207 from W.jpg", BY4, "2024-07-27")])
add("208", facts=["Housed the film and television studio by 1979 (Archives photograph)."], fact_src=["archives-1978"],
    photos=[P("Curtin Building 208 eastern facade.jpg", BYSA4, "2020-06-13"), P("Curtin Building 208 and 501 from car park.jpg", BYSA4, "2022-03-07"), P("Curtin Building 208 from cycle hub.jpg", BY4, "2024-07-27")])
add("209", photos=[P("Curtin Building 209 from E 1.jpg", BY4, "2023-08-03"), P("Curtin Building 209 from NE.jpg", BY4, "2023-08-03"), P("Curtin Building 209 from back.jpg", BY4, "2023-08-03")])
add("210", facts=["SITE Architecture Studio was engaged in July 2019 for a feasibility study of the Tim Winton and Elizabeth Jolley theatre precinct, with Rob Riley Walk and its Indigenous cultural context as design drivers. Photos show the lower entrance under renovation in December 2023."], fact_src=["site-theatres"],
    photos=[P("Curtin Building 210 - Elizabeth Jolley top entrance.jpg", BYSA4, "2022-03-07"), P("Curtin Building 210 Mallokup and lower entrance.jpg", BY4, "2023-11-16"), P("Curtin Building 210 Elizabeth Jolley plaque.jpg", BYSA4, "2018-09-27")])
add("211",
    architect=UNKNOWN_ARCH,
    description="The Centre for Aboriginal Studies building opened on 4 August 1994, opened by former Prime Minister Gough Whitlam and Noongar elder Richard 'Bulmurn' Wilkes (plaque). Its plan is circular, echoing the Centre's karda (goanna) logo curled in a circle, which stands for continuity of life, unity and equality. It is built of wood and stone, ochre in colour and naturally lit. At its heart, the Midgegooroo Meeting Place foyer holds a circular floor mosaic, inspired by a painting by Joan Martin, showing Aboriginal groups gathering around a central meeting place.",
    desc_src=["plaques", "karda-building", "archives-cas"],
    style="The Centre describes the circular design as functioning as 'a model of Aboriginal self-determination'. The building draws on Aboriginal symbolism and earthy natural materials, standing apart from the rectilinear brick and concrete of the surrounding campus.",
    style_src=["karda-building"],
    photos=[P("Curtin Building 211 entrance.jpg", BYSA4, "2022-03-07"), P("Curtin Building 211 along side.jpg", BYSA4, "2022-03-07"), P("Curtin Building 211 foyer from above.jpg", BYSA4, "2022-04-07"), P("Curtin Building 211 plaque Whitlam 1994.jpg", BYSA4, "2022-03-07")])
add("213", facts=["The 200-seat lecture theatre was named and officially opened by author and Curtin graduate Tim Winton in November 2009."], fact_src=["news-winton"],
    photos=[P("Curtin Building 213 from above 1.jpg", BYSA4, "2022-03-23"), P("Curtin Building 213 lower entrance.jpg", BYSA4, "2020-06-13"), P("Curtin Building 213 from below.jpg", BYSA4, "2022-11-09")])
add("215",
    architect="TRCB (architect's own project page). Structural engineer BG&E. Built by Doric Group (construct only).",
    arch_src=["trcb-215", "bge-215", "doric-pavilion"],
    description="A $12 million, three-level multipurpose pavilion completed in September 2010 as the first stage of the Engineering Precinct masterplan, sited between two existing buildings and linked by a suspended walkway. A triple-height atrium sits beside the floors, and a 19 x 17 m exhibition space is roofed by three bow-string trusses of glulam timber with steel flitch plates and stainless steel tension rods. An expressive steel diagrid braces the atrium glazing and replaced several concrete shear walls, and the floors are post-tensioned to reduce concrete. It was the university's first building rated 5 Star Green Star (as designed).",
    desc_src=["trcb-215", "bge-215", "doric-pavilion", "buildings-json"],
    style="Conceived as a 'building as teaching instrument': structure and services are exposed so students can learn engineering from the building itself. This reflects the 2000s Australian interest in sustainable, demonstrative 'living lab' buildings.",
    style_src=["trcb-215", "bge-215"],
    photos=[P("Curtin Building 215 from SE.jpg", BY4, "2024-04-15"), P("Curtin Building 215 from NW.jpg", BY4, "2024-04-15"), P("Curtin Building 215 from side.jpg", BYSA4, "2022-03-07")])
add("216",
    architect="TRCB (architect's own project page).",
    arch_src=["trcb-216"],
    description="Stage two of the engineering precinct, presented by the architect as a new gateway to it: about 2,500 m2 over four floors, $14.3 million, dated 2012. Each floor plate can be reconfigured, and new pedestrian links opened up underused spaces.",
    desc_src=["trcb-216", "buildings-json"],
    photos=[P("Curtin Building 216 from Charles Court.jpg", BYSA4, "2022-03-07"), P("Curtin Building 216 from N.jpg", BYSA4, "2022-03-07"), P("Curtin Building 216 Innovation.jpg", BYSA4, "2018-09-27")])
add("217",
    architect="Coniglio Ainsworth Architects with Place Laboratory (invited in 2015).",
    arch_src=["aia-bikehub", "buildings-json"],
    description="A semi-subterranean bicycle hub with secure storage and end-of-trip facilities in the Creative Quarter. Its green roof insulates the building and doubles as a terrace for outdoor lectures, screenings and seating. The roof curves to respond to Sir Charles Court Promenade, and a single external concrete column sweeps from ground to roof.",
    desc_src=["aia-bikehub"],
    style="Designed as a 'counterpoint' to its neighbours and so that the roof would be more than 'just another roof to look down on'. It won the 2020 AIA WA Jeffrey Howlett Award for Public Architecture and was selected for the 2019-2020 Amsterdam Bicycle Architecture Biennale.",
    style_src=["aia-bikehub"],
    photos=[P("Curtin Building 217 cycle hub.jpg", BY4, "2024-07-27")])
add("300", photos=[P("Curtin Building 300 from Hayman Rd.jpg", BY4, "2024-05-22"), P("Curtin Building 300 west side looking N.jpg", BYSA4, "2018-09-09")])
add("301", style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note="inHerit names 'Physics Buildings' among the Brutalist originals; matching them to B301 (Physical Sciences) is an inference.",
    photos=[P("Curtin Building 301 from SW.jpg", BYSA4, "2018-09-27"), P("Curtin Building 301 from HC.jpg", BYSA4, "2022-07-31")])
add("302",
    architect="Original architect not found (1960s). The Hayman Theatre upgrade was designed by With Architecture Studio.",
    arch_src=["aia-hayman"],
    description="A free-standing 1960s building of board-marked in-situ concrete. The upgrade turned two obsolete lecture theatres into a performance venue for experimental and Fringe work, added a foyer, bar, ticketing, storage and offices, a ramp to the auditorium, level stage access for performers including wheelchair users, and an all-gender ablution block described as the first in WA. New parts are a steel frame clad in fibre-cement panels chosen to match the original concrete, tied together by a gold band of floor tiles and ceiling paint.",
    desc_src=["aia-hayman"],
    style="The architects describe the original as brutalist and set out to respect that language while improving universal access.",
    style_src=["aia-hayman"],
    photos=[P("Curtin Building 302 Hayman entrances 2021.jpg", BYSA4, "2021-01-25"), P("Hayman Theatre from E.jpg", BYSA4, "2020-11-28"), P("Curtin Building 302 Hayman Theatre from Henderson Court.jpg", BYSA4, "2018-11-30")])
add("303",
    architect="Original architect not stated in sources (the building is named after Vin Davies, PWD architect of WAIT's first buildings). The 2009-10 refurbishment was by MPS Architects.\n\n" + VIN_DAVIES,
    arch_src=["buildings-json"] + VIN_DAVIES_SRC,
    description="A 1960s building around a central courtyard, home to the Department of Mathematics in the 1970s (Archives photograph). A microscopy facility for the School of Applied Chemistry opened here on 19 February 1999 (plaque).",
    desc_src=["archives-wait-photos", "plaques", "buildings-json"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 303 Henderson entrance.jpg", BYSA4, "2021-01-25"), P("Curtin Building 303 - central courtyard.jpg", BYSA4, "2018-09-09"), P("Curtin Building 303 from L6 library.jpg", BYSA4, "2020-11-16")])
add("304",
    architect="Silver Thomas Hanley (architect's own page: 'led the design and delivery'). Built by Doric. Stantec appears to have provided building services engineering.",
    arch_src=["sth-304", "news-b304-topping"],
    description="A $46 million, 3,918 m2 research facility for the Centre for Crop and Disease Management, co-funded with the GRDC. Topped out in October 2015 and opened by Agriculture Minister Mark Lewis on 7 December 2016. Three storeys of physical containment (PC2 and PC3) laboratories, with the quarantine labs on the top floor, a large light-filled atrium with an integrated coloured-glass artwork, floor-to-ceiling windows that put 'science on display', controlled growing areas and a level 4 terrace.",
    desc_src=["news-b304-open", "news-b304-topping", "properties-b304", "sth-304", "plaques"],
    style="Curtin describes a balance between 'high-level containment functionality and architectural style'. The 'science on display' idea, with glazed labs facing public space, is a common theme of 2010s research buildings.",
    style_src=["news-b304-open", "properties-b304"],
    photos=[P("Curtin building 304 main view.jpg", BYSA4, "2018-08-15"), P("Curtin Building 304 at night.jpg", BYSA4, "2022-03-22"), P("Curtin building 304 plaque.jpg", BYSA4, "2018-08-23")])
add("305",
    architect="Original architect not found (1960s Chemistry building). MPS Architects scoped and documented the 2010-2012 refurbishment (its page describes engineering services).",
    arch_src=["mps-305", "news-chiri"],
    description="Originally the Chemistry building, one of WAIT's 1960s buildings. A two-year, $35 million refurbishment turned it into the Curtin Health Innovation Research Institute (CHIRI) Biosciences Research Precinct, opened by Prime Minister Julia Gillard on 5 September 2012. Ground floor: a 'Model Pharmacy' teaching space. First floor: consulting rooms. Second floor: 24 instrumentation suites and labs for 100 researchers. Eco-friendly features include rainwater harvesting and efficient air conditioning and lighting.",
    desc_src=["news-chiri", "mps-305"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 305 from W.jpg", BYSA4, "2020-06-23"), P("Curtin Building 307 and 305 from NW.jpg", BYSA4, "2021-01-25")])
B["306"]["photos"] = [P("Curtin Buildings 306 and 308 from Hayman.jpg", BY4, "2023-04-23")]
B["308"]["photos"] = [P("Curtin Buildings 306 and 308 from Hayman.jpg", BY4, "2023-04-23")]
add("307", photos=[P("Curtin Building 307 from W.jpg", BYSA4, "2021-01-25"), P("Curtin Building 307 from S.jpg", BYSA4, "2022-03-31"), P("Curtin Building 307 courtyard.jpg", BYSA4, "2022-03-31")])
add("309", photos=[P("Curtin Building 309 from north-east.jpg", BYSA4, "2018-09-14"), P("Curtin Building 309 from N 2.jpg", BYSA4, "2021-01-30"), P("Curtin building 309 plaque.jpg", BYSA4, "2018-09-01")])
add("310", photos=[P("Curtin Building 310 2022.jpg", BYSA4, "2022-09-14"), P("Curtin Building 310 from 404.jpg", BYSA4, "2021-10-20")])
add("311", facts=["Applied Sciences building, opened by the Commonwealth Minister for Education, Wal Fife, on 26 July 1980 (as read from the plaque photo; the Commons caption says 26 June 1980)."], fact_src=["plaques"],
    photos=[P("Curtin Building 311 south entrance.jpg", BYSA4, "2021-01-30"), P("Curtin Building 311 side entrance.jpg", BYSA4, "2021-03-10"), P("Curtin Building 311 plaque 1980.jpg", BYSA4, "2021-01-30")])
add("312", facts=["Geology building, opened by Minister John Dawkins on 15 June 1990 (plaque)."], fact_src=["plaques"],
    photos=[P("Curtin Building 312 from NE.jpg", BYSA4, "2021-01-30"), P("Curtin Building 312 from SE.jpg", BYSA4, "2021-01-30"), P("Curtin Building 312 plaque 1990.jpg", BYSA4, "2021-01-30")])
add("314", photos=[P("Curtin Building 314 angle front 2024-07.jpg", BY4, "2024-07-12"), P("Curtin Building 314 forecourt from side.jpg", BY4, "2023-11-20"), P("Curtin building 314 at night.jpg", BYSA4, "2018-08-16")])
add("316",
    architect="Grimshaw with GHD Design; landscape by Aspect Studios.",
    arch_src=["buildings-json"],
    description="Under construction, due 2027: a research and teaching building of about 20,000 m2 (other sources say over 22,000 m2), six storeys, with dry and PC2 labs, teaching labs for up to 380 students, a level for the WA School of Mines and the relocated John de Laeter Centre. Solar powered and targeting 6 Star Green Star, with open planning, extensive glass ('science on display') and an atrium stair.",
    desc_src=["properties-b316", "buildings-json"],
    style="Curtin states the design is meant to complement the campus's brutalist architecture.",
    style_src=["properties-b316"],
    photos=[P("Curtin Building 316 construction 2024-08 from 314 1.jpg", BY4, "2024-08-29"), P("Curtin Building 316 construction 2024-08 from 314 2.jpg", BY4, "2024-08-23")])
add("401", facts=["Opened by the Minister for Education, T.D. Evans, on Friday 17 November 1972 (plaque)."], fact_src=["plaques"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 401 from Atkinson.jpg", BYSA4, "2021-01-25"), P("Curtin Building 401 front entrance.jpg", BYSA4, "2022-03-31"), P("Curtin Building 401 plaque.jpg", BY4, "2023-10-02")])
add("402",
    architect="Probably Cameron, Chisholm and Nicol (inHerit lists the firm for a 'School of Business and Administration'; the match to B402 is inferred).",
    arch_src=["buildings-json", "inherit-14873"],
    description="Opened in 1975 after two years of construction, the Business and Administration building was the largest yet completed on campus: nine floors for 1,000 students.",
    desc_src=["archives-1975"],
    style=WAIT_BRUTALISM, style_src=WAIT_BRUTALISM_SRC, style_note=ERA_NOTE_INFERRED,
    photos=[P("Curtin Building 402 from NE.jpg", BYSA4, "2021-01-18"), P("Curtin Building 402 south side.jpg", BYSA4, "2021-01-25"), P("Curtin Building 402 entrance.jpg", BYSA4, "2022-03-02")])
B["400"]["photos"] = [P("Curtin building 400 from 408.jpg", BYSA4, "2018-09-10")]
B["403"]["photos"] = [P("Curtin Building 403 from SW.jpg", BYSA4, "2021-01-25"), P("Curtin Building 403 Ken Hall 1.jpg", BYSA4, "2018-11-15")]
add("404", photos=[P("Curtin Building 404 side.jpg", BYSA4, "2021-10-21"), P("Curtin Building 404 1.jpg", BYSA4, "2021-01-19"), P("Curtin Building 404 plaque.jpg", BYSA4, "2021-01-19")])
B["407"]["photos"] = [P("Curtin Building 407 north side from E.jpg", BYSA4, "2021-01-25"), P("Curtin building 407 from CC.jpg", BYSA4, "2020-11-16")]
add("408", facts=["Officially opened by the Governor-General, Michael Jeffery, on 10 June 2005 (plaque). Redevelopment under way in 2026."], fact_src=["plaques", "buildings-json"],
    photos=[P("Curtin Building 408 east at night.jpg", BYSA4, "2020-07-02"), P("Curtin Building 408 Lance Twomey entrance.jpg", BYSA4, "2020-06-23"), P("Curtin building 408 plaque.jpg", BYSA4, "2021-01-19")])
add("410",
    architect="GHD (GHD Design). Built by Georgiou (contract July 2014, $40 million).",
    arch_src=["ghd-410", "georgiou-410", "buildings-json"],
    description="A five-storey, 6,350 m2 building on a triangular site, completed 2016 and opened by Premier Colin Barnett in 2017. The mass follows the east and south boundaries with a dramatic cantilever over the main entry at the apex, and the north-west facade curves around a courtyard. Curved precast panels of coloured concrete with vertical shading fins form a facade Curtin says was 'inspired by a DNA fingerprint'. A large atrium links all five levels to encourage walking. Exposed in-situ concrete beams are textured to match neighbouring buildings.",
    desc_src=["properties-b410", "ghd-410", "georgiou-410", "plaques"],
    style="Contemporary expressive form (the DNA motif and cantilever), but the builder notes the textured concrete was chosen to match nearby buildings, keeping a dialogue with the campus's brutalist core.",
    style_src=["properties-b410", "georgiou-410"],
    photos=[P("Curtin Building 410 at night from N.jpg", BYSA4, "2022-02-08"), P("Curtin Building 410 from 108.jpg", BY4, "2023-09-12"), P("Curtin Building 410 and 418 from University Blvd.jpg", BYSA4, "2022-05-06"), P("Curtin Building 410 post with plaque.jpg", BYSA4, "2021-06-28")])
add("418",
    architect="Wardle (John Wardle Architects), design architect and principal consultant; team including John Wardle, Stefan Mee and Meaghan Dwyer. Consulting architect Christou Design Group; builder Lendlease; landscape Realm Studios.",
    arch_src=["archau-dbe", "wardle-dbe", "buildings-json"],
    description="A five-storey, 18,065 m2 building completed in February 2022 and arranged around an external courtyard, giving thin floor plates with light and views often in two directions. An internal 'blue carpet' circulation space runs through all levels with pin-up surfaces for crits. The ground floor (makerspace, collaboration hub, exhibition space) is porous and street-like. About 20 percent of the area is for industry tenants. The integrated artwork 'Winin Katidjin Bilya' by Kamsani Bin Salleh with Noongar Elders depicts the Living Knowledge River, and a foyer work is by Janet Laurence.",
    desc_src=["archau-dbe", "wardle-dbe", "news-exchange-art", "buildings-json"],
    style="Designed as a 'living laboratory' and teaching tool, continuing a line of JWA architecture schools (Kaurna Building, Adelaide 2006; Melbourne School of Design 2015). Biophilic planting, visible energy metering and shared precinct services support a 6 Star Green Star rating. It won the 2023 AIA WA Hillson Beasley Award for Educational Architecture plus awards for Interior and Sustainable Architecture.",
    style_src=["archau-dbe", "wardle-dbe"],
    photos=[P("Curtin Building 418 from Koorliny.jpg", BYSA4, "2022-02-17"), P("Curtin Building 418 from E.jpg", BYSA4, "2022-02-17"), P("Curtin Building 418 part of facade.jpg", BYSA4, "2022-02-17")])
add("420",
    architect="six degrees architects (design team listed by the AIA includes Peter Malatt and Simon O'Brien). Developer Live in Learning.",
    arch_src=["aia-420", "buildings-json"],
    description="A 10-level mixed-use building completed at the end of 2021, with the Nesuto Curtin boutique hotel, Zamia Apartments, Curtin College and ground-floor retail beside Curtin Central bus station.",
    desc_src=["aia-420", "news-exchange-update"],
    style="The architects present it as a 'city of innovation' that mimics the organic growth of a city. Its parts are expressed in red brick, textured concrete and metal sunscreens, materials chosen as familiar to the campus. Described as one of WA's first transit-oriented developments.",
    style_src=["aia-420"],
    photos=[P("Nesuto Curtin Hotel from W.jpg", BYSA4, ""), P("Curtin Zamia Apartments from E.jpg", BYSA4, ""), P("Beazley Ave N through Exchange 2023.jpg", BYSA4, "2023-01-19")],
    photos_note="Licence for the first two not yet checked individually; the Nesuto/Zamia category on Commons is CC BY-SA 4.0 by the same photographer. Verify before use.")
add("431",
    architect="Not individually confirmed (Exchange Stage 01 contributing architects: Wardle, nettletontribe, six degrees; precinct architect Christou Design Group).",
    arch_src=["buildings-json"],
    description="UniLodge's 10-storey, 517-bed self-catered hall of residence in the Exchange precinct, completed at the end of 2021.",
    desc_src=["news-exchange-res", "news-exchange-update"],
    photos=[P("Twin Dolphin Hall from NW.jpg", BYSA4, "2022-05-06"), P("Twin Dolphin Hall from 420 1.jpg", BYSA4, "2022-01-27"), P("Twin Dolphin Hall looking up from Beazley 2021-11.jpg", BYSA4, "2021-11-12")])
add("433",
    architect="nettletontribe (design leads Glen Mallett and Voy Taskovski; project director Trevor Hamilton). Builder ProBuild; landscape Realm.",
    arch_src=["aia-stcath"],
    description="A 407-room catered residential college completed at the end of 2021, with a mix of self-contained and dorm-style rooms grouped as singles or 'family' clusters, plus common areas.",
    desc_src=["news-exchange-res", "aia-stcath"],
    style="The architects cite the banksia as inspiration: undulating balcony balustrades recall the Perth landscape, and interior materials and colours draw on WA native flora.",
    style_src=["aia-stcath"],
    photos=[P("St Catherine's College from NE.jpg", BYSA4, ""), P("St Catherine's from SW.jpg", BYSA4, ""), P("St Catherine's entrance night.jpg", BYSA4, "")],
    photos_note="Licence inferred from the Commons category (photographer's usual CC BY-SA 4.0). Verify before use.")
add("500",
    architect="Not stated in sources found.",
    description="The $116 million Resources and Chemistry Precinct, opened by Premier Colin Barnett on 13 November 2009, with exactly 100 laboratories (ten for teaching), funded with BHP Billiton, the State and Federal governments. Curtin says it incorporates art into the core of its design, with interactive 'electro-art'. It is prominent from the Manning Road entry.",
    desc_src=["news-rcp", "news-rcp-art", "inherit-14873"],
    style="inHerit cites the precinct as an example of the later 'contemporary' campus buildings in prefabricated concrete, curtain walling and steel.",
    style_src=["inherit-14873"],
    photos=[P("Curtin Building 500 from Manning Rd.jpg", BY4, "2024-10-09"), P("Curtin Building 500 from SW.jpg", BY4, "2024-10-09"), P("ChemCentre-Building-Exterior-25.jpg", BYSA4, "2019-04-08", "CCcomms")])
add("501", photos=[P("Curtin building 501 back from E.jpg", BY4, "2024-07-27")])
for n, f in [("502A", "Curtin Building 502A.jpg"), ("502B", "Curtin Building 502B and 502C.jpg"), ("502C", "Curtin Building 502C.jpg")]:
    B[n]["photos"] = [P(f, BY4, "2023-08-03" if n == "502A" else "2023-09-28")]
add("510",
    description="A secondary listing (Mosqpedia) describes a recently built, minimalist musallah of about 570 m2 in black-painted corrugated cladding, with separate prayer halls, wudu facilities and capacity for 100, replacing an older prayer room.",
    desc_src=["mosqpedia-musallah"], photos=[])
add("610",
    architect="Forbes and Fitzhardinge (Forbes & Fitzhardinge Woodland), designed mid-1980s for CRA.",
    arch_src=["inherit-02021", "aia-brodie", "buildings-json"],
    description="Built as the CRA Advanced Technical Development building in Technology Park. The laboratory block sits between stone masonry 'bookends' to east and west, with full-height sunscreened glazing to north and south bracing a light curtain wall. The structure gives open-plan labs with a deep ceiling void for services.",
    desc_src=["aia-brodie", "inherit-02021"],
    style="An early passive-solar laboratory building driven by 'simple geometry' and clear expression of structure and programme, in the late-modern high-tech manner. Awards: RAIA WA award (1990), special mention in the 1991 International R&D Laboratory Awards, Triennial Architecture Medal (1993), RAIA WA Architecture Medal (1994) and the 2025 Richard Roach Jewell Award for Enduring Architecture. The 2025 jury called it one of the finest examples of its era in Australia.",
    style_src=["inherit-02021", "aia-brodie"],
    photos=[P("Curtin Building 610 from BH-Turner.jpg", BYSA4, "2022-11-28"), P("Curtin Building 610 1.jpg", BYSA4, "2022-11-28"), P("Curtin Building 610 2.jpg", BYSA4, "2022-11-28")])
add("613",
    architect="Not confirmed. The 1999 Parliamentary Public Works Committee report on the CSIRO centre at Technology Park took evidence from Peter Christou of Christou Casella and Jee Architects, which suggests that firm designed it. This was not verified in the report's verbatim text.",
    arch_src=["aph-pwc-1999"],
    description="The Australian Resources Research Centre (ARRC), opened in 2001 for CSIRO's Exploration and Mining and Petroleum Resources divisions and Curtin's Department of Exploration Geophysics, with $35 million from the State. The 1999 Public Works Committee report describes a complex of about 14,700 m2 gross (6,500 m2 research and labs, 5,200 m2 process bays, 3,000 m2 public facilities) on a sloping site, with a connecting gallery as the heart of the centre: a three-level staff space under overhead glazing. The design aimed for long-term flexibility and simple maintenance. Linking this report to ARRC is an inference (same programme, site and funding).",
    desc_src=["aph-pwc-1999", "wa-arrc-2000", "buildings-json"],
    photos=[])
add("614", photos=[P("Curtin Building 614 Curtin Corrosion Centre 1.jpg", BYSA4, "2022-11-28")])
B["602"]["photos"] = [P("BTP Enterprise U4 Curtin HDR entrance.jpg", BYSA4, "2022-11-28"), P("BTP Enterprise U4 Curtin HDR 1.jpg", BYSA4, "2022-11-28")]
