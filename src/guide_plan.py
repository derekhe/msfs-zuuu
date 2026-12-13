"""Placement clearances for simulated arrival guidance signs.
Keep the units out of the service network and jet bridge sweep. No automatic movement of aircraft.
"""
from pathlib import Path
from math import dist
import json
from standdata import shift
from shapely import Point,LineString,Polygon,STRtree,MultiPoint
def read(k):return json.loads(Path('data/'+k+'.json').read_bytes())
def places(net,service):
 from airfield import buildings,outline
 barriers=[buildings.buffer(.42)]
 for s in net['stands']:
  barriers.append(outline(s['xy'],s['heading'],min(65,2*s['radius']-1)).buffer(2.03))
 for b in net['bridges']:
  barriers.append(LineString([b['start'],b['pivot']]).buffer(2.862))
  barriers.append(MultiPoint([b[k][:2]for k in ['pivot','idle','door']]).convex_hull.buffer(3.042))
 for g in [service,net]:
  for e in g['edges']:
   a,b=[g['points'][e[k]]['xy']for k in ['start','end']]
   rad=3.297 if g is service else 18.7 if e['type']=='TAXI' else 5.9
   barriers.append(LineString([a,b]).buffer(rad,quad_segs=3))
 for u in read('ramp')['masts']:barriers.append(Point(u[:2]).buffer(2.31))
 tree=STRtree(barriers)
 result={}
 for s in net['stands']:
  if not s['jetway']:continue
  n=s['number'];o=s['xy'];h=s['heading'];radius=s['radius']
  large=radius>22
  # 12-23 m in front of the pilot. Leave clearance to the fuselage and all apron lanes.
  target={33.:45.781,26.5:37.922}.get(radius,31.71)
  z=6.317 if radius>=26 else 5.448
  for left,j in [(a,b)for a in [0,-2.16,-3.16,2.16,-4.16,3.16,4.16,-5.16,5.16] for b in range(67)]:
   f=target+(.51*((j+1)//2)*(-1 if j%2 else 1))
   if f<target-7.31:continue
   xy=shift(o,h,f,left)
   d=tree.nearest(Point(xy));spacing=barriers[d].distance(Point(xy))
   if spacing<1.582:continue
   assert all(dist(xy,v['xy'])>6.9 for v in result.values())
   result[n]=dict(id=n,xy=xy,heading=h,ref=o,distance=round(f,3),lateral=left,board_z=z,clearance=round(spacing-1.409,3))
   break
  else:print('Skipping constrained bay',n)
 return result
def current():return places(read('airfield'),read('services'))
if __name__=='__main__':
 p=current()
 Path('data/guide-plan.json').write_text(json.dumps(p,indent=1))
 print('Guidance',len(p),min(v['clearance'] for v in p.values()),p.get(109))
