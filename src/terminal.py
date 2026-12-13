from core import *
from flow import thresholds
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
from shapely import affinity
from functools import lru_cache
class Pen(BasePen):
 def __init__(self,g):super().__init__(g);self.pc=[];self.rings=[]
 def _moveTo(self,p):self.pc=[p]
 def _lineTo(self,p):self.pc.append(p)
 def _qCurveToOne(self,p,q):
  a=self.pc[-1]
  for t in (.25,.5,.75,1):self.pc.append(mix(mix(a,p,t),mix(p,q,t),t))
 def _curveToOne(self,b,c,d):
  a=self.pc[-1]
  for t in (.25,.5,.75,1):self.pc.append(mix(mix(mix(a,b,t),mix(b,c,t),t),mix(mix(b,c,t),mix(c,d,t),t),t))
 def _closePath(self):
  if len(self.pc)>2:self.rings.append(Polygon(self.pc).buffer(0))
@lru_cache(None)
def font(n):
 f=TTFont('C:/Windows/Fonts/'+n+'.ttf')
 return f.getGlyphSet(),f.getBestCmap()
@lru_cache(None)
def outlines(ch,n):
 g,k=font(n);pen=Pen(g);g[k[ord(ch)]].draw(pen)
 poly=Polygon()
 for r in pen.rings:poly=poly.symmetric_difference(r)
 return poly
@lru_cache(None)
def glyph(ch,n):
 poly=outlines(ch,n)
 x,y,X,Y=poly.bounds
 return affinity.scale(affinity.translate(poly,-(x+X)/2,-(y+Y)/2),1/(X-x),1/(Y-y),origin=(0,0)).simplify(.008)
def letters(txt,o,w,h,m='cinnabar',r=0,l=1,ground=False,f='arialbd',dep=.11):
 u,t=axis(r);v=Z if not ground else t;normal=cross(u,v)
 # Keep the baseline and natural advances for English storefronts. Independent glyph
 # normalization makes a lowercase l or a raised apostrophe look like a full block.
 spaced=txt.isascii() and any(c.isalpha() for c in txt) and not ground
 if spaced:
  chars,cmap=font(f);adv=[chars[cmap[ord(ch)]].width for ch in txt]
  total=sum(adv);cap=outlines('H',f).bounds[3];start=-.5*total
 for i,ch in enumerate(txt):
  if spaced:
   xbase=start;start+=adv[i]
  if ch==' ':continue
  if spaced:
   sh=outlines(ch,f).simplify(cap*.0045)
   def point(x,y,z=0):return add(o,add(mul(u,(xbase+x)*w/total),add(mul(v,(y/cap-.5)*h),mul(normal,z))))
  else:
   sh=glyph(ch,f);dx=w/len(txt)
   def point(x,y,z=0):return add(o,add(mul(u,(i+.5-len(txt)/2+x*.86)*dx),add(mul(v,y*h),mul(normal,z))))
  for tri in cdt(sh).geoms:
   pts=[point(*q) for q in list(tri.exterior.coords)[:3]]
   face(m,pts if tri.exterior.is_ccw else pts[::-1],l=l)
  if ground or dep==0:continue
  for p in getattr(sh,'geoms',[sh]):
   for contour in [p.exterior,*p.interiors]:
    for a,b in zip(contour.coords,list(contour.coords)[1:]):quad(m,point(*a),point(*b),point(*b,-dep),point(*a,-dep),l=l)
def chengdu(o,r,s=1):
 layer('Roof lettering',1)
 for x in range(-17,18,2):beam('frame',pos(o,r,x*s,0,-4*s),pos(o,r,x*s,0,0),.09)
 for z in [-1.45,-.15]:beam('frame',pos(o,r,-17*s,0,z*s),pos(o,r,17*s,0,z*s),.14)
 for x,t in [(-13.7,'成'),(13.7,'都')]:letters(t,pos(o,r,x*s,-.3,.86*s),8.4*s,7.5*s,r=r,f='STXINGKA')
 letters('CHENGDU',pos(o,r,0,-.3),21.3*s,3.25*s,r=r)
def wall(a,b,z,top,step=3.2,form='glass',frames=True,openings=()):
 # Exact clear width and height. No invisible sheet of glass across a foyer.
 if openings:
  axis=1 if abs(a[1]-b[1])>abs(a[0]-b[0]) else 0
  lo,hi=sorted([a[axis],b[axis]])
  ends=sorted({0.,1.,*[(p-a[axis])/(b[axis]-a[axis]) for u,v,_ in openings for p in (u,v) if lo<p<hi]})
  for u,v in zip(ends,ends[1:]):
   p,q=mix(a,b,u),mix(a,b,v)
   rise=max([0]+[h for left,right,h in openings if left < (p[axis]+q[axis])/2 < right])
   if rise>0:
    H=top(*p) if callable(top) else top
    if z+rise>=H:continue
    beam('alum',(*p,z+rise),(*q,z+rise),.136,.154,0)
   wall(p,q,z+rise,top,step,form,frames)
  return
 # a & b are in counterclockwise perimeter order
 L=dist(a,b);n=max(1,round(L/step));pts=[mix(a,b,i/n) for i in range(n+1)]
 h=[top(*p) if callable(top) else top for p in pts]
 for i,(p,q) in enumerate(zip(pts,pts[1:])):
  quad(form,(*p,z),(*q,z),(*q,h[i+1]),(*p,h[i]),l=2)
  if not frames:continue
  for j in range(1,max(1,ceil((max(h[i],h[i+1])-z)/2.18))):
   H=z+2.18*j
   if H+.12<min(h[i],h[i+1]):beam('frame',(*p,H),(*q,H),.087,.087,0)
  if i%4==0:
   beam('alum',(*p,z),(*p,h[i]),.24,.29,1)
  else:beam('frame',(*p,z),(*p,h[i]),.13,.16,0)
  beam('alum',(*p,h[i]),(*q,h[i+1]),.21,.24,1)
def T2(x,y=0):
 # Parabolic arch, spring line asymmetry
 t=(x-215)/75
 return 36.85-21.5*t*t-1.9*t
def T1(x,y=0):return 22.9+5.1*cos((x-85)*pi/49)+.009*(x-100)
def central_roof():
 asset('T2-Hall')
 for k in range(16):
  y=134+32*k
  def half(x):return 14.9-1.0*sin(pi*(x-145)/152)**2-10.6*max(0,(x-227)/68)**1.62
  def P(i,j,d=0):
   x=145+i*5
   return (x,y+j*half(x),T2(x)+d-.26*j*j)
  layer('Bamboo leaf %02d'%(k+1),2)
  for i in range(30):
   x=145+5*i
   for j in (-1,0):
    A,B,C,D=[P(ix,jx) for ix,jx in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
    quad('roof',A,B,C,D)
    a,b,c,d=[add(p,(0,0,-.92)) for p in [A,B,C,D]]
    quad('soffit',d,c,b,a,l=0)
    if i in [0,29]:quad('alum',A,D,d,a,l=1) if i==0 else quad('alum',B,C,c,b,l=1)
    if i<29:
     e=mix(a,d,.5);f=mix(b,c,.5)
     for g,h in [(a,f),(f,d),(e,b),(e,c),(e,f),(a,b),(a,d)]:
      beam('alum',add(g,(0,0,-.12)),add(h,(0,0,-.12)),.096,.12,0 if i%2==0 else -1)
   for j in (-1,1):
    a,b=P(i,j),P(i+1,j)
    c,d=P(i,j,-1.43),P(i+1,j,-1.43)
    quad('pearl',a,b,d,c,l=1)
    beam('silver',a,b,.32,.21,1);beam('alum',c,d,.28,.22,0)
    for q in [.25,.75]:
     E=mix(a,b,q);F=mix(c,d,q)
     u=unit(sub(b,a))
     o=add(mix(E,F,.5),(0,j*.045,0))
     plate('veil',o,2.06,1.02,u,Z,l=0)
     for h in (-.32,-.11,.11,.32):beam('alum',add(add(o,mul(u,-1)),(0,.04*j,h)),add(add(o,u),(0,.04*j,h)),.061,l=-1)
     if i%2==0 or x<249:cyl('lamp',E[0],E[1]-.32*j,E[2]-1.68,.17,.175,8,l=0)
   if k<15 and x<245:
    e,f=P(i,1,-.32),P(i+1,1,-.32)
    g,h=(e[0],2*y+32-e[1],e[2]),(f[0],2*y+32-f[1],f[2])
    quad('sky',e,f,h,g,l=1)
    for u,v in [(e,g),(e,h),(f,g),(e,f),(g,h)]:beam('white',u,v,.135,l=0)
    for u,v in [(e,h),(g,f)]:beam('alum',u,add(v,(0,0,-1.13)),.095,l=-1)
   if i%2==0 and x<=245:
    a,b=P(i,-1,-1.18),P(i,1,-1.18)
    beam('silver',a,b,.122,l=0)
  for j in (-1,1):
   node=(295,y+j*half(295),T2(295)-.44)
   beam('pearl',(296,y+2.2*j,8.42),node,1.3,1.55,1)
   beam('pearl',(293.5,y+3.1*j,8.42),node,.78,1.2,1)
  box('slab',(294.2,y,8.03),7.7,8.4,.97,l=1)
  cyl('slab',295,y,-1.8,8.16,1.53,14,l=1)
  cyl('slab',295,y,6.35,1.32,1.53,14,2.83,l=1)
  for s in (-1,1):beam('concrete',(295,y,5.6),(295,y+3.52*s,7.6),1.41,1.03,l=1)
 layer('Glazed departure hall',2)
 for y in (118,630):
  a,b=(145,y),(245,y)
  wall(*( (a,b) if y==118 else (b,a)),8.4,lambda x,y:T2(x)-.7,3.12)
  for x in range(152,246,9):cyl('alum',x,y+(1 if y==118 else -1),8.5,T2(x)-9.3,.25,10,l=1)
 wall((245,118),(245,630),8.4,T2(245)-.85,3.2,openings=thresholds(2))
 from shopplan import WEST
 wall((145,630),(145,118),8.4,T2(145)-.8,4,openings=[(345,411,4.71),(178,242,4.71)]+[(y-L/2+.16,y+L/2-.16,4.22) for y,L,_ in WEST])
 for k in range(33):
  y=118+16*k
  if all(not a-.5<y<b+.5 for a,b,_ in thresholds(2)):cyl('white',244,y,8.3,T2(245)-9,.37,12,l=1)
  if k<32:
   for j in [1]:
    a=(243.6,y,9+10*j);b=(243.6,y+16,19+10*j)
    beam('steel',a,b,.085,l=-1);beam('steel',(a[0],a[1],b[2]),(b[0],b[1],a[2]),.085,l=-1)
 chengdu((205,117.3,39.2),0)
 chengdu((205,630.7,39.2),pi)
def wave_roof():
 asset('T1-Hall')
 layer('Rolling roof',2)
 ys=[1254,1290,1300,1304,1310,1314,1320,1324,1330,1334,1340,1344,1350,1354,1384,1390,1394,1400,1404,1410,1414,1420,1424,1430,1434,1440,1444,1474,1480,1484,1490,1494,1500,1504,1510,1514,1520,1524,1530,1534,1540,1575]
 def R(i,y,z=0):return (49+i*3,y,T1(49+i*3)+z)
 for i in range(35):
  for a,b in zip(ys,ys[1:]):
   g=b-a==4 and 4<=i<23
   A,B,C,D=R(i,a),R(i+1,a),R(i+1,b),R(i,b)
   quad('diffuser' if g else 'bronzeroof',A,B,C,D)
   if not g:quad('baffle',R(i,b,-.67),R(i+1,b,-.67),R(i+1,a,-.67),R(i,a,-.67),l=0)
   if g:
    for u,v in [(A,C),(A,D),(A,B),(C,D)]:beam('pearl',u,v,.14,l=0)
    for y in [a,b]:
     e,f,t=R(i,y,-.11),R(i+1,y,-.11),R(i+.5,y,-1.36)
     for u,v in [(e,t),(f,t),(R(i,y,-1.36),R(i+1,y,-1.36))]:beam('pearl',u,v,.135,l=0)
   if i==34:quad('pearl',B,C,R(i+1,b,-1.08),R(i+1,a,-1.08),l=1)
  for y in (1254,1575):
   beam('white',R(i,y,-.56),R(i+1,y,-.56),.48,1.48,2)
   beam('alum',R(i,y,.15),R(i+1,y,.15),.54,.17,1)
  for y in range(1254,1576,10):
   a,b=R(i,y,-.78),R(i+1,y,-.78)
   c,d=R(i,y,-2.05),R(i+1,y,-2.05)
   for u,v,r in [(a,b,.14),(c,d,.16),(a,c,.09),(a,d,.112)]:beam('white',u,v,r,l=0)
   if i%2==0:cyl('lamp',c[0],y,c[2]-.09,.14,.17,7,l=0)
 layer('T1 facade',2)
 for y in (1254,1575):
  wall((54,y),(131,y),6.3,lambda x,y:T1(x)-.64,openings=[(55.3,72.5,4.67)])
 wall((131,1254),(131,1575),6.3,T1(131)-.68,openings=thresholds(1))
 wall((55,1575),(55,1254),6.3,T1(55)-.68,openings=[(1397,1432,6.64)])
 for y in range(1258,1576,12):
  if all(not a-.5<y<b+.5 for a,b,_ in thresholds(1)):cyl('alum',130.2,y,6,T1(131)-7,.36,12,l=1)
  beam('alum',(131,y,13.9),(150,y,17.7),.27,.42,1)
  beam('steel',(143,y,16.4),(147,y,18.2),.14,l=0)
 for y in (1253.3,1575.7):chengdu((85,y,30.35),0 if y<1300 else pi,.87)

