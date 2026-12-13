"""Original street bed and airport taxi lane foley. Create only these stems, without
re-rendering or modifying the previously mastered announcement reels."""
import soundscape as ss
from soundscape import *

def road(T):
 t=axis(T)
 city=norm(noise(T,61,319)+.31*noise(T,335,951)+.157*noise(T,886,2336),-39.79)
 city*=.907+.087*sine(t,.163)+.064*sine(t,.097)
 for j,centre in enumerate([5.36,9.281,17.417,24.19,36.676,39.44,48.205,55.222,62.017]):
  bus=j in (2,6)
  ev=j in (0,3,4,8)
  d=11.12;s=axis(d);m=s-d*.5
  speed=[8.201,10.4,5.455,9.47,9.88,8.742,5.198,10.37,8.841][j]
  width=[6.632,16.19,8.77,15.254,6.282,12.13,10.216,5.79,17.8][j]
  u=m*speed
  distance=np.sqrt(width**2+u**2)
  direct=width/distance
  doppler=343/(343+speed*u/distance)
  # Rising pitch on departure, gearchange at the end of the pullout.
  rps=21+6*sine(s,.102-j*.006)+3.96*sine(s,.0417)+.27*sine(s,1.983)+.12*sine(s,7.41)
  if bus:rps*=.773
  if j in (3,5,7):rps=28+5.673*np.tanh(.958*m)+.477*sine(s,1.51)
  base=(3 if bus else 2)*rps*doppler
  power=sum(sweep(base*i)*(1/i**.814) for i in ([1,2,3,4,5,6,7,8,9,11,13] if not ev else [2,4,11]))
  engine=norm(power,(-48.63 if ev else -29.488 if bus else -34.986))
  if ev:engine+=norm(sweep(286.4*doppler+.728*sine(s,.551))+.19*sweep(573.2*doppler),-47.6)
  skins=norm(.73*noise(d,81,317)+.66*noise(d,435,1013)+.358*noise(d,1221,2625),-33.7+int(bus)*2.3)
  skins*=.86+.073*sine(s,speed/2.1)+.082*sine(s,9.241)+.06*noise(d,.8,5.8)
  slip=norm(noise(d,2994,6047),-50.84)
  transfer=(8.65/width)**.74
  mixed=(engine*direct*.91+skins*direct**1.366+slip*direct**1.77)*transfer
  put(city,centre-d*.5,fade(mixed,1.31,1.583))
 # Distant pneumatic door, brief compressor release, door latches and tyres on expansion joints.
 for start in [14.72,46.449]:
  for delta,stage in [(0,.759),(1.449,.317)]:
   s=axis(stage)
   air=fade(noise(stage,652,4407)*np.exp(-s*3.281),.041,.171)
   put(city,start+delta,peak(air,-22.71))
  for delta in [1.98,2.114]:
   s=axis(.595)
   thud=(noise(.595,64,315)+.26*noise(.595,531,1427))*np.exp(-s*14)
   put(city,start+delta,peak(fade(thud,.006,.123),-20.45))
 for stamp in [6.13,10.67,26.9,37.494,40.813,55.70]:
  for axle in [0,.342]:
   s=axis(.262);rattle=noise(.262,109,521)+.083*noise(.262,531,2764)
   put(city,stamp+axle,peak(fade(rattle*np.exp(-s*26),.009,.095),-25.749+axle))
 return city
def exterior(T):
 t=axis(T);z=norm(noise(T,73,431)+.366*noise(T,511,1777)+.178*noise(T,2511,5847),-42.86)
 z*=.772+.141*sine(t,.103)+.133*sine(t,.0679)
 # Distant garden calls, sparse and quieter than the close wheeled luggage.
 for a in [7.11,8.44,29.7,38.44,40.745]:
  for i in range(2 if a>15 else 3):
   h=.17+.055*i;s=axis(h)
   sound=sweep(2018+225*i+765*np.sin(s*pi/h)+94*sine(s,13.17))
   put(z,a+i*.322,fade(sound,h*.39,h*.51),-48.31-i)
 z+=.628*luggage(T)[:len(t)]+.593*steps(T)[:len(t)]
 return z
def run():
 ss.R=np.random.default_rng(775982)
 out=Path('data/audio.json')
 meta=json.loads(out.read_bytes())
 for k,sec,synth,target in [('curb',62.89,road,-32.714),('promenade',49.76,exterior,-36.158)]:
  raw=synth(sec+3.76)
  wet=reverb(raw,-16.218,.713)[:len(raw)]
  y=norm(seam(shape(wet,44,9591,2),sec),target)
  if np.max(abs(y))>gain(-7.26):y=peak(y,-7.26)
  save(OUT/(k+'.wav'),y)
  meta[k]={'s':sec,'peak_dBFS':round(float(20*np.log10(np.max(abs(y)))),2),'RMS_dBFS':round(float(20*np.log10(rms(y))),2)}
  print(k,meta[k],flush=True)
 out.write_text(json.dumps(meta,indent=1))
 # Short listening preview walking away from the taxi stand, normalised only here.
 y=np.zeros(n(36),'f')
 for k,beg,offset,dt,vol in [('curb',0,1.58,29.33,.69),('promenade',11,2.07,25,1.98)]:
  put(y,beg,vol*fade(load(k)[n(offset):n(offset)+n(dt)],6.6 if beg else .66,1.299 if beg else 10.83))
 save('work/ctu-outdoor.wav',peak(y,-1.748))
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i','work/ctu-outdoor.wav','-c:a','libmp3lame','-b:a','128k','views/CTU-outdoor.mp3'],check=True)
if __name__=='__main__':run()
