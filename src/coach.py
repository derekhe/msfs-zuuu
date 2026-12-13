"""Low-floor, double-sided shuttle for the apron transfer stops."""
from core import *
def shuttle(o,r,opened=True,route=None):
 def P(*a):return pos(o,r,*a)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 def L(m,a,b,d,l=0):beam(m,P(*a),P(*b),d,l=l)
 for m,z,w,d,h,l in [('trim',.238,13.12,2.97,.278,1),('epoxy',.411,13.539,3.034,.075,1),('white',2.988,13.553,3.108,.202,1),('pearl',3.126,13.336,2.963,.133,1),('steel',3.252,9.617,1.803,.216,1)]:
  B(m,0,0,z,w,d,h,l)
 for k in [-1,1]:
  B('white',3.717*k,0,3.332,2.781,1.943,.33)
  for j in [-1,1]:
   q=P(3.72*k,.436*j,3.512)
   cyl('rubber',*q,.046,.373,12)
   for i in range(4):box('steel',add(q,(0,0,.062)),.727,.039,.027,r+pi*i/4)
  for i in range(4):
   x=1.1*k+i*.361*k
   B('trim',x,0,3.395,.233,1.576,.032)
  # Low split windshield and black mask
  B('porcelain',6.698*k,0,.769,.162,3.119,.884,1)
  B('aqua',6.807*k,0,.694,.079,2.803,.232)
  B('tinted',6.693*k,0,2.016,.047,3.02,1.996,1)
  B('ink',6.699*k,0,2.723,.18,3.071,.524,1)
  B('frame',6.644*k,0,.974,.359,3.07,.184,1)
  B('rubber',6.716*k,0,.274,.242,3.092,.26)
  B('ink',6.836*k,0,.513,.086,.681,.29)
  B('waygold',6.886*k,0,.513,.026,.55,.173)
  panel('boardBus' if route else 'satdoor' if k>0 else 'satbus',P(6.824*k,0,2.724),1.869,.339,r+pi*.5*k,.052,0)
  for s in [-1,1]:
   L('ink',(6.746*k,.283*s,1.033),(6.746*k,1.215*s,1.382),.046)
   L('rubber',(6.732*k,.944*s,1.183),(6.732*k,1.375*s,1.664),.062)
   B('rubber',6.786*k,1.17*s,.633,.095,.461,.463)
   for u in [-1,1]:
    tube('cool' if k>0 else 'red',P(6.823*k,1.168*s,.633+u*.11),P(6.858*k,1.168*s,.633+u*.11),.087,8,l=0)
   B('orange',6.834*k,1.333*s,.642,.039,.059,.26)
   B('white',6.691*k,1.479*s,1.79,.203,.214,2.316,1)
   if k==1:
    L('rubber',(6.49,1.487*s,2.693),(6.953,1.858*s,2.784),.083)
    B('ink',6.956,1.859*s,2.429,.153,.276,.66)
    B('chrome',6.868,1.859*s,2.428,.036,.223,.555)
   # Front and rear hub. Arch includes a black rubber cove and a return over the wheel.
   a=3.957*k
   B('pearl',a,s*1.077,.766,1.405,.861,.725,1)
   tube('ink',P(a,s*1.35,.523),P(a,s*1.546,.523),.621,16,l=1)
   tube('rubber',P(a,s*1.146,.484),P(a,s*1.595,.484),.512,16,l=1)
   tube('alum',P(a,s*1.59,.484),P(a,s*1.62,.484),.313,16)
   tube('frame',P(a,s*1.614,.484),P(a,s*1.645,.484),.231,12)
   tube('silver',P(a,s*1.638,.484),P(a,s*1.679,.484),.147,12)
   for j in range(8):
    A=j*pi*.25
    tube('alum',P(a+.18*cos(A),s*1.636,.484+.18*sin(A)),P(a+.18*cos(A),s*1.671,.484+.18*sin(A)),.025,5)
   B('leather',a,s*1.178,1.22,1.377,.537,.139)
   B('greyblue',a,s*1.401,1.51,1.376,.09,.561)
 B('frame',6.081,0,1.094,.833,2.914,.512,1)
 B('greyblue',5.788,.718,1.401,.211,.546,1.336)
 for s in [-1,1]:
  y=1.528*s
  B('ink',0,y,2.733,13.406,.092,.365,1)
  B('aqua',0,y*1.029,2.964,13.308,.083,.094,1)
  for a,b in [(-6.636,-6.161),(-4.71,-.776),(.776,4.71),(6.161,6.654)]:
   X=(a+b)/2
   B('white',X,y,.762,b-a,.099,.924,1)
   B('aqua',X,y*1.027,.794,b-a,.051,.387,1)
   B('silver',X,y*1.027,.421,b-a,.043,.069)
   B('ink',X,y,1.143,b-a,.157,.229,1)
   B('tinted',X,y,1.924,b-a,.049,1.429,1)
   B('blackglass',X,y,2.412,b-a,.083,.065,0)
   for i in range(4):B('ink',a+i*(b-a)/3,y,1.82,.083,.149,1.698,1)
   if b-a>1.2:
    B('brushed',X,s*1.276,1.533,b-a,.05,.057)
    for j in [-1,1]:
     B('yellow',X+j*.821,s*1.187,1.548,.049,.049,2.224)
     B('led',X+j*1.734,s*1.58,.475,.128,.043,.081)
    if X>0:panel('boardBus' if route else 'satbus',P(2.217,s*1.607,.773),2.195,.423,r+(pi if s>0 else 0),.047,0)
    else:panel('boardBus' if route else 'satdoor',P(-2.137,s*1.607,.773),2.125,.423,r+(pi if s>0 else 0),.047,0)
  for a in [-5.43,0,5.43]:
   for t in [-1,1]:
    b=a+t*(1.086 if opened and s==-1 and a==0 else .357)
    yy=y+(s*.126 if abs(b-a)>1 else 0)
    B('trim',b,yy,.712,.719,.089,.812,1)
    B('shop',b,yy,1.761,.656,.072,1.619)
    for j in [-1,1]:B('rubber',b+j*.321,yy,1.464,.082,.134,2.338,1)
    B('brushed',b,yy,1.041,.661,.106,.074)
    B('yellow',b,yy*1.032,.408,.618,.039,.049)
   B('alum',a,y,.297,1.5,.324,.118)
  B('cool',0,s*.921,2.866,12.215,.076,.042)
  B('yellow',0,s*.823,2.462,11.923,.052,.052)
 for j in range(4):
  B('hot',6.69-j*4.446,0,3.242,.133,.149,.082)
