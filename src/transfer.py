"""Bridgehouse transitions and fixed passenger piers.
Fixed links terminate at the MSFS jetway origin. Z relative to the local airport ground.
Passenger openings are the public terminal doors, parking IDs come from the apron plan.
"""
from core import *
from gateplan import mouth
from contact import portal
from standdata import BRIDGE_PORTALS,EXTERIOR_ID
from terminal import letters
from precinct import glows
links={}
def lift_house(n,arm):
 H=6.3 if n<129 else 8.4
 floor=4.76
 x,y,r=mouth(n);sid=EXTERIOR_ID[n]
 def P(*v):return pos((x,y,0),r,*v)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 layer('Boarding house | %03d'%n,1)
 # Flight and stair support with one step-free vestibule lift.
 count=9 if n<129 else 21
 start=.54 if n<129 else .354;end=start+(.298 if n<129 else .244)*count
 if n<129:start+=.861;end+=.861
 dz=(H-floor)/count
 B('clad',(start-2.68)/2,0,H-.188,start+2.68,4.471,.401,1)
 B('steel',(end+5.993)*.5,0,floor-.198,5.993-end,4.444,.421,1)
 B('carpet',(start-2.68)/2,0,H+.035,start+2.68,4.284,.046)
 B('glass',-.546,-2.15,H+1.442,2.663,.062,2.89,1)
 B('glass',-.546,2.15,H+1.442,2.663,.062,2.89,1)
 B('metalblue',-.819,0,H+3.178,3.677,4.47,.295,1)
 for s1 in (-1,1):
  B('alum',-1.911,s1*2.154,H+1.573,.283,.257,3.241,0)
  Y=s1*2.169
  B('porcelain',2.946,Y,H+2.941,6.96,.153,.671,1)
  B('faGlass',2.306,Y,(floor+H+2.476)/2,4.263,.081,H+2.476-floor,1)
  B('brushed',2.239,Y,floor+.182,4.146,.239,.887,1)
  B('brushed',2.214,Y,(H+floor)*.5+1.312,.158,.212,H-floor+2.714,1)
  B('brushed',.182,Y,(H+floor)*.5+1.312,.24,.207,H-floor+2.708,1)
  for j in [-1,1]:beam('brushed',P(2.18,Y,floor+.329),P(2.18+1.923*j,Y,H+2.638),.111,.112,0)
  B('frame',2.274,Y,floor-.252,4.15,.266,.382,1)
  B('frame',.046,Y,H*.501,.479,.382,H,1)
  cyl('slab',*P(4.848,s1*1.373,-1.26),floor+.783,.326,8,l=1)
  beam('alum',P(4.848,s1*1.373,1.891),P(3.44,s1*1.497,floor-.409),.26,.241,0)
  for j in range(4):cyl('yellow' if j%2 else 'rubber',*P(4.848,s1*1.373,.088+j*.216),.216,.335,8,l=0,caps=False)
 B('brushed',2.461,0,H+3.241,7.609,4.641,.319,1)
 B('workshop',2.39,0,H+3.472,7.61,4.711,.242,1)
 B('porcelain',1.892,0,H+3.822,1.635,2.148,.546)
 B('vent',1.892,0,H+4.124,1.387,1.853,.106)
 for j in [-1,1]:B('cool',2.373,.75+j*.664,H+3.024,5.41,.099,.063)
 # The top landing is separated from the lower landing by side walls, not a slab through the stair.
 B('workshop',.215,0,(H+floor)/2,.201,4.387,H-floor-.281,1)
 B('brushed',(end+.096)/2,-1.388,floor-.232,end+.064,1.623,.394,1)
 B('clad',2.407,-1.34,(H+floor+2.722)/2,3.671,1.569,H-floor+2.803,1)
 B('tinted',2.407,-.531,(H+floor+2.722)/2,3.26,.084,H-floor+2.5,0)
 for j in range(2):
  X,z,side=(.505,H,-1) if j==0 else (4.341,floor,1)
  B('frame',X,-1.341,z+1.163,.195,1.591,2.349)
  for t in (-1,1):B('brushed',X+side*.122,-1.341+t*.311,z+1.117,.108,.613,2.179)
  B('mint',X+side*.095,-1.341,z+2.312,.088,.299,.079)
  panel('lift',P(X+side*.103,-1.341,z+2.633),1.041,.358,r+pi*.5*side,l=0)
 B('carpet',4.994,-1.245,floor+.022,1.391,1.662,.057)
 beam('brushed',P(start,.741,H-.273),P(end,.741,floor-.271),2.684,.457,1)
 for i in range(count):
  u=start+(end-start)*i/count;z=H-(i+1)*dz
  B('porcelain',u+(end-start)*.5/count,.721,z-.082,(end-start)/count+.019,2.666,.222,0)
  B('honey',u+.03,.721,z+.036,.056,2.642,.017)
 for yy in (-.436,1.916):
  for h in (.239,.954):
   beam('chrome',P(start,yy,H+h),P(end,yy,floor+h),.054,.063,0)
  for j in range(0,count+1,3):
   o=P(start+(end-start)*j/count,yy,H-j*dz)
   beam('steel',o,add(o,(0,0,.957)),.042,l=0)
 def deck(a,b,H,h,w,d):
  quad('walkdeck',P(a,w,H),P(b,w,h),P(b,d,h),P(a,d,H),l=1)
 deck(-2.72,start,H+.051,H+.051,-2.08,2.01)
 deck(start,end,H+.051,floor+.031,-.421,1.93)
 deck(end,6.014,floor+.031,floor+.031,-2.048,2.01)
 # Lower transfer chamber. Open arcs for the stairs and sloping walkway.
 c=arm[0];slope=atan2(arm[1][1]-c[1],arm[1][0]-c[0]);center=(*c,0)
 def D(t,z,d=2.38):return (c[0]+d*cos(t),c[1]+d*sin(t),z)
 cyl('clad',*c,floor-.364,.377,2.45,16,l=1)
 cyl('zinc',*c,H+3.152,.438,2.493,16,l=1)
 cyl('alum',*c,H+3.61,.124,2.51,16,l=1)
 cyl('cool',*c,H+3.021,.095,.716,10,l=0)
 circle=Point(c).buffer(2.351,quad_segs=4)
 flat('walkdeck',circle,floor+.018,1)
 for j in range(16):
  a=j*tau/16;b=(j+1)*tau/16;t=(a+b)/2
  stair=cos(t-r)<-.37;slot=cos(t-slope)>.512
  if stair:continue
  low=floor+3.021 if slot else floor
  quad('faGlass',D(a,low),D(b,low),D(b,H+3.26),D(a,H+3.26),l=1)
  beam('pearl',D(a,H+2.881),D(b,H+2.881),.179,.658,1)
  beam('alum',D(a,low),D(a,H+3.089),.133,.15,0)
  beam('steel',D(a,low+.176),D(b,low+.176),.153,.37,1)
 # Gate number lightbox above the house, facing the relevant aircraft.
 B('trim',6.011,0,H+4.159,1.53,2.241,1.401,0)
 panel(sid,P(6.824,0,H+4.297),2.333,1.358,r+pi/2,.188,1)
 for j in [-1,1]:panel(sid,P(6.011,j*1.189,H+4.297),1.398,1.279,r+(pi if j>0 else 0),.109,0)
 glows(P(3.47,.68,H+2.925),8)
 B('brushed',3.562,0,4.106,.43,2.041,.159,0)
 B('lamp',3.562,0,3.996,.366,1.822,.063,0)
 glows(P(3.562,0,3.916),9)
 return [P(-5.04,.503,H+.04),P(-2.08,.532,H+.04),P(start,.741,H+.04),P(end,.741,floor+.036),P(5.81,0,floor+.033)]
def span(n,stand,b):
 start=portal(n);finish=tuple(b['pivot'])
 asset('T%d-Gates'%(1 if n<126 else 2),1)
 path=lift_house(n,(start,finish))
 layer('Fixed link | stand %03d'%stand,1)
 angle=atan2(finish[1]-start[1],finish[0]-start[0])
 full=dist(start,finish);length=full-3.311
 F=4.76;H=b['floor']
 def P(t,y=0,z=0):
  return pos((*start,F+(H-F)*t),angle,1.8+length*t,y,z)
 for z,w,h,m in [(-.253,3.7,.392,'frame'),(-.063,3.55,.137,'carpet'),(2.941,3.89,.241,'pearl'),(3.102,3.98,.132,'zinc')]:
  beam(m,P(0,0,z),P(1,0,z),w,h,1)
 for y in (-1.724,1.724):
  quad('glass',P(0,y,.42),P(1,y,.42),P(1,y,2.56),P(0,y,2.56),l=1)
  for z,m,w,h in [(.25,'clad',.221,.621),(2.641,'alum',.236,.427),(1.035,'chrome',.079,.09)]:
   beam(m,P(0,y,z),P(1,y,z),w,h,1 if h>.22 else 0)
  beam('honey',P(0,y*.877,.018),P(1,y*.877,.018),.069,.017,0)
  beam('chrome',P(0,y*.911,.977),P(1,y*.911,.977),.069,l=0)
  count=ceil(length/2.524)
  for j in range(count):
   t=j/count;T=(j+1)/count
   beam('brushed',P(t,y,.415),P(t,y,2.561),.145,.151,0)
   beam('alum',P(t,y,2.482 if j%2 else .517),P(T,y,.517 if j%2 else 2.482),.115,.146,0)
  from pier_media import add as fitted_media
  fitted_media(n,stand,y,angle,length,P)
  beam('lamp',P(0,y*.545,2.778),P(1,y*.545,2.778),.069,.065,0)
  beam('brushed',P(.04,y*.76,3.309),P(.944,y*.76,3.309),.099,l=0)
 for j in range(1,ceil(length/12.51)):
  t=j/ceil(length/12.51);mid=P(t,0,-.36);x,y,z=mid
  cyl('concrete',x,y,-1.33,z+1.078,.436,8,l=1)
  box('frame',mid,.674,3.625,.394,angle,l=1)
  for s1 in [-1,1]:beam('brushed',(x,y,z-1.392),P(t,s1*1.56,-.38),.217,l=0)
 # End the walk surface inside the visible rotunda rim. The simulator
 # snaps the Jetway to Ground-tagged surfaces at its own centre.
 # Use metres here so even long links stay clear of the snap point.
 edge=1+(1.511-1.36)/length
 quad('walkdeck',P(-.074,-1.522,.027),P(edge,-1.522,.027),P(edge,1.522,.027),P(-.074,1.522,.027),l=1)
 for t in [0,1]:
  for j in [-1,1]:
   beam('trim',P(t,j*1.791,-.317),P(t,j*1.791,3.119),.182,.188,1)
  beam('trim',P(t,-1.792,3.156),P(t,1.792,3.156),.224,.18,1)
 box('vent',P(.529,0,3.456),1.329,1.664,.506,angle,l=0)
 links[str(n)]=dict(stand=stand,door=n,portal=start,rotunda=finish,slope=round((F-H)/length*100,3),path=path+[P(.043,0,.03),P(.914,0,.03)])
def ring(b):
 # Fixed counter-arc of each rotunda. Open ends match all bridgehouse approaches.
 n=b['id'];x,y=b['pivot'];h=b['floor']
 asset('T%d-Gates'%(1 if n<126 else 2),1)
 layer('Rotunda flashings | stand %03d'%n,1)
 gaps=[]
 for d in BRIDGE_PORTALS[n]:
  a,k=portal(d);gaps.append((atan2(k-y,a-x),.871))
 a=radians(90-b['axis']);gaps.append((a,.83))
 def D(t,z,r=2.025):return x+cos(t)*r,y+sin(t)*r,h+z
 width=tau/40
 for j in range(40):
  u=(j-.5)*width;v=u+width
  if any(cos(j*width-A)>cos(radius) for A,radius in gaps):continue
  quad('porcelain',D(u,.012),D(v,.012),D(v,2.854),D(u,2.854),l=1)
  beam('silver',D(u,.011),D(u,2.761),.056,.065,0)
  for m,z,w in [('brushed',.166,.288),('trim',2.647,.164),('metalblue',2.493,.114)]:
   beam(m,D(u,z),D(v,z),.068,w,1)
  beam('chrome',D(u,.965,1.937),D(v,.965,1.937),.047,l=0)
 # The moving jetway provides the visible circular floor. No invisible
 # Ground disk here, otherwise the entire Jetway spawns 4.081 m high.
def passengers():
 net=json.loads(Path('data/airfield.json').read_bytes())
 for b in net['bridges']:
  for n in BRIDGE_PORTALS[b['id']]:span(n,b['id'],b)
  ring(b)
 Path('data/fixed-links.json').write_text(json.dumps(links,indent=1))
 from pier_media import receipt
 receipt()

