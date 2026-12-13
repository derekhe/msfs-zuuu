"""A passenger-eye film of T1. Keys from casepath and peoplemover are present on the rig."""
from movie import setup
SHOTS=[
 ('成都双流 · 国际到达','ZUUU    /    T1   •   BLENDER',96,23,(57.517,1732.137,1.61),(57.484,1728.715,1.542),(62.482,1724.848,1.577),(62.262,1722.551,1.603),False,1),
 ('云锦风华','T1    /    SHU BROCADE',96,21,(59.721,1711.027,1.669),(59.616,1706.523,1.628),(59.161,1697.119,1.704),(58.643,1691.13,1.616),False,97),
 ('自动步道','T1    /    ARRIVAL WALK',84,22,(57.156,1696.552,1.289),(57.202,1695.431,1.537),(57.222,1693.891,.703),(57.119,1689.937,1.29),False,193),
 ('织机上的成都','T1    /    THE LOOM',96,25,(56.965,1620.903,1.621),(56.828,1618.271,1.688),(62.333,1616.819,1.524),(62.471,1615.932,1.502),False,277),
 ('锦衣华裳','T1    /    CONTEMPORARY SILK',96,25,(57.388,1596.233,1.488),(57.568,1592.225,1.424),(61.798,1593.416,1.369),(61.721,1594.12,1.329),False,373),
 ('行李提取','T1    /    BELT 02',108,24,(70.428,1510.846,1.719),(73.172,1512.09,1.595),(84.292,1518.07,2.264),(82.164,1517.883,1.89),False,14),
 ('弯道上的行李箱','T1    /    RECLAIM',96,29,(74.748,1514.463,1.677),(77.462,1512.861,1.323),(79.771,1516.187,1.21),(81.814,1515.303,1.162),False,31),
 ('国际及地区接机口','T1    /    ARRIVALS 01',96,25,(118.12,1490.191,1.615),(117.784,1495.908,1.568),(104.143,1496.401,2.23),(104.503,1497.677,2.441),False,13),
 ('六号门旁的川味','T1    /    LESHAN BEEF',96,21,(121.417,1313.664,1.764),(119.149,1317.969,1.596),(112.661,1317.644,1.916),(112.727,1318.046,1.923),False,187),
 ('抵达成都','T1    /    DINNER AT DUSK',96,22,(114.018,1321.325,1.617),(112.281,1319.998,1.462),(106.881,1318.873,1.683),(107.222,1318.59,1.572),True,42)]
def film(root,day,night,rig,args):setup(root,day,night,rig,args,'silk16',SHOTS,1440,15)
def sound():
 from soundscape import SR,n,load,save,steps,luggage,peak,fade
 import numpy as np
 import subprocess
 t=sum(s[2]for s in SHOTS)/24
 assert t==40
 u=np.arange(n(t))/SR
 def gain(v):
  return np.interp(u,[0,4,7.9,10.2,12.5,18.8,20.4,25,28,31,32.6,40],v)
 w=steps(t+1);l=luggage(t+1)
 y=[]
 for i in range(2):
  def stem(k,start=0,lag=197):
   # Keep all spoken samples centred. Shift the local ambience between channels.
   return np.resize(np.roll(load(k),-n(start)+i*lag),n(t))
  b=stem('silkhall',1.81,168)*gain([.73,.728,.825,.481,.724,.661,.052,0,0,0,0,0])
  b+=stem('tread',0,51)*gain([0,.09,.613,.901,.291,.245,.013,0,0,0,0,0])*(1.124-.399*i)
  b+=stem('move',1.256,0)*gain([0,0,.1,.519,.546,.61,.579,.151,0,0,0,0])
  b+=stem('belt',4.11,58)*gain([0,0,0,0,0,.011,.637,.718,.741,.129,0,0])*(.939+.114*i)
  b+=stem('hall',2.25,281)*gain([.07,.092,.024,.066,.047,.078,.229,.273,.368,.411,.252,.106])
  b+=stem('noodle',6.691,121)*gain([0,0,0,0,0,0,0,0,0,.096,.522,.907])
  b+=w[i*48:i*48+n(t)]*gain([.247,.327,.214,.068,.049,.152,.396,.212,.132,.328,.198,.069])
  b+=l[i*66:i*66+n(t)]*gain([.113,.106,.084,.042,.031,.054,.25,.221,.327,.291,.083,0])
  y.append(fade(b,.494,1.008))
 save('work/silk16-mix.wav',peak(np.column_stack(y),-1.84))
 subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','work/silk16-mix.wav','-c:a','libmp3lame','-b:a','160k','views/T1-Arrivals-mix.mp3'],check=True)
 print('T1 Silk Gallery |',t,'seconds',SR,'Hz stereo')
if __name__=='__main__':sound()
