"""Read the actual docking sign glTF, selecting its visible states in Blender."""
import bpy,math,json,os
from pathlib import Path
from mathutils import Vector
def select(q,d):
 op=q[0]
 if op=='mode':return d['STATUS']==q[1]
 if op=='stop':return d['STATUS'] in (3,5,6)
 if op=='ok':return d['STATUS']==4
 if d['STATUS'] not in (1,2):return False
 if op=='centre':return d['OFFSET']==0
 if op=='arrow':return d['OFFSET']==q[1]
 if op=='bar':return d['BARS']>=q[1]
 if op=='range':return True
 digits=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
 if op=='digit':return q[2] in digits[d['DECIMETRES']//(100,10,1)[q[1]]%10]
 raise ValueError(q)
def install(scene,root,args):
 base=(root/'work/guide-pilot' if 'gpilot' in args else root/'MSFS/PackageSources')/'SimObjects/Landmarks/CTU_ZUUU_Docking'
 if not base.is_dir():return
 stats=root/('work/guide-pilot' if 'gpilot' in args else 'data')
 plan=json.loads((stats/'guide-plan.json').read_bytes())
 conditions=json.loads((stats/'guide-conditions.json').read_bytes())
 animated='guidefilm' in args or 'save' in args
 active=109 if 'guide109' in args or animated else -1
 replay=json.loads((root/'work/guidance/approach109.json').read_bytes()) if animated else []
 pool={}
 boards=0
 trace=json.loads((root/'work/guidance/109.json').read_bytes())
 collection=bpy.data.collections.new('15  |  Stand guidance • 机位引导')
 scene.collection.children.link(collection)
 for key,t in plan.items():
  n=t['id']
  if 'guide109' in args and active!=n:continue
  stem='CTU_ZUUU_Guide_'+str(n)
  path=base/('model.'+key)/(stem+'_LOD0.gltf')
  if active!=n:
   # Only the permanently visible housing is needed in the non-active Blender preview.
   # Reuse original mesh and accessors, including this stand's digits and its own LOD0 file.
   g=json.loads(path.read_bytes())
   assert g['nodes'][1]['name']=='Housing' and g['nodes'][1]['mesh']==0
   g['nodes']=g['nodes'][:2];g['nodes'][0]['children']=[1];g['meshes']=g['meshes'][:1]
   alt=root/'work/guidance'/('board'+key+'.gltf')
   for b in g['buffers']:b['uri']=Path(os.path.relpath(path.parent/b['uri'],alt.parent)).as_posix()
   alt.write_text(json.dumps(g,separators=(',',':')))
   path=alt
  before=set(scene.objects);oldcols=set(bpy.data.collections)
  bpy.ops.import_scene.gltf(filepath=str(path),import_pack_images=False,merge_vertices=False,disable_bone_shape=True)
  created=set(scene.objects)-before
  for o in created:
   o['Stand']=n
   if not o.parent:
    o.location=Vector((*t['xy'],0));o.rotation_mode='XYZ';o.rotation_euler[2]=-math.radians(t['heading'])
   if o.type=='MESH':
    label=o.name.split('.')[0]
    if label in conditions:
     if active!=n:
      bpy.data.objects.remove(o,do_unlink=True)
      continue
     d=trace[args[args.index('gstate')+1] if 'gstate' in args else 'slow']
     o.hide_render=o.hide_viewport=not select(conditions[label],d)
     o['LED']=label
     if animated:
      prev=None
      for state in replay+[dict(frame=len(replay)+1,STATUS=0)]:
       v=not select(conditions[label],state)
       if prev==v:continue
       prev=v
       o.hide_render=o.hide_viewport=v
       o.keyframe_insert('hide_render',frame=state['frame'])
       o.keyframe_insert('hide_viewport',frame=state['frame'])
    elif label=='Housing':
     boards+=1
    for slot in o.material_slots:
     if slot.material:
      slug=slot.material.name.split('.')[0]
      if slug not in pool:pool[slug]=slot.material
      else:slot.material=pool[slug]
    o.name=stem+' '+label
   for c in list(o.users_collection):c.objects.unlink(o)
   collection.objects.link(o)
  for c in set(bpy.data.collections)-oldcols:
   if not c.objects and not c.children:bpy.data.collections.remove(c)
 assert boards==(1 if 'guide109' in args else len(plan)),boards
 if animated:
  camera=make_camera(scene,plan['109'],replay)
  scene.frame_set(1)
 print('Docking boards',boards,'active',active)
def make_camera(scene,t,samples):
 data=bpy.data.cameras.new('109 • Guidance replay')
 cam=bpy.data.objects.new('266 • 109 机位进位演示 | 1–384',data)
 bpy.data.collections['00  |  Cameras & lighting'].objects.link(cam)
 data.lens=72;data.clip_end=7500
 cam.rotation_mode='QUATERNION'
 x,y=t['ref']
 bx,by=t['xy']
 for s in samples:
  k=s['frame']
  if k%3!=1 and k!=len(samples):continue
  a=math.radians(s['yaw']);f=11.47
  # The pilot sits left of the centreline. The eye point is independent of the stop reference.
  eye=Vector((x-s['cross']-math.sin(a)*f+.54*math.cos(a),y+s['dist']-math.cos(a)*f-.54*math.sin(a),4.195))
  aim=Vector((bx+1.35+.122*s['dist'],by,t['board_z']+.434-.026*s['dist']))
  cam.location=eye;cam.rotation_quaternion=(aim-eye).to_track_quat('-Z','Y')
  cam.keyframe_insert('location',frame=k);cam.keyframe_insert('rotation_quaternion',frame=k)
 return cam


def film(root,day,night,args):

 replay=json.loads((root/'work/guidance/approach109.json').read_bytes())
 key='vdgs17';probe='probe' in args
 where=root/'work'/(key+('_probe' if probe else ''));where.mkdir(exist_ok=True)
 device=bpy.context.preferences.addons['cycles'].preferences
 device.compute_device_type='OPTIX';device.refresh_devices()
 for d in device.devices:d.use=d.type=='OPTIX'
 assert any(d.use for d in device.devices)
 scene=night if 'dusk' in args else day
 if bpy.context.window:bpy.context.window.scene=scene
 scene.camera=next(o for o in scene.objects if o.name.startswith('266 •'))
 scene.render.use_persistent_data=True;scene.cycles.device='GPU'
 scene.render.resolution_x,scene.render.resolution_y=(896,504) if probe else (1440,810)
 scene.render.image_settings.file_format='JPEG';scene.render.image_settings.quality=98
 scene.cycles.samples=8 if probe else 15
 scene.cycles.adaptive_threshold=.049;scene.cycles.max_bounces=6
 seq=[];i=0
 for a,b,zh,en in [(0,145,'109 机位 · 向左修正','BLENDER     /     WASM REPLAY'),(145,295,'回中线 · 减速进位','ON CENTRELINE  /  SLOW'),(295,384,'停止与停稳确认','STOP    /    OK')]:
  seq.append(dict(begin=a,end=b,name=zh,en=en))
 (root/'data'/(key+'.json')).write_text(json.dumps(seq,ensure_ascii=False,indent=1),encoding='utf8')
 for idx in ([0,72,142,221,286,306,342] if probe else range(len(replay))):
  path=where/('%04d.jpg'%idx)
  if not probe and path.exists() and path.stat().st_size>4096:continue
  if scene!=day:day.frame_set(idx+1)
  scene.frame_set(idx+1)
  leds={o.get('LED') for o in scene.objects if o.get('LED') and not o.hide_render}
  state=replay[idx]
  assert 'State'+str(state['STATUS']) in leds and sum(x.startswith('State') for x in leds)==1,(idx,state,leds)
  if probe:print(idx,str(scene.camera.location),state['STATUS'],flush=True)
  scene.render.filepath=str(path)
  bpy.ops.render.render(write_still=True,scene=scene.name)
 print('WASM replay',len(replay),'frames',flush=True)
