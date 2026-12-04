import json,re,math
import numpy as np
D='/tmp/claude-0/-home-user/7c3a19b5-4c5f-5570-ba76-8ef3b4d483b0/scratchpad/dl/'
txt=open(D+'bbox.html').read()
labels={}
for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]+)</word>',txt):
  x0,y0,x1,y1,w=m.groups(); x0,y0,x1,y1=map(float,(x0,y0,x1,y1))
  if x0<470 and re.fullmatch(r'\d{3}[A-G]?',w) and y0>120 and y1<1000: labels.setdefault(w,[]).append(((x0+x1)/2,(y0+y1)/2))
g=json.load(open('/mnt/project-files/bentley-buildings/footprints-osm.geojson'))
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
json.dump(co.tolist(),open('affine.json','w'))
print(names)
