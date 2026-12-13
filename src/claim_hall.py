"""Ceiling, column media and cart storage in the T2 baggage reclaim hall."""
from core import *
from terminal import letters
from reclaim import steel
def carts(x,y,r,n):
 # Thin tapering nested rails with shared wheel/basket pitch. Two exposed end carts.
 for i in range(n):
  o=pos((x,y,.028),r,i*.331,0)
  def P(u,v,z):return pos(o,r,u,v,z)
  def B(m,u,v,z,w,d,h):box(m,P(u,v,z),w,d,h,r)
  for s in (-1,1):
   beam('chrome',P(-.251,s*.287,.19),P(-.51,s*.307,1.026),.032)
   beam('brushed',P(-.31,s*.301,.859),P(-.054,s*.282,.843),.035)
   beam('steel',P(-.286,s*.277,.188),P(.256 if i==n-1 else .076,s*.239,.164),.043)
   tube('wheel',P(-.235,s*.306-.032,.102),P(-.235,s*.306+.032,.102),.087,6)
   B('brushed',-.229,s*.31,.177,.136,.058,.047)
  B('brushed',-.274,0,.223,.279,.556,.04)
  B('mesh',-.377,0,.577,.031,.538,.51)
  B('chrome',-.446,0,.744,.039,.591,.044)
  B('chrome',-.514,0,1.011,.04,.702,.031)
  B('rubber',-.517,0,1.029,.034,.512,.04)
  B('frame',-.464,0,.897,.047,.588,.192)
  sign('beltCart',P(-.493,0,.904),.552,.159,r-pi/2,0,'arrivalSign')
  if i==n-1:
   B('brushed',.214,0,.187,.697,.496,.048)
   B('chrome',.541,0,.225,.034,.574,.09)
   for s in [-.067,.067]:
    tube('rubber',P(.441,s-.032,.087),P(.441,s+.032,.087),.079,6)
  if i==0:
   for j in range(8):B('steel',-.418,(j-3.5)*.073,.52,.016,.012,.39)
def stack():
 layer('T2 • Nested luggage trolleys',0)
 for j,y in enumerate((204,252,315,341,407,443,491,533)):
  for k in range(3):
   # Face the main walking lane with the forward wheel away from it.
   carts(173.412,y+k*1.088,0,9-(j+k)%3)
  for w in (-.615,2.801):
   beam('chrome',(172.826,y+w,.72),(177.123,y+w,.72),.053)
   for x in (172.848,177.104):cyl('steel',x,y+w,.042,.721,.041,7)
def pillars():
 layer('T2 • Interior LED columns',0)
 for j,y in enumerate([226,306,450,530]):
  x=177.29
  steel(x,y,5.528)
  box('shadow',(x,y,.277),2.488,2.487,.486)
  box('rubber',(x,y,2.821),2.417,2.417,4.841)
  for k in range(4):
   a=k*pi/2
   o=(x,y,0)
   key=['time','sea','ring','pool'][(k+2*(j%2))%4]
   sign(key,pos(o,a,0,-1.221,2.773),2.396,4.523,a,0,'adLed')
   box('chrome',pos(o,a,0,-1.227,.464),2.461,.034,.074,a)
   if key in ('time','ring'):
    letters('MERIDIAN' if key=='time' else 'LUMIERE',pos(o,a,0,-1.244,1.241),1.645,.177,'ink',a,0,f='timesbd',dep=0)
    letters('CHENGDU',pos(o,a,0,-1.244,1.004),.727,.073,'ink',a,0,f='times',dep=0)
  box('brushed',(x,y,5.257),2.461,2.46,.421)
 for x in (150.515,177.29):
  for y in range(130,626,16):
   if x>166 and (y in (226,306,450,530) or any(abs(y-v)<4.2 for v in (204,252,315,341,407,443,491,533))):continue
   if (x<160 and min(abs(y-a)for a in [148,391,599])<6) or min(abs(y-a)for a in [282,474,378])<3:continue
   steel(x,y,5.72)
def ceiling():
 layer('T2 • Claim hall suspended lattice',0)
 box('grille',((215+146)/2,374,5.895),69,511.96,.155,l=1)
 for x0,x1,c in [(145,157.1,5.463),(169.416,179.19,5.443),(209.17,215.016,5.496)]:
  box('brushed',((x0+x1)/2,374,c+.221),x1-x0,511.96,.421)
  box('ivory',((x0+x1)/2,374,c),x1-x0,511.96,.067)
  for u in (x0+.537,x1-.758):
   for t in range(126,630,16):
    for j in range(3):box('trim',(u+j*.088,t,c-.037),.032,12.35,.014)
  for v in range(118,631,4):box('greyblue',((x0+x1)/2,v,c-.036),x1-x0,.015,.013)
 # Paired spot modules along the suspended panels, no intersections with the escalator wells.
 for x in np.arange(148.18,215,3.73):
  h=5.76 if (157.1<x<169.416 or 179.19<x<209.17) else 5.38
  for y in np.arange(120,630,4):
   plate('frame',(x,y,h+.031),.46,.22,T=(0,-1,0))
   for s in [-1,1]:
    u=x+.108*s
    pts=[(u+.084*cos(t),y+.084*sin(t),h+.018)for t in (0,-pi/3,-2*pi/3,-pi,-4*pi/3,-5*pi/3)]
    quad('downlight',*pts[:4])
    quad('downlight',pts[3],pts[4],pts[5],pts[0])
 for y in range(126,631,16):
  for x0,x1 in ((157.1,169.416),(179.19,209.17)):
   box('frame',((x0+x1)/2,y,5.794),x1-x0,.047,.043)
 # Ceiling break and recessed panels at the E transfer corridor.
 for y in (184.52,372.51,562.162):
  box('alum',(191.849,y,5.626),34.617,.747,.387)
  box('cool',(191.849,y+.36,5.425),34.63,.057,.021)
def guide():
 layer('T2 • Claim gallery direction',0)
 for x in [161.613,181.136]:
  for i,y in enumerate((167,236,334,363,405,429,520,581)):
   if x>178 and y in (334,405):continue
   panel('town' if i in (1,2,5,6) else 'claim',(x,y,3.583),4.774,.884,0,.16,0,two=True)
   for j in (-1,1):cyl('steel',x+2.107*j,y,4.003,1.817,.037,6)
 # Polished dark borders inlaid in light granite.
 for u in (157.224,169.247,179.458,209.1):
  box('porphyry',(u,374,.041),.236,511.8,.013)
def make():
 ceiling();pillars();stack();guide()
