"""T2 domestic remote boarding. See CTU 2025 L1 map and retail drawing RF-image4.
All offsets are estimates in metres. G's end is under the shared contact gate structure.
"""
from core import *
from busplan import UPPER2,BAYS2
from busroom import platform,banks,dogleg,box1 as B
from terminal import wall,letters
from flow import lift,well
from precinct import glows
from retail import shop
from interior import planter

def glazing(a,b,mode):
 k=1 if mode==2 else 0
 slots=[]
 for n,(x,y,d) in BAYS2.items():
  if mode!=d or abs((x if k else y)-a[1-k])>.25:continue
  h=y if k else x;slots.append((h-1.582,h+1.582,2.747))
 wall(a,b,.022,4.713,1.731,'faGlass',openings=slots)
 # Upper transom return. Keep all glazing over the opening and below the existing underside.
 beam('workshop',(*a,6.25),(*b,6.25),.176,3.117,1)
 for h,c,d,w in [(4.634,'brushed',.25,.169),(4.937,'frame',.223,.346),(5.395,'alum',.369,.263),(7.605,'silver',.31,.216)]:
  beam(c,(*a,h),(*b,h),d,w,1)
 count=round(dist(a,b)/4.928)
 for j in range(count+1):
  pt=mix(a,b,j/count)
  if any(l-.315<pt[k]<u+.315 for l,u,_ in slots):continue
  B('pearl',*pt,2.323,.281,.281,4.64,1)
  B('brushed',*pt,.309,.302,.302,.605)
  B('alum',*pt,5.912,.172,.231,2.886)
def wallpanels(a,b,h=4.675):
 dogleg([a,b],'lightwall',.157,h)
 beam('workshop',(*a,6.028),(*b,6.028),.141,2.937,1)
 n=round(dist(a,b)/1.704)
 if n>0:
  for i in range(n):
   x,y=mix(a,b,i/n)
   B('alum',x,y,h*.536,.187,.183,h*.907)
def ceiling(code,poly,groups):
 X,Y,W,V=poly.bounds
 layer('T2 '+code+' • lower soffit and stairs',0)
 r=unary_union([well(2,UPPER2[g]) for g in groups])
 flat('marble',poly,.04,1)
 flat('walkdeck',poly,.054,1)
 flat('soffit',poly.difference(r),4.657,1)
 for g in groups:
  item=UPPER2[g]
  q=well(2,item)
  for a,b in zip(q.exterior.coords,list(q.exterior.coords)[1:]):
   beam('lightwall',(*a,6.301),(*b,6.301),.144,3.318,1)
   beam('brushed',(*a,4.623),(*b,4.623),.208,.181)
  lift(2,item,code)
  l=1 if item[2]==0 else -1
  x=item[0]+l*17.523;y=item[1]
  panel('back'+code,(x,y,3.618),4.06,.903,item[2]+pi*.5,.147,0)
  for j in [-1,1]:B('chrome',x,y+1.65*j,4.333,.043,.046,.536)
 # Slotted panels, broken lamps and bronze shadow gaps. No ceiling mesh across an escalator.
 u=poly.buffer(-.106).difference(r.buffer(.186))
 for i,y in enumerate(np.arange(Y+.798,V,.921)):
  line=LineString([(X,y),(W,y)]).intersection(u)
  for seg in getattr(line,'geoms',[line]):
   if seg.length<.068:continue
   x,t=seg.bounds[0],seg.bounds[2]
   B('steel',(x+t)*.5,y,4.579,t-x,.255,.124)
   if i%2:
    n=max(1,round((t-x)/3.976))
    for j in range(n):
     B('ceillight',x+(j+.5)*(t-x)/n,y,4.487,max(.022,(t-x)/n-.389),.171,.071)
   else:B('vent',(x+t)*.5,y,4.505,t-x,.142,.053)
 for x in np.arange(X+2.821,W,8.28):
  for y in np.arange(Y+4,V,8.82):
   if u.contains(Point(x,y)):glows((float(x),float(y),4.243),9)
def rows(X,count,Y,n,spacing=2.673):
 w=(count-1)*spacing+2.63;d=n*.734+1.022
 x=X+(count-1)*spacing/2
 B('porphyry',x,Y,.043,w,d,.014)
 B('carpet',x,Y,.051,w-.234,d-.236,.014)
 banks(X,spacing,count,Y,n,'greyblue')
def signpost(key,x,y,r,w=4.312):
 panel(key,(x,y,3.524),w,1.001,r,.147,0)
 for j in [-1,1]:
  a=pos((x,y,4.26),r,(w*.5-.282)*j)
  B('brushed',*a,.052,.052,.537)
def bearing(n):
 layer('Bus gates T2 • '+str(n),0)
 platform(n,BAYS2)
 x,y,d=BAYS2[n];r=0 if d==1 else pi if d==-1 else -pi*.5
 def P(u,t,z=0):return pos((x,y,z),r,u,t)
 for j in [-1,1]:
  box('porphyry',P(j*1.496,-3.391,.047),.093,6.025,.009,r,0)
  beam('bronze',P(0,-3.971,.058),P(j*.572,-4.344,.058),.084,.009)
 box('porphyry',P(0,-4.709,.049),1.706,1.837,.013,r,0)
 letters(str(n),P(0,-4.927,.062),1.201,.79,'eggshell',r,0,ground=True,dep=0)
 box('porphyry',P(0,-6.41,.052),3.082,.106,.011,r,0)
 box('yellow',P(0,-6.41,.061),2.391,.039,.008,r,0)
def column(x,y):
 cyl('pearl',x,y,.035,4.652,.315,12,l=0)
 cyl('brushed',x,y,.039,1.051,.331,12,l=0)
 cyl('gold',x,y,1.087,.052,.336,12,l=0)
 cyl('light',x,y,3.893,.29,.338,12,l=0)
 cyl('alum',x,y,4.19,.459,.33,12,.775,0)
def board(x,y,a):
 # Low-height illuminated flight board facing the passengers. The display is an illustrative schedule.
 def P(u,v,h):return pos((x,y,h),a,u,v)
 for j in [-1,1]:
  box('steel',P(j*.844,0,1.481),.126,.174,2.921,a,0)
  box('frame',P(j*.844,0,.062),.48,.633,.09,a,0)
 panel('fids',(x,y,2.023),2.367,1.552,a,.202,0,two=True)
 box('blue',P(0,0,2.918),2.442,.272,.141,a,0)
def room23(code):
 asset('T2-Base',2)
 e=code=='E'
 c=378 if e else 0
 def y(v):return c+v
 south,north,x0,x1=(358.30,398.74,3.26,53.63) if e else (-19.99,22.06,-6.711,50.06)
 layer('T2 '+code+' • ground level lounge',1)
 # Keep a distinct lower hall around the independent arrivals corridor.
 main=rect(x0,south,x1,north)
 stem=rect(x1-.021,y(-8.312),74.622,y(5.485))
 ceiling(code,main.union(stem),[code])
 glazing((x0,south),(x1,south),-1)
 glazing((x0,north),(x1,north),1)
 for a,b in [((x0,south),(x0,north)),((x1,south),(x1,y(-8.312))),((x1,y(5.485)),(x1,north)),
             ((x1,y(-8.312)),(74.622,y(-8.312))),((x1,y(5.485)),(74.622,y(5.485))),((74.622,y(-8.312)),(74.622,y(5.485)))]:wallpanels(a,b)
 for n in ((32,33,34,35) if e else (36,37,38)):bearing(n)
 asset('T2-'+code+'-Bus-Interior',1)
 layer('T2 '+code+' • retail and gate-side waiting',0)
 for v in [-1.961,1.915]:
  B('porphyry',28.55 if e else 23.5,y(v),.048,49.719 if e else 58.498,.146,.012)
  B('bronze',28.55 if e else 23.5,y(v+.095),.049,49.719 if e else 58.498,.019,.009)
 for v in (-1,1):
  for u in ([14.281,39.651] if e else [9.793,39.102]):column(u,y(2.664*v))
 signpost('eDoors' if e else 'fDoors',47.7,y(0),pi/2)
 signpost('eDoors' if e else 'fDoors',24.5,y(0),pi/2)
 panel('Panda' if e else 'Lake',(63.54,y(5.299),2.263),8.352,2.772,0,.109,0)
 panel('Peaks' if e else 'Flight',(x0+.201,y(.441),2.274),7.956,2.659,pi/2,.118,0)
 board(51.111 if e else 47.917,y(4.128),pi/2)
 if e:
  # Two food stalls share the north galley on the L1 retail chart.
  shop((16.989,y(13.976),.046),0,'liangfen',10.231,5.428)
  shop((27.065,y(13.976),.046),0,'dandan',9.798,5.428)
  shop((20.34,y(-13.795),.046),pi,'marketE',11.317,5.391)
  rows(14.384,7,y(6.862),8)
  rows(15.074,6,y(-7.076),8)
  for s in [-1,1]:
   rows(39.961,5,y(7.434*s),8)
   rows(40.193,5,y(15.376*s),7)
  for u,v in [(13.869,11.912),(30.864,-12.119),(44.792,2.91),(6.634,-6.829)]:planter((u,y(v),.053),.971)
 else:
  shop((21.232,15.684,.046),0,'duck',12.651,5.472)
  shop((35.891,-13.974,.046),pi,'book',10.317,5.434)
  shop((12.294,-13.935,.046),pi,'shop',9.21,5.458)
  rows(-4.528,6,6.992,8)
  rows(-4.528,6,15.518,8)
  rows(-4.463,5,-7.856,8)
  rows(-4.57,4,-15.648,7)
  rows(14.434,7,7.498,9)
  rows(24.623,7,-7.382,9)
  rows(38.664,4,8.36,10)
  rows(38.664,4,16.85,8)
  for u,v in [(7.92,-11.85),(24.272,-11.979),(36.137,3.176),(-4.427,3.119)]:planter((u,v,.053),.932)
def east():
 asset('T2-Base',2)
 layer('G • undercroft and end windows',1)
 # At the distal end, the upper boarding houses retain the full end bays.
 p=rect(171.912,-20.13,382.03,19.64)
 ceiling('G',p,['G','G2'])
 glazing((201.28,-20.13),(382.03,-20.13),-1)
 glazing((382.03,-20.13),(382.03,19.64),2)
 for a,b in [((171.912,-20.13),(201.28,-20.13)),((171.912,-20.13),(171.912,19.64)),((171.912,19.64),(382.03,19.64))]:wallpanels(a,b)
 # Close the lower double-skin return between the OSM footprint and the recessed doors.
 B('workshop',382.111,20.424,3.88,.226,1.68,7.883,1)
 B('workshop',382.087,-20.294,3.667,.174,.385,7.631,1)
 for n in range(39,46):bearing(n)
 asset('T2-G-Bus-Interior',1)
 layer('G • gallery and amenities',0)
 for v in [-.827,3.132]:
  B('porphyry',272.606,v,.053,197.196,.177,.013)
  B('bronze',272.606,v+.126,.049,197.196,.046,.009)
 for x in [203.689,252.44,301.381,357.885]:signpost('gDoors',x,1.001,-pi/2,4.614)
 for x in [183.112,223.796,242.424,271.149,299.971,314.825,344.584,366.86]:
  column(x,4.381)
  if x not in (183.112,):column(x,-2.014)
 for i,x in enumerate([209.75,240.613,267.721,295.19,322.812,351.068]):
  if i in [0,2,4]:panel(['Lake','Flight','Peaks'][i//2],(x,19.477,2.383),9.764,3.109,0,.122,0)
  else:
   t='eastSnack' if i==5 else 'eastMarket' if i==3 else 'kioskG'
   shop((x,13.705,.056),0,t,12.18,5.443)
  board(x+7.648,11.985,0)
  for s in [-1,1]:planter((x+8.964*s,11.913,.059),.941)
 # Banks are placed in the unoccupied intervals between every approach.
 for x,k in [(178.752,9),(206.331,4),(220.323,6),(238.529,6),(256.74,6),(274.95,6),(293.161,6),(311.374,6),(329.584,6),(347.796,8)]:
  rows(x,k,7.587,7)
 for x,k in [(178.752,9),(205.483,5),(257.739,5),(315.637,5),(361.884,3)]:
  rows(x,k,15.173,7)
 for x,k in [(176.521,7),(201.098,4),(218.978,8),(242.774,7),(270.484,7),(292.306,6),(316.948,2),(352.652,6)]:
  rows(x,k,-9.138 if x>200 else -12.61,9 if x>200 else 8)
  if x>200:rows(x,k,-16.861,6)
 for x in (202.32,218.11,270.365,317.866,354.731):
  board(x,-3.62,pi)
 # Directional numbers are mounted directly above each end lane.
 for n in range(42,46):
  x,y,s=BAYS2[n]
  panel('coach'+str(n),(375.542,y,3.541),1.344,1.012,-pi/2,.168,0,two=True)
  for j in [-1,1]:B('alum',375.544,y+j*.488,4.284,.046,.057,.507)
def t2_rooms():
 asset('T2-Base',2)
 room23('E')
 room23('F')
 east()

