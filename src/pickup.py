"""Street-level interchanges and sheltered taxi queues. All distances in local metres.
Arrivals footways sit below the departures viaduct, with continuous collision surfaces.
"""
from core import *
from flow import BOUNDS,EXITS
from terminal import letters
from curbtaxis import sedan
from plazas import lamp,crossings,tactile,bollards
from arrival_roads import arrow

def stops(T):return (1399.313,) if T==1 else (320.256,432.422)
def structure(T,a):
 # Shift bearing centres off direct passenger lines and crossing stripes.
 for y in sorted((*stops(T),*EXITS[T])):
  if abs(a-y)<4.681:a=y+copysign(5.485,a-y)
 return a

def rail(x,a,b,z=.158):
 if b-a<1.:return
 for h in [.348,.962]:
  beam('brushed',(x,a,z+h),(x,b,z+h),.065,.066,0)
 n=ceil((b-a)/1.641)
 for i in range(n+1):
  y=a+(b-a)*i/n
  cyl('chrome',x,y,z,.971,.045,6,l=0)
  if i%2==0:cyl('steel',x,y,z,.09,.119,6,l=0)
def overhead(x,y,top,T,boarding=True):
 def P(u,v,z):return x+u,y+v,z
 for x0 in (-1.743,1.743):cyl('frame',x+x0,y,3.818,top-3.806,.055,7,l=0)
 lens=5.164 if boarding else 5.894
 box('ink',(x,y,3.442),lens,.208,.841,l=1)
 for sign in (-1,1):
  r=pi if sign>0 else 0
  v=.118*sign
  x1=sign*(lens/2-.469)
  box('waygold',P(x1,v,3.44),.882,.027,.816,l=0)
  a='出租车' if boarding else '网约车'
  b='Taxi' if boarding else 'E-hailing'
  letters(a,P((.701 if boarding else .939)*sign,v,3.442),1.732,.478,'light',r,0,f='simhei',dep=0)
  letters(b,P((-1.403 if boarding else -1.461)*sign,v,3.439),1.227 if boarding else 2.186,.328,'light',r,0,dep=0)
  if boarding:
   def q(u,t):return P(x1+u,.151*sign,3.421+t)
   # Pictogram with a tapered windscreen, headlamps and a taxi roof board.
   box('ink',q(0,-.057),.611,.032,.213,l=0)
   quad('ink',q(-.279,.036),q(.279,.036),q(.194,.211),q(-.194,.211),l=0)
   def c(u,t):return P(x1+u,.182*sign,3.421+t)
   quad('waygold',c(-.208,.077),c(.208,.077),c(.149,.17),c(-.149,.17),l=0)
   box('ink',q(0,.238),.17,.037,.091,l=0)
   for s in [-1,1]:
    box('ink',q(.232*s,-.18),.089,.051,.151,l=0)
    box('waygold',c(.209*s,-.058),.074,.028,.069,l=0)
  else:
   for h in [-.171,.171]:beam('ink',P(x1+.017,.159*sign,3.441+h),P(x1+.199,.159*sign,3.441),.063,.067,0)
   box('ink',P(x1-.053,.16*sign,3.441),.465,.06,.066,l=0)
def main(T):
 rng=random.Random(16721+T)
 asset('T%d-Pickup'%T,2)
 x0,x1,a,b=BOUNDS[T]
 a,b,end,ceiling,sidewalk=(1219,1622,159.44,4.967,138.793) if T==1 else (117,631,298.469,7.057,253.697)
 mids=[(147.519,150.623)] if T==1 else [(266.972,271.24),(286.41,296.38)]
 roads=[(sidewalk,147.519,2),(150.623,159.3,2)] if T==1 else [(sidewalk,266.972,4),(271.24,286.41,4)]
 C=stops(T)
 H=.155
 layer('Street  •  paved collection lanes',2)
 def pave(lo,hi,st,en,z0,mt,collision=True):
  p=rect(lo,st,hi,en)
  extrude('concrete',p,-.582,z0+.582,mt,2)
  if collision:flat('walkdeck',p,z0+.011,1)
 # Road deck, boarding islands and a clear sidewalk from every arrival door.
 pave(x1+.028,end,a,b,.04,'court',False)
 pave(x1-.031,sidewalk,a,b,H,'plazaGranite')
 for gx,G in mids:
  pave(gx,G,a,b,H,'plazaGranite')
  for s in [gx+.08,G-.08]:
   strip('porphyry',(s,a,H+.008),(s,b,H+.008),.124,0)
 for y in C:
  crossings(sidewalk,mids[0][0],y,3.46)
  for gx,G,_ in roads[1:]:crossings(gx,G,y,3.46)
  for gx,G,_ in roads:
   # Smooth the two curb steps on the ground tag, no invisible wall at the crossing.
   def slope(u,z,v,h):quad('walkdeck',(u,y-3.553,z),(v,y-3.553,h),(v,y+3.553,h),(u,y+3.553,z),l=1)
   slope(gx,H+.011,gx+.719,.079);slope(gx+.719,.079,G-.719,.079);slope(G-.719,.079,G,H+.011)
  if T==2:
   flat('walkdeck',rect(296.38,y-3.54,326.34,y+3.54),.098,1)
   flat('walkdeck',rect(380.897,y-3.51,390.235,y+3.51),.098,1)
  for gx,G in [(x1+.55,sidewalk-.36)]+mids:
   tactile([(gx,y-1.27),(G,y-1.27)],H+.014)
  if T==2:
   for side in (-1,1):rail(286.91,y+side*16.172-9.54,y+side*16.172+9.54)
 for i,(lo,hi,lanes) in enumerate(roads):
  pitch=(hi-lo)/lanes
  for k in range(lanes+1):
   x=lo+k*pitch
   for s,t in zip([a+.51]+[u+4.21 for u in C],[u-4.21 for u in C]+[b-.51]):
    if k in (0,lanes):
     x0=lo+.266 if k==0 else hi-.266
     strip('paint',(x0,s,.062),(x0,t,.062),.148,0)
    else:dashes('paint',(x,s,.062),(x,t,.062),.133,2.781,3.597,0)
   if k<lanes:
    for y in np.arange(a+13,b-4,39.38):
     if all(abs(y-yy)>6.97 for yy in C):arrow((x+.5*pitch,y,.071),-pi/2)
 # Pressed aluminium soffits, trim and rows of warm recessed fittings.
 layer('Soffit  •  panel joints and lamps',0)
 outer=151.73 if T==1 else 291.76
 box('white',((x1+outer)*.5,(a+b)*.5,ceiling),outer-x1,b-a,.123,l=1)
 for x in np.arange(x1+2.4,outer-.34,3.027):beam('frame',(x,a,ceiling-.067),(x,b,ceiling-.067),.032,.023,0)
 for j,y in enumerate(np.arange(a+2.32,b-1.71,4.432)):
  beam('frame',(x1,y,ceiling-.067),(outer,y,ceiling-.067),.032,.021,0)
  for k,x in enumerate(np.arange(x1+3.381,outer-.944,5.874)):
   if k==1 and j%2:continue
   cyl('frame',x,y+1.28,ceiling-.138,.084,.196,8,l=0)
   cyl('cool',x,y+1.28,ceiling-.173,.046,.154,8,l=0)
   if k%3==0 and j%4==0:lamp(x,y+1.28,ceiling-.231,19 if T==1 else 26)
 # Debossed trim rings and backlit advertising near the outside pillars.
 for j,yraw in enumerate(range(a+7,b,19)):
  y=structure(T,yraw)
  for x in ([137,149]if T==1 else [251,289]):
   cyl('porcelain',x,y,H,ceiling-.189,.767,18,l=1)
   cyl('brushed',x,y,H,.486,.787,18,l=0)
   cyl('steel',x,y,ceiling-1.618,.116,.793,18,l=0)
   cyl('ivory',x,y,ceiling-1.459,1.373,.791,18,1.522,l=1)
   if x!=137 and x!=251 and abs(y-C[0])>5.764 and all(abs(y-q)>5.77 for q in C):
    p=(x-1.093,y,1.886)
    box('steel',add(p,(0,0,.053)),.317,2.077,3.384,l=1)
    panel(['jadeAd','poem2','arrivals','poem0','directory','poem3','poem1'][j%7],add(p,(-.208,0,0)),1.918,3.113,-pi/2,.102,0)
 layer('Pick-up rank  •  green city taxis',0)
 # T1's current collection point is south of door 6. T2 queues reach the two pedestrian crossings.
 collect=[1300-50] if T==1 else list(C)
 for y in collect:
  for j in range(-4,6):
   a1=y+(1 if j>=0 else -1)*(7.462 if j>=0 else .751)+j*6.445
   if a1<a+3.5 or a1>b-3.5:continue
   if j==-4:continue
   sedan((sidewalk+1.541,a1,.054),-pi/2,True,False)
   if T==2 and j%3==1:sedan((sidewalk+4.946,a1-1.324,.054),-pi/2,True,False)
  for j in range(-4,4):
   y0=y+13*j+6.536
   if not a+7<y0<b-7 or min(abs(y0-k)for k in C)<9.47:continue
   x=sidewalk-.363
   rail(x,y0-4.329,y0+4.261)
   for i in (-1,1):
    cyl('steel',x,y0+4.727*i,H,.943,.1,8,l=0)
    cyl('orange',x,y0+4.727*i,H+.734,.098,.106,8,l=0)
  overhead(sidewalk-4.126,y+.326,ceiling,T,True)
  if T==2:overhead(288.925,y-.806,ceiling,T,False)
  # Two short runs for the cab queue. Open lanes at the start and end.
  for sx in (x1+.821,x1+2.381):
   rail(sx,y-25.786,y-10.715)
  if T==2:
   for j in [-1,1]:sedan((273.646,y+9.17*j,.054),-pi/2,False,j<0,'silver' if j<0 else 'car')
 layer('Arrival threshold  •  lighting',0)
 for i,y in enumerate(EXITS[T]):
  if min(abs(y-s)for s in C)>18.33:
   overhead(sidewalk-3.812,y+1.948,ceiling,T,False)
  for d in [-1,1]:
   for k in range(4):
    v=y+d*(3.923+.631*k)
    cyl('brushed',x1+.779,v,H,.81,.102,8,l=0)
    cyl('red',x1+.779,v,H+.642,.086,.107,8,l=0)
 # Pedestrian centre lines to be checked against the final assembled model.
 ys=[1399.313] if T==1 else [320.256,432.422]
 result=[]
 for idx,c in enumerate(ys):
  src=1414.5 if T==1 else (362. if idx==0 else 394.)
  tx=159.714 if T==1 else 390.31
  result.append([(x1-(.861 if T==1 else 5.25),src),(x1+3.41,src),(x1+3.41,c),(tx,c)])
 return result

