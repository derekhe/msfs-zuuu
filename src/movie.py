"""Camera animation for walking views in Blender. Interpolates eye and aim separately."""
from pathlib import Path
import json
FPS=24
def setup(root,day,night,rig,args,key,shots,width=1440,samples=16):
 import bpy
 from mathutils import Vector
 probe='probe' in args
 where=root/'work'/(key+('_probe' if probe else ''));where.mkdir(exist_ok=True)
 pr=bpy.context.preferences.addons['cycles'].preferences
 pr.compute_device_type='OPTIX';pr.refresh_devices()
 for d in pr.devices:d.use=d.type=='OPTIX'
 assert any(d.use for d in pr.devices)
 cam=bpy.data.cameras.new('CTU hand camera')
 o=bpy.data.objects.new(key+' • lens',cam)
 rig.objects.link(o)
 if night:night.collection.objects.link(o)
 o.rotation_mode='QUATERNION'
 cam.clip_start=.058;cam.clip_end=27000
 for s in [day,night]:
  if s is None:continue
  s.render.use_persistent_data=True;s.cycles.device='GPU'
  s.render.resolution_x,s.render.resolution_y=(640,360) if probe else (width,width*9//16)
  s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=97
  s.cycles.samples=5 if probe else samples
  s.cycles.adaptive_threshold=.052;s.cycles.max_bounces=6;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3
  s.cycles.use_denoising=True;s.render.fps=FPS;s.camera=o
 seq=[];ix=0
 for j,(title,en,frames,_,*_) in enumerate(shots):
  seq.append(dict(name=title,en=en,begin=ix,end=ix+frames));ix+=frames
 (root/'data'/(key+'.json')).write_text(json.dumps(seq,ensure_ascii=False,indent=1),encoding='utf8')
 sel=set(map(int,args[args.index('select')+1].split(','))) if 'select' in args else None
 for j,shot in enumerate(shots):
  _,_,n,lens,a,b,c,d,dusk,offset=shot
  s=night if dusk else day
  cam.lens=lens
  for k in ([0,n//2,n-1] if probe else range(n)):
   idx=seq[j]['begin']+k
   if sel is not None and idx not in sel:continue
   fp=where/('%04d.jpg'%idx)
   if not probe and fp.is_file() and fp.stat().st_size>4096:continue
   f=k/(n-1);u=.79*f+.21*(3*f*f-2*f*f*f)
   eye=Vector(a).lerp(Vector(b),u);aim=Vector(c).lerp(Vector(d),u)
   s.frame_set(offset+k)
   o.location=eye;o.rotation_quaternion=(aim-eye).to_track_quat('-Z','Y')
   s.render.filepath=str(fp)
   bpy.ops.render.render(write_still=True,scene=s.name)
 print(key,ix,'frames',flush=True)

