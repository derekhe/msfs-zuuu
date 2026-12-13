"""Original, loop-safe ZUUU mono stems for MSFS SoundAI. 24kHz / 16 bit.
Offline speech voices, synthetic foley, no recordings of identifiable travellers.
"""
from pathlib import Path
from functools import lru_cache
from scipy import signal as sig
from scipy.io.wavfile import write,read
from math import pi,ceil
import numpy as np
import os,json,subprocess
os.chdir(Path(__file__).resolve().parents[1])
OUT=Path('assets/ambience')
SR=24000
OUT.mkdir(parents=True,exist_ok=True)
R=np.random.default_rng(20261213)
def n(t):return int(round(t*SR))
def axis(t):return np.arange(n(t),dtype='f')/SR
def gain(dB):return 10**(dB*.05)
def rms(y):return float(np.mean(y**2)**.5)
def norm(y,a):return y*(gain(a)/max(1e-8,rms(y)))
def peak(y,a):return y*(gain(a)/max(1e-8,np.max(np.abs(y))))
def shape(y,lo=0,hi=0,order=3):
 if lo:y=sig.sosfilt(sig.butter(order,lo,'high',output='sos',fs=SR),y)
 if hi:y=sig.sosfilt(sig.butter(order,hi,'low',output='sos',fs=SR),y)
 return y.astype('f')
def noise(t,lo,hi):return norm(shape(R.normal(size=n(t)).astype('f'),lo,hi),0)
def fade(y,i=.025,o=.085):
 y[:n(i)]*=np.sin(np.linspace(0,pi*.5,n(i)))**2
 y[-n(o):]*=np.cos(np.linspace(0,pi*.5,n(o)))**2
 return y
def put(y,t,q,db=0):
 a=n(t);b=min(len(y),a+len(q))
 if b>max(0,a):y[max(0,a):b]+=q[max(0,-a):b-a]*gain(db)
def sine(t,f):return np.sin(2*pi*f*t)
def sweep(freq):return np.sin(np.cumsum(freq,dtype='d')*(2*pi/SR)).astype('f')
def reverb(y,amount=-7,decay=2.15,lo=204,hi=4582):
 # Separate early reflections and a high-frequency-damped diffuse tail.
 t=axis(decay*1.19)
 IR=np.zeros(len(t),dtype='f')
 for d,w in [(.0213,.177),(.045,.204),(.0642,.172),(.0795,.111),(.098,.088),(.1197,.099)]:
  IR[n(d*decay/1.99)]=w*R.choice([1,-1])
 for d,l,h,w in [(1,lo,1911,.87),(.639,1809,hi,.58)]:
  v=R.normal(size=len(t))*np.exp(-t*6.9078/(d*decay))*(1-np.exp(-t*36))
  v[:n(.043)]=0
  v=shape(v,l,h,2);IR+=v*(w/np.sum(v**2)**.5)
 wet=sig.oaconvolve(y,IR)
 return np.pad(y,(0,len(wet)-len(y)))+norm(wet,20*np.log10(max(rms(y),1e-8))+amount)
def tone(f,h,rates,a=.006):
 t=axis(h);q=np.zeros_like(t)
 for mult,db,half in rates:q+=sine(t,f*mult)*gain(db)*np.exp(-t/half)
 return fade(q,a,min(h*.3,.32))
def bell():
 y=np.zeros(n(4.8),'f')
 for i,(f,a) in enumerate([(587.33,0),(739.99,-1),(987.77,-2),(880,-1)]):
  q=tone(f,2.92,[(1,0,.577),(1.0021,-12,.724),(1.993,-16,.31),(2.984,-21,.2),(4.023,-34,.15)],.012)
  put(y,[0,.381,.746,1.258][i],q,a)
 return peak(y,-5)
@lru_cache(None)
def voice(k):
 path=str(Path('assets/voice')/(k+'.wav'))
 data=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-ac','1','-af','atempo='+('1.106' if not k.endswith('_en') else '1.023'),'-ar',str(SR),'-f','f32le','pipe:1'])
 raw=np.frombuffer(data,dtype='<f4').copy()
 p=np.nonzero(np.abs(raw)>gain(-51))[0]
 return fade(raw[max(0,p[0]-n(.041)):p[-1]+n(.092)],.009,.041)
def compress(y):
 # A syllable-following compressor with independent low-frequency cleanup.
 env=np.sqrt(np.maximum(0,sig.sosfilt(sig.butter(2,8,'low',fs=SR,output='sos'),y*y)))
 return y*(.061/(.017+np.roll(env,-n(.022))))**.644
def announcement(k):
 cn=voice(k);en=voice(k+'_en')
 base=.1 if k=='move' else 3.045
 y=np.zeros(n(base+1.2)+len(cn)+len(en),'f')
 if k!='move':put(y,0,bell(),-6)
 for x,t in [(cn,base),(en,base+len(cn)/SR+.604)]:
  a=shape(norm(x,-24),191,6811,2)
  a=compress(a+.21*shape(a,1644,3555,2));a=np.tanh(a*3.)
  put(y,t,norm(a,-21.4))
 y=shape(y,163,7512)
 y=reverb(y,-7.9 if k!='move' else -10.1,2.494 if k!='move' else 1.484)
 return peak(y,-6.23)
@lru_cache(None)
def chatter():
 stems=[]
 for k in ['people','people_en']:
  x=voice(k)
  for i in range(5):stems.append(sig.resample_poly(x,100,[71,76,89,98,111][i]).astype('f'))
 return stems
def crowd(T):
 # No foreground dialogue. Multiple very short syllable fragments, voiced at different distances.
 y=np.zeros(n(T),'f');voices=chatter()
 for i in range(int(T*7)):
  j=R.integers(0,len(voices));v=voices[j]
  a=R.integers(0,len(v)-n(1.7));L=R.uniform(.382,1.485);z=v[a:a+n(L)].copy()
  if rms(z)<.005:continue
  z=fade(z,min(L*.3,.208),min(L*.34,.236))
  put(y,R.uniform(-.75,T),norm(z,R.uniform(-30,-21)))
 y=shape(y,178,2042,2)
 return norm(reverb(y,-2.91,1.88),-31.77)
def air(T):
 t=axis(T)
 h=norm(noise(T,52,311,)*.62+noise(T,233,1563)*.279+noise(T,1212,6492)*.069,-37)
 h+=gain(-47.4)*sine(t,99.866)+gain(-53.1)*sine(t,301.768)
 return h*(1+.089*sine(t,.163)+.063*sine(t,.336))
def footstep(style):
 t=axis(.322);q=np.zeros_like(t)
 f=[154,101,297][style]
 for a,w in [(.0,1.),(.094,.551)]:
  r=R.uniform(.91,1.13);h=tone(f*r,.195,[(1,-3,.026),(1.713,-5,.014),(2.847,-8,.013)],.002)
  h+=noise(.195,304,1935)*np.exp(-axis(.195)*48)*.287
  h+=noise(.195,1611,[5182,3295,7687][style])*np.exp(-axis(.195)*149)*[.55,.18,.87][style]
  put(q,a,fade(h,.001,.053)*w)
 put(q,.096,fade(noise(.167,608,3526),.043,.107),-29)
 return peak(q,0)
def steps(T):
 y=np.zeros(n(T),'f')
 for i in range(int(T/4.3)+1):
  s=R.uniform(-2,T);period=R.uniform(.408,.61);j=R.integers(0,3);dB=R.uniform(-29,-17)
  for k in range(13):
   offset=k*period+R.uniform(-.021,.021)
   put(y,s+offset,footstep(j),dB+R.uniform(-1.7,1.6)-10*np.log10(1+(.581*(k-6))**2))
 return reverb(y,-6.32,1.471)
def luggage(T):
 y=np.zeros(n(T),'f')
 for a in np.arange(3,T,16.791):
  t=axis(6.69);speed=1.378+R.uniform(-.181,.186)
  wheel=(.88+.13*sine(t,5.67*speed)+.043*sine(t,37.3))*noise(6.69,94,335)*.083
  wheel+=.027*noise(6.69,411,1487)
  for k in range(13):
   for off in [.0,.048,.194,.249]:
    q=tone(R.uniform(221,328),.175,[(1,0,.023),(1.779,-3,.013),(3.186,-6,.009)],.002)
    q+=noise(.175,472,3069)*np.exp(-axis(.175)*78)*.469
    put(wheel,k*.776/speed+off+R.uniform(-.01,.01),q,R.uniform(-14,-6))
  z=fade(wheel/(1+((t-3.83)/1.545)**2),.297,.49)
  put(y,a-1.36,peak(z,-19.911))
 return reverb(y,-8.62,1.319)
def hospitality(T):
 # Distinct ceramic ringing, steam wand, espresso burr grinder and the till.
 y=np.zeros(n(T),'f')
 for s in np.arange(.7,T,4.52):
  f=R.uniform(1140,1940)
  q=tone(f,.834,[(1,0,.118),(1.007,-3,.14),(1.691,-7,.093),(2.819,-15,.047)],.001)
  for j in range(3):
   put(y,s+.168*j+R.uniform(-.025,.025),peak(q,-19-j*4))
 for a in np.arange(4.53,T,19.56):
  t=axis(2.39)
  g=fade(.33*noise(2.39,170,1163)+.138*noise(2.39,936,4121)+.22*sweep(382-103*np.exp(-t*6)-71*np.exp((t-2.39)*9)+sine(t,19)*2.7),.166,.213)
  put(y,a,peak(g,-16.8))
  t=axis(3.073);z=fade((.86+.089*sine(t,7.31))*noise(3.073,1351,7729)+.577*noise(3.073,443,1676),.28,.68)
  put(y,a+4.713,peak(z,-21.8))
  put(y,a+9.77,fade(sine(axis(.131),1377),.016,.046),-25.91)
 return reverb(y,-6.81,1.489)
def belt(T):
 t=axis(T);q=air(T)
 q+=norm(noise(T,76,177)*(.93+.18*sine(t,2.443))+noise(T,255,537)*.26,-31.935)
 q+=sine(t,118.172)*gain(-41.79)+sine(t,557.551)*gain(-49)
 for i,a in enumerate(np.arange(.354,T,.522)):
  z=tone(92,.236,[(1,0,.061),(1.92,-9,.051),(3.731,-12,.031)],.004)
  z+=noise(.236,433,1580)*np.exp(-axis(.236)*61)*.50
  put(q,a,peak(z,-29.6+1.42*sin0(i)))
  if i%13==4:
   v=fade(noise(.389,63,226),.027,.331)
   put(q,a-.121,peak(v,-20.75))
 return reverb(q,-11.33,1.631)
def sin0(i):return np.sin(i*2.398)
def apron(T):
 t=axis(T)
 q=air(T)*1.194
 q+=norm(noise(T,59,194)+noise(T,245,2309)*.375+noise(T,2264,7401)*.195,-33.69)
 # Distant ground power and a passing small tug with a slowly changing engine speed.
 q+=sweep(335.86+.302*sine(t,.286))*gain(-46.33)
 q+=sweep(1011+.561*sine(t,.236))*gain(-49.92)
 for a in np.arange(.6,T,24.34):
  t=axis(17.11);r=1.867+.354*np.sin(t*.511)
  u=(t-9.671)*4.583;d=(7.415**2+u**2)**.5
  freq=(36.75+6.33*sine(t,.053)+3.55*sine(t,.166)-.431*u/d)
  z=sum(sweep(f*freq)*(1.182/f)**.847 for f in [1,2,3,4,5,7,8,10,14,17])
  z+=.591*noise(17.11,41,105)+.413*noise(17.11,172,721)+.174*noise(17.11,1022,3242)
  z+=.092*sweep(freq*26.52)
  put(q,a,peak(fade(z*7.415/d,.72,1.14),-16.176))
  put(q,a+9.338,peak(fade(noise(.862,804,4081),.081,.651),-23.47))
  for i in range(4):put(q,a+13.372+i*.906,fade(sine(axis(.369),966.313),.053,.072),-33.61)
 return q
def seam(x,T):
 N=n(T);k=len(x)-N;assert k>0 and k<N
 a=np.linspace(0,pi/2,k)
 p=x[:N].copy()
 p[:k]=x[N:]*np.cos(a)+p[:k]*np.sin(a)
 return p
def save(path,data):
 assert np.isfinite(data).all() and np.max(abs(data))<1
 write(str(path),SR,(np.clip(data,-1,1)*32767).round().astype('<i2'))
def jetway_audio():
 # Direct-drive wheel motor, roller noise, soft double pulse and a faint gearbox beat.
 # Its loop is conditional on the native JETWAY MOVING bool and feeds SoundAI.
 sec=13.68
 t=np.arange(n(sec),dtype='d')/SR
 random=np.random.default_rng(6405)
 def roll(lo,hi):
  raw=random.standard_normal(n(sec))
  a=shape(np.tile(raw,2),lo,hi,3)
  return norm(a[len(raw):],0)
 def fixed(f,mod,d):
  phase=round(sec*f)*t*(2*pi/sec)+d*sine(t,mod/sec)
  return np.sin(phase)
 q=norm((.89+.11*fixed(3.42,3,.211))*roll(52,196)+.402*roll(340,793)+.073*roll(971,4902),-31.32)
 pitch=.91+.072*fixed(.45,3,.123)
 for f,k,level in [(46,1,-38),(92,2,-35),(144,2,-40),(202,2,-43),(399,3,-46),(617,4,-42),(804,5,-48),(2011,5,-58)]:
  q+=pitch*fixed(f,15,k*.677)*gain(level)
 for i in range(8):
  st=.143+1.71*i
  for j in range(2):
   t0=axis(.227)
   z=fade(.831*sine(t0,918)+.13*sine(t0,1836)+.048*sine(t0,2754),.017,.054)
   put(q,st+.328*j,z,-23.275-j*2.138)
  put(q,st+.754,tone(146,.334,[(1,-7,.026),(1.557,-10,.052),(2.034,-21,.11)]),-25.71)
  put(q,st+1.559,tone(181,.402,[(1,-9,.042),(1.852,-11,.068)]),-29.54)
 save(OUT/'jetway.wav',q)
 return q
def compose():
 data={}
 def save_loop(k,s,T):
  x=seam(shape(s,38,10211,2),T)
  x=peak(x,-6.4) if np.max(abs(x))>gain(-6.4) else x
  save(OUT/(k+'.wav'),x)
  data[k]={'s':T,'peak_dBFS':round(float(20*np.log10(np.max(abs(x)))),2),'RMS_dBFS':round(float(20*np.log10(rms(x))),2)}
  print(k,data[k],flush=True)
 for k,T in [('hall',43.2),('cafe',37.49),('belt',31.11),('pier',48.64),('apron',49.57),('moving',32.76)]:
  n0=T+2.76
  u=n(n0)
  if k=='apron':s=apron(n0)
  elif k in ('belt','moving'):
   s=belt(n0)[:u]+.366*steps(n0)[:u]+.671*air(n0)
   if k=='belt':s+=.439*luggage(n0)[:u]
  else:
   s=air(n0)+crowd(n0)[:u]*(1.027 if k=='hall' else .87)+steps(n0)[:u]
   if k=='cafe':s+=hospitality(n0)[:u]
   else:s+=luggage(n0)[:u]
  save_loop(k,s,T)
 for k,sec,offset in [('welcome',122,6.23),('gates',143,20.811),('claim',134,41.91),('move',49,11.72)]:
  y=np.zeros(n(sec),'f');q=announcement(k)
  put(y,offset,q,-2.851 if k=='move' else -1.115)
  save_loop(k,np.pad(y,(0,n(1.1))),sec)
  data[k].update(start_s=offset,duration_s=round(len(q)/SR,3))
 Path('data/audio.json').write_text(json.dumps(data,indent=1))
def load(k):
 rate,x=read(OUT/(k+'.wav'));assert rate==SR and x.dtype==np.int16
 return x.astype('f')/32768
def preview():
 y=np.zeros(n(56),'f')
 for k,t,off,d,vol in [('hall',0,2,29.976,1),('welcome',0,4.9,30.,1),('pier',21.83,1,14,1),('cafe',29.01,2,15.293,1),('apron',41.46,4.4,14.54,1)]:
  x=load(k)[n(off):n(off)+n(d)]
  put(y,t,fade(x,.39 if not t else 1.381,1.621)*vol)
 save('views/CTU-audio-preview.wav',peak(y,-1.9))
 subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i','views/CTU-audio-preview.wav','-c:a','libmp3lame','-b:a','112k','views/CTU-audio-preview.mp3'],check=True)
if __name__=='__main__':
 compose();jetway_audio();preview()

