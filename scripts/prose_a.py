"""Per-building prose, part A (buildings 003-217). Citation tokens {source-id}; {bg} = background knowledge."""

UNKNOWN = ("No published source consulted for this draft names the architect or gives a date of construction. "
           "The Curtin Archives hold a large collection of architectural plans that is not yet online, and it is the most likely place to settle both questions {buildings-json}.")

PWD_PROBABLE = ("No published source names the architect of this building. Its brick and concrete construction and its place in the campus core suggest that it belongs to the WAIT era, "
                "whose first buildings were designed by Vin Davies of the Public Works Department (PWD) {curtin-wait-history}{slwa-1965}. "
                "It was therefore probably designed by or under the PWD, but this is an inference from its materials and position, and it should be checked against the Curtin Archives' architectural plans collection {buildings-json}.")

DAVIES_BIO = ("Vincent Francis Ulick (Vin) Davies (1928-2010) was born in Wagin and belonged to the first class to graduate from the architecture course at Perth Technical College, in 1950 {taylor-davies}{archives-vin-davies}. "
              "The course had been shaped by William Robertson, whose links with the Modern Architectural Research (MARS) Group carried the ideas of British and European modernism to Perth {taylor-davies}. "
              "Davies spent some 35 years with the State Public Works Department, rising to senior design architect, and worked on projects as varied as the R&I Bank tower in Barrack Street (1958) and technical school buildings in Subiaco {taylor-davies}. "
              "When Bentley was chosen for the new Western Australian Institute of Technology in 1962, he prepared the first campus plan and designed its initial buildings, and he regarded WAIT as the most rewarding project of his career {curtin-wait-history}{archives-vin-davies}{taylor-davies}. "
              "Curtin credits him with a \"bold signature style\" of brick and off-form concrete that set the tone for the campus {archives-vin-davies}. "
              "He was made a Fellow of the RAIA in 1974 and served as Executive Director of its WA Chapter from 1989 to 1993 {taylor-davies}.")

P = {}

P["003"] = dict(
    lede="The Early Learning Centre provides childcare on the southern side of the main campus.",
    architect=UNKNOWN,
    building="The Early Learning Centre is a childcare facility serving staff, students and the local community {buildings-json}. No openly licensed photograph of it has been found, and no published account of its design or history was located for this draft.",
    context="Childcare centres became a common part of Australian university campuses from the 1970s onward, as universities responded to the growing number of students and staff with young children {bg}. Such buildings are usually single-storey and domestic in scale, organised around secure outdoor play areas, and their design is governed as much by regulation and supervision as by architectural intention {bg}.",
    groups=["services"])

P["004"] = dict(
    lede="Building 004 is the home of Curtin FM, the community radio station that began on campus in the 1970s.",
    architect=UNKNOWN,
    building="Curtin FM traces its origins to the station 6NR, which went to air for the first time on 16 October 1976 when the WAIT Chairman declared it open {archives-1976}. The present building was officially opened by Kim Beazley on 26 October 1997, as recorded on a plaque at the entrance {plaques}. Curtin's history timeline records 6NR, established in 1976, as Western Australia's first community radio station, later renamed Curtin FM {curtin-history}. The building houses the station's studios and offices {buildings-json}.",
    context="Radio studios impose demanding technical requirements, including acoustic isolation, controlled reverberation and dense cabling, and their architecture tends to be inward-looking, with heavy masonry walls and few openings {bg}. A late-1990s building on the campus edge, Building 004 belongs to the period in which Curtin's architecture moved from the raw concrete of the WAIT years toward a more modest, brick-based vocabulary {bg}.",
    groups=["late20"])

P["100"] = dict(
    lede="The Chancellery forms the northern half of the John Curtin Centre, the ceremonial western front of the campus built between 1994 and 1998.",
    architect="The John Curtin Centre was designed by the Perth practice Brand, Deykin and Hay, appointed as project architects in 1994 {jcpml-construction}. The firm was formed in 1981 by Tony Brand (1932-2025), Sydney (Syd) Deykin (1935-2024) and Douglas Hay {taylor-brand}{taylor-deykin}. Brand had trained at Perth Technical College in the 1950s, was a partner in Forbes and Fitzhardinge from 1964, and with Gus Ferguson designed the Hale School Memorial Hall (1961), described as the first building in Australia finished entirely in off-form concrete {taylor-brand}. Deykin had studied architecture at WAIT from 1968 before completing his degree at the University of Western Australia {taylor-deykin}. The firm's 1996 design for the John Curtin Centre won an RAIA award in 1998 {taylor-deykin}. The JCPML history describes the Chancellery as the northern building of the Centre; identifying it with Building 100 is an inference from its name and position {jcpml-construction}.",
    building="The John Curtin Centre occupies a two-hectare site on the sloping western side of the campus {jcpml-construction}. Its plan is formal and axial. The Prime Ministerial Library and gallery lie to the south, the Chancellery to the north, and between them a grassed court is framed by a long colonnade, Whitlam Walk, part of which was reserved for a future great hall {jcpml-construction}. Ground was broken on 21 October 1994, and the foundation stone was laid in November 1997 {jcpml-construction}. The Chancellery houses the University's senior administration together with the Research Office and the Australian Centre for Student Equity and Success {buildings-json}. Photographs show the colonnade as a sequence of deep, square-cut openings in red face brick, receding in perspective toward the library {bg}.",
    context="The John Curtin Centre is the most explicitly civic composition on the campus. Its axis, court and colonnade recall the formal quadrangles of older universities and the planned capitals of the twentieth century, and they give a young institution, only recently named after a prime minister, a setting for ceremony and memory {bg}. In its symmetry and its dignified, slightly abstracted brickwork it reflects the contextual modernism of the 1990s, which sought monumentality without resorting to the raw concrete of the WAIT years {bg}{taylor-brand}. Curtin's own history credits the Centre with introducing a signature \"red brick\" architectural style to the University {curtin-history}.",
    groups=["late20"])

CONNECT_ARCH = "No published source names the architect of the original building. It belongs to the central group of early WAIT buildings, which were designed by or under the Public Works Department (PWD), so a PWD design is likely but unconfirmed {curtin-wait-history}. The interior was remodelled for the Curtin Connect project by Geyer Design, an interior design and workplace practice, as part of a 6,200 m2 transformation that also involved Building 102 {geyer-connect}{properties-connect}."
P["101"] = dict(
    lede="Building 101 is one of the central administrative buildings of the original WAIT campus, now home to the Research Office and student engagement staff.",
    architect=CONNECT_ARCH,
    building="Building 101 stands at the heart of the campus, between the Robertson Library and Building 109, facing Alcoa Court and Sir Charles Court Promenade {buildings-json}. Photographs show a two- to three-storey block whose red-brick end walls frame a long elevation of grey vertical cladding and continuous bands of glazing, the result of later refurbishment over an earlier structure {bg}. In the Curtin Connect project its interior was remodelled for student engagement staff working alongside the new student services hub in Building 102 {buildings-json}{properties-connect}.",
    context="The building shows how the WAIT-era core has been updated in layers. Its brick end walls belong to the campus's original language, while the lightweight cladding and generous glazing of the refurbished facades reflect the more open, transparent expectations of present-day administrative and student-facing space {bg}.",
    groups=["wait"])

P["102"] = dict(
    lede="Building 102 houses Curtin Connect, the University's single gateway for student services, inside one of the central buildings of the WAIT campus.",
    architect=CONNECT_ARCH,
    building="Curtin Connect brought together the University's many enquiry counters and contact points into one place {properties-connect}. Geyer Design planned it as a \"one-stop shop\" and a dynamic arrival gateway, with pop-up meeting places, private consultation rooms and focus spaces, sized for about 100 enquiries a day and up to 1,000 at peak times such as orientation {geyer-connect}. Photographs show a broad flight of steps rising to an entrance canopy carried on slender columns, with a decorative perforated screen across the upper facade {bg}.",
    context="Geyer Design described the host building as a \"striking brutalist space\" {geyer-connect}. The project is a characteristic example of the adaptive reuse of the WAIT-era core: the heavy original structure has been retained, while new screens, signage and interiors give the building a public, welcoming face suited to its role as the front door to student services {bg}.",
    groups=["wait", "contemporary"])

P["103"] = dict(
    lede="Building 103, now the Think Space, is a low pavilion facing Atkinson Forum that has served as bookshop, Guild emporium and temporary library entrance.",
    architect=PWD_PROBABLE,
    building="The Curtin Archives record a building facing Atkinson Forum built in 1977, which is likely Building 103 {buildings-json}. In the late 1970s it housed the Guild Emporium and the university bookshop, and Archives photographs of 1978-79 show students outside it and the clean-up after a flood in the bookshop {archives-1978}. During the 2020-23 refurbishment of the Robertson Library it served as the library's temporary entrance, and today it is the Think Space, a student hub {buildings-json}. Photographs show a single-storey pavilion with a flat roof carried on a colonnade of slender columns, opening onto lawns and outdoor seating {bg}.",
    context="With its flat roof and open colonnade, Building 103 is one of the lighter, more pavilion-like buildings of the WAIT core. It frames Atkinson Forum, one of the campus's principal outdoor rooms, and shows how the Brutalist campus plan relied on a hierarchy of courts and covered edges as much as on its larger blocks {bg}.",
    groups=["wait"])

P["104"] = dict(
    lede="Building 104 is a low food and retail pavilion in the central campus, home to the Common Ground Cafe.",
    architect=UNKNOWN,
    building="Building 104 accommodates food and retail outlets, including the Common Ground Cafe {buildings-json}. Photographs show a low pavilion of face brick with a broad hipped roof of terracotta tiles and deep eaves, set behind a circular planted garden, with a view along Beazley Avenue {bg}. A 2005 photograph shows its side entrances before more recent changes {buildings-json}.",
    context="Its pitched tile roof and domestic proportions link Building 104 to the Guild precinct next door and distinguish it from the flat-roofed teaching blocks. inHerit notes that terracotta tile roofs were part of the original campus palette {inherit-14873}, and buildings such as this show the softer, more domestic side of WAIT's architecture {bg}.",
    groups=["wait"])

P["105"] = dict(
    lede="The T.L. Robertson Library, opened in 1972, is the largest and most celebrated of the WAIT buildings and the clearest expression of the campus's Brutalist origins.",
    architect=("The first stage of the library was designed by Vin Davies of the Public Works Department, who had already prepared the campus plan and its first buildings {lib40-1972}{archives-library}. "
               "Tom Oakley of the PWD and L. McGrath of the State Education Department's Library Branch contributed to the specifications, the foundation Principal Librarian Geoffrey Allen largely determined the internal layout, and Des Simpson of WAIT's Department of Art and Design advised on furniture {lib40-1972}. "
               "Davies's plans for a second stage were modified around 1974 by Tony Brand, then a partner of Forbes and Fitzhardinge, and the extension finally built in 1989-91 was delivered by Brand's later firm, Brand, Deykin and Hay {lib40-1981}{taylor-brand}. "
               "The 2020-23 refurbishment was designed by Hames Sharley, a Perth practice, in association with the Danish firm Schmidt Hammer Lassen Architects, known internationally for library design, and was built by Lendlease {properties-library}{aia-library}{bg}.\n\n" + DAVIES_BIO),
    building=("The library is named after Dr Thomas Logan (Blue) Robertson (1901-1969), Director-General of Education from 1951 to 1966, a key figure in the founding of WAIT and chairman of its Interim Council until his death {archives-robertson}{archives-library}. He was the first head of the Education Department to stress the importance of school libraries, which made the naming especially apt {archives-robertson}. "
              "Work began early in 1970, and the $2.3 million building was opened by Premier John Tonkin on 16 September 1972 {archives-library}{lib40-1972}. (Curtin's history timeline and the Archives' profile of Robertson both give 1971, the timeline pairing the library's opening with that of the Computer Centre {curtin-history}{archives-robertson}. The library's own histories and the Archives' account of the building date the official opening to 16 September 1972. This conflict between Curtin sources is unresolved.) "
              "Planned for an Institute of 15,000 students, it was conceived as a building of up to seven storeys to be built in two stages on a constrained central site {lib40-1972}. "
              "The first stage had five floors of about 1,700 m2 each and a roof penthouse for plant, seated 1,000 readers and held 250,000 volumes, making it the largest building on the campus {lib40-1972}. "
              "It was built of red brick and off-form concrete, the concrete textured by Oregon timber formwork, with mountain ash used for structural timber and Tasmanian oak for demountable partitions {lib40-1972}. "
              "Stairs, lifts and services were gathered at the north and south ends, leaving open floors that could be rearranged as the collection grew {lib40-1972}{archives-library}.\n\n"
              "The exterior was almost windowless except on level three, an \"unquestionably austere\" facade that provoked controversy {lib40-1972}. Inside, the effect was warmer. "
              "Three public entrances led into an arcade across level three, with the Bookmark coffee shop, administration and lockers; Davies designed a luminous ceiling for the entry level; each floor had its own colour; and much of the furniture was made in Western Australia by Charles Catt and Son in Tasmanian oak, Fijian sandalwood and teak {lib40-1972}.\n\n"
              "Commonwealth funding for the long-delayed second stage was approved in 1987, and the extensions were occupied in November 1991 {lib40-1981}. "
              "The new design added an expanse of glazing intended to soften the austere first stage, moved the main entry from level three to level two and removed the original arcade and its three entrances {lib40-1981}{archives-library}.\n\n"
              "By 2020 the building's services were reaching the end of their life. The $115 million refurbishment that followed added a new seventh level of 2,118 m2, doubled the number and size of windows, relocated a reduced collection to compact shelving on level two, and cut a central atrium with auditorium-style study stairs between levels two and three {properties-library}{news-library-udia}. "
              "A new outer skin of punctuated glazed openings and perforated weathering steel wraps the original frame {aia-library}. The library reopened in February 2023 with more than 1,000 additional seats, a 200-person event space on the top floor, described by its architects as \"a room in the treetops\", and a 6 Star Green Star rating {news-library-udia}{aia-library}."),
    context=("The Robertson Library is the building inHerit names first among the Brutalist originals of the campus {inherit-14873}. Its stacked, inward-looking mass, exposed concrete and brick, and services gathered into end towers show the Brutalist preference for frank structure and materials \"as found\" {banham-1955}{bg}. "
             "Its two later transformations trace changing attitudes to that inheritance. The glazed extension of 1989-91 tried to soften the building's severity, in keeping with the late twentieth-century reaction against raw concrete {lib40-1981}{bg}. "
             "The refurbishment of 2020-23 took the opposite view, treating the Brutalist frame as a heritage asset to be revealed and reused under the slogan \"connection, not collection\" {properties-library}{news-library-udia}. "
             "It won the 2024 AIA WA Award for Sustainable Architecture, whose jury praised the lower embodied carbon of retaining the existing structure, a commendation for Educational Architecture, and the 2024 UDIA WA Award for Social and Community Infrastructure {aia-library}{news-library-udia}. "
             "Few Australian libraries of its generation have been reinterpreted so thoroughly while keeping their original character {bg}."),
    groups=["wait", "contemporary"])

P["106"] = dict(
    lede="The Student Guild precinct is a cluster of low, tile-roofed buildings and courtyards at the social heart of the campus.",
    architect=("The precinct comprises sub-buildings 106A to 106G {buildings-json}. One inHerit record attributes a \"Guild Bldg\" to R.J. (Gus) Ferguson, and inHerit's main record for the campus lists \"Gus Furguson\" (sic) as an architect from 1965 {inherit-14873-guild}{inherit-14873}. Neither record says which building is meant, so Ferguson's authorship of this precinct is plausible but unconfirmed. "
               "Ronald Jack (Gus) Ferguson (1931-2024) trained at Perth Technical College, worked in London for Chamberlin, Powell and Bon on the Barbican in the late 1950s, and returned to Perth to design, with Tony Brand, the Hale School Memorial Hall (1961) {taylor-ferguson}. "
               "In private practice from 1964, and later as Staff Architect at the University of Western Australia, he designed buildings at every Western Australian university, including the UWA Law School (1967) and the first buildings of Murdoch University {taylor-ferguson}. His lifelong experimentation with off-form concrete, informed by the vernacular buildings he studied in the Mediterranean and the Middle East, has been described as a \"concrete regionalism\" {murray-ferguson}{taylor-ferguson}."),
    building=("The Guild precinct houses the Student Guild's offices, food and retail outlets, the tavern (The Tav), a convenience store and union offices {buildings-json}. "
              "Photographs show low buildings with pitched terracotta-tile roofs and deep verandahs gathered around paved and planted courtyards {photos}. The Student Guild was established in 1968, and its first Guild Council, with the pharmacy student Tom Silvan as President, took office in February 1969 {curtin-history}. Around 1979-80 a nature garden was installed in the Guild courtyard, recorded in Archives photographs {archives-1979}."),
    context=("Student union buildings of the 1960s and 1970s were often designed as informal villages of courtyards and pavilions, a deliberate counterpoint to the larger teaching blocks around them {bg}. "
             "The pitched tile roofs of the Guild precinct belong to the original campus palette described by inHerit {inherit-14873}, and if Ferguson's involvement is confirmed, the precinct would connect Bentley to one of Perth's most important exponents of a regional, climate-aware modernism {murray-ferguson}{bg}."),
    groups=["wait"])

P["107"] = dict(
    lede="The Edinburgh Sports Pavilion serves Edinburgh Oval, one of the main playing fields of the Bentley campus.",
    architect=UNKNOWN,
    building="The pavilion provides change rooms and facilities for sport on Edinburgh Oval {buildings-json}. No openly licensed photograph of the building itself was found for this draft, although Wikimedia Commons holds views of the oval {bg}.",
    context="",
    groups=["sport"])

P["108"] = dict(
    lede="Building 108, opened in 2011, was purpose-built for occupational therapy and social work and now houses the Freda Jacob Lecture Theatre.",
    architect="Building 108 was designed by The Buchan Group, a national practice with a large Perth office, and built by National Projects WA {news-b108}{bg}. Work began in December 2009 {news-b108}.",
    building=("The $9 million, two-storey building gave Curtin's occupational therapy and social work students a dedicated home, with laboratories, a 100-seat lecture theatre, tutorial rooms and a library {news-b108}. "
              "Its facilities were designed after extensive consultation with staff, students and clinicians, and included spaces for simulated clinical scenarios {news-b108}{news-b108-open}. "
              "It was opened by the Governor of Western Australia, Ken Michael, on 22 February 2011 {plaques}. The lecture theatre is named after Freda Jacob, a pioneer of occupational therapy in Western Australia {buildings-json}{bg}. "
              "Photographs show a bold red entrance volume set against brick and a neighbouring tile roof {photos}."),
    context="Building 108 belongs to the wave of health-science teaching buildings of the 2010s, in which simulation suites recreated clinical settings for practice-based learning {bg}. Its strong red entry gives a modest building a clear identity on the campus's main pedestrian routes {photos}{bg}.",
    groups=["contemporary"])

P["109"] = dict(
    lede="Building 109 houses health, counselling and campus property services in a distinctive curved brick building near the library.",
    architect=UNKNOWN,
    building=("The building accommodates Psychological and Counselling Services, the University Health Service, Properties, Facilities and Development, and a pathology collection centre {buildings-json}. "
              "Photographs show a red-brick building with a curved, drum-like facade and horizontal bands of windows, facing a lawn beside Whitlam Walk {photos}."),
    context="The curved brick facade of Building 109 sets it apart from the rectilinear blocks of the WAIT core. Rounded forms in face brick became common in Australian institutional buildings of the 1980s and 1990s, as architects sought softer, more figurative shapes while keeping the material continuity of brick {bg}. Without a documented date, its place in the campus chronology remains uncertain.",
    groups=["late20"])

P["110"] = dict(
    lede="Building 110 houses the University's operations and maintenance services.",
    architect=UNKNOWN,
    building="Building 110 is the base for operations and maintenance, the teams that keep the campus's buildings, grounds and services running {buildings-json}. No openly licensed photograph of it was found for this draft.",
    context="",
    groups=["services"])

P["111"] = dict(
    lede="Building 111 combines two of the campus's most unusual structures: a 1970s aluminium geodesic dome and the large Curtin Stadium of 2009.",
    architect=("The geodesic dome was designed in the 1970s by Harler Dunne Group Architects {properties-dome}. Its designer, Graham Harler, had been a WAIT student in the mid-1960s and designed the dome in the manner of Buckminster Fuller {taylor-davies}. "
               "No published source consulted for this draft names the architect of Curtin Stadium. It was built by Doric Group under a construct-only contract and completed in May 2009 {doric-stadium}."),
    building=("The Curtin Archives date the dome to 1977 {buildings-json}. It is a hemisphere of tessellated aluminium panels carried on an external frame, used for decades as a gymnasium and sports hall, as Archives photographs of exercise classes inside it show {archives-1979}{buildings-json}. "
              "In the 2020s it became the centrepiece of the Dome and Stadium Precinct project, which reimagined it as an open pavilion for events and everyday use while keeping its architectural identity, and which reopened on 24 April 2026 {properties-dome}{buildings-json}.\n\n"
              "Curtin Stadium, the $27 million sport and recreation complex beside the dome, was opened by Paralympic champion and Curtin graduate Priya Cooper on 23 October 2009 {news-stadium}. Curtin's history presents it as serving the University's strategies for health and wellbeing, community access and elite athletes {curtin-history}. "
              "Its builder describes a sleek white metallic building fronted by a full-length covered walkway and a wide, crescent-shaped arch, enclosing about 5,653 m2 {doric-stadium}. "
              "Inside are a gym, studios and offices, and a large hall that can be set out for graduations of 2,500 people with retractable seating for 1,760, for examinations of 1,000 students, or as courts for basketball, netball, volleyball and badminton {doric-stadium}. "
              "The project won two Master Builders awards in 2010 {doric-stadium}."),
    context=("The dome belongs to the international enthusiasm for geodesic structures that followed Richard Buckminster Fuller's patent of 1954 and reached its height with his United States Pavilion at Expo 67 in Montreal {bg}. "
             "Geodesic domes enclose the largest volume with the least material by triangulating a sphere into a lattice of short, standard members, and in the 1960s and 1970s they stood for technological optimism, prefabrication and a lightweight, environmentally minded architecture {bg}. "
             "Curtin's description of the 2026 project as balancing \"heritage with contemporary use\" acknowledges that the dome is now valued as a period piece in its own right {properties-dome}. "
             "The Stadium, by contrast, is a contemporary long-span sports building of steel and cladding, of the type inHerit groups with the later campus buildings in a contemporary style {inherit-14873}."),
    groups=["sport", "contemporary"])

P["112"] = dict(
    lede="The Sports Pavilion on South Oval serves one of the campus playing fields.",
    architect=UNKNOWN,
    building="The pavilion provides facilities for sport on the South Oval {buildings-json}. No openly licensed photograph of it was found for this draft.",
    context="",
    groups=["sport"])

P["113"] = dict(
    lede="The Perth Hockey Stadium, opened in 1979, was the first stadium of its type in the Southern Hemisphere.",
    architect=("The stadium was designed by Hobbs, Winning, Leighton and Partners, who were planning the field and facilities by June 1978 {archives-hockey}. "
               "The firm traced its origins to the practice of Sir Talbot Hobbs, and took shape as Hobbs and Winning in 1938 and Hobbs, Winning and Leighton in 1946 under Athol Hobbs, Alex Winning and William Leighton {taylor-hobbs}{taylor-leighton}. "
               "It was one of Perth's leading commercial practices of the mid-century, responsible for works such as the Fremantle Passenger Terminal (1962) and the Fremantle Port Authority Building (1964), and it was later absorbed into Woods Bagot {taylor-hobbs}{taylor-leighton}."),
    building=("The stadium opened as the Commonwealth Hockey Stadium and only later became known as the Perth Hockey Stadium {curtin-history}. It was officially opened on 8 April 1979, with Australia and Pakistan contesting the final of the opening tournament {archives-hockey}. "
              "It comprised an administration building, two synthetic pitches and seating for up to 6,000 spectators {buildings-json}. inHerit lists it as a separate place within the campus record (place 27333) {buildings-json}. "
              "Photographs show the bright blue synthetic pitch framed by a grandstand and floodlight towers {photos}."),
    context="Synthetic turf transformed hockey in the 1970s, and its adoption for the 1976 Montreal Olympics made artificial pitches essential for international competition {bg}. The Perth stadium placed Western Australia at the forefront of this change, and its architecture is that of a functional sports venue, organised around sightlines, lighting and the pitch {bg}.",
    groups=["sport"])

# Sources added while writing part A (primary unless marked).
PA_SOURCES = {
    "archives-1976": ("Curtin Archives, Flashback to 1976", "https://www.curtin.edu.au/archives/flashback-to-1976/", True),
    "curtin-past-leaders": ("Curtin University, WAIT Directors and Curtin Vice-Chancellors", "https://www.curtin.edu.au/about/history-facts/past-leaders/wait-directors-curtin-vice-chancellors", True),
    "news-watts": ("Curtin news, Vale Professor Don Watts", "https://www.curtin.edu.au/news/vale-professor-don-watts/", True),
    "news-twomey": ("Curtin news, Curtin honours former Vice-Chancellor (Lance Twomey Lecture Theatre)", "https://www.curtin.edu.au/news/curtin-honours-former-vice-chancellor", True),
    "archives-underwood": ("Curtin Archives 50 Years, History makers: Dr Erica Underwood", "https://www.curtin.edu.au/archives/50years/history-makers/dr-erica-underwood/", True),
    "archives-dufty": ("Curtin Archives 50 Years, History makers: Dr Norman Dufty", "https://www.curtin.edu.au/archives/50years/history-makers/dr-norman-dufty/", True),
    "archives-jolley": ("Curtin Archives 50 Years, History makers: Emeritus Professor Elizabeth Jolley", "https://www.curtin.edu.au/archives/50years/history-makers/emeritus-professor-elizabeth-jolley/", True),
    "archives-jacob": ("Curtin Archives 50 Years, History makers: Freda Jacob AM", "https://www.curtin.edu.au/archives/50years/history-makers/freda-jacob-am/", True),
    "archives-hayman": ("Curtin Archives 50 Years, History makers: George Hayman", "https://www.curtin.edu.au/archives/50years/history-makers/george-hayman/", True),
    "archives-brodiehall": ("Curtin Archives 50 Years, History makers: Sir Laurence Brodie-Hall AO", "https://www.curtin.edu.au/archives/50years/history-makers/sir-laurence-brodie-hall-ao/", True),
    "archives-guild": ("Curtin Archives 50 Years, History makers: Tom Silvan and the Curtin Student Guild", "https://www.curtin.edu.au/archives/50years/history-makers/tom-silvan-curtin-student-guild/", True),
    "archives-robertson": ("Curtin Archives 50 Years, History makers: Dr TL Robertson", "https://www.curtin.edu.au/archives/50years/history-makers/dr-tl-robertson/", True),
    "curtin-kurrajong": ("Curtin University, Kurrajong Village (accommodation page)", "https://www.curtin.edu.au/study/life-at-curtin/accommodation/kurrajong-village/", True),
    "curtin-vickery": ("Curtin University, Vickery House (accommodation page)", "https://www.curtin.edu.au/study/campus-life/accommodation/vickery-house/", True),
    "photos": ("Photographs of the building on Wikimedia Commons (compiler's visual observation)", "https://commons.wikimedia.org/wiki/Category:Curtin_University", True),
}
PA_SOURCES["jcpml-vision"] = ("John Curtin Prime Ministerial Library, JCPML history: Bringing the vision to life", "https://jcpml.curtin.edu.au/jcpml-history/bringing-the-vision-to-life/", True)

KURRAJONG = ("Kurrajong Village, on the western side of the campus opposite the Village Green shopping centre, groups Rotary International House, Don Watts House and Japan House, together with George James House {curtin-kurrajong}{buildings-json}. "
             "The village is named after the Kurrajong Hotel in Canberra, which was John Curtin's favourite residence during his prime ministership {curtin-kurrajong}.")

P["114"] = dict(
    lede="Rotary International House is the oldest of the residences in Kurrajong Village and the earliest purpose-built student housing recorded on the Bentley campus.",
    architect=UNKNOWN,
    building=(KURRAJONG + " Rotary International House was complete by March 1978, and Archives photographs of 1978-79 show it newly occupied {buildings-json}{archives-1978}. "
              "It now offers single and double studio rooms and two- and eight-bedroom shared apartments {curtin-kurrajong}. "
              "Its name suggests the support of Rotary, whose clubs were active in housing international students in Australia in this period, but no source consulted describes the arrangement {bg}."),
    context="",
    groups=["residences"])

P["115"] = dict(
    lede="Building 115 is the base for the Safer Community Team and for campus parking and traffic services.",
    architect=UNKNOWN,
    building="The building houses the University's Safer Community Team, which provides security and safety services around the clock, together with parking and traffic administration {buildings-json}{curtin-kurrajong}. Photographs show a modest single-storey building on the campus edge {photos}.",
    context="",
    groups=["services"])

P["116"] = dict(
    lede="Guild House is a student residence opposite Curtin Stadium.",
    architect=UNKNOWN,
    building="Guild House offers four- and six-bedroom apartments, including some double rooms, and stands opposite Curtin Stadium {curtin-vickery}. Its name recalls the Student Guild, founded in November 1968, whose services for students have long included housing-related support, although no source consulted explains the naming {archives-guild}{bg}.",
    context="",
    groups=["residences"])

P["117"] = dict(
    lede="Building 117 is the central plant room that supplies gas, water and heating and cooling to much of the campus.",
    architect="No published source names the architect of the original plant building. The 2022 upgrade was managed by Curtin Properties {properties-b117}.",
    building="The building houses the central gas and water plant {buildings-json}. Its upgrade, earmarked for completion in December 2022, renewed the plant that heats and cools the campus and added a new facade screen whose materials were chosen to echo those of the refurbished Robertson Library nearby {properties-b117}.",
    context="The decision to give a plant room a designed facade reflects a wider shift in campus architecture. Infrastructure that earlier generations screened from view is now treated as part of the public realm, and the choice of materials from the library refurbishment ties a utilitarian building into the architecture of the campus core {properties-b117}{bg}.",
    groups=["services", "contemporary"])

P["118"] = dict(
    lede="Don Watts House in Kurrajong Village is named after Professor Don Watts, who led WAIT through its transformation into a university.",
    architect=UNKNOWN,
    building=(KURRAJONG + " Don Watts House offers double studio rooms and eight-bedroom shared apartments {curtin-kurrajong}.\n\n"
              "Professor Don Watts, a research chemist who had held senior posts at the University of Western Australia, became the second Director of WAIT in 1980 {news-watts}{curtin-past-leaders}. "
              "He steered the Institute through the economic downturn of the early 1980s and led its controversial campaign for university status, which was achieved when the WAIT Amendment Act was passed in December 1986; he then became Curtin's first Vice-Chancellor {news-watts}. "
              "In 1987 he left to become the inaugural Vice-Chancellor of Bond University, Australia's first private university {news-watts}{curtin-past-leaders}."),
    context="",
    groups=["residences"])

P["119"] = dict(
    lede="Vickery House is a village of single-storey student units on the south-eastern side of the campus.",
    architect=UNKNOWN,
    building=("Vickery House comprises 42 furnished single-storey units of six and eight bedrooms, close to the science, engineering and humanities buildings {curtin-vickery}. "
              "It is named after Dr Robert Vickery, a former Director-General of the Western Australian Education Department {curtin-vickery}. "
              "Photographs show low brick units and a separate administration building set among trees and lawns {photos}."),
    context="Of all the campus residences, Vickery House adheres most closely to the village model, with each unit functioning as a small shared house. The arrangement reflects a view, common in Australian student housing of the 1970s and 1980s, that small domestic groupings foster community more effectively than large halls {bg}.",
    groups=["residences"])

P["125A"] = dict(
    lede="Building 125A is a minor service building on the Bentley campus.",
    architect=UNKNOWN,
    building="No published description of this building's use or history was found for this draft, and no openly licensed photograph of it was located {buildings-json}.",
    context="",
    groups=["services"])

P["126"] = dict(
    lede="The Field Trial Area is an open-air research site used for experiments that need space and outdoor conditions.",
    architect="As a research compound rather than a designed building, the Field Trial Area has no recorded architect {buildings-json}.",
    building="The Field Trial Area provides land for research field work {buildings-json}. No published account of its history or current projects was found for this draft.",
    context="",
    groups=["services"])

P["127"] = dict(
    lede="Building 127 is a minor building on the Bentley campus.",
    architect=UNKNOWN,
    building="No published description of this building's use or history was found for this draft, and no openly licensed photograph of it was located {buildings-json}.",
    context="",
    groups=["services"])

P["128"] = dict(
    lede="Japan House is one of the residences of Kurrajong Village.",
    architect=UNKNOWN,
    building=(KURRAJONG + " Japan House offers studio bedrooms with shared kitchens and living areas {curtin-kurrajong}. "
              "Its name points to a connection with Japan, perhaps through a sponsor or an exchange programme, but no source consulted explains it {bg}."),
    context="",
    groups=["residences"])

P["129A"] = dict(
    lede="The Green Electric Energy Park is a research facility for renewable electricity generation and storage.",
    architect=UNKNOWN,
    building="The Green Electric Energy Park (GEEP) is a research facility on the campus {buildings-json}. Its name indicates work on renewable generation, storage and the integration of green electricity into power networks, but no published description of the facility itself was found for this draft {bg}.",
    context="Research facilities of this kind make the campus a working laboratory for the energy transition, a role that complements the sustainability ratings pursued in the University's new buildings since the 2000s {bg}.",
    groups=["services"])

P["129C"] = dict(
    lede="The NGL Bore Facility is a research installation on the Bentley campus.",
    architect=UNKNOWN,
    building="The NGL Bore Facility is listed in the campus directory as a research facility {buildings-json}. No published description of its purpose or history was found for this draft; the name suggests a borehole used for research in geoscience or petroleum engineering, but this is an inference {bg}.",
    context="",
    groups=["services"])

P["135"] = dict(
    lede="Erica Underwood House is a student residence across the road from the main campus, named after the first woman on the WAIT Council.",
    architect=UNKNOWN,
    building=("Erica Underwood House stands across the road from the main campus, close to shops and restaurants {curtin-kurrajong}. "
              "Photographs show a brick residential complex with an external stair to Kent Street and a dedication plaque at the entrance {photos}.\n\n"
              "Erica Underwood was the first psychologist trained in Western Australia. Appointed to the WAIT Council in 1974, she was its first female member and later its first female Deputy Chairman {archives-underwood}. "
              "She contributed to the development of the humanities and social sciences, directed the theatre company and was a founder of the community radio station 6NR, now Curtin FM {archives-underwood}. "
              "In 1981 she became the first woman to receive the Institute's Honorary Doctorate of Technology {archives-underwood}."),
    context="",
    groups=["residences"])

P["136"] = dict(
    lede="George James House is one of the residences of Kurrajong Village.",
    architect=UNKNOWN,
    building=KURRAJONG + " No source consulted identifies the George James after whom the house is named, or gives its date of construction {bg}.",
    context="",
    groups=["residences"])

P["153"] = dict(
    lede="Building 153 is an electrical substation serving the campus.",
    architect=UNKNOWN,
    building="Photographs show Building 153 as a substation, a compact enclosure for the transformers and switchgear that distribute power across the campus {photos}.",
    context="",
    groups=["services"])

P["154"] = dict(
    lede="Building 154 is a minor building on the Bentley campus.",
    architect=UNKNOWN,
    building="No published description of this building's use or history was found for this draft, and no openly licensed photograph of it was located {buildings-json}.",
    context="",
    groups=["services"])

P["155"] = dict(
    lede="Building 155 is a minor building on the Bentley campus.",
    architect=UNKNOWN,
    building="No published description of this building's use or history was found for this draft, and no openly licensed photograph of it was located {buildings-json}.",
    context="",
    groups=["services"])

BDH_ARCH = ("The John Curtin Centre was designed by the Perth practice Brand, Deykin and Hay, appointed as project architects in 1994 {jcpml-construction}. "
            "The firm was formed in 1981 by Tony Brand (1932-2025), Sydney (Syd) Deykin (1935-2024) and Douglas Hay {taylor-brand}{taylor-deykin}. "
            "Brand trained at Perth Technical College in the 1950s and was a partner in Forbes and Fitzhardinge from 1964; with Gus Ferguson he designed the Hale School Memorial Hall (1961), described as the first building in Australia finished entirely in off-form concrete {taylor-brand}. "
            "He had a long association with Bentley: around 1974 he reworked Vin Davies's plans for the second stage of the Robertson Library, which his later firm built in 1989-91 {lib40-1981}{taylor-brand}. "
            "Deykin studied architecture at WAIT from 1968 before completing his degree at the University of Western Australia {taylor-deykin}. "
            "The historian John Taylor characterises Brand as a \"Western Australian Contextual Modernist\", and the firm's 1996 design for the John Curtin Centre won an RAIA award in 1998 {taylor-brand}{taylor-deykin}.")

P["200A"] = dict(
    lede="The John Curtin Centre, completed in 1998, gave the University a ceremonial western front and housed Australia's first prime ministerial library.",
    architect=BDH_ARCH,
    building=("The Centre occupies a two-hectare site on the sloping western side of the campus {jcpml-construction}. "
              "The John Curtin Prime Ministerial Library occupies mainly the first level of a two-storey building on the south side, with exhibition space, a theatrette and the John Curtin Gallery on the level above {jcpml-construction}. "
              "A long colonnade, Whitlam Walk, links the library northward to the Chancellery across a grassed court, part of which was reserved for a future great hall {jcpml-construction}. "
              "The building also houses the Bankwest Lecture Theatre {buildings-json}.\n\n"
              "The project took shape under Vice-Chancellor John Maloney, who left Curtin shortly before the Centre opened {curtin-past-leaders}. "
              "Ground was broken on 21 October 1994 by Kim Beazley and the Chancellor, Harry Sorenson, and the foundation stone was laid in November 1997 {jcpml-construction}. "
              "The library opened to the public on 20 February 1998, with a reading room, theatrette, seminar room and archival stack, and a bust of John Curtin by Peter Gelencser was installed in its foyer {jcpml-vision}. Curtin's history timeline dates the opening of the Centre to 1997 {curtin-history}. That year fits the laying of the foundation stone but not the library's public opening in February 1998, and the sources consulted do not say which event the timeline means. "
              "Photographs show the colonnade as a sequence of deep, square-cut openings in red face brick receding toward the library entrance {photos}."),
    context=("The prime ministerial library is a form borrowed from the United States, where presidential libraries have combined archive, museum and memorial since Franklin D. Roosevelt's library opened in 1941 {bg}. "
             "Curtin describes the JCPML as the nation's first such library {curtin-past-leaders}, and its architecture had to give an institution of memory an appropriate dignity. "
             "Brand, Deykin and Hay answered with an axial plan of court and colonnade that recalls the cloisters and quadrangles of older universities and the formal civic spaces of the twentieth century {bg}. "
             "Curtin's history credits the Centre with introducing a signature \"red brick\" architectural style to the University and with giving it a greater public profile through the John Curtin Gallery, the Prime Ministerial Library and an outdoor public forum {curtin-history}. "
             "The red face brick ties the Centre to the WAIT buildings, while the measured rhythm of the colonnade and the absence of raw concrete belong to the contextual modernism of the 1990s, which sought monumentality through proportion and material rather than sculptural mass {taylor-brand}{bg}."),
    groups=["late20"])

P["200B"] = dict(
    lede="Building 200B, the Professional Services Hub, houses the University's people and technology services.",
    architect=UNKNOWN,
    building="The hub accommodates the People and Culture and Digital and Technology Solutions teams, with a food outlet at ground level {buildings-json}. Its number places it beside the John Curtin Centre, but no source consulted gives its date or relationship to that complex {bg}.",
    context="",
    groups=["services"])

P["201"] = dict(
    lede="Building 201, opened in 1971, housed Curtin's architecture school for half a century and is singled out by the State heritage database as a strong example of Brutalism on the campus.",
    architect=("ArchitectureAU attributes the building to Vin Davies of the Public Works Department and dates its design to 1969 {archau-dbe}. Curtin's own sources credit Davies with WAIT's first buildings without naming this one, so the attribution rests on that secondary source {curtin-wait-history}{archives-vin-davies}.\n\n" + DAVIES_BIO),
    building=("Building 201 was opened on 26 March 1971 by H.D. Evans, Minister for Lands, Agriculture and Immigration, as recorded on its plaque {plaques}. "
              "It is a long block of red brick and concrete on Sir Charles Court Promenade, with sculptures at its north entrance and the Robertson Lecture Theatres on level four {archau-dbe}{photos}. "
              "For five decades it was the home of architecture teaching at WAIT and Curtin, until the School of Design and the Built Environment moved to Building 418 at Exchange in 2022 {archau-dbe}{wardle-dbe}."),
    context=("inHerit identifies the Architecture Building as \"a strong example of the Brutalist architectural style\" on the campus {inherit-14873}. "
             "Its long horizontal mass, exposed concrete frame and brick infill express structure and function directly, in the manner that Reyner Banham identified as the core of the New Brutalism {banham-1955}{bg}. "
             "That an architecture school should be housed in such a building has its own significance. Like the schools at Yale (Paul Rudolph, 1963) and elsewhere, it placed students inside a demonstration of the ideas they were being taught, and generations of Western Australian architects learned to see buildings in the rooms Davies designed {bg}. "
             "The school's move to a new building at Exchange in 2022 marks a change in pedagogy and in architectural values, from the self-contained Brutalist block to the transparent, mixed-use \"campus as city\" {archau-dbe}{wardle-dbe}{bg}."),
    groups=["wait"])

DAP_ARCH = ("No published source names the architect of the original buildings. The 2019-21 \"Relife\" of the Design and Art Precinct, covering Buildings 202, 203 and 212, was designed by the Perth practice Gresley Abas Architects and built by Slatter Group and EMCO {aia-dap}{properties-dap}.")
DAP_BUILDING = ("The Design and Art Precinct, at the southern end of Sir Charles Court Promenade, houses studios, workshops and computer laboratories for animation and games, graphic and digital design, fashion, fine art and visual culture {properties-dap}{news-dap}. "
                "The first stage of the Relife made modest upgrades to all three buildings. The second partly demolished Building 202 and rebuilt it with computer laboratories, an \"internal street\" that doubles as a gallery, a main gallery known as the Project Research Space, a modelling workshop and prototyping yard, and a new arrival point at the north end {properties-dap}{aia-dap}.")
DAP_CONTEXT = ("The architects describe the original buildings as 1970s \"industrial\" structures with \"good bones\", and their approach was to keep that robust, shed-like character rather than replace it {aia-dap}. "
               "The project belongs to a growing body of adaptive reuse in Australian universities, in which retaining the structure of post-war teaching buildings saves embodied carbon and preserves the character of the campus {bg}. "
               "Its internal street and open workshops also reflect contemporary art and design teaching, which prizes visible making, critique in shared space and exchange between disciplines, values close to those of the art school studio since the Bauhaus {bg}.")

P["202"] = dict(
    lede="Building 202 is the centrepiece of the Design and Art Precinct, rebuilt in 2019-21 around an internal street that doubles as a gallery.",
    architect=DAP_ARCH, building=DAP_BUILDING + " Photographs show the remodelled eastern end and the new front entrance facing the Creative Quarter {photos}.",
    context=DAP_CONTEXT, groups=["wait", "contemporary"])

P["203"] = dict(
    lede="Building 203 forms part of the Design and Art Precinct at the southern end of Sir Charles Court Promenade.",
    architect=DAP_ARCH, building=DAP_BUILDING,
    context=DAP_CONTEXT, groups=["wait", "contemporary"])

P["212"] = dict(
    lede="Building 212 completes the Design and Art Precinct, a group of 1970s studio buildings refurbished in 2019-21.",
    architect=DAP_ARCH, building=DAP_BUILDING + " Photographs show Building 212 behind Building 202, with a side entrance in brick {photos}.",
    context=DAP_CONTEXT, groups=["wait", "contemporary"])

P["204"] = dict(
    lede="Building 204, opened in 1974, houses engineering and the Western Australian School of Mines in one of the largest blocks of the WAIT era.",
    architect=PWD_PROBABLE,
    building=("The building houses engineering and the WA School of Mines, together with the Shilbury Lecture Theatres and the Guild Cafe in its basement {buildings-json}. "
              "It was opened by the Federal Minister for Education, Kim E. Beazley, in November 1974, as recorded on a plaque {plaques}. "
              "Beazley was Minister for Education in the Whitlam government, which had assumed full Commonwealth funding of higher education in 1974, so his presence at the opening marked a new era in the financing of institutes such as WAIT {bg}. "
              "The Western Australian School of Mines, founded at Kalgoorlie in 1902, became part of WAIT in 1969 {bg}. "
              "Photographs show a long, multi-storey block of red brick and concrete, seen across the campus from the bridge of Building 215 and from the east {photos}."),
    context="",
    groups=["wait"])

P["205"] = dict(
    lede="Building 205, opened in 1977, houses chemical and mechanical engineering.",
    architect=PWD_PROBABLE,
    building=("The building was opened by the Hon. Andrew Mensaros, a minister in the Court government, on 6 May 1977, as recorded on a plaque on its north side {plaques}{bg}. The Commons caption for the plaque photograph mislabels it as Building 305 {plaques}. "
              "Photographs show a brick and concrete block with a more utilitarian rear facing south {photos}."),
    context="",
    groups=["wait"])

P["206"] = dict(
    lede="Building 206 houses civil engineering.",
    architect=PWD_PROBABLE,
    building="The building houses teaching and laboratories for civil engineering {buildings-json}. Photographs show it in the red brick of the engineering group {photos}.",
    context="",
    groups=["wait"])

P["207"] = dict(
    lede="Building 207 houses spatial sciences within the engineering precinct.",
    architect=PWD_PROBABLE,
    building="The building houses Spatial Sciences, the discipline of surveying, geodesy and geographic information science {buildings-json}{bg}. Photographs show it from the north, south-west and west {photos}.",
    context="",
    groups=["wait"])

P["208"] = dict(
    lede="Building 208 houses humanities teaching and the QuARTer Gallery.",
    architect=PWD_PROBABLE,
    building=("The building houses humanities teaching and Curtin English, with the QuARTer Gallery in 208A {buildings-json}. "
              "By 1979 it housed the film and television studio, as Archives photographs of that year show {archives-1978}. "
              "Photographs show its eastern facade and its position beside Building 501 {photos}."),
    context="",
    groups=["wait"])

P["209"] = dict(
    lede="Building 209 houses teaching for the Faculty of Humanities.",
    architect=PWD_PROBABLE,
    building="The building houses humanities teaching {buildings-json}. Photographs show it from the east, north-east and rear {photos}.",
    context="",
    groups=["wait"])

P["210"] = dict(
    lede="Building 210 contains the Elizabeth Jolley and Norman Dufty Lecture Theatres, named after two of the most influential teachers in the Institute's history.",
    architect=PWD_PROBABLE + " In July 2019 SITE Architecture Studio was engaged to study the feasibility of renewing the theatre precinct around Buildings 210 and 213 {site-theatres}.",
    building=("Building 210 houses lecture theatres and the Mallokup cafe {buildings-json}. "
              "The Elizabeth Jolley Lecture Theatre honours one of Australia's defining novelists, who began teaching creative writing part-time at WAIT in 1978, became Writer in Residence in 1987 and was appointed Professor of Creative Writing in 1998 {archives-jolley}. "
              "The Norman Dufty Lecture Theatre honours a metallurgist turned economist who became WAIT's first head of commerce and later Associate Director of its Division of Arts, Education and Social Sciences until 1984 {archives-dufty}. "
              "SITE's feasibility study took Rob Riley Walk and its Indigenous cultural context as drivers of the design, and photographs show the lower entrance under renovation in December 2023 {site-theatres}{photos}."),
    context="The pairing of Buildings 210 and 213, named for Elizabeth Jolley and her student Tim Winton, makes this corner of the campus a quiet memorial to the creative writing programme that was one of WAIT's distinctive achievements {news-winton}{archives-jolley}{bg}.",
    groups=["wait"])

P["211"] = dict(
    lede="The Centre for Aboriginal Studies, opened in 1994, is built on a circular plan that gives architectural form to Aboriginal ideas of community and continuity.",
    architect="No published source consulted for this draft names the architect. The Centre's own account of the building focuses on its symbolism and materials rather than its designers {karda-building}.",
    building=("The building was opened on 4 August 1994 by the former Prime Minister Gough Whitlam and the Noongar elder Richard \"Bulmurn\" Wilkes, as recorded on its plaque {plaques}. "
              "Curtin's history describes it as purpose-built to offer a sense of place for Aboriginal students and staff, and as a mark of the University's commitment to educational opportunity, self-empowerment and recognition for Indigenous people {curtin-history}. "
              "Its plan is circular, echoing the Centre's karda (goanna) logo, which curls in a circle to represent the continuity of life, unity and equality {karda-building}. "
              "It is built of wood and stone, ochre in colour and naturally lit {karda-building}. "
              "At its heart, the Midgegooroo Meeting Place foyer holds a circular floor mosaic, inspired by a painting by Joan Martin, that shows Aboriginal groups gathering around a central meeting place {karda-building}{archives-cas}."),
    context=("The Centre describes its circular design as \"a model of Aboriginal self-determination\" {karda-building}. "
             "By rejecting the rectilinear grid of the surrounding campus, the building asserts a different cultural order: a gathering around a centre rather than a hierarchy of corridors and rooms {bg}. "
             "It belongs to a period in which Australian architects and Aboriginal communities began to develop a shared language for public buildings, drawing on circular and organic plans, earth colours, natural light and materials of the land, as in the Uluru-Kata Tjuta Cultural Centre (Gregory Burgess, 1995) and the Brambuk Cultural Centre in Victoria (Gregory Burgess, 1990) {bg}. "
             "Its opening by Gough Whitlam, whose government had begun the modern policy of Aboriginal self-determination, gave the building an additional historical resonance {plaques}{bg}."),
    groups=["late20"])

P["213"] = dict(
    lede="Building 213 contains the Tim Winton Lecture Theatre, named in 2009 after the Curtin graduate and novelist.",
    architect=UNKNOWN + " In July 2019 SITE Architecture Studio was engaged to study the feasibility of renewing the theatre precinct around Buildings 210 and 213 {site-theatres}.",
    building=("The 200-seat Tim Winton Lecture Theatre, in Building 213, was named and officially opened by the author in November 2009 {news-winton}. "
              "It stands across from the Elizabeth Jolley Lecture Theatre, an apt neighbour: Jolley was Winton's mentor and friend during his student years at WAIT {news-winton}. "
              "Winton graduated with a Bachelor of Arts in 1980 and wrote his first novel, An Open Swimmer, while a student; it won the Australian/Vogel Literary Award in 1981 {news-winton}. "
              "The media release does not say whether the theatre was newly built or an existing space renamed. Photographs show the building from above and below, with a lower entrance on the sloping site {photos}."),
    context="",
    groups=["contemporary"])

P["215"] = dict(
    lede="The Engineering Pavilion, completed in 2010, was Curtin's first 5 Star Green Star building and was designed to teach engineering through its own structure.",
    architect=("The Pavilion was designed by TRCB, a Perth architectural practice, with BG&E as structural engineer, and was built by Doric Group under a construct-only contract {trcb-215}{bge-215}{doric-pavilion}. "
               "Curtin lists it among the major initiatives of Vice-Chancellor Jeanette Hacket's term {curtin-past-leaders}."),
    building=("The $12 million, three-level multipurpose pavilion was completed in September 2010 as the first stage of the Engineering Precinct masterplan, and opened in March 2011 {trcb-215}{buildings-json}. "
              "It is sited between two existing buildings and linked to them by a suspended walkway {trcb-215}. "
              "A triple-height atrium sits beside the floors, and a 19 by 17 metre exhibition space is roofed by three bow-string trusses of glued laminated timber with steel flitch plates and stainless steel tension rods {bge-215}. "
              "An expressive steel diagrid braces the atrium glazing and replaced several concrete shear walls, and the floors are post-tensioned to reduce the volume of concrete {bge-215}. "
              "It was the University's first building rated 5 Star Green Star (design) {trcb-215}{buildings-json}."),
    context=("The Pavilion was conceived as a \"building as teaching instrument\", with structure and services exposed so that students could learn engineering from the building around them {trcb-215}{bge-215}. "
             "The idea has a long pedigree. Victorian engineering schools displayed their structures, and the High-Tech architecture of the 1970s and 1980s, in buildings such as the Centre Pompidou and Norman Foster's Sainsbury Centre, made exposed structure and services an aesthetic in their own right {bg}. "
             "The Pavilion joins that tradition to the sustainability agenda of the 2000s. Its glulam trusses and diagrid show the efficient use of material that its Green Star rating rewards, and in that sense the building demonstrates its environmental argument as openly as its structural one {bge-215}{bg}."),
    groups=["contemporary"])

P["216"] = dict(
    lede="Building 216, now the Lyn Beazley Academy, was built in 2012 as the second stage of the engineering precinct.",
    architect="TRCB designed the building as Engineering Building 216, following its Engineering Pavilion next door {trcb-216}{trcb-215}.",
    building=("The architects present the building as a new gateway to the engineering precinct: about 2,500 m2 over four floors, built for $14.3 million and completed in 2012 {trcb-216}. "
              "Each floor plate can be reconfigured, and new pedestrian links opened up underused spaces between the existing buildings {trcb-216}. "
              "It now bears the name of Professor Lyn Beazley, the neuroscientist and former Chief Scientist of Western Australia {buildings-json}{bg}. "
              "Photographs show the building from Sir Charles Court Promenade and from the north {photos}."),
    context="Building 216 continues the approach of the Engineering Pavilion, favouring flexible floors and permeable ground-level connections over the closed, single-purpose departmental block of the WAIT era {trcb-216}{bg}.",
    groups=["contemporary"])

P["217"] = dict(
    lede="The Cycle Hub of 2019-20 is a semi-subterranean bicycle facility whose curved green roof doubles as a public terrace, and one of the most awarded small buildings on the campus.",
    architect=("The Cycle Hub was designed by Coniglio Ainsworth Architects with Place Laboratory, who were invited to take on the project in 2015 {aia-bikehub}{buildings-json}. "
               "Coniglio Ainsworth is a Perth practice; Place Laboratory is a Perth urban design and placemaking studio {bg}."),
    building=("The hub provides secure bicycle storage and end-of-trip facilities in the Creative Quarter {aia-bikehub}. "
              "It is set partly into the ground, and its green roof insulates the building while serving as a terrace for outdoor lectures, screenings and informal seating {aia-bikehub}. "
              "The roof curves in response to Sir Charles Court Promenade, and a single external concrete column sweeps from the ground to the roof {aia-bikehub}."),
    context=("The architects designed the hub as a \"counterpoint\" to its neighbours, and wanted the roof to be more than \"just another roof to look down on\" {aia-bikehub}. "
             "It won the 2020 AIA WA Jeffrey Howlett Award for Public Architecture and was selected for the 2019-20 Amsterdam Bicycle Architecture Biennale {aia-bikehub}. "
             "The award is named after the architect of the Perth Concert Hall (1973), a Brutalist landmark in the same tradition as the WAIT buildings, so the prize links the campus's newest small building to the generation that shaped its core {inherit-concerthall}{bg}. "
             "The hub also reflects the turn of campus planning toward active transport and toward landscape as architecture, in which a building can be as much a piece of public ground as an enclosure {bg}."),
    groups=["contemporary"])
