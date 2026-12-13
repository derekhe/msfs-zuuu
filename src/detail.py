"""Small scale landside and airside fittings visible from a cockpit or concourse."""
from core import *
from flow import ENTRY
def clock(o,r):
 def P(x,y,z):return pos(o,r,x,y,z)
 for m,y,R,d in [('alum',0,.68,.24),('frame',-.14,.642,.061),('white',-.183,.587,.04)]:
  tube(m,P(0,y,0),P(0,y-d,0),R,40,l=0)
 for i in range(12):
  a=i*pi/6;beam('ink',P(.486*sin(a),-.23,.486*cos(a)),P(.54*sin(a),-.23,.54*cos(a)),.038,l=0)
 beam('ink',P(0,-.242,0),P(-.36,-.242,-.047),.041,l=0)
 beam('ink',P(0,-.251,0),P(.103,-.251,-.49),.026,l=0)
 beam('red',P(0,-.258,0),P(.361,-.258,.33),.019,l=0)
 tube('ink',P(0,-.28,0),P(0,-.32,0),.044,9,l=0)
 beam('steel',P(0,0,.57),P(0,0,5.68),.065,l=0)
def apron_facade():
 # Vertical steel siding, louvres, safety bollards and equipment rooms at the pier ends.
 for T in (1,2):
  asset('T%d-Base'%T)
  layer('Louvred plant bays',0)
  for Y in ([1120,1414.5,1725] if T==1 else [0,378,756,1.5]):
   if Y==1.5:continue # 42-45 occupy the lower end wall
   east=Y==1.5;X=(-153.33 if T==1 else (386.42 if east else -69.24))
   r=pi/2 if east else -pi/2
   def P(x,b,z):return pos((X,Y,0),r,x,b,z)
   H=6.3 if T==1 else 8.4
   for j in [-1,1]:
    for m,y,z,w,d,h in [('shadow',0,H*.39,9.8,.43,H*.72),('mill',-.25,H*.39,9.34,.38,H*.69),('vent',-.52,H*.499,8.1,.16,1.68),('trim',-.61,2.12,5.27,.11,4.22),('vent',-.69,2.09,4.97,.09,3.79),('brushed',-.97,H*.62,9.78,1.49,.18),('light',-1.26,H*.62-.12,3.65,.11,.094)]:
     if z+h/2<H:box(m,P(j*6.5,y,z),w,d,h,r)
    for x in (j*2.77,j*9.88):
     a=P(x,-1.17,0)
     for k in range(5):cyl('yellow' if k%2==0 else 'rubber',a[0],a[1],k*.23,.23,.104,7,l=0)
    beam('steel',P(j*1.67,-.89,-.09),P(j*1.67,-.89,H-.89),.144,l=0)
   box('metalblue',P(0,-.1,1.45),2.89,.58,2.9,r)
   box('frame',P(0,-.39,1.47),.064,.064,2.91,r)
   panel('office',P(0,-.496,3.35),2.97,.68,r,d=.103,l=0)
   for s in [-1,1]:
    for j in range(5):
     a=P(s*(3.1+j*1.67),-.688,H*.484)
     if T==2:box('silver',a,.064,.11,1.44,r)
   # Continuous reveal under the high glass wall screens
   for m,w,z,d,h in [('frame',31,H-.89,.84,.65),('alum',31.78,H-.48,.94,.27),('brushed',32,H-.15,1.19,.27)]:
    box(m,P(0,-.18,z),min(w,17.88 if east else 23.71) if T==2 else w,d,h,r)
def bench_cart(o,r):
 def P(*a):return pos(o,r,*a)
 for s in [-1,1]:
  for x in (-.54,.36):
   tube('rubber',P(x,s*.34-.048,.126),P(x,s*.34+.048,.126),.137,8,l=0)
  for a,b in [((-.62,.28),(.59,.28)),((-.56,.3),(-.76,1.095)),((-.75,.98),(.06,.98)),((.06,.98),(.019,.73)),((.019,.73),(-.64,.73))]:beam('chrome',P(a[0],s*.35,a[1]),P(b[0],s*.35,b[1]),.038,l=0)
  box('blue',P(-.36,s*.35,.864),.45,.029,.216,r,l=0)
 box('steel',P(0,0,.237),1.25,.764,.072,r,l=0)
 box('mesh',P(-.654,0,.674),.043,.685,.658,r,l=0)
 beam('rubber',P(-.77,-.42,1.1),P(-.77,.42,1.1),.06,l=0)
def curbside(T):
 from interior import planter
 x,y0,y1,w,z=(245,117,631,47,8.4) if T==2 else (131,1219,1622,21,6.3)
 asset('T%d-Forecourt'%T,1)
 layer('Curb signs and cladding',0)
 for i,(_,y) in enumerate(ENTRY[T]):
  # Inside the entry vestibule
  box('lamp',(x+2.1,y,z+4.032),.16,7.4,.071)
  for s in [-1,1]:
   cyl('brushed',x+.62,y+s*5.74,z+.13,1.73,.407,16)
   cyl('frame',x+.62,y+s*5.74,z+1.86,.067,.411,16)
   box('steel',(x+2.97,y+4.29*s,z+1.53),.27,.16,3.14,l=0)
  if i%2==0:
   panel('way' if T==2 else 'depart',(x+1.3,y+9.31,z+2.21),3.65,1.16,pi/2,.21,0)
   box('slab',(x+2.98,y+8.83,z+.423),1.17,4.48,.67)
   for j in range(6):ell('leaf',(x+2.93,y+7.27+j*.67,z+.91),.68,.72,.49,6,4,l=0)
  for j in range(4):bench_cart((x+4.73,y-10.4+j*.65,z+.173),pi/2)
  box('ink',(x+4.79,y-7.3,z+1.48),.28,1.57,2.78)
  panel('panda',(x+4.97,y-7.3,z+1.95),1.428,.592,pi/2,.071)
  panel('T'+str(T),(x+4.97,y-7.3,z+.86),1.376,1.17,pi/2,.077)
  for j in (-1,1):cyl('chrome',x+5.48,y+j*4.03,z+.166,.95,.127,8,l=0)
 if T==2:
  # Full length tactile bands and overhead directional boxes
  for i in [0,.082,.164,.246]:box('gold',(x+6+i,374,z+.176),.048,514,.019,l=0)
  for y in [128,304,482,612]:
   for k in [-1,1]:
    beam('steel',(x+13.67+2*k,y,z+7.74),(x+13.67+2*k,y,25.61),.069,l=0)
   panel('depart',(x+13.67,y,z+6.68),7.68,1.94,0,.32,l=0,two=True)
   panel('parking',(x+28,y,z+6.68),7.68,1.94,0,.32,l=0,two=True)
   beam('alum',(x+13,y,z+7.8),(x+31,y,z+7.8),.24,l=0)
  for y in range(123,629,16):
   for j in range(3):
    box('slab',(x+20.65,y+j*1.3,z+.36),1.77,1.3,.36,l=0)
    ell('pine',(x+20.65,y+1.3*j,z+.81),1.01,1.05,.67,7,4,l=0)
def gallery_link():
 asset('Gallery')
 layer('Arrival art corridor',0)
 for s in [-1,1]:
  box('wood',(83+s*4,936,9.12),.39,295,5.7)
  box('lamp',(83+s*3.63,936,11.43),.09,295,.094)
  box('steel',(83+s*3.41,936,6.49),.14,295,.29)
  for i in range(13):
   y=796+i*23
   panel('Peaks' if i%2==0 else 'Lake',(83+s*3.73,y,9.19),9.34,1.94,-s*pi/2,.124,0,'brushed')
   for j in [-1,1]:
    panel('welcome',(83+s*3.73,y+j*6.25,9.04),2.57,.98,-s*pi/2,.15,0)
  for i in range(6):
   v=837+i*40
   box('trim',(83+s*1.5,v,6.388),2.51,33.31,.14)
   for j in (-1,1):
    box('bal',(83+1.5*s+1.161*j,v,6.94),.055,33.1,1.06)
    box('rubber',(83+1.5*s+1.161*j,v,7.497),.125,33.11,.094)
   panel('exit' if s>0 else 'transfer',(83+1.5*s,v,10.14),2.54,.74,0,l=0,two=True)
 box('soffit',(83,936,11.89),7.66,296,.11)
def finish():
 apron_facade()
 curbside(1);curbside(2)
 gallery_link()
 asset('T1-B');layer('Concourse clock',0)
 clock((-144.2,1406.58,10.32),pi/2)

