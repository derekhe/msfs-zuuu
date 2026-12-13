"""Permanent equipment, pier cladding and stand-side scale cues. No taxi surface objects."""
from core import *
from terminal import T2,letters
from gateplan import STANDS as standpos

def carts(o,r,count=3):
 # Nested baggage dollies parked at the foot of the buildings.
 def P(*a):return pos(o,r,*a)
 def B(m,x,y,z,w,d,h):box(m,P(x,y,z),w,d,h,r)
 for j in range(count):
  x=(j-(count-1)/2)*3.51
  B('trim',x,0,.39,2.99,1.5,.126)
  B('yellow',x,0,.515,3.09,1.58,.124)
  B('steel',x,0,.618,2.9,1.42,.081)
  B('blue' if j%3==1 else 'brushed',x,0,1.764,3.06,1.57,.104)
  for s in [-1,1]:
   B('silver',x+1.42*s,0,1.16,.082,1.53,1.13)
   for i in (-1,1):
    A=P(x+1.05*i,s*.697,.237)
    tube('rubber',pos(A,r,0,-.101),pos(A,r,0,.101),.242,9)
    tube('greyblue',pos(A,r,0,.111*s),pos(A,r,0,.131*s),.131,9)
    B('orange',x+1.31*i,.807*s,.514,.21,.04,.084)
    B('steel',x+1.46*i,.718*s,1.137,.075,.077,1.14)
   if j%3==1:
    B('navy',x,.714*s,1.225,2.78,.061,.987)
    for i in range(8):B('indigo',x+1.20-i*.34,.753*s,1.23,.051,.029,1.007)
   else:
    B('yellow',x,.75*s,1.05,2.88,.053,.067)
    for i in (-1,0,1):B('frame',x+1.31*i,s*.751,.819,.063,.054,.443)
   if j>0:beam('steel',P(x-1.49,.61*s,.424),P(x-2.03,0,.427),.075)
def service(o,r,kind):
 def P(*a):return pos(o,r,*a)
 def B(m,x,y,z,w,d,h):box(m,P(x,y,z),w,d,h,r)
 B('concrete',0,.0,.104,3.76,1.29,.229)
 B('lightwall',0,0,1.57,3.37,.94,2.81)
 B('brushed',0,0,3.07,3.56,1.1,.22)
 B('vent',-.684,-.5,1.69,1.86,.11,1.99)
 B('metalblue',1.02,-.502,1.61,1.033,.082,2.48)
 B('ink',1.03,-.566,1.83,.57,.04,.446)
 B('chrome',1.34,-.576,1.32,.069,.052,.336)
 for k in range(4):B('silver',-.682,-.587,.971+k*.446,1.93,.044,.055)
 for k in (-1,1):
  a=P(k*1.96,-.63,0)
  for i in range(5):cyl('yellow' if i%2==0 else 'shadow',*add(a,(0,0,.212*i)),.215,.123,8)
 if kind:
  for s in (-1,1):
   tube('brushed',P(2.35,s*.17,.12),P(2.35,s*.17,3.56),.106,7)
  B('red',2.35,0,1.31,.41,.71,.57)
  B('white',2.35,-.363,1.31,.26,.033,.26)
def roots(gates):
 # The stairs are attached to the fixed cabin. Nothing here reaches the hinged tunnel.
 for n,(q,r,distance) in sorted(gates.items()):
  T=1 if n<126 else 2
  H=6.3 if n<129 else 8.4
  asset('T%d-Gates'%T,1)
  layer('Fixed tunnel detailing',0)
  def P(x,y,z):return pos((*q,0),r,x,y,z)
  def B(m,x,y,z,w,d,h):box(m,P(x,y,z),w,d,h,r)
  if n in (169,171,173,175):continue
  from standdata import EXTERIOR_ID
  B('brushed',.961,0,H+1.24,.38,.295,2.7)
  B('ink',1.843,0,H+1.429,.13,1.471,1.324)
  for j in (-1,1):B('led',1.919,.514*j,H+1.52,.05,.073,.538)
  panel(EXTERIOR_ID[n],P(1.937,0,H+1.485),.914,.53,r+pi/2,.039,0)
  B('steel',1.896,0,H+.705,.22,1.552,.126)
  # Alternate wall fittings with room to spare around the stock jetway ends.
  if n not in [101,104,105,108,112,113,114,121,122,123,126,127,128,130,131,132,134,135,136,145,146,147,149,150,151,160,161,162,164,165,166,175,176,177]:
   p=P(1.22,11.73,.049)
   if min(dist(p[:2],v) for v in standpos.values())>23:
    service(p,r+pi/2,n%2)
    if n in [102,106,109,116,119,124,129,137,140,144,152,155,159,167,171,173]:
     carts(P(2.42,-15.94,.026),r+pi/2,3)
def endcaps():
 for name,y in [('T2-D',756),('T2-E',378),('T2-F',0),('T2-F-East',1.5)]:
  east=name.endswith('East')
  xe=385 if east else -65.8;r=pi/2 if east else -pi/2
  asset(name);layer('Pier end mullions',0)
  def P(u,v,h):return pos((xe,y,0),r,u,v,h)
  def B(m,x,y,z,w,d,h):box(m,P(x,y,z),w,d,h,r)
  W=24.77 if east else 30.92
  def crown(u):return 14.14+12.09*(sqrt(1-.885*u*u)-sqrt(.115))/(1-sqrt(.115))
  for j in range(-9,9):
   u=j/9;v=(j+1)/9
   a=(j+.5)*W/9
   h=.5*(crown(u)+crown(v))-1.044
   # Closely spaced vertical silicone joints give the broad curtain wall a dark reflectance.
   beam('trim',P(a,-.14,11.646 if abs(abs(a)-(11.7 if east else 14.7))<1.94 else 8.87),P(a,-.14,h),.073,.072)
   for d in (1.75,2.92):
    beam('alum',P(u*W,-d,crown(u)+.105),P(v*W,-d,crown(v)+.105),.091)
   for k in (0,.5):
    b=(j+k)*W/9
    if abs(abs(b)-(11.7 if east else 14.7))<2.287:continue
    B('brushed',b,-1.42,8.31,.13,1.22,.093)
   if j%2==0:
    for s in (-1,1):
     z1=crown(u)-1.17
     beam('trim',P(u*W,-3.48,z1),P(u*W,-2.2,z1+.18),.103,.18)
  for i in range(3):
   B('brushed',0,-.724,7.74-i*.17,2*W-.6,.41,.084)
  for s in (-1,1):
   for a in (W*.30,W*.83):
    p=P(s*a,-1.01,-.6)
    cyl('concrete',*p,8.61,.43,10)
    for i in range(4):cyl('yellow' if i%2==0 else 'rubber',p[0],p[1],.28+i*.23,.23,.444,10)
   for i in range(3):
    d=s*(W-2.71-i*3.4)
    B('brushed',d,-.63,6.037,3.38,.36,1.97)
    B('blackglass',d,-.846,6.03,3.28,.17,1.76)
    for k in [-1,0,1]:B('alum',d+k*1.08,-.942,6.07,.068,.1,1.81)
   # Articulated arch-foot drains and shallow gutter caps.
   for z in [1.4,4.5,6.9,9.5,12.18]:B('brushed',s*(W-.59),-.15,z,.41,.43,.18)
   beam('silver',P(s*(W-.613),-.231,.01),P(s*(W-.61),-.231,13.45),.214)
def exterior(gates):
 roots(gates);endcaps()

def tower_skin():
 asset('South-Tower')
 layer('Wraparound fluted shaft',1)
 x,y=224.5,89.7
 ring=[(3,7.5),(10,6.45),(52,6.45),(58,6.63),(61,6.97),(65,7.55),(69,8.54),(73,9.72),(77,11.14),(78.2,11.5)]
 def radius(h):return float(np.interp(h,*zip(*ring)))
 for z in np.arange(8,76.4,1.826):
  cyl('silver',x,y,z,.088,radius(z)+.132,32,l=0,caps=False)
 for i in range(32):
  a=i*tau/32
  def v(t,h):return (x+cos(t)*(radius(h)+.09),y+sin(t)*(radius(h)+.09),h)
  for z,Z in zip([10,52,58,61,65,69,73],[52,58,61,65,69,73,77]):
   beam('alum',v(a,z),v(a,Z),.096,.092,l=0)
  if i%2==1:
   for z,h in [(52,.68),(64,1.62),(70,1.24)]:
    b=a+.091
    quad('tinted',v(a,z),v(b,z),v(b,z+h),v(a,z+h))
  cyl('pearl',x,y,78.71,.22,11.7,32,l=1,caps=False) if not i else None
  if i%2==0:
   for z in (79.27,80.07,86.03):
    r=10.66
    beam('silver',(x+r*cos(a),y+r*sin(a),z),(x+r*cos(a+pi/8),y+r*sin(a+pi/8),z),.107,l=0)
  beam('alum',(x+10.65*cos(a),y+10.65*sin(a),78.88),(x+10.65*cos(a),y+10.65*sin(a),80.07),.087,l=0)
 for z,w in [(78.9,11.42),(79.52,10.67),(85.79,10.66)]:
  cyl('white',x,y,z,.21,w,32,l=1,caps=False)
 cyl('blackglass',x,y,73.94,2.56,10.22,32,11.29,l=1,caps=False)
 for j in range(32):
  a=j*pi/16
  beam('alum',(x+10.21*cos(a),y+10.21*sin(a),73.94),(x+11.38*cos(a),y+11.38*sin(a),76.64),.176,l=0)
 for z in (1.7,4.9,8.51):
  for j in range(14):box('blackglass',(x-29+j*2.1,y-21.13,z),1.94,.16,.88,l=0)
 for j in range(8):box('frame',(x-29+j*4.21,y-21.29,4.14),.212,.28,8.33,l=1)

def roof_trims():
 # Central bamboo leaf arches, paired drainage slots, curved crown service rails.
 asset('T2-Hall')
 layer('Leaf edges and rain channels',1)
 for k in range(16):
  y=134+k*32
  def half(x):return 14.9-1.0*sin(pi*(x-145)/152)**2-10.6*max(0,(x-227)/68)**1.62
  def P(x,u,d):return (x,y+u*half(x),T2(x)-.26*u*u+d)
  for j in range(30):
   x=145+5*j
   for s in (-1,1):
    beam('silver',P(x,.91*s,.063),P(x+5,.91*s,.063),.14,.112,l=0)
    if j%2==0:
     beam('alum',P(x,.84*s,.07),P(x,1.012*s,.07),.104,l=0)
    if j%5==3 and j<22:
     a=P(x,.928*s,.21)
     box('brushed',a,1.63,.86,.377,l=0)
     box('white',add(a,(0,0,.21)),1.78,.99,.13,l=0)
   if j in (5,20):
    for s in (-1,1):
     beam('alum',P(x,s*.32,.18),P(x,s*.84,.18),.095,l=0)
     beam('silver',P(x+1,s*.32,.19),P(x+1,s*.84,.19),.095,l=0)
  # Cross-lane bracing ahead of the glass landside wall.
  for s in (-1,1):
   for X in (250,260,270,280):
    a=P(X,s,-.78);b=P(X+10,s,-.78);c=P(X+5,s,-2.45)
    for u,v in ((a,c),(c,b)):beam('alum',u,v,.173,l=0)
    beam('pearl',P(X,s,-2.45),P(X+10,s,-2.45),.19,l=0)
   cyl('brushed',295,y+2.61*s,8.53,1.53,.24,9,l=1)
   cyl('halo',295,y+2.61*s,10.06,.19,.25,9,l=0)
  # Alternating vents at the junction with the centre spine
  for j in [-1,1]:
   box('white',(143.21,y+6.32*j,19.31),2.54,4.15,.62,l=1)
   box('vent',(143.21,y+6.32*j,19.65),2.18,3.86,.11,l=0)
   for i in range(3):box('silver',(143.21,y+6.32*j-1.34+i*1.35,19.73),2.27,.062,.084,l=0)
 asset('T1-Hall')
 from terminal import T1
 layer('Crown seams and overhangs',1)
 for y in (1254,1575):
  s=1 if y==1575 else -1
  for i in range(35):
   x=49+3*i
   a,b=(x,y+s*.65,T1(x)-1.05),(x+3,y+s*.65,T1(x+3)-1.05)
   beam('bronze',a,b,.104,.154,l=0)
 for j in range(10):
  y=1263+32*j
  for s in [-1,1]:
   x=149.22
   beam('white',(130.93,y+s*10,T1(131)-1.2),(152.96,y+s*10,T1(153)-1.11),.217,.43,l=1)
   beam('white',(131,y+s*10,T1(131)-2.62),(146.86,y+s*10,T1(147)-1.4),.17,.24,l=1)

