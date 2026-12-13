"""Public concourses after T1 renovation. Artistic models based on the February 2025 press tour."""
from core import *
from gateplan import available
from flow import deck,stairs,lift,well
def sprig(o,scale=1,light=False):
 from camphor import tree
 tree(o,scale,0,True)
def treebench(o):
 x,y,z=o
 cyl('chrome',x,y,z,.27,1.5,24,l=0)
 cyl('bark',x,y,z+.22,.86,1.14,24,l=0)
 for i in range(44):
  a=i*tau/44
  for j in range(2):
   b=a+j*tau/88
   # Fan-shaped solid slats with a gap, rolled chrome foot and lit plinth.
   a0=b-.0318;a1=b+.0318
   v=[pos(o,c,d,0,.391)for c,d in [(a0,1.046),(a0,1.824),(a1,1.824),(a1,1.046)]]
   w=[add(u,(0,0,.087))for u in v]
   quad('birch',*w,l=0)
   for k in range(4):quad('oak' if k!=2 else 'pew',v[k-1],v[k],w[k],w[k-1],l=0)
   if i%4==0 and j==0:beam('steel',pos(o,b,.86,0,.305),pos(o,b,1.723,0,.346),.098,.082,0)
  beam('oak',pos(o,a,1.25,0,.42),pos(o,a,1.12,0,1.11),.118,.117,0)
  beam('pew',pos(o,a,.88,0,1.13),pos(o,a,1.15,0,1.13),.115,.116,0)
 cyl('coffeem',x,y,z+.307,.085,1.68,44,l=0)
 cyl('lamp',x,y,z+.292,.029,1.558,44,l=0)
 sprig((x,y,z+1.04),1.07)
def seat(o,r,n,m='pew'):
 # Row of curved airport seats on a continuous stainless beam
 def P(*args):return pos(o,r,*args)
 box('frame',P(0,0,.286),.73*n,.136,.145,r,l=0)
 for s in [-1,1]:
  x=s*(n*.5-.81)*.73
  for k in [-1,1]:beam('steel',P(x,0,.28),P(x,k*.34,.035),.069,l=0)
 for i in range(n):
  x=(i-(n-1)*.5)*.73
  for a,b,h,g in [(-.34,.18,.451,.398),(.18,.29,.398,.52),(.29,.405,.52,1.056)]:
   beam(m,P(x,a,h),P(x,b,g),.681,.083,0)
  if i%2==0 or i==n-1:
   for u in [-.338,.338]:
    beam('trim',P(x+u,.17,.39),P(x+u,.165,.685),.043,l=0)
    beam('frame',P(x+u,-.21,.667),P(x+u,.168,.692),.062,.053,0)
def gate_lobby(o,r,n):
 def P(*args):return pos(o,r,*args)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 # Independent from the stairs. Glass leaves park to either side of
 # the public route. The 2.30 m clear opening continues to the landing.
 for j in (-1,1):
  B('frame',j*2.063,1.98,1.44,.146,.25,2.88,1)
  B('faGlass',j*1.574,1.981,1.34,.829,.057,2.62,1)
  B('brushed',j*1.159,1.973,1.34,.049,.077,2.65,1)
  B('honey',j*1.574,1.935,1.046,.82,.019,.059,1)
  B('brushed',j*1.574,1.967,.123,.828,.064,.149,1)
 B('metalblue',0,1.98,2.816,4.21,.284,.32,1)
 B('cool',0,1.81,2.695,2.25,.055,.047)
 B('brushed',0,1.974,.033,4.13,.245,.022,1)
 B('clad',0,0,3.21,3.59,.61,1.069)
 B('shadow',0,-.358,2.731,2.62,.127,.162)
 for j in (-1,1):
  B('faGlass',j*1.726,-.228,1.304,1.108,.056,2.58)
  B('brushed',j*1.182,-.25,1.29,.068,.096,2.575)
  B('honey',j*1.73,-.292,1.018,1.074,.042,.071)
  B('alum',j*1.34,-.54,1.71,.204,.312,3.42)
  panel('out'+str((n+j)%4+1) if j<0 else 'fids',P(j*1.13,-.42,4.17),2.16,1.25,r,.099,0)
  B('steel',j*1.18,-.04,3.69,.069,.061,1.13)
 panel('priority',P(-.63,-.6,3.14),1.62,.55,r,l=0)
 panel(n,P(.86,-.6,3.14),1.12,.61,r,l=0)
 B('mint',0,-.48,3.58,.42,.08,.186)
 B('porcelain',1.78,-1.77,.61,2.44,.88,1.21)
 B('alum',1.78,-1.8,.126,2.5,.94,.21)
 B('brushed',1.78,-1.8,1.22,2.62,.93,.106)
 B('ink',2.14,-1.52,1.5,.61,.12,.41)
 B('screen',.11,-1.81,.96,.29,.35,1.86)
 panel('kiosk',P(.11,-2.01,1.57),.27,.38,r,.035,l=0)
 for j in (-1,1):
  for k in range(4):
   a=P(j*.91,-2.43-k*1.87,0)
   cyl('queue',*a,1,.039,5,l=0,caps=False)
   cyl('queue',*a,.056,.167,6,l=0)
   if k<3:box('navy',pos(a,r,0,-.94,.918),.042,1.88,.079,r,l=0)
def ribbon():
 # Dense contour strings create a diaphanous miniature mountain range above the lounge.
 x,y,z=-143.,1414.5,6.3
 layer('Bashan Shushui • suspended topography',0)
 def section(t,b):
  f=cos(4*pi*t+b*.92)
  h=12.53+.83*sin(3.92*t-1)+.41*sin(11*t+b*1.34)
  ridge=1.6*(.48+.52*sin(pi*t))*(.65+.5*cos(9*pi*t+b*2.8)+.29*sin(23*t+b*1.68)+.12*sin(83*t))
  return (x+4.22*sin(t*5.88+.47)+b*2.52,y+25*(t-.5),h+ridge*.53+f*.19),h
 for b in (0,.48,1.):
  prev=None
  for i in range(181):
   t=i/180;up,base=section(t,b)
   down=(up[0],up[1],base-.69-.48*b)
   far=section(t,.99)[0]
   beam('outline',up,down,.031 if b==0 else .019,l=0)
   if i%3==0:beam('weave',up,far,.017,l=-1)
   if prev:
    beam('honey',prev[0],up,.023,l=0)
    beam('outline',prev[1],down,.033,l=0)
    for j in range(1,6):beam('outline',mix(*prev,j/6),mix(up,down,j/6),.011,l=-1)
   if i%18==0 and b==0:beam('steel',up,(up[0],up[1],17.36-(t-.5)**2*9.4),.012,l=0)
   prev=(up,down)
 # Concave dark ribbon running behind the suspended strings.
 for j in range(48):
  a,b=(j/48-.5)*2,((j+1)/48-.5)*2
  def f(t):return (-150.85,y+t*17.25,11.13+3.74*t*t)
  beam('frame',f(a),f(b),.35,.74,0)
from artefacts import clouds,woven_peak
def concourse(name,x0,x1,y,T,ext):
 from interior import shop
 h=6.3 if T==1 else 8.4
 w=17.5 if T==1 else 21
 asset(name)
 layer('Shared seating and tables',0)
 if name=='T1-B':
  ribbon()
  layer('B • timber seats and tree islands',0)
  treebench((-136.2,1409.9,h+.038));treebench((-143.2,1424.9,h+.038))
  box('porphyry',(-143,y,h+.019),17.8,33.8,.036)
  for i in range(6):
   yy=y-10+i*4.14
   if not available(-147.75,yy,3.46,1.44):continue
   for s in (-1,1):seat((-146.3+s*.38,yy,h+.048),pi/2 if s>0 else -pi/2,3)
   cyl('frame',-149.5,yy,h+.05,.67,.125,8);cyl('oak',-149.5,yy,h+.71,.062,.76,14)
  for s in (-1,1):
   cyl('wood',-147.5,y+s*14.85,h,4.62,1.21,24);cyl('vent',-147.5,y+s*14.85,h+3.29,1.2,1.24,24)
  woven_peak(-144.45,y)
  panel('gt112',(-128.64,y+9.75,h+4.67),1.83,1.94,pi/2,two=True)
  panel('dual',(-129.15,y-9.75,h+4.67),1.83,1.94,pi/2,two=True)
  panel('to112',(-114.78,y,h+5.32),1.736,3.365,pi/2,.143,0)
  for k in [-1,1]:cyl('steel',-114.78,y+k*.691,h+7.029,4.18,.036,6,l=0)
  for j in [-1,1]:
   for s in [-1,1]:beam('steel',(-128.89+.255*j,y+j*9.75+s*.68,h+5.63),(-128.89+.255*j,y+j*9.75+s*.68,15.26),.036,l=0)
 if name in ('T1-B','T1-C'):
  from lounges import drink_counter
  if name=='T1-C':
   clouds(-130,y,13.74)
   for s in [-1,1]:
    panel('to121' if s>0 else 'to123',(-123.81,y+9.74*s,h+4.17),1.91,1.39,pi/2,.12,0,two=True)
    for a in (-.76,.76):cyl('frame',-123.81,y+9.74*s+a,h+4.866,4.23,.047,7,l=0)
   drink_counter(-144.31,y+2.32,h)
  else:
   from pier_food import islandB
   islandB()
 layer('Boarding concourse',0)
 deck('jade' if T==1 else 'marble',rect(x0,y-w,x1,y+w),T,h,.366,1)
 if not ext and name!='T1-B':
  item=next(a for a in stairs(T) if a[3] and a[0]==(16 if T==1 else 81) and abs(y-a[1])<15)
  lift(T,item)
 layer('Boarding concourse',0)
 for s in [-1,1]:
  deck('porphyry',rect(x0,y+5.8*s-.205,x1,y+5.8*s+.205),T,h+.012,0,0)
  deck('carpet',rect(x0,y+(w-5.21)*s-4.05,x1,y+(w-5.21)*s+4.05),T,h+.018,0,0)
 if name=='T1-C':
  from pier_food import pier118
  pier118()
  panel('to118',(-2.11,y,h+5.23),1.69,3.272,-pi/2,.144,0)
  for s in (-1,1):cyl('steel',-2.11,y+s*.647,h+6.873,4.11,.037,7,l=0)
  shop((-23.15,1109.47,6.332),pi,'lawson',10.37)
 if name=='T2-F-East':
  from cuisine import chongqing
  chongqing((157.94,-8.53,h+.026),pi)
 # Keep the view from every end window down the public circulation route.
 from lounges import banks
 banks(name,y,h,T)
 if name=='T1-A':
  from international import build as shopping
  shopping()
 layer('Boarding concourse',0)
 stops=range(0,int((x1-x0-35)//27))
 for i in stops:
  x=x0+34+i*27
  if i%2==0 and not(name=='T1-B' or name=='T1-C' and i==4):
   key=name.replace('-','',1)
   if name=='T2-E':key='west'
   panel(key,(x,y,h+4.64),5.83,1.4,pi/2,l=0,two=True)
   for j in [-1,1]:cyl('frame',x,y+j*2.36,h+5.4,5.17,.055,6,l=0)
  if i in [2,4] and not ext and name not in ('T1-A','T1-B') and not(name=='T1-C' and i==4):
   s=1 if i==2 else -1
   if available(x+5,y+s*(w-4.58),6,3.66):shop((x+5,y+s*(w-7.25),h+.021),0 if s>0 else pi,{'T2-F':('bean','book'),'T1-C':('tea','lawson'),'T1-A':('star','panda'),'T2-E':('soup','gift')}.get(name,('tea','book'))[int(s<0)],10.93)
  if i==2 and name!='T1-B':
   for u in [-1.35,1.35]:
    length=80.95 if name=='T1-A' else 53.95
    X=x-13.475+length/2;Y=y+u
    box('trim',(X,Y,h+.073),length,2.4,.139)
    count=round((length-1.32)/.42)
    pitch=(length-1.32)/count
    for j in range(count):
     start=X-length/2+.66+j*pitch
     plate('tread',(start+pitch/2,Y,h+.156),pitch-.006,1.91,uv=((0,0),(0,1),(4,1),(4,0)),l=0)
    for t in (-1,1):
     end=X+t*(length/2-.33)
     box('brushed',(end,Y,h+.151),.66,2.36,.025)
     box('yellow',(end-t*.3,Y,h+.169),.047,1.96,.012)
     for j in range(9):box('steel',(end+t*(j-4)*.055,Y,h+.168),.012,1.89,.009)
     beam('brushed',(end+t*.33,Y,h+.154),(end+t*1.16,Y,h+.033),2.39,.023)
    for v in [-1.06,1.06]:
     box('bal',(X,Y+v,h+.657),length-.84,.077,1.017)
     box('rubber',(X,Y+v,h+1.19),length-.84,.145,.112)
     box('brushed',(X,Y+v,h+.235),length,.192,.187)
     box('yellow',(X,Y+v*.88,h+.16),length-1.31,.036,.01)
     box('cool',(X,Y+v*.897,h+.282),length-.79,.018,.035)
     for t in (-1,1):
      end=X+t*(length/2-.42)
      arc('rubber',[(end+t*.35*sin(i*pi/14),Y+v,h+.84+.35*cos(i*pi/14)) for i in range(15)],.144,.101,0)
      box('trim',(end,Y+v,h+.419),.36,.166,.237)
      box('mint' if t*u<0 else 'hot',(end+t*.187,Y+v,h+.423),.023,.091,.056)
     n=round(length/2.76)
     for j in range(n+1):box('chrome',(X+(length-.89)*(j/n-.5),Y+v,h+.671),.062,.082,.97)
  if i==1 and name in ('T1-A','T1-C'):panel('Flight' if name=='T1-A' else 'Lake',(x+8,y,h+6.4),9.57,3.1,-pi/2,two=True)

