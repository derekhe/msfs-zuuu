"""Cycles camera survey of the actual LOD0 export, independent of any game recorder."""
import bpy,json,sys,math
from mathutils import Vector
# Label, terminal, frames, lens, start/end eye and start/end target in metres.
clips=[
 ('双流机场 · 南塔台','CTU   /   ZUUU',84,43,(456,-82,18),(426,-69,14),(261,71,46),(242,83,48)),
 ('国内出发','T1    /    DEPARTURES',80,22,(129.3,1414.5,8.09),(119.3,1414.5,8.04),(66,1414.5,12.9),(81,1414.5,11.56)),
 ('竹茗雅韵','T1    /    CHECK-IN',86,22,(104.6,1380.21,8.11),(107.38,1375.06,8.03),(119.2,1372.9,10.64),(119.7,1371.6,11.06)),
 ('古蜀文明','T1    /    GATES 121 – 123',90,21,(-141.69,1119.06,8.05),(-136.4,1119.38,8.13),(-124.2,1120,15.28),(-119.7,1120,16.29)),
 ('艺术长廊','T1    /    ARRIVALS  ·  C',92,22,(56.49,1181.27,1.88),(56.49,1188.63,1.88),(55.84,1198,2.12),(57.63,1203,2.04)),
 ('巴山蜀水','T1    /    GATE 113',84,24,(-122.83,1414.4,8.04),(-131.22,1414.9,8.01),(-142.3,1415.9,10.62),(-142.2,1416,9.79)),
 ('候机厅','T1    /    GATES 111 – 116',82,25,(-90.14,1418.22,8.04),(-81.62,1418.23,8.04),(-65,1424.26,9.35),(-51,1422.74,9.78)),
 ('到达通道','T1    /    GATES 109 · 117',86,25,(-18.24,1414.61,7.99),(-7.6,1414.5,8.01),(47,1414.5,11.01),(42,1414.5,11.75)),
 ('熊猫艺术屏','T1    /    CONCOURSE B',82,24,(11.81,1414.5,8.04),(24.77,1414.5,8.03),(42,1414.5,11.95),(42,1414.5,11.36)),
 ('右转前往行李提取','T1    /    BAGGAGE CLAIM',70,21,(60.41,1392.54,8.02),(60.41,1386.45,7.98),(60.41,1370,8.91),(60.41,1371,7.91)),
 ('到达层','T1    /    ARRIVALS  ·  1F',85,21,(60.41,1377.67,7.30),(60.41,1368.46,2.29),(61.1,1360,1.75),(61.94,1358.9,2.45)),
 ('行李转盘','T1    /    BELTS 5 · 6',88,23,(72.01,1438.37,1.73),(72.29,1444.95,1.73),(87,1449.38,2.14),(88,1453.1,2.06)),
 ('值机大厅','T2    /    CHECK-IN  ·  S',87,26,(227.74,215.87,10.19),(227.28,222.7,10.19),(211.4,239.32,12.37),(205.66,238.1,12.5)),
 ('竹叶形屋盖','T2    /    DEPARTURES  ·  D',82,23,(191.72,377.67,10.13),(181.83,377.91,10.09),(152.3,378,13.93),(154.63,378,13.28)),
 ('候机厅','T2    /    CONCOURSE E',80,24,(-27.3,372.81,10.06),(-18.91,372.56,10.06),(17.9,359.93,11.57),(17.04,365.01,12.34)),
 ('暮色中的双流','CTU    /    GATES 176 · 177',98,39,(417,-103,13.46),(445,-75,16.07),(245,79,42),(260,72,44)),
]
def tour(root,day,night,rig,args):
 pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
 for d in pr.devices:d.use=d.type=='OPTIX'
 assert any(d.use for d in pr.devices)
 fn='probe' if 'probe' in args else 'tour'
 folder=root/'work'/fn;folder.mkdir(exist_ok=True)
 cam=bpy.data.cameras.new('Track');o=bpy.data.objects.new('Survey',cam);rig.objects.link(o);night.collection.objects.link(o)
 cam.clip_start=.09;cam.clip_end=28000
 for s in [day,night]:
  s.render.use_persistent_data=True;s.camera=o;s.cycles.device='GPU'
  s.render.resolution_x,s.render.resolution_y=(576,324) if fn=='probe' else (1280,720)
  s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96
  s.cycles.samples=5 if fn=='probe' else 12
  s.cycles.adaptive_threshold=.064;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
  s.cycles.use_denoising=True;s.render.fps=24
 night.view_settings.exposure=.99
 seq=[];ix=0
 for j,(name,en,n,lens,a,b,c,d) in enumerate(clips):
  s=night if j==len(clips)-1 else day
  seq.append(dict(name=name,en=en,begin=ix,end=ix+n))
  cam.lens=lens
  for k in (range(n) if fn=='tour' else [0,n//2,n-1]):
   fp=folder/(('%04d'%(ix+k)) if fn=='tour' else ('%02d-%02d'%(j,k)))
   fp=fp.with_suffix('.jpg')
   if fn=='tour' and fp.exists():continue
   u=k/(n-1);t=.69*u+.31*(3*u*u-2*u*u*u)
   o.location=Vector(a).lerp(Vector(b),t)
   look=Vector(c).lerp(Vector(d),t)
   o.rotation_euler=(look-o.location).to_track_quat('-Z','Y').to_euler()
   s.render.filepath=str(fp);bpy.ops.render.render(write_still=True,scene=s.name)
  ix+=n
 (root/'data/tour.json').write_text(json.dumps(seq,ensure_ascii=False,indent=1),encoding='utf8')
 print('TOUR',ix,'frames')

