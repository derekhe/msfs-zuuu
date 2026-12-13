"""Import the actual MSFS jetway hierarchy and instance it at each contact stand.
The door preview is a geometric test pose. It uses the same constraints as the SimObject,
not a claim about particular aircraft or sim runtime behavior.
"""
import bpy,json,math
from mathutils import Quaternion,Vector
from pathlib import Path
from math import *
Z=(0,0,1);Y=(0,1,0)
def turn(a):return (a+pi)%tau-pi
def drive(objects,b,heading,spec,fraction):
 # Solve in metres at the head pivot, then counter-rotate the cab & wheels.
 c=Vector((*b['pivot'],0));F=spec['height'];D=spec['pivot'];s=spec['contact']
 rest=radians(90-b['axis'])
 door=Vector(b['door'])
 to_fuselage=radians(-heading)
 axis=Vector((cos(to_fuselage),sin(to_fuselage),0))
 d=door-axis*s-c;d.z-=F
 bearing=atan2(d.y,d.x)
 pitch=atan2(d.z,hypot(d.x,d.y))
 k=fraction
 yaw=turn(bearing-rest)*k
 cab=turn(to_fuselage-bearing)*k
 q=Quaternion(Z,yaw)@Quaternion(Y,-pitch*k)
 def rot(key,value):
  obj=objects[key];obj.rotation_mode='QUATERNION';obj.rotation_quaternion=value
 def shift(key,x):objects[key].location.x=x
 rot('SOL',Quaternion(Z,rest))
 objects['SOL'].location=c
 rot('Rotation_Base',q)
 rot('Rotation_End',Quaternion(Y,pitch*k)@Quaternion(Z,cab))
 growth=(d.length-D-sum(spec['rest']))*k
 capacity=sum(t[1]-r for t,r in zip(spec['travel'],spec['rest']))
 for i,(t,r) in enumerate(zip(spec['travel'],spec['rest'])):
  x=r+growth*(t[1]-r)/capacity
  assert t[0]<=x<=t[1],(b['id'],i,x)
  shift('RampSlide%d'%(i+1),x)
 wheel_h=F+(sum(spec['rest'])+growth+spec['wheelx'])*sin(pitch*k)
 rot('IK_Wheels_Ctrl_01',Quaternion(Y,pi*.5+pitch*k))
 shift('IK_Wheels_Ctrl_02',wheel_h-spec['fix'])
 # Track the tangent of the truck path, accounting for the mast slew and pitch.
 span=d.length-D-sum(spec['rest'])
 L0=sum(spec['rest'])+spec['wheelx']
 def step(t):
  r=L0+span*t
  return (span*cos(pitch*t)-r*pitch*sin(pitch*t), r*cos(pitch*t)*turn(bearing-rest))
 dr,dl=step(k)
 steering=atan2(dl,dr) if dr>.0001 else 0
 rot('WheelSteer',Quaternion(Z,steering*min(1,k*28,(1-k)*28)))
 travel=k*sum(hypot(*step(k*(j+.5)/12)) for j in range(12))/12
 rot('WheelRoll',Quaternion(Y,travel/spec['tyre']))
 return d.length,degrees(pitch),wheel_h
def load_bridges(root,S,args,col):
 spec=json.loads((root/'data/jetway.json').read_bytes())
 plan=json.loads((root/'data/airfield.json').read_bytes())
 bridges=plan['bridges'];stands={s['number']:s for s in plan['stands']}
 src=root/'MSFS/PackageSources/SimObjects/Landmarks'/spec['title']/'model'/'Bridge_LOD00.gltf'
 before=set(S.objects);prev=set(bpy.data.collections)
 bpy.ops.import_scene.gltf(filepath=str(src),import_pack_images=False,merge_vertices=False,guess_original_bind_pose=False)
 allset=set(S.objects)-before
 master={o.name:o for o in allset if o.name in spec['nodes'] or o.name=='Rotation_EndMesh'}
 assert 'SOL' in master and 'Gaiter' in master
 for o in master.values():
  if o.animation_data:
   o.animation_data.action=None;o.animation_data.use_nla=False
  if o.type=='ARMATURE':
   # Preserve GLTF's local rest matrices below the cab. Resetting pose basis loses the mesh bind offset.
   o.show_in_front=False;o.hide_render=False
   o.data.show_bone_custom_shapes=False
  if o.type=='EMPTY':o.empty_display_size=.131
  for a in list(o.users_collection):a.objects.unlink(o)
 for action in bpy.data.actions:
  if action.name.startswith('CTU_Bridge_'):action.use_fake_user=True
 for c in set(bpy.data.collections)-prev:
  if not len(c.objects) and not len(c.children):bpy.data.collections.remove(c)
 container=col('03  |  Jetways  ·  廊桥')
 records={}
 for b in bridges:
  n=b['id'];C=col('PBB %03d'%n,container)
  if n==bridges[0]['id']:objs=master
  else:
   objs={key:o.copy() for key,o in master.items()}
   for k,o in master.items():
    if o.parent:
     parent=next(key for key,v in master.items() if o.parent==v)
     objs[k].parent=objs[parent]
    for mod in objs[k].modifiers:
     if mod.type=='ARMATURE':mod.object=objs['Rotation_End']
  for k,o in objs.items():
   C.objects.link(o)
   o.name=f'{n} • '+k;o['SimObject']=spec['title'];o['MSFS_Node']=k;o['Parking']=n
  records[n]=objs
 test='bridgecheck' in args
 mode=1 if 'dock' in args else 0
 if test and 'aircraft' not in args:
  from aircraft_fit import ref_bridge
  # Additional class C checks at the marked NLG position in every eligible bay,
  # including the larger parking spots. Restore the per-stand test pose below.
  series={}
  for frac in (.25,.75,1.):
   frame={}
   for b0 in bridges:
    ref=ref_bridge(plan,b0);n=ref['id'];rec=records[n]
    L,pitch,truck=drive(rec,ref,stands[n]['heading'],spec,frac)
    assert -12<pitch<10 and .32<truck-spec['fix']<5.72
    frame[n]=dict(angle_deg=round(pitch,4),mast_to_cab_m=round(L,4),sill=list(ref['door']))
   bpy.context.view_layer.update()
   for n,item in frame.items():
    rec=records[n]
    actual=rec['Contact'].matrix_world.translation
    tyre=rec['IK_Wheels_Ctrl_03'].matrix_world.translation.z
    res=(actual-Vector(item['sill'])).length if frac==1 else None
    assert abs(tyre)<.001 and (res is None or res<.002),(n,tyre,res)
    item.update(wheel_z=tyre,error_m=res)
   series[str(round(100*frac))]=frame
  (root/'data/pbb-class-c.json').write_text(json.dumps(series,indent=1))
  print('Additional Class C contact positions',len(frame),'x',len(series))
 for k in ([1,.5,0] if test and not mode else [0,.5,1] if test else [mode]):
  results={}
  for b in bridges:
   n=b['id']
   if n==109 and 'aircraft' in args:
    from aircraft_fit import ref_bridge
    b=ref_bridge(plan,b)
   L,pitch,W=drive(records[n],b,stands[n]['heading'],spec,k)
   assert -12<pitch<10 and .32<W-spec['fix']<5.72
   results[n]=dict(mast_to_cab=L,pitch=pitch,wheel_h=W)
  bpy.context.view_layer.update()
  if test:
   for b in bridges:
    n=b['id'];O=records[n]
    hood=O['Gaiter'].evaluated_get(bpy.context.evaluated_depsgraph_get())
    xs=[v[0] for v in hood.bound_box]
    assert 2.23<min(xs)<2.46 and 3.08<max(xs)<3.24,(n,min(xs),max(xs))
    tyre=O['IK_Wheels_Ctrl_03'].matrix_world.translation.z
    door=O['Contact'].matrix_world.translation
    E=(door-Vector(b['door'])).length if k==1 else (door.xy-Vector(b['idle'])).length if k==0 else None
    results[n].update(error_m=E,wheel_ground_z=tyre)
    assert abs(tyre)<.001 and (E is None or E<.002),(k,n,tyre,door,E)
   (root/f'data/pbb-{int(k*100)}.json').write_text(json.dumps(results,indent=1))
   print('PBB sample',k,'max sill residual',max(v['error_m'] or 0 for v in results.values()),'ground',max(abs(v['wheel_ground_z']) for v in results.values()))
 print('PBB',len(records),'animated hierarchies,',len(master),'objects each')
 return records
