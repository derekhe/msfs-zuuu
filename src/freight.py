"""International freight transfer shed, additional handling centres and east sorting hub.
Aerial placement estimated around mapped OSM buildings. Not for real operations."""
from precinct import *
from cargokit import train,truck,container,lading
def curtain_door(q,x,y,W,H,z,idx,s=-1,opened=False):
 B,P=q.B,q.P
 for j in [-1,1]:
  B('frame',x+j*W/2,y,H/2+z,.286,.438,H+.063,1)
  a=x+j*(W/2-.291)
  B('rubber',a,y+s*.692,z+.636,.191,.191,1.366)
  for i in range(3):B('honey',a,y+s*.692,z+.354+i*.359,.202,.198,.191)
 B('steel',x,y,z+H,W+.376,.47,.423,1)
 if opened:
  B('zinc',x,y,z+H-.51,W-.114,.169,.796,1)
  B('frame',x,y-.04,z+H-.951,W-.081,.254,.121)
  B('ullight',x,y-s*.671,z+H-.161,W*.73,.093,.071)
 else:
  B('workshop',x,y,z+H/2,W-.229,.223,H-.024,1)
  B('trim',x,y,z+.19,W-.214,.257,.377)
  for i in range(int(H/.411)):B('silver',x,y+s*.131,z+.41+i*.408,W-.239,.04,.035)
  B('steel',x,y+s*.146,z+H*.49,W*.876,.064,.683,1)
  for i in range(4):B('blackglass',x+W*.215*(i-1.5),y+s*.196,z+H*.494,W*.188,.046,.519,1)
 B('bluedoor',x,y+s*.323,z+H+.556,2.196,.134,.839,1)
 q.word(str(idx).zfill(2),x,y+s*.414,z+H+.546,1.016,.536,'ivory',s=s,font='arialbd',dep=.028)
def shed(q,H,loading,doors,openidx=(),span=11.3,roll=0,size=7):
 B,P=q.B,q.P;w,d=q.w,q.d;a,b=q.a,q.b
 z=5.9 if H>12 else 4.88;front=-b+span;back=b-5.12
 layer('Cargo | dispatch shed and roof',2)
 B('paving',0,0,-.54,w+.35,d+.93,1.291,1)
 B('concrete',0,back+6.915,-.177,w+.24,14.166,.596,1)
 q.plank('walkdeck',0,0,.099,w-.33,d-.57,1)
 B('slab',0,(back+front)/2,-.855,w,d-span-4.89,2.035,2)
 B('epoxy',0,(back+front)/2,.172,w-.1,d-span-5.02,.038,0)
 B('workshop',0,(back+front)/2,H-.43,w+.21,back-front+1,.796,2)
 B('zinc',0,(back+front)/2,H+.031,w+.83,back-front+1.24,.186,2)
 for s in [-1,1]:
  B('workshop',s*a,(back+front)*.5,(H-1.26)/2,.367,back-front+.117,H+1.26,2)
  B('frame',s*a,(back+front)*.5,z+1.82,.523,back-front,2.76,1)
  B('curtain',s*a,(back+front)*.5,z+1.82,.553,back-front,2.47,1)
  B('concrete',s*a,(back+front)*.5,.783,.583,back-front,1.66,1)
  for k in range(round((back-front)/9.21)):
   B('porcelain',s*a,front+.074+k*9.21,H*.5,.77,.623,H,0)
 if roll:
  # transverse roof fingers, ridgelines and exposed gutters
  m=max(2,int(w//43))
  for j in range(m):
   x=(j+.5-m/2)*w/m;l=(w/m-1.16)/2
   for s in (-1,1):
    v=P(x+s*l,front,H+1.032);u=P(x,front,H+3.639)
    t=P(x,back,H+3.639);k=P(x+s*l,back,H+1.032)
    uvs=[(0,0),(l/6.4,0),(l/6.4,(back-front)/6.4),(0,(back-front)/6.4)]
    quad('zinc',v,u,t,k,uvs,2)
    for y in [front,back]:
     quad('workshop',P(x+s*l,y,H),P(x+s*l,y,H+1.032),P(x,y,H+3.639),P(x,y,H),l=1)
    B('steel',x+s*l,(front+back)/2,H+.56,.167,back-front,1.121,1)
    for k in range(5):
     y=front+(k+.5)*(back-front)/5
     q.beam('sky',(x+s*l*.186,y,H+3.244),(x+s*l*.882,y,H+1.48),1.76,.191,1)
   B('pearl',x,(front+back)/2,H+3.642,.664,back-front+.226,.159,1)
   B('hot',x,front,H+3.869,.166,.152,.243,0)
 layer('Cargo | dock doors and transfer lanes',1)
 W=w/doors
 for s,edge,extent in [(-1,front,span),(1,back,5.21)]:
  canopy=z+1.728;B('workshop',0,edge,(z+H)/2,w,.51,H-z+.139,2)
  B('steel',0,edge+s*.229,canopy+2.382,w+.241,.176,1.855,1)
  B('curtain',0,edge+s*.31,canopy+2.382,w+.14,.116,1.51,1)
  B('zinc',0,edge+s*extent*.5,canopy,w+.38,extent+.25,.179,2)
  B('frame',0,edge+s*extent,canopy-.158,w+.556,.264,.656,1)
  for k in range(max(1,round(extent/1.92))):B('trim',0,edge+s*(k+.541)*1.92,canopy-.197,w,.153,.241)
  B('concrete',0,edge+s*.158,.058,w,.677,.207,1)
  for i in range(doors):
   x=(i+.5)*W-a
   inside=s==-1 and i in openidx
   if i:B('workshop',x-W*.5,edge,(z-1)/2,W-size+.117,.433,z+1,1)
   if i:B('concrete',x-W*.5,edge,.554,W-size+.418,.523,1.17,1)
   B('porcelain',x-W*.5,edge,z+.561,.423,.661,z*2+2.13)
   curtain_door(q,x,edge,size,z,.16,i+1 if s<0 else doors*2-i,s,inside)
   if inside:
    B('epoxy',x,edge+.31,.184,W*.96,1.163,.04)
    B('workshop',x,edge+28.613,5.32,W*1.92,.441,10.654,1)
    B('soffit',x,edge+14.171,9.11,W+.511,28.43,.318)
    for j in [0,1,2]:
     xx=x+(j-1)*W*.242
     B('frame',xx,edge+13.57,8.624,.068,21.467,.171)
     for k in [5,14,23]:
      a1=P(xx,edge+k,8.114)
      cyl('frame',*a1,.371,.359,7,.193,l=0)
      cyl('cool',*add(a1,(0,0,-.125)),.127,.286,9,l=0)
     if j in (0,2):
      for k in (1,2):
       B('steel',xx,edge+9.34*k,1.717,.163,6.268,3.34)
       for u in (0,1):
        B('honey',xx,edge+9.34*k,u*1.689+.362,2.12,6.412,.189)
        for v in (0,1):B('sandwall' if v else 'clay',xx,edge+9.34*k+2.78*(v-.5),1.172+u*1.684,1.911,2.493,1.432)
    q.lamp(x,edge+7.38,7.51,23)
    for s1 in [-1,1]:
     B('rubber',x+s1*size*.364,edge-2.07,.465,.118,4.206,.43)
     for n1 in range(5):B('yellow',x+s1*size*.364,edge-.39-n1*.817,.624,.133,.421,.133)
    B('brushed',x,edge-1.98,.375,size*.714,4.197,.524,1)
    B('rubber',x,edge-4.14,.331,size*.713,.187,.304)
    for j in range(15):B('alum',x,edge-.239-j*.273,.678,size*.696,.227,.11)
    for u in range(8):B('yellow',x+(u-3.5)*size*.086,edge-4.23,.348,size*.043,.136,.256)
    if i%2==0:lading(q,x,edge-1.917,.782,3.18,2.154,1.971)
    else:
     for u in [-1,1]:container(q,x+u*1.237,edge-1.917,.77)
   # Truss-canopy structure and lane divider.
   X=x-W/2;outer=edge+s*(extent-1.41)
   B('trim',X,(edge+outer)/2,canopy-.494,.231,abs(outer-edge)+2.742,.597,1)
   B('steel',X,(edge+outer)/2,canopy-.806,.392,abs(outer-edge)+2.767,.064)
   if s<0:
    B('trim',X,outer,canopy*.445,.321,.409,canopy*.889,1)
    B('concrete',X,outer,.311,.84,.912,.759,1)
    for n in range(4):B('yellow' if n%2==0 else 'rubber',X,outer,.826+n*.167,.361,.455,.161)
    q.beam('frame',(X,outer,canopy-2.681),(X,outer-s*3.711,canopy-.921),.137,.136)
    q.beam('steel',(X,edge,canopy-2.391),(X,edge+s*2.73,canopy-.873),.124,.123)
    B('trim',x,outer,canopy-.763,W,.319,.552,1)
   else:q.beam('steel',(X,edge,z-1.082),(X,outer,canopy-.729),.215)
   for j in [-1,1]:
    B('ullight',x+j*W*.253,edge+s*extent*.551,canopy-.432,1.552,.173,.082)
   if i%2==1:q.lamp(x,edge+s*extent*.556,canopy-.781,22)
  B('workshop',a-(W-size)*.25,edge,(z-1)*.5,(W-size)*.5,.451,z+1,1)
  B('workshop',-a+(W-size)*.25,edge,(z-1)*.5,(W-size)*.5,.451,z+1,1)
  for t in (-1,1):
   B('steel',t*a,edge,canopy*.5,.831,.865,canopy,1)
  if s<0:
   for t in range(doors-1):
    X=-a+(t+1)*W
    if t%3==0:container(q,X+2.39,edge-4.885,.14,True)
    if t%5==3:lading(q,X-2.17,edge-3.432,.137,3.38,2.11,1.516)
 B('trim',0,front+41,7.33,w,1.41,14.91,2)
 if loading:
  for j in [2,7,13,18,22]:
   x=(j+.5)*W-a
   if j>=doors:continue
   train(P(x,front-9.236,.072),q.r+(pi if j%2==0 else 0),2,'pallet' if j%3 else 'uld')
  for j in range(doors):
   if j%5 in (0,3):
    x=(j+.5)*W-a
    truck(P(x,back+5.99,.073),q.r+pi/2,['white','lacquer','blue'][j%3])
def international():
 q=Site('Cargo',298745893,71.236,-932.139,397.87,123.26,179.96).place(17.33,'silver','greyblue','freight')
 shed(q,13.82,True,24,[1,5,12,14,19,22],16.58,1,8.13)
 layer('Freight | CTU cargo identification',1)
 for x in (-108,105):
  q.B('porcelain',x,-q.b+16.109,12.397,56.42,.47,3.781,1)
  q.word('成都双流国际机场国际货站',x,-q.b+15.791,12.977,47.11,1.64,'navy',l=1)
  q.word('CHENGDU SHUANGLIU INTERNATIONAL CARGO TERMINAL',x,-q.b+15.805,11.112,46.415,.888,'navy',l=0,font='arialbd')
 # Dispatch rooms on the side of the building.
 q.B('clad',-q.a-4.84,0,5.869,10.48,82.19,12.54,1)
 q.B('vent',-q.a-4.86,0,12.244,10.65,82.396,.296,1)
 for j in [3.5,7.5,10.81]:q.B('curtain',-q.a-10.172,0,j,.217,78.51,1.948,1)

def sf_mark(q,x,y,z,rad,ground=True):
 # Roof-sized mark, in the same mesh group as the roof so no altitude seam.
 P=q.P;R=rad
 def at(u,v,h=0):
  if ground:return P(x+u*R,y+v*R,z+h)
  return P(x+u*R,y-h,z+v*R)
 for k in range(60):
  a=tau*k/60;b=tau*(k+1)/60
  def circle(t,s):return at(s*cos(t),s*sin(t))
  if k not in (1,2,3,31,32,33):quad('sfring',circle(a,1),circle(b,1),circle(b,.884),circle(a,.884),l=1)
 letters('SF',at(-.061,-.041,.029),R*1.133,R*.863,'sfring',q.r,1,ground=ground,f='arialbd',dep=0)
 if ground:cyl('freight',*at(.642,.204,.035),.018,R*.089,16,l=1)
 else:tube('freight',at(.642,.204,.021),at(.642,.204,.091),R*.084,12,l=1)
def express():
 # Dimensions estimated from the four storey project description, the white diagrid and render.
 q=Site('Cargo-Express',0,1466.32,-1842.11,243.64,135.91,-89.51)
 q.place(39.41,'chalk','greyblue','hub')
 B,P=q.B,q.P;h=39.198;a,b=q.a,q.b
 layer('SF | four-level sorting hall',2)
 B('clad',0,0,18.57,q.w,q.d,40.3,2)
 B('sftop',0,0,h,q.w+2.14,q.d+2.168,.687,2)
 B('roof',0,0,h+.396,q.w-1.28,q.d-1.168,.094,1)
 for j in range(4):
  R=q.r+j*pi/2
  W,D=(q.w,q.d) if not j%2 else (q.d,q.w)
  def C(m,x,y,z,w,d,h,l=0):box(m,pos(q.o,R,x,y-D/2,z),w,d,h,R,l)
  C('pearl',0,-.897,h+.311,W+2.31,.477,1.18,1)
  n=round(W/10.93)
  for k in range(4):
   Z=8.528+k*9.771
   C('grey',0,-.171,Z,W,.537,1.447,1)
   C('curtain',0,-.23,Z-2.793,W,.463,3.981,2)
   C('workshop',0,-.381,Z-5.47,W,.077,1.48,1)
   C('steel',0,-.474,Z-4.759,W,.08,.266)
   if not j%2:
    for i in range(n):
     X=(i+.5-n/2)*W/n
     if (k==0 and j==0) or (j==2 and k==1):
      C('frame',X,-.506,3.866+k*9.472,8.46,.216,6.737,1)
      C('zinc',X,-.677,3.857+k*9.472,8.05,.17,6.281,1)
      C('screen',X,-.804,3.721+k*9.472,6.294,.115,.756)
      C('rubber',X,-.941,1.143+k*9.472,8.077,.437,1.211)
      for e in [-1,1]:C('yellow',X+e*3.223,-1.246,1.275+k*9.472,.261,.211,1.538)
  for i in range(n+1):
   X=(i/n-.5)*W
   C('clad',X,-.554,h*.49,.697,1.344,h,1)
   for k in range(1,4):
    C('frame',X,-.751,9.705*k,.798,1.283,.431)
    if i<n:C('dark',X+W/n*.5,-.537,9.705*k,.133,.251,6.631)
 for i in range(-11,12):
  for j in range(-4,5):
   if hypot(i*10,j*13)<57:continue
   B('silver',i*10,j*13,h+.57,2.534,2.112,.299,1)
   B('vent',i*10,j*13,h+.746,1.854,1.486,.079)
 for k in [-1,1]:
  for i in range(7):
   x=k*(a+.94);y=(i-3)*20.721
   B('hot',x,y,h+1.111,.213,.245,.369,1)
   if i%3==0:B('zinc',x-k*4,y,h+1.342,5.769,9.45,1.971,1)
 sf_mark(Site('Cargo-Express',0,q.x,q.y,q.w,q.d,q.bearing+180),0,2,h+.484,51.71)
 # apron side transfer dock.
 B('zinc',0,-b-8.268,8.239,q.w+1,16.811,.433,2)
 B('grey',0,-b-16.53,8.074,q.w+.48,.249,.724,1)
 B('epoxy',0,-b-7.52,-.328,q.w+1.72,17.45,.879,1)
 for k in range(-11,12):
  x=k*q.w/22
  B('brushed',x,-b-14,4.17,.483,.476,8.374,1)
  q.beam('frame',(x,-b-14,5.78),(x,-b-11.34,7.948),.195)
  B('trim',x,-b-8.14,7.88,.183,16.53,.315)
  B('lamp',x,-b-7.98,7.68,1.467,.241,.109)
  if k%2:q.lamp(x,-b-8.11,7.246,32)
  if k%3==2:lading(q,x+2.51,-b-4.43,.118,3.117,2.281,2.018)
 for x in (-74,39):train(P(x,-b-9.93,.057),q.r,2,'pallet','white')
 B('pearl',0,-b-1.28,30.674,69.108,.635,9.08,1)
 sf_mark(q,-27,-b-1.651,30.797,3.491,False)
 q.word('顺丰西部航空货运枢纽',5.17,-b-1.76,31.211,49.14,4.39,'ink',l=1)
 layer('SF | grade-separated truck apron and louvres',1)
 register(q.name,0,Polygon([P(x,y)[:2] for x,y in [(-a-30,b),(a+30,b),(a+30,b+61),(-a-30,b+61)]]),10.1,'greyblue','chalk','concourse',8.8)
 # ring road on the public side
 T=b+58.4;X=a+29.8
 B('concrete',0,b+29.32,9.312,X*2,59.01,1.21,2)
 B('asphalt',0,b+29.32,9.952,X*2-.345,58.35,.064,1)
 for s in [-1,1]:
  xx=s*(a+15.11)
  # The two independent ramps descend to the yard at the airside end.
  y0=-b+2.98
  y1=b+.05
  def grade(y):
   u=max(0,min(1,(y-y0)/(y1-y0)))
   t=(.5*u*u/.082 if u<.082 else 1-.082-(1-u)**2/(2*.082) if u>.918 else u-.041)
   return .097+9.886*t/.918
  for i in range(22):
   Y=y0+(y1-y0)*i/22;y=y0+(y1-y0)*(i+1)/22
   z,h=grade(Y),grade(y)
   for u in (-1,1):
    q.beam('lightwall',(xx+u*14.66,Y,z+.583),(xx+u*14.66,y,h+.583),.39,1.377,1)
    q.beam('steel',(xx+u*14.66,Y,z+1.278),(xx+u*14.66,y,h+1.278),.149,.15,0)
   q.beam('concrete',(xx,Y,z-.665),(xx,y,h-.665),29.8,1.203,2)
   q.beam('asphalt',(xx,Y,z-.047),(xx,y,h-.047),29.38,.09,1)
   q.beam('paint',(xx,Y,z+.031),(xx,(Y+y)/2,(z+h)/2+.031),.144,.028,0)
   if i%2==1 and z>1.14:B('clad',xx,Y,z*.5-.51,18.666,1.247,z,1)
  for k in range(-4,6):
   Y=k*12.438
   q.beam('pearl',(s*X,Y,.31),(s*X,Y+12.436,13.36),.295,.421,1)
   q.beam('pearl',(s*X,Y+12.436,.31),(s*X,Y,13.36),.295,.421,1)
  R=15.41
  for i in range(11):
   def Q(t,z):return P(s*(X-R+R*cos(t*pi/22)),T-R+R*sin(t*pi/22),z)
   beam('white',Q(i,12.25),Q(i+1,12.25),.539,.596,1)
   beam('white',Q(i,.15),Q(i+1,12.49),.369,.414,0)
 # Marker fins trace a long sine curve, set in front of the glazing.
 def facepoint(x,z,delta=0):
  t=x/X
  span=8.714*sin(t*5.42+.417)*(1.04-t*t)
  return P(x,T-5.718+span+delta,z)
 for k in range(112):
  x=(k/112-.5)*(2*X-24.91);u=x+(2*X-24.91)/112
  for z in (1.124,9.113,13.222,18.536):
   beam('alum',facepoint(x,z),facepoint(u,z),.223,.226,1)
  beam('white',facepoint(x,.314),facepoint(u,18.534),.251,.313,1)
  beam('pearl',facepoint(x,18.534,.353),facepoint(u,.314,.353),.218,.293,0)
  beam('porcelain',facepoint(x,9.21),facepoint(x,18.48,-.394),.352,.412,0)
  if k%4==0:
   beam('grey',facepoint(x,.21,-.36),facepoint(x,18.355,-.36),.477,.477,1)
   B('concrete',x,T-37.24,4.296,1.541,1.541,9.17,1)
 for j in range(-10,11):
  x=j*10.89
  B('paint',x+4,b+14.61,10.017,.176,23.69,.032)
  B('lamp',x,b+1.32,17.59,1.341,.196,.144)
  if j%4 in (1,2):
   truck(P(x,b+8.52,9.948),q.r+pi/2,'white' if j%3 else 'lacquer',True)
  if j%3==0:q.lamp(x,b+1.94,17.44,33)


