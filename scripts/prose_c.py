"""Per-building prose, part C (buildings 500-620). Citation tokens {source-id}; {bg} = background knowledge."""
from prose_a import UNKNOWN, PWD_PROBABLE

TP_UNKNOWN = ("No published source consulted for this draft names the architect or gives a date for this building. "
              "As a Technology Park building it was probably built for a commercial or government tenant and later occupied by Curtin, and the park's records or the Curtin Archives would be the places to confirm its history {inherit-02021}{bg}.")

P = {}

P["500"] = dict(
    lede="The Resources and Chemistry Precinct, opened in 2009, is a $116 million complex of 100 laboratories that marks the Manning Road entrance to the campus.",
    architect="No published source consulted for this draft names the architect of the precinct {buildings-json}.",
    building=("The precinct was opened by Premier Colin Barnett on 13 November 2009 {news-rcp}. Curtin's history presents it as a collaboration between university, industry and community in the resources and energy field {curtin-history}. "
              "It contains exactly 100 laboratories, ten of them for teaching, and was funded with BHP Billiton and the State and Federal governments {news-rcp}. "
              "It also houses ChemCentre, the Western Australian Government's chemistry agency {buildings-json}{bg}. "
              "Curtin described it as incorporating art into the core of its design, with interactive \"electro-art\" installations {news-rcp-art}. "
              "Photographs show its long facades from Manning Road and from the south-west {photos}."),
    context=("inHerit cites the precinct as an example of the later, contemporary buildings on the campus, constructed of prefabricated concrete, curtain walling and steel {inherit-14873}. "
             "As a gateway building, it presents the University to the city through its research, and its integration of interactive art reflects the 2000s interest in making science legible to the public {news-rcp-art}{bg}."),
    groups=["contemporary"])

P["501"] = dict(
    lede="Building 501 houses the School of Education.",
    architect=PWD_PROBABLE,
    building="The building houses teaching for the School of Education {buildings-json}. A photograph shows its rear from the east, and another shows it beside Building 208 {photos}.",
    context="", groups=["wait"])

P["502A"] = dict(
    lede="Building 502A provides general learning spaces.",
    architect=UNKNOWN,
    building="The building provides teaching rooms {buildings-json}. A photograph shows it beside its neighbours 502B and 502C {photos}.",
    context="", groups=["contemporary"])

P["502B"] = dict(
    lede="Building 502B houses the University's health and safety team.",
    architect=UNKNOWN,
    building="The building houses health and safety administration {buildings-json}. A photograph shows it beside Building 502C {photos}.",
    context="", groups=["contemporary"])

P["502C"] = dict(
    lede="Building 502C provides general learning spaces.",
    architect=UNKNOWN,
    building="The building provides teaching rooms {buildings-json}. A photograph shows it beside Building 502B {photos}.",
    context="", groups=["contemporary"])

P["510"] = dict(
    lede="The Musallah is the campus prayer hall for Muslim students and staff, a recent building in a minimalist idiom.",
    architect="No source consulted names the architect {mosqpedia-musallah}.",
    building=("A secondary listing describes a recently built musallah of about 570 m2, clad in black-painted corrugated metal, with separate prayer halls, facilities for ablution (wudu) and capacity for about 100 worshippers; it replaced an older prayer room {mosqpedia-musallah}. "
              "The campus map labels it \"Mushallah (Majid)\" {buildings-json}. No openly licensed photograph was found for this draft."),
    context=("Purpose-built prayer facilities have become a feature of Australian campuses as their student populations have diversified, and many adopt a restrained, abstract architecture in which orientation toward Mecca, separate entrances and ablution areas shape the plan more than any historical style {bg}. "
             "The use of corrugated metal, a material deeply embedded in Australian building, sets this musallah within a local tradition of plain, robust sheds {mosqpedia-musallah}{bg}."),
    groups=["contemporary"])

FF = ("The building was designed in the mid-1980s by Forbes and Fitzhardinge, by then trading as Forbes and Fitzhardinge Woodland, for the mining company CRA {inherit-02021}{aia-brodie}. "
      "The firm had been founded by Howard Forbes (1904-1975) and John Fitzhardinge (1911-2008) and was one of Perth's leading postwar practices; Tony Brand, later of Brand, Deykin and Hay, was a partner from 1964 {taylor-forbes}{taylor-fitzhardinge}{taylor-brand}.")

P["610"] = dict(
    lede="The Brodie Hall Building, built in the mid-1980s as CRA's Advanced Technical Development laboratory, is the architectural highlight of Technology Park and among the most awarded buildings in Western Australia.",
    architect=FF,
    building=("Built as the CRA Advanced Technical Development building, it now houses the Curtin Institute of Radio Astronomy and part of the WA School of Mines {inherit-02021}{buildings-json}. "
              "The laboratory block sits between east and west \"bookends\" of stone masonry, with full-height, sun-screened glazing to north and south that braces a light curtain wall {aia-brodie}. "
              "The structure gives open-plan laboratories with a deep ceiling void for services {aia-brodie}. "
              "The road on which Technology Park is laid out, Brodie-Hall Drive, honours Sir Laurence Brodie-Hall, a WA School of Mines graduate who rose to lead the Western Mining group and was one of the school's strongest supporters {archives-brodiehall}; the building's name presumably honours him as well {bg}."),
    context=("The building is an early passive-solar laboratory, driven, in the words of the Institute of Architects, by \"simple geometry\" and a clear expression of structure and programme {aia-brodie}. "
             "Its strategy, with solid masonry to block the low east and west sun and shaded glass to admit light from north and south, applies climatic principles that Australian architects had been developing since the 1970s energy crisis {aia-brodie}{bg}. "
             "Its taut glazing and exposed services place it in the High-Tech or Late Modern tradition of Foster and Rogers, but its heavy stone ends anchor it to the ground and the climate in a way that anticipates Frampton's call for a Critical Regionalism {frampton-1983}{bg}. "
             "It received an RAIA WA award in 1990, a special mention in the 1991 International R&D Laboratory Awards, the Triennial Architecture Medal in 1993, the RAIA WA Architecture Medal in 1994 and, in 2025, the Richard Roach Jewell Award for Enduring Architecture, whose jury called it one of the finest examples of its era in Australia {inherit-02021}{aia-brodie}."),
    groups=["techpark"])

P["613"] = dict(
    lede="The Australian Resources Research Centre, opened in 2001, brought CSIRO's resources divisions and Curtin's geophysicists together under one roof in Technology Park.",
    architect=("The architect is not confirmed. The 1999 report of the Parliamentary Standing Committee on Public Works on the CSIRO centre at Technology Park took evidence from Peter Christou of Christou Casella and Jee Architects, which suggests that the firm designed it, but this was not verified in the report's verbatim text {aph-pwc-1999}. "
               "The campus map labels the building \"AARC\"; its identification with the ARRC is inferred from its name and location {buildings-json}."),
    building=("The ARRC opened in 2001 for CSIRO's Exploration and Mining and Petroleum Resources divisions and Curtin's Department of Exploration Geophysics, with $35 million from the State Government {wa-arrc-2000}{buildings-json}. "
              "The 1999 committee report describes a complex of about 14,700 m2 gross, comprising some 6,500 m2 of research space and laboratories, 5,200 m2 of process bays and 3,000 m2 of public facilities on a sloping site {aph-pwc-1999}. "
              "At its heart is a connecting gallery, a three-level space for staff beneath overhead glazing, and the design aimed for long-term flexibility and simple maintenance {aph-pwc-1999}."),
    context=("The glazed internal street was one of the defining devices of research buildings in the 1990s and 2000s, intended to bring scientists from different groups into everyday contact and so encourage collaboration {aph-pwc-1999}{bg}. "
             "The ARRC applied that idea to a partnership between a national research agency and a university, which is the essence of the science park model {inherit-02021}{bg}."),
    groups=["techpark"])

def _tp(lede, building):
    return dict(lede=lede, architect=TP_UNKNOWN, building=building, context="", groups=["techpark"])

P["601"] = _tp("Building 601 is a Technology Park building occupied by Curtin's Faculty of Science and Engineering.", "The building is one of several in Technology Park Bentley used by the Faculty of Science and Engineering {buildings-json}. No openly licensed photograph of it was found for this draft.")
P["602"] = _tp("Building 602 is a Curtin-occupied building in Technology Park Bentley.", "Photographs show the Curtin entrance at Unit 4 of the Enterprise building, used for higher degree by research students {photos}{buildings-json}.")
P["603"] = _tp("Building 603 is a Curtin-occupied building in Technology Park Bentley.", "No published description of the building's use or history was found for this draft {buildings-json}.")
P["604"] = _tp("Building 604 (Unit 6) is a Curtin-occupied building in Technology Park Bentley.", "No published description of the building's use or history was found for this draft {buildings-json}.")
P["605"] = _tp("Building 605 houses Curtin's Financial Services in Technology Park Bentley.", "The building houses the University's Financial Services {buildings-json}. No openly licensed photograph of it was found for this draft.")
P["609"] = _tp("Building 609 is a Curtin-occupied building in Technology Park Bentley.", "No published description of the building's use or history was found for this draft {buildings-json}.")
P["611"] = _tp("Building 611 is a Technology Park building occupied by Curtin's Faculty of Science and Engineering.", "The building is one of several in Technology Park Bentley used by the Faculty of Science and Engineering {buildings-json}.")
P["612"] = _tp("Building 612 is a Technology Park building occupied by Curtin's Faculty of Science and Engineering.", "The building is one of several in Technology Park Bentley used by the Faculty of Science and Engineering {buildings-json}.")
P["614"] = _tp("Building 614 houses the Curtin Corrosion Centre in Technology Park Bentley.", "The building houses the Curtin Corrosion Centre, which researches the corrosion of materials in industry {buildings-json}{bg}. A photograph shows the building's exterior {photos}.")
P["616"] = _tp("Building 616 is a Curtin-occupied building in Technology Park Bentley.", "No published description of the building's use or history was found for this draft {buildings-json}.")
P["619"] = _tp("Building 619 is a Technology Park building occupied by Curtin's Faculty of Science and Engineering.", "The building is one of several in Technology Park Bentley used by the Faculty of Science and Engineering {buildings-json}.")
P["620"] = _tp("Building 620 houses part of Digital and Technology Solutions, Curtin's IT service, in Technology Park Bentley.", "The building is used by Digital and Technology Solutions {buildings-json}. No openly licensed photograph of it was found for this draft.")
