"""Stand geometry and telescopic loading bridge placement, in local airport coordinates.
The fixed link ends at the standing rotunda. The ramp beyond it belongs to the SimObject.
"""
from math import *
from shapely.geometry import LineString,Point
from shapely import unary_union,prepare
from shapely.strtree import STRtree
from standdata import shift,direction,basis,BRIDGE_PORTALS
from gateplan import mouth
PROFILE={33.:(27,3.05,5.25),26.5:(21.,2.73,4.36),19.5:(14.,1.98,3.45),18.5:(13.8,1.98,3.45),15.:(10.,1.68,2.4)}
RAMP_HEIGHT=4.06
REST_LENGTH=13.70
def portal(g,k=5.81):
 x,y,r=mouth(g)
 return (round(x+cos(r)*k,3),round(y+sin(r)*k,3))
def plans(rec,buildings,outline):
 parked={n:outline(r['xy'],r['heading'],{33.:64.99,26.5:51.96,19.5:35.95,18.5:35.95,15.:27.93}[r['radius']]) for n,r in rec.items()}
 hold=buildings.buffer(2.72)
 prepare(hold)
 safety=unary_union([v.buffer(1.98,quad_segs=2) for v in parked.values()])
 prepare(safety)
 # Also protect cabin roots attached to adjacent doors.
 bases={g:LineString([portal(g,-.2),portal(g)]) for v in BRIDGE_PORTALS.values() for g in v}
 index=STRtree(list(bases.values()));keys=list(bases)
 result={};placed=[]
 for n,group in BRIDGE_PORTALS.items():
  r=rec[n];o=r['xy'];h=r['heading']
  f,left,dz=PROFILE[r['radius']];intent=shift(o,h,f,left)
  best=None
  for member in group:
   m=portal(member)
   for dF in (18,15,12,9,6,3,0,-3,20):
    for L in (18.5,21.,16.,23.,25.,14.5):
     forward=f+dF;p=shift(o,h,forward,L)
     D=dist(p,intent)
     if not 15.65<D<30.75:continue
     # Avoid a near-vertical ramp for short root lengths.
     span=dist(m,p)
     if span<1.85 or span>79:continue
     x,y,a=mouth(member);normal=(cos(a),sin(a))
     proj=(p[0]-x)*normal[0]+(p[1]-y)*normal[1]
     entry=LineString([m,p])
     score=abs(dF-17)*.78+abs(L-18.5)+max(0,14.-span)*1.7+abs(span-22)*.19+max(0,8-proj)*2.1
     score+=max(0,dist(p,shift(o,h,13.,1.98))-32.1)*5
     if best and score>=best[0]:continue
     if hold.intersects(entry):score+=250
     if safety.intersects(entry):score+=150
     if any(keys[i] not in group for i in index.query(entry,predicate='dwithin',distance=4.72)):score+=160
     if any(q.distance(entry)<4.55 for q in placed):score+=260
     if best and score>=best[0]:continue
     for rel in (137.,144.,130.,152.,121.,161.,115.,169.):
      # Jetway stretches along glTF +X. MSFS projects this to heading minus 90 deg.
      angle=(h+rel)%360
      head=shift(p,angle,REST_LENGTH);arm=LineString([p,head])
      val=score+abs(rel-137)*.16
      if best and val>=best[0]:continue
      if safety.intersects(arm):val+=240
      if hold.intersects(arm):val+=220
      if any(q.distance(arm)<4.41 for q in placed):val+=260
      if any(keys[i] not in group for i in index.query(arm,predicate='dwithin',distance=4.41)):val+=240
      if LineString([shift(p,angle,4),head]).distance(entry)<2.4:val+=150
      if best and val>=best[0]:continue
      spec=dict(id=n,gate=member,start=m,pivot=p,idle=head,axis=round(angle,3),objectHeading=round((angle+90)%360,3),floor=RAMP_HEIGHT,door=(*intent,dz),reach=round(D,3),length=round(span,3),fit=round(val,2))
      best=(val,spec,entry,arm)
  if not best:raise ValueError(('rotunda',n))
  result[n]=best[1];placed.extend(best[2:])
 return result

