"""Sample sight-line, waist, shin, shoulder and floor clearance on named paths in Blender.
No simulation of MSFS terrain, collisions, credentials or live airport operations.
"""
import bpy,math,json
from mathutils import Vector
from pathlib import Path

def paths():
 R={}
 def flat(name,h,*pts):R[name]=[(*p,h) for p in pts]
 flat('T1 B',6.3,(137.9,1414.5),(107.12,1414.5),(59,1414.5),(-136,1414.5))
 flat('T1 3 wontons',6.34,(127.6,1299),(114.279,1299),(114.279,1279.98),(122.021,1279.98),(122.021,1279.333))
 flat('T1 A',6.3,(59,1414.5),(59,1725),(-131,1725))
 # Level 2 retail aisle, tester islands and the two service spaces on pier A.
 flat('A currency desk',6.342,(-20.54,1728.633),(-20.54,1733.554),(-20.54,1737.88))
 flat('A local gifts',6.342,(-8.92,1729),(-8.92,1733.369),(-8.92,1736.133),(-12.284,1736.133),(-12.284,1738.145))
 flat('A beauty',6.342,(-96.703,1728.58),(-96.703,1739.463),(-104.951,1739.463))
 flat('A gifts',6.342,(-119.735,1729.21),(-119.735,1739.385),(-125.022,1739.385))
 flat('A duty free cross aisle',6.342,(-128.121,1735.792),(-87.165,1735.792))
 flat('A lounge reception',6.342,(-99.335,1721.628),(-99.335,1714.321))
 flat('A tasting',6.342,(-99.335,1721.628),(-99.335,1711.231),(-105.79,1711.231),(-105.79,1716.318),(-103.781,1716.318))
 flat('A hot meals',6.342,(-99.335,1721.628),(-99.335,1711.208),(-107.872,1711.208))
 flat('T1 C',6.3,(137.4,1299),(107.6,1299),(107.6,1265.6),(59,1265.6),(59,1120),(-130,1120))
 flat('T1 check-in',6.3,(137.4,1536),(99.3,1536),(99.3,1515.74),(99.3,1414.5))
 flat('T1 122 bar',6.34,(-129.538,1120),(-138.117,1119.718),(-141.016,1121.718))
 flat('T1 112 island',6.34,(-129.521,1414.5),(-136.827,1418.813),(-136.829,1416.671))
 flat('T1 118 bakery',6.34,(21.741,1119.158),(21.741,1105.923),(23.578,1105.923))
 flat('T1 118 Sichuan',6.34,(30.698,1118.566),(30.698,1107.01),(31.446,1107.01))
 flat('T1 118 cafe',6.34,(10.532,1120),(10.532,1113.861))
 flat('T1 118 burgers',6.34,(-11.976,1125.446),(-11.976,1134.092))
 flat('154 dining',8.44,(140.4,248.327),(128.94,248.327))
 flat('T1 self service',6.3,(106,1414.5),(106,1350),(113.15,1350))
 flat('T2 E',8.4,(252,378),(213,378),(174,378),(135,378),(1,378),(-51,378))
 flat('T2 D',8.4,(141,378),(141,756),(88,756),(-48,756))
 flat('T2 F',8.4,(252,209),(190,209),(163,210),(139,210),(139,1.5),(-49,1.5))
 flat('T2 G',8.4,(139,1.5),(372,1.5))
 for k,y,end in [('S2',375.233,220.221),('S4',533.213,220.59),('S6',372.998,232.824),('S9',321.313,216.85),('S12',303.667,220.17),('S13',423.91,219.89),('S14',439.951,220.184),('S15',382.073,233.96)]:flat('T2 arrivals '+k,.05,(225.343,y),(end,y))
 flat('T2 reception gallery',.05,(225.36,249.3),(225.36,560.67))
 flat('T2 A express passage',.05,(231.1,362.17),(231.1,394.2))
 flat('T2 S',8.4,(252,272),(228,272),(228,247),(225.21,247))
 from umplan import routes as terrace
 R.update(terrace())
 from shopplan import WEST
 for y,L,key in WEST:
  depth=1.91 if key in ['star','kfc','mac'] else 1.02 if key=='noodle' else 3.34
  flat('Shop %s %.1f'%(key,y),8.44,(141,y),(144.03+depth,y))
 flat('T2 F junction',8.43,(138,22),(138,-4.5),(167,-4.5))
 flat('T2 food court 9',8.44,(231.4,548),(231.4,599.5),(215,599.5),(215,618.72))
 flat('170 noodle bar',8.43,(158.54,1.5),(158.54,-15.902))
 flat('117 counter',6.36,(20.96,1414.5),(20.96,1403.296))
 flat('T2 L' ,8.4,(252,484),(228,484),(228,509.45),(225.23,509.45))
 flat('T2 H',8.4,(252,548),(228,548),(228,586),(225.23,586))
 R['T1 to T2']=[(73.6,1120,6.3),(73.6,1090,6.3),(73.6,816,6.32),(73.6,776,8.4),(73.6,756,8.4)]
 R['B to claim']=[(-120,1414.5,6.3),(50,1414.5,6.3),(60.41,1414.5,6.3),(60.41,1379,6.3),(60.41,1367.408,0),(60.41,1363,0),(71.5,1363,0),(71.5,1414.5,0),(131,1414.5,0)]
 for T,cy,px,x,dy,arm,yy in [(1,1414.5,16,59,11,'AC',[1725,1120]),(2,378,81,138,13,'DEF',[756,378,0])]:
  z=6.3 if T==1 else 8.4
  for tag,y in zip(arm,yy):
   Y=y+dy+1.09
   v=(1254+30 if y<cy else 1575-31) if T==1 else (378+dy if y==cy else 148 if y<cy else 599)
   w=(71.5 if T==1 else 166)
   P=[(px-11,y,z),(px-3.6,y,z),(px-3.6,Y,z),(px,Y,z),(px+z*1.84,Y,0),(x,Y,0),(x,v,0),(w,v,0),(w,cy,0),(131 if T==1 else 245,cy,0)]
   if T==1:
    exit_y,door=(1498,1536) if tag=='A' else (1340,1300)
    P=P[:-2]+[(71.5,exit_y,0),(115.34,exit_y,0),(115.34,door,0),(134.15,door,0)]
   if T==2:
    a,b=(482.,394.) if tag=='D' else (274.,362.)
    c=474. if tag=='D' else 282.
    P=P[:-2]+[(166,c,0),(209,c,0),(209,a,0),(225,a,0),(225,b,0),(248.41,b,0)]
   R[tag+' to claim']=P
 flat('T1 Leshan kitchen',.052,(115.34,1300),(115.34,1315.31),(109.08,1315.31),(107.48,1315.31))
 flat('T1 tea counter',.052,(115.34,1414.5),(115.34,1395.71),(110.581,1395.71))
 flat('T1 convenience',.052,(115.34,1414.5),(115.34,1403.23),(108.72,1403.23))
 flat('T1 south kiosk',.052,(115.34,1300),(115.34,1265.631),(120.42,1265.631))
 flat('T1 car rental',.052,(115.34,1340),(115.34,1354.85),(109.22,1354.85))
 flat('T1 exchange',.052,(115.34,1498),(115.34,1512.446),(109.77,1512.446))
 R['T1 public levels']=[(113.91,1379,6.3),(113.91,1381,6.3),(113.91,1392.592,0),(113.91,1399,0)]
 R['T2 public levels']=[(228.91,407,8.4),(228.91,414,8.4),(228.91,429.456,0),(228.91,437,0)]
 for j,(start,finish) in enumerate([(1702.641,1650.113),(1642.216,1591.623)]):
  R['A walkway '+str(j+1)]=[(57.176,u,v) for u,v in [(start+2.524,.05),(start+1.179,.05),(start,.215),(finish,.215),(finish-1.179,.05),(finish-2.421,.05)]]
 flat('A brocade exhibits',.06,(60.074,1731.29),(60.074,1580.1))
 flat('A brocade gowns',.06,(59.04,1596),(60.12,1593.6),(60.461,1593.6))
 for j in (-1,1):
  R['C walkway '+str(j)]=[(59+j*2.513,u,v) for u,v in [(1138,0),(1140.09,0),(1141.15,.2),(1190.25,.2),(1191.31,0),(1195.35,0),(1196.41,.2),(1245.51,.2),(1246.57,0),(1251,0)]]
 # Short approaches from the public side to the boarding queues. No jetway access implied.
 for n,(a,r,d) in json.loads(Path('data/gates.json').read_bytes()).items():
  u=math.cos(r);v=math.sin(r);z=6.3 if int(n)<129 else 8.4
  def doorway(depth):return (a[0]-depth*u+6.482*v,a[1]-depth*v-6.482*u,z)
  R['Queue '+n]=[doorway(13.2),doorway(4.82)]
 from buspaths import routes as busroutes
 R.update(busroutes())
 from t2buspaths import routes2
 R.update(routes2())
 from satplan import routes
 R.update(routes())
 for n,(x,y) in enumerate(((129.05,292.06),(131.23,301.671))):
  R['154 Shuttle '+str(n+1)]=[(140.36,267.38,8.4),(x,267.38,8.4),(x,270.8,8.4),(x,286.256,0),(x,y,0),(118,y,0)]
 for k,r in json.loads(Path('data/fixed-links.json').read_bytes()).items():R['Link '+k]=r['path']
 return R
def test(S,path='data/paths.json'):
 deps=bpy.context.evaluated_depsgraph_get()
 out={}
 fault=0
 for name,pts in paths().items():
  hits={};missing=[];count=0;length=0
  for a,b in zip(pts,pts[1:]):
   A,B=Vector(a),Vector(b);v=B-A;length+=v.length;N=max(1,math.ceil(v.length/.88))
   left=v.cross(Vector((0,0,1))).normalized()
   for h,d in ((.39,0),(.92,0),(1.65,0),(1.25,.29),(1.25,-.29),(1.93,0)):
    point=A+Vector((0,0,h))+d*left
    ok,q,_,_,obj,_=S.ray_cast(deps,point,v.normalized(),distance=v.length)
    if ok:hits.setdefault(obj.name,[round(k,2) for k in q])
   for i in range(N):
    u=A+(i+.5)/N*v
    ok,q,_,_,obj,_=S.ray_cast(deps,u+Vector((0,0,.29)),(0,0,-1),distance=.64)
    if not ok:missing.append([round(k,2) for k in u])
    count+=1
  if hits or missing:
   print('BLOCKED',name,hits,'gaps',len(missing),missing[:1])
   fault+=1
  out[name]=dict(length_m=round(length,1),samples=count,mesh_hits=hits,missing_floor=len(missing),points=pts)
 Path(path).write_text(json.dumps(out,indent=1,ensure_ascii=False),encoding='utf8')
 print('ROUTES',len(out),'faults',fault,'floor samples',sum(x['samples'] for x in out.values()))
 return fault

