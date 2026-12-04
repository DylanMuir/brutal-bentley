"""Match OpenStreetMap building footprints to the Curtin building list.

Usage: python scripts/osm_footprints.py [INPUT.osm] [OUTPUT.geojson]

INPUT.osm is an OSM XML extract of the campus. If omitted, it is downloaded
from the OSM API (bbox below). OUTPUT defaults to footprints-osm.geojson at the
repo root. Reads buildings.json from the repo root.
"""
import json,re,collections,sys,os,urllib.request,urllib.error,http.client,time
import xml.etree.ElementTree as ET
from shapely.geometry import Polygon, LineString, mapping
from shapely.ops import polygonize, unary_union
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
BBOX='115.874,-32.016,115.905,-31.993'
SRC=sys.argv[1] if len(sys.argv)>1 else None
OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(ROOT,'footprints-osm.geojson')
def load_osm(src):
    """Return nodes {id:(lon,lat)}, ways {id:(node_ids,tags,timestamp)}, rels {id:(members,tags)}."""
    roots=[ET.parse(src).getroot()] if src else fetch([float(v) for v in BBOX.split(',')])
    tags=lambda e:{t.get('k'):t.get('v') for t in e.findall('tag')}
    nodes,ways,rels={},{},{}
    for root in roots:
        nodes.update({n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in root.iter('node')})
        ways.update({w.get('id'):([nd.get('ref') for nd in w.findall('nd')],tags(w),w.get('timestamp')) for w in root.iter('way')})
        rels.update({r.get('id'):([(m.get('type'),m.get('ref'),m.get('role')) for m in r.findall('member')],tags(r)) for r in root.iter('relation')})
    return nodes,ways,rels
def fetch(b):
    """Download the bbox from the OSM API, splitting it into quarters while it exceeds the node limit."""
    url='https://api.openstreetmap.org/api/0.6/map?bbox='+','.join(f'{v:.6f}' for v in b)
    for attempt in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'bentley-buildings-footprints'})
            return [ET.fromstring(urllib.request.urlopen(req,timeout=120).read())]
        except urllib.error.HTTPError as e:
            if e.code!=400: raise
            break  # too many nodes: split below
        except (http.client.IncompleteRead,urllib.error.URLError,TimeoutError):
            if attempt==2: raise
            time.sleep(5)
    x0,y0,x1,y1=b; xm,ym=(x0+x1)/2,(y0+y1)/2
    return [r for q in ([x0,y0,xm,ym],[xm,y0,x1,ym],[x0,ym,xm,y1],[xm,ym,x1,y1]) for r in fetch(q)]
nodes,ways,rels=load_osm(SRC)
AREAIDS={'5929280':'Bentley campus','504517006':'Bentley campus','504517005':'Bentley campus','197177301':'Bentley campus','197177300':'Bentley campus','504517008':'Technology Park','551529010':'Technology Park'}
areas={k:Polygon([nodes[n] for n in ways[k][0]]) for k in AREAIDS}
def relpoly(members):
    outer=[LineString([nodes[n] for n in ways[r][0]]) for t,r,role in members if t=='way' and r in ways and role in('outer','')]
    inner=[LineString([nodes[n] for n in ways[r][0]]) for t,r,role in members if t=='way' and r in ways and role=='inner']
    o=unary_union(list(polygonize(outer)));
    if inner: o=o.difference(unary_union(list(polygonize(inner))))
    return o
items=[]
for wid,(nds,t,ts) in ways.items():
    if len(nds)<4 or nds[0]!=nds[-1]: continue
    if 'building' in t or (t.get('amenity')=='shelter' and t.get('addr:housenumber')):
        items.append(('way',wid,t,ts,Polygon([nodes[n] for n in nds])))
for rid,(mem,t) in rels.items():
    if 'building' in t and t.get('type')=='multipolygon':
        p=relpoly(mem)
        if not p.is_empty: items.append(('relation',rid,t,None,p))
L=json.load(open(os.path.join(ROOT,'buildings.json')));L=L['buildings'] if isinstance(L,dict) else L
listed={str(e['number']).upper():e['name'] for e in L}
NUM=re.compile(r'^(?:B\.|Building\s+)?(S?\d{3}[A-Z]?\d?|S\d{2})\b',re.I)
def num_from(s):
    if not s: return None
    m=NUM.match(s.strip()); return m.group(1).upper() if m else None
# Manual matches from Curtin Perth Campus Map v26.1 PDF: map labels were georeferenced
# with an affine fit to 82 already-matched buildings (median error 7 m), then the
# footprint under each label was taken. Confidence: high/medium/low.
MANUAL={'way/1088787245':('601','high'),'way/1088787239':('602','medium'),'way/1088787244':('603','high'),
 'way/1088787242':('604','low'),'way/1088787243':('605','high'),'way/1088787237':('610','high'),
 'way/1088787238':('611','high'),'way/1088787241':('614','high'),'way/1088787246':('616','high'),
 'way/1088787240':('619','high'),'way/357088316':('620','high'),'way/586905880':('217','high'),
 'way/612824184':('125A','medium')}
feats=[];conf=[]
for kind,wid,t,ts,p in items:
    c=p.representative_point()
    where=[k for k,a in areas.items() if a.contains(c)]
    if not where: continue
    techpark = AREAIDS[where[0]]=='Technology Park'
    cands=[]
    for key in ['ref','name','addr:housename','addr:housenumber']:
        if key=='addr:housenumber' and techpark and not re.match(r'^6\d\d',t.get(key,'')): continue
        n=num_from(t.get(key));
        if n: cands.append((key,n))
    num=cands[0][1] if cands else None
    if len({n for _,n in cands})>1: conf.append((wid,cands))
    # match to list: exact, else parent number (e.g. 119A -> 119)
    lm=None;how=None
    if num:
        if num in listed: lm,how=num,'exact'
        else:
            base=re.match(r'S?\d+',num).group(0)
            if base in listed: lm,how=base,'parent'
    conf_level='high' if lm else None
    if kind+'/'+wid in MANUAL:
        num,conf_level=MANUAL[kind+'/'+wid]; lm,how=num,'campus-map-v26'
        cands=[('campus-map-v26',num)]+cands
    feats.append({'type':'Feature','geometry':mapping(p),'properties':{
        'osm_id':kind+'/'+wid,'osm_url':'https://www.openstreetmap.org/'+kind+'/'+wid,
        'osm_name':t.get('name'),'osm_building':t.get('building'),'osm_levels':t.get('building:levels'),
        'curtin_number':num,'number_source_tag':cands[0][0] if cands else None,
        'list_number':lm,'list_match':how,'match_confidence':conf_level,'list_name':listed.get(lm) if lm else None,
        'area':AREAIDS[where[0]],'osm_last_edit':ts}})
fc={'type':'FeatureCollection',
 'attribution':'Building footprints © OpenStreetMap contributors, available under the Open Database License (ODbL) 1.0: https://www.openstreetmap.org/copyright',
 'license':'ODbL-1.0','source':'OpenStreetMap API 0.6 /map, bbox 115.874,-32.016,115.905,-31.993, fetched 2026-12-01; filtered to buildings whose interior point lies in OSM way 5929280 (Curtin University Bentley Campus) or the residence areas (ways 504517005, 504517006, 197177300, 197177301) or Technology Park ways 504517008 and 551529010',
 'features':feats}
json.dump(fc,open(OUT,'w'),indent=1)
matched=collections.defaultdict(list)
for f in feats:
    if f['properties']['list_number']: matched[f['properties']['list_number']].append(f['properties']['curtin_number'])
print('features',len(feats),'with number',sum(1 for f in feats if f['properties']['curtin_number']))
print('list matched',len(matched),'of',len(listed))
print('exact',sum(1 for k,v in matched.items() if k in v))
print('MISSING:',[(k,listed[k]) for k in listed if k not in matched])
print('conflicts:',conf)
print('numbered but not in list:',sorted({f['properties']['curtin_number'] for f in feats if f['properties']['curtin_number'] and not f['properties']['list_number']}))
