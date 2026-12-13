"""Curved wheel-driven vehicle loops for the editable Blender scenes."""
import numpy as np,bpy
from mathutils import Matrix,Vector
from drive_plan import Route,GROUPS,AXLES
def fcurves(o,curves):
 action=bpy.data.actions.new(o.name+' • Drive')
 o.animation_data_create()
 a=o.animation_data;a.action=action;a.use_nla=False
 slot=action.slots.new('OBJECT',o.name);a.action_slot=slot
 bag=action.layers.new('Drive').strips.new(type='KEYFRAME').channelbag(slot,ensure=True)
 for path,i,t,x in curves:
  fc=bag.fcurves.new(path,index=i);pts=fc.keyframe_points;pts.add(len(t))
  pts.foreach_set('co',np.column_stack([1+t*24,x]).astype('f').ravel())
  for pt in pts:pt.interpolation='LINEAR'
  fc.modifiers.new('CYCLES');fc.update()
def animate(scene):
 count=0
 for t,group in enumerate(GROUPS,1):
  r=Route(t)
  for j in range(r.count):
   parts=[scene.objects.get(group+' · Drive %02d_%d'%(j,b))for b in range(3)]
   if not parts[0]:continue
   o=parts[0]
   time,q=r.keys(j);turn,v=r.keys(j,True)
   mat=Matrix.Rotation(-float(q[0,3]),4,'Z') @ Matrix.Translation(-Vector(q[0,:3]))
   o.data.transform(mat @ Matrix.Translation(o.location))
   o.rotation_mode='XYZ'
   fcurves(o,[('location',i,time,q[:,i])for i in range(3)]+[('rotation_euler',2,time,q[:,3]),('rotation_euler',1,time,q[:,4])])
   for wheel,x in zip(parts[1:],AXLES):
    v0=Vector((x,0,.342))
    wheel.data.transform(Matrix.Translation(-v0) @ mat @ Matrix.Translation(wheel.location))
    wheel.parent=o;wheel.location=v0;wheel.rotation_mode='XYZ'
    # Axis rotation is unwrapped in Blender, so the body path keys suffice here.
    fcurves(wheel,[('rotation_euler',1,time,q[:,-1])])
   count+=1
 scene.frame_set(1)
 print('Departures • Animated cars',count)
 return count

def check_import(scene,output):
 import json
 from math import sin,cos
 stats={}
 old=scene.frame_current
 for t,group in enumerate(GROUPS,1):
  ob=next(o for o in scene.objects if o.type=='MESH' and o.get('Source asset')==group)
  r=Route(t)
  ids=np.array([v.groups[0].group for v in ob.data.vertices])
  groups={v.name:v.index for v in ob.vertex_groups}
  keys=[r.keys(i) for i in range(r.count)]
  max_delta=0.;n=0;spun=0;first={}
  for f in [0,2,round(.184*r.frames),round(.409*r.frames),round(.827*r.frames),r.frames]:
   scene.frame_set(f)
   q=ob.evaluated_get(bpy.context.evaluated_depsgraph_get())
   v=np.empty(len(q.data.vertices)*3,'f');q.data.vertices.foreach_get('co',v)
   m=np.asarray(q.matrix_world)
   v=v.reshape(-1,3)@m[:3,:3].T+m[:3,3]
   for j,(time,poses) in enumerate(keys):
    x,y,z,yaw,pitch,roll=[np.interp(f/24,time,col) for col in poses.T]
    if z<-.01: continue
    for k,u in enumerate(AXLES,1):
     name='Axle_%02d_%d'%(j,k)
     pts=v[ids==groups[name]]
     p=(pts.min(0)+pts.max(0))*.5
     dx=u*cos(pitch)+.342*sin(pitch)
     target=[x+dx*cos(yaw),y+dx*sin(yaw),z-u*sin(pitch)+.342*cos(pitch)]
     err=float(np.linalg.norm(p-target))
     assert err<.028,(group,f,name,err,p,target)
     max_delta=max(max_delta,err)
     n+=1
     if f==0:first[name]=pts-p
     if f==2 and name in first:
      assert np.linalg.norm((pts-p)-first[name],axis=1).max()>.084,name
      spun+=1
  assert spun==r.count*2,(spun,r.count)
  stats[group]=dict(vehicles=r.count,turning_axles=spun,positions=n,max_centre_error_m=round(max_delta,6),frames=r.frames)
 scene.frame_set(old)
 print('Arrival road glTF',stats)
 output.write_text(json.dumps(stats,indent=1))
 return stats

