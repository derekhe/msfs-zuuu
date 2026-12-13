"""T1 public hall, tea sculpture, information carousel, retail and baggage hall."""
from core import *
from flow import deck,ENTRY
from terminal import letters,T1
def arc_panel(o,radius,ang,key,w,h,n=16):
 u,v,U,V=atlas[key]
 def P(t,z):return pos(o,ang+(t-.5)*w/radius,radius,0,z)
 for i in range(n):
  a=i/n;b=(i+1)/n
  x=u+(U-u)*a;X=u+(U-u)*b
  quad('sign',P(a,-h/2),P(b,-h/2),P(b,h/2),P(a,h/2),[(x,v),(X,v),(X,V),(x,V)],l=0)
def info(o):
 x,y,z=o
 for m,r,d,h,R in [('chrome',2.73,0,.16,2.73),('porcelain',2.7,.15,.86,2.86),('pearl',2.97,1,.074,2.97),('porcelain',2.65,1.066,.37,2.57),('white',2.6,1.43,.053,2.6)]:
  cyl(m,x,y,z+d,h,r,52,R,l=0)
 for j in range(6):
  a=tau*j/6
  box('screen',pos(o,a,2.12,0,1.456),.204,.561,.234,a,l=0)
 cyl('chrome',x,y,z+1.43,4.72,.118,14,l=0)
 cyl('aurora',x,y,z+5.76,.93,.462,20,l=0)
 for a in (0,pi,pi/2,-pi/2):
  letters('?',pos(o,a,0,-.516,6.23),.43,.49,'white',a,l=0,dep=0)
  beam('steel',pos(o,a+.785,0,0,5.81),pos(o,a+.785,2.91,0,6.45),.134,l=0)
 for i in range(48):
  a=tau*i/48;b=tau*(i+1)/48
  for r,d in ((2.94,0),(2.98,.051),(2.97,.19)):
   beam('ink' if not d else 'trim',pos(o,a,r,0,6.33+d),pos(o,b,r,0,6.33+d),.179,.614 if not d else .038,l=0)
  if i%6==0:cyl('lamp',*pos(o,a,2.94,0,5.98),.057,.073,7,l=0)
 for a in [0,pi,pi/2,-pi/2]:
  arc_panel((x,y,z+6.34),3.12,a,'info',3.2,.603)
 for a in (0,pi):
  panel('fids',pos(o,a,0,-.36,3.85),4.01,2.626,a,.22,0)
 for s in [-1,1]:
  for i in range(2):cyl('steel',x+s*1.52,y+i*.32-.16,z+5.19,1.1,.025,6,l=0)
def security_hall(y,key,w):
 from interior import belt
 layer('Security hall '+key,1)
 # Overhead walnut panels, recessed bronze cove and continuous panoramic light box.
 for mat,x,z,d,h in [('porcelain',70,11.52,18,1.19),('wood',69.5,14.96,18,5.65),('white',69,17.87,17.94,.4),('bronze',79,12.13,.32,.086),('downlight',78.9,12.33,.14,.062)]:
  box(mat,(x,y,z),d,w,h)
 if w>30:panel('Peaks',(78.78,y,14.97),w*.521,3.44,pi/2,.27,l=0,back='bronze')
 for s in ([-1,1] if w>30 else [0]):letters('国内安检',(78.67,y+s*w*.381-1.26,15.32),4.48,1.04,'waygold',pi/2,l=0,f='simhei',dep=.048);letters('Security Check',(78.68,y+s*w*.381-1.26,14.35),4.61,.45,'waygold',pi/2,l=0,dep=.04);letters(key,(78.7,y+s*w*.381+2.31,14.87),1.92,2.35,'waygold',pi/2,l=0,dep=.085)
 count=12 if w>30 else 6
 for i in range(count):
  yy=y+w*(i-(count-1)/2)/count
  box('clad',(68,yy,8.64),4.63,.31,4.64,l=0)
  panel('depart',(71.16,yy,10.07),2.43,.58,pi/2,l=0)
  if i%2==0:
   box('white',(75.6,yy,6.91),1.67,.54,1.18,l=0)
   box('mint',(76.41,yy,7.32),.086,.48,.08,l=0)
   box('ink',(76.31,yy,7.94),.14,.43,.74,l=0)
   box('sky',(75.01,yy+.237,7.74),1.34,.04,1.65,l=0)
  box('lamp',(76.26,yy,10.88),4.62,.117,.071,l=0)
 for u in (-1,1):
  belt((79.7,y+(2.7 if u>0 else -w*.46),6.343),0,4,max(5,int(w*.29)),'navy',2.14)
  cyl('alum',79,y+u*(w/2-.56),6.3,5,.25,12,l=0)
def mezzanine(a,b):
 y=(a+b)*.5
 # Round end panels roll into the recess rather than terminating at a hard corner.
 layer('Porcelain gallery',1)
 box('porcelain',(66,y,14.48),22,b-a,7.21)
 box('blackglass',(77.46,y,14.46),1.42,b-a-6,6.78,l=0)
 for yy in np.arange(a+3,b-2,2.56):box('alum',(78.35,yy,14.47),.11,.114,6.86,l=0)
 for j in range(8):
  Z=11.37+j*.907
  box('porcelain',(80.76,y,Z),5.42,b-a-6,.894)
  for s in [-1,1]:
   x1=80.5;y1=y+s*((b-a)*.5-3)
   cyl('porcelain',x1,y1,Z-.445,.888,3,24,l=0)
   box('porcelain',(77.97,y1+s*1.5,Z),5.24,3,.894,l=0)
 for s in (-1,1):
  box('tinted',(83.51,y+9.4*s,14.64),.08,5.2,5.76,l=0)
  for i in range(-2,3):box('alum',(83.57,y+9.4*s+i*1.16,14.65),.08,.113,5.95,l=0)
 box('ceillight',(83.52,y,11.24),.13,b-a-6,.07,l=0)
 box('alum',(80.1,y,10.67),7.32,b-a,.27)
 box('downlight',(83.38,y,10.484),.23,b-a-.61,.06,l=0)
def tea(x,y):
 # Hand-built tilted gaiwan, bamboo ribbon and unfurling green blades.
 layer('Tea • gilt bowl and lid',0)
 z=6.34
 def rotate(x1,y1,z1):
  return (x+x1,y+.948*y1+.318*z1,z+3.65-.318*y1+.948*z1)
 def vessel(seq,mat):
  for (r,h),(R,H) in zip(seq,seq[1:]):
   for i in range(52):
    a=tau*i/52;b=tau*(i+1)/52
    def p(t,v,Z):return rotate(v*cos(t),v*sin(t),Z)
    quad(mat,p(a,r,h),p(b,r,h),p(b,R,H),p(a,R,H),l=0)
 vessel([(1.28,-2.91),(1.48,-2.88),(1.46,-2.6),(2.19,-2.35),(2.94,-1.64),(3.51,-.63),(3.97,.73),(4.25,1),(4.21,1.11),(3.96,1.05),(3.68,.85),(3.21,.05),(2.21,-1.48),(.12,-1.85)],'porcelain')
 vessel([(4.265,1),(4.245,1.115),(4.19,1.129)],'gold')
 vessel([(1.3,-2.94),(1.52,-2.9),(1.52,-2.76)],'bronze')
 # Lid hovering above the tilted bowl on thin cables as in the 19 Feb tour.
 def lid(r,h,a):
  u,v=r*cos(a),r*sin(a)
  return (x+.676*u-.737*h+.27,y+v+3.57,z+8.03+.737*u+.676*h)
 for (r,h),(R,H) in zip([(.03,-.22),(1.11,-.12),(1.89,.09),(2.13,.27),(2.24,.42),(2.13,.5),(1.84,.4),(.72,.19),(.42,.28),(.43,.73),(.61,.81),(.58,.94)],[(1.11,-.12),(1.89,.09),(2.13,.27),(2.24,.42),(2.13,.5),(1.84,.4),(.72,.19),(.42,.28),(.43,.73),(.61,.81),(.58,.94),(.01,.99)]):
  for i in range(48):
   a,b=i*tau/48,(i+1)*tau/48
   quad('gold' if r in [2.24,.61] else 'porcelain',lid(r,h,a),lid(r,h,b),lid(R,H,b),lid(R,H,a))
 for j in range(4):
  t=lid(1.74,.44,j*pi/2)
  beam('steel',t,(*t[:2],T1(t[0])-.87),.019,l=0)
 # Delicate brush strokes and a red maker's seal follow the bowl.
 for q in [-1,1]:
  for j in range(3):
   a=(0 if q>0 else pi)+.36*(j-1)
   arc('ink',[rotate((3.93+.066*i)*cos(a+.04*i),(3.93+.066*i)*sin(a+.04*i),.14+.17*i) for i in range(5)],.041,l=0)
  letters('蜀',(x+q*4.031,y+1.36,z+3.75),.46,.47,'red',q*pi/2,l=0,f='simhei',dep=.026)
 cyl('chrome',x,y,z,.165,3.7,44,l=0)
 layer('Tea • leaf sculpture',0)
 for b in range(3):
  prev=None
  for i in range(83):
   t=i/82
   yy=y-5.35+15.7*t
   h=z+.14+1.86*exp(-t*14)+2.15*sin(t*pi*.98)**6
   xx=x+1.52*cos(t*6)+b*.25
   width=(.061+1.14*sin(t*pi))*(1 if b==0 else .71)
   A=(xx-1.87*width,yy,h+b*.15);B=(xx+1.87*width,yy,h+b*.15+.48*cos(t*6.8))
   if prev:
    quad('teagreen' if b!=1 else 'leaf',prev[0],prev[1],B,A)
    beam('lime',B,prev[1],.083,l=0)
    if i%2==0:beam('grass2',A,B,.047,l=-1)
   prev=A,B
 layer('Tea • handwoven ribbon',0)
 def path(t):
  # Continuous Catmull-Rom centre line under the slatted trusses.
  K=[(-.5,-4.3,.23),(2.7,-3.3,.94),(3.9,-.2,1.46),(2.62,3.46,2.07),(-1.78,4.68,2.79),(-4.42,1.1,3.37),(-3.45,-3.22,4.27),(-.44,-4.6,5.82),(.67,-3.05,6.21),(-.14,-.23,5.49),(-1.84,2.16,6.08),(-1.93,3.61,7.51),(-.42,5.77,8.41),(1.41,4.14,9.59),(1.12,1.38,9.47),(-.74,1.03,8.33)]
  a=max(0,min(len(K)-1.000001,t*(len(K)-1)))
  i=int(a);p=a-i
  A,B,C,D=[K[max(0,min(len(K)-1,i+j))] for j in (-1,0,1,2)]
  return add((x,y,z),tuple(.5*(2*b+(-a+c)*p+(2*a-5*b+4*c-d)*p*p+(-a+3*b-3*c+d)*p**3) for a,b,c,d in zip(A,B,C,D)))
 last=None;U=Z
 for i in range(433):
  t=i/432;o=path(t)
  T=unit(sub(path(t+.0002),path(t-.0002)))
  U=unit(cross(cross(T,U),T))
  u=add(mul(U,cos(4.32*t**2)),mul(cross(T,U),sin(4.32*t**2)))
  a=add(o,mul(u,.452));b=sub(o,mul(u,.452))
  if last:
   beam('honey',last[0],a,.028);beam('weave',last[1],b,.031)
   beam('weave',a,b,.029)
  if i%56==0:beam('steel',o,(*o[:2],T1(o[0])-.82),.014,l=0)
  last=a,b

def hall1():
 from interior import counter,belt,kiosk,planter,shop,fids,bench
 asset('T1-Interior',1)
 layer('Stone inlay',0)
 deck('jade',rect(55.03,1254.1,130.98,1574.9),1,6.314,0,0)
 for x in (83.9,98.1,111.25,122.12,125.26):box('porphyry',(x,1414.5,6.318),.52,319.6,.007)
 for y in np.arange(1260,1569,15.45):
  if abs(y-1414.5)>6 and not 1380<y<1395:box('porphyry',(93,y,6.322),75,.52,.006)
 for i in [-1,1]:box('porphyry',(93,1414.5+i*4.18,6.325),75,.22,.01)
 box('porphyry',(93,1414.5,6.326),75,1.14,.012)
 security_hall(1414.5,'B',54)
 security_hall(1265.6,'C',21.2)
 for k,(a,b) in enumerate([(1276.2,1387.5),(1441.5,1561)]):
  mezzanine(a,b)
  layer('Ticketing and baggage desks',0)
  # 36 staffed desks plus eight bag drops, split to leave the B hall clear.
  for i in range(36 if k==0 else 8):
   n=75-i if not k else 8-i
   yy=1279.28+i*2.974 if not k else 1523.04+i*3.77
   if not 40<=n<48:counter((83.8,yy,6.345),pi/2,n,0,1)
   else:
    box('porcelain',(83.73,yy,7.18),2.63,2.83,1.66)
    box('rubber',(84.18,yy,7.14),1.86,1.78,1.36)
    box('steel',(84.96,yy,6.62),1.76,1.69,.22)
    box('bal',(85.81,yy,7.419),.07,1.77,1.27)
    panel('kiosk',(85.15,yy+1.22,7.72),.54,.69,pi/2)
    panel('ck'+str(n),(84.41,yy,9.55),2.23,.967,pi/2)
    box('mint',(85.39,yy+1.08,7.08),.25,.49,.079)
    box('brushed',(84.26,yy,10.14),.08,.092,.96)
  for j in range(5 if not k else 2):
   yy=1289.95+j*20.75 if not k else 1527.45+j*17.85
   panel('sichuan' if not k else 'south',(83.97,yy,11.53),5.54,.88,pi/2)
   belt((85.26,yy-7.37,6.345),0,6,11,'navy',2.03)
  box('porcelain',(74.6,(a+b)*.5,8.38),.4,b-a,4.14)
  if k==1:
   for n,yy in enumerate((1464.5,1486,1506.5)):shop((83.59,yy,6.33),pi/2,['desk','cafe','book'][n],18.1)
  # Guide number illuminated at both ends of the laminated headrail.
  if k==0:
   for y,t in [(1292,'66 - 75'),(1347.5,'40 - 65')]:letters(t,(83.63,y,14.09),7.74,1.18,'ink',pi/2,0,dep=.069)
  else:
   letters('01 - 29',(83.64,1534.3,14.09),8.03,1.18,'ink',pi/2,0,dep=.069)
   for j in (-1,1):planter((85.84,1517+j*38,6.33))
 for i,y in enumerate([1325,1350,1466,1490]):
  layer('Small retail islands and self check-in',0)
  shop((120.3,y,6.323),-pi/2,['shop','gift','tea','flightbook'][i],14.6)
  for j in (-1,1):planter((118.8,y+j*8.57,6.331))
  for j in range(5):kiosk((114.6,y+(j-2)*1.46,6.35),-pi/2,True)
 for j,y in enumerate((1285,1331,1391,1438,1487,1549)):
  fids((102.6,y,13.05),0,T1(102.6)-.8,j%2==0)
  panel('tallB',(95.5,y,14.2),1.52,5.14,0,.14,0,two=True)
  for s in [-1,1]:cyl('steel',95.5+s*.54,y,16.74,T1(95.5)-17.46,.036,6,l=0)
 for y in (1261,1311,1400,1444,1515,1566):
  if y not in (1400,1444):bench((126.6,y,6.345),-pi/2,8)
 for y in [1280,1547]:
  for i in range(3):bench((100.3+i*2.2,y,6.35),pi/2,8)
 layer('Information islands',0)
 info((103.66,1454.6,6.35));info((102.66,1312,6.35))
 tea(118.83,1371.16)
 from chengdu_dining import hong
 hong()
 panel('branches',(52.3,1414.5,9.87),7.91,.91,pi/2,.19,0)
 # Suspended level guide over the curb entrance.
 panel('transfer2',(120.5,1425.05,10.49),6.62,1.25,pi/2,.21,0)
 for j in [-1,1]:cyl('steel',120.5,1425.05+j*2.6,11,6.92,.039,7)

