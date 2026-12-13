"""Check the delivered viaduct meshes against all wheel positions and passenger cars."""
from drive_plan import Route,AXLES,GROUPS,interpolate
from pathlib import Path
import numpy as np,shapely as sh,json,pickle
from collections import Counter
def check(preview=False,fail=True):
 src=pickle.load(open('work/airport.pkl','rb'))
 if preview:
  src={k:v for k,v in src.items()if k[1]!='Connector ramps'}
  src.update(pickle.load(open('work/traffic.pkl','rb')))
 result={}
 for i,group in enumerate(GROUPS,1):
  p=Route(i)
  x,y,z,yaw,pitch,_=p.poses[2:-2].T
  U=np.array([np.cos(yaw),np.sin(yaw)]).T;V=U[:,::-1]*[-1,1];O=np.array([x,y]).T
  # Width includes mirrors and small allowance for yaw over 1.84m sampling intervals.
  bodies=sh.polygons(np.stack([O+U*u+V*v for u,v in ((-3.27,-1.18),(3.27,-1.18),(3.27,1.18),(-3.27,1.18))],axis=1))
  tree=sh.STRtree(bodies)
  wheels=np.concatenate([O+U*u+V*v for u in AXLES for v in (-.82,.82)])
  wz=np.concatenate([z-np.sin(pitch)*u-.011 for u in AXLES for v in (-.82,.82)])
  idx=sh.STRtree(sh.points(wheels));delta=np.full(len(wheels),1.e3)
  findings=Counter();locations=[]
  for (a,b,m,cut,n),data in src.items():
   if cut<0 or a.endswith('-Traffic') or m=='walkdeck' or not (a.startswith(('T1-','T2-','Airport-Hotel','Gallery','SCAL-','Car-','Landside-'))):continue
   v=data[:,:,:3]
   low=v.min((0,1));hi=v.max((0,1))
   if low[2]>z.max()+2.3 or hi[2]<-.01 or low[0]>x.max()+3.5 or hi[0]<x.min()-3.5 or low[1]>y.max()+3.5 or hi[1]<y.min()-3.5:continue
   B=v.min(1);E=v.max(1)
   F=(B[:,0]<x.max()+4)&(E[:,0]>x.min()-4)&(B[:,1]<y.max()+4)&(E[:,1]>y.min()-4)&(B[:,2]<z.max()+2.1)&(E[:,2]>-.02)
   if not F.any():continue
   v=v[F];B=B[F];E=E[F]
   # Use the same two triangles as meshio_ctu for non-coplanar road quads.
   if a==group[:2]+'-Road' and m=='asphalt' and n==4:
    v=np.concatenate([v[:,[0,1,2]],v[:,[0,2,3]]]);B=v.min(1);E=v.max(1)
   if a==group[:2]+'-Road' and m=='paint' and n==4 and np.max(np.ptp(v[:,:,2],axis=1))<.34:continue
   poly=sh.convex_hull(sh.polygons(v[:,:,:2]))
   if a==group[:2]+'-Road' and m=='asphalt':
    j,k=idx.query(poly,predicate='intersects')
    if len(j):
     for j0 in np.unique(j):
      q=v[j0];norm=np.cross(q[1]-q[0],q[-1]-q[0])
      if abs(norm[2])<1e-8:continue
      f=k[j==j0];d=(wheels[f]-q[0,:2])@norm[:2]/norm[2]
      delta[f]=np.minimum(delta[f],np.abs(q[0,2]-d-wz[f]))
    continue
   j,k=tree.query(poly,predicate='intersects')
   hit=(B[j,2]<z[k]+1.82)&(E[j,2]>z[k]+.228)
   if hit.any():
    findings[(a,b,m)]+=int(hit.sum())
    if len(locations)<10:
     h=k[hit][0];locations.append((b,[round(float(v[h]),2) for v in (x,y,z)],B[j[hit][0]].round(2).tolist()))
  bad=delta>.061
  if findings or bad.sum()>0:print('issues',group,findings.most_common(8),locations[:6],'wheel gaps',int(bad.sum()),wheels[bad][:3],delta[bad][:3])
  times=np.arange(0,p.seconds,.25)
  q=[]
  for j in range(p.count):
   time,keys=p.keys(j);q.append(interpolate(time,keys,times))
  tr=np.array(q)
  dist=np.linalg.norm(np.roll(tr[:,:,:2],-1,axis=0)-tr[:,:,:2],axis=-1)
  live=tr[:,:,2]>-.05
  separation=float(np.min(dist[live & np.roll(live,-1,axis=0)]))
  rec={**p.info(),'travel_checks':len(x),'tire_contacts':len(delta),'off_surface':int(bad.sum()),'max_offset_m':round(float(max(delta)),4),'min_center_gap_m':round(separation,2),'fixed_obstructions':sum(findings.values())}
  print(group,rec,flush=True)
  result[group]=rec
  if fail:assert separation>6 and not findings and not np.any(bad)
 if not preview:Path('data/traffic-test.json').write_text(json.dumps(result,indent=1))
 return result
if __name__=='__main__':
 import sys
 check('--preview'in sys.argv,'--pilot'not in sys.argv)
