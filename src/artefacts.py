"""Original brass-to-patina reliefs, and translucent ridges woven above the lounge."""
from core import *
def loop(a,b,r,t,n=11):
 return [(a+r*cos(i*tau/n),b+t*sin(i*tau/n)) for i in range(n+1)]
def coil(x,y,r,s=1,n=19):
 return [(x+r*(1-.91*i/n)*cos(i*2.99*pi/n),y+s*r*(1-.91*i/n)*sin(i*2.99*pi/n)) for i in range(n+1)]
def motif(k):
 # Five distinct silhouettes. Local U,V are the coordinates of each metal cutout.
 if k==0: # feather
  yield [(-1,-.47),(.05,.12),(.87,.51),(.64,.14),(.19,-.22),(-.68,-.34),(-.43,.2),(.33,.58),(.87,.51)]
  for t in (0,.25,.5):
   yield [(-.4+t,.17+.41*t),(-.45+t,-.18+.52*t),(-.23+t,-.27+.21*t)]
 elif k==1: # fish and forked tail
  yield [(-.83,0),(-.35,.33),(.12,.4),(.64,.2),(.93,0),(.6,-.22),(.05,-.39),(-.41,-.28),(-.83,0),(-1.16,.42),(-.72,.23),(-.68,0),(-.72,-.22),(-1.16,-.44),(-.83,0)]
  yield loop(.53,.042,.086,.086,6)
  yield [(.21,.37),(.38,0),(.19,-.37)]
  for x in (-.32,-.04):yield [(x,.26),(x+.15,.0),(x,-.26)]
 elif k==2: # bird
  yield [(-1,-.4),(-.32,.01),(-.71,.14),(-.92,.49),(-.19,.35),(.17,.18),(.44,.56),(.74,.51),(.96,.23),(.61,.26),(.43,-.11),(.17,-.27),(-.29,-.21),(-1,-.4)]
  yield [(-.69,.34),(-.18,.19),(.19,-.09),(.08,-.48),(-.18,-.45)]
  yield loop(.597,.412,.05,.05,6)
  yield [(-.45,.05),(-.13,.06),(.03,-.06)]
 elif k==3: # auspicious rolling cloud
  yield [(-1,-.15),(-.87,.15),(-.62,.2),(-.3,.15),(-.18,.43),(.22,.47),(.46,.16),(.7,.26),(.96,.12),(1,-.06),(.82,-.22),(.26,-.19),(.0,-.39),(-.45,-.34),(-1,-.15)]
  yield coil(.048,.089,.235)
  yield [(-.82,-.05),(-.55,.02),(-.26,-.14),(-.01,-.18),(.42,.017),(.8,.032)]
 else: # long curling dragon
  yield [(-1.1,-.26),(-.87,-.1),(-.59,.34),(-.19,.38),(.08,-.18),(.39,-.12),(.46,.31),(.81,.36),(1.02,.1),(.89,-.02),(.68,.13),(.57,-.26),(.2,-.5),(-.13,-.3),(-.36,.19),(-.57,.02),(-.67,-.26),(-1.1,-.26)]
  yield [(.52,.27),(.39,.56),(.24,.58)]
  yield [(.701,.35),(.573,.59),(.83,.67)]
  yield loop(.764,.228,.057,.057,6)
  yield [(-.57,.26),(-.65,.51),(-.87,.54)]
def clouds(x,y,z):
 layer('C • 古蜀文明 · bronze silhouettes',0)
 rg=random.Random(801)
 for i in range(17):
  t=(i-8)/8
  for j in range(5 if i%3 else 4):
   if abs(t)<.18 and j in (0,4):continue
   a=x+(j-2)*2.92+1.87*sin(2.6*t+j*.48)+rg.uniform(-.28,.28)
   b=y+t*12.88+rg.uniform(-.23,.23)
   c=z-.85*t*t+.68*sin(j*.93+t*2.75)+.21*cos(11*t)-.61
   ang=rg.uniform(-.46,.46);sc=rg.uniform(.68,1.06)
   tilt=rg.uniform(.29,.97)
   key='shuOxide'+str(min(6,max(0,int((1-t)*3.49+.32*sin(j)))))
   def P(u,v):
    p=sc*(u*cos(ang)-v*sin(ang));q=sc*(u*sin(ang)+v*cos(ang))
    return a-q*cos(tilt),b+p,c+q*sin(tilt)
   for line in motif((i*3+j+rg.randrange(3))%5):
    for p,q in zip(line,line[1:]):
     u,v=unit((p[1]-q[1],q[0]-p[0]))
     u*=.043;v*=.043
     A=P(p[0]+u,p[1]+v);B=P(p[0]-u,p[1]-v)
     C=P(q[0]-u,q[1]-v);D=P(q[0]+u,q[1]+v)
     quad(key,A,B,C,D,l=0)
     quad('bronze',A,D,add(D,(0,0,.038)),add(A,(0,0,.038)),l=0)
   for side in (-.56,.56):
    e=P(side,.075)
    beam('steel',e,(*e[:2],16.63-3.79*t*t),.008,l=0 if j%2 else -1)
 # Thin nested cloud lines floating above the written shapes.
 for l in (0,1):
  for j in range(6):
   line=[]
   for i in range(76):
    t=(i-37.5)/37.5
    line.append((x+(-5.33 if l else 4.43)+.111*j+2.38*cos(5*t),y+12.88*t,14.8-1.67*t*t+.33*cos(8*t+j*.17)+j*.041))
   arc('shuOxide'+str(1 if l else 5),line,.026,l=0)
def woven_peak(x,y):
 # A second layer of tightly drawn fine strands, offset in depth from the foreground silk.
 for j in range(3):
  prev=None
  for i in range(221):
   t=i/220;u=t-.5
   a=x+1.46*sin(t*6.88+j*.71)+1.143*j
   b=y+u*27.65
   z=11.65-.36*j+1.17*sin(t*3.6-.53+j*.37)
   h=1.64*sin(t*pi)*(.28+.62*abs(cos(t*pi*3.15+j*.73))**3+.22*cos(i*.27)+.11*sin(i*.97))+.477
   A=(a,b,z);B=(a,b,z+h)
   if prev:
    C,D=prev
    quad('silk',C,A,B,D,l=0)
    if not j:
     for f in (.08,.19,.29,.47,.69,.84):beam('outline',mix(C,D,f),mix(A,B,f),.011,l=0)
   prev=(A,B)

