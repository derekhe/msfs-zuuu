"""Shared public passenger geometry. Approximate coordinates in the model frame.
References: CTU commercial plans Dec 2025 pp. 2/5/6, Feb 19 & 24 Sichuan Online reports.
"""
from core import *
# Terminal 1 rebuilt central entry flanked by two end lobbies. T2 concourses D, E and F.
ENTRY={1:[(3,1299),(2,1414.5),(1,1536)],2:[(13,209),(12,272),(11,378),(10,484),(9,548)]}
ISLANDS=[(177,'UT'),(241,'SR'),(304,'QP'),(452,'NM'),(516,'LK'),(580,'JH')]
LEVEL={1:6.3,2:8.4}
CENTRE={1:1414.5,2:378}
BOUNDS={1:(55,131,1254,1575),2:(145,245,118,630)}
WINGS={1:[1120,1414.5,1725],2:[0,378,756]}
# Parallel carousel groups with a wide central opening. Not a live belt assignment.
from casepath import BAYS,NORTH_BAYS
CLAIM={1:NORTH_BAYS,2:BAYS}
from arrival_doors import OUT,INNER,OUT1
EXITS={1:[y for y,_ in OUT1],2:[y for y,_ in OUT]}
EGRESS={1:[1340,1414.5,1498],2:[y for y,_ in INNER]}
# Belt-claim and public vertical circulation are distinct stairways.
def stairs(T):
 from busplan import UPPER,UPPER2
 return list((UPPER if T==1 else UPPER2).values())+ [(61.5,1379,-pi/2,True) if T==1 and y==1414.5 else (16 if T==1 else 81, y+(11 if T==1 else 13),0.,True) for y in WINGS[T]]+([(115,1381,pi/2,False)] if T==1 else [(230,414,pi/2,False),(230,329,-pi/2,False),(130.14,270.8,pi/2,True)])
def well(T,item):
 x,y,r,_=item;length=LEVEL[T]*1.84
 return Polygon([pos((x,y,0),r,u,v)[:2] for u,v in [(-.13,-2.34),(length+.11,-2.34),(length+.11,2.34),(-.13,2.34)]])
def deck(m,poly,T,z,depth=.34,l=1,base=False):
 # Cut the same openings through structural, finish and foundation layers.
 holes=[well(T,f) for f in stairs(T)]
 poly=poly.difference(unary_union(holes))
 flat(m,poly,z,l)
 if depth:
  for tri in cdt(poly).geoms:
   p=list(tri.exterior.coords)[:3]
   if tri.exterior.is_ccw:p.reverse()
   face('soffit',[(*v,z-depth) for v in p],l=l)
  for f in getattr(poly,'geoms',[poly]):
   for ring in (f.exterior,*f.interiors):
    for a,b in zip(ring.coords, list(ring.coords)[1:]):
     quad('frame',(*a,z-depth),(*b,z-depth),(*b,z),(*a,z),l=l)
def lift(T,item,bus=None):
 x,y,r,rear=item;z=LEVEL[T];length=z*1.84
 def P(u,v,d):return pos((x,y,0),r,u,v,d)
 def B(m,u,v,d,w,b,h,l=0):box(m,P(u,v,d),w,b,h,r,l)
 shuttle=T==2 and x==130.14
 layer(('Remote concourse '+bus) if bus else 'Gate 154 | Satellite downlink' if shuttle else 'Down escalators to claim' if rear else 'Public escalators',0)
 n=round(z/.183);run=length/n
 for side in [-1,1]:
  off=1.09*side
  beam('brushed',P(0,off,z-.42),P(length,off,-.42),2.06,.5,l=1)
  for i in range(n):
   a=(i+.5)*run;h=z*(1-(i+.5)/n)
   B('greyblue',a,off,h-.12,run+.02,1.69,.24)
   quad('tread',*[P(a+run*u,off+v,h+.002) for u,v in [(-.5,-.84),(.5,-.84),(.5,.84),(-.5,.84)]],uv=((0,0),(0,.75),(4,.75),(4,0)),l=0)
   B('yellow',a+.44*run,off,h+.009,.039,1.68,.013)
   if i%2==0:B('steel',a-.16*run,off,h+.005,.03,1.66,.01,l=-1)
  for u in [-.93,.93]:
   v=off+u
   for m,w,d,h in [('alum',.17,-.12,.59),('bal',.074,.56,1.03),('rubber',.16,1.123,.11),('cool',.063,.13,.046)]:
    beam(m,P(0,v,z+d),P(length,v,d),w,h)
    B(m,-.51,v,z+d,1.1,w,h);B(m,length+.52,v,d,1.1,w,h)
   for a,d in [(-1,z),(length+1,0)]:
    B('brushed',a,v,d+.51,.19,.176,1.04);B('mint',a-.12,v,d+.76,.06,.14,.18)
  for a,d in [(-.75,z),(length+.75,0)]:B('brushed',a,off,d+.037,1.44,1.61,.06)
 # Upright glass guarding to surround the cut-out, leaving a clear upper landing
 for a,b in [((0,-2.4),(length+.23,-2.4)),((0,2.4),(length+.23,2.4)),((length+.23,-2.4),(length+.23,2.4))]:
  for m,d,h,w in [('bal',.64,1.13,.081),('chrome',1.23,.095,.126),('steel',.113,.17,.14)]:
   beam(m,P(*a,z+d),P(*b,z+d),w,h)
  count=ceil(dist(a,b)/2.2)
  for j in range(count+1):beam('alum',P(*mix(a,b,j/count),z),P(*mix(a,b,j/count),z+1.2),.06)
 panel('r'+bus if bus else 'satbus' if shuttle else 'down' if rear else 'land',P(-1.6,0,z+3.36),4.2,.92,r-pi/2,.19,0,two=True)
 for s in (-1,1):beam('steel',P(-1.6,s*1.77,z+3.83),P(-1.6,s*1.77,z+(4.97 if shuttle else 6.4 if rear else 11.52)),.043)
def thresholds(T):
 return [(y-2.42,y+2.42,3.22) for _,y in ENTRY[T]]

def arrival_hall(T):
 from terminal import wall
 x0,x1,y0,y1=BOUNDS[T];H=LEVEL[T];ym=(y0+y1)*.5
 layer('Lower public gallery',1)
 box('marble',((x0+x1)*.5,ym,-.126),x1-x0,y1-y0,.28)
 deck('marble',rect(x0,y0,x1,y1),T,H,.58,2)
 wall((x1,y0),(x1,y1),0,H-.53,3.42,'glass',openings=[(y-3.1,y+3.1,3.32) for y in EXITS[T]])
 claim=192 if T==2 else 87
 div=215 if T==2 else 104
 wall((div,y0),(div,y1),0,H-.64,3.64,'bal',openings=[(y-6.6,y+6.6,3.61) for y in EGRESS[T]])
 for y in EGRESS[T]:
  for s in [-1,1]:
   box('brushed',(div,y+6.6*s,1.86),.66,.64,3.72)
   for m,h in [('steel',.14),('chrome',.93)]:beam(m,(div+1.36,y+s*4.15,h),(div+7.19,y+s*4.15,h),.114)
   for j in range(4):cyl('chrome',div+1.36+1.94*j,y+s*4.15,.03,.89,.048,7)
   box('bal',(div+4.27,y+s*4.15,.543),5.82,.064,.721)
 if T==2:
  from arrival_doors import public
  public()
  from public_food import make as landside_retail
  landside_retail()
  from reclaim import build as belts
  from claim_hall import make
  belts();make()
 else:
  from reclaim import build as belts
  from t1_reception import hall
  belts(1);hall()
 layer('Arrival ceiling and directions',0)
 # Columns are on the edges of the travel lanes and clear of conveyor returns.
 for x in ((x1-8.91,) if T==2 else (x0+5,claim-17.4,div-4.21,x1-8.91)):
  for y in range(y0+9,y1-5,22):
   if (T==2 and x>230 and (min(abs(y-a)for a in EXITS[T])<10 or 367<y<388)) or (T==2 and x<160 and 385<y<397) or min(abs(y-a) for a in EXITS[T]+EGRESS[T])<7 or min(abs(y-b[1]-6) for b in stairs(T) if not b[3])<19:continue
   cyl('porcelain',x,y,.02,H-.48,.47,14)
   cyl('brushed',x,y,.01,1.46,.494,14)
   cyl('lamp',x,y,1.47,.052,.498,14)
   cyl('alum',x,y,H-1.22,.63,.48,14,.95)
 for x in np.arange((215 if T==2 else x0)+2.7,x1-1,5.3):
  if (T==2 and 226.9<x<233.1) or (T==1 and 112.3<x<117.7):continue
  box('alum',(x,ym,H-.719),.53,y1-y0,.145)
  for y in np.arange(y0+4.5,y1-3,9):
   box('ceillight' if x>div else 'cool',(x,y,H-.803),.217,7.57,.048)
 for y in range(y0+8,y1-1,7):
  if any(abs(y-a[1])<18 for a in stairs(T) if not a[3]):continue
  begin=215 if T==2 else x0
  box('brushed',((begin+x1)*.5,y,H-.633),x1-begin,.15,.096)
 for y in range(y0+33,y1-10,46):
  for x,k in [(claim-20,'claim'),(x1-16,'town')]:
   if T==2 and k=='claim':continue
   if min(abs(y-w) for w in EXITS[T])<8 or any(abs(y-a[1])<18 for a in stairs(T) if not a[3]):continue
   panel(k,(x,y,3.5),5.52,.96,0,.12,0,two=True)
   for s in [-1,1]:cyl('steel',x+2.12*s,y,3.89,H-4.45,.043,6)
 from busplan import UPPER,UPPER2
 for item in stairs(T):
  if item in (UPPER if T==1 else UPPER2).values():continue
  if not item[3] or item[2]!=0:lift(T,item)
def corridor(T):
 # Lower pier arrivals channel. Union before generating walls, leaving real openings at junctions.
 from terminal import wall
 from interior import planter
 from airside import bench
 x0,x1,y0,y1=BOUNDS[T];H=LEVEL[T]
 x=138 if T==2 else 59
 u=81 if T==2 else 16
 side=13 if T==2 else 11
 wings=[y+side for y in WINGS[T] if not(T==1 and y==1414.5)]
 polys=[rect(x-4.41,min(wings)-4,x+4.41,max(wings)+4)]
 for y in wings:
  polys.append(rect(u-1.47,y-4,x+.15,y+4))
 for y in ([y0+30,y1-31] if T==1 else [y0+30,CENTRE[T]+side,y1-31]):polys.append(rect(x-1,y-4.16,x0+13,y+4.16))
 p=unary_union(polys).difference(rect(x0+.05,y0,x1,y1))
 layer('Arrival corridors',1)
 flat('marble',p,.021,1)
 flat('walkdeck',p,.029,2)
 deck('soffit',p,T,H-.72,.12,0)
 for f in getattr(p,'geoms',[p]):
  for a,b in zip(f.exterior.coords,list(f.exterior.coords)[1:]):
   if abs(a[0]-x0)<.12 and abs(b[0]-x0)<.12 and y0<=a[1]<=y1:continue
   if abs(a[1]-b[1])<.01 and (abs(a[1]-y0)<.01 or abs(a[1]-y1)<.01):continue
   quad('porcelain',(*a,.01),(*b,.01),(*b,H-.75),(*a,H-.75))
   for d,m,w in [(1.04,'bronze',.072),(.17,'brushed',.258),(H-1.09,'lamp',.161)]:
    beam(m,(*a,d),(*b,d),w,.093,l=0)
   if T==1 and abs(a[0]-b[0])<.01 and ((a[1]+b[1])*.5<1254 or (a[1]+b[1])*.5>1575):continue
   n=int(dist(a,b)/12)
   for j in range(n):
    o=mix(a,b,(j+.5)/n);r=atan2(b[1]-a[1],b[0]-a[0])
    panel('Peaks' if j%2 else 'wings',(*o,2.38),6.14,1.85,r,.14,0,two=True)
 for y in wings:
  for i in range(u+21,x,13):
   box('lamp',(i,y,H-.93),9.8,.18,.075,l=0)
  panel('claim',(u+21,y,3.38),5.38,.91,-pi/2,.16,0,two=True)
  for s in [-1,1]:cyl('steel',u+21,y+2.12*s,3.8,H-4.55,.051,6,l=0)
 for y in np.arange(min(wings)+6,max(wings),11.5):
  if y0<y<y1 and T==1:continue
  for s in (-1,1):box('lamp',(x+s*1.66,y,H-.89),.17,9.89,.067,l=0)
 if T==2:
  for y in (y0-12,y1+12):panel('claim',(x,y,3.14),5.05,.97,0,.17,0,two=True)

