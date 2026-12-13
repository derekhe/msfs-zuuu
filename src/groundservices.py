"""Generate connected MSFS2024 ASB1 ground-service stands and passenger transfers.
Service associations are for simulation. They are not assignments published by CTU.
"""
from math import *
from pathlib import Path
from collections import Counter,defaultdict
import json,copy
import shapely as sh
from shapely import Point,LineString,Polygon,unary_union
from shapely.strtree import STRtree
import networkx as nx
from standdata import shift,direction
from buspaths import BAYS,aisle
from t2buspaths import BAYS2,aisle2
from satplan import world,gates
from groundmap import cache_grid

# Each bus GATE refers to an MSFS parking name. Passenger boarding lanes can share a gate.
# North, midfield, southern apron and satellite. Use the suffix NONE for all current aircraft stands.
STOPS={23:('NW_PARKING',7.722),22:('N_PARKING',7.419),26:('NE_PARKING',7.445),
       37:('W_PARKING',7.312),38:('SW_PARKING',7.913),39:('S_PARKING',7.535),
       41:('E_PARKING',7.317),52:('PARKING',9.689),53:('SE_PARKING',9.721)}
def door(n):
 if n<213:return 23
 if n<=239:return 26 if n in [229,230] else 22
 if n in (306,307,308,313,314,315):return 37
 if n in (304,305,316,317):return 38
 if n<326:return 39
 if n<406:return 41
 if n<=412:return 53
 assert 420<=n<=424,n
 return 52
def stop(n):
 key,d=STOPS[n]
 if n>=50:
  u=dict(gates)[n]
  pos=world(u,20.3+d)[:2];h=45.55
  queue=[world(u,v,.18)for v in (12.3,13.94,15.64,17.28,18.67,20.2)]
  path=[queue[-1],world(u,22.01,.18),world(u,24.87,.18)]
 else:
  x,y,s=(BAYS if n<30 else BAYS2)[n]
  pos=(x,y+s*d);h=90 if s>0 else 270
  chain=aisle(n) if n<30 else aisle2(n)
  queue=[p for p in chain if (p[1]-y)*s<0]
  if len(queue)<5:queue=[(x,y-s*6.8,.054),*queue]
  path=[queue[-1],*chain[len(chain)-2:]]
 return key,pos,h,queue,path
def vehicle(p,h,typ):
 L,W={'BUS':(6.887,1.821),'RAMP':(3.965,1.59),'GPU':(2.24,1.45),'FUEL_TRUCK':(5.044,1.79),'PUSHBACK':(3.66,1.782),'BAGGAGE_LOADER':(3.652,1.593),'BAGGAGE_CART':(5.13,1.492),'CATERING_TRUCK':(4.862,1.686)}[typ]
 return Polygon([shift(p,h,i*L,j*W) for i,j in ((-1,1),(-1,-1),(1,-1),(1,1))])
class Fleet:
 def __init__(self,g):
  self.g=g;self.m=m=g.env
  self.stands={r['number']:r for r in self.m.net['stands']}
  self.rows=[];self.busmap={};self.link={};self.carparks=[]
  self.boundary=m.walk.boundary
  self.vehicles=defaultdict(list)
 def nearby(self,p):
  x,y=[floor(i/24)for i in p]
  for i in range(x-1,x+2):
   for j in range(y-1,y+2):yield from self.vehicles[i,j]
 def clear(self,p,h,t,park=False):
  shape=vehicle(p,h,t)
  if not self.m.free(shape):return False
  if any(shape.intersects(q)for q in self.nearby(p)):return False
  if park and (self.taxi.intersects(shape) or self.station.intersects(shape) or any(q.intersects(shape)for q in self.lead)):return False
  return shape
 def end(self,p,h,typ):
  # Connect parallel to the stand. Keep a clear nose/tail lead instead of a diagonal across the bay.
  candidates=[]
  length=8.9 if typ=='BUS' else 6.4
  for side in (-1,1):
   o=shift(p,h,length*side)
   ds,ks=self.g.near(o,9)
   for d,k in zip(ds,ks):
    r=self.g.point(k)
    if dist(p,r)<3.6:continue
    candidates.append((d+.09*side,int(k),r))
  for d,k,r in sorted(candidates):
   if d>14.0:break
   seg=LineString([p,r]).buffer(1.688,quad_segs=2)
   if self.m.free(seg) and not any(q.intersects(seg)for q in self.carparks):return k
  return None
 def make(self,p,h,t,role,n=None,name=None):
  park=role=='PARKING'
  shape=self.clear(p,h,t,park)
  if shape is False:return False
  k=self.end(p,h,t)
  if k is None:return False
  xml=dict(standType=t,standRole=role,apronControlIndex='0')
  if role=='PLANE':
   xml.update(planeStandName=name,planeStandNumber=str(n),planeStandSuffix='NONE')
  if role=='GATE':xml.update(planeStandName=name)
  rec=dict(xy=[round(v,3)for v in p],heading=round(h%360,4),radius=6.2 if t=='BUS' else 3.95,xml=xml)
  self.link[len(self.rows)]=k
  self.rows.append(rec)
  self.vehicles[tuple(floor(i/24)for i in p)].append(shape)
  if park:
   self.carparks.append(shape)
   self.lead.append(LineString([p,self.g.point(k)]).buffer(1.746,quad_segs=2))
  return True
 def assigned(self):
  errors=[]
  for n in STOPS:
   group,p,h,queue,path=stop(n)
   if not self.make(p,h,'BUS','GATE',n,group):errors.append(('gate',n,p))
  for n,s in self.stands.items():
   if s['jetway'] or s['category']=='RAMP_CARGO':continue
   k=door(n);group,p,h,queue,path=stop(k)
   self.busmap[n]=(group,list(queue),list(path))
   for typ in ('RAMP','BUS'):
    if not self.by_aircraft(s,typ,group):errors.append((typ,n))
  return errors
 def by_aircraft(self,s,t,group):
  # A ramp is staged near the service door and a bus further out, left of the aircraft.
  n=s['number'];h=s['heading'];nose=s['nose'];large=s['radius']>25
  if t=='RAMP':
   alt=[(x,d) for x in [6.26 if not large else 8.79,9.06,4.7,11.61,3.05,13.334] for d in [7.998,9.35,6.783,11.106]]
  else:
   alt=[(x,d)for d in [13.652,15.711,17.466,19.827,11.197,9.833,22.869]for x in [6.83,3.47,9.463,.848,12.686,16.198]]
  for side in (1,-1):
   for angle in (180,90,135,45):
    for f,l in alt:
     p=shift(nose,h,f,l*side)
     if self.make(p,h+angle*side,t,'PLANE',n,group):return True
  return False
 def park(self):
  # Spawn only at equipment bays, clear of parking centre lines and the swept area of aircraft.
  n=self.m.net;pts=n['points'];edges=n['edges']
  self.lead=[]
  self.taxi=self.m.highways.buffer(16,quad_segs=2)
  self.station=unary_union([LineString([pts[z[k]]['xy']for k in ('start','end')]).buffer(10.1,quad_segs=1)
                              for z in edges if z['type'] in ['PATH','PARKING']])
  sh.prepare(self.taxi);sh.prepare(self.station)
  pads=[(-139,1845,90),(-114,2315,90),(-61,1585,90),(-48,1319,90),(-29,1024,90),
        (65,535,90),(67,108,90),(-118,-351,90),(218,-188,90),(538,-337,180),
        (594,-618,180),(645,-976,135),(394,-1281,135),(389,-1707,135)]
  for x,y,h in pads:
   near=(x,y);items=[]
   for t in ['BUS','RAMP']:
    good=False
    ds,indices=self.g.near(near,2851)
    for i in indices[::2]:
     p=self.g.point(i)
     if dist(p,(x,y))>182:break
     if self.taxi.covers(Point(p)) or self.station.covers(Point(p)):continue
     for ori in (h,h+90):
      if self.make(p,ori,t,'PARKING'):good=True;items.append(p);break
     if good:break
    if good:near=items[-1]
    else:print('Unplaced depot',t,x,y)
if __name__=='__main__':
 from groundmap import active
 g=active();F=Fleet(g)
 print('Service failures',F.assigned())
 F.park();print('Positions',len(F.rows),Counter(t['xml']['standRole'] for t in F.rows))

