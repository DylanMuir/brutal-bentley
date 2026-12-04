"""Hand-compiled artwork records. Writes scripts/artworks_src.json for artworks_build.py."""
import json, os
S={
'tour26':("Curtin SoundCloud tour of sculptures and murals, 2026 map (Curtin Properties)","https://s38508.pcdn.co/wp-content/uploads/sites/5/2026/06/curtin-soundcloud-tour-sculptures-murals-2026.pdf",True),
'tour21':("Curtin SoundCloud tour of sculptures and murals, 2021 map (Curtin Properties)","https://s38508.pcdn.co/wp-content/uploads/sites/5/2021/12/curtin-soundcloud-tour-sculptures-murals.pdf",True),
'sc':("Curtin University Bentley Art and Gardens Audio Tour (SoundCloud playlist)","https://soundcloud.com/talei-howell-price/sets/audio-descriptions-of-artwork-and-gardens-found-on-curtin-university-bentley-campus",True),
'pc16':("Public Campus 2016 (Curtin Properties, Explore Curtin)","https://properties.curtin.edu.au/visit-curtin/art-culture/public-campus-2016/",True),
'formmap':("PUBLIC Campus 2016 artwork locations map (FORM, published by Curtin Properties)","https://s38508.pcdn.co/wp-content/uploads/sites/5/2021/03/form-curtin2016.pdf",True),
'news16':("Curtin gets colourful as PUBLIC Campus 2016 begins (Curtin News, 6 Apr 2016)","https://www.curtin.edu.au/news/curtin-gets-colourful-as-public-campus-2016-begins/",True),
'jcgpa':("Public Art (John Curtin Gallery)","https://www.curtin.edu.au/jcg/explore/public-art/",True),
'jcgtaylor':("Campus Public Art Tour: Howard Taylor (John Curtin Gallery event, 2024)","https://www.curtin.edu.au/jcg/events/campus-public-art-tour-howard-taylor/",True),
'jcgtour25':("Campus Public Art Tours with Mikaela Miller (John Curtin Gallery event, Nov 2025)","https://www.curtin.edu.au/jcg/events/campus-public-art-tours-kambarang-25/",True),
'ht26':("2026 Hidden Treasures map (Curtin Properties)","https://s38508.pcdn.co/wp-content/uploads/sites/5/2025/12/2026_Hidden_Treasures_a4.pdf",True),
'oa':("Curtin Uni: murals, sculptures, gardens and so much more (Out and About FNC blog, 2023, updated 2025)","https://www.outandaboutfnc.com/post/curtin-uni-murals-sculptures-gardens-and-so-much-more",False),
'db':("HENSE paints colossal prismatic passageway at Perth's Curtin University (designboom, 14 Jul 2016)","https://www.designboom.com/art/hense-curtin-university-ceiling-painting-perth-australia-form-public2016-07-14-2016/",False),
'san':("Add Fuel: Upwards Descent in Perth, Australia (StreetArtNews, Apr 2016)","https://streetartnews.net/2016/04/add-fuel-upwards-descent-in-perth-australia.html",False),
'sbts':("Tribute: Lou Lambert 1941-2025 (Sculpture by the Sea)","https://sculpturebythesea.com/tribute-lou-lambert-1941-2025-great-sculptor-gentleman/",False),
}
def src(*k): return [dict(title=S[x][0],url=S[x][1],primary=S[x][2]) for x in k]
P='https://s38508.pcdn.co/wp-content/uploads/sites/5/2021/03/public-campus-2016-%s-1920x1080.jpg'
def pcimg(slug,cap): return dict(url=P%slug,caption=cap,source="Curtin Properties, Public Campus 2016 page",primary=True,licence="Not stated; Curtin copyright assumed")
def scimg(code): return dict(url="https://i1.sndcdn.com/artworks-%s-t500x500.jpg"%code,caption="Cover image of the audio tour track",source="Curtin audio tour on SoundCloud",primary=True,licence="Not stated")
def ni(url,cap,src_,prim=True): return dict(url=url,caption=cap,source=src_,primary=prim,licence="Not stated")
SC='https://soundcloud.com/talei-howell-price/'
PUB="PUBLIC Campus 2016 (FORM festival of urban activation and art, 4-10 Apr 2016)"
A=[]
def add(**k):
    k.setdefault('collection',None); k.setdefault('narrator',None); k.setdefault('notes',None); k.setdefault('artist_origin',None); k.setdefault('program',None); k.setdefault('medium',None); k.setdefault('year',None)
    A.append(k)
add(id='hense-untitled',status='current',tour_number_2026=1,tour_number_2021=1,type='mural',title='Untitled',artist='HENSE',artist_origin='USA (Atlanta)',year=2016,medium='Paint on soffit (ceiling mural)',program=PUB,nearest_building='408',location='Undercover ceiling (roof soffit) of Building 408',_px=(172.3,149.4),_mapsrc='2026',
 description="Undulating, multicoloured abstract ceiling mural; the artist's second mural for FORM and his first ceiling. Curtin News reported it on the undercover roof of Building 408. designboom gives its size as about 200 x 60 ft (secondary).",
 audio_url=SC+'hense',images=[pcimg('hense','Untitled by HENSE'),scimg('000263027024-ts3hy9'),ni('https://www.designboom.com/wp-content/uploads/2016/07/HENSE-ceiling-painting-curtin-university-perth-australia-designboom-1800.jpg','Ceiling view','designboom',False)],
 sources=src('tour26','sc','pc16','formmap','news16','db'))
add(id='jones-mardarburdar-alignment-ii',status='current',tour_number_2026=2,tour_number_2021=2,type='sculpture',title='Mardarburdar Alignment II',artist='David Jones',nearest_building='407',location='Sculpture Garden, between Buildings 403 and 407',_px=(215.7,271.6),_mapsrc='2026',
 description="Sculpture in the Sculpture Garden; Curtin's Hidden Treasures map says the garden's artwork is by David Jones. A blog describes it as a sculpture and water feature referring to Mardarburdar Hill and a nearby spring, an Aboriginal site (secondary, unverified).",
 audio_url=SC+'mardarburdar',images=[scimg('000263031284-subojh')],sources=src('tour26','sc','ht26','oa'),
 notes="Year, medium and commissioning not found in any online primary source. 'Mardarburdar' meaning not verified.")
add(id='hughes-odgers-map-to-the-horizon',status='current',tour_number_2026=3,tour_number_2021=3,type='mural',title='A Map to the Horizon',artist='Kyle Hughes-Odgers',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='405',location='East side of Building 405, facing Brand Drive',_px=(380.8,301.3),_mapsrc='2026',
 description="Large mural painted for PUBLIC Campus 2016 (FORM map stop 2, near Building 405).",
 audio_url=SC+'map-to-the-horizon',images=[pcimg('map-to-horizon','A Map to the Horizon by Kyle Hughes-Odgers'),scimg('000263030924-qfemw9')],sources=src('tour26','sc','pc16','formmap'))
add(id='shade-garden',status='current',tour_number_2026=4,tour_number_2021=4,type='garden',title='Shade Garden',artist=None,nearest_building='310',location='West side of Building 310',_px=(289.9,392.0),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Shaded garden for resting under trees (Hidden Treasures map).",audio_url=SC+'shade-garden',images=[scimg('000260528075-m3mr3g')],sources=src('tour26','sc','ht26'))
add(id='japanese-garden',status='current',tour_number_2026=5,tour_number_2021=5,type='garden',title='Japanese Garden',artist=None,year=1972,nearest_building='401',location='Courtyard on the north side of Building 401',_px=(210.8,397.0),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Japanese-style garden, installed in 1972 according to Curtin's 2026 Hidden Treasures map. Start of the 'sound walk' to the Spiritual Garden.",
 audio_url=SC+'japanese-garden',images=[ni('https://s38508.pcdn.co/wp-content/uploads/sites/5/2024/06/japanese-garden.jpg','Japanese Garden','Curtin Properties, Hidden Treasures page'),scimg('000263030261-nf4tc0')],sources=src('tour26','sc','ht26'))
add(id='kalamaras-three-figures',status='current',tour_number_2026=6,tour_number_2021=6,type='sculpture',title='Three Figures',artist='Leon Kalamaras',nearest_building='401',location='Atkinson Forum, south-west corner of Building 401',_px=(221.7,436.0),_mapsrc='2026',
 description="Sculpture on the Atkinson Forum walking-tour route. A blog says the artist is a Curtin graduate (secondary).",
 audio_url=SC+'three-figures',images=[scimg('000260528147-uho4lx')],sources=src('tour26','sc','oa'),
 notes="Year and medium not found online. The blog spells the name 'Kalamaris'; Curtin's map and SoundCloud use 'Kalamaras'.")
add(id='tresoldi-hearth',status='current',tour_number_2026=7,tour_number_2021=7,type='sculpture',title='(H)EARTH',artist='Edoardo Tresoldi',artist_origin='Italy',year=2016,medium='Wire mesh, enclosing a living tree (from Curtin photograph)',program=PUB,nearest_building='401',location='Atkinson Forum, south side of Building 401',_px=(241.1,448.5),_mapsrc='2026',
 description="Transparent wire-mesh sculpture built around a tree beside Building 401, made for PUBLIC Campus 2016 (FORM map stop 7A).",
 audio_url=SC+'hearth',images=[pcimg('h-earth','(H)EARTH by Edoardo Tresoldi'),scimg('000263026826-a0ukdk')],sources=src('tour26','sc','pc16','formmap'),
 notes="Curtin's tour map and SoundCloud spell the first name 'Eduardo'; FORM's map uses 'Edoardo', the artist's own spelling.")
add(id='taylor-way-through',status='current',tour_number_2026=8,tour_number_2021=8,type='sculpture',title='Way Through',artist='Howard Taylor',artist_origin='Western Australia (1918-2001)',year='1977-78',collection='Curtin University Art Collection',nearest_building='307',location='Between Atkinson Forum and Building 307',_px=(252.6,475.8),_mapsrc='2026',
 description="The first major sculpture commissioned by WAIT (now Curtin) for an outdoor setting (John Curtin Gallery). A blog says it was inspired by a fallen, decaying tree (secondary).",
 audio_url=SC+'way-through',images=[scimg('000260528411-cqz4nw')],sources=src('tour26','sc','jcgtaylor','jcgpa','oa'))
add(id='edible-garden',status='current',tour_number_2026=9,tour_number_2021=10,type='garden',title='Edible Garden',artist=None,nearest_building='102',location='North-west of Building 102, by Sir Charles Court Promenade',_px=(107.7,452.1),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Shared garden of fruit and herbs; visitors may pick what they need and leave some for others (Hidden Treasures map).",audio_url=SC+'edible-garden',images=[scimg('000306815040-xv0cjn')],sources=src('tour26','sc','ht26'))
add(id='jabbari-you-are-the-world',status='current',tour_number_2026=10,tour_number_2021=11,type='mural',title='You Are The World',artist='Karim Jabbari',artist_origin='Tunisia (based in Canada)',year=2016,medium='Mural: Arabic calligraphy in copper/rose-gold paint with a dark figure (from Curtin photograph)',program=PUB,nearest_building='102',location='East wall between Buildings 101 and 102',_px=(134.2,494.5),_mapsrc='2026',
 description="Calligraphy mural with a silhouetted standing figure, painted for PUBLIC Campus 2016 (FORM map stop 3, near 101/102).",
 audio_url=SC+'you-are-the-world',images=[pcimg('you-are-world','You Are The World by Karim Jabbari'),scimg('000263036021-017lvv')],sources=src('tour26','sc','pc16','formmap','oa'))
add(id='criddle-untitled',status='current',tour_number_2026=11,tour_number_2021=14,type='mural',title='Untitled',artist='Jae Criddle',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='204',location='East end of Building 204',_px=(276.6,717.5),_mapsrc='2026',narrator='The artist',
 description="Mural of a crowd of misshapen characters walking in different directions (blog, secondary). PUBLIC Campus 2016, FORM map stop 8.",
 audio_url=SC+'jae-criddle-untitled',images=[pcimg('jae-criddle','Untitled by Jae Criddle'),scimg('000263027432-i0gb6z')],sources=src('tour26','sc','pc16','formmap','oa'))
add(id='mills-truth-stops-every-conversation',status='current',tour_number_2026=12,tour_number_2021=15,type='mural',title='The Truth Stops Every Conversation',artist='Stormie Mills',artist_origin='Perth',year=2016,medium='Mural (monochrome)',program=PUB,nearest_building='204',location='South-east corner of Building 204 (Engineering)',_px=(265.2,740.1),_mapsrc='2026',narrator='The artist',
 description="Monochrome astronaut figure on the Engineering building (Curtin News caption). Mills has painted walls since 1982. SoundCloud track has the artist discussing the work.",
 audio_url=SC+'stormie',images=[pcimg('truth-stops','The Truth Stops Every Conversation by Stormie Mills'),ni('https://www.curtin.edu.au/news/wp-content/uploads/2016/04/MG_3169.jpg','Stormie Mills with the mural in progress (photo Bewley Shaylor and FORM)','Curtin News'),scimg('000263036147-og2zwp')],sources=src('tour26','sc','pc16','formmap','news16'))
add(id='mediterranean-garden',status='current',tour_number_2026=13,tour_number_2021=16,type='garden',title='Mediterranean Garden',artist=None,nearest_building='203',location='Courtyard between Buildings 202 and 203',_px=(244.1,963.9),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Garden courtyard labelled on the tour map beside Building 203.",audio_url=SC+'mediterranean-garden',images=[scimg('000260527799-xdpvq5')],sources=src('tour26','sc'))
add(id='borondo-limits',status='current',tour_number_2026=14,tour_number_2021=17,type='mural',title='Limits',artist='Borondo (Gonzalo Borondo)',artist_origin='Spain',year=2016,medium='Mural',program=PUB,nearest_building='208',location='East end of Building 208',_px=(142.3,908.7),_mapsrc='2026',
 description="Multi-level mural said to contain a hidden message (blog, secondary). PUBLIC Campus 2016, FORM map stop 7B at Building 208.",
 audio_url=SC+'limits',images=[scimg('000263030765-10vpa0')],sources=src('tour26','sc','formmap','oa'))
add(id='lambert-loco-form',status='current',tour_number_2026=15,tour_number_2021=18,type='sculpture',title='Loco Form',artist='Lou Lambert (1941-2025)',nearest_building='208',location='Lawn east of Building 208',_px=(158.6,892.0),_mapsrc='2026',
 description="Sculpture by Lou Lambert, described by a blog as a Curtin graduate (secondary). Sculpture by the Sea published a tribute on his death in 2025 (secondary).",
 audio_url=SC+'loco',images=[scimg('000260527508-xdb5ro')],sources=src('tour26','sc','oa','sbts'),notes="Year and medium not found online.")
add(id='add-fuel-upwards-descent',status='current',tour_number_2026=16,tour_number_2021=19,type='mural',title='Upwards Descent',artist='Add Fuel (Diogo Machado)',artist_origin='Portugal (Lisbon)',year=2016,medium='Mural painted with layered tile stencils (azulejo style)',program=PUB,nearest_building='208',location='Building 208, north-east side',_px=(123.4,883.8),_mapsrc='2026',
 description="Portuguese-tile-style mural wrapping a curved surface with an illusion of peeling layers; his first work in Australia (StreetArtNews, secondary).",
 audio_url=SC+'upward-descent',images=[pcimg('upwards-decent','Upwards Descent by Add Fuel'),ni('https://streetartnews.net/wp-content/uploads/2016/04/Add_Fuel_UPWARDS_DESCENT_PUBLIC2016_Australia_01.jpg','Upwards Descent','StreetArtNews',False),scimg('000263035871-wzo4xv')],sources=src('tour26','sc','pc16','formmap','san'))
add(id='jabbari-joussour-bridges',status='current',tour_number_2026=17,tour_number_2021=20,type='mural',title='Joussour (Bridges)',artist='Karim Jabbari',artist_origin='Tunisia (based in Canada)',year=2016,medium='Calligraphy mural',program=PUB,nearest_building='208',location='North side of Building 208',_px=(121.6,859.4),_mapsrc='2026',
 description="Calligraphy mural on Building 208, where many of Curtin's writing classes are held. Before it was finished Curtin News said it would recreate lettering from old Tunisian coins; a blog says it quotes the opening of a Randolph Stow poem (secondary).",
 audio_url=SC+'joussour',images=[pcimg('bridges','Bridges by Karim Jabbari'),ni('https://www.curtin.edu.au/news/wp-content/uploads/2016/04/IMG_1922B.jpg','Jessee Lee Johns (above) and Karim Jabbari (ground level) at work (photo Bewley Shaylor and FORM)','Curtin News'),scimg('000263030639-o329hu')],sources=src('tour26','sc','pc16','formmap','news16','oa'))
add(id='johns-wide-open-road',status='current',tour_number_2026=18,tour_number_2021=21,type='mural',title='Wide Open Road',artist='Jessee Lee Johns',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='209',location='South side of Building 209',_px=(115.4,843.1),_mapsrc='2026',
 description="Two-dimensional mural of a rural service station, about the romance of road trips and the infrastructure that makes them possible (artist quoted in Curtin News).",
 audio_url=SC+'wide-open-road',images=[ni('https://www.curtin.edu.au/news/wp-content/uploads/2016/04/IMG_1922B.jpg','Jessee Lee Johns at work (photo Bewley Shaylor and FORM)','Curtin News'),scimg('000306815277-mynrva')],sources=src('tour26','sc','formmap','news16'))
add(id='native-garden',status='current',tour_number_2026=19,tour_number_2021=22,type='garden',title='Native Garden',artist=None,nearest_building='216',location='East of Buildings 208/209, by Sir Charles Court Promenade',_px=(157.6,850.9),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Garden of native plants on the promenade.",audio_url=SC+'native-garden',images=[scimg('000260527901-8xgiqk')],sources=src('tour26','sc'))
add(id='tellas-to-the-desert',status='current',tour_number_2026=20,tour_number_2021=23,type='mural',title='To the Desert',artist='Tellas (Fabio Schirru)',artist_origin='Italy (Sardinia)',year=2016,medium='Mural',program=PUB,nearest_building='208',location='West end of Building 208',_px=(53.4,899.2),_mapsrc='2026',
 description="Landscape mural of the Pinnacles, moving from coastal green to desert yellow (blog, secondary).",
 audio_url=SC+'to-the-desert',images=[pcimg('to-the-dessert','To the Desert by Tellas'),scimg('000260528252-vgr863')],sources=src('tour26','sc','pc16','formmap','oa'),
 notes="The 2026 map text reads 'TellasHouse' only because a map label runs into it; SoundCloud and FORM give 'Tellas'. Real name from general knowledge, not a primary source.")
add(id='welsh-create-your-door',status='current',tour_number_2026=21,tour_number_2021=24,type='mural',title='Create Your Door',artist='Hayley Welsh',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='208',location='North-west corner of Building 208',_px=(73.2,879.1),_mapsrc='2026',narrator='The artist',
 description="Mural featuring the artist's characters and community-written script (blog, secondary).",
 audio_url=SC+'create-your-door',images=[pcimg('create-your-door','Create Your Door by Hayley Welsh'),scimg('000263026637-5bgta7')],sources=src('tour26','sc','pc16','formmap','oa'))
add(id='amok-island-banksia-menziesii',status='current',tour_number_2026=22,tour_number_2021=25,type='mural',title='Banksia Menziesii',artist='Amok Island',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='209',location='South-west side of Building 209',_px=(82.7,851.2),_mapsrc='2026',
 description="Large mural of the firewood banksia (Banksia menziesii), which grows on campus (blog, secondary).",
 audio_url=SC+'banksia-menziesii',images=[pcimg('banksia','Banksia Menziesii by Amok Island'),scimg('000263024426-2sost2')],sources=src('tour26','sc','pc16','formmap','oa'))
add(id='dee-campus-current',status='current',tour_number_2026=23,tour_number_2021=26,type='mural',title='Campus Current',artist='Liam Dee',artist_origin='Perth',year=2016,medium='Mural',program=PUB,nearest_building='210',location='Between Buildings 210 and 213',_px=(78.6,693.6),_mapsrc='2026',
 description="Mural painted for PUBLIC Campus 2016 (FORM map stop 10).",
 audio_url=SC+'campus-current',images=[pcimg('campus-current','Campus Current by Liam Dee'),scimg('000263026604-82c58f')],sources=src('tour26','sc','pc16','formmap'))
add(id='taylor-cyclops',status='current',tour_number_2026=24,tour_number_2021=27,type='sculpture',title='Cyclops',artist='Howard Taylor',artist_origin='Western Australia (1918-2001)',year=1965,medium='Concrete, glass mosaic tiles',collection='Curtin University Art Collection; gift of ANZ Bank, 1990',nearest_building='201',location='North-east corner of Building 201',_px=(90.9,608.2),_mapsrc='2026',
 description="Made with its partner work Untitled, Brass Relief (1965) for the ANZ Bank; both were given to Curtin when the bank's former Perth CBD headquarters was demolished in 1989.",
 audio_url=SC+'cyclops',images=[scimg('000306815136-tzz0lt')],sources=src('tour26','sc','jcgtaylor','jcgtour25','oa'),
 notes="JCG gives 'Gift of ANZ Bank, 1990' (2025) and says it was added after the 1989 demolition (2024).")
add(id='malaysian-garden',status='current',tour_number_2026=25,tour_number_2021=28,type='garden',title='Malaysian Garden',artist=None,nearest_building='109',location='Between Buildings 101 and 109',_px=(95.2,559.9),_mapsrc='2026',narrator='Emma Britten Jones, Curtin horticulturist',
 description="Garden with hanging chairs (Hidden Treasures map).",audio_url=SC+'malaysian-garden',images=[scimg('000263031470-5ifzsw')],sources=src('tour26','sc','ht26'))
add(id='spiritual-garden',status='current',tour_number_2026=None,tour_number_2021=None,type='garden',title='Spiritual Garden',artist=None,nearest_building='310',location='North of Building 310, near Building 404 (blue dot on the tour map)',_px=(325.3,371.1),_mapsrc='2026',
 description="End point of the sound walk from the Japanese Garden. Curtin's Hidden Treasures map says it has hidden murals by James Giddy.",
 audio_url=None,images=[],sources=src('tour26','ht26'),
 notes="The sound walk link (goo.gl/r3521s) no longer resolves and has no track in the SoundCloud playlist.")
add(id='qbic-sailor-story',status='removed_from_tour',tour_number_2026=None,tour_number_2021=9,type='mural',title='Sailor Story',artist='Rustam QBic',artist_origin='Russia',year=2016,medium='Mural',program=PUB,nearest_building='105',location='Between Buildings 102 and 105 (2021 map)',_px=(185.4,491.3),_mapsrc='2021',
 description="Mural painted for PUBLIC Campus 2016 (FORM map stop 4).",audio_url=SC+'sailor-story',images=[scimg('000263035382-7eov4m')],sources=src('tour21','sc','formmap'),
 notes="Not on the 2026 map; may have been removed or painted over. Unconfirmed.")
add(id='millo-from-her-to-eternity',status='removed_from_tour',tour_number_2026=None,tour_number_2021=12,type='mural',title='From Her to Eternity',artist='MILLO',artist_origin='Italy',year=2016,medium='Mural (black and white line work with colour figures)',program=PUB,nearest_building='105',location='Outside the TL Robertson Library (Building 105), south-west side (2021 map)',_px=(185.4,567.2),_mapsrc='2021',
 description="Large mural of two figures sitting over a cityscape, painted outside the Robertson Library (Curtin News caption).",
 audio_url=SC+'here-to-eternity',images=[pcimg('her-to-eternity','From Her to Eternity by MILLO'),ni('https://www.curtin.edu.au/news/wp-content/uploads/2016/04/SP-4.jpg','MILLO at work outside the Robertson Library (photo Sam Proctor)','Curtin News'),scimg('000263027186-lbt7tq')],sources=src('tour21','sc','pc16','formmap','news16'),
 notes="Not on the 2026 map; may have been removed (for example by library works). Unconfirmed.")
add(id='nixon-outside-in',status='removed_from_tour',tour_number_2026=None,tour_number_2021=13,type='mural',title='Outside In',artist='Chris Nixon',artist_origin='Fremantle/Perth',year=2016,medium='Ceiling mural',program=PUB,nearest_building='302',location='Ceiling at Building 302 (Curtin News; 2021 map)',_px=(381.0,623.6),_mapsrc='2021',narrator='The artist',
 description="Ceiling mural of a geometric butterfly as a 'gateway to the sky', bringing nature into a built-up space (artist quoted in Curtin News).",
 audio_url=SC+'outside-in',images=[scimg('000263030348-xg0vat')],sources=src('tour21','sc','formmap','news16'),
 notes="Not on the 2026 map. Unconfirmed whether it survives.")
json.dump(A,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'artworks_src.json'),'w'),indent=1,ensure_ascii=False)
print(len(A))
