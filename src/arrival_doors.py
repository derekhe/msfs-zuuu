"""T2 public hall from Dec plan p6, L1 shopping guide and the media survey pp17–19.
X along the walk towards the curb. North is +Y, to the left looking from the hall.
"""
from core import *
OUT1=((1300.,'06'),(1414.5,'05'),(1457.,'05'),(1536.,'04'))
OUT=((266.,'05'),(282.,'05'),(362.,'B'),(394.,'A'),(474.,'04'),(490.,'04'))
INNER=((274.,'05'),(482.,'04'))
def corners(y,key):
 from terminal import letters
 # 704 x 1664 pixels per face at 3mm LED pitch, two perpendicular faces.
 s=1 if key=='A' else -1
 x=243.058;y-=s*5.739
 layer('Exit '+key+' • wraparound media',0)
 r=-pi/2
 box('shadow',(x,y,2.94),2.147,2.149,5.824)
 box('brushed',(x,y,.214),2.21,2.21,.36)
 for a in [r,-s*pi/2+r]:
  front=a==r
  name=('ring' if s==1 else 'time') if front else ('pool' if s==1 else 'sea')
  o=(x,y,0)
  sign(name,pos(o,a,0,-1.086,2.988),2.112,4.992,a,0,'adLed')
  if front:
   letters('LUMIERE' if s==1 else 'MERIDIAN',pos(o,a,0,-1.103,1.403),1.632,.202,'ink',a,0,f='timesbd',dep=0)
   letters('拾  光  珠  宝' if s==1 else '经  纬  时  计',pos(o,a,0,-1.104,1.117),1.148,.122,'ink',a,0,f='simhei',dep=0)
  elif s==1:
   letters('L',pos(o,a,0,-1.102,3.212),1.229,1.712,'ink',a,0,f='times',dep=0)
  for z in (.462,5.517):box('trim',pos(o,a,0,-1.082,z),2.168,.042,.052,a)
def portal(y,key,T=2):
 layer('T%d • Arrival doors '%T+key,0)
 x=242.371 if T==2 else 128.371;r=-pi/2
 zone='arrivalSign' if T==2 else 'northLED'
 def P(u,v,z):return pos((x,y,0),r,u,v,z)
 def b(m,u,v,z,w,d,h,l=0):box(m,P(u,v,z),w,d,h,r,l)
 # Vestibule has a pair of open doors. The outer plane is integrated in the curtain wall.
 b('shadow',0,1.35,3.189,7.192,3.23,.298,1)
 b('brushed',0,1.34,3.087,7.182,3.36,.135)
 for j in range(4):
  b('trim',0,j*.882,3.019,7.11,.034,.016)
  b('cool',0,.283+j*.712,3.015,2.69,.054,.02)
 for side in (-1,1):
  b('glass',side*3.457,1.402,1.534,.035,2.705,2.991,1)
  b('steel',side*3.455,1.404,.157,.069,2.705,.194)
  for a in [-.017,1.32,2.644]:
   b('brushed',side*3.46,a,1.897,.157,.192,3.721,1)
   b('trim',side*3.46,a,.158,.176,.206,.237)
  for v in (0.,2.642):
   b('bal',side*2.345,v,1.55,2.052,.051,2.921)
   b('glass',side*1.955,v+.112,1.543,1.272,.043,2.937)
   for u in [1.333,2.629,3.353]:
    b('chrome',side*u,v+.114,1.56,.041,.105,2.955)
   b('brushed',side*2.379,v+.136,.123,2.141,.121,.167)
   b('brushed',side*2.379,v+.05,2.993,2.203,.244,.151)
   sign('welcomeBlue',P(side*2.344,v-.036,1.123),2.071,.135,r,0,'arrivalSign')
   sign('welcomeBlue',P(side*2.344,v+.187,1.123),2.071,.135,r+pi,0,'arrivalSign')
   if v==0:
    sign(('travel' if T==2 else 'guide')+key,P(side*1.956,v-.042,2.216),1.079,1.457,r,0,zone)
    sign('kindNotice',P(side*2.966,v-.042,2.283),.723,1.251,r,0,'arrivalSign')
  b('brushed',side*3.097,-.052,4.844 if T==2 else 4.758,.134,.154,2.317 if T==2 else 1.953)
  for H in [1.051,2.2,4.04]:b('steel',side*3.484,1.337,H,.057,2.682,.078)
 for v,t in [(-.122,r),(2.731,r+pi)]:
  b('brushed',0,v,3.454,7.117,.357,.927,1)
  b('ink',0,v,3.453,6.885,.426,.714)
  sign(('exit' if T==2 else 'northExit')+key,P(0,v+(-.221 if t==r else .221),3.456),6.835,.692,t,0,zone)
  b('shadow',0,v,2.973,.264,.187,.094)
  b('mint',0,v-.104,2.981,.053,.024,.023)
 for v in (.321,2.413):
  b('rubber',0,v,.054,3.447,1.004,.025)
  for j in range(12):b('frame',0,v+(j-5.5)*.08,.069,3.412,.018,.011)
 if key in ('A','B'):corners(y,key)
def public():
 from airside import bench
 from interior import planter
 for y,key in OUT:portal(y,key)
 for y,key in INNER:
  layer('Domestic arrivals '+key,0)
  for j in (-1,1):
   a=-j*pi/2
   x=215-.389*j
   box('ink',(x,y,4.071),.197,8.291,.983)
   sign('dom'+key,(x-j*.11,y,4.076),8.17,.931,a,0,'arrivalSign')
 for y in (163,215,240,306,343,412,451,517,569,605):
  bench((242.33,y,.044),-pi/2,8)
  planter((242.41,y+4.237,.052))
 layer('Public portals • finished ceiling',0)
 for y,b in [(378,53.481),(274,36.82),(482,36.82)]:
  # Shallow canopies hang clear of the level above.
  box('trim',(240.972,y,5.851),8.02,b,.306)
  box('porcelain',(240.957,y,5.681),8.055,b,.067)
  for t in np.arange(y-b/2+1.213,y+b/2,2.41):
   box('greyblue',(240.972,t,5.642),8.035,.017,.015)
   for w in (238.005,240.774,243.631):
    cyl('steel',w,t+.42,5.607,.041,.136,10)
    cyl('cool',w,t+.42,5.598,.018,.102,10)
  for w in [237.29,239.706,242.124,244.534]:
   box('greyblue',(w,y,5.646),.013,b,.019)
  box('cool',(237.16,y,5.632),.104,b,.028)
