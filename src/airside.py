from core import *
from flow import arrival_hall,corridor,deck,WINGS,LEVEL,CENTRE,stairs,lift
from terminal import wall,letters
from gateplan import INSET,anchors,available,gaps,clear,houses
def tower(x,y,new=True):
 asset('South-Tower' if new else 'North-Tower')
 layer('Tower plinth',2)
 if not new:
  extrude('clad',Polygon(next(l for i,t,l in features if i==588616650)),0,12,'slab')
  for j in [3,6.4,9.7]:
   box('blackglass',(122,1037.9,j),55,.24,1.9,l=1)
   for i in range(96,149,4):box('white',(i,1038.1,j),.45,.35,2.1,l=0)
 else:
  cyl('slab',x,y,-2,5,11,20);cyl('frame',x,y,3,1.5,10,20)
  box('clad',(x-15,y-13,4),31,16,9);box('blackglass',(x-15,y-13,7),31.3,16.3,2)
 layer('Fluted shaft',2)
 if new:
  rings=[(3,7.5),(10,6.45),(52,6.45),(58,6.63),(61,6.97),(65,7.55),(69,8.54),(73,9.72),(77,11.14),(78.2,11.5)]
  for (z,r),(Z,R) in zip(rings,rings[1:]):
   cyl('clad',x,y,z,Z-z,r,24,R,caps=False)
   for i in range(24):
    a=i*tau/24;u,v=cos(a),sin(a)
    beam('frame' if i%3==0 else 'silver',(x+u*r,y+v*r,z),(x+u*R,y+v*R,Z),.16 if i%3==0 else .07,l=1)
    if i%6==0:
     b=a+tau/24
     quad('blackglass',(x+u*(r+.03),y+v*(r+.03),z),(x+cos(b)*(r+.03),y+sin(b)*(r+.03),z),(x+cos(b)*(R+.03),y+sin(b)*(R+.03),Z),(x+u*(R+.03),y+v*(R+.03),Z),l=1)
  for z in range(7,54,3):cyl('steel',x,y,z,.13,6.54,24,l=0,caps=False)
  cyl('blackglass',x,y,74.6,2.2,10.52,24,11.36);cyl('pearl',x,y,76.8,1.83,11.53,24,11.83)
  z=78.63;R=8.5
 else:
  cyl('alum',x,y,-1,39,5.35,16)
  for i in range(16):
   a=tau*i/16
   beam('frame' if i not in [0,8] else 'blackglass',(x+5.35*cos(a),y+5.35*sin(a),2),(x+5.35*cos(a),y+5.35*sin(a),39),.16 if i%8 else 1.45,l=1)
  for i in range(4):
   z=37+4.15*i;r=5.54+i*1.19
   cyl('silver',x,y,z,2.15,r,10,r+.6);cyl('blackglass',x,y,z+2.15,2,r+.59,10,r+1.07)
   for j in range(10):
    a=tau*j/10
    beam('pearl',(x+r*cos(a),y+r*sin(a),z),(x+(r+1.3)*cos(a),y+(r+1.3)*sin(a),z+4.2),.8,l=1)
  z=53.6;R=8.05
 layer('Control cab',2)
 cyl('frame',x,y,z-.08,1,R+1.6,16);cyl('white',x,y,z+.9,.59,R+1.83,16)
 cyl('blackglass',x,y,z+1.48,4.35,R-1.96,16,R+.25)
 cyl('steel',x,y,z+5.8,1.16,R+.57,16,R+.95)
 cyl('alum',x,y,z+6.94,.33,R+1.2,16)
 cyl('frame',x,y,z+7.25,.8,R-1.5,16)
 for j in range(16):
  a=tau*j/16;u,v=cos(a),sin(a)
  beam('silver',(x+(R-1.95)*u,y+(R-1.95)*v,z+1.45),(x+(R+.25)*u,y+(R+.25)*v,z+5.86),.19,l=1)
  if j%2==0:cyl('chrome',x+(R-1)*u,y+(R-1)*v,z+7,2+2.5*(j%3),.055,6,l=0)
  if j%4==0:cyl('hot',x+R*u,y+R*v,z+7.28,.24,.14,6,l=0)
 cyl('steel',x,y,z+8,6.2,.15,8,.06,l=1);cyl('hot',x,y,z+14,.4,.18,l=1)
def pier(name,x0,x1,y,T,ext=False):
 asset(name)
 w=21 if T==2 else 17.5;h=8.4 if T==2 else 6.3;z=13.3 if T==2 else 11.3
 from vault import shell
 x0=shell(name,x0,x1,y,T,ext)
 length=x1-x0
 from gallery import concourse
 concourse(name,x0,x1,y,T,ext)
def bench(o,r,n):
 def B(m,x,y,z,w,d,h,l=-1):box(m,pos(o,r,x,y,z),w,d,h,r,l)
 B('steel',0,0,.32,n*.66,.11,.14,0)
 for i in range(n):
  x=(i-(n-1)*.5)*.66
  B('navy',x,0,.47,.595,.56,.11,0)
  B('indigo',x,.256,.81,.59,.122,.63,0)
  if i%2==0:
   B('chrome',x-.314,0,.63,.046,.46,.06)
   B('steel',x-.314,.12,.47,.045,.058,.36)
   B('frame',x,0,.158,.084,.41,.31,0)
def podium(T):
 from busplan import CUT,CUT2
 asset('T%d-Base'%T)
 layer('Baggage and arrival levels',2)
 p=Polygon(next(L for i,t,L in features if i==(854222293 if T==2 else 372544412))).buffer(0).simplify(.87)
 # The survey polygon includes the low service annex at F/G. Recess that roof behind the fixed link.
 if T==2:p=p.difference(rect(143.89,-31.7,153.81,-19.49))
 H=8.4 if T==2 else 6.3
 x0,x1,y0,y1=(145,245,118,630) if T==2 else (55,131,1254,1575)
 P=unary_union([p,rect(x0,y0,x1,y1)]).difference(houses(T))
 guard=houses(T).buffer(.33,quad_segs=1)
 ext=P.difference(rect(x0+2,y0+1,x1+2,y1-1))
 for q in getattr(ext,'geoms',[ext]):
  if q.area>1:
   deck('clad',q,T,H-.25,.09,2)
   for a,b in zip(q.exterior.coords,list(q.exterior.coords)[1:]):
    # Only outside faces on the plinth, never across an internal connector.
    if P.boundary.distance(Point(mix(a,b,.5)))>.02 or (min(a[0],b[0])>x1-3 and y0<=(a[1]+b[1])/2<=y1):continue
    u=LineString([a,b])
    if T==1:u=u.difference(CUT)
    if T==2:u=u.difference(CUT2).difference(rect(123,282.71,127.8,306.984))
    for edge in getattr(u,'geoms',[u]):
     if edge.is_empty:continue
     p1,p2=edge.coords[0],edge.coords[-1]
     quad('clad',(*p1,-1.8),(*p2,-1.8),(*p2,H-.23),(*p1,H-.23))
 for a,b in zip(p.exterior.coords,list(p.exterior.coords)[1:]):
  if dist(a,b)<2 or (a[0]>=x1-4 and y0<a[1]<y1):continue
  r=atan2(b[1]-a[1],b[0]-a[0])
  for i in range(int(dist(a,b)//19)):
   o=(*mix(a,b,(i+.5)/int(dist(a,b)//19)),0)
   if (CUT if T==1 else CUT2).distance(Point(o))<6.78:continue
   if T==2 and o[0]<128 and 275<o[1]<312:continue
   for m,h,w,d,z in [('steel',3.85,5.6,.55,1.92),('trim',3.42,5.22,.62,1.73),('frame',.29,6.8,1.64,4.08),('light',.08,4.58,.76,3.9)]:
    box(m,pos(o,r,0,0,z),w,d,h,r,l=0)
   for j in range(7):box('grey',pos(o,r,0,0,.37+j*.47),5.17,.65,.059,r,l=-1)
   box('indigo',pos(o,r,-5.5,0,1.49),1.81,.44,3,r,l=0)
   for j in [-1,1]:
    cyl('yellow',*pos(o,r,3.4*j,.7),1.07,.099,6,l=-1)
    cyl('yellow',*pos(o,r,3.4*j,-.7),1.07,.099,6,l=-1)
  line=LineString([a,b]).difference(guard)
  for edge in getattr(line,'geoms',[line]):
   if edge.is_empty: continue
   u,v=edge.coords[0],edge.coords[-1]
   beam('veil',(*u,H-1.42),(*v,H-1.42),.39,1,1)
   beam('pearl',(*u,H-.4),(*v,H-.4),.67,.68,1)
  for i in range(round(dist(a,b)/10)):
   u=mix(a,b,(i+.5)/round(dist(a,b)/10))
   if (CUT if T==1 else CUT2).distance(Point(u))<.36:continue
   if T==2 and 122<u[0]<128 and 282<u[1]<307:continue
   if houses(T).distance(Point(u))>.38:beam('steel',(*u,-1),(*u,H-.73),.44,.52,0)
 arrival_hall(T)
 corridor(T)
 return p

def spine(T):
 asset('T%d-Spine'%T)
 x,y0,y1,w,z,h=(147,-1,777,20.5,13.35,8.4) if T==2 else (71,1090,1741,17,11.3,6.3)
 layer('Spine shell',2)
 n=round((y1-y0)/14);step=(y1-y0)/n
 def R(u,y):return (x+(w+1)*u,y,z+(5.9 if T==2 else 4.15)*(1-u*u))
 cuts=[y0+i*step for i in range(n+1)]
 if T==2:
  cuts=sorted(set(cuts+[22.12,118,355.88,400.12,630,733.88]))
 def raccord(u,Y):
  X,_,H=R(u,Y)
  if T==2 and Y==22.12:Y+=1.5*min(1,max(0,(X-132.7625)/13.2375))
  return X,Y,H
 for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
  crossing=T==2 and (b<=22.12 or a>=733.88 or 355.88<=a<b<=400.12)
  for k in range(-6,6):
   if crossing:continue
   if k>=0 and ((T==2 and 118<=a<b<=630) or (T==1 and 1254<=a<b<=1575)):continue
   u,v=k/6,(k+1)/6
   if T==2 and 118<=a<b<=630:v=min(v,(145-x)/(w+1))
   A,B,C,D=raccord(u,a),raccord(v,a),raccord(v,b),raccord(u,b)
   if T==2:
    for end,L,U in [(a,A,B),(b,D,C)]:
     if end in (22.12,355.88,400.12,733.88):
      quad('faGlass',(*L[:2],13.1),(*U[:2],13.1),U,L,l=2)
      beam('frame',(*L[:2],13.1),L,.12,l=1)
      beam('pearl',(*L[:2],13.27),(*U[:2],13.27),.24,.41,1)
   quad('shingle',A,B,C,D);beam('alum',A,B,.26,.38,1)
   if k in [-4,3]:beam('lamp',add(A,(0,0,-.34)),add(D,(0,0,-.34)),.11,l=0)
  for s in [-1,1]:
   if T==2 and (b<=22.12 or (s<0 and crossing)):continue
   if s==1 and ((T==2 and 118<=a<b<=630) or (T==1 and 1254<=a<b<=1575)):continue
   if any(abs((a+b)/2-m)<21 for m in ([0,378,756] if T==2 else [1120,1414,1725])) and s<0:continue
   X=x+s*w
   g=gaps((X,a),(X,b))
   start=(21 if s<0 else 22.5) if T==2 and a==22.12 else a
   if T==2 and s<0 and b in (355.88,733.88):bwall=b+1.12
   else:bwall=b
   if T==2 and s<0 and a==400.12:start=399.
   wall((X,start),(X,bwall),h,z,3.4,openings=g)
   beam('alum',(X,a,z),(X,b,z),.6,.72,1)
   if clear(a,g):cyl('alum',X-s,a,h,z-h,.23,8,l=1)
  if i%2==0 and not (T==2 and 237<a<259) and available(x-w+7,a,1.44,3.1) and min(abs(a-m) for m in WINGS[T])>27 and not (T==1 and 1320<a<1405):
   for j in [-1,1]:bench((x-w+7+j*.4,a,h+.02),pi/2 if j>0 else -pi/2,7)
  if i%3==0 and abs(a-CENTRE[T])>36:panel('transfer',(x,a,h+3.9),5,.98,0,l=0,two=True)
 deck('marble',rect(x-w,y0,x+w,y1),T,h-.018,.32,2)
 # The south end of T2 opens directly into F/F-East. This joint is under the
 # shared vault. A glazed end wall here would close the path to 169/170.
 for y in ([] if T==2 else [y0,y1]):
  wall((x-w,y),(x+w,y),h,lambda a,b:R((a-x)/w,b)[2],openings=[(62,86,5.22)] if T==1 and y==1090 else [])
def link():
 asset('Gallery')
 layer('T1 to T2 walkway',2)
 box('slab',(76,936,2.67),32,320,6.54)
 box('shingle',(76,936,12.24),34,320,.62)
 # The D arm and the transfer gallery differ in height by 2.1 m.
 box('marble',(76,956,6.16),32,280,.32)
 for X in (60,92):
  beam('steel',(X,776,8.38),(X,816,6.31),.3,.52,1)
 quad('marble',(60,776,8.4),(92,776,8.4),(92,816,6.32),(60,816,6.32),l=1)
 for j in (66,77,89):
  for m,h,w in [('alum',.26,.22),('bal',.64,.96),('steel',1.16,.084)]:
   beam(m,(j,776,8.4+h),(j,816,6.32+h),.104,w,0)
  for i in range(11):cyl('frame',j,776+4*i,8.4-.208*i,1.18,.041,6,l=0)
 for x in [60,92]:
  g=gaps((x,776),(x,1096))
  wall((x,776),(x,1096),6.3,12,4,openings=g)
  for y in range(780,1092,8):
   if clear(y,g):box('white',(x,y,8.95),.42,.46,6.1,l=1)
  box('pearl',(x,936,6.01),.52,320,.53)
 for y in range(826,1080,34):
  for j in range(3):
   if available(66+j*3,y,.8,3.7):bench((66+j*3,y,6.32),pi/2,9)
  panel('transfer',(75,y,10.12),5,1,0,l=0,two=True)
 return rect(60,776,92,1096)
def bridge(p,r,n,H,offset):
 def P(x,y,z):return pos((*p,0),r,x,y,z)
 asset('T%d-Gates'%(1 if n<126 else 2),1)
 layer('Gate lobby | %03d'%n,1)
 from gallery import gate_lobby
 gate_lobby(P(-INSET,-5.96,H+.031),r-pi/2,n)
def airport():
 tower(224.5,89.7);tower(97.49,1030.02,False)
 p1,p2=podium(1),podium(2);tubeLink=link()
 spine(1);spine(2)
 for n,y in zip('ABC',[1725,1414.5,1120]):pier('T1-'+n,-152,72,y,1)
 for n,y in zip('DEF',[756,378,0]):pier('T2-'+n,-51,146,y,2)
 pier('T2-F-East',146,385,1.5,2,True)
 gates=anchors()
 for n,(a,r,d) in gates.items():
  bridge(a,r,n,6.3 if n<129 else 8.4,d)
 return gates

