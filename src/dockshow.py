"""Gate 109, a real-time-scale Blender staging test of the compiled bridge rig.
Videos use the scenery's actual WAV stems. Display aircraft is a separate disposable prop.
"""
import json,math
from math import sqrt,pi
FPS=24
ON=1.25;OFF=36.85;RAMP=1.91
# Frame count, lens in mm, animated camera positions and points of interest.
SHOTS=[
 ('机位全景','STAND 109',127,26,(-13.81,1456.67,15.39),(-12.5,1457.45,12.76),(7.12,1485.14,4.43),(7.02,1483.67,4.43)),
 ('转向与行走','WHEEL ASSEMBLY',114,40,(22.21,1474.95,1.02),(20.36,1476.35,.82),(15.97,1468.60,1.31),(15.03,1469.80,1.25)),
 ('伸缩通道','TELESCOPIC TUNNEL',141,30,(31.85,1481.86,4.06),(30.015,1484.16,3.79),(8.91,1477.98,3.95),(8.12,1479.32,3.89)),
 ('接机口转向','CAB ROTATION',149,32,(25.44,1482.51,17.38),(22.26,1485.75,15.97),(12.24,1472.19,4.386),(10.3,1474.67,4.362)),
 ('调整接机高度','HEIGHT ADJUSTMENT',129,31,(-7.96,1463.79,3.74),(-5.83,1464.51,3.267),(4.92,1478.51,3.86),(4.93,1478.9,3.87)),
 ('靠近舱门','APPROACH',110,40,(15.45,1488.34,6.85),(14.124,1487.69,5.69),(7.2,1480.66,4.78),(6.49,1481.13,4.44)),
 ('舱门对接','DOOR ALIGNMENT',155,40,(5.24,1470.74,5.78),(6.21,1472.54,5.43),(6.57,1481.11,4.23),(6.06,1481.21,4.34)),
 ('廊桥就位','DOCKED',83,32,(29.135,1486.28,6.228),(30.45,1488.51,7.64),(5.25,1479.84,4.028),(5.86,1480.51,4.168))]
FRAMES=sum(x[2]for x in SHOTS)
def sat(v):return min(1.,max(0.,v))
def progress(t):
 dt=OFF-ON
 u=dt*sat((t-ON)/dt)
 v=min(u,dt-u)
 q=(.5*v*v/RAMP if v<RAMP else v-RAMP*.5)/(dt-RAMP)
 return q if u<=dt*.5 else 1-q
def view(sh,k):
 from mathutils import Vector
 zh,en,n,lens,a,b,c,d=sh
 u=k/(n-1);v=.72*u+.28*(3*u*u-2*u**3)
 eye=Vector(a).lerp(Vector(b),v);look=Vector(c).lerp(Vector(d),v)
 return eye,(look-eye).to_track_quat('-Z','Y')
def dockshow(root,S,rig,objects,args):
 import bpy
 from bridge_scene import drive
 from mathutils import Vector
 probe='probe' in args
 bake='bake' in args
 if bake:
  from dock_bake import key,finish
 folder=root/'work'/('dock_probe' if probe else 'dock013');folder.mkdir(exist_ok=True)
 spec=json.loads((root/'data/jetway.json').read_bytes())
 from aircraft_fit import ref_bridge
 net=json.loads((root/'data/airfield.json').read_bytes())
 b=ref_bridge(net,next(p for p in net['bridges'] if p['id']==109))
 pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
 for d in pr.devices:d.use=d.type=='OPTIX'
 assert any(d.use for d in pr.devices)
 S.render.use_persistent_data=True;S.cycles.device='GPU'
 S.render.resolution_x,S.render.resolution_y=(608,342) if probe else (1600,900)
 S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=97
 S.cycles.samples=5 if probe else 16
 S.cycles.adaptive_threshold=.05;S.cycles.max_bounces=6;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=3
 S.cycles.use_denoising=True;S.render.fps=FPS;S.frame_end=FRAMES
 cam=bpy.data.cameras.new('Stand 109');o=bpy.data.objects.new('Gate 109 • Camera',cam);rig.objects.link(o)
 cam.clip_start=.08;cam.clip_end=12500;S.camera=o;o.rotation_mode='QUATERNION'
 if 'select' in args:pick=set(map(int,args[args.index('select')+1].split(',')))
 if probe:
  arm=objects['Rotation_End']
  print('RIG',arm.type,arm.scale)
  for p in arm.pose.bones:
   print('BONE',p.name,[round(x,4)for x in p.location],[round(x,4)for x in p.rotation_quaternion], [[round(x,3)for x in row] for row in p.matrix[:3]])
 ix=0;seq=[]
 for j,shot in enumerate(SHOTS):
  zh,en,n,lens=shot[:4]
  cam.lens=lens
  for k in ([0,n//2,n-1] if probe else range(n)):
   idx=ix+k
   if 'select' in args and idx not in pick:continue
   fp=folder/('%04d.jpg'%idx)
   if not (probe or bake) and fp.is_file() and fp.stat().st_size>4096:continue
   val=progress(idx/FPS)
   drive(objects,b,180,spec,val)
   # The two sides deploy separately. The crown has horizontal & vertical actuators.
   cuff=objects['Rotation_End'].pose.bones
   f=sat((idx/FPS-OFF+.13)/1.51);f=f*f*(3-2*f)
   from mathutils import Quaternion
   for side in ['L','R']:
    cuff['Cuff'+side].rotation_quaternion=Quaternion((0,0,1),-.161*f)
    cuff['Bend'+side].rotation_quaternion=Quaternion((0,0,1),-.26*f)
   cuff['TopH'].location.x=.766*f
   cuff['TopV'].location.y=-.61*f
   eye,q=view(shot,k);o.location=eye;o.rotation_quaternion=q
   if bake:
    key(S,o,objects,idx+1,zh if not k else None)
    continue
   bpy.context.view_layer.update()
   if probe:
    xyz=objects['WheelRoll'].matrix_world.translation
    print('PLACE',idx, round(val,4),list(xyz),tuple(objects['Contact'].matrix_world.translation),flush=True)
   S.render.filepath=str(fp);bpy.ops.render.render(write_still=True,scene=S.name)
  ix+=n
 if bake:finish(root,S,objects)
 print('Docking sequence',FRAMES,flush=True)
