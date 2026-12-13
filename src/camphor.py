"""Stem-attached foliage cards. All species use the same 1024 RGBA cutout map."""
from core import *
def tuft(base,ang,tilt,size,k,roll=.0,l=0):
 # A two-sided spray with the petiole slightly above the bottom of each tile.
 t=.5*(k%2);v=.5-.5*(k//2)
 uv=[(t+.005,v+.008),(t+.495,v+.008),(t+.495,v+.493),(t+.005,v+.493)]
 T=(cos(ang)*sin(tilt),sin(ang)*sin(tilt),cos(tilt))
 U=(sin(ang),-cos(ang),0)
 U=add(mul(U,cos(roll)),mul(cross(T,U),sin(roll)))
 plate('camphor',add(base,mul(T,.431*size)),size,size,U,T,uv,l)
def tree(o,s=1.,l=0,indoor=False):
 r=random.Random(int(o[1]*173+o[0]*31+o[2]*193))
 j=r.uniform(0,tau);z=.56 if indoor else 1.
 s*=z
 def P(t,x,h):return pos(o,t,x*s,0,h*s)
 def stem(a,b,d,e,L=None):tube('bark',a,b,d*s,6,e*s,l=l if L==None else L,caps=False)
 p=P(j,.13,1.58);q=P(j-.59,.252,2.901);tip=P(j+.97,.247,4.891)
 lod=min(1,l+1) if l>=0 else l
 stem(o,p,.174,.126,lod);stem(p,q,.125,.094,lod);stem(q,tip,.092,.037,lod)
 for i in range(12):
  a=i*2.39813+j
  v=(i+.5)/12
  start=mix(p,q,v*2) if v<.5 else mix(q,tip,v*2-1)
  end=P(a,(1-.69*v)*r.uniform(1.42,2.131),3.061+v*2.431+r.uniform(-.321,.175))
  mid=mix(start,end,.582);mid=add(mid,(0,0,-.132*s))
  stem(start,mid,.069,.041,lod);stem(mid,end,.042,.016,l)
  k=1 if i<6 else r.choice([0,0,3])
  tuft(mid,a,1.26-v*.683,s*(2.262+.264*r.random()),k,r.uniform(-.49,.49),lod)
  for u in range(4 if l>=0 else 2):
   direction=a+(u-1.5)*.944+r.uniform(-.21,.21)
   scale=r.uniform(1.176,1.816)*s
   root=end if u%2 else mix(mid,end,.546)
   tuft(root,direction,r.uniform(.114,1.511),scale,r.choice([0,1,1,3,3] if v<.5 else [0,0,3,2]),r.uniform(-1.354,1.246),l)
 for i in range(5):
  a=j+i*1.258
  tuft(tip,a,r.uniform(.613,1.062),s*1.968,(i+2)%4,.657*sin(a),l)
def pot(o,s):
 r=random.Random(round(o[0]*837+o[1]*164))
 h=add(o,(0,0,1.114*s))
 cyl('bark',*add(o,(0,0,.749*s)),.368*s,.063*s,7,.047*s,0)
 for i in range(10):
  a=2.399*i+r.random()*.24
  t=pos(o,a,s*(.337+.186*r.random())*(1-.039*i),0,s*(1.216+.11*i))
  tube('bark',h,t,.021*s,4,.008*s,0,False)
  for j in (-1,1):
   tuft(t,a+.791*j,r.uniform(.342,1.602),s*r.uniform(.54,.924),r.choice([0,1,1,3] if i<7 else [0,2,3]),r.uniform(-.946,.911))
def bush(o,a=0,s=1.,l=0):
 for i in range(7):
  t=i*2.39686+a
  tuft(o,t,.686+.477*sin(t*1.671),s*(.973+.178*cos(t*2.38)),(i+2)%4,.566*cos(t),l)

