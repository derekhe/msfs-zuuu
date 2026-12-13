"""Visibility and clear-width tests along public arrival-to-plaza crossings.
Uses the assembled street / terminal meshes, including the pillars of the upper viaduct.
"""
from pathlib import Path
import numpy as np
from shapely import LineString,Polygon,unary_union
import json,pickle
from collections import Counter
def check(g,d):
 results={};issues=[]
 for tag,routes in d['street'].items():
  for j,pts in enumerate(routes):
   L=LineString(pts)
   clearance=L.buffer(.401,cap_style='flat')
   x,y,X,Y=clearance.bounds
   refs=Counter();hits=[]
   for (name,part,mt,k,n),v in g.items():
    if not name.startswith(tag+'-') or k<0 or mt=='walkdeck':continue
    q=np.asarray(v).reshape(-1,n,5)[:,:,:3]
    m=q.min(1);M=q.max(1)
    q=q[(m[:,0]<X)&(M[:,0]>x)&(m[:,1]<Y)&(M[:,1]>y)&(m[:,2]<2.185)&(M[:,2]>.288)]
    if not len(q):continue
    for surface in q:
     p=Polygon(surface[:,:2]).convex_hull
     if p.intersects(clearance):
      hits.append(p);refs[name+' '+part]+=1
   id0=tag+'-'+str(j+1)
   results[id0]=dict(length_m=round(L.length,2),clear_width=.802,obstructions=len(hits))
   if hits:issues.append((id0,dict(refs.most_common(5)),[round(float(i),3)for i in unary_union(hits).bounds]))
 return results,issues
def check_file(key='airport'):
 r,err=check(pickle.load(open('work/'+key+'.pkl','rb')),json.loads(Path('data/plaza.json').read_bytes()))
 print(r,'issues:',err,flush=True)
 if err:raise ValueError('Arrival-to-station obstruction')
 return r
if __name__=='__main__':
 import sys
 check_file(sys.argv[1] if len(sys.argv)>1 else 'airport')

