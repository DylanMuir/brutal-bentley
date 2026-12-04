"""Fit an affine transform from tour-map PDF pixels to lon/lat.

Usage: python scripts/tourmap_georef.py BBOX_HTML

BBOX_HTML is the word-position output of poppler's pdftotext for the Curtin
sculptures-and-murals tour map PDF (URL in artworks_data.py), e.g.
    pdftotext -bbox curtin-soundcloud-tour-sculptures-murals-2026.pdf bbox.html
Building-number labels on the map are matched to OSM footprints in
footprints-osm.geojson. Writes scripts/tourmap_affine.json (read by
artworks_build.py).
"""
import json,re,math,os,sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
if len(sys.argv)<2: sys.exit(__doc__)
txt=open(sys.argv[1]).read()
labels={}
for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]+)</word>',txt):
  x0,y0,x1,y1,w=m.groups(); x0,y0,x1,y1=map(float,(x0,y0,x1,y1))
  if x0<470 and re.fullmatch(r'\d{3}[A-G]?',w) and y0>120 and y1<1000: labels.setdefault(w,[]).append(((x0+x1)/2,(y0+y1)/2))
g=json.load(open(os.path.join(ROOT,'footprints-osm.geojson')))
def cen(geom):
  cs=geom['coordinates']
  ring=cs[0] if geom['type']=='Polygon' else cs[0][0]
  A=cx=cy=0
  for (x0,y0),(x1,y1) in zip(ring,ring[1:]):
    c=x0*y1-x1*y0; A+=c; cx+=(x0+x1)*c; cy+=(y0+y1)*c
  return cx/(3*A), cy/(3*A), abs(A)
by={}
for f in g['features']:
  n=f['properties']['curtin_number']
  if n: by.setdefault(n,[]).append(cen(f['geometry']))
P=[];G=[];names=[]
for k,v in labels.items():
  if len(v)!=1 or k not in by: continue
  # area-weighted centroid
  t=sum(a for _,_,a in by[k]); lon=sum(x*a for x,_,a in by[k])/t; lat=sum(y*a for _,y,a in by[k])/t
  P.append(v[0]);G.append((lon,lat));names.append(k)
P=np.array(P);G=np.array(G)
lat0=G[:,1].mean(); kx=111320*math.cos(math.radians(lat0)); ky=110540
for it in range(3):
  X=np.c_[P,np.ones(len(P))]
  co,*_=np.linalg.lstsq(X,G,rcond=None)
  r=X@co-G; err=np.hypot(r[:,0]*kx,r[:,1]*ky)
  print(it,len(P),'median m',round(float(np.median(err)),1),'max',round(float(err.max()),1))
  keep=err<max(3*np.median(err),15)
  P,G=P[keep],G[keep]; names=[n for n,k in zip(names,keep) if k]
json.dump(co.tolist(),open(os.path.join(HERE,'tourmap_affine.json'),'w'))
print(names)
