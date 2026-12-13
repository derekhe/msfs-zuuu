"""Domestic claim T2. Sixteen actual plan outlines with four handed oversize returns.
A closed sweep at constant distance parametrises the slats and banked bags.
"""
from core import *
from casepath import CLAIMS,NORTH,Track,bag_plan,LANE,joints,term,belt_name
from terminal import letters

# Wrapped advertising nodes (locations selected from the alternating stations in the survey).
AD=[10,12,15,17,18,21,23,25]
POST=[('锦江夜色','CHENGDU  /  NIGHTFALL'),('熊猫之都','CHENGDU  /  PANDA CITY'),
 ('日出峨眉','MOUNT  EMEI'),('九寨金秋','JIUZHAI  VALLEY'),
 ('一盏春山','MENGDING  /  TEA'),('向雪山出发','THE  ART  OF  THE  DRIVE'),
 ('川剧变脸','SICHUAN  OPERA'),('成都火锅','CHENGDU  /  HOT POT')]
def campaign(o,r,i):
 key='poster'+str(i)
 sign(key,o,3.,3.6,r,0,'postLight')
 zh,en=POST[i]
 letters(zh,pos(o,r,0,-.014,1.266),1.909 if len(zh)==4 else 2.117,.377,'light',r,0,f='simkai',dep=0)
 letters(en,pos(o,r,0,-.014,.907),1.392 if len(en)>12 else 1.021,.088,'light',r,0,dep=0)
def steel(x,y,h,base=.028,r=.664):
 cyl('brushed',x,y,base,h-base,r,24)
 cyl('chrome',x,y,base,.117,r+.025,24)
 for z in np.arange(base+1.92,h-.171,1.896):
  cyl('frame',x,y,z,.014,r+.004,24)
 for i in range(4):
  a=pi/4+i*pi/2
  box('greyblue',(x+r*cos(a),y+r*sin(a),.5*(base+h)),.018,.014,h-base,a)
def board(i,x,y,r):
 # Paired flight and baggage panels, arranged on a pylon behind the conveyor.
 def P(u,v,z):return pos((x,y,0),r,u,v,z)
 box('shadow',P(0,0,2.287),3.056,.491,2.681,r)
 box('screen',P(0,-.234,2.292),2.95,.086,2.559,r)
 sign('beltNo'+str(i),P(.976,-.294,3.095),.941,.88,r,0,'arrivalSign')
 sign('beltInfo',P(-.473,-.294,3.129),1.243,.656,r,0,'arrivalSign')
 sign('collect'+str(i),P(0,-.294,2.073),2.776,1.084,r,0,'arrivalSign')
 box('halo',P(0,-.292,1.497),2.682,.026,.019,r)
 for j in [-1,1]:
  box('brushed',P(j*1.417,-.249,2.286),.044,.049,2.59,r)
  box('trim',P(j*1.433,0,3.631),.124,.16,.094,r)
 sign('welcomeBlue',P(0,-.301,1.29),2.747,.177,r,0,'arrivalSign')
def spine(i,x,y,side):
 layer(term(i)+' • Belt %02d / display and feed'%i,0)
 for u in [-5.557,5.537]:
  steel(x+u,y,5.819,.962,.614)
 if side:steel(x-5.67,y+16*side,5.819,.962,.479)
 # Sloped inclined feed within the stationary central plate. No show-through.
 box('brushed',(x-.018,y,1.184),9.782,2.288,.453)
 for k in range(2):
  v=(-1 if k==0 else 1)*1.343
  box('frame',(x-1.57,y+v,1.148),4.708,1.023,.231)
  for j in range(10):
   a=x-3.761+j*.491
   tube('sheetEdge',(a-.162,y+v-.42,1.25),(a+.161,y+v+.42,1.25),.078,6)
 box('trim',(x+3.091,y,1.496),3.936,3.041,1.112)
 box('shadow',(x+1.074,y,1.579),.127,2.784,.541)
 for j in range(11):box('rubber',(x+.987,y-.974+j*.194,1.671),.047,.182,.377)
 if i in AD:
  # 3 x 3.6 m light box above belt. 3.70 m wide wall with 4.08 m ribbed returns.
  w=x+4.87
  box('brushed',(w,y,2.994),4.08,3.7,3.84)
  for s in [-1,1]:
   box('claimShade',(w,y+s*1.867,3.048),4.012,.061,3.689)
   for j in range(21):box('alum',(w-1.958+j*.196,y+s*1.905,3.042),.024,.083,3.711)
  box('alum',(w+2.09,y,3.025),.143,3.171,3.727)
  campaign((w+2.169,y,3.025),pi/2,AD.index(i))
  for sideY in [-1,1]:
   box('lamp',(w+2.148,y+sideY*1.528,3.024),.061,.023,3.612)
 else:
  board(i,x+6.114,y,pi/2)
 board(i,x-6.378,y,-pi/2)
 # Two perpendicular pylons carry the belt number into the approach sightline.
 for a in [-pi/2,pi/2]:
  p=pos((x,y,0),a,0,-9.819,5.09)
  box('ink',p,.857,.814,.827,a)
  for j in range(4):
   u=a+j*pi/2
   sign('beltNo'+str(i),pos(p,u,0,-.435),.767,.748,u,0,'arrivalSign')
  cyl('steel',p[0],p[1],5.488,.427,.103,7)
def belt(i,x,y,t):
 layer(term(i)+' • Belt %02d / slats'%i,0)
 def point(u,d,z):
  a,b,r=t.at(u)
  return (x+a-(d-LANE)*sin(r),y+b+(d-LANE)*cos(r),z)
 def ring(ticks,profile):
  prv=None
  for tick in [*ticks,t.L]:
   q=[point(tick,u,h)for u,h,m in profile]
   if prv:
    for j in range(1,len(q)):quad(profile[j][2],prv[j-1],q[j-1],q[j],prv[j])
   prv=q
 # Section through the skirt. The lips are independent of the moving slats.
 ticks=list(t.ticks(12,.151))
 ring(ticks,[(.136,.03,'rubber'),(.136,.163,'shadow'),(.035,.205,'steel'),(.02,.411,'brushed'),
   (0,.463,'steel'),(0,.556,'chrome'),(.048,.588,'brushed'),(.167,.586,'alum'),(.197,.537,'trim'),(.207,.516,'shadow')])
 ring(ticks,[(1.632,.918,'rubber'),(1.653,.997,'chrome'),(1.77,1.02,'brushed'),(1.971,1.021,'steel'),(2.027,1.048,'chrome')])
 center=Polygon([point(a,2.025,1.048)[:2]for a in ticks])
 assert center.is_valid
 flat('sheetEdge',center,1.047)
 # Transport plates including small interleaving seams at every joint.
 # A continuous sloping rubber surface with travelling, individually pitched joints.
 ring(list(t.ticks(4,.068)),[(.177,.533,'trim'),(1.672,.967,'beltSlat')])
 moving=bool(bag_plan(i,t))
 if moving:asset(belt_name(i,'Slats'),0)
 count=0
 for tag,keys,points in joints(i,x,y,t):
  layer(tag,0)
  count+=len(points)
  for a in points:
   # Tangent offsets keep the seam straight along the changing width of a bend.
   u,v,r=t.at(a)
   p=point(a,.183,.541);q=point(a,1.658,.97)
   for lo,hi,m in [(-.010,.005,'ink'),(.005,.009,'trim')]:
    quad(m,pos(p,r,lo),pos(p,r,hi),pos(q,r,hi),pos(q,r,lo))
 if moving:asset(term(i)+'-Base')
 layer(term(i)+' • Belt %02d / slats'%i,0)
 for idx,a in enumerate(ticks):
  if idx%7:continue
  quad('dark',point(a-.003,.016,.227),point(a+.003,.016,.227),point(a+.003,.012,.417),point(a-.003,.012,.417))
 # Do not stack the two cap layers on one another. A continuous laminated floor inlay
 # follows both long radii and returns square around the inside corners.
 ring(ticks,[(-.809,.047,'yellow'),(-.752,.047,'gold')])
 return count
def suitcase(style,scale,yaw,origin=(0.,0.,0.),angle=0.):
 # Local x is belt tangent, y inwards. Slats bank at atan(0.434/1.495).
 basis,side=axis(angle);up=unit(add(mul(side,-.434/1.495),Z))
 v=unit(cross(up,basis));u=add(mul(basis,cos(yaw)),mul(v,sin(yaw)))
 v=unit(cross(up,u))
 def P(a,b,z):return add(origin,mul(add(add(mul(u,a),mul(v,b)),mul(up,z)),scale))
 def B(m,a,b,z,l,d,h):cub(m,P(a,b,z),mul(u,.5*l*scale),mul(v,.5*d*scale),mul(up,.5*h*scale))
 color=['lacquer','indigo','trim','chrome','teagreen','honey','clay','car','greyblue','shadow','pew'][style]
 def ring(z,w,d):
  return [P(a*w,b*d,z)for a,b in ((-1,-.82),(-.893,-1),(.893,-1),(1,-.82),(1,.82),(.893,1),(-.893,1),(-1,.82))]
 prev=None
 for z,w,d,c in [(.021,.346,.218,color),(.057,.378,.264,color),(.163,.378,.264,color),(.185,.379,.265,'rubber'),(.318,.378,.264,color),(.358,.337,.222,color)]:
  pts=ring(z,w,d)
  if prev:
   for j in range(8):quad(c,prev[j-1],prev[j],pts[j],pts[j-1])
  else:
   for j in range(2,8):face(c,(pts[0],pts[j],pts[j-1]))
  prev=pts
 for j in range(2,8):face(color,(pts[0],pts[j-1],pts[j]))
 for j in range(-2,3):B(color,.116*j,0,.36,.025,.369,.014)
 for s in [-1,1]:
  B('chrome',s*.095,0,.371,.032,.048,.041)
  B('rubber',-.397,s*.18,.091,.07,.061,.069)
  B('rubber',-.397,s*.18,.26,.069,.061,.069)
  if style in (0,3,6,8):B('safety' if style==3 else 'brushed',s*.236,0,.367,.039,.452,.02)
 B('trim',0,0,.395,.219,.035,.032)
 B('paint',.012,.078,.389,.071,.199,.009)
 for j in range(6):B('dark',.011,.11+j*.008,.395,.053,.003,.003)
def build(T=2):
 report=[]
 for i,x,y,s in (CLAIMS if T==2 else NORTH):
  track=Track(s)
  n=belt(i,x,y,track)
  if T==2:spine(i,x,y,s)
  else:
   from landmarks import reclaim_lighting
   reclaim_lighting(x,y,i)
   from t1_reception import north_belt
   north_belt(i,x,y)
  cases=bag_plan(i,track)
  if cases:asset(belt_name(i),0)
  for j,(t,style,scale,yaw) in enumerate(cases):
   a,b,r=track.at(t)
   layer(term(i)+' bag %02d-%02d'%(i,j),0)
   suitcase(style,scale,yaw,(x+a,y+b,.751),r)
  if cases:asset(term(i)+'-Base')
  report.append(dict(number=i,center=[x,y],terminal=T,return_side=s if T==2 else 0,path_m=round(track.L,3),plates=n,cases=len(cases),poster=i in AD))
 Path('data/reclaim.json' if T==2 else 'data/reclaim-t1.json').write_text(json.dumps(report,indent=1))
 return report
if __name__=='__main__':
 asset('T2-Base')
 print(len(build()),len(V))
