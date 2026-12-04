"""Per-building prose, part B (buildings 300-433). Citation tokens {source-id}; {bg} = background knowledge."""
from prose_a import UNKNOWN, PWD_PROBABLE, DAVIES_BIO

PB_SOURCES = {
    "archives-hollis": ("Curtin Archives 50 Years, History makers: Leslie Hollis", "https://www.curtin.edu.au/archives/50years/history-makers/leslie-hollis/", True),
    "archives-kenhall": ("Curtin Archives 50 Years, History makers: Emeritus Professor Ken Hall", "https://www.curtin.edu.au/archives/50years/history-makers/emeritus-professor-ken-hall/", True),
    "archives-delaeter": ("Curtin Archives 50 Years, History makers: Emeritus Professor John de Laeter", "https://www.curtin.edu.au/archives/50years/history-makers/john-de-laeter/", True),
    "archives-atkinson": ("Curtin Archives 50 Years, History makers: Eric Atkinson", "https://www.curtin.edu.au/archives/50years/history-makers/eric-atkinson/", True),
}

DAVIES_LIKELY = ("No source names the architect of this building individually. It belongs to the initial group of WAIT buildings, which Curtin credits to Vin Davies of the Public Works Department, so his authorship is very likely {curtin-wait-history}{archives-vin-davies}.\n\n" + DAVIES_BIO)

P = {}

P["300"] = dict(
    lede="The Life Sciences Building stands on Hayman Road at the eastern edge of the science precinct.",
    architect=PWD_PROBABLE,
    building="The building houses teaching and laboratories for the life sciences {buildings-json}. Photographs show it from Hayman Road and along its west side {photos}.",
    context="",
    groups=["wait"])

P["301"] = dict(
    lede="Building 301, home of the John de Laeter Centre, is one of the original Physics buildings that the State heritage database names among the Brutalist core of the campus.",
    architect=DAVIES_LIKELY,
    building=("inHerit lists the Physics buildings among the original WAIT buildings, built of formed concrete and masonry {inherit-14873}, and State Library photographs of 1967 record the Physics building in the Institute's first years {slwa-1967}. "
              "The building now houses the John de Laeter Centre, a research facility for isotope and mass spectrometry, which is to move to the new B316 Sciences building when it is completed {buildings-json}{properties-b316}.\n\n"
              "The Centre is named after John de Laeter, an internationally renowned physicist who joined Perth Technical College in 1957 and became Head of Physics at WAIT {archives-delaeter}. "
              "He championed Technology Park, the Science and Mathematics Education Centre, Scitech and the Gravity Discovery Centre, served as acting Vice-Chancellor of the new Curtin University of Technology and then as its first Deputy Vice-Chancellor for Research and Development until 1995 {archives-delaeter}{curtin-past-leaders}. "
              "Minor planet 3893 de Laeter was named after him in 1996 {archives-delaeter}."),
    context="",
    groups=["wait"])

P["302"] = dict(
    lede="Building 302 contains the Hayman Theatre, a 1960s Brutalist lecture block transformed in 2020-21 into a performance venue for experimental theatre.",
    architect=("No published source names the original architect; as a 1960s building of the WAIT core it was probably designed by or under Vin Davies at the Public Works Department {curtin-wait-history}{bg}. "
               "The upgrade of the Hayman Theatre was designed by the Perth practice With Architecture Studio {aia-hayman}."),
    building=("Building 302 is a free-standing 1960s building of board-marked, in-situ concrete {aia-hayman}. "
              "The upgrade turned two obsolete lecture theatres into a venue for experimental and Fringe performance, adding a foyer, bar, ticketing, storage and offices, a ramp to the auditorium and level stage access for performers, including wheelchair users, and an all-gender ablution block described as the first in Western Australia {aia-hayman}. "
              "The new parts are framed in steel and clad in fibre-cement panels chosen to match the original concrete, and are tied together by a band of gold that runs through floor tiles and ceiling paint {aia-hayman}.\n\n"
              "The theatre is named after George Hayman, Superintendent of Technical Education and one of the driving forces behind WAIT, who chose the Bentley site with Vin Davies and the Perth City Council and produced the first detailed report on the Institute's requirements {archives-hayman}. "
              "The building also contains the Phillips Theatre and is known as the Davis Building; no source consulted explains either name {buildings-json}."),
    context=("The architects describe the original building as Brutalist and set out to respect that language while improving universal access {aia-hayman}. "
             "Their approach is characteristic of the current generation of interventions in Brutalist buildings, which treat raw concrete as a heritage fabric to be matched and complemented, a marked change from the late twentieth century, when such buildings were more often clad, painted or demolished {bg}. "
             "The gold band, a thin and slightly theatrical line drawn through heavy concrete, gives the new work its own identity without competing with the old {aia-hayman}{bg}."),
    groups=["wait", "contemporary"])

P["303"] = dict(
    lede="The Vin Davies Building, a 1960s courtyard building at the heart of the science precinct, bears the name of the architect who planned the WAIT campus.",
    architect=("The building is named after Vin Davies, who prepared the first campus plan and designed WAIT's initial buildings {curtin-wait-history}{archives-vin-davies}. No source names its architect individually, but its date and place in the original group make Davies's authorship likely {bg}. "
               "The building was refurbished in 2009-10 by MPS Architects {buildings-json}.\n\n" + DAVIES_BIO),
    building=("The building is arranged around a central courtyard {photos}. "
              "In the 1970s it housed the Department of Mathematics, as an Archives photograph shows, and State Library photographs of 1967 record the Mathematics building in the Institute's first years {archives-wait-photos}{slwa-1967}. "
              "A microscopy facility for the School of Applied Chemistry was opened in the building on 19 February 1999, as recorded on a plaque {plaques}. "
              "Photographs show the Henderson Court entrance, the courtyard, and the building seen from the upper floors of the Robertson Library {photos}."),
    context=("The courtyard plan of Building 303 recalls a long collegiate tradition, from the cloister and the Oxbridge quadrangle to the courtyard buildings of postwar British universities, in which Brutalist architects reinterpreted the enclosed court in concrete and brick {bg}. "
             "In Perth's climate the court also gives shade, cross-ventilation and a protected outdoor room, and the naming of the building after Davies makes it, in effect, a memorial to the architect in one of his own spaces {bg}."),
    groups=["wait"])

P["304"] = dict(
    lede="Building 304, opened in 2016, is a high-containment research laboratory for crop disease that puts \"science on display\" behind floor-to-ceiling glass.",
    architect=("Silver Thomas Hanley, an Australian practice specialising in health and science buildings, led the design and delivery of the building {sth-304}{bg}. It was built by Doric, and Stantec appears to have provided building services engineering {news-b304-topping}."),
    building=("The $46 million, 3,918 m2 facility was built for the Centre for Crop and Disease Management, co-funded by Curtin and the Grains Research and Development Corporation {news-b304-open}{properties-b304}. "
              "It was topped out in October 2015 and opened by the Minister for Agriculture, Mark Lewis, on 7 December 2016 {news-b304-topping}{news-b304-open}{plaques}. "
              "It has three storeys of physical containment laboratories at PC2 and PC3 level, with the quarantine laboratories on the top floor, controlled growing areas, and a terrace on level four {properties-b304}{sth-304}. "
              "A large, light-filled atrium holds an integrated artwork in coloured glass, and floor-to-ceiling windows open the laboratories to view {properties-b304}."),
    context=("Curtin describes the building as balancing \"high-level containment functionality and architectural style\" {news-b304-open}. "
             "Containment laboratories are among the most technically constrained building types, with sealed envelopes, pressure cascades and heavy service loads, and they have traditionally been windowless boxes {bg}. "
             "The decision to glaze them follows the \"science on display\" approach of research buildings since the 2000s, which treats the visibility of research as a means of public engagement and of attracting staff and students {properties-b304}{bg}."),
    groups=["contemporary"])

P["305"] = dict(
    lede="Building 305, originally WAIT's Chemistry building, was remodelled in 2010-12 as a biosciences research precinct and is now the Curtin Medical Research Institute.",
    architect=("No published source names the original 1960s architect; as one of the early WAIT buildings it was probably designed by or under the Public Works Department {curtin-wait-history}{bg}. "
               "MPS Architects scoped and documented the 2010-12 refurbishment {mps-305}."),
    building=("A two-year, $35 million refurbishment turned the former Chemistry building into the Curtin Health Innovation Research Institute (CHIRI) Biosciences Research Precinct, which Prime Minister Julia Gillard opened on 5 September 2012 {news-chiri}. "
              "The ground floor held a \"Model Pharmacy\" for teaching, the first floor consulting rooms, and the second floor 24 instrumentation suites and laboratories for 100 researchers {news-chiri}. "
              "Rainwater harvesting and efficient air conditioning and lighting were introduced {news-chiri}. The building is now the Curtin Medical Research Institute (Curtin MRI) {buildings-json}."),
    context=("The conversion of a 1960s teaching building into a modern research institute shows the robustness of the WAIT building stock. Its concrete frame and generous floor-to-floor heights could take the heavy services that contemporary laboratories demand {bg}. "
             "The project belongs to a broader pattern on the campus, in which refurbishment rather than replacement has become the preferred way to renew the Brutalist core {properties-library}{bg}."),
    groups=["wait", "contemporary"])

P["306"] = dict(
    lede="Building 306 is a teaching building in the science precinct off Hayman Road.",
    architect=PWD_PROBABLE,
    building="The building is used for teaching {buildings-json}. Photographs show it with its neighbour, Building 308, from Hayman Road {photos}.",
    context="", groups=["wait"])

P["307"] = dict(
    lede="Building 307 houses the Watson Lecture Theatres, a cluster of tiered theatres whose raked forms are expressed in concrete.",
    architect=PWD_PROBABLE,
    building="The building houses the Watson Lecture Theatres {buildings-json}. Photographs show it from the west and south, with a courtyard, and the sloping volumes of the tiered theatres in off-form concrete {photos}. No source consulted explains the name.",
    context=("The lecture theatre was one of the favourite set pieces of Brutalist architecture. Its raked seating gave architects an inclined, sculptural form to express on the outside, as in James Stirling and James Gowan's Engineering Building at Leicester (1963), where the cantilevered theatres became the building's signature {bg}. "
             "Building 307 follows that logic in a more modest way, letting the shape of its interior read in its concrete mass {photos}{bg}."),
    groups=["wait"])

P["308"] = dict(
    lede="Building 308 is a teaching building in the science precinct off Hayman Road.",
    architect=PWD_PROBABLE,
    building="The building is used for teaching {buildings-json}. Photographs show it with its neighbour, Building 306, from Hayman Road {photos}.",
    context="", groups=["wait"])

P["309"] = dict(
    lede="Building 309 houses Digital and Technology Solutions, the University's information technology service.",
    architect=PWD_PROBABLE,
    building="The building houses the University's central IT service, Digital and Technology Solutions {buildings-json}. Photographs show it from the north and north-east, with a plaque at its entrance {photos}.",
    context="", groups=["wait"])

P["310"] = dict(
    lede="Building 310 is home to the Curtin enAble Institute, a research institute focused on health and disability.",
    architect=PWD_PROBABLE,
    building="The building houses the Curtin enAble Institute {buildings-json}. Photographs of 2022 show it from Building 404 {photos}.",
    context="", groups=["wait"])

P["311"] = dict(
    lede="The Applied Science building, opened in 1980, was among the last of the large WAIT-era science buildings.",
    architect=UNKNOWN,
    building=("The Applied Sciences building was opened by the Commonwealth Minister for Education, Wal Fife, on 26 July 1980, as read from its plaque; the Commons caption gives 26 June 1980 {plaques}. "
              "Photographs show its south and side entrances {photos}."),
    context="Completed as WAIT's student numbers passed 12,000 {curtin-past-leaders}, Building 311 stands at the end of the first, Brutalist phase of the campus and the beginning of the more varied architecture of the 1980s {bg}.",
    groups=["wait"])

P["312"] = dict(
    lede="The Geology building, opened in 1990, belongs to the first wave of buildings erected after WAIT became Curtin University of Technology.",
    architect=UNKNOWN,
    building=("The Geology building was opened by the Minister John Dawkins on 15 June 1990, as recorded on its plaque {plaques}. "
              "Photographs show it from the north-east and south-east {photos}."),
    context=("Dawkins, as federal Minister for Employment, Education and Training, had just abolished the binary divide between universities and colleges through the Unified National System of 1988-89, the reform that turned many institutes of technology into universities {bg}. "
             "His presence at the opening of a geology building in Perth's newest university symbolised that change, and the building itself belongs to the late twentieth-century phase of the campus described in the context essay below {bg}."),
    groups=["late20"])

P["314"] = dict(
    lede="The New Technologies building of 1993 is the most striking work of patterned brickwork on the campus, designed by the office of Philip Cox.",
    architect=("A Midland Brick case study attributes the building to Philip Cox Etherington Coulter and Jones and dates it to 1993 {midland-314}. This is a manufacturer's account, and the attribution should be confirmed against the Curtin Archives {bg}. "
               "Philip Cox (born 1939) was one of the most prolific Australian architects of the period, known for the Yulara resort at Uluru (1984), the Sydney Football Stadium (1988) and the exhibition centre at Darling Harbour (1988) {bg}."),
    building=("The building houses computer laboratories, which were upgraded in 2022 {buildings-json}. "
              "Midland Brick presents it as a showcase of geometric brick design {midland-314}, and photographs show facades of contrasting brick colours laid in bold geometric patterns, with a forecourt at the front {photos}."),
    context=("Polychrome brickwork had a long pedigree, from the Victorian \"constructional polychromy\" of William Butterfield to the decorative brick of interwar Australia, and it returned in the 1980s and 1990s as architects looked again at ornament and colour {bg}{venturi-1966}. "
             "In Building 314 the patterning turns the face brick of the WAIT campus into a decorative and symbolic surface, in keeping with the postmodern turn of the period, while the material itself keeps continuity with the older buildings around it {midland-314}{bg}."),
    groups=["late20"])

P["316"] = dict(
    lede="Building 316, the B316 Sciences building due for completion in 2027, is the largest new research and teaching building on the campus in a generation.",
    architect=("The building is designed by Grimshaw with GHD Design, with landscape architecture by Aspect Studios {buildings-json}. "
               "Grimshaw, founded in London by Nicholas Grimshaw in 1980, emerged from the British High-Tech movement and is known for the Waterloo International Terminal (1993) and the Eden Project (2001); it has had an Australian presence since the 2000s {bg}."),
    building=("The six-storey building, of about 20,000 m2 (some sources give more than 22,000 m2), will hold dry and PC2 laboratories, teaching laboratories for up to 380 students, a level for the Western Australian School of Mines and the relocated John de Laeter Centre {properties-b316}{buildings-json}. "
              "It is to be solar powered and is targeting a 6 Star Green Star rating, with open planning, extensive glazing to put \"science on display\" and a feature stair in the atrium {properties-b316}. "
              "Photographs of August 2024 show it under construction {photos}."),
    context=("Curtin states that the design is intended to complement the campus's Brutalist architecture {properties-b316}. "
             "The ambition reflects a wider rehabilitation of Brutalism since the 2010s, when exhibitions, books and heritage campaigns led to a new appreciation of its buildings, and new campus architecture began to respond to them rather than to ignore them {bg}."),
    groups=["contemporary"])

P["400"] = dict(
    lede="Building 400 houses the Curtin School of Population Health.",
    architect=PWD_PROBABLE,
    building="The building houses the Curtin School of Population Health {buildings-json}. A photograph shows it from Building 408 {photos}.",
    context="", groups=["wait"])

P["401"] = dict(
    lede="Building 401, opened in 1972, houses the Curtin School of Allied Health and the Hollis Lecture Theatres.",
    architect=PWD_PROBABLE,
    building=("The building was opened by the Minister for Education, T.D. Evans, on Friday 17 November 1972, as recorded on its plaque {plaques}. "
              "It houses the Curtin School of Allied Health and two lecture theatres named after Leslie Hollis, the last Principal of Perth Technical College, who developed the courses in accounting, management and administration that became the basis of the Curtin Business School {buildings-json}{archives-hollis}. "
              "The forum beside the building is named after Eric Atkinson, head of WAIT's social work department from 1964, at the request of students and staff after his death in 1975 {archives-atkinson}. "
              "Photographs show it from Atkinson Forum and its front entrance {photos}."),
    context="", groups=["wait"])

P["402"] = dict(
    lede="The Business and Administration building, opened in 1975, was the tallest and largest building yet completed on the campus.",
    architect=("The State heritage database lists Cameron, Chisholm and Nicol as architects of a \"School of Business and Administration\" at the campus {inherit-14873}. The match with Building 402 is an inference from the name and date, and should be confirmed {buildings-json}. "
               "Cameron Chisholm Nicol is one of Perth's longest-established practices; John Taylor's biographical dictionary traces its lineage to Alexander Donald Cameron (1878-1961) {taylor-cameron}."),
    building=("The building opened in 1975 after two years of construction {archives-1975}. With nine floors and space for 1,000 students, it was the largest building yet completed at WAIT {archives-1975}. "
              "Photographs show a tall slab rising above the lower blocks of the campus, with a separate entrance pavilion {photos}."),
    context=("A nine-storey tower was an unusual choice on a campus planned largely in low and medium-rise buildings. "
             "Its vertical slab, with repetitive floors and expressed concrete frame, recalls the academic towers of the 1960s and 1970s in Britain and Australia, such as the Robert Menzies Building at Monash (1961-65) and the Arts Tower at Sheffield (1965), which concentrated departments on a small footprint and gave a campus a visible landmark {bg}."),
    groups=["wait"])

P["403"] = dict(
    lede="Building 403 houses the Ken Hall Lecture Theatre, named after the founder of WAIT's first offshore programme.",
    architect=PWD_PROBABLE,
    building=("The lecture theatre is named after Emeritus Professor Ken Hall, who joined WAIT in 1979, established departments of business law and of economics and finance, and led WAIT's first offshore venture, with the Marketing Institute of Singapore, a forerunner of Curtin's international activities {archives-kenhall}. "
              "Photographs show the building from the south-west, its tiered form expressed in off-form concrete {photos}."),
    context="Like the Watson Lecture Theatres in Building 307, Building 403 follows the Brutalist habit of expressing the raked form of a lecture theatre in its external mass {photos}{bg}.",
    groups=["wait"])

P["404"] = dict(
    lede="Building 404 houses the clinics of the Curtin Health and Wellness Centre.",
    architect=UNKNOWN,
    building="The building houses teaching clinics in which students of the health sciences treat members of the public under supervision {buildings-json}{bg}. Photographs show it with a plaque at the entrance {photos}.",
    context="", groups=["wait"])

P["405"] = dict(
    lede="Building 405 houses the Curtin School of Nursing and the Haydn Williams Lecture Theatre.",
    architect=PWD_PROBABLE,
    building=("The building houses the School of Nursing {buildings-json}. Its lecture theatre is named after Dr Haydn Williams, the first Director of WAIT, who led the Institute through a period of dramatic growth from about 3,000 students at its opening to more than 12,000 {curtin-past-leaders}. "
              "No openly licensed photograph of the building was found for this draft."),
    context="", groups=["wait"])

P["407"] = dict(
    lede="Building 407 is part of the Curtin Business School group.",
    architect=PWD_PROBABLE,
    building="The building houses teaching for the Curtin Business School {buildings-json}. Photographs show its north side and its relationship to the neighbouring business buildings {photos}.",
    context="", groups=["wait"])

P["408"] = dict(
    lede="Building 408, completed in the early 2000s, houses business and health sciences teaching and the Lance Twomey Lecture Theatre.",
    architect=UNKNOWN,
    building=("The building was officially opened by the Governor-General, Michael Jeffery, on 10 June 2005, as recorded on its plaque; the campus dataset dates its construction to 2001 {plaques}{buildings-json}. "
              "Its lecture theatre was renamed the Lance Twomey Lecture Theatre in honour of Professor Lance Twomey, a physiotherapist who joined WAIT as a lecturer in 1969 and was Vice-Chancellor from 1997 to 2006 {news-twomey}. "
              "During his tenure Curtin opened its campus in Miri, Sarawak, and the main campus landscape was substantially enhanced {news-twomey}{curtin-past-leaders}. "
              "A redevelopment of the building was under way in 2026 {buildings-json}."),
    context="", groups=["contemporary"])

P["410"] = dict(
    lede="The Curtin Medical School, completed in 2016, is a sculptural five-storey building whose curved concrete facade is said to be inspired by a DNA fingerprint.",
    architect="The building was designed by GHD Design, the architectural arm of the engineering firm GHD, and built by Georgiou under a $40 million contract signed in July 2014 {ghd-410}{georgiou-410}.",
    building=("The five-storey, 6,350 m2 building occupies a triangular site; it was completed in 2016 and opened by Premier Colin Barnett in 2017 {properties-b410}{plaques}{curtin-history}. Curtin's history records that the School was established to increase the number of doctors in the State and offered the only undergraduate medical degree in Western Australia {curtin-history}. "
              "Its mass follows the east and south boundaries, with a dramatic cantilever over the main entry at the apex, while the north-west facade curves around a courtyard {ghd-410}. "
              "Curved precast panels of coloured concrete with vertical shading fins form a facade that Curtin describes as \"inspired by a DNA fingerprint\" {properties-b410}. "
              "Inside, a large atrium links all five levels so that walking becomes the natural choice {properties-b410}, and exposed in-situ concrete beams are textured to match the neighbouring buildings {georgiou-410}."),
    context=("The Medical School combines two tendencies of recent Australian architecture: expressive, figurative form, here in the cantilever and the DNA-inspired facade, and a renewed respect for context, seen in the decision to texture the concrete to match the older buildings nearby {properties-b410}{georgiou-410}. "
             "The atrium reflects the \"active design\" movement in health and education buildings, which uses visible stairs and shared spaces to encourage movement and chance encounter {properties-b410}{bg}."),
    groups=["contemporary"])

P["418"] = dict(
    lede="The School of Design and the Built Environment, completed in 2022, is the flagship of the Exchange precinct and one of the most awarded buildings on the campus.",
    architect=("The building was designed by Wardle (formerly John Wardle Architects) of Melbourne as design architect and principal consultant, with a team including John Wardle, Stefan Mee and Meaghan Dwyer; Christou Design Group was consulting architect, Lendlease the builder and Realm Studios the landscape architect {archau-dbe}{wardle-dbe}{buildings-json}. "
               "Wardle had already designed two of Australia's best-known architecture schools, the Kaurna Building at the University of South Australia (2006) and the Melbourne School of Design (2015, with NADAAA) {archau-dbe}."),
    building=("The five-storey, 18,065 m2 building was begun in June 2019 and completed in February 2022 {buildings-json}{wardle-dbe}. Curtin's history timeline instead says that the contract for the first stage of Exchange was awarded in 2019 and that construction began in August, starting with this building {curtin-history}. The June and August dates are not reconciled here. "
              "It is arranged around an external courtyard, so that its thin floor plates have light and views, often in two directions {archau-dbe}. "
              "An internal \"blue carpet\" circulation space runs through all levels, with pin-up surfaces for design reviews {archau-dbe}. "
              "The ground floor, with a makerspace, collaboration hub and exhibition space, is porous and street-like, and about 20 per cent of the floor area is let to industry tenants {archau-dbe}{wardle-dbe}. "
              "An integrated artwork, Winin Katidjin Bilya by Kamsani Bin Salleh with Noongar Elders, depicts the Living Knowledge River, and a work by Janet Laurence occupies the foyer {news-exchange-art}{archau-dbe}."),
    context=("The building was designed as a \"living laboratory\" and teaching tool, with biophilic planting, visible energy metering and shared precinct services contributing to its 6 Star Green Star rating {wardle-dbe}{archau-dbe}. "
             "It replaced Building 201, the Brutalist block in which architecture had been taught since 1971, and the contrast between the two is instructive: one an inward-looking departmental building, the other a porous, mixed-use building that shares its ground floor with the street and its upper floors with industry {archau-dbe}{bg}. "
             "It won the 2023 AIA WA Hillson Beasley Award for Educational Architecture, together with awards for Interior and Sustainable Architecture {archau-dbe}{wardle-dbe}. "
             "The award is named after Hillson Beasley, Chief Architect of the Western Australian Public Works Department in the early twentieth century, the same department in which Vin Davies would later design the first WAIT buildings {bg}."),
    groups=["exchange", "contemporary"])

P["420"] = dict(
    lede="Building 420 is the mixed-use heart of Exchange, combining a hotel, apartments, a college and shops beside Curtin Central bus station.",
    architect=("The building was designed by the Melbourne practice six degrees architects, with a team listed by the Australian Institute of Architects that includes Peter Malatt and Simon O'Brien; the developer was Live in Learning {aia-420}{buildings-json}. "
               "six degrees is known for hospitality, residential and education projects in Melbourne {bg}."),
    building=("The ten-level building, completed at the end of 2021, holds the Nesuto Curtin boutique hotel, Zamia Apartments, Curtin College and ground-floor retail beside Curtin Central bus station {aia-420}{news-exchange-update}. "
              "Its parts are expressed separately in red brick, textured concrete and metal sunscreens {aia-420}. "
              "Photographs show the hotel from the west, the apartments from the east and the street through the precinct, Beazley Avenue, in 2023 {photos}."),
    context=("The architects present the building as a \"city of innovation\" that imitates the organic growth of a city, and they chose its materials as ones already familiar on the campus {aia-420}. "
             "It is described as one of Western Australia's first transit-oriented developments {aia-420}, and its articulation into several apparently separate buildings is a common strategy for giving a large mixed-use block the grain of a city street {bg}."),
    groups=["exchange"])

P["431"] = dict(
    lede="UniLodge Twin Dolphin Hall is a ten-storey, 517-bed hall of residence in the Exchange precinct, completed in 2021.",
    architect=("No source consulted names the architect of this building individually. The contributing architects for Exchange Stage 01 were Wardle, nettletontribe and six degrees, with Christou Design Group as precinct architect {buildings-json}."),
    building=("The self-catered hall offers studio, ensuite and shared apartments with common lounges, kitchens and a games area, and was completed at the end of 2021 {news-exchange-res}{news-exchange-update}{curtin-vickery}. "
              "It is operated by UniLodge, with a supermarket and cafe at street level {buildings-json}. "
              "Photographs show the tower from the north-west, from Building 420 and from Beazley Avenue {photos}."),
    context="", groups=["exchange", "residences"])

P["433"] = dict(
    lede="St Catherine's College at Exchange is a 407-room residential college completed in 2021, whose undulating balconies are inspired by the banksia.",
    architect=("The building was designed by nettletontribe, with design leads Glen Mallett and Voy Taskovski and project director Trevor Hamilton; it was built by ProBuild, with landscape by Realm {aia-stcath}. "
               "nettletontribe is a Sydney-based practice with a large portfolio of residential and education buildings {bg}."),
    building=("The catered college of 407 rooms, completed at the end of 2021, mixes self-contained and dormitory-style rooms grouped as singles or \"family\" clusters, with common areas {news-exchange-res}{aia-stcath}. "
              "It is Curtin's only catered residential college on campus {curtin-vickery}. The college shares its name with St Catherine's College at the University of Western Australia, whose organisation operates it {bg}."),
    context=("The architects cite the banksia as their inspiration: the undulating balcony balustrades recall the Perth landscape, and interior materials and colours draw on Western Australian native flora {aia-stcath}. "
             "This botanical regionalism, which finds identity in local flora and landscape rather than in historical building forms, has become a recurrent theme of contemporary Western Australian architecture {bg}."),
    groups=["exchange", "residences"])
