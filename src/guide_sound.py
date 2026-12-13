"""Review film: original interior monitoring mix, deliberately not a cockpit override."""
from soundscape import *
def mix():
 r=json.loads(Path('work/guidance/approach109.json').read_bytes())
 T=len(r)/24;t=axis(T)
 v=np.interp(t,np.arange(len(r))/24,[p['speed'] for p in r])
 s=np.interp(t,np.arange(len(r))/24,[p['dist'] for p in r])
 roll=noise(T,28,112)*.76+noise(T,62,284)*.24
 rumble=roll*(v/v.max())**.85
 amb=norm(shape(np.resize(load('apron'),len(t)),55,1290),-32)
 # Low engine idle, air behind the glareshield, discrete pavement joints.
 rotor=62.7+.16*np.sin(t*1.2)+.48*np.sin(.48*t)
 a=rumble*gain(-27)+amb+sweep(rotor)*gain(-32)+sweep(2.028*rotor)*gain(-37)
 a+=sweep(9.763*rotor)*gain(-46)+sweep(10.778*rotor)*gain(-52)
 a+=noise(T,72,375)*gain(-33)+noise(T,190,2030)*gain(-39)
 for ds in [17.5,12.5,7.5,2.5]:
  i=int(np.argmin(abs(s-ds)))
  q=axis(.396)
  put(a,i/SR,(noise(.396,41,141)*.55+noise(.396,146,780)*.081)*np.exp(-q*27)*np.minimum(1,490*q),-23)
 q=axis(1.25)
 put(a,12.436,fade(noise(1.25,560,2250)+.31*noise(1.25,2275,3840),.515,.462),-38)
 tick=axis(.176)
 for off in [13.82,13.872,14.14]:
  put(a,off,fade((noise(.176,263,1512)*.54+noise(.176,56,196))*np.exp(-tick*63),.002,.085),-23)
 chans=[]
 for d in [-1,1]:
  side=noise(T,124,1997)*gain(-40)+d*amb*.146
  chans.append(fade(a+side,.51,.91))
 pair=np.stack(chans,axis=1)
 pair=norm(pair,-21)
 if abs(pair).max()>.88:pair=peak(pair,-1.2)
 save('work/vdgs17-mix.wav',pair)
 print('Pilot monitor',T,'s',round(20*np.log10(rms(pair)),1),'dB rms')
if __name__=='__main__':mix()
