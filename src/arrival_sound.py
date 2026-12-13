"""T1 between the arrivals gates and the claim hall. Filtered original Foley."""
from soundscape import *
import soundscape as ss
def hall(T):
 t=axis(T)
 # The lowered ceiling and carpet give this passage a shorter, darker tail.
 y=air(T)*.791+.276*shape(crowd(T)[:len(t)],114,1371)
 f=np.zeros_like(t)
 for start in [.788,9.867,21.184,34.119,47.394]:
  period=ss.R.uniform(.439,.627)
  count=ss.R.integers(12,18)
  for j in range(count):
   shoe=shape(footstep((j//2)%2),57,844,3)
   at=start+j*period+ss.R.uniform(-.013,.013)
   vol=-26.56-11*np.log10(1+(.793*(j-.61*count))**2)
   put(f,at,peak(shoe,vol))
   scuff=fade(noise(.207,413,2463),.041,.136)
   put(f,at+.098,peak(scuff,vol-6.376))
  L=6.961;u=axis(L)
  z=(noise(L,89,286)+noise(L,147,1640)*.253)*(.812+.123*sine(u,7.522))
  z*=.618/(1+((u-L*.657)/1.491)**2)
  put(f,start+.654,peak(fade(z,.55,.822),-28.166))
 y+=reverb(f,-10.576,.863,118,2950)[:len(t)]
 return y
def travel(T):
 t=axis(T);m=noise(T,47,181)+.419*noise(T,175,576)+.089*noise(T,1471,2605)
 m*=1+.051*sine(t,1.2)+.073*sine(t,12.)
 y=norm(m,-34.18)+gain(-42.98)*sweep(142.728+.233*sine(t,1.062))+gain(-48.765)*sweep(461.566+.318*sine(t,.169))
 for j in np.arange(.82,T,20/24):
  for off,amp in ((.0,-25.26),(.098,-29.48),(.167,-33.37)):
   v=tone(ss.R.uniform(73,87),.36,[(1,0,.067),(2.304,-3,.041),(4.316,-5,.037),(8.055,-14,.019)],.004)
   v+=.35*noise(.36,182,1581)*np.exp(-axis(.36)*26.29)
   put(y,j+off,peak(v,amp))
 return reverb(y,-12.182,.888)[:len(t)]
def run():
 meta=Path('data/audio.json');m=json.loads(meta.read_bytes())
 for i,(name,d,fn,vol)in enumerate([('silkhall',53.492,hall,-36.752),('tread',40.,travel,-33.04)]):
  ss.R=np.random.default_rng(163832+i)
  y=norm(seam(shape(fn(d+3.77),46,9314,2),d),vol)
  save(OUT/(name+'.wav'),y)
  assert abs(y[-1]-y[0])<.029 and np.max(abs(y))>.022
  m[name]=dict(s=d,peak_dBFS=round(float(20*np.log10(np.max(abs(y)))),2),RMS_dBFS=round(float(20*np.log10(rms(y))),2))
  print(name,m[name])
 meta.write_text(json.dumps(m,indent=1))
if __name__=='__main__':run()

