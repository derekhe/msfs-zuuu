"""White tensile membrane toll shelters, modelled after CTU's July 2025 upgrade photographs."""
from core import *
from terminal import letters
def canopy(o,rot,W,D,entrance):
 W+=2.756
 def P(*a):return pos(o,rot,*a)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,rot,l)
 def truss(p,q):
  N=ceil(dist(p,q)/.952)
  beam('ivory',p,q,.143,.133,1)
  A=add(p,(0,0,-.506));B0=add(q,(0,0,-.506))
  beam('ivory',A,B0,.091,.095,1)
  for j in range(N):
   beam('ivory',mix(p,q,j/N),mix(A,B0,(j+.5)/N),.053,.053,0)
   beam('ivory',mix(A,B0,(j+.5)/N),mix(p,q,(j+1)/N),.045,.045,0)
 for d in (-1,1):truss(P(d*D*.5,-W*.5,5.653),P(d*D*.5,W*.5,5.653))
 for d in (-1,1):truss(P(-D*.5,d*W*.5,5.653),P(D*.5,d*W*.5,5.653))
 spans=max(2,round(W/13.211))
 if W>38:spans=4
 pitch=W/spans
 for j in range(spans):
  b=-W*.5+pitch*(j+.5);top=5.719+min(4.319,3.014+.076*pitch)+(.639 if spans%2 and j==spans//2 else 0)
  def surface(s,u):
   x,y=s*D*.5,b+u*pitch*.5
   # Common edge curves match exactly on adjacent membranes.
   z=5.729+.395*((1-s*s)+(1-u*u))+(top-6.519)*(1-abs(s)**2)*(1-abs(u)**2)*exp(-1.825*hypot(s,u))
   return P(x,y,z)
  stations=[u*abs(u)**.37 for u in np.linspace(-1.,1.,21)]
  for ii,(s,t) in enumerate(zip(stations,stations[1:])):
   for jj,(u,v) in enumerate(zip(stations,stations[1:])):
    a1,b1,c1,d1=surface(s,u),surface(t,u),surface(t,v),surface(s,v)
    quad('ivory',a1,b1,c1,d1,l=2)
  for u,v in zip(stations,stations[1:]):
   for k in (-1,1):
    a1=surface(k,u);b1=surface(k,v)
    quad('ivory',a1,b1,P(k*D*.5,b+v*pitch*.5,5.622),P(k*D*.5,b+u*pitch*.5,5.622),l=1)
    if j==0 and k<0 or j==spans-1 and k>0:
     quad('ivory',surface(u,k),surface(v,k),P(v*D*.5,b+k*pitch*.5,5.622),P(u*D*.5,b+k*pitch*.5,5.622),l=1)
  for k in [(-1,-1),(1,-1),(1,1),(-1,1)]:
   arc('chalk',[surface(k[0]*t,k[1]*t)for t in stations if t>=0],.031,.041,0)
  cyl('steel',*P(0,b,top-.312),1.389,.072,9,.051,1)
  for z,r in [(.106,.264),(.546,.146),(.92,.085)]:ell('chrome',P(0,b,top+z),r,r,.132,8,4,l=0)
  truss(P(-.499*D,b,5.509),P(.499*D,b,5.509))
  B('ivory',0,b,(top+5.43)*.5,.133,.147,top-5.39,0)
 # Free-standing red characters. Read along local -Y from the approaching lanes.
 text='入口' if entrance else '出口'
 for i,k in enumerate([text[0],'ENTRANCE' if entrance else 'EXIT',text[1]]):
  t=(1-i)*5.792;h=.978 if i==1 else 1.57
  for a in [-.413,.416]:B('steel',-D*.5,t+a,6.203,.065,.082,1.329)
  letters(k,P(-D*.5-.122,t,6.79),5.477 if entrance and i==1 else 2.724 if i==1 else 1.992,h,'cinnabar',rot-pi/2,1,f='simhei' if i!=1 else 'arialbd',dep=.161)
def booth(P,r):
 # Moulded fascia with a wraparound window and projecting sill.
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
 B('ivory',-.344,0,1.506,2.364,1.319,2.531,1)
 B('slab',-.344,0,.386,2.391,1.344,.28)
 B('grey',-.42,0,1.742,2.267,1.333,1.476)
 B('glaze',-.344,0,1.813,2.393,1.348,1.114,1)
 B('ink',-.34,0,1.993,2.431,1.362,.051)
 for c in [-1.527,.831]:
  for d in [-.64,.64]:B('ivory',c,d,1.86,.109,.143,1.609)
 B('ivory',-.32,0,2.948,2.537,1.437,.311,1)
 for j in range(6):
  a=pi*j/12;b=pi*(j+1)/12
  for sign in [-1,1]:
   def q(k,y):return P(-.32+sign*(1.012+.256*sin(k)),y,2.715+.389*cos(k))
   quad('ivory',q(a,-.721),q(a,.721),q(b,.721),q(b,-.721),l=0)
   for d in [-.72,.72]:face('ivory',[q(a,d),q(b,d),P(-.32+sign*1.012,d,2.715)],l=0)
 B('frame',-.328,-.673,1.227,2.171,.193,.08)
 for s in (-1,1):
  for a in (-1.413,.437):B('ink',a,s*.758,.702,.083,.081,.993)
  B('ink',-.485,s*.758,1.162,1.919,.083,.091)
  B('orange',-.485,s*.758,1.162,.655,.093,.11)
def edging(P,D,h,entrance):
 if entrance:
  for s in (-1,1):
   for a in np.arange(-D*.5+h*.5+.026,D*.5-h*.5-.274,.304):
    b=h*.5*s
    quad('ink' if round((a+D*.5-h*.5-.026)/.304)%2==0 else 'orange',P(a,b,.189),P(a+.305,b,.189),P(a+.187,b,-.011),P(a-.122,b,-.011),l=0)
  # Red/white high visibility block on the entry nose.
  cyl('orange',*P(-D*.5+.926,0,.175),.804,.484,12,l=0)
  for n in range(12):
   for i in range(3):
    def q(k,j):return P(-D*.5+.926+.496*cos(k*pi/6),.496*sin(k*pi/6),.357+j*.169)
    quad('red' if (n+i)%2 else 'ivory',q(n,i),q(n+1,i),q(n+1,i+1),q(n,i+1),l=0)
 else:
  z=P(-D*.5+.699,0,.175)
  cyl('red',*z,.662,.185,8,.031,0)
  cyl('white',*add(z,(0,0,.296)),.122,.122,8,.091,0)

