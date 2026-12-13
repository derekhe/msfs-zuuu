"""Procedural covered-deck passes, tyres and expansion joints. Local mono sources and a preview."""
from math import log10
from soundscape import *
import json
import soundscape as ss
def passby(speed,width,electric=False,key=0):
 sec=10.502;t=axis(sec);u=t-sec*.5
 x=u*speed+np.minimum(0,u)**2*.18
 d=np.hypot(x,width)
 radial=(speed+.36*np.minimum(0,u))*x/d
 doppler=343/(343+radial)
 env=(width/d)**1.38
 wheel=norm(noise(sec,163,1319),-22.36)+norm(noise(sec,1212,4898),-28.711)
 wheel*=1+.095*sine(t,speed/2.17)+.042*sine(t,speed/.49)+.056*noise(sec,2,12)
 if electric:
  base=(278+17.23*key+u*7.79+2.23*sine(t,.59))*doppler
  motor=norm(sweep(base)+.344*sweep(base*2.054)+.105*sweep(base*2.941),-33)
 else:
  base=(43.15+2.5*key+u*2.042+.661*sine(t,1.17)+.321*sine(t,3.89))*doppler
  motor=norm(sum(sweep(base*h)*(1/h)**.823 for h in (1,1.5,2,3,4,6,8,10,11.02))*(.71+np.tanh(u)*.092),-24.3)
 y=env*(wheel+motor+norm(noise(sec,64,184),-24.92))
 for axle in (0,2.854/speed):
  pos=sec*.5-.526+axle
  strike=tone(105,.319,[(1,0,.052),(1.62,-6,.042),(3.81,-7,.028)],.004)
  strike+=.33*noise(.319,170,2001)*np.exp(-axis(.319)*46)
  put(y,pos,peak(strike,-22.8 if not electric else -24.))
 fade(y,1.55,1.919)
 pan=.71*x/d
 return np.column_stack([y*np.sqrt(.5-.5*pan),y*np.sqrt(.5+.5*pan)])
def sound(T):
 sec=49.21 if T==1 else 46.03
 speed=5.2 if T==1 else 7.78
 n0=n(sec)
 a=np.zeros((n0,2),'f')
 for i,offset in enumerate(([3.72,14.1,21.88,31.4,40.31]if T==1 else [4.12,10.21,17.69,24.47,30.61,37.35,43.12])):
  y=passby(speed,(4.7,9.1,6.739,4.86,7.136)[i%5],i%3==1,i%4)
  a[(np.arange(len(y))+n(offset)-len(y)//2)%n0]+=y
 room=norm(noise(sec+3.8,91,433)+.355*noise(sec+3.8,654,1589),-37.21)
 bed=seam(room,sec)
 for i in [0,1]:
  # Reflections under a metal canopy and the glass facade.
  q=a[:,i].copy()
  for lag,db in [(.0356,-11.41),(.0547,-14.84),(.0746,-18.62),(.1194,-22.7),(.172,-26.71)]:
   a[:,i]+=np.roll(q,n(lag))*gain(db)
  a[:,i]+=bed
 b=norm(np.mean(a,axis=1),-32.12)
 assert np.max(abs(b))<.65
 return sec,a,b
def create():
 ss.R=np.random.default_rng(20261213)
 receipt=Path('data/audio.json')
 meta=json.loads(receipt.read_bytes())
 takes=[]
 for T in (1,2):
  sec,stereo,y=sound(T);k='overpass'+str(T)
  save(OUT/(k+'.wav'),y)
  meta[k]=dict(s=sec,peak_dBFS=round(20*log10(np.max(abs(y))),2),RMS_dBFS=round(20*log10(rms(y)),2))
  print(k,meta[k])
  takes.append(stereo[:n(10.)].copy())
 receipt.write_text(json.dumps(meta,indent=1))
 mix=np.zeros((n(18),2),'f')
 for j,t in enumerate(takes):
  for k in (0,1):t[:,k]=fade(t[:,k],1.59 if j else .529,1.847 if not j else .863)
  mix[n(8*j):n(8*j+10)]+=t
 save('work/departure-lanes.wav',peak(mix,-1.39))
if __name__=='__main__':
 create()

