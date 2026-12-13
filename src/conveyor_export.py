"""Native Standard Animation for luggage. One rigidly skinned mesh per moving carousel.
No SimConnect, DLL, global behaviours or external program is needed by the scenery.
"""
from casepath import mechanisms
from meshio_ctu import export
from math import cos,sin,dist
import uuid,numpy as np
from xml.etree import ElementTree as ET
from peoplemover import motions
MOTION={**dict(mechanisms()),**dict(motions())}
def name(group):return 'CTU_Travelator_'+group[-2:] if group.startswith('T1-Walk-') else ('CTU_Drive_' if '-Slats' in group else 'CTU_Reclaim_')+group[-2:]
def definition(xml,group):
 ET.SubElement(xml,'Animation',name=name(group),guid=str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/claim/'+group)),type='Standard',typeParam='AutoPlay')
def dynamic(group,stem,path,parts,center):
 frames,defs=MOTION[group]
 cx,cy=center
 def rig(gl,acc,draw):
  n=len(defs)
  gl['scenes'][0]['nodes']=[0,1]
  gl['nodes']=[dict(name=stem,mesh=0,skin=0),dict(name=name(group)+'_Root',children=list(range(2,n+2)))]
  gl['meshes']=[dict(name=name(group)+'_Cases',primitives=[])]
  locs=np.array([[key[0][1]-cx,.751,cy-key[0][2]]for tag,key in defs],'f')
  ib=np.repeat(np.eye(4,dtype='f')[None],n,axis=0)
  ib[:,3,:3]=-locs
  gl['skins']=[dict(name=stem+'_Armature',inverseBindMatrices=acc(ib.reshape(-1,16),'MAT4',None),skeleton=1,joints=list(range(2,n+2)))]
  act=dict(name=name(group),channels=[],samplers=[])
  for j,(tag,keys) in enumerate(defs):
   gl['nodes'].append(dict(name=('Drive' if '-Slats' in group else 'Belt')+tag.split(' ')[-1].replace('-','_'),translation=locs[j].tolist()))
   times=np.array([t*frames/24 for t,*_ in keys],'f')
   assert np.min(np.diff(times))>0
   times=acc(times,'SCALAR',None)
   for kind,typ,values in [('translation','VEC3',[(x-cx,.751,cy-y)for t,x,y,a in keys]),
                           ('rotation','VEC4',[(0,sin(a*.5),0,cos(a*.5))for t,x,y,a in keys])]:
    act['channels'].append(dict(sampler=len(act['samplers']),target=dict(node=j+2,path=kind)))
    act['samplers'].append(dict(input=times,output=acc(np.array(values,'f'),typ,None),interpolation='LINEAR'))
  gl['animations']=[act]
  used=set()
  strips='-Slats' in group
  if strips:
   from casepath import joints,Track,ALL
   number,x,y,side=next(r for r in ALL if r[0]==int(group[-2:]))
   ids0=np.repeat(np.arange(n),[len(q)*8 for _,_,q in joints(number,x,y,Track(side))])
   assert all(arr.shape[1]==4 for mat,arr in parts)
   assert len(ids0)==sum(len(d)*4 for _,d in parts)
   # Both colours are vertex-coloured in a single quad batch ordered by segment.
   pos0=np.concatenate([d[:,:,:3].reshape(-1,3)for _,d in parts])
   pos0=pos0[:,[0,2,1]]*[1,1,-1]-[cx,0,-cy]
  def weights(v):
   # Every vertex is rigid to the nearest bag centre at frame 0. No shear.
   if group.startswith('T1-Walk-'):
    ids=np.zeros(len(v),dtype='i')
   elif strips:
    assert v.shape==pos0.shape and np.max(np.abs(pos0-v))<.0001
    ids=ids0
   else:
    lengths=np.sum((v[:,None,:]-locs[None,:,:])**2,axis=2)
    assert lengths.min(axis=1).max()<.74**2
    ids=np.argmin(lengths,axis=1)
   used.update(np.unique(ids))
   joints=np.zeros((len(v),4),'H');joints[:,0]=ids
   weight=np.zeros((len(v),4),'f');weight[:,0]=1
   return joints,weight
  draw(0,parts,weights)
  assert len(used)==n
 # A single colour material is sufficient at luggage scale. No cropped textures.
 return export(stem,path,parts,center,3,build=rig)

