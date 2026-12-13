"""Original low-level sounds for ground floor shops and meeting area.
Positioned external ambience only. No simulated flight, cockpit or ATC calls.
"""
import soundscape as ss
from soundscape import SR,OUT,save,fade,rms,peak,norm,noise,shape,air,crowd,steps,luggage,reverb,axis,put,sine,sweep,seam,gain,tone,n,load
from pathlib import Path
import numpy as np,json,subprocess
from scipy.io.wavfile import write

def base(t,murmur,foot):
 a=air(t)*.795
 a+=crowd(t)[:len(a)]*murmur+steps(t)[:len(a)]*foot
 return a
def doors(T):
 # A pushcart rolls over the three metal threshold strips. Variable axle spacing.
 y=np.zeros(n(T),'f')
 for i,at in enumerate([1.18,10.728,24.864,36.438,53.193]):
  v=ss.R.uniform(.883,1.546)
  t=axis(5.849)
  w=(1.68/(1.87+(v*(t-2.56))**2))**.772
  x=.42*noise(5.849,85,268)+.213*noise(5.849,275,1021)+.053*noise(5.849,1621,4851)
  x*=w*(1+.158*sine(t,5.674*v)+.084*sine(t,v*9.08))
  for j in range(2):
   h=ss.R.uniform(689,1113)
   ringing=tone(h,.292,[(1,0,.061),(2.033,-3.44,.044),(3.347,-12,.036)],.001)
   for p in (0,.172,.639,.85):
    a=1.394+j*1.979/v+p/v
    kick=tone(ss.R.uniform(121,177),.221,[(1,0,.039),(2.016,-3,.032),(5.258,-7,.024)],.002)
    put(x,a,peak(kick,4.344));put(x,a+.017,ringing,ss.R.uniform(-9,0))
    put(x,a+.021,peak(fade(noise(.105,320,1632),.003,.084),.182))
  put(y,at+.065,peak(fade(x,.39,.44),-18.57))
  # Motor easing up, runner hiss, outside air drifting in and a cushioned stop.
  for k in range(2):
   d=1.484+.347*k+.057*ss.R.normal()
   t=axis(d);speed=np.maximum(0,np.minimum(1,np.minimum(t/.345,(d-t)/.503)))
   z=shape(noise(d,43,317)*.495+noise(d,307,1906)*.143,46,2585)
   z+=.164*sweep(143+219*speed+.815*sine(t,8.413))
   z+=.067*sweep(284+439*speed+.963*sine(t,16.822))
   at2=at+(-.54 if not k else 4.546+(i%3)*.829)
   put(y,at2,peak(fade(z*speed,.189,.168),-21.59))
   put(y,at2+d-.126,peak(tone(77,.478,[(1,0,.087),(1.811,-3,.061),(3.936,-9,.093)],.004),-22.57))
  put(y,at+.328,peak(fade(noise(5.74,58,842)+.281*noise(5.74,912,2538),1.156,1.36),-26.73))
 return base(T,.643,.626)+reverb(y,-7.87,1.533,112,4309)[:len(y)]

def market(T):
 # Refrigerator and fan. At the payment desk, three short, uneven sets of scans,
 # rustle of a paper bag, then faint receipt rollers running up and stopping.
 t=axis(T);q=air(T)*.91
 q+=gain(-46.1)*sweep(96.31+.195*sine(t,.185))+.071*noise(T,74,186)*gain(-16.654)
 y=np.zeros(n(T),'f')
 for i,start in enumerate([1.78,19.9,34.18,49.478]):
  for j in range([2,1,3,1][i]):
   d=.074+ss.R.uniform(0,.022);t=axis(d)
   a=start+1.129*j+ss.R.uniform(-.135,.193)
   put(y,a,fade(sine(t,1946.57)+.162*sine(t,3893.135),.007,.019),-24.36)
   put(y,a+.413,peak(fade(noise(.239,119,443),.043,.184),-21.989))
   for k in range(7):
    f=ss.R.uniform(.052,.213)
    put(y,a-.35+.098*k,peak(fade(noise(f,488,6431),f*.31,f*.529),ss.R.uniform(-36.28,-28.79)))
  t=axis(.662)
  p=(.607+.24*sine(t,25.429))*noise(.662,282,1643)+.456*sweep(523+26*sine(t,25.429))+.365*noise(.662,1526,3947)
  put(y,a+1.674,peak(fade(p,.045,.18),-24.62))
  put(y,a+2.217,peak(tone(132,.166,[(1,0,.038),(3.71,-3,.024),(8.14,-6,.012)],.002),-20.11))
 return q+reverb(y,-9.443,1.274)[:len(y)]+.503*crowd(T)[:len(q)]
def noodle(T):
 # Kitchen hood, porcelain bowls, soft wooden sticks, water and wok.
 y=np.zeros(n(T),'f')
 for i,start in enumerate([.526,3.91,10.317,17.83,22.067,32.27,37.61,42.273,51.06]):
  f=ss.R.uniform(683,1091)
  for j in range(2+i%2):
   ring=tone(f,.923,[(1,0,.148),(1.005,-3,.136),(2.08,-8,.091),(3.134,-12,.059),(4.822,-20,.073)],.00132)
   at=start+j*.152+ss.R.uniform(-.008,.013)
   put(y,at,peak(ring,-20.968-3.07*j))
   if not j:put(y,at-.008,peak(fade(noise(.287,70,226),.003,.244),-22.417))
  for k in range(6):
   a=start+1.251+.243*k+ss.R.uniform(-.029,.018)
   stick=tone(389+ss.R.uniform(-48,33),.182,[(1,0,.041),(3.31,-3.11,.029),(6.579,-5,.019)],.003)
   put(y,a,peak(stick,ss.R.uniform(-31.34,-24.32)))
 for i,at in enumerate((3.752,16.187,32.911,43.599)):
  d=ss.R.uniform(2.43,4.376);t=axis(d)
  z=fade((noise(d,821,6383)+.831*noise(d,293,1462))*(1+.13*sine(t,4.83)+.067*sine(t,11.911)),.234,.843)
  for k in range(46):
   h=ss.R.uniform(.023,.091)
   put(z,ss.R.uniform(0,d-.16),peak(fade(noise(h,2196,7871),h*.18,h*.739),ss.R.uniform(-3.7,6.1)))
  put(y,at,peak(z,-21.68))
 y+=norm(noise(T,76,513)+.381*noise(T,583,2037),-39.1)
 return base(T,.829,.469)+reverb(y,-7.861,1.283)[:len(y)]
def preview():
 # A walk from the street to the door and the dining area. Azimuth moves with
 # listener position, with head shadow and an interaural delay approximated at 24k.
 t=axis(41.75);a=np.zeros((len(t),2),'f')
 for k,u,v,rate,f,side,g in [
  ('curb',-1.68,8.62,.731,2.24,1,.889),('threshold',5.78,1.72,1.247,.978,-1,1.31),
  ('market',14.663,2.534,1.028,1.911,1,1.239),('noodle',25.072,3.219,1.094,2.643,1,1.015),('cafe',36.667,8.528,1.161,2.45,-1,.861)]:
  wave=load(k)
  x=(t-u)*rate;d=np.sqrt(x*x+f*f);pan=side*f/d
  for i,s in enumerate((-1,1)):
   lag=(d-.106*pan*s)/343.
   w=np.interp(((t-u+v-lag)*SR)%len(wave),np.arange(len(wave)),wave,period=len(wave))
   hi=np.maximum(0,-pan*s)*.501
   a[:,i]+=(w*(1-hi)+shape(w,0,1493)*hi)*np.sqrt(.925+.618*pan*s)*(g*f/d)**1.239
 for i in (0,1):a[:,i]=fade(a[:,i],.746,1.328)
 a=peak(a,-2.13)
 write('work/shops-mix.wav',SR,(a*32767).round().astype('<i2'))
 subprocess.run(['ffmpeg','-y','-v','error','-i','work/shops-mix.wav','-codec:a','libmp3lame','-b:a','192k','views/CTU-T2-shops.mp3'],check=True)
def run():
 meta=Path('data/audio.json');m=json.loads(meta.read_bytes())
 for i,(k,sec,fn,level) in enumerate([('threshold',62.341,doors,-33.9),('market',54.7,market,-36.854),('noodle',52.511,noodle,-32.567)]):
  ss.R=np.random.default_rng(498661+i)
  y=norm(seam(shape(fn(sec+3.586),43,9861,2),sec),level)
  if np.max(abs(y))>gain(-8.3):y=peak(y,-8.3)
  save(OUT/(k+'.wav'),y)
  assert abs(float(y[-1]-y[0]))<.029
  m[k]={'s':sec,'peak_dBFS':round(float(20*np.log10(np.max(abs(y)))),2),'RMS_dBFS':round(float(20*np.log10(rms(y))),2)}
  print(k,m[k])
 meta.write_text(json.dumps(m,indent=1))
 preview()
if __name__=='__main__':run()
