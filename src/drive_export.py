"""Two MSFS Standard animations. One rigid skinned mesh per viaduct and three joints per car."""
from drive_plan import Route,GROUPS,AXLES
from meshio_ctu import export
import numpy as np,uuid
from xml.etree import ElementTree as ET
def name(group):return 'CTU_Road_'+group[:2]
def definition(xml,group):
 ET.SubElement(xml,'Animation',name=name(group),guid=str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/road/'+group)),type='Standard',typeParam='AutoPlay')
def tagged(d,pt):
 j,ax=map(int,pt.split(' ')[1].split('_'))
 return np.concatenate([d,np.full((*d.shape[:-1],1),3*j+ax,dtype='f')],axis=2)
def far(group):
 x,y,z=(149,1431,5.72) if group==GROUPS[0]else (269,370,7.83)
 q=np.asarray([[[x,y,z,0,0],[x+.21,y,z,1,0],[x+.21,y+.21,z,1,1],[x,y+.21,z,0,1]]],dtype='f')
 return [('slab',q)]
def dynamic(group,stem,path,parts,center):
 cx,cy=center
 r=Route(GROUPS.index(group)+1)
 def rig(gl,acc,draw):
  n=r.count
  gl['scenes'][0]['nodes']=[0,1]
  gl['nodes']=[dict(name=stem,mesh=0,skin=0),dict(name=name(group)+'_Root',children=list(range(2,3*n+2,3)))]
  gl['meshes']=[dict(name=name(group)+'_Flow',primitives=[])]
  ib=np.repeat(np.eye(4,dtype='f')[None],3*n,axis=0)
  act=dict(name=name(group),channels=[],samplers=[])
  def channel(node,kind,typ,values,times):
   act['channels'].append(dict(sampler=len(act['samplers']),target=dict(node=node,path=kind)))
   act['samplers'].append(dict(input=times,output=acc(np.array(values,'f'),typ,None),interpolation='LINEAR'))
  for j in range(n):
   a=3*j+2
   t,p=r.keys(j)
   tr=np.c_[p[:,0]-cx,p[:,2],cy-p[:,1]]
   u,v=p[:,3]/2,p[:,4]/2
   C,S=np.cos(2*u[0]),np.sin(2*u[0])
   R=np.array([[C,0,S],[0,1,0],[-S,0,C]])
   quat=np.c_[-np.sin(u)*np.sin(v),np.sin(u)*np.cos(v),-np.cos(u)*np.sin(v),np.cos(u)*np.cos(v)]
   gl['nodes'].append(dict(name='Car_%02d'%j,children=[a+1,a+2],translation=tr[0].tolist(),rotation=[0,float(np.sin(u[0])),0,float(np.cos(u[0]))]))
   times=acc(t.astype('f'),'SCALAR',None)
   channel(a,'translation','VEC3',tr,times)
   channel(a,'rotation','VEC4',quat,times)
   ib[3*j:3*j+3,:3,:3]=R
   ib[3*j:3*j+3,3,:3]=-(R.T@tr[0])
   wt,spin=r.keys(j,True)
   wt=acc(wt.astype('f'),'SCALAR',None)
   half=spin[:,-1]*.5;zero=np.zeros(len(half))
   spin=acc(np.c_[zero,zero,-np.sin(half),np.cos(half)].astype('f'),'VEC4',None)
   for k,x in enumerate(AXLES,1):
    gl['nodes'].append(dict(name='Axle_%02d_%d'%(j,k),translation=[x,.342,0]))
    ib[3*j+k,3,:3]-=[x,.342,0]
    act['channels'].append(dict(sampler=len(act['samplers']),target=dict(node=a+k,path='rotation')))
    act['samplers'].append(dict(input=wt,output=spin,interpolation='LINEAR'))
  gl['skins']=[dict(name=stem+'_RoadRig',inverseBindMatrices=acc(ib.reshape(-1,16),'MAT4',None),skeleton=1,joints=list(range(2,n*3+2)))]
  gl['animations']=[act]
  used=set()
  def weights(v,ids):
   used.update(np.unique(ids).astype(int).tolist())
   joints=np.zeros((len(v),4),'H');joints[:,0]=ids
   weight=np.zeros((len(v),4),'f');weight[:,0]=1
   return joints,weight
  draw(0,parts,weights)
  assert used==set(range(3*n))
 return export(stem,path,parts,center,0,build=rig)
if __name__=='__main__':
 import pickle,json
 from pathlib import Path
 src=pickle.load(open('work/traffic.pkl','rb'))
 out={}
 for g,center in zip(GROUPS,[[66,1415],[152,378]]):
  p=Path("work/drivepilot/MSFS/PackageSources/modelLib")/('CTU_'+g.replace('-','_'))
  p.mkdir(exist_ok=True,parents=True)
  stem=p.name+'_LOD0'
  nv,nt,nm=dynamic(g,stem,p,[(m,tagged(d,tag))for (gg,tag,m,l,n),d in src.items()if g==gg],center)
  out[g]=dict(center=center,lods=[dict(triangles=nt)])
  print(g,nv,nt,nm)
 p=Path('work/drivepilot')
 (p/'data').mkdir(exist_ok=True)
 (p/'work').mkdir(exist_ok=True)
 (p/'MSFS').mkdir(exist_ok=True)
 (p/'data/export.json').write_text(json.dumps(out))
