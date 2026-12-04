"""Build artworks.json and artworks.csv at the repo root.

Run artworks_data.py first (it writes scripts/artworks_src.json), then
    python scripts/artworks_build.py
Uses scripts/tourmap_affine.json (from tourmap_georef.py), footprints-osm.geojson
and scripts/artworks_extra.json.
"""
import json, math, csv, os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
co=np.array(json.load(open(os.path.join(HERE,'tourmap_affine.json'))))
def px2ll(x,y):
    lon,lat=np.array([x,y,1.0])@co; return round(float(lat),6), round(float(lon),6)
g=json.load(open(os.path.join(ROOT,'footprints-osm.geojson')))
kx=111320*math.cos(math.radians(-32.005)); ky=110540
def segd(p,a,b):
    ax,ay=(a[0]-p[0])*kx,(a[1]-p[1])*ky; bx,by=(b[0]-p[0])*kx,(b[1]-p[1])*ky
    dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
    t=0 if L==0 else max(0,min(1,-(ax*dx+ay*dy)/L)); return math.hypot(ax+t*dx,ay+t*dy)
def inside(p,ring):
    c=False
    for (x0,y0),(x1,y1) in zip(ring,ring[1:]):
        if (y0>p[1])!=(y1>p[1]) and p[0]<(x1-x0)*(p[1]-y0)/(y1-y0)+x0: c=not c
    return c
def nearest(lat,lon):
    p=(lon,lat); best=(1e9,None)
    for f in g['features']:
        n=f['properties'].get('list_number')
        if not n: continue
        geom=f['geometry']; rings=[geom['coordinates'][0]] if geom['type']=='Polygon' else [pg[0] for pg in geom['coordinates']]
        for r in rings:
            d=0 if inside(p,r) else min(segd(p,a,b) for a,b in zip(r,r[1:]))
            if d<best[0]: best=(d,n)
    return best[1], round(best[0])
A=json.load(open(os.path.join(HERE,'artworks_src.json')))  # written by artworks_data.py
for a in A:
    x,y=a.pop('_px')
    lat,lon=px2ll(x,y); a['lat'],a['lon']=lat,lon
    nb,d=nearest(lat,lon); a['osm_nearest_building']=nb; a['osm_nearest_distance_m']=d
    a['coordinate_method']=("Approximate: marker position on the "+a.pop('_mapsrc')+" Curtin tour map, georeferenced with an affine fit of 49 building labels to OpenStreetMap footprints (median error about 15 m). Treat as within roughly 20-30 m.")
out={"generated":"2026-12-01","campus":"Curtin University, Bentley (Perth) campus",
 "field_notes":{
  "tour_number_2026":"Stop number on Curtin's 2026 audio tour map (PDF, June 2026). null = not on the 2026 map.",
  "tour_number_2021":"Stop number on the earlier (Dec 2021) version of the same map.",
  "status":"current = on the 2026 tour map; removed_from_tour = on the 2021 map and SoundCloud playlist but dropped from the 2026 map (whether the work still exists is unconfirmed).",
  "nearest_building":"Building number the work is on or beside, read from the tour map and Curtin text; matches buildings.json numbers.",
  "osm_nearest_building":"Computed check: nearest OSM footprint to the estimated coordinates.",
  "sources[].primary":"true = Curtin University / Curtin Properties / John Curtin Gallery / the commissioning festival map published by Curtin; false = secondary (blogs, design press).",
  "images[].licence":"Images are linked, not copied. None are known to be openly licensed; check with the owner before reuse.",
  "audio_url":"Track in Curtin's SoundCloud playlist (account talei-howell-price, titled 'Curtin University Bentley Art and Gardens Audio Tour', created 14 June 2017). The goo.gl short links printed on the maps no longer resolve."},
 "artworks":A}
# Manually added entries (e.g. reported by the project owner)
_x=os.path.join(HERE,'artworks_extra.json')
if os.path.exists(_x): A.extend(json.load(open(_x)))
json.dump(out,open(os.path.join(ROOT,'artworks.json'),'w'),indent=1,ensure_ascii=False)
cols=['id','status','tour_number_2026','tour_number_2021','type','title','artist','artist_origin','year','medium','program','collection','nearest_building','location','lat','lon','description','narrator','audio_url','image_urls','source_urls','notes']
with open(os.path.join(ROOT,'artworks.csv'),'w',newline='') as f:
    w=csv.writer(f); w.writerow(cols)
    for a in A:
        r=dict(a); r['image_urls']=' '.join(i['url'] for i in a['images']); r['source_urls']=' '.join(s['url']+(' (primary)' if s['primary'] else ' (secondary)') for s in a['sources'] if s['url'])
        w.writerow([r.get(c) if r.get(c) is not None else '' for c in cols])
for a in A: print(a['id'],a['nearest_building'],a['osm_nearest_building'],a['osm_nearest_distance_m'],a['lat'],a['lon'])
