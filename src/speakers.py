"""Match spatial Blender sources to the MSFS SoundAI object placements."""
import bpy, json, wave
def setup(root,day,night=None):
 src=json.loads((root/'data/soundpoints.json').read_bytes())
 c=bpy.data.collections.new('01  |  Soundscape  •  机场环境与广播')
 frames=144*24
 for s in [day,night]:
  if not s:continue
  s.collection.children.link(c)
  s.use_audio=True;s.use_audio_scrub=False;s.audio_volume=.78
  s.audio_distance_model='LINEAR_CLAMPED'
  s.audio_doppler_factor=.16;s.render.fps=24;s.frame_start=1;s.frame_end=frames
 sounds={}
 bpy.ops.object.speaker_add(location=(0,0,0))
 anchor=bpy.context.object
 assert anchor.animation_data and len(anchor.animation_data.nla_tracks[0].strips)
 for old in list(anchor.users_collection):old.objects.unlink(anchor)
 items=0
 for e in src:
  for key,r in e['stems_m'].items():
   if key not in sounds:
    path=root/'assets/ambience'/(key+'.wav')
    with wave.open(str(path),'rb') as fd:steps=round(24*fd.getnframes()/fd.getframerate())
    wav=bpy.data.sounds.load(str(path),check_existing=True)
    wav.use_mono=True
    wav.name='CTU • '+key
    sounds[key]=(wav,steps)
   sample,duration=sounds[key]
   # NLA sound strips play the clip once. Use linked sound data, separate NLA channels
   # to continue the short ambience loops, with no retiming of the voice cues.
   clip=anchor.copy()
   clip.data=anchor.data.copy()
   clip.data.sound=sample;clip.data.name=key+'  |  '+e['label']
   clip.data.distance_reference=r;clip.data.distance_max=6.8*r
   clip.data.volume=.821 if key in ('welcome','gates','move','claim') else .568
   clip.data.attenuation=1.
   clip.empty_display_size=.362
   clip['Source']=e['group'];clip['Distance (m)']=r
   clip.location=e['local_m']
   for j,start in enumerate(range(1,frames+1,duration)):
    if j>0 and frames+1-start<24:break
    a=clip if not j else clip.copy()
    c.objects.link(a)
    a.name=e['label']+'  |  '+key+'  '+str(j+1)
    a.animation_data.nla_tracks[0].name='Sound  •  '+key
    t=a.animation_data.nla_tracks[0].strips[0]
    t.frame_end=start+duration
    t.frame_start=start
    t.name='CTU  •  '+key
    items+=1
 unused=anchor.data
 bpy.data.objects.remove(anchor,do_unlink=True)
 if not unused.users:bpy.data.speakers.remove(unused)
 day['Audio sources']=len(src)
 day['Audio clips']=len(sounds)
 print('Soundscape',len(sounds),'WAVs,',len(src),'sites,',items,'strips',flush=True)
 return c

