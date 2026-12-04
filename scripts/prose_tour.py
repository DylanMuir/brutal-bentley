"""On-site tour notes for each building, shown on its page under "The building" as "On site: what to look for".
Citation tokens {source-id}; {bg} = background knowledge or inference.

How these notes were compiled (Dec 2026):
- {photos}: the compiler looked at every Wikimedia Commons photograph listed for the building in building-pages.json.
  Statements tagged {photos} describe only what those photographs show; dates of the photographs are in the credits.
- {osm}: positions, footprint sizes, neighbours and the names of courts, walks and streets come from OpenStreetMap
  (footprints-osm.geojson, plus named ways downloaded from the Overpass API on 4 Dec 2026). Distances and compass
  directions were computed by the compiler from footprint centroids and are approximate.
- {artworks-json}: nearby artworks and gardens come from the project's artworks dataset (Curtin public art tour maps).
- {plaques}: opening plaques read from Commons photographs.
Nothing here comes from a site visit. Interiors are described only where a source describes them.
No em-dashes in this file."""

T_SOURCES = {
    "osm": ("OpenStreetMap: building footprints (footprints-osm.geojson) and named paths, courts and streets (Overpass API, downloaded 4 Dec 2026); data (c) OpenStreetMap contributors, ODbL. Areas, distances and directions computed by the compiler", "https://www.openstreetmap.org/#map=17/-32.0060/115.8940", False),
    "artworks-json": ("Project dataset artworks.json, compiled from Curtin's public art and Hidden Treasures tour maps (2021, 2026) and related sources", "artworks.json", True),
}

NO_PHOTO = ("No openly licensed photograph of this building was found, so nothing is said here about its appearance. "
            "A site visit, or the Curtin Archives' photograph and plans collections, would be needed to describe its form and materials {buildings-json}.")

T = {}

# ---------------------------------------------------------------- 000s and 100s

T["003"] = ("**Finding it.** The Early Learning Centre sits at the south-western edge of the teaching campus, off Chessell Drive, with its own drop-off lane on the west side {osm}. "
            "Its OpenStreetMap footprint is a single-storey block of roughly 1,300 m2, about 50 by 30 metres, with the light, pavilion-like Learning Spaces buildings (502A to 502C) about 15 metres to the east {osm}.\n\n"
            "**Access.** As a working childcare centre it is a secure site, and visitors should look at it only from the public paths {bg}. " + NO_PHOTO)

T["004"] = ("**Finding it.** Curtin FM occupies a small single-storey building of about 480 m2 on Chessell Drive, at the south-west corner of the humanities group, with the School of Education (501) almost touching it to the east {osm}.\n\n"
            "**What to look for.** The only photograph found is of the bronze plaque at the entrance. It is fixed to red face brick laid with pale mortar, and it names the building the \"Radio Broadcasting Complex\" of Curtin University of Technology, opened by Kim C. Beazley, then Leader of the Federal Opposition and Member for Brand, on 26 October 1997 {plaques}{photos}. "
            "The plaque is worth finding as a small record of the University's mid-1990s name and of the station's move into a purpose-built home {plaques}.\n\n"
            "**Nearby.** Two murals from the 2016 PUBLIC Campus festival are a short walk north-east on Building 208: Tellas's To the Desert at its west end and Hayley Welsh's Create Your Door at its north-west corner {artworks-json}{osm}. "
            "No photograph of the building's exterior was found, so its massing and materials beyond the brick of the entrance wall are not described here.")

T["100"] = ("**Approach.** The best way in is from Beazley Avenue on the west. A roundabout there is marked by flagpoles, a low brick sign wall reading \"The John Curtin Centre\" and a small brick pavilion pierced by a triangular opening, and from it you can see the Chancellery's long brick front to the north {photos}{osm}. "
            "The Chancellery is the larger of the Centre's two buildings, a footprint of about 2,300 m2 and some 90 metres long, running east to west {osm}.\n\n"
            "**Whitlam Walk.** The building's most memorable space is the colonnade that runs along its eastern side and joins it to the library and gallery to the south {jcpml-construction}{osm}. "
            "Stand at the Chancellery end and look south: the walk is framed by a sequence of deep, square-cut portals in red face brick, each banded with grey stone at sill and impost level, and the portals repeat in perspective down the length of the court {photos}. "
            "Between the portals a pitched roof is carried on round columns with a granite-like finish, braced by slim steel struts {photos}. "
            "The paving is red brick laid in herringbone, edged with pale bands {photos}. The grassed court to the west of the walk, between the two buildings, is the one the JCPML history says was partly reserved for a future great hall; OpenStreetMap names it The Forum {jcpml-construction}{osm}.\n\n"
            "**The entrance.** The door to Building 100 is reached by two flights of granite-faced steps whose red brick cheek walls curve outward as they descend, under a small gabled canopy {photos}. "
            "It is a ceremonial entry for a working office building, and it shows the care given to brick detailing throughout the Centre {photos}{bg}.\n\n"
            "**Nearby.** Alcoa Court, the Malaysian Garden (with hanging chairs) and the Curtin Connect lawn lie just to the east and south-east, so the walk can continue into the WAIT-era core {osm}{artworks-json}. "
            "The interior houses senior administration and is not described in any source consulted.")

T["101"] = ("**Finding it.** Building 101 is one of the tight cluster of early buildings at the heart of the campus: the Chancellery is about 10 metres to the west, the Robertson Library about 8 metres to the east, and Building 109 almost touches it on the south {osm}. "
            "Its footprint, about 3,000 m2, is one of the larger in the central group {osm}.\n\n"
            "**What to look at.** Photographs show a two-storey building whose upper floor is a long band of plain grey concrete panels, with horizontal windows set into it, projecting slightly over a ground floor that is almost entirely glazed {photos}. "
            "Red brick piers and end walls frame this composition, and on the west end the upper windows are shaded by vertical concrete fins {photos}. "
            "The pairing of a heavy upper storey with a recessed, glassy base is a theme shared with Building 102 next door {photos}{bg}.\n\n"
            "**Viewpoints.** Alcoa Court, the lawn to the south-west, gives the best overall view, with a very large spreading tree and a low brick retaining wall in front of the building and a large \"101\" on the brick end wall {photos}{osm}. "
            "From the Sir Charles Court Promenade side, the Koi Pond with its green steel railings sits directly in front of a single-storey brick section {photos}{osm}. "
            "On the wall between Buildings 101 and 102 is Karim Jabbari's calligraphy mural You Are The World (2016), and the Malaysian Garden lies between 101 and 109 {artworks-json}.")

T["102"] = ("**Finding it.** Curtin Connect sits beside the Koi Pond, just west of Sir Charles Court Promenade and north of Building 101 {osm}. "
            "OpenStreetMap records it as two storeys on a compact footprint of about 900 m2 {osm}.\n\n"
            "**The facade.** Approach from the west, across the brick forecourt near Building 104, to see the building's most striking feature head-on. "
            "The whole upper storey is a long concrete box that overhangs the ground floor, and its face is cast in deep, irregular vertical relief, a pattern of ragged ribs and voids that catches raking light {photos}. "
            "Geyer Design described the building as a \"striking brutalist space\", and this relief is the clearest expression of that character {geyer-connect}{photos}. "
            "Below it the ground floor is recessed behind a row of slender columns, forming a shaded portico reached by a broad flight of steps with steel handrails {photos}.\n\n"
            "**Details.** On the east side, facing the pond, a yellow fascia marks the Curtin Connect entrance, set into the grey concrete wall beside a red-brick wing {photos}. "
            "Beside the Koi Pond on this side the art tour map records a WAIT logo displayed as an object, a reminder of the Institute that built the campus {artworks-json}. "
            "North-west of the building, by the promenade, is the Edible Garden, where visitors may pick fruit and herbs {artworks-json}.\n\n"
            "**Inside.** Curtin Connect is the University's student services counter, and its interior was planned as an open arrival space with meeting points and consultation rooms {geyer-connect}{properties-connect}. "
            "It is a public-facing space, but how freely visitors may walk through it is not stated in the sources consulted {bg}.")

T["103"] = ("**Finding it.** The Think Space is a long, low pavilion, about 50 by 18 metres, on the east-west axis between the Guild precinct (to the north, effectively touching it) and Curtin Connect (to the south) {osm}. "
            "Sir Charles Court Promenade runs past its east end, and Atkinson Forum opens about 30 metres to the east {osm}.\n\n"
            "**What to look at.** The building is essentially a flat roof on columns. A thin concrete slab with a deep fascia is carried on a continuous row of square concrete columns that stand well forward of the walls, so that a covered walk runs around the building {photos}. "
            "The enclosed rooms behind are of red brick and glass {photos}. The number \"103\" is mounted in large figures on the roof edge, and a \"low clearance\" sign hangs from the fascia, an indication of how low the roof is {photos}.\n\n"
            "**Viewpoints.** The south-east corner, from the lawn, shows the colonnade at its best: the columns step away in perspective under a large shade tree, with outdoor chairs set out on the grass in recent photographs {photos}. "
            "A 2022 photograph from the period when the building served as the library's temporary entrance shows a flowering climber trained over a pergola at the door and a herringbone brick forecourt {photos}. "
            "Look north from here to compare the flat-roofed pavilion with the tiled roofs of the Guild buildings beside it {photos}.")

T["104"] = ("**Finding it.** Building 104 lies west of the Think Space and just east of Whitlam Walk, with the main cafe's loading bay on its north side {osm}. "
            "OpenStreetMap divides it into three parts with a combined footprint of about 1,600 m2, and labels them The Main Cafeteria and the Common Ground Cafe {osm}.\n\n"
            "**What to look at.** The photograph taken from the west shows a two-storey building under a broad hipped roof of terracotta tiles with deep eaves {photos}. "
            "A projecting entrance porch with its own small gabled tile roof stands on brick piers at the centre, and a continuous band of grey-framed windows runs along the upper floor {photos}. "
            "Flagpoles stand in front, and the forecourt is a large circular garden bed retained by a low wall of limestone blocks {photos}. "
            "It is one of the clearest examples on campus of the tile-roofed, domestic strand of the WAIT palette, quite different from the flat-roofed concrete of Building 102 nearby {inherit-14873}{photos}.\n\n"
            "**Viewpoints.** A photograph from Beazley Avenue looks east along a broad lawn framed by pines and eucalypts to a tile-roofed building in the distance, one of the landscaped vistas that link the John Curtin Centre to the older core {photos}. "
            "A 2005 photograph shows the brick-paved service court and brick planters on one side of the building {photos}. "
            "The interior is a food hall; no source consulted describes it.")

T["105"] = ("**Approach.** The library is the tallest building in the central core, seven levels according to OpenStreetMap, on a footprint of about 76 by 60 metres {osm}. "
            "It is hemmed in closely: Building 101 is about 8 metres away on the west, the Curtin Medical Research Institute (305) about 18 metres to the east, and the Watson Lecture Theatres (307) to the north-east {osm}. "
            "The main approach in recent photographs is from the north-west, across a brick-paved forecourt planted with young trees and set with boulders and benches {photos}.\n\n"
            "**Reading the layers.** Walk around the building to see three generations at once. "
            "The original block of 1971-1972 reads as tall, nearly windowless towers of red brick at the corners, where the stairs, lifts and services were gathered, with concrete between {lib40-1972}{photos}. "
            "On the south side, older photographs (2005) show the 1991 extension: a sheer wall of blue-tinted glass hung between brick towers, with a sloping glazed roof over the entry at its foot {lib40-1981}{photos}. "
            "The 2020-23 refurbishment added the outer layer you see first from the north-west: vertical screens of perforated weathering steel, in a warm rust-brown, drawn across the upper floors, new glazing, a timber-lined entrance canopy, and a new glazed top floor under a thin, deeply overhanging roof plate {aia-library}{photos}. "
            "At ground level on the Henderson Court side a band of perforated, hit-and-miss brickwork forms the base {photos}.\n\n"
            "**Details.** Look up at the tops of the brick towers on the south side, where the parapets are finished in board-marked concrete {photos}. "
            "Large \"105\" numerals and the library's name are mounted on the brick at the north-west corner {photos}. "
            "From the slope below Atkinson Forum, on the south-west, a photograph shows the brick towers rising above a stepped lawn and stairs, with a mural visible on one wall {photos}.\n\n"
            "**Inside.** The refurbishment cut a central atrium with auditorium-style study stairs between levels two and three, and put an event space for 200 people, described by the architects as \"a room in the treetops\", on the new top floor {properties-library}{aia-library}{news-library-udia}. "
            "The main entry has been on level two, on the south side, since the 1991 extension {buildings-json}{lib40-1981}. Visitor access to the upper floors depends on library opening rules, which were not checked for this page {bg}.\n\n"
            "**Viewpoints.** The upper floors give the best view on campus of the WAIT roofscape: a photograph taken from level six looks east over the red tile roofs and brick ranges of the science buildings toward the Business School tower {photos}. "
            "On the ground, Henderson Court and the stand of pines called The Pines lie immediately south and south-east {osm}. Howard Taylor's sculpture Way Through (1977-78), the first major outdoor sculpture WAIT commissioned, stands about 20 metres to the north-east, between Atkinson Forum and Building 307 {artworks-json}{osm}.")

T["106"] = ("**Finding it.** The Guild precinct is a cluster of seven low buildings, 106A to 106G, spread over about 117 metres north to south between the Think Space (103) and the School of Population Health (400) {osm}{buildings-json}. "
            "Sir Charles Court Promenade runs along its east side and the Sculpture Garden lies just to the north-east {osm}.\n\n"
            "**What to look at.** This is the most domestic place in the central campus. The buildings are one and two storeys of red face brick under hipped roofs of terracotta tiles, with verandahs carried on posts that wrap around paved and planted courtyards {photos}. "
            "In the tavern courtyard, the beer garden of The Tav, the paving is irregular crazy-paved stone, and the verandahs make a continuous shaded edge on three sides {photos}{osm}. "
            "A 2005 photograph shows the Guild entrance as a small gabled brick pavilion with \"CURTIN STUDENT GUILD\" lettered across it above a wide arched opening {photos}.\n\n"
            "**Details.** On the western side, facing car park PE6, an external concrete stair climbs to an upper-level door beneath a tiled roof, and the brick walls carry louvred vents and timber or steel pergola members, the service face of the precinct {photos}. "
            "Compare the pitched tile roofs here with the flat concrete roof of the Think Space directly to the south: the two sit almost wall to wall {osm}{photos}.\n\n"
            "**Gaps.** Which Guild building, if any, was designed by Gus Ferguson is still unconfirmed, and the sub-buildings have not been dated individually {inherit-14873-guild}.")

T["107"] = ("**Finding it.** The pavilion stands on the eastern edge of Edinburgh Oval, beside Beazley Avenue and about 20 metres south-east of Curtin Stadium {osm}. "
            "OpenStreetMap shows a single-storey building of about 400 m2, angled to face across the oval, and records it as the home of the rugby club {osm}.\n\n" + NO_PHOTO)

T["108"] = ("**Finding it.** Building 108 is a long, narrow block, about 65 by 22 metres, running north to south between the Guild precinct and Building 408 {osm}. "
            "Its main entrance faces Sir Charles Court Promenade on the east, and Wesfarmers Court, an outdoor seating area, is just to the north-east {osm}.\n\n"
            "**What to look at.** The building is two storeys of red face brick under steep gabled roofs, so that from the south it reads like a large brick barn {photos}. "
            "On the long elevation a ribbon of windows runs along the upper floor between a concrete sill band and a concrete lintel band, and the gable ends to the north are almost blank brick {photos}. "
            "The entrance is the surprise: a boxy portal clad in bright red panels, with \"108\" lettered vertically on its face, pushed forward between tile-roofed brick wings {photos}. "
            "The red box marks the door clearly on a busy route, while the brick, gables and tile roofs tie the 2011 building to the Guild precinct next door {photos}{bg}.\n\n"
            "**Details.** The opening plaque, on the brick beside the entrance, names the building the Occupational Therapy and Social Work Learning and Research Laboratories and records its opening by Governor Ken Michael on 22 February 2011 {plaques}{photos}. "
            "Look south to see a tile-roofed covered walkway on brick piers, which continues the verandah language of the Guild buildings {photos}. "
            "The underside of Building 408's roof, about 30 metres to the north-east, carries HENSE's large multicoloured ceiling mural of 2016 {artworks-json}{osm}.")

T["109"] = ("**Finding it.** Building 109 sits between Building 101 and Building 201, facing the Whitlam Walk lawn and Alcoa Court on the west {osm}{photos}. "
            "The Malaysian Garden and the Dubai Garden lie along its western edge {osm}.\n\n"
            "**What to look at.** The building is best seen from across the lawn. Its upper storey is a broad drum of red face brick, curved in plan and pierced by a row of small square windows that reads almost as a frieze {photos}. "
            "Beneath it the ground floor is set back behind a curved verandah of slim steel posts, with horizontal metal sunshades over the windows {photos}. "
            "On the east side the curved brick upper floor oversails the ground floor on a single round column, and a corner window of dark glass is cut into the curve {photos}.\n\n"
            "**Viewpoints.** From Alcoa Court the forecourt is laid in herringbone brick crossed by pale concrete bands, with a curved bed of dragon trees and succulents and a flight of brick steps fanning toward the building {photos}. "
            "From the lawn on the west, the curve of 109 can be read against the rectilinear concrete of Building 201 just beyond it {photos}. "
            "The Malaysian Garden, between 101 and 109, has hanging chairs, and Howard Taylor's Cyclops (1965) stands at the north-east corner of 201, about 12 metres away {artworks-json}{osm}.\n\n"
            "**Gaps.** No source dates the building or names its architect, so its place in the campus chronology rests on its style alone {buildings-json}.")

T["110"] = ("**Finding it.** The operations and maintenance compound occupies the south-western part of the campus, about 45 metres north of Manning Road, beside the Field Trial Area {osm}. "
            "OpenStreetMap maps six buildings here with a combined footprint of about 4,600 m2, labelled Facilities Management, inside an area tagged as industrial land use {osm}.\n\n"
            "**Access.** It is a working depot, so it is best seen from outside {bg}. " + NO_PHOTO)

T["111"] = ("**Finding it.** The precinct lies on the north-western side of the campus, between Edinburgh Oval to the south-west and Beazley Avenue to the east, with the beach volleyball courts on its north-east side {osm}. "
            "Its combined footprint, stadium and dome together, is the largest of any single building number on the Bentley campus, about 6,300 m2 and some 166 metres long {osm}.\n\n"
            "**The dome.** Start at the dome, approached across the lawn from the north. "
            "It is a shallow dome of faceted silver aluminium panels, its surface broken into a pattern of triangles and hexagons, resting on a low drum of red brick {photos}. "
            "Grass banks have been mounded up against the base, so the dome seems to rise out of the ground, and arched openings in the brick lead in at ground level {photos}. "
            "Palms and tall pines stand around it {photos}. Since its 2026 reopening the dome has been an open pavilion for events and everyday use, so its frame can be seen from inside {properties-dome}{buildings-json}.\n\n"
            "**The stadium.** Walk east and south to see Curtin Stadium. Its main halls are tall boxes clad in white and pale grey metal panels, stepped in height, with large round ducts running down the walls {photos}. "
            "At their foot a long, low, glazed ground storey is covered by a roof whose edge sweeps in a shallow curve, which the builder describes as a crescent-shaped arch {photos}{doric-stadium}. "
            "Part of the lower wall facing the north-west is in warm orange-brown brick or cladding, a counterpoint to the white {photos}. "
            "At dusk the upper wall facing north-east is floodlit red, and the entry carries a dark panel with \"Welcome\" lettering and a pale leaf motif {photos}.\n\n"
            "**Details.** The plaque on a pier at the entry records the stadium's opening on 23 October 2009 by Priya Cooper, Paralympian, John Curtin Medallist and Curtin graduate {plaques}{photos}. "
            "The wide lawn to the south-east gives the best view of the full length of the stadium's curved canopy {photos}.")

T["112"] = ("**Finding it.** The pavilion stands on the south side of South Oval, beside Kyle Avenue, in the western part of the campus near Kurrajong Village {osm}. "
            "OpenStreetMap labels it the Guild Sports Pavilion and gives it a footprint of about 55 by 20 metres, long side facing the oval {osm}.\n\n" + NO_PHOTO)

T["113"] = ("**Finding it.** The stadium lies at the north-western corner of the campus, north of University Boulevard and UniLodge Twin Dolphin Hall {osm}. "
            "OpenStreetMap maps two pitches, Perth Hockey Stadium and Perth Hockey 2, laid out end to end over more than 200 metres {osm}.\n\n"
            "**What to look at.** The main pitch is a bright blue synthetic surface ringed by grass embankments that serve as informal terraces {photos}. "
            "On one side a grandstand of green seats sits under a light, low-pitched roof, with a floodlight gantry mounted on top, and further floodlight towers stand around the pitch {photos}. "
            "The administration building and grandstand are low, so the trees beyond remain the backdrop {photos}.\n\n"
            "**Viewpoints.** One of the best views is from above: a photograph taken from Twin Dolphin Hall looks down over the road to the whole blue pitch framed by pines {photos}. "
            "At ground level, the grass bank at the opposite side gives a frontal view of the grandstand, best in low morning light {photos}. "
            "The campus dataset notes a terracotta tile roof and common brick walls for the administration building; the photographs do not show these closely enough to confirm them {buildings-json}{photos}.")

KURRAJONG = ("**The village.** Kurrajong Village lies on the western side of the campus near Kent Street and the Kent Street shared path, with Kyle Avenue running along its northern side and South Oval beyond {osm}. "
             "The one photograph of the village, taken from the east along its access road, shows two- and three-storey residential blocks of red-brown face brick with paler cream or rendered bands, under hipped roofs of terracotta tiles, with small balconies framed in black {photos}. "
             "The road is lined with tall, smooth-barked eucalypts, and a Curtin sign marks the entrance {photos}. "
             "The village is student housing, so visitors should keep to the public road {bg}.")

T["114"] = ("**Finding it.** OpenStreetMap maps Rotary House as five linked parts, about 100 metres long east to west, sitting directly against George James House on its east side {osm}.\n\n" + KURRAJONG + "\n\n"
            "**Gaps.** Which of the blocks in the photograph is Rotary House is not stated in its caption, so the description above applies to the village as a whole {photos}.")

T["115"] = ("**Finding it.** Building 115 is isolated on the northern edge of the campus, about 130 metres north of the Medical School and the School of Design and the Built Environment {osm}. "
            "OpenStreetMap labels it Security, Parking and Traffic, on a footprint of about 320 m2 {osm}.\n\n"
            "**What to look at.** Photographs show a small single-storey building with a gabled roof and pale walls, a lower skillion-roofed wing, and \"Safer Community\" signs on the gable and the wing {photos}. "
            "It sits among trees beside a visitors' car park, signposted \"Curtin Security Visitors Parking\", with a parking pay station on the brick path to the door {photos}. "
            "It is a practical building of little architectural ambition, and its interest for a visitor is as the base of the team that keeps the campus safe around the clock {buildings-json}{bg}.")

T["116"] = ("**Finding it.** Guild House is the northernmost of the residential groups on the western edge of the campus, beside Kent Street, about 250 metres north of Erica Underwood House {osm}. "
            "OpenStreetMap maps eleven separate buildings spread over about 160 by 85 metres {osm}.\n\n"
            "**What to look at.** Photographs show two- and three-storey blocks with ground floors of red-brown face brick, upper storeys in cream or render, hipped roofs and timber balconies {photos}. "
            "A small square gazebo with a tiled roof marks the entry sign, and the access road curves between the blocks under pines and eucalypts, edged with bollards {photos}. "
            "The layout, of separate small blocks set in trees around a looping road, gives the group a village character similar to Kurrajong {photos}{bg}. "
            "It is student housing, so it is best seen from the access road {bg}.")

T["117"] = ("**Finding it.** The central plant building sits at the southern edge of the engineering group, on Brand Drive and Wark Avenue, about 10 metres south of Civil Engineering (206) {osm}. "
            "Its footprint is roughly square, about 26 by 23 metres {osm}.\n\n"
            "**What to look for.** Curtin Properties says the 2022 upgrade added a new facade screen whose materials were chosen to echo the refurbished Robertson Library {properties-b117}. "
            "If so, visitors who have seen the library's perforated weathering-steel screens can look for the same palette here {properties-b117}{bg}. "
            "No photograph was found to confirm how the screen was built. The Mediterranean Garden, in the courtyard between Buildings 202 and 203, is about 55 metres to the west {artworks-json}{osm}.")

T["118"] = ("**Finding it.** Don Watts House is the northern part of Kurrajong Village, mapped by OpenStreetMap as six buildings over about 120 by 110 metres, with South Oval immediately to the north-east and Kent Street about 25 metres to the west {osm}.\n\n" + KURRAJONG)

T["119"] = ("**Finding it.** Vickery House is on the eastern side of the campus, beside Hayman Road and about 55 metres east of Building 309 {osm}. "
            "OpenStreetMap maps 24 separate buildings over an area roughly 225 by 175 metres, the most spread-out group on the campus {osm}.\n\n"
            "**What to look at.** This is the most suburban place at Curtin. Photographs show single-storey units of cream and buff face brick under low hipped roofs of dark tiles, each with a verandah on brick piers and lattice screens over some windows {photos}. "
            "The units are scattered across lawns and linked by narrow brick paths, under very large smooth-barked eucalypts {photos}. "
            "The administration building at the entrance is similar, in cream brick with a hipped roof and a small gablet vent, and a skillion-roofed walkway on slim posts runs along one side {photos}.\n\n"
            "**Context.** The single-storey, six- and eight-bedroom units described by Curtin give a domestic scale quite unlike the newer residential towers at Exchange, and the contrast is worth seeing on the same walk {curtin-vickery}{photos}{bg}. "
            "It is student housing, so it should be viewed from the public paths {bg}.")

T["125A"] = ("**Finding it.** Building 125A is a small building of about 215 m2 near the southern entrance to the campus, within the area OpenStreetMap labels the Properties Plant Nursery, between Brand Drive and Chessell Drive {osm}. "
             "Its setting suggests a role connected with the grounds nursery, but no source confirms this {osm}{bg}.\n\n" + NO_PHOTO)

T["126"] = ("**Finding it.** The Field Trial Area lies in the south-western part of the campus, between the operations compound (110) and the Green Electric Energy Park (129A) {osm}. "
            "OpenStreetMap maps several small structures here (126A, 126B, 126D, 126K, 126Q), with a combined footprint of about 1,000 m2 scattered over an area some 68 metres square {osm}.\n\n"
            "**Access.** It is a research site, so it should be viewed from outside {bg}. " + NO_PHOTO)

T["127"] = ("**Finding it.** Building 127 stands on Kyle Avenue, opposite the Guild Sports Pavilion (112) and about 15 metres east of George James House {osm}. "
            "OpenStreetMap maps it as two parts with a combined footprint of about 500 m2 {osm}.\n\n" + NO_PHOTO)

T["128"] = ("**Finding it.** Japan House is at the south end of Kurrajong Village, about 8 metres south of George James House, with the water body OpenStreetMap calls Lake 2 about 25 metres to the south-west {osm}. "
            "Its two mapped parts form a roughly square group of about 37 metres a side {osm}.\n\n" + KURRAJONG)

T["129A"] = ("**Finding it.** The Green Electric Energy Park is a small site in the south-western part of the campus, beside the Field Trial Area {osm}. "
             "Its mapped building is about 13 metres square {osm}.\n\n" + NO_PHOTO)

T["129C"] = ("**Finding it.** The NGL Bore Facility is a small building of about 290 m2 between Japan House and the Field Trial Area {osm}.\n\n" + NO_PHOTO)

T["135"] = ("**Finding it.** Erica Underwood House stands beside Kent Street on the western edge of the campus, a long chain of 23 mapped buildings stretching over about 265 metres {osm}.\n\n"
            "**What to look at.** Photographs show two-storey residential blocks in two related colourways: cream or buff brick banded with stripes of red brick, and red brick banded with cream {photos}. "
            "Roofs are terracotta tile, hipped or gabled, some with small gablets, and the blocks are set along a brick-paved internal road {photos}. "
            "The striped brickwork is the most distinctive feature and repays a close look at the corners, where the bands wrap around {photos}.\n\n"
            "**Approach from Kent Street.** A broad flight of red brick steps, fanning out at the bottom and fitted with steel handrails, climbs from Kent Street between retaining walls of rough limestone blocks {photos}. "
            "At the entrance a stainless steel plaque set on a pier of limestone and cream brick tells Erica Underwood's story; it was installed for the University's 50 Years of Innovation celebrations, 1967 to 2017 {photos}{plaques}. "
            "It is student housing, so it is best seen from the street and the public stair {bg}.")

T["136"] = ("**Finding it.** George James House is the core of Kurrajong Village. OpenStreetMap maps twelve buildings over about 240 by 90 metres, including the village reception (136J) and common room (136K) {osm}. "
            "Rotary House adjoins it on the west and Japan House is just to the south {osm}.\n\n" + KURRAJONG)

T["153"] = ("**Finding it.** Building 153 sits in the tight space between the Business School buildings (402 and 407) and the School of Nursing (405), each about 10 metres away {osm}. "
            "OpenStreetMap labels it a substation with a roof garden, and maps the roof as the \"153 Roof Green Space\" {osm}.\n\n"
            "**What to look at.** This is a utility building treated as a small piece of landscape architecture. Its plan has softly rounded corners, and its walls are panels of perforated metal patterned with loose, swirling lines {photos}. "
            "At night the panels are lit from behind in green, so the pattern glows against the dark {photos}. "
            "The flat roof is a raised terrace, reached by steps and ringed by a stainless steel balustrade, and \"153 Substation\" is lettered on the fascia {photos}{osm}.\n\n"
            "**Viewpoints.** Stand on the herringbone brick plaza around it to see the substation against the white tower of Building 402 behind {photos}. "
            "The Sculpture Garden, with David Jones's Mardarburdar Alignment II, is about 40 metres to the west {artworks-json}{osm}.\n\n"
            "**Gaps.** No source gives the date or designer of the present enclosure.")

T["154"] = ("**Finding it.** Building 154 stands near the north-eastern corner of the Bentley campus, between Koorliny Way and Hayman Road, about 30 metres north-east of Building 408 {osm}. "
            "Its footprint is about 40 by 34 metres {osm}.\n\n" + NO_PHOTO)

T["155"] = ("**Finding it.** Building 155 is a long, narrow building, about 45 by 12 metres, on the south side of Kyle Avenue, between Building 127 and Townsing Drive {osm}.\n\n" + NO_PHOTO)

# ---------------------------------------------------------------- 200s

T["200A"] = ("**Approach.** The John Curtin Centre's southern building faces Beazley Avenue across a landscaped mound, with The Forum, the grassed court of the Centre, to its north and Whitlam Walk running north from its north-east corner {osm}{photos}. "
             "From the street it is a two-storey block of red face brick, banded at regular intervals with thin grey courses, its name lettered along the parapet (\"John Curtin Gallery\") and along a lower band (\"John Curtin Prime Ministerial Library\") {photos}. "
             "The ground floor is recessed and glazed, so the brick mass appears to float {photos}.\n\n"
             "**The gallery entrance.** The entrance to the John Curtin Gallery is a deep, square-cut portal in the brick, with granite-clad piers at its base and small deep-set square windows on either side {photos}. "
             "The soffit of the portal is painted in vivid colours, and the gallery's triangular rainbow logo is mounted inside it {photos}. "
             "Two tall, tapering steel poles stand like torches at either side {photos}. The composition is formal and symmetrical, in keeping with the axial plan of the whole Centre {jcpml-construction}{photos}.\n\n"
             "**Whitlam Walk.** From the north-east corner, walk north along the colonnade toward the Chancellery. "
             "A pitched roof on round granite-finished columns, braced by steel struts, alternates with deep brick portals, and the ceiling carries pendant chevron marks that point the way {photos}. "
             "Looking back south, the same portals frame the library {photos}.\n\n"
             "**Inside.** The library occupies mainly the first level, with exhibition space, a theatrette and the gallery on the level above, and the library opened to the public in February 1998 {jcpml-construction}. "
             "The gallery and the JCPML's exhibitions are the parts of the Centre most likely to be open to visitors, but opening hours were not checked for this page {bg}.")

T["200B"] = ("**Finding it.** The Professional Services Hub is wedged between the John Curtin Centre (200A) on the west and Building 201 on the east, effectively joined to both, with Whitlam Walk passing its north side {osm}. "
             "Its two mapped parts total about 1,050 m2 {osm}. "
             "Liam Dee's 2016 mural Campus Current, between Buildings 210 and 213, is about 45 metres to the south-east {artworks-json}{osm}.\n\n" + NO_PHOTO)

T["201"] = ("**Finding it.** Building 201 is a long block, about 110 by 43 metres, that closes the southern side of the central core; OpenStreetMap records it as seven levels on its sloping site {osm}. "
            "Sir Charles Court Promenade runs along its east side, and its south-west entry is mapped as B201 L2 Entry South, a reminder that the ground falls away to the south {osm}.\n\n"
            "**The north entrance.** Start on the north side. The facade is a concrete frame whose floor bands are board-marked, infilled with red brick, and a terracotta tile roof shows above the parapet {photos}. "
            "A concrete entrance canopy still carries the cast lettering \"ARCHITECTURE & PLANNING\", a trace of the school that taught here for five decades {photos}{archau-dbe}. "
            "Semicircular steps, in brick and concrete, fan out from the doors {photos}. "
            "Two sculptures stand on the forecourt: a grey block pierced by a single round \"eye\", which matches the name of Howard Taylor's Cyclops (1965), placed at this corner by the art tour map, and in front of it a sandstone-coloured arch of crowded carved figures that no source consulted identifies {artworks-json}{photos}. "
            "Cyclops came to Curtin from the ANZ Bank when the bank's Perth headquarters was demolished in 1989 {artworks-json}.\n\n"
            "**The south side.** Walk round to the south, toward Building 213. Here the building is at its most sculptural: off-form concrete walls, curved balconies and a cylindrical concrete drum carried on a single column, above a wide stair that climbs between concrete walls {photos}. "
            "This is one of the best places on campus to see the expressive possibilities of WAIT-era concrete {photos}{bg}.\n\n"
            "**Details.** The bronze plaque, on brick laid with pale mortar, records the opening by H.D. Evans, Minister for Lands, Agriculture and Immigration, on 26 March 1971 {plaques}{photos}. "
            "On the promenade side, look along the building's concrete and brick flank, with limestone garden walls and an interpretive sign at the path's edge {photos}.")

DAP = ("**The precinct.** Buildings 202, 203 and 212 form the Design and Art Precinct at the south end of Sir Charles Court Promenade, around the Design and Art Courtyard and the Mediterranean Garden, which lies between 202 and 203 {osm}{artworks-json}. "
       "The Cycle Hub's curving green roof and the Creative Quarter lie just to the north {osm}{photos}.")

T["202"] = ("**Finding it.** Building 202 is the largest of the three precinct buildings, about 3,900 m2 in two mapped parts, sitting between the promenade and Building 203 {osm}.\n\n" + DAP + "\n\n"
            "**What to look at.** The eastern end shows the original character of the buildings: long single-storey ranges of red face brick under roofs of orange terracotta tile, with a repeated row of small gables or rooflights along the side {photos}. "
            "The new arrival point, facing the Creative Quarter to the north, is a contrast: a squarer entrance block of red brick with large \"202\" numerals, a thin flat steel canopy, and beside it a tall pylon of perforated weathering steel lettered \"Design & Art\" {photos}{properties-dap}. "
            "The planting in front is of grasses, cycads and palms {photos}.\n\n"
            "**Inside.** The rebuilt part of 202 holds an \"internal street\" that doubles as a gallery and the main gallery known as the Project Research Space {properties-dap}{aia-dap}. "
            "Exhibitions are the likeliest reason for a visitor to go in; access was not checked for this page {bg}.")

T["203"] = ("**Finding it.** Building 203 is a narrow block, about 55 by 18 metres, running north to south along Brand Drive on the eastern edge of the precinct, about 9 metres east of Building 202 {osm}. "
            "OpenStreetMap labels it Sculpture {osm}.\n\n" + DAP + "\n\n"
            "No photograph specifically of Building 203 was found, so its exterior is not described here {buildings-json}.")

T["204"] = ("**Finding it.** Building 204 is the five-storey engineering block on the north side of the engineering group, between Henderson Court Upper (The Pines) and Rob Riley Walk {osm}. "
            "The Engineering Pavilion (215) is about 8 metres to the south and is linked to it by a bridge {osm}{trcb-215}.\n\n"
            "**What to look at.** From the north-west, the building shows four and five storeys of red face brick crossed by concrete floor bands and long strips of windows {photos}. "
            "From the 215 bridge, which leads straight to an upper entrance, the building reads as strongly horizontal off-form concrete, with long bands of glazing shaded by sloping canopies of ochre corrugated metal {photos}. "
            "The east end is a tall, almost blank wall of off-form concrete with a single vertical stack of windows, the expression of a stair tower {photos}.\n\n"
            "**Details.** A ramp approaching the building from the north-west has balustrade panels painted with a yellow and blue Aboriginal-style design {photos}. "
            "The Guild cafe in the basement has outdoor seating on the south-east side {buildings-json}{osm}. "
            "Two 2016 murals are on the building: Stormie Mills's monochrome astronaut, The Truth Stops Every Conversation, at the south-east corner, and Jae Criddle's crowd of misshapen walking figures at the east end {artworks-json}. "
            "The bronze plaque records the opening by the Federal Minister for Education, Kim E. Beazley, on 8 November 1974 {plaques}{photos}.")

T["205"] = ("**Finding it.** Building 205 is a three-storey block, about 80 by 50 metres, at the centre of the engineering group: it adjoins Building 216 on the west and Building 206 on the east, with the Engineering Pavilion just to the north and the Cycle Hub at its south-west corner {osm}.\n\n"
            "**What to look at.** The rear, facing south, is the clearest lesson in how the engineering buildings are built. "
            "A concrete frame of columns and floor beams is fully expressed on the facade, and the panels between are filled with red brick or glazing {photos}. "
            "Above, the roofline steps up in monitor or sawtooth forms that bring light into the workshops, and at ground level a corrugated metal canopy in ochre runs along the wall over a row of red roller shutters {photos}.\n\n"
            "**Details.** On the north side the ground floor opens into a covered passage beneath the concrete upper floors, where one wall is faced with large curved panels in orange and yellow {photos}. "
            "The bronze plaque is on a brick pier beside this passage and records the opening by Andrew Mensaros on 6 May 1977 {plaques}{photos}.")

T["206"] = ("**Finding it.** Civil Engineering is on the eastern side of the engineering group, beside Wark Avenue, with Building 205 adjoining on the west and the central plant (117) just to the south {osm}. "
            "Its footprint is about 77 by 60 metres {osm}.\n\n"
            "**What to look at.** The single photograph shows only part of the building: a low, grey, metal-clad wing with a blue roof and curved eaves, in a garden of banksias and grasses on gravel {photos}. "
            "Along the other side of the path runs a brick building with a steel-framed covered walkway {photos}. "
            "Which parts are 206 and which belong to its neighbours is not clear from the photograph alone, so the building's overall form is not described here {photos}.")

T["207"] = ("**Finding it.** Spatial Sciences is a three-storey block, about 60 by 25 metres, running north to south on the eastern side of the engineering group, with Rob Riley Walk on its west {osm}.\n\n"
            "**What to look at.** The long facades are red face brick with concrete floor bands, and their most memorable feature is the row of white metal louvred sunshades, like hoods, projecting over the windows {photos}. "
            "An elevated concrete walkway leaves the building at upper level to connect with a neighbour {photos}. "
            "The north entrance has a full-height, narrow strip of glazing marking the stair, and the parapet is capped with a white band that steps at an angle {photos}.\n\n"
            "**The west entrance.** A newer entrance on the west side is the most striking part. "
            "A tower of grey precast concrete with angled slit windows, a tall panel of dark glazed brick, and a blue steel portal frame at the door are set against the older brick wings, whose walls step in a sawtooth of angled brick piers {photos}. "
            "Its date and designer are not recorded in any source consulted {buildings-json}.\n\n"
            "**Nearby.** The two 2016 murals on the east and south-east of Building 204 are about 8 metres to the north {artworks-json}{osm}.")

T["208"] = ("**Finding it.** Building 208 stands at the south-western corner of the Creative Quarter, just south of Building 209 and north of the School of Education (501) {osm}. "
            "OpenStreetMap maps it in three parts of two and four levels, with the QuARTer Gallery as 208A {osm}.\n\n"
            "**What to look at.** The building is best known for its murals, but its form is distinctive too. "
            "Photographs show four-storey blocks capped by hipped roofs of terracotta tile with deep eaves, sitting like hats on top of plain walls {photos}. "
            "Several of those end walls are painted from top to bottom, and from the car park to the south-west the blocks of 208 and 501 read as two painted towers under tile roofs {photos}. "
            "On the east, a dark grey entry block printed with a lacy, filigree pattern sits under concrete balcony slabs, beside a wall covered with a large, colourful collage mural {photos}.\n\n"
            "**The murals.** This building carries more of the 2016 PUBLIC Campus works than any other: Borondo's multi-level Limits at the east end, Add Fuel's tile-pattern Upwards Descent wrapping a curved surface on the north-east side, Karim Jabbari's calligraphy Joussour (Bridges) on the north side, Tellas's Pinnacles landscape To the Desert at the west end and Hayley Welsh's Create Your Door at the north-west corner {artworks-json}. "
            "Lou Lambert's sculpture Loco Form stands on the lawn to the east {artworks-json}. A walk around the building, clockwise from the Creative Quarter, takes in all of them {osm}{bg}.\n\n"
            "**Viewpoints.** From the Cycle Hub, a photograph shows a large monochrome mural of a figure on one of the tile-roofed blocks, framed by tall pines {photos}.")

T["209"] = ("**Finding it.** Building 209 is a four-storey block, about 52 by 28 metres, on the north side of the Creative Quarter, between the Centre for Aboriginal Studies (211) on the west and Rob Riley Walk on the north {osm}. "
            "The outdoor terrace OpenStreetMap calls the 209 Steps is at its north-west corner {osm}.\n\n"
            "**What to look at.** This is one of the warmest-coloured buildings on campus. Photographs show walls of orange-red face brick with pale, sandstone-coloured precast window surrounds and sills {photos}. "
            "On the east side the ground floor carries a verandah with slender columns and a steel balustrade, set behind a low limestone retaining wall under pines and plane trees {photos}. "
            "The entrance front, to the north-east, is nearly symmetrical, with a curved brick bay rising through the full height at the centre and a rounded balcony at the top, and a shallow curved canopy over the door at the head of a flight of stone steps {photos}.\n\n"
            "**Details.** At the back, a courtyard is crossed by a curving brick path, with a steel-framed pergola, a curved concrete balcony and a short stair down into an undercroft entry {photos}. "
            "Two 2016 murals are on the building: Amok Island's Banksia Menziesii on the south-west side, depicting a banksia that grows on campus, and Jessee Lee Johns's Wide Open Road, a country service station, on the south side {artworks-json}.\n\n"
            "**Gaps.** No source dates the building. Its brick, precast trim and curved central bay suggest the 1980s or 1990s, but this is an inference from style {bg}.")

T["210"] = ("**Finding it.** Building 210 lies just south of Building 201 and west of Building 204, on Rob Riley Walk, with the Mallokup cafe's outdoor seating (mapped as the Vege Patch seating) on its south side {osm}. "
            "OpenStreetMap maps four parts, including the Elizabeth Jolley and Norman Dufty lecture theatres and Mallokup {osm}.\n\n"
            "**What to look at.** Photographs show two entrances at different levels, a reflection of the slope: an upper entrance to the Elizabeth Jolley Lecture Theatre, and a lower entrance beside Mallokup, which was under renovation in December 2023 {photos}. "
            "A plaque honours Elizabeth Jolley {photos}. "
            "Liam Dee's mural Campus Current (2016) is between this building and Building 213 {artworks-json}.\n\n"
            "**Gaps.** The photographs were not downloaded at a resolution that allows the building's materials to be described with confidence, so its form is left for a site visit {photos}.")

T["211"] = ("**Finding it.** The Centre for Aboriginal Studies stands on the western side of the Creative Quarter group, about 9 metres west of Building 209, between Chessell Drive and Rob Riley Walk {osm}. "
            "OpenStreetMap records two levels on a footprint of about 55 by 46 metres {osm}.\n\n"
            "**What to look for.** The Centre describes the building as circular in plan, following the curl of its karda (goanna) logo, built of wood and stone, ochre in colour and naturally lit {karda-building}. "
            "Walk around the outside to follow the curve, and compare its organic plan with the rectangular blocks of the surrounding humanities buildings {karda-building}{bg}. "
            "Rob Riley Walk, named for the Aboriginal leader, passes the north side {osm}{bg}.\n\n"
            "**Inside.** The heart of the building is the Midgegooroo Meeting Place, a foyer with a circular floor mosaic inspired by a painting by Joan Martin, showing groups gathering around a central meeting place {karda-building}{archives-cas}. "
            "A photograph taken from above shows this foyer {photos}. "
            "The plaque records the opening by Gough Whitlam and Richard \"Bulmurn\" Wilkes on 4 August 1994 {plaques}.\n\n"
            "**Gaps.** The photographs were not available at a resolution that allows the exterior materials to be described here beyond the Centre's own account {photos}.")

T["212"] = ("**Finding it.** Building 212 is the southernmost of the precinct buildings, about 60 by 53 metres, beside the promenade, with the Mushallah (510) about 9 metres to the south {osm}. "
            "OpenStreetMap labels it Textiles and Printmaking {osm}.\n\n" + DAP + "\n\n"
            "**What to look at.** Photographs show Building 212 behind Building 202 and a side entrance set in brick {photos}. "
            "These photographs were not available at a resolution that allows more detail, so the building's form is left for a site visit {photos}.")

T["213"] = ("**Finding it.** The Tim Winton Lecture Theatre is a compact block of about 43 by 25 metres, about 12 metres west of Building 210 and 24 metres south of Building 201 {osm}. "
            "Liam Dee's mural Campus Current is on the wall facing Building 210, almost at its north-east corner {artworks-json}{osm}.\n\n"
            "**What to look at.** Photographs show the building from above and below, with a lower entrance on the sloping site {photos}. "
            "Stand between 210 and 213 to see the two theatres named for Elizabeth Jolley and her student Tim Winton face each other across the path, an arrangement Curtin chose deliberately {news-winton}{osm}.\n\n"
            "**Gaps.** The photographs were not available at a resolution that allows the building's materials to be described here {photos}.")

T["215"] = ("**Finding it.** The Engineering Pavilion fills a slot between Buildings 204 (north) and 205 (south), on Rob Riley Walk, and a suspended walkway links it to its neighbours {osm}{trcb-215}.\n\n"
            "**What to look at.** Go first to the lawn on the side of the atrium. The glazed atrium wall is crossed by a giant white steel diagrid, a row of X-shaped frames that brace the glass, with large \"215\" numerals behind {photos}{bge-215}. "
            "This is the bracing that let the engineers do without several concrete shear walls {bge-215}. "
            "Yellow projecting window hoods pick up the yellow hoods on the brick building beside it {photos}.\n\n"
            "**The other faces.** From the south-east and north-west, the building is a box clad in grey panels with a slightly speckled finish, jointed in an irregular pattern, over a dark brick base {photos}. "
            "\"ENGINEERING PAVILION\" is lettered vertically on one corner, and a faceted, folded wall of beige panels wraps part of the ground floor {photos}. "
            "On the south-east a tower clad in dark brick carries a stack of small balconies {photos}.\n\n"
            "**Inside.** The triple-height atrium and the 19 by 17 metre exhibition space, roofed by three bow-string trusses of glued laminated timber, are the interiors to see {bge-215}. "
            "Whether they are open to casual visitors was not checked {bg}.")

T["216"] = ("**Finding it.** The Lyn Beazley Academy is a four-storey block of about 1,000 m2 on Sir Charles Court Promenade, joined to Building 205 on the east, with the Cycle Hub just to the south {osm}. "
            "OpenStreetMap still labels it Engineering Pavilion {osm}.\n\n"
            "**What to look at.** Photographs show the building from Sir Charles Court Promenade and from the north, and a sign reading \"Innovation\" {photos}. "
            "Its architects present it as a new gateway to the engineering precinct, with pedestrian links through formerly underused spaces between buildings, so look for those links at ground level {trcb-216}. "
            "The photographs were not available at a resolution that allows more detail, so the building's materials are left for a site visit {photos}. "
            "The Native Garden, on the promenade east of 208 and 209, is about 15 metres to the south-west {artworks-json}{osm}.")

T["217"] = ("**Finding it.** The Cycle Hub sits at the north end of the Creative Quarter, beside Sir Charles Court Promenade, with Building 205 at its north-east corner and the Design and Art Precinct about 20 metres to the south {osm}.\n\n"
            "**What to look at.** The hub is a low pavilion enclosed by continuous curved walls of frameless glass, under a roof edged with a thick, rounded band of grey {photos}. "
            "At one end the roof edge sweeps down to meet the ground, so the roof becomes a slope you can walk up {photos}{aia-bikehub}. "
            "OpenStreetMap maps the top as the 217 Roof Garden, and its architects designed it as a terrace for outdoor lectures and screenings {osm}{aia-bikehub}. "
            "A single external concrete column sweeps from the ground to the roof {aia-bikehub}.\n\n"
            "**Viewpoints.** The curving white edge of the green roof is visible from much of the Creative Quarter, and photographs of Buildings 202 and 208 include it in the foreground {photos}. "
            "From the roof terrace you can look across the Creative Quarter to the murals on Building 208 {osm}{bg}.")

# ---------------------------------------------------------------- 300s

T["300"] = ("**Finding it.** The Life Sciences Building is a long block, about 96 by 39 metres, on the eastern side of the science group, close to Hayman Road {osm}. "
            "It is tightly packed among its neighbours: Building 305 adjoins it on the west and Building 304 on the south {osm}.\n\n"
            "**What to look at.** The Hayman Road facade is a textbook example of the frame-and-infill system used across the WAIT science buildings. "
            "A grid of concrete columns and floor beams is fully expressed, the panels between are red face brick, and a continuous band of windows runs along the upper floor {photos}. "
            "At ground level a vehicle passage runs right through the building, under the frame {photos}. "
            "A road crossing in front is painted with a colourful pattern {photos}.\n\n"
            "**The west side.** Along the west side a covered walkway passes beneath a grey steel bridge that links the buildings at upper level, with balconies above and a newer addition clad in grey panels {photos}.")

T["301"] = ("**Finding it.** Physical Sciences is a long, thin block, about 105 by 23 metres, running east to west on the south side of Henderson Court, with Wark Avenue along its south side {osm}.\n\n"
            "**What to look at.** From the south-west, photographs show a long three-storey range of red face brick crossed by continuous concrete floor bands, with the windows recessed between projecting brick piers, giving a strong vertical rhythm {photos}. "
            "In front is a rose garden with small memorial plaques, and behind, an elevated concrete walkway crosses the road {photos}. "
            "From Henderson Court, the building's end shows heavier, more blocky massing, with deep concrete parapet bands, an upper storey that steps out over the one below, and slot windows between brick piers {photos}. "
            "A blue sign there reads \"Physics, Astronomy, Medical Imaging\" {photos}.\n\n"
            "**Gaps.** inHerit lists the original Physics buildings among the Brutalist originals, but the match with Building 301 is not confirmed {inherit-14873}{buildings-json}.")

T["302"] = ("**Finding it.** Building 302 sits just south of the Vin Davies Building (303), with Henderson Court about 25 metres to the north-west {osm}. "
            "OpenStreetMap maps the Davis Lecture Theatre and a covered area {osm}.\n\n"
            "**What to look at.** The building is low and long, of grey board-marked concrete, its walls lit by a high band of small windows {photos}. "
            "From Henderson Court the most beautiful feature appears: a low terracotta tile roof rests on grey concrete walls into which a pattern of vertical slots and recessed rectangles has been cast, almost like a carved screen {photos}. "
            "Palms and cycads are planted in front {photos}.\n\n"
            "**The Hayman Theatre.** The 2021 upgrade added a covered foyer and entry along one side. "
            "Under a board-marked concrete slab, whose timber texture is clear on the soffit and the columns, a steel-railed platform and ramp lead to entrances marked with large numerals and the words \"Hayman Theatre\" {photos}. "
            "The architects describe a band of gold running through floor tiles and ceiling paint, and in photographs a gold-painted ceiling with steel trusses can be seen over part of the walkway {aia-hayman}{photos}. "
            "From the east, the entrance canopy carries the \"302\" and \"HAYMAN THEATRE\" signs, beside a concrete forecourt and jacarandas {photos}.\n\n"
            "**Note.** Chris Nixon's 2016 ceiling work Outside In, recorded on the 2021 art map at this building, was dropped from the 2026 tour {artworks-json}.")

T["303"] = ("**Finding it.** The Vin Davies Building is a block of about 64 by 52 metres arranged around a central courtyard, with Henderson Court to the west {osm}{photos}. "
            "It adjoins Building 305 at its north-west corner and Building 300 is just to the north-east {osm}.\n\n"
            "**The Henderson Court entrance.** The west entrance is a direct lesson in the building's materials. "
            "Concrete floor bands run across the facade and red brick piers rise between narrow vertical windows {photos}. "
            "A deep concrete canopy carries the name \"Vin Davies Building\", and a brick stair with steel handrails leads up to the doors {photos}. "
            "It is fitting that the building named for the architect of the first campus shows his palette of brick and off-form concrete so plainly {archives-vin-davies}{photos}.\n\n"
            "**The courtyard.** Inside the block, the courtyard is paved in concrete with brick bands, with a limestone planter, a plain concrete wall and outdoor tables, overlooked by long ranges of one to three storeys {photos}.\n\n"
            "**Viewpoints.** A photograph from level six of the Robertson Library looks east across 303 and its neighbours, a good way to understand the courtyard plan and the tiled roofs of the science buildings from above {photos}.")

T["304"] = ("**Finding it.** Building 304 is a four-storey block, about 57 by 24 metres, on Brand Drive at the eastern edge of the science group, directly south of Building 300 {osm}.\n\n"
            "**What to look at.** The building is defined by its horizontal layering. Each floor is wrapped by a broad, pale grey fascia, and between the fascias run continuous bands of glazing, so that the floor plates read as stacked trays {photos}. "
            "One end wall is clad in dark grey ribbed metal punctured by square windows in a loose, scattered pattern, and the glazed ground floor is set back beneath the floors above, with portions of red brick {photos}. "
            "Large \"304\" numerals are mounted on the first-floor band, and the logos of Curtin and the Grains Research and Development Corporation are on the parapet {photos}.\n\n"
            "**At night.** After dark the laboratory ceilings glow orange through the glazing, which puts the science on show, as Curtin described {photos}{properties-b304}.\n\n"
            "**Details.** The plaque, mounted on polished concrete or terrazzo beside a timber reveal, records the opening by the Minister Mark Lewis on 7 December 2016 {plaques}{photos}. "
            "The atrium artwork in coloured glass described by Curtin Properties is inside and was not photographed {properties-b304}.")

T["305"] = ("**Finding it.** Building 305 is very long and thin, about 115 by 16 metres, running east to west just east of the Robertson Library, with Building 300 adjoining its east end and 303 at its south-east {osm}.\n\n"
            "**What to look at.** From the west end, photographs show three storeys of red face brick crossed by grey concrete floor bands, with an external concrete stair of dog-leg flights and steel balustrades attached to the end wall {photos}. "
            "On top, a lighter added level in grey metal panels and corrugated sheet is evidence of the 2010-12 refurbishment {photos}{news-chiri}. "
            "An elevated concrete walkway passes close to the west end {photos}.\n\n"
            "**The long facade.** From the north-west, the long facade shows brick piers and narrow vertical windows between concrete bands, a flat canopy over the entrance, and tall exhaust stacks above the roof {photos}. "
            "A brick path and steps climb toward it through gardens of palms and tree ferns, with the blank concrete wall of Building 307 on the left {photos}.")

T["306"] = ("**Finding it.** Building 306 lies in the north-eastern part of the science group, near Hayman Road, about 5 metres east of the Watson Lecture Theatres (307) and next to Building 308 {osm}. "
            "OpenStreetMap labels it Pharmacy {osm}.\n\n"
            "**What to look at.** From across the Hayman Road car park, the building is two storeys of the familiar WAIT construction: concrete bands and red brick piers framing narrow vertical windows {photos}. "
            "The entrance is under a flat concrete canopy with a yellow name strip {photos}. "
            "The tower of Building 402 can be seen beyond, to the north-west {photos}.")

T["307"] = ("**Finding it.** The Watson Lecture Theatres stand between the Robertson Library (to the south-west) and Building 306 (to the east), with Atkinson Forum about 30 metres to the west {osm}.\n\n"
            "**What to look at.** This is one of the most powerful small buildings on the campus. "
            "The theatres form a tall, blank box of off-form concrete, its surface marked by horizontal formwork lines and streaked by weathering {photos}. "
            "At the bottom the concrete curves inward, as if scooped away, over a recessed plinth of red brick, so the heavy box seems to hover {photos}. "
            "On the south side the edge of a terracotta tile roof shows above the concrete, a reminder of the campus's tile palette even here {photos}. "
            "Lush planting of tree ferns and palms softens the base {photos}.\n\n"
            "**The courtyard.** A steel-framed covered walkway leads into a small formal courtyard with a circular lawn and a tiered fountain at its centre, concrete benches, and brick walls with panels of open breeze-block brickwork {photos}. "
            "It is one of the quieter places in the central campus {photos}{bg}.\n\n"
            "**Nearby.** Howard Taylor's Way Through (1977-78) stands between Atkinson Forum and this building {artworks-json}.")

T["308"] = ("**Finding it.** Building 308 is a large block of about 2,100 m2, in two mapped parts, on the north-eastern side of the science group near Hayman Road, with Buildings 306, 310 and 404 close by {osm}. "
            "OpenStreetMap labels it Biomedical Sciences {osm}.\n\n"
            "**What to look at.** The only photograph shows it at a distance from Hayman Road, beyond Building 306: a lower brick building with an upper wall rendered or clad in orange, and a tile roof {photos}. "
            "That is not enough to describe the building as a whole. The Shade Garden and the Spiritual Garden are a short walk to the north-west, by Building 310 {artworks-json}{osm}.")

T["309"] = ("**Finding it.** Building 309 is on the south-eastern edge of the science group, adjoining New Technologies (314) on its west and about 55 metres west of Vickery House {osm}. "
            "OpenStreetMap labels it the Computing Centre {osm}.\n\n"
            "**What to look at.** This building is different from its neighbours. Photographs show low walls of buff and cream face brick under mono-pitch roofs of terracotta tile with deep eaves {photos}. "
            "Tall, narrow windows are set in a regular rhythm between brick piers, and a higher clerestory band with small windows rises behind the main roof {photos}. "
            "At the north-east corner the brick end walls are cut at the angle of the roof slope {photos}. "
            "The garden is of native grasses and shrubs in gravel, under eucalypts {photos}.\n\n"
            "**The plaque.** A brass plaque on the cream brick records that the building was opened on 26 November 1971 by Sir Ian Wark, first chairman of the Commonwealth Advisory Committee on Advanced Education from 1965 to 1971 {plaques}{photos}. "
            "Wark's committee oversaw the federal funding of colleges such as WAIT, so the choice of opener was apt {bg}. "
            "The building is therefore one of the earliest dated buildings on the campus, and its pale brick and pitched tile roofs show a quite different side of WAIT's early architecture from the concrete of 201 or 307 {plaques}{photos}{bg}.")

T["310"] = ("**Finding it.** Building 310 is a small building of about 740 m2 just north of Building 308 and south-west of the clinics in Building 404 {osm}. "
            "The Shade Garden lies along its west side and the Spiritual Garden, with hidden murals by James Giddy according to the Hidden Treasures map, is just to its north {artworks-json}{osm}.\n\n"
            "**What to look at.** Photographs show a single-storey building of red face brick piers and panels under a deep, plain band of grey concrete that wraps the whole building, with concrete hoods over the windows and a low hipped roof of terracotta tiles above {photos}. "
            "A raised central roof carries a striking cluster of tall red cylindrical vent pipes, gathered like a bundle, which serves as a landmark when the building is seen across the surrounding lawns {photos}. "
            "A brick path leads to it through a small lawn with a bench {photos}.")

T["311"] = ("**Finding it.** Applied Science is a near-square block, about 53 by 51 metres, east of Physical Sciences (301) and south of Building 304, close to Brand Drive {osm}.\n\n"
            "**What to look at.** This is the best place on campus to see board-marked concrete close up. "
            "The texture of the timber formwork is plain on the columns, and the walls between are of pale grey masonry blocks {photos}. "
            "The south entrance is under a deep, cantilevered concrete canopy with \"APPLIED SCIENCE\" cast in raised letters on its fascia, carried on two massive square columns {photos}. "
            "Above, the upper floors have recessed windows with dark louvred infill and small red hoods {photos}. "
            "A side entrance opens into a courtyard with decking and seating {photos}.\n\n"
            "**Details.** The bronze plaque is fixed to a board-marked column and records the opening by the Commonwealth Minister for Education, Wal Fife, on 26 July 1980 {plaques}{photos}.")

T["312"] = ("**Finding it.** Geology is a three-storey block, about 49 by 25 metres, just north of New Technologies (314) and west of Building 309, on Wark Avenue {osm}.\n\n"
            "**What to look at.** Opened in 1990, the building takes a picturesque, domestic approach quite unlike its 1970s neighbours {plaques}{photos}. "
            "Photographs show red-brown face brick under steep terracotta tile roofs with prominent gables and half-hipped and mansard-like forms, with upper windows set into the roofs and tall glazing filling a gable {photos}. "
            "The entrance is under a small gabled porch on brick piers {photos}. "
            "Dense native planting surrounds it {photos}.\n\n"
            "**Details.** The bronze plaque on the brick records the opening by the Federal Minister for Employment, Education and Training, John Dawkins, on 15 June 1990 {plaques}{photos}. "
            "Dawkins's reforms created the Unified National System that had brought Curtin university status, so his visit marked the institution's new position {bg}.")

T["314"] = ("**Finding it.** New Technologies is a four-storey block, about 57 metres square, on Wark Avenue at the southern edge of the science group, adjoining Building 309 on the east {osm}.\n\n"
            "**What to look at.** The building's corner is cut to a sharp, acute angle, so that from the street it rises like the prow of a ship {photos}. "
            "Its walls are striped: broad horizontal bands of red-brown brick alternate with bands of cream and buff brick, and large \"314\" numerals are set into the striped wall {photos}{midland-314}. "
            "Behind the prow, a contrasting block is screened with white louvres {photos}. "
            "Broad steps rise along one side like seating {photos}.\n\n"
            "**The forecourt.** The forecourt has timber picnic tables and benches under black shade umbrellas and jacaranda trees, on brick paving {photos}. "
            "At night the walls are floodlit gold, and the two wings enclosing a stepped central court can be read clearly {photos}.\n\n"
            "**Nearby.** The B316 Sciences building was under construction beside it in 2024 {photos}{properties-b316}.")

T["316"] = ("**Finding it.** The B316 Sciences building is being built close to New Technologies (314); photographs taken from 314 in August 2024 show the fenced site with earthworks under way among existing trees {photos}. "
            "It does not yet appear in the OpenStreetMap footprints used for this project {osm}.\n\n"
            "**What to look for.** The same photographs show older brick laboratory buildings at the edge of the site, one with a large satellite dish antenna on its roof {photos}. "
            "Once the building is complete, the features Curtin Properties describes will be the ones to look for: extensive glazing intended to put \"science on display\" and a feature stair in the atrium {properties-b316}.")

# ---------------------------------------------------------------- 400s

T["400"] = ("**Finding it.** The School of Population Health occupies a long, narrow block, about 106 by 38 metres and four levels, running north to south on the western side of the 400s group, on Jackson Avenue {osm}. "
            "The Guild precinct is about 8 metres to the south {osm}.\n\n"
            "**What to look at.** The photograph from Building 408 shows red brick blocks with terracotta hipped roofs, a tall glazed bay lighting a stair hall, panels of metal louvres, and blind brick walls with shallow recessed arches {photos}. "
            "A steel lattice mast rises from the roof {photos}. "
            "A curving elevated walkway with stainless steel handrails and a light steel canopy links Building 408 to the upper level of 400, and walking it gives a good close view of the brickwork {photos}.")

T["401"] = ("**Finding it.** Building 401 forms the north-eastern edge of Atkinson Forum, one of the main outdoor rooms of the campus {osm}. "
            "The Japanese Garden is in the courtyard on its north side, and two sculptures stand on the forum side: Leon Kalamaras's Three Figures at the south-west corner and Edoardo Tresoldi's (H)EARTH, a transparent wire-mesh form built around a living tree, on the south side {artworks-json}{osm}.\n\n"
            "**What to look at.** From the forum, the building is a long, low concrete-framed range of two and three storeys with continuous bands of glazing {photos}. "
            "Over the windows, a row of slim, white-painted metal sunshades is set at an angle, and thin vertical rods drop from the roof edge {photos}. "
            "Beside the building, a terrace of grassed steps with brick risers forms an outdoor amphitheatre facing the forum, next to a broad flight of brick stairs between board-marked concrete walls {photos}.\n\n"
            "**The entrance.** The front entrance is reached by going down: a circular sunken court paved in brick, beneath a footbridge with a steel mesh balustrade, with stairs descending into it {photos}. "
            "The sequence of descending stair, sunken court and bridge overhead is a typical WAIT-era way of handling the sloping site {photos}{bg}.\n\n"
            "**Details.** The bronze plaque, on board-marked concrete, records the opening by the Minister for Education, T.D. Evans, on Friday 17 November 1972 {plaques}{photos}. "
            "The Japanese Garden is dated to 1972 by Curtin's Hidden Treasures map, the same year {artworks-json}.")

T["402"] = ("**Finding it.** The Business School tower stands just north-east of Building 401 and east of the Ken Hall Lecture Theatre (403), which almost touches it, with the Sculpture Garden on its north-west and the substation roof garden (153) to the north-east {osm}. "
            "It is visible from much of the campus, including from Hayman Road and from the Robertson Library {photos}.\n\n"
            "**What to look at.** The tower is clad in pale cream precast concrete with a vertically ribbed, fluted texture {photos}. "
            "The entrance is a deep slot between two massive fluted wings: a straight flight of stairs rises into it, and a cantilevered concrete box lettered \"Curtin Business School 402\" spans over the stairs, its soffit painted deep red {photos}. "
            "It is one of the most theatrical entrances on campus {photos}{bg}.\n\n"
            "**Around the base.** On the north-east side is a shaded courtyard with a gazebo of blue-painted steel posts and lattice gables under a tiled roof, linked to long tile-roofed covered walkways on blue posts and concrete pedestals {photos}. "
            "Round concrete tables and stools stand among low concrete planter walls {photos}. "
            "The south side has a similar blue-posted verandah over the entry path {photos}. "
            "The contrast between the austere fluted tower and the light, decorative walkways shows two different periods meeting {photos}{bg}.")

T["403"] = ("**Finding it.** The Ken Hall Lecture Theatre is a small block, about 24 by 19 metres, against the west side of the Business School tower (402), with the Sculpture Garden at its north-west corner {osm}. "
            "David Jones's Mardarburdar Alignment II is in that garden, about 30 metres north {artworks-json}{osm}.\n\n"
            "**What to look at.** The building is clad in the same vertically ribbed, fluted concrete as Building 402, and reads as a two-storey box {photos}. "
            "A small windowed bay projects from the upper wall like a box window, and metal awnings shade the doors {photos}. "
            "In recent photographs the ground-floor walls are hung with large paintings, and laser-cut metal screens with patterned openings stand in front {photos}. "
            "The tiered seating of the theatre is not clearly expressed on the outside {photos}.")

T["404"] = ("**Finding it.** Building 404 is a long, narrow block, about 63 by 18 metres, between Building 310 to the south-west and the School of Nursing (405) to the north, about 35 metres from Hayman Road {osm}. "
            "The Spiritual Garden lies just west of it {artworks-json}{osm}.\n\n"
            "**What to look at.** The facades are a concrete frame with board-marked concrete fascia bands over the windows and red brick below them, with ribbon windows between {photos}. "
            "A large white duct runs down the face of the building, a frank expression of services {photos}. "
            "Concrete balconies and walkways with steel railings run along the upper level, and the entrance is at the end of a long brick-paved ramp between board-marked concrete walls {photos}. "
            "The soffit over the side entry is lined with timber boards {photos}.\n\n"
            "**Details.** The bronze plaque, on board-marked concrete beside a handrail, records that the building was opened by Emeritus Professor Peter Karmel, Chairman of the Tertiary Education Commission, on 19 April 1980 {plaques}{photos}. "
            "Karmel was one of the principal architects of Australian higher education policy, which makes this a plaque worth seeking out {bg}.")

T["405"] = ("**Finding it.** The School of Nursing is a block of about 54 by 52 metres, in two mapped parts including the Haydn Williams Lecture Theatre, on the eastern side of the 400s group near Hayman Road {osm}. "
            "Its neighbours are the substation (153) to the north-west and Building 404 to the south {osm}.\n\n"
            "**What to look for.** Kyle Hughes-Odgers's large mural A Map to the Horizon (2016) is on the east side of the building, facing Brand Drive {artworks-json}. "
            + NO_PHOTO)

T["407"] = ("**Finding it.** Building 407 is a long block, about 103 by 32 metres, running east to west on Sir Charles Court Promenade, with Building 408 at its north-west corner and the Sculpture Garden to the south-west {osm}. "
            "David Jones's Mardarburdar Alignment II is in that garden, about 8 metres south {artworks-json}{osm}.\n\n"
            "**What to look at.** Photographs show three and four storeys of red face brick under steep gabled roofs with deep eaves, held on exposed steel brackets {photos}. "
            "Lightweight steel walkways and balconies with white perforated metal balustrades and sunshades are hung on the brick facades, and white steel bridges link the building to its neighbours at upper level {photos}. "
            "The play between heavy brick and white-painted steel is the building's main theme {photos}{bg}.")

T["408"] = ("**Finding it.** Building 408 is at the north end of Sir Charles Court Promenade, next to Wesfarmers Court, with Building 108 at its south-west and Building 407 to the south-east {osm}. "
            "It has five mapped parts with a combined footprint of about 2,900 m2 {osm}.\n\n"
            "**What to look at.** The east side has the building's signature: three huge panels of copper-coloured metal, tilted and freestanding on thin legs in front of the brick and glass walls, each pierced by irregular slit openings like eyes {photos}. "
            "At night, lit from behind, they read as giant masks {photos}. "
            "Behind them the main building is in brick with glazed sections {photos}.\n\n"
            "**Look up.** The underside of the covered area on the building's north-west carries HENSE's 2016 ceiling mural, an undulating multicoloured abstract painted on the soffit, said by one source to measure about 200 by 60 feet {artworks-json}{osm}. "
            "It is one of the largest artworks on campus {artworks-json}{bg}.\n\n"
            "**Details.** The Lance Twomey Lecture Theatre is entered through a brick-walled recess under a white canopy lettered with its name {photos}. "
            "The plaque, on pink speckled stone, records the opening by the Governor-General, Michael Jeffery, on 10 June 2005 {plaques}{photos}. "
            "A curving elevated walkway leads from 408 to Building 400 {photos}. "
            "Construction cranes in a recent night photograph relate to the 2026 redevelopment {buildings-json}{photos}.")

T["410"] = ("**Finding it.** The Medical School is on Koorliny Way at the north-east edge of Exchange, with the School of Design and the Built Environment (418) about 20 metres to the west and University Boulevard to the north {osm}. "
            "OpenStreetMap shows its triangular footprint, about 1,700 m2 {osm}{properties-b410}.\n\n"
            "**What to look at.** Approach from the north to see the building's most dramatic move. "
            "At the apex of the triangle, the stacked floors are cut back deep into the building, leaving a tall open corner framed in white, with the glazed floors set back inside, and the mass above cantilevers over the entry {photos}{ghd-410}. "
            "The long facades are curved precast panels in light colours, with angled vertical fins set in a rippling pattern, the facade Curtin calls \"inspired by a DNA fingerprint\" {photos}{properties-b410}.\n\n"
            "**Details.** Near Building 108, a cylindrical glass and steel tower is wrapped in a cage hung with angular orange blades {photos}. "
            "No source consulted identifies it, so whether it is an artwork, a stair or a services tower is left open. "
            "A plaque on a white concrete column under the \"410\" sign records the opening by Premier Colin Barnett {plaques}{photos}. "
            "From University Boulevard, the Medical School and 418 can be seen together behind a line of pines {photos}.\n\n"
            "**Inside.** The large atrium linking all five levels was designed to make walking the natural choice {properties-b410}. Whether it is open to visitors was not checked {bg}.")

T["418"] = ("**Finding it.** The School of Design and the Built Environment stands at the corner of Koorliny Way and Beazley Avenue in Exchange, with Building 420 about 14 metres to the south and the Medical School to the east {osm}. "
            "OpenStreetMap records six levels on a footprint of about 75 by 47 metres {osm}.\n\n"
            "**What to look at.** The upper floors are wrapped in a curtain of folded, vertical grey metal fins, and at the lower edge the fins tilt outward like a hanging skirt {photos}. "
            "Windows are punched through this screen in an irregular pattern, some framed in projecting boxes of turquoise metal {photos}. "
            "Below, the screen stops above a recessed, fully glazed ground floor on round concrete columns, which reveals the activity inside {photos}{archau-dbe}.\n\n"
            "**At street level.** On Koorliny Way, free-standing \"418\" numerals stand on a terrace wall of buff brick with steps {photos}. "
            "Through the glass, the internal stair and the \"blue carpet\" circulation described by ArchitectureAU can be glimpsed {photos}{archau-dbe}. "
            "The ground floor is designed to be porous and street-like, with an exhibition space {archau-dbe}{wardle-dbe}.\n\n"
            "**Viewpoints.** Walk north along Beazley Avenue to see 418's grey fins between the brick drum of Building 420 and the stacked balconies of Twin Dolphin Hall {photos}.")

T["420"] = ("**Finding it.** Building 420 lines the east side of Beazley Avenue in Exchange, between Koorliny Way to the north and Jackson Avenue to the east, beside the Curtin Central bus station {osm}{aia-420}. "
            "OpenStreetMap records ten levels {osm}.\n\n"
            "**What to look at.** The building is deliberately broken into distinct parts {aia-420}. "
            "The most memorable is a tall cylinder of orange-red brick, pierced by small round-topped windows, that rises the full height {photos}. "
            "Beside it, on the hotel side, is a block screened in dark perforated metal with large circular porthole openings, and a pale concrete-framed block with a deep grid of recessed balconies {photos}. "
            "On the apartment side, to the east, concrete balcony slabs project at alternating positions like stacked trays, against black mesh screens {photos}. "
            "The whole stands on a podium of concrete columns, with \"420\" lettered on the podium canopy {photos}.\n\n"
            "**Viewpoints.** The view north along Beazley Avenue, with its red asphalt and planted median, shows 420's brick drum, 418's grey fins and Twin Dolphin Hall's balconies together, the clearest picture of Exchange as a piece of street design {photos}{news-exchange-green}.")

T["431"] = ("**Finding it.** Twin Dolphin Hall is at the corner of Beazley Avenue and University Boulevard, with the park OpenStreetMap calls The Amble on its west and the Perth Hockey Stadium about 55 metres to the north {osm}. "
            "OpenStreetMap records ten levels on a footprint of about 76 by 68 metres {osm}.\n\n"
            "**What to look at.** Photographs show eight or nine storeys of pale concrete above a long podium {photos}. "
            "Most facades are a deep grid of vertical fins and recessed windows, but a central glazed bay carries stacked concrete balcony slabs, offset from one another, that project like trays {photos}. "
            "At street level the podium is glazed for the supermarket and cafe, under a concrete canopy {photos}{buildings-json}.\n\n"
            "**Viewpoints.** Looking up from Beazley Avenue through the pines gives the strongest view of the stacked balconies {photos}. "
            "From the upper floors there is a view over the hockey stadium; a photograph taken from the hall in 2022 shows it {photos}.")

T["433"] = ("**Finding it.** St Catherine's College is on the western edge of Exchange, between Karrak Drive and The Amble, with University Boulevard to the north-west {osm}. "
            "OpenStreetMap records seven levels on a footprint of about 79 by 72 metres {osm}.\n\n"
            "**What to look at.** From the north-east, photographs show six storeys of charcoal grey facades in which the windows are set in angled, folded bays, so the wall has a sawtooth profile {photos}. "
            "Timber or timber-look battens and soffits warm the dark palette, and a glazed corner volume with horizontal fins faces the street {photos}. "
            "A pale concrete block forms one side, and red brick appears in the base walls and planters {photos}. "
            "From the south-west, a tall block is screened with dark grey vertical blades {photos}.\n\n"
            "**The entrance.** The entry is under a black-fascia canopy with a timber-lined soffit on slim posts, in front of a double-height glazed lobby with a stair {photos}.")

# ---------------------------------------------------------------- 500s

T["500"] = ("**Finding it.** The precinct is near the South Entrance from Manning Road, at the southern edge of the campus, separated from the main teaching area {osm}. "
            "It is a long five-storey block, about 141 by 64 metres, one of the largest footprints on campus {osm}.\n\n"
            "**What to look at.** From the Manning Road car park, the long facade mixes red brick end blocks and stair towers with bands of pale cladding and glazing behind white vertical fins {photos}. "
            "At the centre, a large faceted element of grey metal panels folds diagonally across the facade {photos}. "
            "A row of exhaust flues with cowls lines the roof, the visible sign of 100 laboratories {photos}{news-rcp}. "
            "From the south-west, a sloping wall clad in dark grey ribbed metal leans out from the building, with \"500\" numerals and the BHP logo {photos}.\n\n"
            "**ChemCentre.** At the ChemCentre end, red brick blocks with slot windows carry the ChemCentre sign, next to glazing with white fins {photos}. "
            "The interactive \"electro-art\" installations Curtin described in 2009 are not visible in the photographs found {news-rcp-art}{photos}.")

T["501"] = ("**Finding it.** The School of Education is a long, three-storey block, about 75 by 24 metres, on the south-western side of the Creative Quarter, between Building 208 to the north and the Learning Spaces (502A) to the south, with Curtin FM almost touching it on the west {osm}.\n\n"
            "**What to look at.** The east side, the back of the building, shows an off-form concrete frame with deep continuous balconies along the upper floors, behind solid concrete upstands, with columns rising between them {photos}. "
            "The ground floor is glazed, and a timber deck with outdoor seating sits under the pines in front {photos}. "
            "From the car park to the south-west, 501 appears beside 208 as one of a pair of tile-roofed blocks with painted end walls {photos}.\n\n"
            "**Nearby.** Borondo's mural Limits, on the east end of 208, is about 10 metres to the north-east {artworks-json}{osm}.")

L502 = ("**What to look at.** Buildings 502A, 502B and 502C are a group of single-storey pavilions with low skillion roofs and thin white fascias, their walls clad in flat panels in a patchwork of pale grey, sage green and ochre {photos}. "
        "The rooms open directly to the outside through numbered doors, and the buildings are linked by a paved court with tensile shade canopies on raked steel posts and outdoor tables {photos}. "
        "They read as lightweight, possibly modular buildings, a contrast with the brick and concrete around them, but no source gives their date or construction {photos}{bg}.")

T["502A"] = ("**Finding it.** Building 502A is the northernmost of the three pavilions, about 31 by 13 metres, about 8 metres south of the School of Education (501) and east of Sir Charles Court Promenade {osm}.\n\n" + L502)
T["502B"] = ("**Finding it.** Building 502B is the middle pavilion, about 27 by 12 metres, beside Sir Charles Court Promenade, about 11 metres from Building 212 {osm}.\n\n" + L502)
T["502C"] = ("**Finding it.** Building 502C is the southernmost pavilion, about 31 by 12 metres, with the Early Learning Centre about 15 metres to the west and the Mushallah about 33 metres to the south-east {osm}. "
             "Its name is lettered in large numerals on the wall facing the court {photos}.\n\n" + L502)

T["510"] = ("**Finding it.** The Mushallah is at the southern end of Sir Charles Court Promenade, about 9 metres south of Building 212 and close to Brand Drive {osm}. "
            "OpenStreetMap maps separate male and female entry paths, which agrees with the description of separate prayer halls {osm}{mosqpedia-musallah}.\n\n"
            "**What to look for.** The secondary listing describes black-painted corrugated metal cladding {mosqpedia-musallah}. "
            "As a place of worship, it should be approached with respect and viewed from outside unless visitors are invited in {bg}. " + NO_PHOTO)

# ---------------------------------------------------------------- 600s (Technology Park)

TP = ("Technology Park lies north of the Bentley campus, laid out along Brodie-Hall Drive {inherit-02021}{archives-brodiehall}. ")

T["601"] = ("**Finding it.** " + TP + "Building 601 is a block of about 1,200 m2 at the southern end of the Curtin group, about 14 metres from Building 620 {osm}.\n\n" + NO_PHOTO)

T["602"] = ("**Finding it.** " + TP + "Building 602, the Enterprise building, is about 50 metres north of the Brodie Hall Building (610) {osm}.\n\n"
            "**What to look at.** Photographs show a low two-storey building with a red brick lower storey and a pale upper wall under a low-pitched metal roof, its name on a sign at the car park entrance {photos}. "
            "The Curtin entrance, at Unit 4, is a glazed door in a recessed courtyard with pale rendered walls, paved and furnished with picnic tables under paperbarks and palms {photos}. "
            "The surrounding brick-paved car park and landscaping are typical of the business-park setting {photos}{bg}.")

T["603"] = ("**Finding it.** " + TP + "Building 603 is about 16 metres east of Building 604, on the eastern side of the Curtin group {osm}.\n\n" + NO_PHOTO)
T["604"] = ("**Finding it.** " + TP + "Building 604 is a block of about 2,500 m2 just south of Financial Services (605) {osm}.\n\n" + NO_PHOTO)
T["605"] = ("**Finding it.** " + TP + "Financial Services is about 12 metres north of Building 604 {osm}.\n\n" + NO_PHOTO)
T["609"] = ("**Finding it.** " + TP + "Building 609 is not matched to a footprint in the OpenStreetMap data used for this project {osm}.\n\n" + NO_PHOTO)

T["610"] = ("**Finding it.** " + TP + "The Brodie Hall Building is a long block, about 116 by 61 metres, with Building 611 adjoining at its north-west corner {osm}. "
            "A sign under the pines marks the main entrance {photos}.\n\n"
            "**What to look at.** Walk the length of the building to see the climate strategy the award juries praised {aia-brodie}. "
            "The ends are massive, almost blank walls of large, smooth grey stone slabs, the \"bookends\" that close the building to the east and west sun {photos}{aia-brodie}. "
            "The long sides, facing north and south, are fully glazed behind a continuous frame of horizontal external sunscreens {photos}{aia-brodie}.\n\n"
            "**The entrance.** The entrance is marked by two steep triangular gables of glass and white-painted steel, side by side like a pair of glass tents, set between the stone walls {photos}. "
            "It is a light, almost playful counterpoint to the heavy stone {photos}{bg}.\n\n"
            "**Context.** The building won the AIA WA Enduring Architecture award in 2025, which recognises buildings that have stood the test of time {aia-brodie}.")

T["611"] = ("**Finding it.** " + TP + "Building 611 is a block of about 1,900 m2, adjoining the Brodie Hall Building (610) at its north-west corner {osm}.\n\n" + NO_PHOTO)
T["612"] = ("**Finding it.** " + TP + "Building 612 is not matched to a footprint in the OpenStreetMap data used for this project {osm}.\n\n" + NO_PHOTO)

T["613"] = ("**Finding it.** The ARRC stands on its own on the western side of Technology Park, about 200 metres west of the main Curtin group, at 26 Dick Perry Avenue {osm}{buildings-json}. "
            "Its mapped footprint is about 75 by 35 metres {osm}.\n\n"
            "**What to look for.** The 1999 committee report describes a sloping site and a three-level connecting gallery under overhead glazing at the heart of the complex {aph-pwc-1999}. "
            "From outside, look for the long glazed roof of that gallery {aph-pwc-1999}{bg}. " + NO_PHOTO)

T["614"] = ("**Finding it.** " + TP + "The Corrosion Centre is at the northern end of the Curtin group, about 7 metres north of Building 619 {osm}.\n\n"
            "**What to look at.** The one photograph shows a single-storey, shed-like building under a gently curved metal roof with a deep overhang on slender posts {photos}. "
            "The walls are clad in ribbed grey metal, with a glazed entry, and a brick-paved forecourt leads to it {photos}. "
            "A sign by the road names the Curtin Corrosion Centre and the Fuels and Energy Technology Institute {photos}.")

T["616"] = ("**Finding it.** " + TP + "Building 616 is a small building of about 400 m2 about 19 metres south-east of Building 620 {osm}.\n\n" + NO_PHOTO)
T["619"] = ("**Finding it.** " + TP + "Building 619 is about 7 metres south of the Corrosion Centre (614) {osm}.\n\n" + NO_PHOTO)
T["620"] = ("**Finding it.** " + TP + "Building 620 is a two-storey block of about 1,250 m2 at the southern end of the Curtin group, next to Building 601 {osm}.\n\n" + NO_PHOTO)
