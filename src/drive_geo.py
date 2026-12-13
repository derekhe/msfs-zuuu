"""Full-width transition slabs, lane paint and live car rigs on the two departure decks."""
from core import *
from drive_plan import GROUPS,AXLES,Route,routes,interpolate,smooth
from curbtaxis import sedan
def deck(t):
 asset('T%d-Road'%t)
 for branch,(points,width) in enumerate(routes()[t]):
  layer(['Arrival viaduct','Return viaduct','T1 to T2 high link','Inner lane egress'][branch],1)
  way=np.r_[0,np.cumsum(np.linalg.norm(np.diff(points,axis=0),axis=1))]
  L=way[-1];n=ceil(L/1.689)
  # Extend inner and outer boundaries separately into the wide mouths of the departure deck.
  def at(d,offset=0,h=0):
   a,q,b=interpolate(way,points,np.clip([d-.42,d,d+.42],0,L))
   r=atan2(b[1]-a[1],b[0]-a[0])
   return pos(q,r,0,offset,h)
  def width_at(d):
   outer=width/2
   if t==1:return -outer,outer
   v=(L-d if branch==0 else d)
   if branch==2:
    return (-outer+2.79*(1-smooth(d/76.))-.28*(1-smooth((L-d)/78.)),outer-2.79*(1-smooth(d/76.))-2.83*(1-smooth((L-d)/78.)))
   if branch==3:
    return -outer-1.08*(1-smooth(v/31)),outer-1.66*(1-smooth(v/31))
   if branch==0:
    return (-outer+4.63*(1-smooth(v/156.)),outer+10.304*(1-smooth(v/105.)))
   return -outer-4.08*(1-smooth(v/34.)),outer+1.32*(1-smooth(v/38.))
  def ring(d):
   u,v=width_at(d)
   # Curb face, safety rail, drip edge and the underside of the post-tensioned box.
   path=[(u+.26,.012),(v-.26,.012),(v-.26,.694),(v,.694),(v,-.364),(v-1.21,-.582),(v-2.31,-1.189),
         (u+2.31,-1.189),(u+1.21,-.582),(u,-.364),(u,.694),(u+.26,.694)]
   return [at(d,o,z)for o,z in path]
  prev=None
  for i,d in enumerate(np.linspace(0,L,n+1)):
   rr=ring(d)
   if prev:
    for j in range(len(rr)):
     k=(j+1)%len(rr)
     m='asphalt' if j==0 else 'white' if j in (1,2,3,9,10,11) else 'slab'
     quad(m,prev[j],rr[j],rr[k],prev[k],l=2 if j in (0,3,9)else 1)
    for j in (2,11):
     a=add(prev[j],(0,0,.227));b=add(rr[j],(0,0,.227))
     beam('steel',a,b,.102,.102,0)
     if i%2==0:
      beam('brushed',rr[j],b,.063,.063,0)
      beam('led' if i%6==0 else 'ivory',add(b,(0,0,-.145)),add(b,(0,0,-.18)),.079,.102,0)
   prev=rr
  # Paint follows edge fall-off and curvature, without screen-space swooping on bends.
  for i in range(n):
   p=L*i/n;q=L*(i+1)/n
   for k in [0,1]:
    off=.597 if k==0 else -.597
    strip('paint',at(p,width_at(p)[k]+off,.024),at(q,width_at(q)[k]+off,.024),.134,0)
  lanes=(3 if t==1 else [4,4,3,3][branch])
  for i in range(1,lanes):
   def div(d):return at(d,sum(x*y for x,y in zip(width_at(d),(1-i/lanes,i/lanes))),.026)
   for k in np.arange(1.26,L-2.6,7.05):strip('paint',div(k),div(k+2.603),.145,0)
  for j,d in enumerate(np.arange(12.8,L-5.1,26.7)):
   a=at(d)
   if a[2]<2.18:continue
   # Keep existing levels and independently modelled street-level crossing corridors clear.
   if t==2 and branch==2 and d<28:continue
   cyl('slab',a[0],a[1],-.47,a[2]-1.22,.762,14,l=1)
   cyl('slab',a[0],a[1],a[2]-2.34,1.099,.77,14,1.492,l=1)
   edge=min(3.16,(width_at(d)[1]-width_at(d)[0])*.233)
   beam('slab',at(d,-edge,-1.316),at(d,edge,-1.316),1.863,.606,1)
   for k in (-1,1):
    beam('steel',at(d,edge*.714*k,-1.175),at(d,edge*.714*k,-.954),.743,.764,0)
   if t==2 and branch==0 and L-d<24:continue
   side=1 if branch in (0,1)else -1
   posn=width_at(d)[(side+1)//2]-.134*side
   q=at(d,posn,.159)
   cyl('brushed',*q,7.12,.098,8,.067,l=0)
   beam('alum',at(d,posn,6.958),at(d,posn-1.336*side,7.82),.091,l=0)
   beam('halo',at(d,posn-1.202*side,7.841),at(d,posn-2.386*side,7.84),.268,.129,0)
def traffic():
 stats={}
 for t,tag in enumerate(GROUPS,1):
  asset(tag,0)
  path=Route(t)
  for j,car in enumerate(path.cars):
   def axle(k):
    code=1 if k<0 else 2 if k>0 else 0
    layer('Drive %02d_%d'%(j,code),0)
   axle(0)
   x,y,z,yaw,tilt,_=path.keys(j)[1][0]
   # Body and both axle meshes use this measured rest transform. Blender bakes it out
   # when assigning parent-local Euler keys, and glTF stores its inverse in the skin.
   sedan((x,y,z),yaw,car['taxi'],car['suv'],'taxi' if car['taxi']else car['paint'],axle,j+(13 if t==2 else 0))
  stats[tag]=path.info()
 Path('data/traffic.json').write_text(json.dumps(stats,indent=1))
if __name__=='__main__':
 deck(1);deck(2);traffic()
 dump('work/traffic.pkl')
