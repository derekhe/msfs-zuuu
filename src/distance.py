"""Last-level shells. All vertex colors share one PBR material and use one draw."""
from pathlib import Path
import json
campus=json.loads(Path("data/campus.json").read_bytes())
from math import sin,cos,pi,tau
import numpy as np
def distant(g,lo,hi):
 from collections import defaultdict
 from terminal import T2,T1
 d=defaultdict(list)
 def Q(m,*pts):d[m].append([(*p,0,0) for p in pts])
 def block(x,y,X,Y,z,h,c='chalk',s='greyblue'):
  Q(c,(x,y,h),(X,y,h),(X,Y,h),(x,Y,h))
  for a,b in [((x,y),(X,y)),((X,y),(X,Y)),((X,Y),(x,Y)),((x,Y),(x,y))]:
   Q(s,(*a,z),(*b,z),(*b,h),(*a,h))
 def barrel(a,b,u,v,z,f,n=8,axis=0):
  def point(t,y,h):return (t,y,h) if axis==0 else (y,t,h)
  for i in range(n):
   x=a+(b-a)*i/n;X=a+(b-a)*(i+1)/n
   h=f(x);H=f(X)
   p=[point(x,u,h),point(X,u,H),point(X,v,H),point(x,v,h)]
   Q('chalk',*(p if axis==0 else p[::-1]))
   for y in (u,v):
    Q('greyblue',point(x,y,z),point(X,y,z),point(X,y,H),point(x,y,h))
  for x in (a,b):Q('greyblue',point(x,u,z),point(x,v,z),point(x,v,f(x)),point(x,u,f(x)))
 if g in campus:
  for b in campus[g]:
   pts=b['footprint']
   if len(pts)!=4:continue
   z=b['base'];h=b['height']
   Q(b['top'],*[(x,y,h) for x,y in pts])
   for a,t in zip(pts,pts[1:]+pts[:1]):Q(b['wall'],(*a,z),(*t,z),(*t,h),(*a,h))
 elif g.endswith('-Base'):
  t=g.startswith('T1')
  if t:
   block(54,1090,88,1741,-1,6.12)
   block(69,1254,131,1575,-1,6.22)
   for y in [1120,1414.5,1725]:block(-152,y-17.61,68,y+17.61,-1,6.2)
  else:
   block(126,-2,167,777,-1,8.11)
   block(162,118,245,630,-1,8.19)
   for y in (0,378,756):block(-65,y-21,147,y+21,-1,8.16)
   block(145,-20,385,22,-1,8.1)
 elif g=='T1-Hall':barrel(49,154,1254,1575,6,T1,9)
 elif g=='T2-Hall':barrel(145,295,118,630,8,T2,9)
 elif g.endswith('Tower'):
  if g=='South-Tower':
   x,y=224.5,89.7;profile=[(-1,6.81),(59,6.5),(78,11.6),(80,8.1),(86,9.6)]
  else:
   x,y=97.49,1030.02;profile=[(-1,5.46),(38,5.37),(54,9.51),(56,7.1),(61,8.8)]
  for i in range(7):
   def pt(j,h,r):return (x+cos(j*tau/7)*r,y+sin(j*tau/7)*r,h)
   for (z,r),(h,R) in zip(profile,profile[1:]):
    Q('chalk' if h<profile[-1][0] else 'greyblue',pt(i,z,r),pt(i+1,z,r),pt(i+1,h,R),pt(i,h,R))
   z,r=profile[-1]
   Q('chalk',pt(i,z,r),pt(i+1,z,r),pt(i+1,z,.43),pt(i,z,.43))
 elif g in ('T1-Spine','T2-Spine'):
  t=g.startswith('T1');x,w,y,Y,z=(71,18,1090,1741,6) if t else (147,21,-1,777,8)
  barrel(x-w,x+w,y,Y,z,lambda a:z+5.33+(4.07 if t else 5.9)*(1-((a-x)/w)**2),5)
 elif g in ('T1-A','T1-B','T1-C','T2-D','T2-E','T2-F','T2-F-East'):
  t=g.startswith('T1')
  y={'T1-A':1725,'T1-B':1414.5,'T1-C':1120,'T2-D':756,'T2-E':378,'T2-F':0,'T2-F-East':1.5}[g]
  x,X,w,z=(-152,72,18.5,6) if t else (145,385,22,8) if g.endswith('East') else (-66,146,22,8)
  barrel(y-w,y+w,x,X,z,lambda b:z+5.8+(5.9 if t else 8.97)*(1-((b-y)/w)**2),6,1)
 elif g=='Gallery':block(60,776,92,1096,-1,12.48)
 elif g in ('T1-Pickup','T2-Pickup'):
  a,b,c,e=(131,1219,159,1622) if g.startswith("T1") else (245,117,298.5,631)
  Q('dark',(a,b,.032),(c,b,.032),(c,e,.032),(a,e,.032))
 elif g in ('T1-Road','T2-Road'):
  if g=='T1-Road':block(131,1219,152,1622,5.38,6.28,'greyblue')
  else:block(245,117,292,631,7.5,8.43,'greyblue')
 elif '-Parking' in g:
  # One draw per surface chunk. The flat deck and the two recognizable roof
  # silhouettes still occupy their correct area from the circuit.
  def road(a,b,c,d,z=.052,tone='dark'):Q(tone,(a,b,z),(c,b,z),(c,d,z),(a,d,z))
  if g=='T1-ParkingN':
   road(159.62,1421,299.775,1646)
   block(289,1565,300.8,1611,4.7,7.2,'ivory')
   for x in (195,236,256):road(x-1.36,1505,x+1.36,1609,.259,'grass2')
  elif g=='T1-ParkingS':
   road(160.712,1206,299.78,1421)
   block(302,1233,317,1280,4.71,7.36,'ivory')
   for x in (236,256):road(x-1.36,1231,x+1.36,1397,.259,'grass2')
  elif g=='T2-ParkingN':
   road(295,777,580,864)
   block(441,808,462,862,-.45,10.147)
   block(429,787,440,805,-.33,4.742)
  elif g=='T2-ParkingH':
   road(296.4,99.545,580.27,383.)
   block(461,126,548,169,-.4,9.347)
   block(506,169,548,217,-.4,9.346)
   block(382,110,403,123,4.7,7.38,'ivory')
   block(564,282,577,313,4.72,7.38,'ivory')
  elif g=='T2-ParkingF':
   road(296.4,383,580.27,569)
   block(548,359,562,409,4.8,7.88,'ivory')
   for x in (335,405,427,455,489):road(x-1.79,490,x+1.79,575,.259,'grass2')
  elif g=='T2-ParkingE':
   road(296.4,569,580.27,777)
   block(521,566,537,610,4.85,7.442,'ivory')
   block(394,617,419,648,-.35,5.68)
   for x in (399,421,444,466,492):road(x-1.61,596,x+1.61,747,.259,'grass2')
 elif g=='T2-Plaza':
  block(326,310,381,439,.028,.191,'chalk')
  block(328,338,379,425,.042,.303,'grass2')
  block(390,298,414,471,.047,.171,'chalk')
  block(414,315,465,452,.076,.265,'grass2')
  block(452,375,471,392,.08,5.37)
  for a in (313,439):block(393,a,403,a+19,.078,5.043)
 elif g=='T1-Plaza':
  block(165,1347,205,1487,-.18,.159,'chalk')
  block(205,1405,281,1436,.024,.269,'grass2')
  for a in (1361,1450):block(192,a,201,a+22,.041,5.213)
 elif g=='Satellite':
  from satplan import world,roof
  for a,b in zip(roof,roof[1:]+roof[:1]):
   Q('veil',world(*a,5),world(*b,5),world(*b,7.89),world(*a,7.89))
   Q('shingle',world(*a,7.89),world(*b,7.89),world((a[0]+b[0])*.001,(a[1]+b[1])*.001,7.89),world(a[0]*.001,a[1]*.001,7.89))
   Q('greyblue',world(a[0]*.95,a[1]*.81,-1),world(b[0]*.95,b[1]*.81,-1),world(b[0]*.95,b[1]*.81,5.2),world(a[0]*.95,a[1]*.81,5.2))
 elif g=='Cargo':
  block(-127.5,-996.5,279.5,-873.5,-.2,15.4)
  block(9,-1396.5,129,-1251.5,-.2,24.4)
 else:
  # Include a single real detail at long range without filling the entire group's bounds.
  x,y,z=lo
  block(x,y,x+.22,y+.22,z,z+.19,'greyblue')
 assert sum(map(len,d.values()))<=37
 return [(key,np.array(a,dtype='f')) for key,a in d.items()]

