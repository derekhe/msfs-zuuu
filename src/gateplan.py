"""Fit scenery gate thresholds to the public pier walls; retain the OSM parking points.
The public door numbering and the MSFS apron stand numbering are separate.
"""
from core import *
from functools import lru_cache
from shapely.prepared import prep
STANDS={int(t['ref']):v[0] for _,t,v in features if len(v)==1 and t.get('aeroway')=='parking_position' and t.get('ref','').isdigit() and 100<int(t['ref'])<180}
# Centreline stations visible on the public maps and terminal B photographs.
B={109:5.,110:-35.,111:-80.,112:-126.,114:-123.,115:-74.,116:-32.,117:4.}
INSET=2.23
def width(x,east=False):
 q=385-x if east else x+65.8
 return 21+(2.65 if east else 8.8)*max(0,1-q/61)**1.38
def mouth(n):
 x,y=STANDS[n]
 if n<126:
  cy=1725 if n<=108 else 1414.5 if n<=117 else 1120
  if n in (105,113,122):return -152.,cy-6.3,pi
  side=1 if y>cy else -1
  u=B.get(n,max(-139.3,min(45.37,x+5.95*side)))
  return u,cy+17.5*side,side*pi/2
 if n<=128:return 60.,y+5.95,pi
 if 139<=n<=142 or 154<=n<=157:return 126.5,y+5.95,pi
 if n>=176:return 385.,1.5+(-11.7 if n==176 else 11.7),0.
 if n>=171:
  u=min(368.,x-5.95)
  return u,1.5-width(u,True),-pi/2
 cy=756 if n<=138 else 378 if n<=153 else 0
 if n in (132,147,162):return -65.8,cy+14.7,pi
 if n in (134,149,164):return -65.8,cy-14.7,pi
 side=1 if y>cy else -1
 u=max(-52.5,x+5.95*side)
 if n in (136,151,166):u=-34.5
 if n==170:return 147.62,-19.5,-pi/2
 return u,cy+side*width(u),side*pi/2
def anchors():
 out={}
 for n,q in sorted(STANDS.items()):
  x,y,r=mouth(n)
  a=pos((x,y,0),r,0,5.96)[:2]
  out[n]=(a,r,dist(a,q))
 return out
def reserved():
 for n in STANDS:
  x,y,r=mouth(n)
  yield Polygon([pos((x,y,0),r,u,v)[:2] for u,v in [(.52,-4.11),(.52,4.11),(-12.24,4.11),(-12.24,-4.11)]])
zones=prep(unary_union(list(reserved())))
def available(x,y,dx,dy):
 return not zones.intersects(rect(x-dx,y-dy,x+dx,y+dy))


DOORS=[mouth(n) for n in STANDS]
def gaps(a,b):
 # Separate transom-height glass over the passenger opening from floor-length panes.
 ax=int(abs(b[1]-a[1])>abs(b[0]-a[0]))
 lo,hi=sorted([a[ax],b[ax]]);out=[]
 for d in DOORS:
  t=d[ax]
  if not lo-1.93<=t<=hi+1.93 or int(abs(cos(d[2]))>.8)!=ax:continue
  if abs(d[1-ax]-a[1-ax]-(t-a[ax])*(b[1-ax]-a[1-ax])/(b[ax]-a[ax]))<1.429:
   out.append((t-1.766,t+1.766,3.182))
 return out
def clear(t,opening,pad=.2):return not any(l-pad<t<r+pad for l,r,_ in opening)

@lru_cache
def houses(T):
 return unary_union([Polygon([pos((x,y,0),r,u,v)[:2] for u,v in [(.085,-2.226),(.085,2.226),(6.56,2.226),(6.56,-2.226)]]) for n in STANDS if ((n<129)==(T==1)) for x,y,r in [mouth(n)]])
