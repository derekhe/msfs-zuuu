from core import *
from terminal import letters
def polygons(g):
 for p in getattr(g,'geoms',[g]):
  if not p.is_empty and p.area>.45:yield p
def paint(m,p,z,w):
 for a,b in zip(p,p[1:]):strip(m,(*a,z),(*b,z),w)
def runway(x,Y,W,R,m):
 asset('Field-Runways',-1);layer(R)
 r=-atan2(x[1]-x[0],3600)
 def P(u,v,z=.085):return pos((x[0],Y,z),r,u,v)
 def block(u,v,w,d,c='paint',z=.085):
  plate(c,P(u,v,z),w,d,*axis(r))
 block(0,1800,W+15,3720,'asphalt',.063);block(0,1800,W,3600,m,.072)
 for s in (-1,1):
  block(s*(W/2-.38),1800,.86,3600)
  for i in range(0,3601,60):
   p=P(s*(W/2+.21),i,.13);cyl('cool' if 600<i<3000 else 'led',*p,.11,.18,6)
  for i in range(12 if W==45 else 16):
   j=i-(5.5 if W==45 else 7.5)
   block(j*3.5+(.95 if j>0 else -.95),1800+s*1774,1.77,30)
  for t in range(15,1800-105,45):block(0,1800+s*t,.9,29)
  for j in (-1,1):
   for t,n in [(150,3),(300,3),(600,2),(750,1),(900,1)]:
    for b in range(n):block(j*(9+3*b),1800+s*(1800-t),1.54,23)
   block(j*12.1,1800+s*1390,6.5,46)
   for i in range(13):block(j*rng.uniform(2.2,6.2),1800+s*rng.uniform(1210,1416),rng.uniform(.06,.21),rng.uniform(46,225),'rubber',.086)
  rr=r if s<0 else r+pi;mark=R[:3] if s<0 else R[4:]
  letters(mark[:2],P(0,1800+s*1709,.092),16,25,'paint',rr,ground=True)
  letters(mark[2:],P(0,1800+s*1740,.092),8,17,'paint',rr,ground=True)
  for i in range(1,4):
   for j in [-1,1]:strip('yellow',P(0,1800+s*(1800+15*i)),P(j*(W*.5-2),1800+s*(1815+15*i)),.75)
  for i in range(1,29):
   p=P(0,1800+s*(1800+30*i),.04)
   box('steel',p,5,.13,.18,r)
   for j in (-2,0,2):cyl('cool',p[0]+j,p[1],.12,.16,.17,6)
def flood(x,y,z=31):
 asset('Apron-Masts')
 layer('Apron high mast',1)
 cyl('steel',x,y,-1,z+1,.43,10,.18)
 cyl('slab',x,y,-.3,1.6,.71,8,l=0)
 cyl('frame',x,y,z,.32,2.1,12)
 cyl('hot',x,y,z+.85,.27,.12,6,l=0)
 for i in range(8):
  a=i*pi/4
  p=(x+2.16*cos(a),y+2.16*sin(a),z+.14)
  box('trim',p,.69,1.18,.68,a)
  box('light',pos(p,a,.24,0,-.18),.29,1,.47,a,l=0)
  beam('steel',pos((x,y,z),a,1.9),pos((x,y,z),a,1.9,0,1.4),.06,l=-1)
  beam('steel',pos((x,y,z+1.35),a,1.91),pos((x,y,z+1.35),a+.7854,1.91),.08,l=-1)
def build_field(gates):
 asset('Field-Surfaces',-1);layer('Plain')
 plate('lawn',(0,0,-.42),44000,44000)
 layer('Airfield infield')
 plate('lawn',(0,-1450,-.027),3300,9570)
 import ramp
 plan=ramp.layout(json.loads(Path('data/airfield.json').read_bytes()))
 zlevels=[.005,.018,.025]
 for k,level,pts in plan['surfaces']:
  layer('Native pavements | '+k)
  flat({'slabs':'paving','concrete':'stand','asphalt':'asphalt'}[k],Polygon(pts),zlevels[level])
 layer('Native taxiway axis')
 net=json.loads(Path('data/airfield.json').read_bytes())
 pts=net['points']
 for e in net['edges']:
  if e['type'] in ('TAXI','PARKING','PATH'):
   a,b=[pts[e[k]]['xy'] for k in ['start','end']]
   strip('dark',(*a,.049),(*b,.049),.439)
   strip('yellow',(*a,.055),(*b,.055),.195)
 for i,t,p in features:
  if t.get('aeroway')=='holding_position' and len(p)>1:
   a,b=p[0],p[-1];u=unit(cross(Z,(*sub(b,a),0)))
   for j in [-.85,-.34,.34,.85]:dashes('yellow',add((*a,.06),mul(u,j)),add((*b,.06),mul(u,j)),.31,1 if j>0 else 28,.93)
  if t.get('aeroway')=='runway':
   lo,hi=sorted((p[0],p[-1]),key=lambda v:v[1])
   runway([lo[0],hi[0]],lo[1],int(t['width']),t['ref'],'tarmac' if lo[0]<0 else 'paving')
   asset('Field-Surfaces',-1);layer('Lead-in and shoulder lines')
 from standdata import shift
 asset('Field-Stands',-1)
 layer('Native aircraft stand paint')
 for kind,desc,line in plan['lines']:
  m='paint' if 'SERVICE' in kind else 'safety' if 'RED' in kind else 'yellow'
  if kind=='EDGE_LINE_SOLID':
   line0=LineString(line)
   for d in (+.19,-.19):
    g=line0.offset_curve(d,quad_segs=2)
    for seg in ramp.lines(g):paint('yellow',list(seg.coords),.041,.166)
   for i in range(0,int(line0.length),45):
    p=line0.interpolate(i);cyl('edge',p.x,p.y,.042,.147,.112,5)
   continue
  z=.079 if m!='yellow' else .085
  if m=='yellow':paint('dark',line,z-.006,.42)
  if kind=='EDGE_SERVICE_DASHED':
   for a,b in zip(line,line[1:]):dashes(m,(*a,z),(*b,z),.157,1.656,1.702)
  else:paint(m,line,z,.235 if 'WIDE' in kind else .153)
 for kind,h,w,vs,n in plan['hatch']:
  g=Polygon(vs);p=g.centroid
  for d in range(-7,8):
   line=LineString([shift((p.x,p.y),h,t,d*w) for t in [-8,8]]).intersection(g)
   for q in ramp.lines(line):paint('safety',list(q.coords),.073,.144)
 for n,xy,h in plan['stands']:
  a=(*xy,.09);r=radians(-h)
  plate('rubber',a,6.31,3.441,*axis(r))
  letters(str(n),(*xy,.093),5.45,2.68,'yellow',r,ground=True)
 for x,y,z in plan['masts']:flood(x,y,z)
