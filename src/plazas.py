"""Surface interchanges facing the two public halls.
Based on CTU's 2026 parking guides and the mapped park outlines in the local OSM extract.
Exit shells, dimensions of the planting and the finishes are visual approximations.
"""
from core import *
from terminal import letters
from camphor import tree,tuft,bush
from shapely import get_parts
from shapely.geometry import MultiPolygon
import core
R=random.Random(6981)
ZP=.165
F={i:p for i,t,p in features}
GRANITE='plazaGranite' if 'plazaGranite'in M else 'slab'
lights={};footprints=[];areas={};portals=[];paths={}
def building(label,poly):
 footprints.append(dict(name=label,footprint=[list(v) for v in poly.exterior.coords]))
def lamp(x,y,z,p):
 lights.setdefault(core.group,[]).append([round(x,3),round(y,3),round(z,3),p])
def stone(poly,z=ZP,mt=None,deck=True):
 for p in get_parts(poly):
  if p.area<.02:continue
  extrude('concrete',p,-.55,z+.55,mt or GRANITE,2)
  if deck:flat('walkdeck',p,z+.015,1)
def kerb(poly,z=.282,w=.142,mt='ivory',level=1):
 for ring in [poly.exterior,*poly.interiors]:
  for a,b in zip(ring.coords,list(ring.coords)[1:]):
   beam(mt,(*a,z-.079),(*b,z-.079),w,.153,level)
def meadow(af,z=.269,trees=False,spacing=124):
 # Asymmetrical patches of clipped tea shrubs, hornbeam and low red tips. Avoid paths.
 for q in get_parts(af):
  if q.area<.82 or q.geom_type!='Polygon':continue
  q=q.buffer(-.363,quad_segs=2).buffer(.363,quad_segs=2).simplify(.154)
  if q.is_empty or q.geom_type!='Polygon':continue
  extrude('grey',q,.06,z-.06,'parkGrass',2);kerb(q,z+.012)
  mid=q.buffer(-1.383)
  if mid.is_empty:continue
  a,b,c,d=mid.bounds;planted=[]
  for i in range(max(1,round(q.area/spacing))):
   for _ in range(48):
    x=R.uniform(a,c);y=R.uniform(b,d)
    if not mid.contains(Point(x,y)) or any(dist((x,y),t)<5.9 for t in planted):continue
    if trees and i%3==1:tree((x,y,z),R.uniform(.712,1.255),0)
    else:
     for k in range(R.randint(3,6)):
      u=x+.879*cos(2.4*k);v=y+.751*sin(2.4*k)
      h=R.uniform(.297,.455)
      ell(['leaf','grass2','pine','leaf','wine'][i%5],(u,v,z+.238),1.047,.779,h,6,3,l=0)
      if k%2:bush((u,v,z+.134),k*.758,.918)
    planted.append((x,y));break
def lightpost(x,y,h=7.8,high=False):
 layer('Plaza lamps',1)
 cyl('frame',x,y,-.41,h+.41,.165 if high else .106,8,.115 if high else .068,1)
 cyl('trim',x,y,.154,.769,.195 if high else .152,8,l=1)
 if high:
  cyl('steel',x,y,h-.52,.13,1.11,12,l=1)
  for j in range(6):
   r=j*pi/3;v=(x+1.074*cos(r),y+1.074*sin(r),h-.549)
   box('dark',v,.811,.433,.23,r,1)
   box('cool',add(v,(0,0,-.119)),.747,.385,.032,r,1)
  cyl('steel',x,y,h-.36,1.07,.069,6,l=0)
  lamp(x,y,h-.771,86)
 else:
  for j in [-1,1]:
   beam('alum',(x,y,h-.76),(x,y+j*.76,h-.175),.114,.155,1)
   box('frame',(x,y+j*.665,h),.536,.801,.155,0,1)
   box('neon',(x,y+j*.665,h-.096),.47,.701,.049,0,0)
  lamp(x,y,h-.157,24)
def bollards(p,q,z=ZP,step=1.676):
 n=ceil(dist(p,q)/step)
 if not n%2:n+=1
 for i in range(n+1):
  x,y=mix(p,q,i/n)
  cyl('brushed',x,y,z,.777,.075,7,l=0)
  for h in (.607,.691):cyl('chrome',x,y,z+h,.043,.077,7,l=0)
  cyl('frame',x,y,z,.084,.106,7,l=0)
def bench(x,y,r=0):
 o=(x,y,ZP)
 for t in [-1,1]:
  box('frame',pos(o,r,t*.914,0,.215),.136,.622,.42,r,0)
  box('dark',pos(o,r,t*.914,0,.389),.142,.709,.073,r,0)
 for i in range(7):box('wood',pos(o,r,0,(i-3)*.096,.458),2.743,.083,.063,r,0)
 for t in (-1,1):
  beam('steel',pos(o,r,.879*t,.214,.174),pos(o,r,.879*t,.396,.837),.058,l=0)
 for n in range(3):
  box('wood',pos(o,r,0,.331+n*.031,.633+n*.104),2.703,.069,.087,r,0)
def wayfind(x,y,r,number,label,large=False):
 h=4.171 if large else 3.419
 w=.973 if large else .741
 def P(u,v,z):return pos((x,y,ZP),r,u,v,z)
 def B(m,u,v,z,a,b,c,l=0):box(m,P(u,v,z),a,b,c,r,l)
 B('frame',0,0,h*.5,w,.263,h,1)
 B('brushed',0,0,.316,w+.09,.336,.618,1)
 B('glaze',0,0,h*.5+.581,w+.012,.281,h-1.116)
 for s in [-1,1]:
  R=r if s<0 else r+pi
  B('aqua' if number=='19' else 'blue' if number=='10' else 'indigo',0,s*.144,h-.537,w-.041,.011,.933)
  letters(number,P(0,s*.154,h-.541),w*.76,.429,'ivory',R,0,f='arialbd',dep=0)
  for i,c in enumerate(label):
   letters(c,P(0,s*.152,h-1.252-i*.352),.319,.298,'light',R,0,f='simhei',dep=0)
  B('light',0,s*.155,h-1.068,w-.091,.018,.035)
def tactile(pts,z=ZP+.012):
 for p,q in zip(pts,pts[1:]):
  strip('honey',(*p,z),(*q,z),.372,0)
  if dist(p,q)<.601:continue
  u=unit(cross(Z,(*sub(q,p),0)))
  for k in (-2,-1,0,1,2):
   h=mul(u,.069*k)
   a=add((*p,z+.005),h);b=add((*q,z+.005),h)
   strip('waygold',a,b,.021,0)
 for x,y in pts:plate('gold',(x,y,z+.012),.616,.616,l=0)
def metro(label,line,x,y,r,width=8.63,depth=18.91,T=2,roundend=True):
 # Mouth is local -Y, stair/escalator axis runs inward along local +Y.
 # SimObject elevations follow the terrain; only the upper entrance is modeled.
 layer('Metro  •  '+label+'  |  '+line,0)
 span=width*.5
 o=(x,y,ZP)
 def P(a=0,b=0,c=0):return pos(o,r,a,b,c)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
 def sign1(v,loc,w,h,m='light',l=0):
  letters(v,P(*loc),w,h,m,r,l,f='arialbd' if v.isascii() else 'simhei',dep=0)
 p0=rect(-span,0,span,depth-(span if roundend else 0))
 if roundend:p0=p0.union(Point(0,depth-span).buffer(span,quad_segs=7))
 footprint=Polygon([P(*p)[:2] for p in p0.exterior.coords]);building('T%d metro '%T+label,footprint)
 portals.append(dict(terminal=T,line=line,exit=label,origin=[x,y],angle=round(r,5)))
 extrude('silver',footprint,ZP-.05,.096,'slab',1)
 h=4.435 if line!='30' else 5.591
 color='aqua' if line=='19' else 'blue' if line=='10' else 'indigo'
 L=depth-(span if roundend else .02)
 # Laminated glazing, mullions and an aluminium fascia with a curved rear.
 def top(u):return h+.652*(1-(u/span)**2)
 for j in range(12):
  u=span*(j/6-1);v=span*((j+1)/6-1)
  a,b=P(u,-.592,top(u)),P(v,-.592,top(v));c,d=P(v,L,top(v)),P(u,L,top(u))
  quad('sky',a,b,c,d,l=1)
  if j%2==0:beam('brushed',a,d,.071,.112,1)
  beam('pearl',a,b,.134,.276,1)
  if roundend:
   a0=pi*j/12;a1=pi*(j+1)/12
   a,b=[P(span*cos(t),L+span*sin(t),h)for t in (a0,a1)]
   face('sky',[a,b,P(0,L,h+.652)],l=1)
   if j%2==0:beam('alum',a,P(0,L,h+.652),.074,.096,1)
   beam('pearl',a,b,.134,.253,1)
   if j%2==0:cyl('brushed',a[0],a[1],ZP,h,.114,8,l=1)
   c,d=(*a[:2],ZP+.148),(*b[:2],ZP+.148)
   quad('glass',c,d,b,a,l=1);beam('steel',c,d,.207,.292,1)
  else:beam('alum',c,d,.135,.176,1)
 if not roundend:
  B('glaze',0,L,h/2,width,.146,h,1)
  B('silver',0,L,h-.146,width+.226,.232,.264,1)
 count=ceil(L/2.94)
 for j in range(count+1):
  b=L*j/count
  for side in [-1,1]:
   u=side*span
   B('brushed',u,b,(h-.072)*.5,.178,.166,h-.072,1)
   if j<count:
    w1=.5*L/count
    B('glass',u,b+w1,h*.5,.04,w1*2-.059,h-.172,1)
    B('pearl',u,b+w1,.304,.268,w1*2,.56,1)
    for z in (1.108,2.717,h-.387):B('alum',u,b+w1,z,.111,w1*2,.074,0)
  for k in range(6):
   u=span*(k/3-1);v=span*((k+1)/3-1)
   beam('alum',P(u,b,top(u)-.136),P(v,b,top(v)-.136),.157,.214,1)
  if j<count and not j%2:
   B('cool',0,b+.286,h-.229,width*.649,.118,.074)
   if j%4==0:lamp(*P(0,b+.587,h-.477),13)
 # The dark escalator bed is masked at grade. No false navigable tunnel.
 B('trim',0,L*.583,.073,width-1.035,L*.706,.044,1)
 B('ink',0,L*.653,.114,width-1.672,L*.621,.066,1)
 for u in (-width*.339,-.137*width,.137*width,.339*width):
  # A curved newel at the foot of the handrail, safety glass over the metal skirt.
  curve=[(1.914-.367*sin(t*pi/12),.782-.367*cos(t*pi/12))for t in range(13)]
  curve.extend([(2.493,1.147),(2.78,1.132),(2.967,1.071),(3.221,.959),(4.467,.239)])
  B('brushed',u,2.21,.354,.249,1.181,.594)
  B('steel',u,2.951,.191,.241,2.711,.267)
  B('frame',u,1.618,.375,.252,.062,.439)
  B('mint',u,1.574,.44,.129,.028,.117)
  for j,((v,z),(v1,z1)) in enumerate(zip(curve,curve[1:])):
   tube('rubber',P(u,v,z),P(u,v1,z1),.049,7,l=0,caps=False)
   if j>=6:
    quad('bal',P(u,v,.294),P(u,v1,.294),P(u,v1,z1),P(u,v,z),l=0)
    beam('steel',P(u,v,z-.044),P(u,v1,z1-.044),.086,.062,0)
   if j in [7,12]:B('safety',u,v,z-.038,.106,.092,.081)
  B('chrome',u,2.816,.377,.252,2.382,.156)
 for t in (-1,1):
  x=t*width*.238
  for j in range(17):
   B('greyblue',x,2.226+j*.32,.173,.181*width,.298,.033)
   if j<5:B('yellow',x,2.066+j*.32,.189,.178*width,.033,.016)
  for i in range(8):B('steel',x+t*(i-3.5)*.159,1.77,.135,.116,.419,.014)
  for s in (-1,1):B('yellow',x+s*.083*width,3.744,.198,.042,3.41,.028)
  x=t*width*.371
  B('glass',x,L*.637,.725,.036,L*.616,.993)
  B('brushed',x,L*.637,1.256,.065,L*.616,.067)
  for b1 in [5.45,8.73,11.59]:
   if b1<L:B('steel',x,b1,.735,.066,.074,1.051)
 for j in range(9):
  B('slab',0,2.26+j*.361,.204-j*.009,.247*width,.346,.073)
  B('trim',0,2.104+j*.361,.242-j*.009,.24*width,.031,.015)
 for side in (-1,1):
  for j in range(7):
   B('silver',side*(span-.133),L*(j+.5)/7,1.07,.037,L*.141,.078)
  B('chrome',side*span*.91,.063,1.127,.113,1.47,.091)
 for s in [-1,1]:
  B('grey',s*.414*width,L*.578,.573,.122,L*.676,1.062)
  B('steel',s*.414*width,L*.578,1.078,.167,L*.676,.112)
  B('chrome',s*.414*width,L*.578,1.197,.069,L*.676,.053)
 B('ink',0,-.047,3.516,width+.076,.309,.884,1)
 B(color,0,-.057,3.078,width+.02,.316,.056,1)
 for u in (-.39*width,.39*width):B('alum',u,.024,(h+4.02)*.5,.054,.052,h-3.82)
 # Bilingual entrance sign, short line number and exit panel.
 sign1('双流机场'+str(T)+'航站楼',(-.052,-.216,3.677),width*.56,.327,'light',1)
 sign1('Terminal '+str(T)+' of Shuangliu International Airport',(-.032,-.219,3.327),width*.585,.115)
 B(color,-span+.833,-.211,3.51,.867,.038,.736,1)
 sign1(line,(-span+.833,-.234,3.536),.667,.422,'ivory',1)
 sign1(label+'口' if label.isascii() else label,(span-.911,-.239,3.518),1.153,.453,'waygold',1)
 for s in [-1,1]:
  for k in range(3):cyl('chrome',*P(s*(span-.41-.542*k),-.907),.854,.071,7,l=0)
 tactile([P(0,-3.651)[:2],P(0,1.596)[:2]])
 wayfind(*P(span+.931,-.924)[:2],r,line,'成都地铁',True)
 lamp(*P(0,.353,2.976),16)

def metro_lift(x,y,r):
 # Compact freestanding lift / ventilation kiosks beside the two station stairs.
 layer('Passenger lifts and vents',1)
 o=(x,y,ZP)
 def P(a,b,c=0):return pos(o,r,a,b,c)
 def B(m,u,v,z,w,d,h,l=0):box(m,P(u,v,z),w,d,h,r,l)
 w=6.761;d=5.418
 B('glass',0,0,1.981,w,d,3.961,1);B('brushed',0,0,.291,w+.122,d+.085,.581,1)
 B('zinc',0,0,4.016,w+.611,d+.689,.311,1)
 B('ink',0,-d*.5-.044,3.071,3.664,.16,.583,1)
 for k in (-1,1):
  B('steel',k*.442,-d*.5-.091,1.261,.874,.077,2.542,1)
  B('frame',k*.962,-d*.5-.091,1.327,.171,.194,2.719,1)
  for j in (-1,1):B('brushed',k*w*.491,j*d*.49,2.0,.137,.142,3.947,1)
  for j in range(20):B('frame',k*w*.502,.617,1.07+.134*j,.129,3.896,.079)
  B('cool',k*1.416,-2.76,3.768,.892,.418,.081)
 B('trim',0,-d*.5-.046,2.59,2.189,.223,.133)
 letters('无障碍电梯',P(-.669,-2.857,3.079),1.833,.276,'light',r,0,f='simhei',dep=0)
 letters('LIFT',P(.958,-2.857,3.071),1.027,.202,'waygold',r,0,dep=0)
 B('trim',1.273,-d*.5-.066,1.153,.216,.18,.392)
 B('mint',1.273,-d*.5-.166,1.168,.139,.038,.105)
 building('Lift',Polygon([P(a,b)[:2]for a,b in [(-3.51,-2.88),(3.51,-2.88),(3.51,2.88),(-3.51,2.88)]]))
def crossings(x0,x1,y,half=4.77):
 # Separate high visibility zebra paint from raised pedestrian decks.
 layer('Crossings',0)
 L=x1-x0;steps=max(2,round((L-1.21)/.942))
 for j in range(steps):
  a=x0+1.02+(L-2.04)*(j+.5)/steps
  plate('paint',(a,y,.088),.454,half*2,l=0)
 for k in [-1,1]:
  if k>0:strip('paint',(x0,y+half+2,.083),((x0+x1)*.5,y+half+2,.083),.353,0)
  else:strip('paint',(x1,y-half-2,.083),((x0+x1)*.5,y-half-2,.083),.353,0)
def railbed(points,width):
 # Set off paving bands with contrasting edging at plaza seams.
 for a,b in zip(points,points[1:]):strip('greyblue',(*a,ZP+.009),(*b,ZP+.009),width,0)
def T2plaza():
 asset('T2-Plaza')
 layer('02 • T2 transport plaza',2)
 yc=383.5
 garden=Polygon(F[1447979969]).buffer(0)
 # Continuous walking surface from the kerb along the axis of the station gardens.
 p=unary_union([garden.buffer(6.15,quad_segs=4),rect(389.96,298,410.49,471.5),
   rect(405,298,417.16,471),rect(462.7,372.8,485.61,394.22)]).buffer(-2).buffer(2,quad_segs=3)
 front=rect(326.26,309.6,381.12,439.31).buffer(-2.72).buffer(2.72,quad_segs=4)
 stone(p);stone(front)
 areas['T2']=dict(total_m2=round(p.area+front.area,2))
 # Sweeping landscape ribbons from the airport's 2026 annotated parking plan.
 cut=[Polygon([(395,yc-29),(414,yc-24),(432,yc-20),(447,yc-13.7),(477,yc-18),(490,yc-16),
    (490,yc+16),(474,yc+18),(447,yc+13.7),(432,yc+20),(414,yc+24),(395,yc+29)]),Point(471.64,yc).buffer(22.117)]
 cut.extend([rect(402,294,409.677,472.3)])
 for s in [-1,1]:
  for n in [0,1,2]:
   def P(t):
    if n==0:return (416.15+3.119*sin(t*5.664),yc+s*(15.916+78.5*t))
    if n==1:return (430.17+3.36*sin(t*5.118-.281),yc+s*(13.478+76.91*t))
    return (446.087+24.86*t+2.359*sin(6.213*t),yc+s*(11.666+53.872*t))
   v=[P(i/24) for i in range(25)]
   cut.append(LineString(v).buffer(1.986 if n==2 else 1.55))
 garden=garden.difference(unary_union(cut)).buffer(0).simplify(.175)
 areas['T2'].update(garden_m2=round(garden.area,2))
 layer('03 • Leaf planting beds',1);meadow(garden,trees=True,spacing=59)
 # Inner lawn in front of the ground hall. Keep a direct visual axis to the roof.
 mid=rect(327.89,337.68,379.46,425.14).buffer(-3).buffer(3,quad_segs=4)
 meadow(mid,trees=False,spacing=205)
 for j in (-1,1):
  a=349 if j==-1 else 412
  for x in (335,353,373):tree((x,a,.255),1.206,0)
  for k in range(8):
   u=(346+k*1.79 if j<0 else 404+k*1.79)
   bush((354.454+2.171*cos(k*.894),u,.272),j*.14+k,1.114)
 for y in [312.29,321.672,333.927,435.1]:railbed([(329,y),(378,y)],.151)
 # Circulation crossings at the edge, where two service lanes skirt the plaza.
 for y in (320.256,432.422):
  crossings(380.76,390.23,y,3.41)
  crossings(298.37,326.76,y,3.46)
  bollards((390.307,y-3.31),(390.307,y+3.31))
  bollards((380.887,y-3.31),(380.887,y+3.31))
  tactile([(327.41,y),(380.462,y)])
 # The two 19 entrances at the ends and the 30 pavilion on the eastward axis.
 metro('C','19',398.14,448.43,0,9.53,18.89)
 metro('D','19',398.473,323.494,pi,9.829,19.415)
 metro_lift(397.54,336.342,-pi/2)
 metro_lift(397.71,426.684,-pi/2)
 metro('地铁','30',461.731,yc,-pi/2,15.655,18.018)
 layer('04 • Perimeter furniture and lighting',0)
 for s in (-1,1):
  for j in range(7):
   y=yc+s*(8.46+4.254*j)
   bench(409.4,y,-pi/2)
   if j%3==0:
    box('steel',(409.31,y-1.923,.659),.492,.538,.977,0,0)
    box('ink',(409.329,y-1.923,1.052),.5,.549,.158,0,0)
  for j in range(4):
   x=421.415+j*10.11
   bench(x,yc+16.059*s,pi if s<0 else 0)
  for x,dy in [(412.218,25.99),(449.45,10.032),(407.65,56.291),(469.98,24.98),(437.46,76.743),(333.672,65.919)]:
   lightpost(x,yc+s*dy,8.21 if dy<25 else 10.92)
  for y in [yc+s*q for q in (8.11,15.85,23.16,30.673)]:railbed([(390.31,y),(409.45,y)],.161)
 tactile([(405.282,321.673),(405.282,383.5),(405.282,444.872)])
 for y in [327.051,444.791]:
  tactile([(398.45,y),(405.28,y)])
 tactile([(405.282,yc),(459.256,yc)])
 for a in (428.82,459.338):
  for s in [-1,1]:
   for j in range(2):cyl('steel',a+s*2.342,yc-8.2+j*16.378,.182,.748,.093,8,l=0)
 for x,y in [(396.68,367.851),(396.4,399.499)]:
  lightpost(x,y,24.51,True)
 for x,y in [(403.36,343.12),(403.956,423.76)]:wayfind(x,y,-pi/2,'P','停车场',False)
 # Strip drains and dotted studs to separate the pedestrian square from the aisles.
 for y in [305.771,423.276]:
  for k in range(10):plate('frame',(391.168,y+k*2.66,ZP+.018),.175,2.627,l=0)
 paths['T2']=[[(390.22,365.17),(403.85,369.11),(405.31,383.5),(460.81,383.5)],[(390.19,432.44),(405.257,432.44),(405.257,443.49),(398.19,444.78),(398.19,446.91)],[(390.19,320.265),(391.47,320.26),(391.47,328.25),(398.47,325.38)]]
def T1plaza():
 asset('T1-Plaza')
 layer('01 • T1 public forecourt',2)
 c=1420.56
 wide=rect(166.26,1347.33,204.94,1487.15)
 lobby=rect(182.683,1404.96,281.27,1436.62)
 entry=rect(158.69,1391.512,175.136,1444.653)
 p=unary_union([wide,lobby,entry]).buffer(-2.08).buffer(2.08,quad_segs=3)
 stone(p)
 areas['T1']=dict(total_m2=round(p.area,2))
 layer('02 • T1 boulevard',1)
 # Widened centre punctuated by planting on both sides.
 gardens=[]
 for side in (-1,1):
  for start,end,d1,d2 in [(210.17,223,5.,8.3),(227.21,243.31,7.4,4.829),(248.46,278.37,6.841,12.61)]:
   pts=[(start+(end-start)*u,c+side*((1-u)*d1+u*d2+sin(u*pi)*1.77)) for u in np.linspace(0.,1.,9)]
   pts.extend([(end,c+side*14.71),(start,c+side*14.71)])
   lawn=Polygon(pts).buffer(-1.51).buffer(1.51,quad_segs=4)
   if lawn.area>2:
    gardens.append(lawn)
    meadow(lawn,trees=True,spacing=67)
    for j in range(2):
     x=start+(end-start)*(.241+.433*j)
     tree((x,c+side*12,.251),.756+.172*j,0)
 areas['T1']['garden_m2']=round(sum(v.area for v in gardens),2)
 # Two short curved seat walls just in front of the metro pavilions.
 for side in [-1,1]:
  for i in range(20):
   def P(t,z):
    return (187.14-10.078*(t/20)**1.692,c+side*(12+2.759*t),z)
   beam('concrete',P(i,.349),P(i+1,.349),.688,.371,1)
   beam('wood',P(i,.588),P(i+1,.588),.744,.086,0)
   if i%3==1:
    beam('neon',add(P(i,.343),(-.35,0,0)),add(P(i+.47,.343),(-.35,0,0)),.063,.064,0)
   if i>=10:
    x,y,z=P(i,.183)
    bush((x-1.11,y,.188),i*.87,.734)
 metro('D','10',196.592,1461.14,0,9.011,22.175,1,False)
 metro('C','10',196.237,1372.13,pi,8.754,21.892,1,False)
 layer('03 • Kerb to station',0)
 crossings(149.11,159.26,1399.313,5.527)
 bollards((159.281,1393.113),(159.281,1405.461))
 for x,y in [(173.49,1363.724),(172.39,1470.149),(168.71,1436.983),(168.71,1409.245),(217.671,1414.091),(217.671,1427.38),(255.321,1410.542),(255.321,1431.321)]:
  lightpost(x,y,9.07)
 for side in [-1,1]:
  for y in [c+30*side,c+38*side]:
   bench(173.581,y,-pi/2)
  railbed([(166.38,c+side*7),(178.95,c+side*7),(198.861,c+side*14.5)],.186)
  for j in range(10):plate('frame',(202.075,c+side*(15.528+j*4.318),ZP+.009),.17,4.292,l=0)
 tactile([(160.41,1399.262),(172.934,1399.262),(182.141,1419.813),(275.031,1419.813)])
 tactile([(196.493,1375.768),(196.493,1457.843)])
 wayfind(170.547,1395.229,-pi/2,'P','停车场');wayfind(201.624,1448.384,-pi/2,'P','社会车辆')
 paths['T1']=[[(159.661,1399.331),(176.161,1399.331),(182.714,1419.177),(272.883,1419.177)],[(196.414,1373.57),(196.414,1459.618)]]
def make():
 R.seed(6981);lights.clear();areas.clear();portals.clear();footprints.clear();paths.clear()
 T2plaza();T1plaza()
 d=dict(lights=lights,areas=areas,portals=portals,buildings=footprints,paths=paths)
 from plaza_check import test
 checks,errors=test(V,d)
 if errors:raise AssertionError(('plaza clearance',errors))
 d['clearance']=checks
 from parking import make as parking
 d['parking']=parking()
 from pickup import main as pickup
 d['street']=dict(T1=pickup(1),T2=pickup(2))
 print('Land transport',len(portals),areas)
 Path('data/plaza.json').write_text(json.dumps(d,indent=1,ensure_ascii=False),encoding='utf8')
 return d
if __name__=='__main__':
 import plazas
 plazas.make()
 dump('work/plaza.pkl')
