"""Read the packed file, sample its animation, check the real positional speaker mix."""
from pathlib import Path
import numpy as np, bpy, json, wave, time
from mathutils import Vector
s=bpy.context.scene
speakers=[o for o in s.objects if o.type=='SPEAKER']
assert len(speakers)==2 and s.frame_end==1008 and s.render.fps==24
motor=next(o for o in speakers if o.parent)
assert motor.parent['MSFS_Node']=='WheelSuspension'
assert all(o.data.sound.packed_file for o in speakers)
things={o.get('MSFS_Node'):o for o in s.objects if o.get('Parking')==109}
wheel=[];door=[];errors=[]
for f in [*range(1,1009,12),885,936,1008]:
 s.frame_set(f)
 pos=things['WheelRoll'].matrix_world.translation
 wheel.append(list(pos))
 door.append(list(things['Contact'].matrix_world.translation))
 errors.append(abs(pos.z-.518))
 assert abs((motor.matrix_world.translation-pos).length-.238)<.001
assert max(errors)<.001
assert (Vector(door[-1])-Vector((5.82,1481.46,3.45))).length<.002
s.frame_set(1)
file=Path.cwd()/'work'/('dock-spatial-%s.wav'%time.time_ns())
result=bpy.ops.sound.mixdown('EXEC_DEFAULT',filepath=str(file),container='WAV',codec='PCM',format='S16',channels='STEREO',mixrate=24000)
print('Mixdown',result,file,flush=True)
timeout=time.monotonic()+180
while time.monotonic()<timeout:
 if file.exists() and file.stat().st_size>=24000*42*4:
  try:
   with wave.open(str(file),'rb') as f:
    if f.getnframes()>=24000*42:break
  except (wave.Error,EOFError):pass
 time.sleep(.12)
with wave.open(str(file),'rb') as w:
 rate=w.getframerate();samples=w.getnframes()
 assert 42*rate<=samples<42*rate+1024 and w.getnchannels()==2
 v=np.frombuffer(w.readframes(42*rate),dtype='i2').astype('f').reshape(-1,2)/32768
q=v.reshape(42,rate,2).mean(axis=2)
# Measure energy in the alert band with an isolated FFT over each second.
a=abs(np.fft.rfft(q,axis=1))/rate
r=np.linalg.norm(a[:,914:923],axis=1)
assert np.max(abs(v))<.965 and np.median(r[5:35])>max(r[39:])*2
stats=dict(frames=s.frame_end,fps=24,packed_wave=len(speakers),wheel_z_max_error_m=max(errors),door=door[-1],
 motor_tone_dB_difference_after_stop=round(float(20*np.log10(np.median(r[5:35])/max(r[39:]))),2),
 stereo_peak=round(float(np.max(abs(v))),5),speaker_frame=round(motor.animation_data.nla_tracks[0].strips[0].frame_start))
print('PACKED CHECK',stats)
Path('data/dock.json').write_text(json.dumps(stats,indent=1))
