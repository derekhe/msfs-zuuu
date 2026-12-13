"""T1 L1 public arrivals. Units S2, S3, S5, S8, S9-11 after the CTU shopping guide.
Local axes are shared with the north gallery, main bank and curb geometry.
"""
from core import *
from chengdu_dining import Unit
from shopfit import till
from casepath import NORTH
def north_belt(i,x,y):
 layer('T1 • Reclaim %02d / feed'%i,0)
 # The feed sits below the island canopy, its open end faces the low-edge skirt.
 for u in [-1,1]:
  a=x+2.226*u
  box('steel',(a,y,1.173),3.486,1.851,.276)
  box('rubber',(a,y,1.342),3.314,1.613,.071)
  for k in range(13):box('trim',(a-1.52+k*.251,y,1.379),.012,1.604,.014)
  for s in [-1,1]:
   box('brushed',(a,y+s*.874,1.397),3.588,.13,.428)
   box('chrome',(a,y+s*.874,1.609),3.588,.15,.045)
  box('brushed',(x+u*3.83,y,1.948),.305,1.866,1.166)
  box('shadow',(x+u*3.648,y,1.915),.084,1.657,1.051)
  for j in range(9):
   box('rubber',(x+u*3.574,y+(j-4)*.178,1.972-(j%2)*.037),.095,.168,.896)
  box('brushed',(x+u*3.591,y,2.459),.264,1.837,.133)
  box('mint' if i not in (3,6) else 'amberHood',(x+u*3.437,y,2.451),.056,.257,.047)
  for h in (2.39,3.96):cyl('brushed',x+7.18*u,y,h,.055,.729,24)
  for v in [-1,1]:
   # Visible from the side, the plinth identifies the city on both sides of the island.
   r=0 if v<0 else pi
   sign('welcomeBlue',(x+2.22*u,y+.942*v,1.437),3.371,.193,r,0,'arrivalSign')
  # Four compact overhead identifiers on the approach to each belt.
  a=x+10.08*u
  r=u*pi/2
  box('ink',(a,y,4.055),1.359,.197,1.088,r)
  sign('id'+str(i),(a+.108*u,y,4.051),.995,.993,r,0)
  for s in [-1,1]:cyl('steel',a,y+.481*s,4.551,.352,.032,7)
 box('brushed',(x,y,1.211),1.019,1.852,.338)
 for k in range(9):
  cyl('chrome',x+(k-4)*.108,y,1.365,.028,.041,6)
def carts_and_ribbons():
 from claim_hall import carts
 layer('T1 • Trolley bays',0)
 for j,y in enumerate([1271,1297,1331,1367,1431,1476,1529.5,1565.3]):
  x=74.216
  for k in range(2):carts(x,y+k*1.141,0,7+(j+k)%2)
  for w in [-.62,1.76]:
   beam('chrome',(x-.62,y+w,.661),(x+3.294,y+w,.661),.051)
   for a in [-.613,3.288]:cyl('steel',x+a,y+w,.03,.646,.044,9)
 # Recessed lighting extends between the entrances and the carousel islands.
 layer('T1 • Reclaim suspended lighting',0)
 for x in (72.624,96.901,101.696,112.769,120.533,126.725):
  for k in range(19):
   y=1261.614+16.961*k
   if (x==96.901 and any(abs(y-s[2])<11 for s in NORTH)) or (x in (112.769,120.533) and abs(y-1387)<19.44):continue
   box('steel',(x,y,5.371),.63,15.73,.091)
   for a in (-.191,.191):
    box('halo',(x+a,y,5.312),.071,15.651,.054)
   for j in range(5):
    cyl('screen',x,y-6.45+3.239*j,5.287,.081,.109,10)
    cyl('cool',x,y-6.45+3.239*j,5.279,.015,.095,10)
 for x,y,n,k in [(71.59,1289.75,1,0),(71.59,1533.71,-1,1),(71.59,1506.83,-1,0),(71.59,1326,1,0),(115.27,1523.826,1,2),(115.27,1307.21,-1,2)]:
  r=0 if n>0 else pi
  box('ink',(x,y,3.587),3.642,.138,1.034,r)
  for a in [r,r+pi]:
   sign('nh'+str(k if a==r else 1 if x<100 else 0),pos((x,y,3.594),a,0,-.083),3.569,.981,a,0,'northLED')
  for side in (-1,1):cyl('chrome',x+side*1.492,y,4.103,1.543,.038,8)
def welcome():
 from arrival_doors import OUT1,portal
 from interior import planter
 from airside import bench
 for y,key in OUT1:portal(y,key,1)
 layer('T1 • Reception and reunion rail',0)
 for y in (1340.,1414.5,1498.):
  # Backlit exit arrows on the arrival side. The public side names the arrivals.
  for d,key in [(-1,'Town'),(1,'Intl' if y==1498 else 'Dom')]:
   r=pi/2*d
   x=104+d*.399
   box('brushed',(x,y,4.197),.221,8.323,1.027)
   sign('north'+key,(x+d*.119,y,4.196),8.252,.964,r,0,'northLED')
   for s in [-1,1]:cyl('steel',x,y+3.483*s,4.68,.983,.045,8)
  for s in [-1,1]:
   box('brushed',(104.508,y+s*5.461,1.342),.346,2.213,2.615)
   box('glass',(104.83,y+s*5.368,1.544),.038,1.966,2.947)
   box('chrome',(104.844,y+s*4.384,1.556),.096,.11,3.034)
   box('cool',(104.932,y+s*4.384,1.558),.038,.041,2.624)
   box('lightwall',(104.392,y+s*5.39,3.206),.991,2.365,.605)
   for x in [105.334,108.56,111.41]:
    cyl('steel',x,y+s*4.12,.037,.97,.057,9)
    cyl('chrome',x,y+s*4.12,.048,.099,.156,12)
   sign('welcomeBlue',(108.24,y+s*4.088,.64),5.798,.383,0 if s>0 else pi,0,'arrivalSign')
  # Floor bands stop at the door and turn onto the public corridor.
  for s in [-1,1]:
   box('porphyry',(107.629,y+3.866*s,.048),10.911,.207,.012)
   box('bronze',(107.629,y+3.741*s,.052),10.911,.027,.012)
 for y in [1282.6,1336.59,1350.774,1369.46,1401.75,1427.43,1441.19,1499.79,1551.71,1566.39]:
  bench((128.873,y,.055),-pi/2,8)
  planter((128.659,y+4.103,.046))
 # Station A sign by the north portal. The underground station is beyond model limits.
 layer('T1 • Metro A portal',0)
 box('ink',(132.684,1543.49,3.814),.216,7.919,.974)
 for d in [-1,1]:
  r=pi/2*d
  sign('northMtr',(132.684+.113*d,1543.49,3.814),7.838,.907,r,0,'northLED')
  cyl('chrome',132.684,1543.49+3.253*d,4.271,1.372,.039,8)
def counter(key,zh,x,y,w,r=pi/2,d=3.24,n=2):
 layer('T1 • '+zh,0)
 q=Unit('Arr-' +key,zh,(x,y,.057),r,w,d,3.294)
 B=q.B;P=q.P;h=q.h
 B('tile',0,d/2,.011,w,d,.023)
 B('porcelain',0,d-.071,1.79,w,.136,3.582)
 B('porcelain',0,d/2,h,w,d,.159)
 B('steel',0,.084,h-.167,w,.255,.787)
 q.sign('north'+key,0,-.054,h-.166,min(w-.201,2.73),.71,m='northLED')
 for s in [-1,1]:
  B('brushed',s*(w/2-.094),d/2,1.588,.18,d,3.176)
  B('cool',s*(w/2-.092),-.006,1.583,.061,.025,2.677)
 B('lightwall',0,.748,.513,w-.4,.728,.864)
 B('steel',0,.753,.125,w-.386,.743,.157)
 B('indigo' if key!='exchange' else 'teagreen',0,.369,.638,w-.32,.048,.449)
 B('marble',0,.748,.991,w-.338,.908,.117)
 B('lamp',0,.356,.916,w-.411,.029,.035)
 for j in range(n):
  a=-(n-1)*1.11+2.22*j
  q.light(a,1.6);till(P,B,a,.681,1.046,r)
  B('rubber',a,d-1.446,.514,.444,.352,.125)
  B('trim',a,d-1.189,.779,.419,.082,.535)
  cyl('chrome',*P(a,d-1.446,.029),.453,.061,8)
  B('rubber',a,d-.208,2.054,1.669,.149,1.011)
  if key=='lost':
   sign('arrivals',P(a,d-.305,2.037),1.614,.975,r)
  else:
   q.sign('shuTrip'+str((j+2)%4),a,d-.309,2.043,.558,.956,0,'tripLED')
   q.sign('north'+key,a+.199,d-.311,2.573,1.149,.282,m='northLED')
  cyl('steel',*P(a,-.644,.023),.1,.167,12);cyl('chrome',*P(a,-.644,.053),.853,.049,10)
  B('ink',a,-.644,1.016,.236,.159,.198)
def divide():
 layer('T1 • Domestic / international arrival divider',1)
 x0,x1,y=55.078,103.928,1467.15
 # A fixed, translucent upper wall with a white lower spandrel.
 for m,z,h in [('brushed',.16,.32),('silkIvory',1.253,1.947),('bal',3.712,2.964),('alum',5.432,.476)]:
  box(m,((x0+x1)*.5,y,z),x1-x0,.161,h)
 for k in range(23):
  x=x0+((x1-x0)*k/22)
  box('steel',(x,y,2.792),.075,.199,5.613,l=0)
 for s in [-1,1]:
  angle=pi if s>0 else 0
  for j in range(5):
   a=60.8+j*9.48
   box('ink',(a,y+s*.147,2.48),7.291,.165,2.723,l=0)
   sign('scroll'+str((j+(s>0))%4),(a,y+s*.236,2.48),7.227,2.639,angle,0,'brocade')
def hall():
 from north_food import make
 divide();carts_and_ribbons();welcome()
 counter('lost','国际行李查询',92.09,1570.53,6.91,0)
 counter('lost','国内行李查询',92.09,1258.37,6.91,pi)
 counter('cars','汽车租赁',108.186,1353.882,9.433,pi/2,3.667)
 counter('bus','空港专线',108.177,1362.431,6.481,pi/2,3.667)
 counter('exchange','货币兑换',108.619,1512.446,5.455,pi/2,3.77)
 make()
