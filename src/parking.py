"""Landside parking assets. Never creates MSFS aircraft parking/taxi records."""
from core import *
import core,collections
from shapely import STRtree,get_parts
from shapely import affinity
from plazas import meadow,lightpost,stone,lamp,building,tactile,bollards
from terminal import letters
from camphor import tree,bush
from curbtaxis import sedan
F={i:p for i,t,p in features}
W=random.Random(4278)
PALETTE=['car','car','silver','car','car','dark','car','grey','screen','indigo','pearl','blackglass','car','car','dark','silver','silver','car','car','car','blue','screen','greyblue','car','lacquer','frosted','brushed','screen','silver']
def roll(car_color='car',crossover=False):
 return (W.choice(PALETTE) if W.random()>.23 else car_color)
def wheel(o,r,x,y,z,k):
 P=lambda a,b,c:pos(o,r,x+a,y+b,z+c)
 a=P(0,0,0)
 # Visible wheel face, tyre and five-spoke hub. Back of wheel is inside the body.
 for i in range(8):
  u,v=pi*i*.25,pi*(i+1)*.25
  v1=P(.34*cos(u),0,.34*sin(u));v2=P(.34*cos(v),0,.34*sin(v))
  v3=P(.19*cos(u),k*.009,.19*sin(u));v4=P(.19*cos(v),k*.009,.19*sin(v))
  quad('rubber',v1,v2,v4,v3,l=0)
  face('steel' if i%2 else 'greyblue',[a,v3,v4],l=0)
def compact(o,r,m,suv=False,show=True):
 # Low polygon body with compound slope and UV-free colour batching.
 L=W.uniform(.92,1.06);w=W.uniform(.961,1.034)
 def P(a,b,c):return pos(o,r,a*L,b*w,c)
 h=(1.69 if suv else 1.452)+W.uniform(-.051,.044)
 lo=.899 if suv else .837
 rear=-1.848 if suv else -1.159
 ledge=-2.073 if suv else -1.933
 def roof(u):return h-.07 if u<-.051 else h-.036
 for k in [-1,1]:
  a=P(-2.26,.837*k,.267);b=P(2.164,.828*k,.25)
  c=P(2.164,.842*k,lo-.109);d=P(1.067,.911*k,lo+.114);e=P(ledge,.886*k,lo+.095);f=P(-2.254,.843*k,lo)
  g=P(.337,.718*k,h);q=P(rear,.696*k,h)
  # Upper three-quarter and sill profiles remain present at the middle LOD.
  quad(m,a,b,c,f,l=1);quad(m,f,c,d,e,l=1)
  quad('blackglass',e,d,g,q,l=1)
  quad(m,P(-.494,.918*k,lo+.11),P(-.389,.918*k,lo+.11),P(-.334,.736*k,h),P(-.46,.736*k,h),l=0)
  if not suv:face(m,[f,e,q],l=0)
  quad('rubber',P(-1.883,.829*k,.126),P(1.861,.823*k,.126),P(1.873,.879*k,.302),P(-1.874,.87*k,.312),l=1)
  if show:
   wheel(o,r,-1.425*L,.925*k*w,.332,k);wheel(o,r,1.396*L,.923*k*w,.332,k)
   quad('white',P(2.175,.347*k,lo-.113),P(2.179,.828*k,lo-.161),P(2.179,.828*k,lo-.26),P(2.175,.419*k,lo-.238),l=0)
   quad('red',P(-2.282,.353*k,lo-.045),P(-2.282,.838*k,lo-.036),P(-2.281,.838*k,lo-.21),P(-2.287,.327*k,lo-.187),l=0)
 # Across front, roof, luggage cover and rear.
 profile=[(-2.26,.837,.267),(-2.254,.843,lo),(ledge,.886,lo+.095),(rear,.696,h),(.337,.718,h),(1.067,.911,lo+.114),(2.164,.842,lo-.109),(2.164,.828,.25)]
 for j,(a,b) in enumerate(zip(profile,profile[1:])):
  def pt(v,s):return P(v[0],s*v[1],v[2])
  quad('blackglass' if j in (2,4) else m,pt(a,-1),pt(a,1),pt(b,1),pt(b,-1),l=1)
 if show:
  for k in (-1,1):
   quad('blue',P(-2.276 if k<0 else 2.181,-.221,.413),P(-2.276 if k<0 else 2.181,.221,.413),P(-2.276 if k<0 else 2.181,.54/2,.552),P(-2.276 if k<0 else 2.181,-.54/2,.552),l=0)
 # Very faint contact shadow and underside. Does not emit or collide.
 plate('shadow',P(0,0,.139),4.371*L,1.654*w,*axis(r),l=0)
def coach(o,r):
 def P(a,b,c):return pos(o,r,a,b,c)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
 B('ivory',0,0,1.748,11.65,2.513,2.926,2)
 B('glaze',0,0,2.258,11.676,2.557,1.576,1)
 B(W.choice(['green','blue','red','pearl','metalblue']),0,0,1.106,11.679,2.576,.693,1)
 B('brushed',-.88,0,3.297,7.41,2.155,.194,1)
 for j in (-1,1):
  for x in [-3.762,3.474]:tube('rubber',P(x,1.138*j,.481),P(x,j*1.272,.481),.474,8,l=0)
  for i in range(7):B('silver',-5.207+i*1.656,1.295*j,2.36,.056,.043,1.579)
 B('screen',5.84,0,2.079,.062,2.536,1.806)
 for j in (-1,1):B('cool',5.881,.927*j,.55,.063,.468,.152)
def rect_for(v,margin=0):
 x,y,r,k,c,w,L=v
 u,v=(L*.5-margin,w*.5-margin) if r==0 else (w*.5-margin,L*.5-margin)
 return rect(x-u,y-v,x+u,y+v)
def group(T,x,y):
 if T==1:return 'T1-Parking'+('N' if y>=1421 else 'S')
 return 'T2-Parking'+('H' if y<383 else 'F' if y<569 else 'E' if y<777 else 'N')
def deck_polygon(q,name):
 layer('01 • Coat of asphalt',2)
 for p in get_parts(q):
  if p.area<1 or p.geom_type!='Polygon':continue
  # Separate UV spans on long tarmac runs at full scale.
  for line in (p.exterior,*p.interiors):
   for u,v in zip(line.coords,list(line.coords)[1:]):
    quad('concrete',(*u,-.76),(*v,-.76),(*v,.054),(*u,.054),l=2)
  a,b,c,d=p.bounds
  for x in np.arange(a,c,29):
   for y in np.arange(b,d,29):
    sq=p.intersection(rect(x,y,x+29,y+29))
    for k in get_parts(sq):
     if k.area>.05:flat('court',k,.054,2)
def land(T):
 # Metro and drive zones are distinct. Drive strips stop at the threshold aprons on the public side.
 if T==1:
  shape=Polygon(F[37389940]).buffer(0).simplify(.199)
  for a,b in [(1195,1421),(1421,1655)]:
   k=group(T,200,(a+b)*.5);asset(k)
   deck_polygon(shape.intersection(rect(157,a,323,b)),k)
  return shape
 shape=Polygon([(300.61,102.554),(308.11,96.29),(488.53,97.34),(569.64,99.55),(580.27,109.24),(580.27,858.36),(461.97,865.512),(436.64,865.48),(295.102,866.397),(292.16,856.71),(292.166,779.015),(319.17,775.19),(311.46,762.12),(296.29,761.3),(296.4,113.76)])
 area=shape
 bld=Polygon(F[778928846])
 shape=shape.difference(bld.buffer(-1.5))
 for a,b in [(95,383),(383,569),(569,777),(777,867)]:
  k=group(T,310,(a+b)*.5);asset(k)
  deck_polygon(shape.intersection(rect(293,a,582,b)),k)
 return area
def marks(v,r):
 x,y,theta,k,zone,w,L=v
 o=(x,y,.079);U,T=axis(r)
 def P(a,b,z=0):return pos(o,r,a,b,z)
 w0=w*.459;d=L*.451 if k!='coach' else L*.475
 for t in [-1,1]:
  strip('paint',P(-d,t*w0),P(d,t*w0),.086,0)
  strip('paint',P(t*d,w0),P(t*d,-w0),.092,0)
 if k=='wide':
  plate('blue',P(0,0,.005),L*.931,w*.927,U,T,l=0)
  x=P(.613,0,.014);plate('ivory',x,.411,.352,U,T,l=0)
  for j in range(9):
   a=j*tau/9;b=(j+1)*tau/9
   strip('ivory',P(-.638+.645*cos(a),.645*sin(a),.016),P(-.638+.645*cos(b),.645*sin(b),.016),.101,0)
  strip('ivory',P(-.3,.29,.017),P(.487,-.17,.017),.14,0)
  strip('ivory',P(-.354,.316,.018),P(-.345,-.753,.018),.129,0)
  strip('ivory',P(-.391,-.716,.019),P(-.717,-.955,.019),.131,0)
 if k=='ev':plate('green',P(0,0,.007),L*.892,w*.923,U,T,l=0)
def derive(T,entries):
 protected=[Polygon(F[778928846]).buffer(1.196)]if T==2 else []
 protected.extend(Polygon(a['footprint']).buffer(.416) for a in __import__('plazas').footprints)
 bld=unary_union(protected)
 taken=[];accepted=[];seen=set();no=0
 for v in sorted(entries,key=lambda x:(x[3]=='service',x[4],x[1],x[0])):
  x,y,r,k,c,w,L=v
  if k=='service':continue
  if w<2.4:continue
  q=rect_for(v,.458 if k!='coach' else .821)
  if bld.intersects(q):continue
  h=(round(x/8),round(y/8))
  if any(q.intersects(old)for hh,old in taken[-125:] if abs(hh[0]-h[0])<=2 and abs(hh[1]-h[1])<=2):continue
  accepted.append(v);taken.append((h,q))
 return accepted
def make():
 W.seed(4707);Tslots=json.loads(Path('data/park-stalls.json').read_bytes())
 amounts={};slotset={};details={};aprons={};survey=json.loads(Path("data/park-edges.json").read_bytes())
 for T in (1,2):
  area=land(T);aprons['T'+str(T)]=list(area.simplify(.33).exterior.coords)
  items=derive(T,Tslots['T'+str(T)]);count=collections.Counter()
  from park_detail import layout
  details['T'+str(T)]=layout(T,items,group,rect_for,survey["T"+str(T)])
  from taxi_parks import arch
  details['T'+str(T)].update(arch(T,group,items))
  from arrival_roads import tollbanks,routes
  km=collections.Counter()
  tollbanks(T,survey['T'+str(T)],group,km)
  routes(T,survey['T'+str(T)],group,km,items,rect_for)
  details['T'+str(T)].update(km)
  for v in items:
   x,y,theta,t,zone,w,L=v
   G=group(T,x,y);asset(G)
   layer('Parking rows  •  '+zone,0)
   r=radians(theta)
   marks(v,r)
   count['painted']+=1;count[zone]+=1
   occupied=W.random()<(.535 if zone=='H' else .43 if zone=='D' else .4 if t=='coach' else .697)
   if not occupied:continue
   color=roll()
   if W.random()<.486:r+=pi
   r+=W.uniform(-.018,.017)
   o=(x+W.uniform(-.081,.081),y+W.uniform(-.104,.104),.068)
   layer('Landside vehicles  •  '+zone,0)
   if t=='coach':coach(o,r)
   elif (520<x<541 and 654<y<664 or 189<x<195 and 1512<y<1562 or 406<x<412 and 493<y<522):sedan(o,r,False,W.random()<.387,mt=color)
   else:compact(o,r,color, W.random()<.387,True)
   count['occupied']+=1
  count['ev']=sum(v[3]=='ev'for v in items)
  amounts['T'+str(T)]=dict(count);slotset['T'+str(T)]=items
 print('Landside bays',amounts,flush=True)
 return dict(counts=amounts,slots=slotset,details=details,aprons=aprons)
if __name__=='__main__':
 import plazas
 study=plazas.make()
 from landside import curb
 curb(1);curb(2)
 dump('work/plaza.pkl')
