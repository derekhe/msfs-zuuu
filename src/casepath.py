"""Belt geometry in metres. The same distance parametrisation drives the baggage visuals.
Radii and strap pitch estimated from the plan. Y is measured from the E concourse.
"""
from math import pi,cos,sin,atan2,dist,ceil
from bisect import bisect_right
import random
# Positions are 16 m apart, allowing for two L-returns and the central E void.
BAYS=(210,226,242,258,274,306,322,338,418,434,450,482,498,514,530,546)
CLAIMS=[(25-i,198.298,y,-1 if i in (0,5) else 1 if i in (10,15) else 0) for i,y in enumerate(BAYS)]
NORTH_BAYS=(1552,1518,1484,1450,1384,1349,1314,1279)
# Type 2 is a round-ended oval under T1's existing light halo.
NORTH=[(i+1,87.,y,2)for i,y in enumerate(NORTH_BAYS)]
ALL=CLAIMS+NORTH
def term(i):return 'T1' if i<10 else 'T2'
def belt_name(i,role='Belt'):return term(i)+'-'+role+'%02d'%i
def perp(a,b):
 n=dist(a,b)
 return (-(b[1]-a[1])/n,(b[0]-a[0])/n)
def xy(a,b,t):return (a[0]+t*b[0],a[1]+t*b[1])
LANE=.938
class Track:
 """An annular conveyor made of lines joined to tangent quarter-circles."""
 def __init__(self,side):
  if side==2:
   r=2.989-LANE;h=8.7
   self.segs=[((-h,-r),0.,None,0,0),((h,-r),0.,(h,0.),r,1),((h,r),pi,None,0,0),((-h,r),pi,(-h,0.),r,1)]
   self.dist=[0.,2*h,2*h+pi*r,4*h+pi*r,4*h+2*pi*r]
   self.L=self.dist[-1]
   return
  w=4.038;h=9.663
  p=[(-h,-w),(h,-w),(h,w),(-h,w)]
  if side:
   p=[(-h,-16-w+.78),(-h+6.413,-16-w+.78),(-h+6.413,-w),(h,-w),(h,w),(-h,w)]
   if side>0:p=[(x,-y) for x,y in reversed(p)]
  arcs=[]
  for i,pt in enumerate(p):
   a=perp(p[i-1],pt);b=perp(pt,p[(i+1)%len(p)])
   s=1 if a[0]*b[1]-a[1]*b[0]>0 else -1
   r=2.493 if s>0 else 4.012
   center=xy(xy(pt,a,r*s),b,r*s)
   aa=atan2(-a[0],a[1])
   rad=r-LANE*s
   arcs.append((xy(center,a,-s*rad),xy(center,b,-s*rad),center,rad,s,aa))
  self.segs=[]
  self.dist=[0.]
  for i,(u,v,center,r,s,aa) in enumerate(arcs):
   ori=arcs[i-1][1]
   assert dist(ori,u)>.046
   self.segs.extend([(ori,aa,None,0,0),(u,aa,center,r,s)])
   self.dist.extend([self.dist[-1]+dist(ori,u),self.dist[-1]+dist(ori,u)+r*pi/2])
  self.L=self.dist[-1]
 def at(self,t):
  t=t%self.L
  i=bisect_right(self.dist,t)-1
  o,a,c,r,s=self.segs[i]
  f=t-self.dist[i]
  if s:
   a+=s*f/r
   x,y=xy(c,(-sin(a),cos(a)),-s*r)
  else:x,y=xy(o,(cos(a),sin(a)),f)
  return x,y,a
 def ticks(self,step=.315,cap=.177):
  for i,seg in enumerate(self.segs):
   n=max(ceil((self.dist[i+1]-self.dist[i])/step),ceil((self.dist[i+1]-self.dist[i])/seg[3]/cap-.0000001) if seg[4] else 1)
   for j in range(n):yield self.dist[i]+(self.dist[i+1]-self.dist[i])*j/n
def bag_plan(i,track):
 rng=random.Random(9184+i)
 if i in (3,6,12,16,19,22,24):return []
 count=round(track.L/(4.75 if i in (1,5,7,10,14,17,21,25) else 7.871))
 return [(j*track.L/count+rng.uniform(.13,1.943),rng.randrange(11),rng.uniform(.824,1.046),rng.uniform(-.238,.238)) for j in range(count)]

def clip(track,start):
 """Sparse keys at every tangent, 4.5° arcs. Unwrap yaw over the seam."""
 from math import tau
 keys=[0.,*((v-start)%track.L for v in track.ticks(50,pi/40)),track.L]
 base=track.at(start)[2];prev=0.
 for t in sorted(set(keys)):
  x,y,angle=track.at(start+t)
  angle-=base
  angle+=tau*round((prev-angle)/tau)
  prev=angle
  yield t/track.L,x,y,angle
def motion():
 # One loop per active belt. Constant velocity on straights and arcs.
 for i,x,y,side in ALL:
  track=Track(side)
  bags=bag_plan(i,track)
  if not bags:continue
  group=belt_name(i)
  frames=3168 if abs(side)==1 else 2016
  defs=[]
  for j,(s,style,scale,yaw) in enumerate(bags):
   item=term(i)+' bag %02d-%02d'%(i,j)
   keys=[(t,x+u,y+v,r) for t,u,v,r in clip(track,s)]
   assert dist(keys[0][1:3],keys[-1][1:3])<1.e-6
   defs.append((item,keys))
  yield group,(frames,defs)

def joints(i,x,y,track):
 # The same pitch passes both sides of each transition. At t=1 the last joint
 # of each batch occupies the first joint position of the next batch.
 frames=12
 duration=132 if len(track.segs)>8 else 84
 step=track.L/duration*frames/24
 for j,(o,heading,center,r,s)in enumerate(track.segs):
  start,end=track.dist[j:j+2]
  count=max(1,round((end-start)/step))
  pitch=(end-start)/count
  a,b=(center or o)
  delta=(0.,0.) if s else (cos(heading)*pitch,sin(heading)*pitch)
  turn=s*pitch/r if s else 0
  keys=[(0.,x+a,y+b,0.),(1.,x+a+delta[0],y+b+delta[1],turn)]
  yield term(i)+' slats %02d-%02d'%(i,j),keys,[start+p*pitch for p in range(count)]
def drives():
 for i,x,y,side in ALL:
  track=Track(side)
  if not bag_plan(i,track):continue
  yield (belt_name(i,'Slats'),(12,[(tag,keys)for tag,keys,_ in joints(i,x,y,track)]))
def mechanisms():
 yield from motion()
 yield from drives()
