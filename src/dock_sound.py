"""Stereo monitor mix for the bridge film and a time-limited motor cue for the .blend.
The sim gets the unedited mono loop on the WheelSuspension node, not this mix.
"""
from soundscape import *
from dockshow import ON,OFF,FPS,FRAMES,SHOTS,progress
from aircraft_fit import ref_bridge
from math import radians
T=FRAMES/FPS
def gains():
 net=json.loads(Path('data/airfield.json').read_bytes())
 b=ref_bridge(net,next(p for p in net['bridges'] if p['id']==109))
 spec=json.loads(Path('data/jetway.json').read_bytes())
 root=np.array([*b['pivot'],0])
 rest=radians(90-b['axis'])
 dest=np.array(b['door'])+np.array([spec['contact'],0,-spec['height']])-root
 angle=np.arctan2(dest[1],dest[0])
 pitch=np.arctan2(dest[2],np.linalg.norm(dest[:2]))
 expansion=np.linalg.norm(dest)-sum(spec['rest'])-spec['pivot']
 assert expansion/(OFF-ON-1.91)<.42
 g=[];ranges=[]
 for zh,en,count,lens,a,c,d,e in SHOTS:
  for i in range(count):
   u=i/(count-1);v=.72*u+.28*(3*u*u-2*u**3)
   eye=(1-v)*np.asarray(a)+v*np.asarray(c)
   target=(1-v)*np.asarray(d)+v*np.asarray(e)
   right=np.cross(target-eye,[0.,0.,1.]);right/=np.linalg.norm(right)
   k=progress(len(g)/FPS);A=rest+(angle-rest)*k
   radius=(sum(spec['rest'])+spec['wheelx']+k*expansion)*np.cos(k*pitch)
   point=root+np.array([radius*np.cos(A),radius*np.sin(A),.758])
   vec=point-eye;distance=np.linalg.norm(vec)
   pan=(right@vec)/distance
   gain=min(1,(6.39/distance)**.94)
   g.append(gain*np.sqrt([1-.83*pan,1+.83*pan]))
   ranges.append(distance)
 print('Truck min/max camera distance %.2f / %.2f m; mast speed %.3f m/s'%(min(ranges),max(ranges),expansion/(OFF-ON-1.91)))
 return np.vstack(g)
def mix():
 dur=OFF-ON+.46
 cue=fade(np.resize(load('jetway'),n(dur)),.18,.46)
 save('work/dock-motor.wav',cue)
 G=gains()
 # Soften camera cuts by changing the listener gains over 7 frames.
 t=axis(T)
 ref=np.arange(len(G))/FPS
 bed=load('apron')[:len(t)]
 # Mild diffuse component; no music or illustrative aircraft engine recordings.
 diffuse=shape(np.roll(bed,n(2.4567)),113,6341)
 near=np.zeros_like(bed);put(near,ON,cue,2.3)
 channels=[]
 for ch in range(2):
  mono=sig.convolve(np.pad(G[:,ch],3,'edge'),[.046,.105,.195,.308,.195,.105,.046],mode='valid')
  y=bed*.528+(.177-2*ch*.177)*diffuse+near*np.interp(t,ref,mono)
  channels.append(fade(y,.39,.971))
 stereo=peak(np.stack(channels,axis=1),-1.85)
 save('work/dock-mix.wav',stereo)
 print('Film stereo monitor %d s RMS %.2f dBFS'%(T,20*np.log10(rms(stereo))))
 assert float(np.max(abs(near[n(OFF+.461):])))==0
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','work/dock-mix.wav','-c:a','libmp3lame','-b:a','160k','views/CTU-109-audio.mp3'],check=True)
if __name__=='__main__':mix()
