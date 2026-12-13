"""Blender transform keys and independent import tests for the animated case groups."""
import bpy,math,json
from pathlib import Path
from mathutils import Matrix,Vector
from casepath import motion,mechanisms
from peoplemover import motions as walk_loops
from itertools import chain
def animate(scene):
 count=0;scene.render.fps=24
 for group,(frames,defs) in chain(mechanisms(),walk_loops()):
  for tag,keys in defs:
   ob=scene.objects.get(group+' · '+tag)
   if ob is None:continue
   p0=Vector((keys[0][1],keys[0][2],.751))
   ob.data.transform(Matrix.Translation(ob.location-p0))
   ob.location=p0
   action=bpy.data.actions.new(tag+' • Loop')
   ob.animation_data_create()
   ob.animation_data.action=action
   ob.animation_data.use_nla=False
   action.use_frame_range=True;action.frame_start=0;action.frame_end=8000
   slot=action.slots.new('OBJECT',ob.name)
   ob.animation_data.action_slot=slot
   bag=action.layers.new('Conveyor').strips.new(type='KEYFRAME').channelbag(slot,ensure=True)
   for path,i,idx in [('location',0,1),('location',1,2),('rotation_euler',2,3)]:
    fc=bag.fcurves.new(path,index=i)
    pts=fc.keyframe_points
    pts.add(len(keys))
    pts.foreach_set('co',[a for q in keys for a in (1+frames*q[0],q[idx])])
    for pt in pts:pt.interpolation='LINEAR'
    fc.modifiers.new('CYCLES')
    fc.update()
   if '-Belt' in group:count+=1
 scene.frame_set(1)
 print('Blender independent case tracks',count)
 return count
def loop_import(scene):
 for ob in scene.objects:
  grp=ob.get('Source asset','')
  if not (grp.startswith(('T2-Belt','T2-Slats','T1-Belt','T1-Slats','T1-Walk-','T1-Traffic','T2-Traffic')) and ob.type=='ARMATURE'):continue
  ad=ob.animation_data
  act=ad.action
  ad.use_nla=False
  act.use_frame_range=True;act.frame_start=0;act.frame_end=8000
  bag=act.layers[0].strips[0].channelbag(ad.action_slot)
  for curve in bag.fcurves:
   if not any(m.type=='CYCLES' for m in curve.modifiers):curve.modifiers.new('CYCLES')
def check_import(scene,folder,check_all=True):
 # Sample the deformed positions in Blender after the glTF conversion, not just the curve data.
 import numpy as np
 stats={}
 loop_import(scene)
 start=scene.frame_current
 for group,(frames,defs) in motion():
  meshes=[v for v in scene.objects if v.get('Source asset')==group and v.type=='MESH']
  if not meshes and not check_all:continue
  assert len(meshes)==1,(group,len(meshes))
  ob=meshes[0]
  def verts(frame):
   scene.frame_set(frame)
   dep=bpy.context.evaluated_depsgraph_get()
   q=ob.evaluated_get(dep)
   p=np.empty(len(q.data.vertices)*3,'f')
   q.data.vertices.foreach_get('co',p)
   mat=np.asarray(q.matrix_world)
   return p.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
  initial=verts(0)
  pos=np.array([row[0][1:3] for k,row in defs])
  idx=np.argmin(np.sum((initial[:,None,:2]-pos[None,:,:])**2,axis=2),axis=1)
  assert set(idx.tolist())==set(range(len(pos))),(group,initial[0],pos[0])
  worst=0
  for t in (.144,.347,.75,1.):
   f=round(frames*t);world=verts(f)
   for j,(tag,keys)in enumerate(defs):
    cols=np.array(keys).T
    x,y,r=[np.interp(f/frames,cols[0],col)for col in cols[1:]]
    c=math.cos(r);s=math.sin(r)
    delta=initial[idx==j,:2]-pos[j]
    target=delta@np.array([[c,s],[-s,c]])+[x,y]
    err=np.max(np.linalg.norm((world[idx==j,:2]-target),axis=1))
    worst=max(worst,float(err))
  assert worst<.031,(group,worst)
  stats[group]=dict(cases=len(defs),max_deviation_m=round(worst,5),frames=frames)
  drive=group.replace('Belt','Slats')
  ob=next(v for v in scene.objects if v.type=='MESH' and v.get('Source asset')==drive)
  first=verts(0);middle=verts(6);later=verts(30)
  shift=np.linalg.norm(first-middle,axis=1)
  assert np.min(shift)>.013 and np.max(shift)<.37,(drive,np.min(shift),np.max(shift))
  assert np.max(np.abs(later-middle))<.001,(drive,'repeat mismatch',float(np.max(np.abs(later-middle))))
  # Validate cyclic continuity on segment boundaries without relying on index order.
  end=verts(12)
  err=max(float(np.sqrt(np.min(np.sum((end-pt)**2,axis=1))))for pt in first)
  assert err<.002,(drive,err)
  stats[group].update(plate_edges=len(first)//8,repeat_error_m=round(err,6))
 scene.frame_set(start)
 print('Evaluated bag transports',len(stats),'cases',sum(v['cases']for v in stats.values()),'max offset',max((v['max_deviation_m']for v in stats.values()),default=0))
 Path(folder).write_text(json.dumps(stats,indent=1))
 return stats
