"""Lower A pier into T1. The long hall, a recessed running light, an off-centre
belt, and exhibition bays are inferred from Gou Xiangkai's July 2026 photographs.
One art assembly, each panel positioned and labelled independently, metres.
"""
from core import *
from brocade_art import THEMES,LABELS
from terminal import letters
X=59.
W=3.619
pitch=10.74
bays=14
entry=1729.17
end=entry-pitch*bays
mid=(entry+end)*.5
length=entry-end
def B(m,u,v,z,w,d,h,l=0):
 box(m,(X+u,v,z),w,d,h,0,l)
def tile(key,s,o,r,w,h,reps=1,mt='brocade'):
 # even reflection across the weft on every other width, under one gilt frame
 l,b,a,t=atlas[key]
 for i in range(reps):
  x=(i/reps-.5)*w;d=w/reps
  p,q=(l,a) if i%2==0 else (a,l)
  quad(mt,pos(o,r,x,0,-h*.5),pos(o,r,x+d,0,-h*.5),pos(o,r,x+d,0,h*.5),pos(o,r,x,0,h*.5),[(p,b),(q,b),(q,t),(p,t)])
def corridor():
 layer('A • Concourse carpet and lining',0)
 B('carpetEdge',0,mid,.037,2*W,length,.019)
 B('cloudCarpet',0,mid,.051,2*W-2.112,length,.012)
 B('silkIvory',0,mid,3.372,W*2,length,.071,1)
 for s in (-1,1):
  B('brushed',s*(W-1.05),mid,.058,.018,length,.013)
  B('silkIvory',s*(W+.207),mid,1.695,.416,length,3.349,1)
  B('champagne',s*(W-.019),mid,.196,.078,length,.294)
  B('brushed',s*(W-.069),mid,.091,.039,length,.084)
  for z in (.357,1.933,2.662):
   B('brushed',s*(W-.004),mid,z,.009,length,.006)
  for y in np.arange(end+.617,entry,2.088):B('brushed',s*(W-.006),y,1.479,.013,.006,2.493)
  for y in (end,entry):
   B('silkIvory',s*(W+.392),y,1.731,.829,.174,3.471)
   B('champagne',s*(W+.399),y,.19,.894,.197,.306)
   B('brushed',s*(W+.021),y,1.556,.14,.212,3.141)
 for y in (end,entry):
  B('frosted',0,y,4.416,8.86,.285,2.338,1)
  B('brushed',0,y,3.236,7.352,.243,.091)
 layer('A • Cove lighting and vents',0)
 for i in range(bays):
  c=entry-(i+.5)*pitch
  # Satin folded side strips carrying narrow wash and track lights.
  B('zinc',0,c,3.323,5.136,10.51,.031)
  for j in range(21):
   B('silkIvory',0,c+(j-10)*.491,3.29,4.658,.484,.048)
  for s in (-1,1):
   B('silkGlow',2.401*s,c,3.296,.156,10.423,.023)
   B('chrome',2.487*s,c,3.211,.027,10.392,.159)
   B('champagne',2.576*s,c,3.138,.207,10.466,.085)
   B('lightwall',3.581*s,c,2.904,.291,pitch,.18)
   B('champagne',3.519*s,c,2.755,.292,pitch,.047)
   B('brushed',3.419*s,c,2.848,.055,pitch,.171)
   B('silkGlow',3.529*s,c,2.836,.145,pitch,.016)
   a=X+s*2.627;b=X+s*3.389
   quad('pearl',(a,c-5.339,3.132),(a,c+5.339,3.132),(b,c+5.339,2.779),(b,c-5.339,2.779))
   # Outlet louvres in the white end bays. A thin rim and two brass fasteners.
   B('silkIvory',s*3.582,c+3.839,2.441,.062,1.519,.389)
   B('greyblue',s*3.543,c+3.839,2.443,.019,1.442,.344)
   for k in range(9):B('frosted',s*3.528,c+3.831,2.292+.037*k,.022,1.438,.021)
   for j in range(7):
    y=c+(j-3)*1.442
    a=(X+2.886*s,y,3.035);b1=(X+s*2.863,y,2.986)
    tube('brushed',a,b1,.084,12,.077,0)
    tube('silkGlow',b1,(X+s*2.859,y,2.978),.065,12,l=0)
   # Adjustable miniature spots on a track in front of the exhibits.
   for j in [-1,0,1]:
    y=c+j*2.552
    B('white',s*2.561,y,3.049,.071,.154,.068)
    tube('white',(X+s*2.546,y,3.026),(X+s*2.637,y,2.89),.056,9,.078,0)
    tube('silkGlow',(X+s*2.637,y,2.89),(X+s*2.648,y,2.874),.07,9,l=0)
   B('silkGlow',0,c+s*5.198,3.266,4.772,.124,.023)
  for u,v in [(.215,-3.833),(.04,2.154)]:
   cyl('brushed',X+u,c+v,3.231,.039,.062,8)
   cyl('gold',X+u,c+v,3.2,.052,.028,8)
 for i in range(bays+1):
  y=entry-i*pitch
  B('brushed',0,y,3.204,5.231,.277,.189)
  B('lightwall',0,y,3.096,4.923,.224,.014)
  for s in (-1,1):
   x=X+3.289*s
   cyl('silkIvory',x,y,.142,2.546,.375,20,l=1)
   cyl('brushed',x,y,.052,.203,.387,20)
   cyl('silver',x,y,.238,.032,.392,20)
   cyl('frame',x,y,1.217,.009,.381,20)
   cyl('pearl',x,y,2.638,.233,.377,20,.487)
   cyl('brushed',x,y,2.841,.071,.495,20)
def exhibit(s,y,i):
 r=-s*pi/2
 u=X+s*(W-.212)
 P=lambda a,b,z:pos((u,y,0),r,a,b,z)
 def panel(m,a,b,h,w,d,z):box(m,P(a,b,h),w,d,z,r)
 layer('A • Shu textile %02d  '%(i+1)+LABELS[i],0)
 # Shadow seam hints at the clearance to the wall. The fabric wraps around each edge.
 w=5.476;h=1.289;z=1.688
 panel('shadow',0,.134,z,w-.234,.147,h-.095)
 panel('champagne',0,.068,z,w+.018,.122,h+.018)
 panel('silkGold',0,.004,z,w,.008,h)
 tile('woven'+str(i),s,P(0,-.003,z),r,w,h,4)
 for t in (-1,1):
  panel('champagne',0,.001,z+t*.5*h,w+.013,.017,.016)
  panel('silkGold',w*.5*t,-.002,z,.011,.014,h)
 panel('lightwall',3.11,.165,1.501,.542,.067,.167)
 sign('swatch'+str(i),P(3.11,.126,1.501),.533,.153,r,0,'brocadeType')
 panel('pearl',-2.034,.175,.568,.205,.031,.091)
 for k in [-1,1]:panel('frame',-2.034+.051*k,.156,.564,.009,.011,.038)
def story(s,y,i):
 from brocade_art import INTRO
 layer('A • Art wall %02d  '%(i+1)+INTRO[i][0],0)
 r=-s*pi/2
 P=lambda u,v,z:pos((X+s*(W-.26),y,0),r,u,v,z)
 def b(m,x,v,z,w,d,h):box(m,P(x,v,z),w,d,h,r)
 col=THEMES[i]
 b('trim',0,.157,1.564,9.816,.128,2.397)
 b(col,0,.079,1.567,9.772,.057,2.371)
 for h in (.572,.596):b('silkGold',0,.045,h,9.728,.014,.007)
 b('brushed',0,.084,2.745,9.713,.134,.083)
 b('champagne',0,.086,.375,9.741,.137,.051)
 if i==0:
  b('silkGold',-3.938,.042,1.566,.017,.026,2.287)
  letters('云锦风华',P(-2.283,.018,1.735),2.382,.433,'silkLine',r,l=0,f='simkai',dep=.023)
  letters('蜀锦艺术长卷',P(-2.267,.015,1.289),1.922,.193,'silkLine',r,l=0,f='simhei',dep=.018)
  # The two opening texts are deliberately individually placed.
  for j in (0,1):sign('story'+str(j),P(1.345+1.951*j,.037,1.594),1.739,1.288,r,0,'brocadeType')
  return
 b('shadow',-.911,.004,1.588,7.417,.112,1.494)
 b('silkPlum' if i==7 else 'champagne',-.912,-.057,1.592,7.391,.039,1.482)
 key={1:'scroll3',2:'woven4',3:'woven6',4:'scroll1',5:'woven9',6:'scroll0',7:'scroll2',8:'scroll3'}[i]
 tile(key,s,P(-.912,-.082,1.592),r,7.368,1.453,1 if key.startswith('scroll') else 5)
 sign('story'+str(i),P(3.651,.038,1.575),1.852,1.371,r,0,'brocadeType')
 # A single acrylic layer in front of the context text, not the tactile textile.
 for x in [2.664,4.633]:
  for h in (.641,2.489):tube('chrome',P(x,.051,h),P(x,-.153,h),.015,9,l=0)
 for h in [.511,2.651]:
  b('brushed',3.639,-.133,h,2.113,.045,.036)
 quad('displayGlaze',P(2.586,-.131,.526),P(4.691,-.131,.526),P(4.691,-.131,2.631),P(2.586,-.131,2.631))
def exhibits():
 c=lambda i:entry-(i+.5)*pitch
 for i,j in enumerate([0,1,3,5,6,8,10,11,13]):story(1,c(j),i)
 for i,(j,s) in enumerate([(2,1),(2,-1),(4,1),(4,-1),(1,-1),(3,-1),(5,-1),(7,1),(7,-1),(9,1),(9,-1),(11,-1)]):
  exhibit(s,c(j),i)
 # Maritime blue return between the last art bay and the baggage hall.
 return [c(j)for j in range(bays)]

def walk(c,start,finish,idx):
 assert finish<start
 y=(start+finish)*.5;d=start-finish
 layer('A • walk %d / handrail and comb'%idx,0)
 B('frame',c,y,.102,1.851,d,.118)
 B('brushed',c,y,.164,1.735,d,.047)
 B('greyblue',c,y,.195,1.372,d,.029)
 for j in range(-27,28):
  B('silver',c+.024*j,y,.212,.011,d,.006)
 for t in (-1,1):
  u=c+t*.824
  B('yellow',c+t*.634,y,.22,.019,d,.006)
  B('brushed',u,y,.202,.329,d+.117,.296)
  B('rubber',u,y,.362,.136,d,.034)
  B('steel',u,y,.419,.116,d,.085)
  quad('bal',(X+u,start,.433),(X+u,finish,.433),(X+u,finish,1.063),(X+u,start,1.063))
  B('shadow',u,y,1.091,.093,d,.068)
  B('silver',u,y,1.032,.061,d,.044)
  for h in np.arange(finish+1.542,start-.8,2.019):
   B('brushed',u,h,.747,.021,.024,.588)
  for s in [-1,1]:
   v=y+s*d*.5
   arcPts=[(X+u,v+s*.39*sin(pi*j/16),.699+.395*cos(pi*j/16))for j in range(17)]
   arc('rubber',arcPts,.097,l=0)
   for pt,pt2 in zip(arcPts,arcPts[1:]):face('bal',[pt,pt2,(X+u,v,.699)],l=0)
   B('steel',u,v+s*.097,.358,.24,.546,.547)
   B('brushed',u,v+s*.176,.366,.253,.458,.412)
   B('trim',u,v+s*.416,.461,.196,.051,.211)
   B('mint' if s>0 else 'red',u,v+s*.446,.458,.137,.016,.133)
   B('frame',u,v+s*.463,.463,.167,.012,.031)
   if s>0:
    for j in (-1,1):beam('frame',(X+u+.067*j,v+.466,.452),(X+u,v+.466,.511),.019,.016,l=0)
   B('silver',u,v-s*.277,.475,.225,.351,.048)
 for s in (-1,1):
  v=y+s*d*.5
  for j,m in enumerate(['brushed','frame','brushed']):
   a=v+j*.393*s;b=v+(j+1)*.393*s
   h=.213-.051*j;k=h-.051
   quad(m,(X+c-.935,a,h),(X+c-.935,b,k),(X+c+.935,b,k),(X+c+.935,a,h))
   for r in (-1,1):beam('brushed',(X+c+r*.892,a,h+.005),(X+c+r*.892,b,k+.005),.027,.021)
  for k in range(22):
   B('gold',c+(k-10.5)*.061,v,.222,.019,.126,.008)
  B('rubber',c,v+.12*s,.211,1.391,.031,.015)
  if s>0:
   u=c-1.104
   cyl('brushed',X+u,v+.231,.067,1.27,.042,8)
   cyl('brushed',X+u,v+.231,.064,.071,.167,10)
   B('navy',u,v+.224,1.188,.745,.086,.266)
   for j in [0,1]:sign('aBelt'+str(j),(X+u,v+.278,1.25-j*.122),.706,.099,pi,0,'brocadeLED')
  layer('A • walk %d / ground ramp'%idx,2)
  a=v+s*1.179
  ramp=[(X+c-.751,v,.222),(X+c-.751,a,.066),(X+c+.751,a,.066),(X+c+.751,v,.222)]
  quad('walkdeck',*(ramp[::-1] if a>v else ramp),l=2)
  layer('A • walk %d / handrail and comb'%idx,0)
 layer('A • walk %d / ground deck'%idx,2)
 quad('walkdeck',(X+c-.755,finish,.226),(X+c+.755,finish,.226),(X+c+.755,start,.226),(X+c-.755,start,.226),l=2)
def guide(y):
 layer('A • Baggage wayfinding',0)
 B('ink',1.238,y,2.682,2.489,.158,.72)
 for k in (1,-1):
  sign('aClaim',(X+1.238,y+k*.092,2.683),2.451,.699,pi if k>0 else 0,0,'brocadeLED')
  B('silkLine',1.24,y+k*.086,2.34,2.42,.023,.013)
  cyl('brushed',X+1.238+.864*k,y,3.011,.286,.023,8)
def silk():
 asset('T1-Base')
 corridor()
 exhibits()
 walk(-1.824,1702.641,1650.113,1)
 walk(-1.824,1642.216,1591.623,2)
 for y in [1707.437,1646.982,1584.317]:guide(y)
 fashion()
def fashion():
 layer('A • Contemporary dress',0)
 y0=entry-12.5*pitch
 r=-pi*.5
 o=(X+2.851,y0,0.)
 def p(*args):return pos(o,r,*args)
 def b(m,x,y,z,w,d,h):box(m,p(x,y,z),w,d,h,r)
 b('silkBlue',0,.553,1.445,8.939,.212,2.758)
 b('champagne',0,-.126,.139,8.416,1.453,.16)
 b('walnutBar',0,-.087,.241,8.336,1.411,.047)
 b('silkLine',0,-.854,.193,8.218,.023,.031)
 letters('锦绣天府',p(-2.63,.396,1.734),2.708,.612,'silkLine',r,l=0,f='simkai',dep=.042)
 letters('安逸四川',p(-2.63,.419,1.082),1.617,.273,'silkGold',r,l=0,f='simkai',dep=.027)
 for j in range(13):b('silkGold',-4.036+j*.223,.42,.622,.093,.021,.016)
 for j in range(3):
  u=-.288+j*1.62;d=-.189+.154*cos(j*2.5)
  q=r+.372-j*.211
  dress(p(u,d,.276),q,[1,3,10][j],j)
  b('silkGold',u,-.734,.344,.536,.033,.137)
  sign('swatch'+str([1,3,10][j]),p(u,-.754,.345),.451,.117,r,0,'brocadeType')
def dress(o,r,k,j):
 # Tailored silk forms displayed on individual brass stands. Vary the hem,
 # sleeves and pose. Elliptical rings preserve the width of a real garment.
 def point(*p):return pos(o,r,*p)
 cyl('champagne',*o,.037,.294,20)
 cyl('walnutBar',*o,.098,.189,16,.062)
 cyl('brushed',*point(0,0,.062),1.331,.023,8)
 cyl('walnutBar',*point(0,0,1.37),.214,.077,12,.064)
 ell('champagne',point(0,0,1.608),.046,.046,.058,12,6,r)
 start=[.196,.703,.115][j]
 rings=[(start,.328 if j!=1 else .227,.193 if j!=1 else .139),(.824,.209,.147),(.953,.176,.139),(1.079,.153,.112),(1.207,.177,.113),(1.296,.195,.132),(1.37,.211,.106),(1.412,.218,.091),(1.458,.124,.074),(1.47,.083,.083),(1.543,.078,.076)]
 key='woven'+str(k)
 a,b,c,d=atlas[key]
 n=32
 prev=None
 for level,(z,rx,ry) in enumerate(rings):
  row=[]
  for i in range(n+1):
   ang=tau*i/n-pi*.5
   pleat=1+(.018+.068*(1-z/1.546)**3)*cos(10*ang)
   row.append(point(rx*pleat*cos(ang),ry*pleat*sin(ang),z+.009*cos(5*ang)))
  if prev:
   for i in range(n):
    x=a+(c-a)*i/n;xx=a+(c-a)*(i+1)/n
    y=b+(d-b)*(rings[level-1][0]-start)/(1.543-start)
    yy=b+(d-b)*(z-start)/(1.543-start)
    quad('brocade',prev[i],prev[i+1],row[i+1],row[i],[(x,y),(xx,y),(xx,yy),(x,yy)])
  if level in (0,9,10):arc('silkGold',row,.008,l=0)
  prev=row
 for side in (-1,1):
  endpt=point(side*(.394 if j==1 else .309),-.027,1.026 if j==1 else 1.268)
  collar=point(side*.128,.007,1.366)
  axis0=unit(sub(endpt,collar))
  axis1=unit(cross(axis0,Z));axis2=unit(cross(axis0,axis1))
  prev=None
  for t,radius in [(0,.083),(.253,.094),(.49,.096),(.908,.096 if j!=1 else .119),(.991,.101 if j!=1 else .123),(1.,.102 if j!=1 else .124)]:
   centre=mix(collar,endpt,t);v=b+(d-b)*t*.33;row=[]
   for i in range(17):
    f0=tau*i/16
    row.append(add(centre,add(mul(axis1,cos(f0)*radius),mul(axis2,sin(f0)*radius))))
   if prev:
    for i in range(16):
     l=a+(c-a)*i/32;h=a+(c-a)*(i+1)/32
     quad('brocade' if t<.99 else 'silkGold',prev[i],prev[i+1],row[i+1],row[i],[(l,old),(h,old),(h,v),(l,v)])
   prev=row;old=v
  arc('champagne',row,.006,l=0)
 for i in range(6):
  t=i/5
  ell('silkGold',point(.103*t,-.094-.039*t,1.458-.192*t),.012,.017,.012,8,4,r)
if __name__=='__main__':
 silk()
 dump('work/silk.pkl')
