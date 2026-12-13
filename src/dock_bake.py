"""Native playback in a stand-only .blend. This file is never exported to the sim."""
import bpy
from dockshow import ON,OFF,FPS,FRAMES,SHOTS
def key(scene,cam,objects,frame,section):
 if section:
  scene.timeline_markers.new(section,frame=frame)
 for prop in ['location','rotation_quaternion']:
  cam.keyframe_insert(data_path=prop,frame=frame)
 if frame==1 or frame==FRAMES or section:
  if frame!=1:
   old=cam.data.lens
   cam.data.lens=cam['previousMm'];cam.data.keyframe_insert(data_path='lens',frame=frame-1)
   cam.data.lens=old
  cam.data.keyframe_insert(data_path='lens',frame=frame);cam['previousMm']=cam.data.lens
 for k in ('Rotation_Base','Rotation_End','IK_Wheels_Ctrl_01','WheelSteer','WheelRoll'):
  objects[k].keyframe_insert(data_path='rotation_quaternion',frame=frame,group='Dock · '+k)
 for k in ('RampSlide1','RampSlide2','RampSlide3','RampSlide4','IK_Wheels_Ctrl_02'):
  objects[k].keyframe_insert(data_path='location',index=0,frame=frame,group='Travel · '+k)
 if frame in (1,FRAMES) or (OFF-.2)*FPS<=frame<=(OFF+1.6)*FPS:
  for k in ('CuffL','CuffR','BendL','BendR','TopH','TopV'):
   bone=objects['Rotation_End'].pose.bones[k]
   bone.keyframe_insert(data_path='location' if k.startswith('Top') else 'rotation_quaternion',frame=frame,group='Cab · '+k)
def finish(root,s,objects):
 from mathutils import Vector
 import wave
 s.name='ZUUU   •   109   /   廊桥运动与声音'
 s.use_audio=True;s.use_audio_scrub=False;s.audio_volume=.87
 s.audio_distance_model='INVERSE_CLAMPED'
 s.audio_doppler_factor=.122;s.render.fps=FPS;s.frame_start=1;s.frame_end=FRAMES
 s.sync_mode='AUDIO_SYNC';s.render.use_persistent_data=False
 s.timeline_markers.new('启动  •  Drive',frame=1+round(ON*FPS))
 s.timeline_markers.new('停止  •  Hold',frame=1+round(OFF*FPS))
 bpy.ops.object.select_all(action='DESELECT')
 for path,title,parent,loc,radius,vol,at in [
  (root/'work/dock-motor.wav','行走电机 · Moving',objects['WheelSuspension'],(.0,0,.756),6.49,1.18,ON),
  (root/'assets/ambience/apron.wav','机坪 · Apron',None,(19.94,1471.36,1.675),15.61,.521,0)]:
  with wave.open(str(path),'rb') as f:long=round(f.getnframes()*FPS/f.getframerate())
  bpy.ops.object.speaker_add(location=loc)
  source=bpy.context.object;source.name=title;source.data.name=title
  if parent:source.parent=parent
  source.empty_display_size=.31
  source.data.sound=bpy.data.sounds.load(str(path),check_existing=True)
  source.data.sound.name='CTU  •  '+title
  source.data.distance_reference=radius;source.data.distance_max=103
  source.data.attenuation=1.;source.data.volume=vol
  strip=source.animation_data.nla_tracks[0].strips[0]
  strip.frame_end=1+round(at*FPS)+long;strip.frame_start=1+round(at*FPS)
  strip.name=title
  print('SPEAKER',title,strip.frame_start,strip.frame_end)
 for i in [1,185,611,889,940,1008]:
  s.frame_set(i);bpy.context.view_layer.update()
  wheel=objects['WheelRoll'].matrix_world.translation
  door=objects['Contact'].matrix_world.translation
  assert abs(wheel.z-.518)<.001
  if i>888:assert (door-Vector((5.82,1481.46,3.45))).length<.002
  print('Frame',i,'wheel',list(wheel),'contact',list(door))
 s.frame_set(1)
 s.render.filepath='//work/dock-play/'
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   a=area.spaces.active;a.clip_end=14000;a.clip_start=.065;a.overlay.show_overlays=False
   a.shading.light='STUDIO';a.shading.color_type='MATERIAL';a.shading.show_cavity=True;a.shading.cavity_type='WORLD'
   a.region_3d.view_perspective='CAMERA'
   a.region_3d.view_camera_zoom=10.
 bpy.ops.object.select_all(action='DESELECT')
 bpy.context.view_layer.objects.active=s.camera
 bpy.ops.file.pack_all()
 bpy.context.preferences.filepaths.save_version=0
 assert len(bpy.data.sounds)==2 and all(q.packed_file for q in bpy.data.sounds)
 s['Readme']='42 s · 24 fps · Press Space to play. Blender scene study. Illustrative A320-sized aircraft. Not flight simulator footage.'
 s['Stand']=109
 s['Wheel movement frame range']='31 – 885'
 s['Native rig']='CTU_ZUUU_Jetway'
 bpy.ops.wm.save_as_mainfile(filepath=str(root/'ZUUU-109.blend'),compress=True)
