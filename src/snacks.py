"""Three gables and open servery at the north end of T2. Geometry fitted to CTU photo 1063.
Scale, kitchen contents, table counts and concession footprints are approximations."""
from core import *
from terminal import letters
from shopfit import till
from cuisine import dishes,drinks,poster,fridge,menu
from retail import stores
import core

def market9():
 layer('09 • Chengdu street food court',0)
 def P(x,y,z=0):return 215+x,621.61+y,8.437+z
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,0,l)
 def label(t,x,y,z,w,h,m='neon'):
  letters(t,P(x,y,z),w,h,m,0,0,f='simkai',dep=.036)
 for i,(x,w,lab) in enumerate([(-12.15,10.54,'经典川菜'),(-.72,12.23,'成都名小吃'),(11.39,11.82,'中华老字号')]):
  stores.append(dict(group=core.group,kind='chengdu',sign=lab,front=P(x,0),length=w,depth=5.93,heading=0,light=P(x,.52,3.614)))
 B('tile',0,-6.76,.011,35.61,24.49,.033)
 B('wood',0,5.66,2.047,34.79,.252,4.111,1)
 B('porcelain',0,3.19,3.397,34.84,5.13,.199)
 B('brushed',0,3.21,3.51,34.91,5.21,.112,1)
 # Openwork gable silhouette, raised ridge ends, capping tiles and illuminated eaves.
 def gable(u,v,w,t,z,drop,middle=False):
  def g(q):return z-drop*(1-(1-abs(q))**2.31)+.152*abs(q)**12
  def R(q,y,h=0):return P(u+q*w*.5,v+y,g(q)+h)
  for j in range(-16,16):
   a=j/16;b=(j+1)/16
   quad('frame',R(a,0),R(b,0),R(b,t),R(a,t),l=1)
   quad('wood',R(b,0,-.107),R(a,0,-.107),R(a,t,-.107),R(b,t,-.107))
   for y in [0,t]:
    beam('wood',R(a,y,-.156),R(b,y,-.156),.262,.308,1)
    beam('gold',R(a,y-.118,-.03),R(b,y-.118,-.03),.056,.056)
   beam('led',R(a,-.137,-.242),R(b,-.137,-.242),.033,.047)
   for k in (0,.5):
    q=a+k/16
    tube('trim',R(q,-.173,.003),R(q,t,.003),.065,6,l=0,caps=False)
    tube('veil',R(q,-.176,.003),R(q,-.216,.003),.066,7,l=0)
   if middle and abs(a)<.633:
    beam('wood',R(a,.34,-.056),P(u+a*w*.5,v+.34,6.379),.127,.164)
   elif not middle:
    beam('wood',R(a,.322,-.102),P(u+a*w*.5,v+.322,3.207),.127,.182)
  tube('veil',P(u,v-.408,z+.081),P(u,v+t+.198,z+.081),.147,11,l=0)
  for a in (-1,1):
   beam('wood',R(a,0,-.112),R(a,t,-.112),.22,.268)
   B('wood',u+w*.45*a,v+.41,2.12,.32,.445,4.18,1)
  if middle:
   for s in (-1,1):
    a=u+s*(w*.5-2.16)
    B('wood',a,v+.338,4.944,.598,.513,3.649)
    B('bronze',a,v+.089,4.963,.381,.074,3.47)
    for j in range(7):
     h=3.565+j*.471
     B('led',a,v+.042,h,.252,.069,.396)
     B('light',a,v+.002,h,.188,.032,.351)
   W=w-4.865
   for h in [4.422,6.393]:B('wood',u,v+.218,h,W,.165,.194)
   # Open rectangular fretwork lets the daylight show in from the curtain wall.
   for j in range(21):
    a=u-W*.5+W*j/20
    B('wood',a,v+.258,5.408,.044,.061,1.936)
    for k in range(3):
     h=4.508+k*.581+.234*(j%2)
     if j<20:B('wood',a+W/40,v+.266,h,W/20,.059,.042)
   for h in [4.613,4.941,6.221]:B('wood',u,v+.331,h,W,.077,.039)
   B('wood',u,v+.334,3.846,w-.94,.211,1.086)
   label('成都名小吃',u,v-.162,6.888,4.966,.725,'led')
   for j in range(57):B('oak',u+(.5+j-28.5)*.218,v+.176,3.821,.075,.171,1.08)
  else:
   X=u+(.23 if u<0 else -.72)
   B('wood',X,v+.271,4.341,6.566,.292,2.419)
   for j in range(3):
    a=X+(j-1)*1.891
    B('bronze',a,v+.091,4.486,1.759,.158,1.211)
    B('light',a,v-.005,4.486,1.596,.082,1.031)
    for i in (-2,-.41,0,.41,2):B('wood',a+i*.249,v-.065,4.486,.031,.058,1.013)
    B('wood',a,v-.061,4.53,1.61,.053,.03)
   B('ink',X,v+.078,5.517,3.967,.162,.894)
   label('经典川菜' if u<0 else '中华老字号',X,v-.045,5.51,3.318,.456,'led')
 gable(-12.251,.68,10.86,4.793,6.91,1.62)
 gable(11.417,.68,12.782,4.793,7.084,1.75)
 gable(-.818,-.254,13.806,5.912,8.245,1.363,True)
 for s in (-1,1):
  B('wood',s*17.299,3.072,1.815,.214,5.389,3.627)
  B('wood',s*16.05,2.138,1.731,2.45,3.886,3.434)
  poster(P,B,s*16.038,.125,1.772,1.357,2.473,0,'River' if s<0 else 'Tofu')
 # Continuous visible serving line. Separate high-level title boards and till for each stall.
 B('lightwall',0,4.983,1.789,30.44,.918,3.377)
 B('eggshell',0,4.523,2.192,29.619,.005,2.066)
 B('brushed',0,4.177,.565,29.685,.836,1.121)
 B('porcelain',0,4.131,1.153,29.689,.931,.121)
 for j in range(28):B('grey',0,4.521,1.211+j*.078,30.37,.011,.006)
 for j in range(101):B('grey',(j-50)*.294,4.521,2.234,.006,.017,2.207)
 for i,(t,k) in enumerate([('川味小炒','Snacks'),('重庆小面','Bowls'),('麻婆豆腐','Snacks'),('万胜龙','Bowls'),('钟水饺','Snacks')]):
  u=(i-2)*5.886
  B('ink',u,-.724,3.643,3.03,.172,.682)
  for k1 in (-1,1):B('bronze',u+k1*1.228,-.263,3.628,.093,1.023,.148)
  label(t,u,-.849,3.659,2.407,.421,'led')
  B('wood',u,.854,.575,5.913,.884,1.069)
  B('ivory',u,.402,.569,5.854,.088,.878)
  B('marble',u,.874,1.111,5.909,1.086,.11)
  B('shoplight',u,.347,1.035,5.805,.047,.037)
  B('steel',u,.365,.127,5.858,.067,.109)
  B('led',u,.339,.044,5.815,.053,.023)
  menu(k,u,-.608,2.857,4.458,.639,0,P,B)
  B('shoplight',u,-.597,2.511,4.393,.054,.046)
  B('shoplight',u,3.765,3.263,5.436,.229,.041)
  B('shoplight',u,1.532,3.268,5.54,.162,.036)
  for s in (-1,1):B('brushed',u+s*1.323,-.627,3.218,.038,.056,.298)
  till(P,B,u+1.878,.866,1.169,0)
  drinks(P,u+1.085,.657,1.168,0)
  for j in range(3):
   a=u-2.26+j*.907
   if i in (1,3) and j==0:
    for h in range(4):
     cyl('oak',*P(a,.899,1.175+.134*h),.131,.318,16,l=0)
     cyl('bronze',*P(a,.899,1.261+.134*h),.019,.32,16,l=0)
   elif i==2:
    cyl('steel',*P(a,.849,1.171),.199,.297,14,l=0)
    cyl('brushed',*P(a,.849,1.369),.089,.321,14,.085,0)
    cyl('frame',*P(a,.849,1.456),.044,.057,8,l=0)
   else:
    B('alum',a,.832,1.248,.828,.581,.161)
    B(('clay','green','honey','wine','orange')[(i+j)%5],a,.837,1.336,.743,.494,.041)
   for m in range(5):
    cyl('porcelain',*P(a,4.106,1.221+m*.061),.116,.088,9,.159,0)
  if i%2:
   fridge(P,B,u+1.08,4.319,1.206,0,1.478)
  else:
   B('brushed',u,4.162,2.899,4.462,.661,.527)
   B('light',u,3.854,2.624,4.138,.124,.051)
   for j in range(21):B('frame',u+(j-10)*.189,3.81,2.873,.084,.067,.187)
  for s in (-1,1):
   B('brushed',u+s*2.893,.87,2.218,.069,.063,2.187)
   B('steel',u+s*1.991,-.079,2.99,.03,1.078,.043)
 for i in range(4):
  u=-12.35+i*7.921
  for s in [-1,1]:
   a=u+s*.832
   # Two adjacent dining booths with integrated woven lamps and bistro chairs.
   B('wood',a,-9.312,.253,.677,9.427,.5)
   B('clay',a,-9.312,.523,.649,9.432,.132)
   B('wood',a-s*.314,-9.312,.872,.107,9.35,.809)
   B('leather',a-s*.261,-9.312,.853,.125,9.277,.616)
   B('steel',a-s*.285,-9.312,1.246,.123,9.382,.069)
   for j in range(5):
    v=-5.488-1.899*j;u1=a+1.043*s
    B('steel',u1,v,.093,.583,.717,.112)
    B('trim',u1,v,.412,.118,.108,.682)
    B('oak',u1,v,.759,1.017,1.428,.105)
    B('ivory',u1,v,.809,1.002,1.417,.023)
    B('wood',u1,v-.566,.913,.209,.108,.181)
    B('white',u1,v-.569,1.018,.118,.063,.042)
    if (i+j+s)%4==0:dishes(P,u1-.168,v,.822,0,2)
    for k in (-1,1):
     b=u1+s*.781;c=v+k*.326
     B('wood',b,c,.484,.454,.498,.093)
     for j1 in (-1,1):
      beam('frame',P(b+.237*j1,c-.219,.059),P(b+.193*j1,c-.2,.449),.041)
      beam('frame',P(b+.237*j1,c+.219,.059),P(b+.193*j1,c+.2,.449),.041)
     for t in (-1,1):
      beam('steel',P(b+.181*s,c+.197*t,.466),P(b+.259*s,c+.197*t,.811),.041)
      beam('steel',P(b-.139*s,c+.197*t,.59),P(b+.259*s,c+.197*t,.811),.041)
     B('leather',b+.256*s,c,.834,.061,.487,.203)
   for j in range(4):
    v=-5.663-j*2.413
    B('frame',a-s*.238,v,1.861,.046,.052,1.234)
    B('bronze',a+.456*s,v,2.482,1.465,.048,.058)
    u1=a+s*1.121
    cyl('wood',*P(u1,v,2.26),.218,.038,6,l=0)
    cyl('light',*P(u1,v,1.881),.48,.222,12,.076,0)
    for k in range(8):
     x=sin(k*pi/4);y=cos(k*pi/4)
     beam('bronze',P(u1+.24*x,v+.24*y,1.868),P(u1+.083*x,v+.083*y,2.362),.021)
    cyl('bronze',*P(u1,v,1.888),.029,.232,12,l=0)
    cyl('lamp',*P(u1,v,1.861),.021,.198,9,l=0)
  B('oak',u,-9.312,.571,1.124,9.276,.958)
  for j in range(16):
   v=-4.932-j*.583
   for k in [-1,1]:
    ell('leaf' if j%2 else 'pine',P(u+.173*k,v,1.137),.294,.323,.213,6,3,l=0)
    ell('wine' if j%2 else 'lacquer',P(u+.169*k,v,1.314),.164,.173,.126,5,3,l=0)
  B('brushed',u,-14.063,.538,2.114,.111,.993)
  B('light',u,-14.134,.187,2.047,.041,.036)
 # Timber side kiosk with sloping tile canopy and small display counters.
 for s in [-1,1]:
  u=16.723*s
  B('wood',u,-8.719,.622,1.987,6.547,1.169)
  B('gold',u,-8.719,1.224,2.043,6.564,.067)
  B('wood',u+.87*s,-8.719,1.819,.247,6.543,3.559)
  for j in range(24):
   v=-11.943+j*.28
   beam('wood',P(u+1.084*s,v,3.762),P(u-1.584*s,v,2.965),.285,.119)
   beam('bronze',P(u+1.084*s,v,3.821),P(u-1.584*s,v,3.049),.061,.054)
  B('shoplight',u-1.535*s,-8.713,2.899,.061,6.643,.083)
  for j in range(3):
   v=-10.977+j*2.209
   B('bal',u-.983*s,v,1.544,.044,2.141,.64)
   B('brushed',u-.297*s,v,1.905,1.416,2.168,.064)
   B('light',u-.934*s,v,1.864,.091,2.024,.052)
   for k in range(5):
    cyl('oak',*P(u-.416*s,v+(k-2)*.402,1.259),.142,.179,10,l=0)
    for q in range(3):ell('ivory' if s<0 else 'honey',P(u-.416*s+.084*cos(q*2.09),v+(k-2)*.402+.084*sin(q*2.09),1.403),.081,.081,.092,6,3,l=0)

