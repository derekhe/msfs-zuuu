"""Modular visual estimates for maintenance buildings. None are operational data."""
from precinct import *
def roofsteel(q,H,z,style):
 a,b,w,d=q.a,q.b,q.w,q.d;P,B,beam=q.P,q.B,q.beam
 layer('Long-span steel | roof structure')
 top=z+1.92
 B('zinc',0,0,H-.12,w+.74,d+.43,.28,2)
 B('shingle',0,0,H-.413,w+.61,d+.6,.29,1)
 B('vent',0,.7,H+.26,w*.042,d*.88,.54,1)
 # Exposed trusses are visible through the sliding door opening.
 panels=2*max(5,round(w/14))
 for i in range(1,round(d/12)+1):
  y=-b+(i-.42)*d/round(d/12)
  for h in (top,H-.86):B('grey',0,y,h,w-.52,.342,.329)
  B('frame',0,y,top-.273,w-.98,.223,.197)
  for j in range(panels):
   x=(j/panels-.5)*(w-1)
   h1,h2=([top,H-.83] if j%2 else [H-.83,top])
   beam('silver',(x,y,h1),(x+(w-1)/panels,y,h2),.156,.156)
   if j%2==1:
    B('steel',x,y,top-.72,.053,.053,.897)
    B('frame',x,y,top-1.205,.742,.742,.142)
    B('cool',x,y,top-1.287,.63,.63,.025)
   if i%2==1 and j%6==3:q.lamp(x,y,top-1.47,32)
  for j in range(2):
   X=(j-.5)*w*.51
   B('steel',X,y,H+.105,w*.376,2.42,.287,1)
   B('sky',X,y,H+.26,w*.363,2.083,.051,1)
   for k in range(1,6):B('silver',X+(k-3)*w*.062,y,H+.291,.069,2.12,.055)
 for t in [-1,1]:
  B('blue' if style=='sm' else 'steel',t*(a-2.21),0,z-.423,.416,d,.704)
  B('steel',t*(a-2.21),0,z-.023,.067,d,.101)
  for k in range(round(d/21)):
   y=(k+.5)*d/round(d/21)-b
   B('trim',t*(a-3.44),y,H+.259,1.817,2.16,.68,1)
   cyl('frame',*P(t*(a-3.44),y,H+.578),.22,.824,9,l=0)
   cyl('alum',*P(t*(a-3.44),y,H+.799),.095,.512,9,l=0)
 # Suspended service rail and bridge trolley.
 Y=b*.47
 for s in [-1,1]:
  B('clay',0,Y+s*1.4,z-.76,w-2.835,.56,.943)
  for t in [-1,1]:B('honey',0,Y+s*1.4,z-.76+t*.48,w-2.777,.712,.122)
 B('waygold',-.19*w,Y,z-1.52,4.26,4.76,.746)
 for x in [-.19*w-.23,-.19*w+.23]:B('trim',x,Y,z-2.52,.041,.041,1.58)
 B('yellow',-.19*w,Y,z-3.27,.746,.329,.446)
def walls(q,H,z,style):
 a,b,w,d=q.a,q.b,q.w,q.d;P,B,beam=q.P,q.B,q.beam
 layer('Skylight ribbon and bays',2)
 SM=style=='sm';blue='facadeblue' if SM else 'trim' if style=='west' else 'bluedoor'
 bottom=z*.413
 for s in [-1,1]:
  x=s*a
  B('workshop',x,0,(bottom-1.8)/2,.483,d,bottom+1.8,2)
  B('concrete',x,0,.44,.561,d,1.4,1)
  B('wiredglass',x,0,(z+bottom)*.5,.11,d,z-bottom,1)
  B('workshop',x,0,(H+z)/2,.44,d,H-z,2)
  B(blue,x+s*.242,0,H-2.62,.104,d-.665,3.83 if SM else .809,2)
  for j in (0,1,2,3):
   B('steel',x,0,bottom+(z-bottom)*j/3,.269,d,.128,0)
  if SM:B(blue,x+s*.27,0,z+.112,.117,d,.882,2)
  n=round(d/10)
  for i in range(n+1):
   y=((i/n)-.5)*d
   B('porcelain',x,y,H/2,.891,.763,H,1)
   B('chrome',x+s*.461,y,H*.467,.099,.12,H*.94,0)
   B('steel',x-s*.752,y,z/2,.456,.516,z,0)
   if i<n:
    for j in range(1,5):B('alum',x,y+j*d/n/5,(z+bottom)*.5,.151,.083,z-bottom)
    if i in (1,n-2):
     yy=y+d/n*.5
     B('steel',x+s*.258,yy,1.726,.154,2.403,3.497,1)
     B('bluedoor',x+s*.373,yy,1.647,.154,2.176,3.23,0)
     B('silver',x+s*.922,yy,3.451,1.62,3.32,.129,0)
     B('light',x+s*.91,yy,3.36,.176,1.365,.042,0)
 B('workshop',0,b,(H-1.5)*.5,w,.414,H+1.5,2)
 B(blue,0,b+.26,H-2.19,w,.17,1.224,1)
 n=round(w/8.81)
 for i in range(n):
  x=(i+.5-n/2)*w/n
  B('frame',x,b-.246,z*.69,w/n-.68,.171,z*.434)
  B('curtain',x,b-.361,z*.69,w/n-.91,.095,z*.408)
  B('steel',x,b-.64,3.04,w/n-.67,1.005,6.016)
  B('white',x,b-.78,3.083,w/n-1.14,1.07,5.72)
  if i%3==2:
   B('vent',x,b-1.345,3.61,4.73,.125,2.62)
   continue
  B('bluedoor',x,b-1.345,2.23,3.284,.135,4.3)
  B('light',x,b-1.641,4.443,2.52,.297,.167)
  for s in [-1,1]:B('blackglass',x+s*.829,b-1.431,2.779,1.338,.097,1.22)
def sliding(q,x,y,W,H,style,lite=False):
 B,P,beam=q.B,q.P,q.beam
 # One independently stacked translucent door leaf; rigid X bracing remains inboard.
 sm=style=='sm'
 B('wiredglass',x,y,H*.513,W-.136,.059,H*.953,1)
 B('workshop',x,y-.018,.643,W,.139,1.296,1)
 B('bluedoor' if sm else 'steel',x,y-.133,.287,W,.116,.255,1)
 n=round(W/1.842);d=round((H-1.26)/2.684)
 for j in range(n+1):
  a=x+(j/n-.5)*W
  B('pearl' if not sm else 'grey',a,y,(H+.08)/2,.203 if j%n==0 else .069,.279 if j%n==0 else .183,H-.02,1 if j%n==0 else 0)
 for k in range(d+1):B('alum',x,y,(H-1.34)*k/d+1.282,W,.174,.116,0)
 for j in (-1,1):
  beam('chalk',(x+j*(W*.5-.1),y+.217,1.19),(x-j*(W*.5-.1),y+.217,H-.176),.123,.097)
  if not lite:B('frame',x+j*W*.432,y-.159,1.184,.088,.087,1.32)
  B('rubber',x+j*W*.328,y,.164,.586,.494,.262)
def front(q,H,z,style,doors,openness,sign):
 a,b,w,d=q.a,q.b,q.w,q.d;P,B,beam=q.P,q.B,q.beam
 sm=style=='sm'
 layer('Hangar doors | telescoping leaves and rails',1)
 c=a-3.11
 B('workshop',0,-b+.331,(H+z)/2,w,1.521,H-z,2)
 for j in (-1,1):
  B('workshop',j*(a-1.488),-b+.36,z/2,3.22,1.43,z+.684,2)
  B('trim',j*(a-2.934),-b+.29,(z-1)*.5,.381,2.581,z+1.23,1)
  B('frame',j*(a-1.488),-b-.401,4.41,3.248,.114,8.84,1)
  for i in (-1,1):
   x=j*(a-1.548)+i*.902
   cyl('honey',*P(x,-b-1.39,.101),1.129,.116,8,l=0)
   for v in [.376,.838]:cyl('rubber',*P(x,-b-1.39,v),.189,.119,8,l=0)
  B('hot',j*(a-.53),-b,H+.432,.271,.186,.267,1)
 B('trim',0,-b-.131,z,w+.53,1.271,.32,1)
 B('veil',0,-b+.322,z-.432,2*c,1.417,.319,1)
 N=2*round(max(4,w/doors/10)/2)
 bay=(2*c)/doors
 for i in range(doors):
  center=(i+.5-doors/2)*bay
  if i>0:B('steel',center-bay/2,-b+.276,z/2,.841,1.644,z,1)
  W=(bay-.83)/N;ratio=openness[i]
  for j in range(N//2):
   y=-b+.063+(.369*j)
   B('steel',center,y,.177,bay,.126,.068)
   for s in [-1,1]:
    x=center+s*((bay-.83)/2-W*(.5+j*(1-ratio)))
    sliding(q,x,y,W-.044,z-.61,style,ratio>.8 and j>0)
  # Lead-in guide on the hangar floor, terminating well short of the back wall
  B('waygold',center,-b*.306,.177,.158,1.38*b,.018)
  for j in range(3):B('yellow',center,b*(.193+j*.083),.18,2.51,.132,.017)
  for s in [-1,1]:B('paint',center+s*(bay*.5-1.72),0,.175,.153,d-3,.018)
  if not sm:
   B('bluedoor',center+bay*.427,-b-.662,z+1.039,2.071,.133,1.616,1)
   q.word(str(i+1).zfill(2),center+bay*.427,-b-.737,z+1.083,1.612,1.131,'eggshell',font='arialbd')
 if sm:
  # SMECO's two-tone raised parapet and deep blue sign board
  B('workshop',0,-b,H+.657,w*.719,1.13,1.389,2)
  B('facadeblue',0,-b-.69,(H+z)*.5-.137,w-1.47,.201,H-z-1.07,2)
  B('facadeblue',0,-b-.716,H-.051,w*.705,.211,1.872,2)
  B('bluedoor',0,-b-.483,z+.068,w+.53,.634,.549,1)
  if sign:q.word('四川维修',0,-b-.932,(H+z)/2+.129,min(35.4,w*.456),min(4.92,H-z-1.97),'pearl',l=1,font='simhei',dep=.124)
 else:
  band=3.04 if H>22 else 1.913
  B('dockglass',0,-b-.614,z+(H-z)*.364,w-.95,.166,band,2)
  for h in [-1,0,1]:B('steel',0,-b-.713,z+(H-z)*.364+h*band*.5,w-1,.079,.066,1)
  n=round(w/2.441)
  for i in range(n+1):B('frame',(i/n-.5)*(w-.95),-b-.724,z+(H-z)*.364,.066,.08,band)
  if sign:
   size=min(46,w*.38);h=z+(H-z)*.767
   q.word('北京飞机维修工程有限公司',-a+size*.5+3,-b-.569,h+.332,size,min(2.27,(H-z)*.195),'ink',l=1)
   q.word('Aircraft Maintenance and Engineering Corporation',-a+size*.5+3,-b-.559,h-1.42,size,.732,'ink',font='arialbd',dep=.075)
 for i in range(max(1,round(w/37))):
  x=((i+.5)/round(w/37)-.5)*w
  B('frame',x,-b,H+.282,2.729,.198,.163)
  for s in [-1,0,1]:
   B('grey',x+.82*s,-b,H+.576,.661,.217,.53)
   B('light',x+.82*s,-b-.143,H+.576,.565,.063,.431)
  B('cool',x,-b-.526,z-.161,2.11,.522,.051)
  q.lamp(x,-b-1.11,z-.474,66)
def hall(q,style,H,z,n,opening,sign=False):
 q.place(H,'shingle','greyblue','hangar')
 layer('Maintenance deck',2)
 q.B('concrete',0,0,-.91,q.w+.46,q.d+1.51,2.06,2)
 q.B('epoxy',0,0,.145,q.w,q.d,.043,1)
 q.plank('walkdeck',0,0,.165,q.w-.58,q.d,1)
 walls(q,H,z,style)
 roofsteel(q,H,z,style)
 front(q,H,z,style,n,opening,sign)
 service(q,n)

def staging(q,x,y,ht,double=False):
 # Freestanding movable maintenance access platform with a stair and guard tubes.
 P,B=q.P,q.B
 w=6.46 if double else 3.74
 X=x+w*.5;x0=x-w*.5
 s='honey';gl='silver'
 B('trim',x,y,.521,w+.21,2.12,.287)
 B('frame',x,y,ht,w+.077,2.243,.17)
 B('silver',x,y,ht+.094,w,2.158,.06)
 for j in [-1,1]:
  Y=y+j*1.046
  for a in [x0,x,X]:
   B(s,a,Y,(ht+1.148)/2+.171,.099,.099,ht+.842)
   u=P(a,Y,.378)
   tube('rubber',add(u,(0,0,0)),pos(u,q.r,0,.219*j),.261,8,l=0)
   tube('steel',pos(u,q.r,0,.219*j),pos(u,q.r,0,.241*j),.127,8,l=0)
  for a in (x0,x):q.beam(gl,(a,Y,.646),(a+w/2,Y,ht-.2),.086)
  for z in [ht+.612,ht+1.15]:B(s,x,Y,z,w,.068,.069)
  for z in [ht+.61,ht+1.14]:B(s,x0,y,z,.076,2.147,.077)
  q.beam('steel',(X,y+j*.61,ht-.043),(X+ht*.82,y+j*.61,.193),.086)
  q.beam(s,(X,y+j*.61,ht+1.15),(X+ht*.82,y+j*.61,1.43),.071)
  for a in (X,X+ht*.82):B(s,a,y+j*.61,(ht if a==X else .35)+.531,.074,.074,1.228)
 n=max(7,round(ht/.253))
 for j in range(n):
  ratio=(j+.5)/n;B('alum',X+ratio*ht*.817,y,(ht-.261)*(1-ratio)+.193,.299,1.37,.075)
def cart(q,x,y,shade='red'):
 B,P=q.B,q.P
 B(shade,x,y,.921,1.246,.76,1.021)
 B('rubber',x,y,1.454,1.321,.823,.092)
 B('silver',x,y,.416,1.278,.812,.14)
 for j in range(5):
  B('trim',x,y-.381,.579+j*.177,1.071,.04,.145)
  B('chrome',x,y-.424,.629+j*.177,1.049,.04,.032)
 for i in [-1,1]:
  for j in [-1,1]:q.tube('rubber',(x+i*.46,y+j*.352,.261),(x+i*.46,y+j*.235,.261),.115,7)
def service(q,n):
 layer('Service platforms and mobile tools',0)
 for i in range(n):
  w=(q.w-6.22)/n;a=-q.a+3.17+w*i;b=a+w;y=q.b*.48
  staging(q,a+9.19,y,4.83,i%2==0)
  staging(q,b-12.18,y-8,3.26)
  cart(q,a+14.83,y-1.63);cart(q,b-6.83,y-6.67,'bluedoor')
  if q.name in ('MRO-North','MRO-East'):
   staging(q,b-10.91,-q.b+11.63,4.68)
   cart(q,b-7.838,-q.b+8.7,'bluedoor')
   for s in (-1,1):
    x=(a+b)/2+s*min(w*.271,22)
    q.B('yellow',x,0,.165,.103,q.d-1,.037)
    for k in range(6):
     Y=-q.b+2.4+k*2.127
     q.beam('waygold',(x,Y,.192),(x+s*1.98,Y+2.046,.192),.125,.024)
   for j in [-1,0,1]:
    xx=a+7.53+j*2.23
    q.B('wood',xx,-q.b+6.24,.277,1.74,1.266,.233)
    q.B(['steel','bronze','lightwall'][j],xx,-q.b+6.24,1.17,1.66,1.19,1.58)
    for s in [-1,1]:q.B('trim',xx+s*.55,-q.b+6.24,1.173,.065,1.222,1.62)

