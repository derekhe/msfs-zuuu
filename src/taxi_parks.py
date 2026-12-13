"""Additional landside activity distinct from ramp parking.
Public CTU diagrams used for approximate envelopes, not tenant names or floor plans.
Building façades, furniture and foliage are visual reconstructions.
"""
from core import *
from plazas import kerb,lamp,meadow,lightpost,building,stone,bench,wayfind
from camphor import tree,bush
from terminal import letters
from arrival_roads import arrow
from curbtaxis import sedan
from collections import Counter
from shapely import get_parts
F={i:p for i,t,p in features}

def rank(group):
 # Twelve pairs of staging lines split by a narrow raised island outside T2.
 from parking import compact
 R=random.Random(29);count=0
 asset(group(2,412,819))
 layer('Taxi stacking and release lanes',1)
 for band in (0,1):
  y0=788.94 if not band else 826.81
  for j in range(12):
   short=band==1 and j>=8
   start=322.952 if short else 315.88
   end=392.208 if short else 414.694
   a=y0+j*2.974
   y=a+1.487
   strip('paint',(start,a,.076),(end,a,.076),.164 if not j%2 else .089,1) if not j%2 else dashes('paint',(start,a,.076),(end,a,.076),.101,2.427,3.411,0)
   if j==11:strip('paint',(start,a+2.974,.076),(end,a+2.974,.076),.128,1)
   for x in [start+3.64,end-3.923]:arrow((x,y,.074),pi,3.482)
   for x in [start+.3,end-.21]:strip('paint',(x,a+.081,.077),(x,a+2.872,.077),.209,0)
   if j in (3,8,11):continue
   for k in range(R.randint(4,10)):
    x=start+8.57+6.139*k+R.uniform(-.32,.32)
    if x>end-4.47:break
    r=pi+R.uniform(-.013,.016)
    o=(x,y+R.uniform(-.066,.066),.068)
    if k==0 or j in (0,11) and k<4:sedan(o,r,True,False)
    else:
     compact(o,r,'taxi',False,True)
     box('car',(x-.944,y,1.06),2.334,1.609,.126,r,l=0)
     box('light',(x+.241,y,1.622),.23,.686,.16,r,l=0)
    count+=1
 layer('Taxi centre island and lamps',1)
 median=LineString([(317.853,825.737),(413.48,825.737)]).buffer(.863,quad_segs=4)
 extrude('concrete',median,.039,.216,'parkGrass',1);kerb(median,.281,.109)
 for x in [322,366,409]:lightpost(x,825.746,18.21,True)
 for x in [317,355,394]:
  for y in [786.377,864.74]:lightpost(x,y,12.132)
 layer('Taxi feeder alignment',0)
 for y in [777.016,780.515,784.032]:
  strip('paint',(302,y,.071),(478.577,y,.071),.131,0)
 for y in [778.719,782.243]:
  for x in range(306,478,25):arrow((x,y,.076),pi,4.068)
 for y in [310.272,417.31]:
  for x in np.arange(777.21,784,.729):strip('paint',(y-1.691,x,.073),(y+1.649,x,.073),.401,0)
 for i in [0,1]:
  y=790.34+39.674*i
  for j in range(3):
   box('ink',(316.62,y+10.91*j,1.241),.273,.224,2.48,l=0)
 return count


def plant(x,y,z,s=1):
 box('greyblue',(x,y,z+.44*s),2.616*s,1.691*s,.879*s,l=1)
 box('alum',(x,y,z+.927*s),2.724*s,1.751*s,.112*s,l=1)
 for d in [-.618,.618]:
  cyl('frame',x+d*s,y,z+.946*s,.138*s,.493*s,10,l=0)
  for j in range(4):box('steel',(x+d*s,y,z+1.094*s),.964*s,.032*s,.028*s,j*pi*.25,0)
  cyl('steel',x+d*s,y,z+1.093*s,.096*s,.123*s,6,l=0)
 for i in range(5):box('frame',(x,y,z+(.143+.13*i)*s),2.648*s,1.722*s,.049*s,l=0)
def enclosure(title,poly,height,floors=1,accent='chalk',signs=None,window=True):
 # Generic public-facing envelope for low airport service buildings.
 from shapely.geometry.polygon import orient
 poly=orient(poly,sign=1.)
 building(title,poly)
 a,b,c,d=poly.bounds
 h=height
 layer(title+'  •  street wall',2)
 extrude('chalk',poly,-.625,h+.625,'greyblue',2)
 def ring(col,w,Zp,sz,l=1):
  for A,B in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
   beam(col,(*A,Zp),(*B,Zp),w,sz,l)
 ring(accent,.394,h-.412,.916)
 ring('silver',.485,h+.121,.174)
 ring('frame',.298,.296,.471)
 for f in range(1,floors):ring('brushed',.261,f*(h-.846)/floors,.179)
 layer(title+'  •  louvres and lighting',1)
 for ix,(A,B) in enumerate(zip(poly.exterior.coords,list(poly.exterior.coords)[1:])):
  span=dist(A,B)
  if span<1.56:continue
  r=atan2(B[1]-A[1],B[0]-A[0]);orig=(*mix(A,B,.5),0)
  def P(*q):return pos(orig,r,*q)
  def W(m,u,v,z,w,b0,d0,l=0):box(m,P(u,v,z),w,b0,d0,r,l)
  n=max(1,round(span/3.938));pitch=span/n
  W('frame',0,-.114,h-1.,span,.151,.091,1)
  for j in range(n):
   u=-span*.5+pitch*(j+.5)
   if (j%2)==0 and span>18:W('steel',u-.472*pitch,-.081,h*.46,.078,.153,h*.88)
   for k in range(floors):
    z0=k*(h-.846)/floors
    if k==0 and j==n//2 and span>8:
     W('dark',u,-.066,1.629,2.895,.152,3.052,1)
     W('glaze',u,-.184,1.582,2.718,.11,2.817,1)
     W('alum',u,-.251,1.512,.078,.084,2.761)
     for sg in (-1,1):W('chrome',u+.159*sg,-.319,1.36,.044,.065,.536)
     W('clad',u,-.76,3.233,3.641,1.542,.206,1)
     W('neon',u,-1.45,3.124,3.568,.083,.039,0)
     if span>20.4:lamp(*P(u,-1.17,3.04),13)
     continue
    if window and (span>13 or span>6 and j%2==0):
     u0=min(2.914,pitch*.794)
     W('greyblue',u,-.067,z0+2.078,u0+.169,.158,1.923,1)
     W('glaze' if (j*7+k*19)%15 else 'lightwall',u,-.157,z0+2.081,u0,.061,1.717,1)
     W('alum',u,-.197,z0+2.074,.062,.072,1.712)
     W('silver',u,-.211,z0+2.543,u0,.082,.081)
     W('brushed',u,-.154,z0+1.092,u0+.185,.338,.131)
     if span>22:
      W('chalk',u,-.319,z0+3.081,u0+.35,.677,.095)
    else:
     W('dark',u,-.081,z0+2.202,min(2.67,pitch*.641),.158,1.624,1)
     for m in range(8):W('steel',u,-.184,z0+1.523+.191*m,min(2.696,pitch*.652),.14,.073)
  if signs and signs.get(ix):
   msg=signs[ix]
   W('ink',0,-.298,h-.476,min(span-.112,len(msg)*1.176+.941),.141,.811,1)
   letters(msg,P(0,-.392,h-.464),min(span*.868,len(msg)*.897),.574,'ivory',r,0,f='simhei',dep=.036)
 layer(title+'  •  roof plant',0)
 inner=poly.buffer(-2.388,quad_segs=1)
 for j in np.arange(a+4.925,c-1.79,12.985):
  for y in np.arange(b+3.978,d-2.174,14.944):
   if not inner.contains(Point(j,y)):continue
   if poly.area<330 or (round(y/3.)+round(j/4))%4==0:plant(j,y,h,.873)
   elif round(j/4)%2:
    box('ivory',(j,y,h+.189),2.506,4.063,.298,l=0)
    box('glass',(j,y,h+.348),2.306,3.858,.092,l=0)
    box('alum',(j,y,h+.422),2.298,.125,.087,l=0)
   else:box('brushed',(j,y,h+.216),1.401,1.402,.404,l=0)
 if max(c-a,d-b)>18:
  for x in np.arange(a+.5,c,6.721):
   for g in get_parts(poly.intersection(LineString([(x,b-1),(x,d+1)]))):
    if g.geom_type=='LineString' and g.length>.63:beam('steel',(*g.coords[0],h+.044),(*g.coords[-1],h+.044),.057,.075,0)
def station():
 # The attachment marks unit 2 as the taxi management building. The public notice
 # gives 38.2 square metres for a quick-service counter. This is an illustrative fit-out.
 from retail import spec,shop
 from boards import show
 spec['streetBowl']=('面食  米粉','Cuisinewall','wine','oak','simhei')
 h=4.638
 x,y=429.62,792.134;w=7.124;depth=38.2/w
 title='T2  •  taxi service point 2'
 building(title,rect(x,787.33,439.589,804.735))
 layer(title,1)
 stone(rect(427.372,786.606,439.795,805.24),.139,'plazaGranite')
 box('concrete',(434.557,796.031,.018),10.084,17.449,.239,l=2)
 box('ivory',(437.342,796.023,h*.5),4.487,17.421,h,l=2)
 box('white',(432.362,788.02,h*.5),5.458,1.371,h,l=1)
 box('white',(432.362,800.138,h*.5),5.458,8.87,h,l=1)
 box('silver',(434.579,796.002,h+.119),10.151,17.609,.204,l=2)
 box('slab',(434.579,796.002,h+.277),10.258,17.749,.154,l=1)
 for k in range(10):
  u=787.627+k*1.819
  box('grey',(434.61,u,h+.372),10.021,.071,.049,l=0)
 for k in [791.283,800.59]:plant(437.148,k,h+.351,.939)
 box('clad',(429.485,800.173,4.12),.334,8.998,.962,l=1)
 letters('出租车服务点',(429.236,800.041,4.076),5.17,.564,'light',-pi/2,0,f='simhei',dep=.053)
 for u in [797.42,800.173,802.93]:
  door=abs(u-800.173)<.1
  W=2.431
  box('frame',(429.551,u,1.808),.16,W,3.333,l=1)
  box('glaze',(429.411,u,1.843 if door else 2.287),.134,W-.159,3.131 if door else 2.081,l=1)
  box('steel',(429.292,u,1.794),.127,.08,3.307,l=0)
  box('ivory',(429.281,u,2.79),.122,W,.064,l=0)
  if door:
   for d in [-1,1]:box('alum',(429.117,u+d*.179,1.436),.082,.058,.649,l=0)
  else:
   box('white',(429.383,u,.638),.186,W-.076,1.012,l=0)
   box('chrome',(429.298,u,1.221),.258,W,.081,l=0)
 layer('38.2 m²  •  noodles and rice vermicelli',0)
 r=-pi/2
 o=(x,y,.16)
 shop(o,r,'streetBowl',w,depth)
 def P(*v):return pos(o,r,*v)
 # Illuminated menu, stand-up counter and outdoor drink vending equipment.
 sign('Bowls',P(0,depth-1.046,2.787),4.65,1.01,r,0,'foodsign')
 box('bronze',P(0,depth-.931,2.787),4.789,.181,1.128,r,l=0)
 for j in range(4):
  a=-2.496+1.656*j
  cyl('bronze',*P(a,1.046,2.946),.536,.027,6,l=0)
  cyl('wine',*P(a,1.046,2.689),.29,.283,15,.117,l=0)
  cyl('lamp',*P(a,1.046,2.674),.031,.257,12,l=0)
 for k,lab in enumerate(['Noodles','Drinks']):
  u=797.312+k*5.469
  box('frame',(428.726,u,1.182),.993,1.206,2.035,l=0)
  sign(lab,(428.214,u,1.32),1.064,1.517,-pi/2,0,'wallart')
  box('dark',(428.183,u,.417),.095,.784,.158,l=0)
 for side,label in [(-1.,'Noodles'),(1.,'Drinks')]:
  angle=r-side*pi/2
  box('wood',P(side*(w*.5-.203),2.34,1.86),.087,2.288,2.438,r,0)
  sign(label,P(side*(w*.5-.265),2.346,1.875),1.291,2.107,angle,0,'wallart')
  for j in [-1,1]:
   box('bronze',P(side*(w*.5-.229),2.34+j*.813,2.018),.099,.061,2.022,r,0)
  for i in range(17):box('oak',P(side*(w*.5-.247),.151+.273*i,.49),.116,.124,.883,r,0)
 # Short slat portal and canopy for the street-facing counter.
 for i in range(39):box('oak',P(-3.398+i*.18,.329,3.357),.074,1.442,.153,r,0)
 lamp(428.921,800.15,3.494,16);lamp(431.63,792.06,3.239,15)


def shelter(title,x,y,theta,L,info,english,T=2):
 # Glazed roof, continuous cantilever and stainless seats.
 layer(title,1)
 def P(*p):return pos((x,y,.075),theta,*p)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,theta,l)
 ground=Polygon([P(a,b,0)[:2] for a,b in [(-L/2,-1.48),(L/2,-1.48),(L/2,1.44),(-L/2,1.44)]])
 building(title,ground);stone(ground,.147,'plazaGranite')
 B('trim',0,1.117,3.104,L,.191,.244,1)
 B('brushed',0,-1.358,3.233,L+.219,.172,.255,1)
 B('light',0,-1.36,3.095,L,.071,.034)
 n=round(L/3.24)
 pitch=L/n
 for i in range(n):
  u=(i+.5)*pitch-L*.5
  B('bal',u,0,3.216,pitch-.027,2.792,.107,1)
  B('bal',u,1.126,1.648,pitch-.056,.068,2.733,1)
  B('safety',u,1.067,1.446,pitch-.113,.062,.114)
  if i%2:
   B('brushed',u,.68,.596,pitch-.359,.532,.128)
   for k in (-1,1):
    B('steel',u+k*.987,.68,.268,.072,.405,.536)
    B('steel',u+k*.972,.649,.73,.066,.479,.342)
   B('brushed',u,.921,.913,pitch-.354,.077,.456)
  else:
   B('trim',u,1.034,1.691,1.773,.107,2.536)
   panel(['jadeAd','poem0','poem1','poem2'][(i//2)%4],P(u,.92,1.701),1.664,2.361,theta,.089,0)
  if i%4==1:lamp(*P(u,-.167,3.083),16.26)
 for i in range(n+1):
  a=-L*.5+pitch*i
  B('steel',a,1.143,1.631,.098,.129,3.138,1)
  beam('brushed',P(a,1.139,2.551),P(a,-.813,3.167),.129,.13,1)
  B('alum',a,0,3.307,.097,2.746,.092,1)
 B('ink',0,-1.36,3.651,7.829,.222,.867,1)
 letters(info,P(-1.63,-1.51,3.609),3.709,.463,'ivory',theta,0,f='simhei',dep=.024)
 letters(english,P(1.884,-1.51,3.63),3.236,.259,'light',theta,0,dep=.019)
def arch(T,group,items):
 # Low buildings in the ground-transport footprint, outside the airside terminal.
 count=Counter()
 if T==1:
  asset(group(1,282,1631))
  enclosure('T1  •  north rental point',rect(279.328,1625.48,289.34,1639.42),4.86,1,'greyblue',{2:'汽车租赁'})
  layer('North kerb planters',1)
  meadow(rect(187.11,1641.75,278.566,1647.24).buffer(-1.059).buffer(1.059,quad_segs=3),trees=True,spacing=45)
  layer('T1 garden at North Road',1)
  # Long split verge along the street in the unbuilt strip. Keep the entrances clear.
  for side in [-1,1]:
   q=[(300.241,1420.71+side*23.59),(300.565,1420.71+side*120.84),(310.832,1420.71+side*109.229),(316.06,1420.71+side*47.608),(317.43,1420.71+side*15.784)]
   g=Polygon(q).buffer(-2.7,quad_segs=2).buffer(2.7,quad_segs=3)
   asset(group(T,310,1420.71+side*40.));meadow(g,trees=True,spacing=87)
   for i in range(3):
    u=1420.774+side*(21.+43.1*i);lightpost(306.87,u,10.74)
  asset(group(1,308,1419));layer('Rose beds at the centre of North Road',0)
  ring=Point(310.248,1420.561).buffer(8.78,quad_segs=8)
  extrude('slab',ring,-.266,.554,'parkGrass',2);kerb(ring,.327,.184)
  for i in range(55):
   r=tau*i/55
   ell('wine',(310.248+7.591*cos(r),1420.561+7.591*sin(r),.495),.79,.71,.371,6,3,l=0)
  for i in range(9):
   a=tau*i/9
   tree((310.248+4.854*cos(a),1420.561+4.854*sin(a),.299),.858,0)
  asset(group(T,194,1272))
  shelter('T1  •  coach waiting room',196.899,1269.24,-pi/2,22.35,'大巴候车区','Coaches',1)
  shelter('T1  •  e-hailing pick-up',209.231,1282.583,pi/2,20.447,'网约车上车点','E-hailing',1)
  for x,y,r,a,b in [(213.25,1299.314,-pi/2,'D','网约车'),(179.53,1318.15,pi/2,'P','旅游大巴'),(279.63,1330.559,pi/2,'C','停车场')]:wayfind(x,y,r,a,b,True)
  return dict(roofed_stops=2)
 asset(group(2,410,830))
 count['taxi_staging_lanes']=24
 count['staged_taxis']=rank(group)
 enclosure('T2  •  north office',rect(440.832,808.341,462.023,862.539),10.025,2,'greyblue')
 enclosure('T2  •  north amenities',rect(295.247,787.953,302.287,802.452),4.854,1,'greyblue',{2:'卫生间'},False)
 # The taxi service point is small: a kiosk, counter and neighbouring service room.
 station()
 layer('Landside planting  •  north',0)
 for x,y,r in [(432.133,806.864,pi),(436.983,806.825,pi),(300.61,806.447,0)]:
  tree((x,y,.157),1.211);bench(x+1.519,y+1.022,r)
 for x,y,w,d in [(309.223,827.78,7.253,76.715),(348.37,864.933,72.613,2.689)]:
  a=rect(x-w/2,y-d/2,x+w/2,y+d/2).buffer(-.753,quad_segs=2).buffer(.753,quad_segs=3)
  meadow(a,trees=True,spacing=58)
 asset(group(2,407,636))
 enclosure('E  •  service pavilion',rect(393.12,617.528,419.82,647.645),5.12,1,'greyblue',{2:'停车服务',3:'卫生间'})
 # Align three smaller waiting bays to the mapped public forecourt.
 shelter('T2  •  coach waiting',353.613,716.03,0.,18.677,'大巴候车区','Coaches')
 shelter('T2  •  taxi transfer stop',357.42,624.31,-pi/2,26.665,'机场大巴','Airport coach')
 layer('Car rental • zone E',0)
 # Airport directory locates both hire companies in zone E. Exact positions not surveyed.
 for y,m,cn,en in [(623.396,'orange','一嗨租车','eHi'),(641.547,'red','神州租车','CAR')]:
  box('ivory',(392.61,y,2.018),.727,6.143,3.678,l=0)
  box('glaze',(392.16,y,1.771),.243,5.962,2.432,l=1)
  for j in [-1,0,1]:box('brushed',(392.021,y+j*1.397,1.774),.163,.092,2.521,l=0)
  box(m,(391.958,y,3.483),.442,6.166,.942,l=1)
  letters(cn,(391.695,y-.816,3.487),3.419,.582,'light',-pi/2,0,f='simhei',dep=.046)
  letters(en,(391.704,y+1.857,3.47),1.532,.398,'ivory',-pi/2,0,dep=.037)
  box('brushed',(391.687,y,4.036),1.319,6.519,.127,l=1)
  lamp(391.214,y,3.867,12)
 layer('Coach green  •  east',1)
 meadow(rect(336.462,597.321,353.645,657.832).buffer(-2.81).buffer(2.81,quad_segs=4),trees=True,spacing=64)
 meadow(rect(361.605,596.215,375.967,657.16).buffer(-1.674).buffer(1.674,quad_segs=3),trees=True,spacing=75)
 asset(group(2,488,220))
 enclosure('H  •  landside offices',Polygon(F[778928846]).buffer(0).simplify(.29),9.342,2,'greyblue')
 enclosure('H  •  station pavilion',rect(390.451,269.391,402.68,286.936),4.714,1,'greyblue',{2:'卫生间'})
 for i in [778929743,778929744,778929745,778929746,778929747,778929748,778929749,778929750,778929751,778929752,778929753]:
  g=Polygon(F[i]).buffer(0).simplify(.312)
  asset(group(2,*g.centroid.coords[0]))
  enclosure('Ancillary  •  '+str(i)[-3:],g,4.351,1,'alum',window=False)
 asset(group(2,403,305))
 shelter('T2  •  e-hailing shelter',386.821,242.381,pi/2,29.338,'网约车上车点','E-hailing')
 for x,y,r,msg in [(382.64,271.59,-pi/2,'网约车'),(390.048,304.971,-pi/2,'接送区'),(366.619,215.961,pi/2,'停车场')]:
  wayfind(x,y,r,'H',msg,True)
 return dict(**count,roofed_stops=3,quick_service_m2=38.2)

