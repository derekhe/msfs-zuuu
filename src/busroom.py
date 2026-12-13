"""First-floor boarding concourses, separate from baggage return.
Nominal footprints and seating are fits to CTU concession plans, not a survey."""
from core import *
from busplan import UPPER,BAYS,B,C,GLASS,aisle
from flow import lift,well
from terminal import wall,letters
from precinct import glows
from gallery import seat
from boards import show
from shopfit import till
from retail import stores
from cuisine import menu,fridge,dishes,drinks
import core
def box1(m,x,y,z,w,d,h,l=0):box(m,(x,y,z),w,d,h,l=l)

def concession(o,r,L,D,tag):
 # Separate glazed cabinets, takeaway counter and equipment. Four independent fascia treatments.
 layer('L1 retail | '+tag,0)
 def P(*args):return pos(o,r,*args)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 A=L/2;H=2.997
 names={'S1':'花临兰州牛肉面','S4':'老四川牛肉面','S6':'川渝特产商行','S7':'巴蜀特产汇'}
 food=tag in ['S1','S4']
 coat={'S1':'porcelain','S4':'bronze','S6':'navy','S7':'oak'}[tag]
 stores.append(dict(group=core.group,kind=tag,sign=names[tag],front=o,heading=r,length=L,depth=D,light=P(0,1.381,H-.146)))
 B('aggregate',0,D/2,.012,L,D,.031)
 B('frame',0,D-.05,2.166,L,.096,4.31,1)
 for s in [-1,1]:
  B('wood',s*(A-.082),D*.5,1.965,.158,D,3.941)
  B(coat,s*(A-.106),.06,H/2,.205,.334,H-.011)
  B('brushed',s*(A-.106),.053,.157,.216,.357,.299)
 B('porcelain',0,D/2-.152,H+.099,L,D+.493,.219)
 B('clad',0,D/2,4.097,L,D,.714,1)
 B(coat,0,-.109,H+.437,L,.641,.944,1)
 B('shoplight',0,-.416,H-.037,L,.118,.056)
 B('steel',0,-.372,H+.919,L,.146,.114)
 for i in range(round(L/1.319)):
  a=-A+.632+i*1.304
  for k in (.36,D-1.082):
   cyl('alum',*P(a,k,H-.077),.063,.122,10,l=0)
   cyl('shoplight',*P(a,k,H-.097),.033,.094,9,l=0)
 for s in (-1,1):B('bronze',s*(A-.056),-.453,H+.421,.074,.067,.89)
 if tag in ('S7','S6'):
  for k in range(int(L/.076)):B('wood' if tag=='S7' else 'frame',-A+.042+k*.076,-.428,H+.426,.018,.045,.874)
 if tag=='S1':
  B('blue',-2.471,-.495,H+.423,.822,.138,.801)
  letters('花临',P(-2.46,-.618,H+.396),.684,.354,'neon',r,0,f='simhei',dep=.025)
  letters('兰州牛肉面',P(.417,-.514,H+.527),3.941,.451,'navy',r,0,f='simkai',dep=.045)
  letters('始于1799',P(.417,-.516,H+.155),1.431,.184,'navy',r,0,f='simhei',dep=.04)
 elif tag=='S4':
  B('lacquer',-2.771,-.469,H+.46,.504,.103,.514)
  letters('老四川  牛肉面',P(.326,-.511,H+.412),4.961,.476,'neon',r,0,f='simkai',dep=.073)
 elif tag=='S7':
  B('wine',-2.315,-.485,H+.434,.581,.111,.757)
  letters('中',P(-2.315,-.581,H+.598),.324,.268,'white',r,0,f='simhei',dep=.017)
  letters('客',P(-2.315,-.581,H+.29),.324,.268,'white',r,0,f='simhei',dep=.017)
  letters(names[tag],P(.405,-.552,H+.425),4.213,.58,'neon',r,0,f='simhei',dep=.095)
 else:
  letters(names[tag],P(0,-.531,H+.441),4.731,.55,'neon',r,0,f='simkai',dep=.066)
 if food:
  # Cooker, bilingual menu and damped edge-lit front.
  n=1 if D<3.4 else 2
  show('Cuisinewall',P(-1.328,D-.112,1.474),L-3.054,2.749,r,0,'kitchen')
  B('wood',A-1.382,D-.286,1.431,2.491,.322,2.816)
  fridge(P,B,A-1.386,D-.794,.035,r,1.498)
  x=-.721;w=L-2.827;y=.736
  B('wood',x,y,.527,w,.746,.961)
  B('marble',x,y,1.045,w+.093,.881,.106)
  B('brushed',x,y-.383,.132,w,.078,.146)
  B('shoplight',x,y-.381,.964,w,.078,.034)
  for j in range(round(w/.14)):B('oak',x-w/2+.057+j*.14,y-.381,.529,.06,.057,.64)
  menu('Bowls',x,.196,2.389,5.006,.598,r,P,B)
  menu('Snacks',x,.268,.538,4.58,.556,r,P,B)
  for j in [-1,1]:B('alum',x+j*2.31,.207,2.816,.058,.048,.332)
  till(P,B,x+w*.337,y,1.106,r)
  drinks(P,x+w*.201,y-.206,1.102,r)
  dishes(P,x-.893,y,1.104,r,4)
  for i in range(3):
   a=x-2.971+i*.529
   cyl('steel',*P(a,y,1.104),.227,.218,12,l=0)
   cyl('frame',*P(a,y,1.333),.07,.232,12,.066,0)
   cyl('rubber',*P(a,y,1.404),.056,.044,8,l=0)
 else:
  show('Marketwall',P(0,D-.136,1.476),L-.351,2.846,r,0,'merchandise')
  for s in (-1,1):
   u=L*s*.264;w=L*.301
   B('frame',u,.901,.138,w,.734,.181)
   B('oak',u,.901,.541,w,.825,.719)
   B('ivory',u,.901,.931,w+.067,.919,.092)
   B('shoplight',u,.445,.859,w,.034,.036)
   show('Marketwall',P(u,.465,.523),w-.137,.569,r,0,'merchandise')
   if s<0:till(P,B,u-.303,.812,.981,r)
   for j in range(2):
    for k in range(8 if s>0 else 2):
     x=u+w*.387-.211*k
     h=.319+.069*(k%3)
     B(['wine','gold','forest','bronze'][k%4],x,.741+.301*j,.976+h*.5,.197,.236,h)
     B('ivory',x,.618+.301*j,1.131,.118,.018,.138)
     B('gold',x,.741+.301*j,1.016,.201,.238,.022)
 return L*D

def dogleg(p,m,th=.137,H=4.39):
 for a,b in zip(p,p[1:]):
  beam(m,(*a,H*.5),(*b,H*.5),th,H,1)
  for z,w,k in [(.171,.231,'brushed'),(1.126,.04,'bronze'),(3.917,.051,'light')]:
   beam(k,(*a,z),(*b,z),th+.037,w,0)

def room(g,p):
 layer('Bus '+g+' | domestic lounge',1)
 X,Y,W,D=p.bounds
 a,v,r,_=UPPER[g];hole=well(1,UPPER[g])
 flat('marble',p,.035,1)
 flat('walkdeck',p,.049,1)
 flat('soffit',p.difference(hole),4.399,1)
 # Close the plenum but leave the full depth of the stair cut-out.
 for u,t in zip(hole.exterior.coords,list(hole.exterior.coords)[1:]):
  beam('pearl',(*u,5.196),(*t,5.196),.136,1.609,0)
 for i in range(len(GLASS)):
  l,h,y=GLASS[i]
  if (g=='B')!=(l<0):continue
  slots=[(x-1.574,x+1.574,2.73) for n,(x,b,s) in BAYS.items() if abs(b-y)<.097]
  wall((l,y),(h,y),.021,4.314,1.848,'faGlass',openings=slots)
  box1('frame',(l+h)*.5,y,4.961,h-l,.174,1.544,1)
  box1('brushed',(l+h)*.5,y,4.28,h-l,.267,.193)
  for n in range(round((h-l)/3.66)+1):
   x=l+(h-l)*n/round((h-l)/3.66)
   if any(u-.309<x<t+.309 for u,t,_ in slots):continue
   box1('pearl',x,y,2.13,.189,.277,4.238)
   box1('brushed',x,y,.294,.207,.286,.583)
 # Interior walls are independent of the OSM plinth.
 if g=='B':
  for x in [X,W]:dogleg([(x,Y),(x,D)],'lightwall')
 else:
  dogleg([(X,Y),(X,1126.616),(8.432,1126.616),(8.432,D)],'lightwall')
  dogleg([(14.199,D),(14.199,1126.616),(W,1126.616),(W,Y),(35.,Y)],'lightwall')
 # Linear luminous ceiling cassettes clipped to the same stair polygon.
 for n,y in enumerate(np.arange(Y+.779,D,.971)):
  u=LineString([(X+.186,y),(W-.186,y)]).intersection(p.buffer(-.078)).difference(hole.buffer(.193))
  for e in getattr(u,'geoms',[u]):
   if e.length<.346:continue
   x,b=e.bounds[0],e.bounds[2]
   for s in [-1,1]:box1('alum',(x+b)/2,y+s*.127,4.339,b-x,.038,.109)
   if n%2:
    k1=max(1,round(e.length/3.602))
    for j in range(k1):box1('ceillight',x+(j+.5)*(b-x)/k1,y,4.315,(b-x)/k1-.241,.168,.048)
   else:box1('vent',(x+b)*.5,y,4.331,b-x,.214,.094)
 for x in np.arange(X+4,W,8.21):
  for y in np.arange(Y+4,D,7.95):
   if p.contains(Point(x,y)) and hole.distance(Point(x,y))>1.:glows((float(x),float(y),4.107),8)
 lift(1,UPPER[g],g)
 layer('Bus '+g+' | foyer',0)
 # Passengers leave the escalator to an open cross aisle.
 s=1 if g=='B' else -1
 x=a+s*12.968
 panel('back'+g,(x,v,3.298),3.806,.864,r+pi/2,.134,0)
 for j in [-1,1]:box1('steel',x,v+j*1.611,4.02,.057,.057,.628)
 if g=='B':
  panel('bDoors',(-46.363,1416.391,3.212),5.059,1.013,0,.149,0,two=True)
  for k in [-1,1]:box1('chrome',-46.363+k*2.091,1416.391,4.031,.055,.055,.726)
  panel('Lake',(-38.534,1421.864,2.007),6.984,2.381,-pi/2,.163,0)
  panel('Flight',(-70.426,1415.438,2.124),7.192,2.793,pi/2,.15,0)
 else:
  panel('cDoors',(31.883,1113.427,3.275),4.191,.974,pi/2,.114,0,two=True)
  for k in (-1,1):box1('chrome',31.883,1113.427+k*1.724,4.017,.055,.055,.65)
  panel('Peaks',(39.471,1126.429,2.103),8.223,2.714,0,.157,0)
  panel('Lake',(41.711,1102.344,2.081),6.589,2.289,pi,.145,0)
  panel('wings',(14.055,1131.342,2.141),5.81,2.081,-pi/2,.117,0)

def platform(n,src=BAYS):
 x,y,s=src[n];r=pi if s==-1 else -pi/2 if s==2 else 0.
 # Local +Y points towards the apron, outward threshold centred at y=0.
 # Sign -Y faces the passenger arriving at the door.
 def P(u,t,z):return pos((x,y,z),r,u,t)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 layer('L1 | gate '+str(n),1)
 B('clad',0,-.024,2.923,3.758,.386,.446,1)
 B('mint',0,-.241,2.842,.638,.05,.132)
 for j in (-1,1):
  B('steel',j*1.556,0,1.433,.146,.355,2.806,1)
  B('shop',j*2.118,-.144,1.342,1.105,.066,2.56)
  B('honey',j*2.118,-.196,1.021,1.105,.027,.098)
  B('chrome',j*1.649,-.244,1.297,.045,.052,.798)
  B('frame',j*1.379,-.185,2.173,.187,.17,1.441)
  for k in range(4):
   a=j*1.018;b=-1.236-k*1.44
   cyl('brushed',*P(a,b,.048),.983,.036,7,l=0)
   cyl('frame',*P(a,b,.054),.049,.186,9,l=0)
   cyl('chrome',*P(a,b,.981),.067,.057,9,l=0)
   if k:B('gateblue',a,b+.719,.889,.046,1.448,.081)
  B('brushed',j*1.251,-2.526,.611,.479,.969,1.114)
  B('screen',j*1.251,-2.546,1.184,.501,.966,.066)
  B('mint',j*1.251,-2.656,1.222,.289,.262,.018)
  B('bal',j*.882,-2.252,.722,.257,.048,.746)
 B('carpet',0,-.564,.051,2.72,1.247,.019)
 panel('coach'+str(n),P(-1.089,-.327,3.659),1.403,1.038,r,.16,0)
 panel('boardBus',P(.962,-.327,3.658),2.49,.727,r,.153,0)
 for k in (-1,1):B('steel',k*1.494,-.344,4.165,.059,.056,.39)
 # Separate boarding agent console and small display, on the wider side.
 j=-1 if n in (23,25,42) else 1
 a=j*1.938 if n==25 else j*2.618
 B('frame',a,-3.128,.154,1.332,.727,.173)
 B('porcelain',a,-3.132,.622,1.39,.804,.893)
 B('marble',a,-3.124,1.092,1.563,.909,.091)
 B('brushed',a,-3.545,.765,1.418,.023,.256)
 B('screen',a,-3.021,1.364,.511,.074,.351)
 B('steel',a,-3.031,1.17,.072,.056,.193)
 B('brushed',a+j*.566,-2.927,1.251,.057,.074,2.384)
 panel('out'+str(n%4+1),P(a,-2.939,2.329),1.469,.898,r,.098,0)
 B('clad',0,1.969,-.176,5.676,4.228,.438,1)
 flat('walkdeck',Polygon([P(k,h,0)[:2]for k,h in [(-2.834,0),(2.834,0),(2.834,4.064),(-2.834,4.064)]]),.054,1)
 B('brushed',0,1.976,3.985,5.875,4.341,.382,1)
 B('zinc',0,1.968,4.213,5.991,4.413,.098,1)
 for k in (-1,1):
  a=k*2.537
  cyl('brushed',*P(a,3.633,-.638),4.616,.134,10,l=1)
  for q in range(5):cyl('rubber' if q%2 else 'yellow',*P(a,3.633,.188+q*.16),.163,.142,8,l=0)
  B('bal',a,1.892,.535,.048,3.323,.902)
  B('chrome',a,1.863,1.031,.093,3.394,.081)
  B('cool',k*1.158,2.088,3.736,.171,3.324,.054)
  for j in (-1,1):beam('frame',P(a,3.633,2.681),P(a+j*.962,3.633,3.843),.112,l=1)
 for j in range(12):B('yellow',(j-5.5)*.348,3.958,.049,.125,.223,.009)
 panel('coach'+str(n),P(0,4.154,3.557),1.39,.927,r+pi,.111,0)
 glows(P(.54,2.718,3.557),13)
def banks(x0,step,rows,y,k,col):
 for i in range(rows):
  x=x0+i*step
  for j in [-1,1]:seat((x+j*.432,y,.048),j*pi/2,k,'leather' if i%3 else col)
  box1('brushed',x,y,.682,.081,k*.717,.942)
  box1('wood',x,y,1.136,.132,k*.729,.096)
  for s in [-1,1]:
   box1('ink',x,y+s*.365*k,.702,.114,.037,.253)
   box1('mint',x,y+s*(.365*k+.017),.735,.052,.013,.062)
def amenities():
 layer('Domestic waiting • stone borders and floor inserts',0)
 # Asymmetric districts have different seating-bank lengths, including the CR-F-1E transverse rows.
 for x,y,w,d in [(-62.72,1406.19,13.912,6.982),(-63.577,1413.268,10.818,6.028),(-66.16,1423.02,7.57,6.969),(-51.52,1424.659,11.106,13.246),
                 (22.461,1116.796,16.479,6.028),(22.461,1123.516,16.479,4.522),(41.553,1106.056,13.842,5.608),(41.553,1122.374,13.842,5.604)]:
  box1('porphyry',x,y,.038,w,d,.012)
  box1('carpet',x,y,.044,w-.317,d-.312,.011)
  for i in (-1,1):box1('bronze',x,y+i*(d*.5-.087),.044,w-.04,.031,.006)
 for x,y,length in [(-54.478,1417.475,31.878),(21.612,1112.93,32.318),(32.64,1109.38,36.497),(-44.337,1404.022,11.925)]:
  for j in [-1,1]:box1('porphyry',x,y+.095*j,.037,length,.076,.012)
 # Orientation band and bronze marker at the ends of the aisle.
 for n,(x,y,s) in BAYS.items():
  for k in (-1,1):
   box1('porphyry',x+1.557*k,y-3.62*s,.038,.127,6.444,.009)
  box1('porphyry',x,y-6.848*s,.042,3.25,.181,.009)
  box1('yellow',x,y-6.816*s,.051,2.705,.048,.007)
  Bz=y-4.544*s
  for dx in [-.649,.659]:
   beam('bronze',(x+dx,Bz,.052),(x,Bz+.411*s,.052),.106,.008)
  box1('porphyry',x,y-4.598*s,.038,1.567,1.512,.009)
  letters(str(n),(x,y-4.847*s,.054),1.083,.594,'eggshell',pi if s<0 else 0,0,ground=True,dep=0)
 # Backlit directional signs visible above waiting passengers from both directions.
 for key,x,y,a in [('cDoors',17.682,1111.102,pi/2),('bDoors',-55.928,1417.446,pi/2)]:
  panel(key,(x,y,3.274),4.143,.988,a,.114,0,two=True)
  for k in (-1,1):box1('chrome',x,y+k*1.643,4.026,.054,.054,.664)
 # Common stainless bins in pairs, slanted aprons and recessed openings.
 for x,y,r in [(-39.279,1420.642,-pi/2),(-69.764,1411.463,pi/2),(14.811,1103.17,pi),(34.134,1125.948,0),(49.711,1118.297,-pi/2)]:
  def B(m,u,v,z,w,d,h):box(m,pos((x,y,z),r,u,v),w,d,h,r,0)
  for j in [-1,1]:
   a=.273*j
   B('brushed',a,0,.476,.539,.434,.846)
   B('frame',a,0,.064,.457,.418,.074)
   B('navy' if j<0 else 'green',a,-.221,.519,.428,.024,.18)
   B('white',a,-.247,.52,.106,.018,.116)
   B('rubber',a,0,.915,.457,.365,.036)
   B('brushed',a,.157,1.002,.529,.095,.237)
   B('alum',a,.034,1.123,.528,.369,.065)
 # Metal rim and indexed dial: public clocks set to the illustrative morning schedule.
 for x,y,r in [(28.471,1112.527,pi/2),(-50.633,1414.868,pi/2)]:
  def P(u,v,z=0):return pos((x,y,3.514),r,u,v,z)
  tube('frame',P(0,-.094),P(0,.094),.443,40,l=0)
  for s in (-1,1):
   tube('ivory',P(0,s*.093),P(0,s*.104),.411,36,l=0)
   for i in range(12):
    u=sin(i*pi/6);v=cos(i*pi/6)
    beam('ink',P(.308*u,s*.123,.308*v),P(.383*u,s*.123,.383*v),.021,.021)
   for t,w,h,m in ((10.12,.034,.233,'ink'),(2.31,.026,.321,'ink'),(4.65,.011,.346,'wine')):
    beam(m,P(0,s*.146),P(-s*h*sin(t*pi/6),s*.146,h*cos(t*pi/6)),w,w)
   tube('bronze',P(0,.146*s),P(0,.172*s),.033,10,l=0)
  box1('brushed',x,y,4.15,.067,.067,.507)
 layer('25 • passage panels',0)
 for i in range(11):
  b=1126.901+i*.904
  box1('oak',8.525,b,1.918,.048,.833,3.286)
  box1('bronze',8.561,b-.447,2.167,.029,.051,4.25)
 for art,y in [('Tofu',1128.103),('River',1130.366),('Noodles',1132.671)]:
  box1('bronze',8.595,y,2.026,.093,1.231,2.311)
  sign(art,(8.671,y,2.026),1.161,2.227,pi/2,0,'wallart')
def remote_rooms():
 # T1 gates on both faces of the finger. 25 uses its own narrow channel around the arrivals escalator.
 asset('T1-Base',2)
 room('B',B)
 room('C',C)
 for n in BAYS:platform(n)
 asset('T1-Bus-Interior',1)
 amenities()
 concession((-62.102,1400.942,.038),pi,10.748,37/10.748,'S4')
 concession((-66.827,1429.244,.038),0,6.971,21/6.971,'S7')
 concession((8.793,1108.65,.038),pi/2,10.137,33/10.137,'S1')
 concession((8.793,1119.571,.038),pi/2,8.781,3.208,'S6')
 layer('B • charging seats',0)
 banks(-68.213,2.744,5,1406.092,8,'pew')
 banks(-67.693,2.742,4,1413.268,7,'pew')
 banks(-68.611,2.468,3,1423.021,8,'clayseat')
 banks(-55.707,2.807,4,1421.317,7,'pew')
 banks(-55.707,2.807,4,1428.306,6,'pew')
 layer('C • gate lounge seating',0)
 banks(15.481,2.335,7,1116.806,7,'pew')
 banks(15.481,2.335,7,1123.362,4,'pew')
 for y in (1106.018,1122.344):banks(35.922,2.811,5,y,6,'pew')
 from interior import planter
 for x,y in [(-54.338,1418.247),(-41.69,1424.94),(-63.762,1417.35),(9.354,1114.541),(30.844,1121.298),(48.03,1120.516)]:
  planter((x,y,.048),.681 if x==-54.338 else .928)

