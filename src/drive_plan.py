"""Arc-length parameterisation shared by the overpass, Blender and native Standard animations.
Input centre lines are OSM ways 37389888 / 762409876 / 853600010 / 422103182 / 853600012.
Splines correct the transition from the surveyed line to our modelled curb lane.
"""
from math import *
from pathlib import Path
from functools import lru_cache
import numpy as np,json,random
GROUPS=('T1-Traffic','T2-Traffic')
AXLES=(-1.435,1.419)
def smooth(x):
 t=max(0.,min(1.,x));return t*t*(3-2*t)
def wave(nodes):
 a=np.asarray(nodes,dtype=float)
 for _ in range(3):
  b=a[:-1]*.75+a[1:]*.25
  c=a[:-1]*.25+a[1:]*.75
  a=np.vstack([a[0],np.stack([b,c],axis=1).reshape(-1,a.shape[1]),a[-1]])
 return a
@lru_cache(maxsize=1)
def routes():
 features=json.loads(Path('data/ctu.json').read_bytes())['features']
 ways={i:p for i,t,p in features if i in [37389888,762409876,853600010,422103182,853600012]}
 road=ways[37389888]
 # Maintain a planar carriageway at the terminal and on the bend, with eased transitions.
 def z1(x,y):return 6.30*(1-smooth((x-177.)/142.))
 def z2(x,y):return 8.40*(1-smooth((x-303.)/144.))
 def piece(a,h):
  return np.array([(x,y,h(float(x),float(y)))for x,y in wave(a)])
 t1i=piece([p for p in road if p[1]>1624 and p[0]>174]+[(166.,1656.),(156.,1651.),(149.,1643.),(146.,1634.),(146.,1622.)],z1)
 t1o=piece([(146.,1219.),(146.,1213.),(148.,1203.),(156.,1194.),(168.,1188.)]+[p for p in road if p[1]<1202 and p[0]>171],z1)
 t2i=piece([(497.,907.5)]+[p for p in ways[762409876] if p[0]<470 and p[1]>790]+[(272.,715.),(272.,631.)],z2)
 t2o=piece([(281.,117.),(281.1,113.),(283.8,106.4),(288.,100.),(294.,94.)]+[p for p in ways[853600010] if p[0]>314]+[(461.,77.)],z2)
 # The T1 connector and second T2 exit join the inner carriageway, not the transfer lane.
 t12=piece([(135.47,1219.),(135.47,1205.)]+[p for p in ways[422103182] if 763<p[1]<1197]+[(259.,696.),(260.,631.)],lambda x,y:6.3+2.1*smooth((1207-y)/279))
 t2b=piece([(260.,117.),(260.,111.),(263.,101.),(267.,94.),(277.,83.),(292.,74.),(313.,68.),(334.,64.),(375.,61.),(439.,61.),(461.,61.)],z2)
 return {1:((t1i,11.85),(t1o,11.85)),2:((t2i,18.85),(t2o,18.85),(t12,13.94),(t2b,11.6))}
def route(t):
 (a,_),(b,_),*_=routes()[t]
 via=[] if t==1 else [(272.,y,8.4)for y in (574.,336.,205.)]+[(272.+9.*smooth((202.-y)/88.),y,8.4) for y in range(202,117,-5)]
 return np.vstack([a,*via,b])
def interpolate(s,q,x):
 return np.column_stack([np.interp(x,s,a) for a in q.T])
class Route:
 def __init__(self,t):
  self.T=t
  q=route(t)
  ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
  self.length=ds[-1]
  assert min(np.diff(ds))>.01
  # Two wheelbases define pitch and yaw through ramp crests and troughs.
  self.s=s=np.linspace(0,ds[-1],ceil(ds[-1]/1.84)+1)
  p=interpolate(ds,q,s)
  u=interpolate(ds,q,np.clip(s+1.43,0,ds[-1]))-interpolate(ds,q,np.clip(s-1.43,0,ds[-1]))
  yaw=np.unwrap(np.arctan2(u[:,1],u[:,0]))
  pitch=-np.arctan2(u[:,2],np.hypot(u[:,1],u[:,0]))
  k=np.abs(np.gradient(yaw,s))
  limit=np.sqrt(1.62/np.maximum(k,.00001))
  # Slow around the bend and the passenger doors. Forward/backward passes limit acceleration.
  speed=np.minimum(np.where((p[:,1]<1611)&(p[:,1]>1231),5.2,9.45) if t==1 else np.where((p[:,1]<620)&(p[:,1]>129),7.78,11.5),limit)
  speed=np.maximum(speed,2.48)
  for i in range(len(s)-2,-1,-1):speed[i]=min(speed[i],sqrt(speed[i+1]**2+2*(s[i+1]-s[i])*1.32))
  for i in range(1,len(s)):speed[i]=min(speed[i],sqrt(speed[i-1]**2+2*(s[i]-s[i-1])*1.06))
  sec=np.r_[0.,np.cumsum(2*np.diff(s)/(speed[1:]+speed[:-1]))]
  # 24fps integral duration. Offstage, pass beneath ground before wrapping at the remote end.
  self.frames=round((sec[-1]+.32)*24.)
  self.seconds=self.frames/24.
  self.time=sec*(self.seconds-.32)/sec[-1]
  self.count=(13,19)[t-1]
  self.turns=round(self.length/(tau*.349))
  p[:,2]+=.023
  self.poses=np.c_[p,yaw,pitch,s]
  self.speed=speed
  # Deterministic headways with small variation in the gaps.
  rand=random.Random(2465+t)
  self.cars=[dict(id='%02d'%j,phase=(j+.55+rand.uniform(-.23,.23))*self.seconds/self.count,
   taxi=(j in ([0,2,5,8,10,11]if t==1 else [1,4,5,8,10,12,14,17])),suv=j%4==3,
   paint=rand.choice(['silver','dark','car','indigo','car','greyblue','steel']))for j in range(self.count)]
 def keys(self,j,roll=False):
  # Continuous at both ends of the animation. The wrap is entirely below grade.
  phase=self.cars[j]['phase']
  times=self.time
  if roll:times=np.interp(np.linspace(0,self.length,self.turns*4+1),self.s,self.time)
  stops=np.r_[times,self.time[-1]+np.array([.035,.069,.251,.286])]
  local=np.sort((stops-phase)%self.seconds)
  local=local[(local>.0005)&(local<self.seconds-.0005)]
  local=np.r_[0.,local,self.seconds]
  tau0=np.r_[self.time,self.time[-1]+np.array([.035,.069,.251,.286,.32])]
  stage=np.vstack([self.poses,self.poses[[-1,-1,0,0,0]]])
  stage[-5:-1,2]=-6.
  stage[-3:-1,-1]=self.length
  q=(local+phase)%self.seconds
  poses=interpolate(tau0,stage,q)
  # Maintain rotation through the invisible interval (prevents long-way spin).
  a=poses[:,-1]
  a[(q>self.time[-1]+.001)&(q<self.seconds)]=self.length
  a[(local+phase)>=self.seconds]+=self.length
  poses[:,-1]=a*(tau*self.turns/self.length)
  poses[:,3]=np.unwrap(poses[:,3])
  assert np.min(np.diff(local))>.0001
  return local,poses
 def info(self):
  diff=np.diff(np.r_[[a['phase']for a in self.cars],self.seconds+self.cars[0]['phase']])
  return dict(length_m=round(self.length,2),vehicles=self.count,taxis=sum(q['taxi']for q in self.cars),frames=self.frames,seconds=self.seconds,
   wheel_turns=self.turns,headway_s=round(min(diff),2),lane_speed_kmh=[round(v*3.6,1)for v in (min(self.speed),max(self.speed))])
if __name__=='__main__':
 for t in (1,2):
  r=Route(t)
  print(t,r.info())
  print('initial',[(round(x,1),round(y,1))for x,y,*_ in [r.keys(j)[1][0]for j in range(r.count)]])
  for j in range(r.count):
   a,b=r.keys(j,True)
   assert np.max(np.diff(b[:,-1]))<2.5 and np.min(np.diff(b[:,-1]))>-.001

