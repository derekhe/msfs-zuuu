"""Public areas reconstructed from the 2025 tours. All meshes and artwork are original."""
from core import *
from terminal import letters
from gallery import seat,treebench
from interior import shop,planter,bench

def banner_arch():
 # The real video wall spans the junction, above the low passage, facing the arriving traveller.
 asset('T1-B',1)
 layer('B • panoramic screen',1)
 y=1414.5
 def P(u,d=0,h=0):return (41.76-d+.004*u*u,y-u,10.89+h)
 def crown(u):return 6.16-5.43*(u/17.55)**2
 for i in range(36):
  u=(i-18)*.965;v=u+.965
  quad('greyblue',P(u),P(v),P(v,0,crown(v)),P(u,0,crown(u)))
  beam('lightwall',P(u,0,crown(u)),P(v,0,crown(v)),.42,.57)
  if 8<=i<28:
   a=u*.98;b=v*.98
   def sky(j):return 5.49-.0078*j*j
   A,B,C,D=P(a,.17,.3),P(b,.17,.3),P(b,.17,sky(b)),P(a,.17,sky(a))
   from boards import window
   U,W,X,Y=window('Panda',3.633)
   quad('video',A,B,C,D,[(U+(X-U)*k,W+(Y-W)*h) for k,h in (((i-8)/20,0),((i-7)/20,0),((i-7)/20,(sky(b)-.3)/5.19),((i-8)/20,(sky(a)-.3)/5.19))],l=0)
   for h,m,w in [(.27,'ink',.15),(.23,'cool',.046)]:
    beam(m,P(a,.23,h),P(b,.23,h),w,w,l=0)
   beam('ink',C,D,.14,l=0)
   beam('cool',P(a,.19,sky(a)-.075),P(b,.19,sky(b)-.075),.049,l=0)
 for s in (-1,1):
  beam('ink',P(9.46*s,.19,.24),P(9.46*s,.19,4.83),.22,l=0)
  box('porcelain',P(13.08*s,-1.6,-2.29),3.8,8.96,4.57)
  box('gold',P(10.03*s,.19,-1.11),.43,2.97,1.38)
 # A flush curved LED surface with a recessed black lip and controlled self illumination.
 for k in (-1,1):
  beam('frame',P(k*9.64,.146,.054),P(k*9.64,.146,4.94),.112,l=0)
 layer('B • public cross-passage',0)
 box('porcelain',(51.06,y,10.75),21.9,34.89,.41)
 for j in (-1,1):
  for k in (6.89,11.93):
   cyl('porcelain',46.99,y+j*k,6.31,4.22,.601,22)
   cyl('brushed',46.99,y+j*k,6.32,.43,.627,22)
  for x in [-99,-73,-47,-21,5,30]:
   # Suspended soffits and recessed continuous lights beside the glass.
   box('pale',(x,y+j*13.82,11.53),25.82,7.21,.32)
   box('alum',(x,y+j*10.18,11.56),25.89,.17,.53)
   for m in range(11):cyl('halo',x-11.2+m*2.21,y+j*10.59,11.342,.036,.136,8)
  if j<0:continue
  for k in (-5.22,0,5.22):
   box('brushed',(51.11,y+k,10.512),19.66,.351,.048)
   for x in (43.36,46.35,49.3,52.26,55.22,58.18):
    cyl('halo',x,y+k,10.478,.037,.128,7)
 panel('artwalk',(45.36,y+2.48,9.64),5.71,.92,-pi/2)
 panel('right',(45.36,y-2.88,9.64),4.92,.92,-pi/2)
 for v in [-4.94,-.73,.34,4.69]:cyl('brushed',45.36,y+v,10.06,.56,.032,6)
 for j in (-1,1):
  shop((20.89,y+9.27*j,6.33),0 if j>0 else pi,'shop' if j>0 else 'leshan',19.25)
  shop((35.38,y+9.33*j,6.33),0 if j>0 else pi,'kfc' if j>0 else 'panda',9.51)
  for x in (11.42,28.85,39.13):planter((x,y+j*7.86,6.33),1.05)
 # Double-sided wayfinding on the edge of the path. The entry for 117 is opposite 109.
 for key,x,j in [(109,5,1),(110,-35,1),(111,-80,1),(114,-123,-1),(115,-74,-1),(116,-32,-1),(117,4,-1)]:
  v=y+7.41*j
  panel('gt'+str(key),(x,v,10.28),1.56,1.8,pi/2,.16,0,two=True)
  for a in [-.58,.58]:cyl('frame',x,v+a,11.2,4.67,.037,7)
 for j in [-1,1]:
  for x in [-60.8,-10.1]:
   # Short paired retail islands with signage facing the centreline.
   shop((x,y+10.05*j,6.33),0 if j>0 else pi,('book' if j<0 else 'cafe') if x< -22 else ('shop' if j>0 else 'noodle'),12.68)
  for x in (-90,-47,-2):
   box('lightwall',(x,y+j*8.5,8.11),2.38,2.7,3.6)
   box('vent',(x,y+j*8.5,9.87),2.39,2.73,.38)
   box('porcelain',(x,y+j*8.5,10.11),2.49,2.84,.12)
 for x in [-81.47,-22.8]:
  panel('Flight' if x< -60 else 'Lake',(x,y,12.44),6.36,3.55,pi/2,.21,0,two=True)
  for j in (-1,1):cyl('frame',x,y+j*2.74,14.11,2.88,.052,7)

def lightloop(o,L,radius,m,w,h,n=15):
 x,y,z=o;pts=[]
 for side in [1,-1]:
  for i in range(n+1):
   t=((i/n)-.5)*pi
   pts.append((x+side*(L+cos(t)*radius),y+side*sin(t)*radius,z))
 arc(m,pts+pts[:1],w,h,l=0)

def reclaim_lighting(x,y,i):
 layer('T1 claim • racetrack halo',0)
 lightloop((x,y,4.79),8.7,2.84,'signblue',1.173,.26)
 lightloop((x,y,4.642),8.7,2.84,'halo',.945,.094)
 for j in (-1,1):
  cyl('lightwall',x+j*7.18,y,1.02,4.63,.721,24)
  cyl('brushed',x+j*7.18,y,1.05,.35,.737,24)
  for s in (-1,1):
   cyl('steel',x+j*7.1,y+s*2.87,4.79,.91,.031,7)
   panel('id'+str(i),(x+7.48*j,y+2.68*s,4.04),1.07,1.16,pi if s>0 else 0,.14,0,two=True)
  # Vertical portrait flights panel built into the return island.
  r=pi/2*j
  box('ink',(x+5.16*j,y,2.843),.36,1.78,3.611)
  sign('id'+str(i),(x+5.39*j,y-.422*j,4.035),.823,1.025,r)
  sign('claim',(x+5.39*j,y+.414*j,3.973),.75,.26,r)
  sign('northFlight'+str(i),(x+5.393*j,y,3.087),1.655,.796,r,0,'northLED')
  sign('arrivals',(x+4.947*j,y,2.86),1.57,3.41,r+pi)
  sign('Peaks',(x+5.393*j,y,1.963),1.649,1.243,r)
  for k in range(9):cyl('brushed',x+j*10.09,y+(k-4)*.24,4.91,.78,.032,6)
def elevator(T,x,y,h,r=-pi/2):
 # Static elevator lobbies visible on both levels. Service and shaft not simulated.
 layer('Passenger lift banks',0)
 H=6.3 if T==1 else 8.4
 def P(a,b,c):return pos((x,y,0),r,a,b,c)
 box('blackglass',P(0,1.61,h/2),7.36,3.17,h,r)
 for s in (-1,1):
  for k in range(4):box('alum',P(s*3.69,.09+k, h/2),.21,.121,h,r)
  box('tinted',P(3.739*s,1.59,h/2),.113,3.06,h,r)
  for k in range(1,round(h/1.86)):box('silver',P(3.777*s,1.59,1.86*k),.148,3.11,.086,r)
 for z in (0,H):
  box('brushed',P(0,.037,z+1.79),7.81,.28,3.6,r)
  box('ink',P(0,-.123,z+3.137),7.67,.146,.99,r)
  panel('lift',P(0,-.225,z+3.13),2.06,.68,r,.065,0)
  panel('level'+('1F' if not z else '2F' if T==1 else '3F'),P(-3.07,-.23,z+3.13),.84,.74,r,.069,0)
  panel('trains' if z else 'depg',P(2.44,-.23,z+3.13),2.24,.68,r,.069,0)
  for s in (-1,1):
   u=s*1.88
   box('shadow',P(u,-.141,z+1.286),2.221,.094,2.58,r)
   for k in [-1,1]:
    box('alum',P(u+k*.473,-.223,z+1.226),.921,.062,2.445,r)
    box('brushed',P(u+k*.938,-.283,z+1.177),.034,.12,2.31,r)
   box('halo',P(u,-.256,z+2.523),1.971,.14,.057,r)
   box('signblue',P(u+s*1.283,-.158,z+1.303),.247,.127,.711,r)
   for v in [-1,1]:box('mint',P(u+s*1.283,-.231,z+1.24+.131*v),.089,.042,.089,r)
  box('lamp',P(0,-.15,z+3.655),7.56,.117,.057,r)
 for h1 in np.arange(H+4,h,1.6):
  box('brushed',P(0,-.053,h1),7.55,.132,.113,r)
  for j in range(5):box('alum',P((j-2)*1.839,-.094,h1-.81),.101,.121,1.65,r)
def arrivals():
 for T in (1,2):
  asset('T%d-Base'%T,1)
  if T==1:
   elevator(1,121.1,1387.13,15.32,-pi/2)
  else:
   for y in (320.13,421.23):elevator(2,236.19,y,20.54,-pi/2)
  layer('Ground floor wayfinding',0)
  H=6.3 if T==1 else 8.4
  x0,x1,y0,y1=(55,131,1254,1575) if T==1 else (145,245,118,630)
  base=x1-26 if T==1 else x1-30
  for x in (x0+12.55,base+5.14,x1-8.4):
   box('porphyry',(x,(y0+y1)/2,.026),.442,y1-y0,.014)
  for y in range(y0+6,y1-4,17):
   box('porphyry',((x0+x1)*.5,y,.034),x1-x0,.476,.01)
  for y in ([1280,1325,1360,1447,1488,1513,1559] if T==1 else [138,198,302,458,534,574,609]):
   x=x1-7.08
   # Backlit city columns at the public exit.
   box('ink',(x,y,1.92),1.65,1.65,3.73)
   for k in range(4):
    a=k*pi/2
    panel('directory' if k%2 else 'arrivals',pos((x,y,0),a,0,-.864,1.91),1.53,2.81,a,.06,0)
    box('halo',pos((x,y,0),a,0,-.864,3.48),1.53,.054,.046,a)
   for j in [-1,1]:cyl('brushed',x,y+j*.575,3.76,H-4.33,.079,8)
  for y in ([1328,1392.75,1474,1517] if T==1 else [176,237,344,449,546]):
   x=x1-14.7
   for k in (-1,1):cyl('brushed',x+2.73*k,y,4.12,H-4.66,.049,7)
   panel('depg',(x-1.514,y,3.87),3,.79,0,.17,0,two=True)
   panel('trains',(x+1.514,y,3.87),3,.79,0,.17,0,two=True)
   for k in (-1,1):
    cyl('porcelain',x1-3.05,y+k*4.84,.03,H-.52,.68,20)
    cyl('steel',x1-3.05,y+k*4.84,.03,.373,.706,20)
  for k in [-1,1]:
   x=62.43 if T==1 else 157.29
   y=1360.32 if T==1 else 392.47
   if T==1:
    panel('arrivals',(x+k*.95,y,2.47),1.86,2.59,0+pi,.22,0)
    panel('claim' if k>0 else 'town',(x+k*3.58,y,2.46),3.29,.83,pi,.22,0)
    if k>0:seat((x+5.48*k,y+1.02,.036),pi,5,'clayseat')
  if T==1:
   box('lightwall',(62.4,1359.93,2.85),14.89,.46,5.63)
   for s in (-1,1):
    panel('Peaks',(59.1,1424.5+s*19.23,2.52),16.53,4.45,pi/2,.34,0,back='ink')
    for y in (1301.96,1464,1538.5):seat((65.98+s*.457,y,.035),s*pi/2,6,'clayseat')
   layer('Arrival turning bay',0)
   box('lightwall',(55.79,1372,2.81),.24,23.67,5.59)
   for k in range(7):
    for side in (-1,1):box('halo',(61.55+side*3.1,1379-2.71*k,5.693),1,.12,.054)
   for side in (-1,1):
    x=61.5+2.56*side
    box('ink',(x,1366.31,10.6),.29,34.71,.054)
    for j in range(15):cyl('halo',x-.06*side,1350+j*2.4,10.554,.05,.081,8)
   box('porcelain',(65.8,1372.2,8.393),.34,30.4,4.16)
   box('brushed',(65.58,1372.2,6.46),.11,30.35,.262)
   for i in range(1,5):box('alum',(65.609,1372.2,6.48+i*.886),.069,30.35,.029)
   for y in (1381.23,1366.19):
    box('frame',(61.55,y,6.375 if y>1379 else .068),4.49,.65,.044)
    for i in range(9):box('yellow',(59.61+i*.48,y,6.411 if y>1379 else .102),.181,.53,.027)


