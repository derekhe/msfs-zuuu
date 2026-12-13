"""T2 upper public mezzanine. Long concessions and island shops next to the balcony."""
from core import *
from umplan import X0,X1,Y0,Y1,H0,H1,CX,RUN,FLIGHTS,PODS,BANK
from umplan import surface as floor_shape
from chengdu_dining import Unit
from terminal import letters,T2
from interior import bench,planter
from shopfit import till,chair
from cuisine import dishes,fridge,drinks
from boards import show
import core
def collider():
 flat('walkdeck',floor_shape(),H1,2)
 for y,s in FLIGHTS:
  def P(u,v,z):return CX-v*s,y+u*s,z
  quad('walkdeck',P(-.08,-2.16,H0),P(RUN+.082,-2.16,H1),P(RUN+.082,2.16,H1),P(-.08,2.16,H0),l=2)
def rail(a,b,l=0):
 n=max(1,round(dist(a,b)/2.94))
 for i in range(n):
  p=mix(a,b,i/n);q=mix(a,b,(i+1)/n)
  k=unit(sub(q,p));v=mul(k,.027)
  p=add(p,v);q=sub(q,v)
  quad('bal',add(p,(0,0,.086)),add(q,(0,0,.086)),add(q,(0,0,1.197)),add(p,(0,0,1.197)),l=l)
  cyl('chrome',*p,1.232,.041,7,l=l)
 for z,w,h,m in [(.067,.192,.119,'alum'),(1.188,.124,.072,'brushed'),(.994,.044,.026,'silver')]:
  beam(m,add(a,(0,0,z)),add(b,(0,0,z)),w,h,l)
def stairs(y,s,n):
 r=s*pi/2
 def P(u,v,z):return CX-s*v,y+s*u,H0+z
 def B(m,u,v,z,w,d,h,l=0):box(m,P(u,v,z),w,d,h,r,l)
 layer('4F • Escalators '+str(n),0)
 h=H1-H0
 # Horizontal comb plates meet 35 real risers. The continuous collision ramp is shared with walkmesh.
 for lane in [-1.043,1.043]:
  for i in range(35):
   a=RUN/35;z=h*(i+1)/35
   B('trim',a*(i+.5),lane,z-.111,a+.003,1.832,.222)
   quad('tread',*[P(a*(i+u),lane+v,z+.002) for u,v in [(0,-.91),(1,-.91),(1,.91),(0,.91)]],uv=((0,0),(0,.75),(4,.75),(4,0)),l=0)
   B('yellow',a*(i+.045),lane,z+.004,.027,1.804,.014)
  for k in [-1,1]:
   v=lane+k*.913
   for d,w,b,m in [(-.155,.133,.611,'brushed'),(.608,.06,1.132,'bal'),(1.231,.134,.11,'rubber'),(.164,.11,.034,'lamp')]:
    beam(m,P(-.04,v,d),P(RUN+.055,v,h+d),w,b,0)
   for f in [0,1]:
    d=RUN*f;z=h*f;j=1 if f else -1
    B('steel',d+j*.45,v,z+.111,.915,.114,.206)
    B('bal',d+j*.448,v,z+.687,.909,.06,.971)
    B('rubber',d+j*.374,v,z+1.223,.758,.137,.107)
    arc('rubber',[P(d+j*(.742+.327*sin(t*pi/9)),v,z+.904+.319*cos(t*pi/9))for t in range(10)],.129,.093,0)
    B('frame',d+j*.692,v,z+.386,.315,.168,.409)
    B('mint' if (k==1)==bool(f) else 'hot',d+j*.86,v,z+.355,.038,.118,.087)
  B('steel',-.458,lane,.004,.942,1.822,.019)
  B('steel',RUN+.45,lane,h+.016,.888,1.818,.031)
  for i in range(8):
   B('trim',-.165-.081*i,lane,.018,.018,1.734,.011)
   B('trim',RUN+.15+.081*i,lane,h+.04,.018,1.734,.01)
 beam('alum',P(-.04,0,-.289),P(RUN+.169,0,h-.289),4.118,.417,1)
 for x in (-2.139,2.139):rail(P(4.067,x,h),P(RUN-.14,x,h))
 rail(P(4.075,-2.141,h),P(4.075,2.141,h))
 panel('to4f',P(-1.532,0,3.893),3.893,.981,r-pi/2,.144,0)
 for t in [-1,1]:B('steel',-1.532,t*1.492,5.061,.057,.057,1.673)
 panel('from4f',P(RUN+.858,0,h+3.044),3.213,.886,r+pi/2,.159,0)
 B('chrome',RUN+.858,-1.621,h+1.766,.09,.096,3.521)
 B('chrome',RUN+.858,1.621,h+1.766,.09,.096,3.521)
def deck4():
 asset('T2-Balcony',1)
 layer('4F • Continuous mezzanine',1)
 g=floor_shape();flat('tile',g,H1-.012,1)
 for t in cdt(g).geoms:
  p=list(t.exterior.coords)[:3]
  if t.exterior.is_ccw:p.reverse()
  face('soffit',[(*a,H1-.764) for a in p],l=1)
 for ring in [g.exterior,*g.interiors]:
  for a,b in zip(ring.coords,list(ring.coords)[1:]):
   quad('clad',(*a,H1-.79),(*b,H1-.79),(*b,H1-.019),(*a,H1-.019),l=1)
 for a,b in [((X0,Y0),(X1,Y0)),((X1,Y0),(X1,Y1)),((X1,Y1),(X0,Y1))]:
  rail((*a,H1),(*b,H1))
  for m,d,w,h in [('alum',-.578,.27,.658),('lamp',-.224,.17,.05),('brushed',-.12,.25,.177)]:
   beam(m,(*a,H1+d),(*b,H1+d),w,h,1)
 for i in range(13):
  y=419.11+15.984*i
  for x in [152.84,162.3,175.653]:
   h=T2(x)-.95
   if x<173 or not 489<y<552:cyl('porcelain',x,y,H1-.1,h-H1,.297,12,l=1)
   if x<173 or not 489<y<552:cyl('brushed',x,y,H1,.582,.336,12,l=0)
   if x>170:
    cyl('alum',x,y,8.411,5.61,.297,10,l=1)
    cyl('brushed',x,y,8.412,.594,.33,10,l=0)
    cyl('lamp',x,y,13.813,.089,.588,10,l=0)
 for y in [427.6,462.71,517.5,580.37,611.6]:
  panel('Flight' if y in [427.6,517.5,611.6]else 'Lake',(X1+.189,y,H1+1.041),11.2,3.212,pi/2,.244,0)
  for t in (-1,1):box('steel',(X1+.075,y+4.89*t,H1+1.18),.19,.091,3.045,l=1)
 asset('T2-Interior',1)
 for i,v in enumerate(FLIGHTS):stairs(*v,i+1)
 # Restroom / service core backs onto the curtain wall, with arcade circulation on both sides.
 layer('4F • Service cores',0)
 for y,w in [(449.03,65.75),(508.7,49.01),(572.59,73.87)]:
  box('porcelain',(152.535,y,16.627),12.428,w,3.85,l=1)
  box('clad',(152.53,y,18.624),12.68,w+.111,.129,l=1)
  box('trim',(158.803,y,H1+.11),.12,w,.203)
  for i in range(int(w/1.083)):
   box('lightwall',(158.761,y-w/2+.621+i*1.083,16.758),.041,1.069,3.57)
  for j in [-1,1]:
   u=y+j*w*.304
   box('frame',(158.827,u,16.065),.196,2.59,2.771)
   box('grey',(158.95,u,16.071),.063,2.437,2.687)
   box('steel',(159.01,u-.937,15.746),.097,.055,.549)
   panel('umwc',(158.988,u,17.978),2.371,.641,pi/2,l=0)
 # Small directional lightboxes and framed cultural artwork at human height.
 for i,y in enumerate([425.146,447.788,460.772,483.48,501.623,519.196,546.162,575.26,586.18,604.36]):
  if min(abs(y-b-j*w*.304) for b,w in [(449.03,65.75),(508.7,49.01),(572.59,73.87)] for j in (-1,1))<4.2 or 480.55<y<485.04:continue
  box('bronze',(158.839,y,16.518),.152,4.348,2.178)
  sign('Qingcheng' if i%2 else 'Kuanzhai',(158.929,y,16.518),4.224,2.076,pi/2,0,'mural')
  box('lamp',(158.948,y,17.65),.115,4.34,.044)
 for y in [425,492.628,551.3,610.6]:
  for j in (-1,1):bench((160.207,y+j*3.493,H1),pi/2,6)
  planter((160.189,y,H1),1.075)
 for x in [161.12,166.03]:
  box('porphyry',(x,(Y0+Y1)/2,H1-.005),.208,Y1-Y0-.27,.011)

def strip_shell(q,edge,ceiling='porcelain',z=4.136):
 a=q.a;w=q.w;d=q.d;B=q.B;h=q.h
 B('ink',0,d*.5,.022,w,d,.039)
 B('tile',0,d*.5,.044,w-.101,d-.05,.016)
 B('white',0,d-.119,z*.5,w,.218,z,1)
 B('clad',0,d*.5,z,w,d,.151,1)
 B(ceiling,0,d*.5,h+.038,w-.141,d-.035,.084)
 B(edge,0,-.106,h+.369,w,.381,.817,1)
 B('light',0,-.273,h-.037,w-.064,.087,.033)
 for s in [-1,1]:
  B('eggshell',s*(a-.099),d*.5,z*.5,.187,d,z,1)
  B('brushed',s*(a-.126),d*.5,.16,.201,d,.22)
  B(edge,s*(a-.187),-.012,h*.5,.341,.285,h)
  B('trim',s*(a-.187),-.012,.17,.356,.312,.25)
 for i in range(int(w/2.525)):
  for y in [1.364,d-2.464]:q.light((i-(int(w/2.525)-1)*.5)*2.524,y)
def drinks_station(q,x,y,width):
 B=q.B;P=q.P
 B('frame',x,y,.489,width,.742,.864)
 B('marble',x,y,.967,width+.115,.817,.089)
 for i in [-1,1]:
  a=x+i*width*.241
  B('steel',a,y,1.548,width*.431,.62,1.079)
  B('trim',a,y-.237,1.341,width*.425,.176,.56)
  B('rubber',a,y-.313,1.831,width*.423,.065,.336)
  for k,m in enumerate(('cinnabar','navy','green','honey')):
   u=a+width*(k-1.5)*.097
   B(m,u,y-.354,1.839,width*.078,.038,.228)
   B('chrome',u,y-.389,1.61,.047,.131,.141)
   if k==1:
    cyl('porcelain',*P(u,y-.401,1.019),.165,.035,8,.051,l=0)
def fast_seat(q,x,y,s,i):
 B=q.B;P=q.P;r=q.r
 # Dual rows of soft booths along the wall, front tables clear of the entrance.
 B('trim',x,y,.161,1.34,.566,.213)
 B('oak',x,y,.365,1.429,.728,.182)
 B('leather',x,y,.528,1.431,.714,.156)
 B('oxblood',x,y+.324,.944,1.439,.148,.777)
 B('chrome',x,y+.324,1.367,1.471,.157,.058)
 B('trim',x,y-.768,.412,.101,.101,.679)
 B('white',x,y-.759,.798,1.265,.706,.095)
 B('trim',x,y-.762,.106,.611,.434,.079)
 for j in [-1,1]:chair(P(x+j*.322,y-1.439,.016),r+pi)
 q.pendulum(x,y-.768,2.197,'lacquer' if i%3 else 'frame',.902)
 if i%2:
  B('rubber',x,y-.714,.861,.461,.279,.024)
  for k in [-1,1]:
   u=x+.162*k
   cyl('white',*P(u,y-.714,.873),.143,.039,9,.051,l=0)
   cyl('lacquer',*P(u,y-.714,.94),.049,.046,9,.05,l=0)
   cyl('eggshell',*P(u,y-.714,1.016),.017,.056,9,l=0)
  B('red',x,y-.726,.925,.162,.157,.101)
  B('ivory',x,y-.726,.979,.168,.161,.018)
def order_pad(q,x,y,key):
 B=q.B;P=q.P
 B('trim',x,y,.106,.641,.536,.083)
 B('brushed',x,y,.662,.267,.217,1.107)
 B('porcelain',x,y,1.469,.711,.281,1.339)
 B('frame',x,y-.146,1.64,.594,.062,.829)
 q.sign('Fast'+str(key),x,y-.181,1.735,.547,.594,0,'fastmenu')
 B('mint',x,y-.188,1.319,.369,.021,.051)
 B('rubber',x-.116,y-.223,1.057,.27,.197,.128)
 B('screen',x+.16,y-.172,1.056,.183,.128,.145)
def fast_counters(q,x,y,w,mac=False):
 B=q.B;P=q.P;C='safety' if mac else 'sunred'
 B('trim',x,y,.551,w,.911,1.013)
 B('oak',x,y-.448,.557,w-.027,.039,.921)
 B('brushed',x,y-.471,.142,w-.036,.041,.118)
 B(C,x,y-.47,.872,w-.025,.051,.166)
 B('marble',x,y,1.072,w+.108,.988,.101)
 B('light',x,y-.466,.994,w-.018,.061,.044)
 for i in range(2):till(P,B,x+w*(.279-.232*i),y,1.128,q.r)
 B('frame',x,y+.217,2.739,w-.08,.238,1.191)
 for j in range(8):
  u=x+(j-3.5)*(w-.16)/8;d=(w-.16)/8
  q.sign('Fast'+str((4 if mac else 0)+([0,1,2,3,1,2,3,0][j])),u,y+.089,2.729,d-.041,1.084,0,'fastmenu')
  B('chrome',u,y+.23,3.36,.038,.119,.115)
 B('cool',x,y+.128,2.123,w-.15,.083,.036)
 for j in range(3):
  u=x-w*.43+j*.379
  for i in range(6):
   cyl('eggshell',*P(u,y,1.129+.029*i),.132,.049,8,.063,0)
   cyl(C,*P(u,y,1.206+.029*i),.041,.062,8,.066,0)
 B('steel',x,y+1.952,.612,w,.718,1.147)
 B('brushed',x,y+1.952,1.194,w+.049,.84,.061)
 for j in range(5):
  u=x+w*(j-2)*.185
  B('chrome',u,y+1.807,1.542,w*.175,.664,.623)
  B('trim',u,y+1.458,1.539,w*.156,.073,.492)
  B('ceillight',u,y+1.404,1.688,w*.14,.042,.063)
  for i in range(4):B('oak',u+w*(i-1.5)*.033,y+1.436,1.404,w*.029,.109,.143)
def restaurant2D():
 x,y,w,d=BANK
 layer('4F • UM-F-2D',0)
 q=Unit('UM-F-2D','KFC 肯德基',(x,y,H1),pi*.5,w,d,3.46)
 strip_shell(q,'sunred')
 P=q.P;B=q.B;a=q.a
 B('ink',0,0,3.917,14.77,.635,.979)
 q.txt('KFC',-1.711,-.383,3.916,3.158,.753,'neon','arialbd',.063)
 q.txt('肯德基',1.633,-.381,3.937,2.957,.686,'neon','simhei',.062)
 for s in [-1,1]:
  for j in range(9):B('white',s*(7.564+.484*j),-.317,3.836,.234,.034,.782)
  # Warm-colour terminal walls with locally designed artwork and tray returns.
  u=s*(a-.211)
  B('coffeem',u,d*.51,1.882,.071,d-.644,3.052)
  q.sign('Rooster',u-.047*s,d*.51,2.037,d-.714,2.661,-s*pi/2,'mural')
  B('trim',u-.391*s,3.293,.167,.682,1.863,.229)
  B('oak',u-.391*s,3.293,.639,.671,1.854,.801)
  B('trim',u-.391*s,3.293,1.081,.756,1.917,.098)
  for j in (-1,1):
   B('rubber',u-.739*s,3.293+j*.452,.683,.026,.603,.357)
   B('chrome',u-.761*s,3.293+j*.452,.765,.019,.532,.138)
  q.txt('KFC',s*17.617,-.379,3.85,2.58,.647,'neon','arialbd',.075)
  B('trim',s*16.625,0,.397,15.29,.161,.689)
  B('oak',s*16.625,0,.739,15.335,.262,.119)
  B('glass',s*16.625,.013,2.109,15.284,.057,2.598)
  B('eggshell',s*16.625,-.035,1.472,15.284,.053,.074)
  B('light',s*16.625,.089,.674,15.251,.024,.06)
  for j in range(7):B('trim',s*(8.945+j*2.568),-.032,1.769,.104,.165,3.424)
  # Continuous standing bar, stools and a rear row of booths.
  B('oak',s*16.599,.426,1.134,14.898,.652,.094)
  for i in range(9):
   u=s*(9.477+i*1.763)
   fast_seat(q,u,d-.646,s,i)
   B('frame',u,.441,.584,.103,.394,1.022)
   for j in [-1,1]:
    v=u+j*.43
    cyl('steel',*P(v,1.021,.061),.067,.226,8,l=0)
    cyl('chrome',*P(v,1.021,.124),.613,.046,8,l=0)
    cyl('lacquer' if i%3 else 'trim',*P(v,1.021,.721),.102,.196,10,l=0)
  B('oak',s*16.593,d-.28,2.394,15.855,.117,2.176)
  for j in range(4):
   u=s*(10.948+3.774*j)
   B('white',u,d-.351,2.395,1.423,.061,1.423)
   q.sign('Fast'+str(j if s>0 else 3-j),u,d-.39,2.395,1.331,1.331,0,'fastmenu')
  B('wood',s*8.222,d-1.675,1.547,.228,3.11,3.049)
  for j in (0,1):order_pad(q,s*(5.626+j*.95),.915,j if s>0 else 2+j)
  q.pot(s*8.026,.844,.919)
  q.txt('点 单' if s>0 else '取 餐',s*5.629,-.386,3.86,1.429,.378,'neon','simhei')
 fast_counters(q,.102,d-2.748,9.914)
 drinks_station(q,6.191,d-1.085,2.804)
 B('white',-6.721,d-2.799,.526,2.167,.846,.945)
 B('marble',-6.721,d-2.799,1.071,2.284,.917,.146)
 fridge(P,B,-6.293,d-.741,.038,q.r,1.605)
 B('clad',.128,d-.532,2.47,10.461,.462,1.956)
 for j in range(2):
  for i in range(3):
   u=-6.143-i*.482
   B('lacquer',u,d-2.821,1.308+j*.288,.315,.169,.275)
   B('ivory',u,d-2.821,1.452+j*.288,.316,.168,.018)

def noodle(i,pod):
 x,y,w,d=pod
 n='滇百年' if not i else '愚小面';m='frame' if not i else 'oxblood'
 layer('4F • '+n,0)
 q=Unit('rice' if not i else 'noodles4F',n,(x,y,H1),-pi/2,w,d,3.501)
 B=q.B;P=q.P
 strip_shell(q,m,'brushed')
 q.txt(n,-1.31,-.404,3.852,2.986,.665,'neon','STXINGKA',.069)
 q.txt('云南小锅米线' if not i else '重庆小面',1.86,-.371,3.806,2.44,.351,'light','simhei')
 for s in [-1,1]:
  for k in range(26):B('oak',s*(3.491+k*.143),-.316,3.851,.03,.046,.788)
  B('wood',s*(w/2-.32),d*.5,1.564,.221,d-.146,3.075)
  for j in range(5):
   v=1.602+j*1.861
   B('white',s*(w/2-.479),v,2.195,.083,1.131,1.396)
   q.sign('Dish'+str((j+2+4*(i+1)*s)%16),s*(w/2-.529),v,2.195,1.061,1.327,-s*pi/2,'chaophoto')
  for j in range(24):B('oak',s*(4.415+j*.114),1.44,3.408,.063,2.863,.122)
 from chengdu_dining import bistro_seats
 for j in range(3):
  for k in range(2):
   a=-5.518+j*2.266;v=1.719+k*3.195
   bistro_seats(q,a,v,j+k*2+i,4)
   q.pendulum(a,v,2.359,'bronze' if i else 'frame',.855)
 for j in range(2):
  v=1.97+j*3.287
  bistro_seats(q,5.165,v,j+i+1,4)
  q.pendulum(5.165,v,2.54,'bronze',1.127)
 # Right-hand open aisle from the older upper mall, going to a lit service counter.
 B('porcelain',-.242,7.346,.591,10.481,.731,1.074)
 B('marble',-.242,7.346,1.151,10.594,.924,.116)
 B(m,-.242,6.942,.601,10.441,.096,.857)
 B('lamp',-.242,6.938,1.069,10.405,.082,.059)
 for j in range(81):B('oak',-5.381+j*.128,6.869,.613,.027,.075,.825)
 B('trim',-.245,7.551,2.731,10.506,.174,1.277)
 for j in range(9):q.sign('Dish'+str((7+j-6*i)%16),-4.858+1.152*j,7.451,2.742,1.139,1.191)
 B('lamp',-.227,7.522,2.082,10.402,.137,.035)
 B('brushed',-.247,d-.677,1.612,10.184,1.013,3.184)
 show('Cuisinewall',P(-.225,d-1.214,1.641),10.066,3.18,q.r,0,'kitchen')
 # Return wall seen from the upper walkway. A solid lighting chase hides the backs of the ovens.
 B('brushed',0,d-.033,1.744,w-.16,.123,3.431)
 B('espressobrown',0,d+.058,1.745,w-.245,.109,3.277)
 q.sign('Kuanzhai' if i else 'Qingcheng',0,d+.129,1.81,8.455,2.478,pi,'mural')
 B('lamp',0,d+.145,3.106,8.442,.081,.053)
 for k in (-1,1):
  B('birch',k*5.777,d+.134,1.732,2.801,.111,2.968)
  for j in range(18):B('wood',k*(4.466+j*.153),d+.197,1.701,.071,.112,2.879)
 fridge(P,B,6.298,d-.845,.055,q.r,1.302)
 dishes(P,-3.868,7.105,1.219,q.r,6)
 drinks(P,-1.143,7.243,1.219,q.r)
 for a in (1.774,3.693):till(P,B,a,7.32,1.212,q.r)
def lounge(i,pod):
 # Only the shell is legible on the unit map, so leave these as unbranded public seating.
 x,y,w,d=pod;layer('4F • Gallery seating',0)
 box('jade',(x+d*.5,y,H1+.014),d-.05,w-.07,.052)
 for j in [-1,1]:
  u=x+d*(.528+j*.435)
  for v,length in ([(y-4.004,4.934),(y+4.004,4.934)] if j<0 else [(y,12.948)]):
   box('oak',(u,v,H1+.428),.599,length,.709)
   box('porcelain',(u,v,H1+.81),.65,length+.098,.074)
  for v in range(6):
   b=y+(v-2.5)*2.119
   if j<0 and abs(v-2.5)<1.2:continue
   planter((u,b,H1+.861),.581)
  for k in range(3):
   a=x+d/2-2.836+k*2.758
   for s in [-1,1]:bench((a+s*.408,y+j*3.754,H1+.044),s*pi/2,7)
 # Rear-mounted display facing the main area.
 if i==2:
  box('brushed',(x+d-.196,y,H1+1.696),.236,7.799,3.433)
  sign('Qingcheng',(x+d-.051,y,H1+1.723),7.694,3.242,pi/2,0,'mural')
  sign('Kuanzhai',(x+d-.342,y,H1+2.254),7.692,2.239,-pi/2,0,'mural')
 rail((x+.04,y-w/2+.032,H1),(x+d-.04,y-w/2+.032,H1))
def upper():
 state=rng.getstate()
 deck4()
 restaurant2D()
 for i,pod in enumerate(PODS):
  if i<2:noodle(i,pod)
  else:lounge(i,pod)
 rng.setstate(state)


