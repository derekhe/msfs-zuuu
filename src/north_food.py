"""T1 public concourse, shop numbers per airport shopping guide.
Feng Si Niang derived from the two airport dining photos on DragonPass (CTU/r4229353).
The family restaurant, tea and convenience units use reconstructed stand-in interiors.
"""
from core import *
from public_food import shell,cooler,fast_table
from chengdu_dining import Unit
from cuisine import dishes,drinks
from shopfit import till
def cane(q,u,v,a):
 o=q.P(u,v,.016);a+=q.r
 def P(x,y,z):return pos(o,a,x,y,z)
 box('bentWood',P(0,0,.427),.466,.448,.059,a)
 box('bark',P(0,-.005,.463),.436,.418,.025,a)
 for s in [-1,1]:
  for d in [-1,1]:beam('bentWood',P(s*.226,d*.221,.008),P(s*.193,d*.175,.465),.036)
  beam('bentWood',P(s*.209,-.196,.224),P(s*.209,.196,.224),.03)
 # A continuous bentwood horseshoe and fan spindles give the photographed chair profile.
 rail=[]
 for j in range(10):
  ang=j*pi/9
  p=P(.284*cos(ang),.296*sin(ang)-.026,.752+.039*sin(ang))
  rail.append(p)
  beam('bentWood',P(.217*cos(ang),.224*sin(ang)-.018,.453),p,.024)
 arc('bentWood',rail,.039,.043)
def restaurant_table(q,u,v,i):
 B=q.B;P=q.P
 B('bentWood',u,v,.75,1.437,.788,.061)
 B('oak',u,v,.687,1.253,.631,.072)
 for s in (-1,1):
  for d in (-1,1):
   a=u+.368*s
   B('oiledOak',u+.614*s,v+.306*d,.348,.063,.065,.675)
   cane(q,a+.029*sin(i+s),v+d*(.701+.091*cos(i+d+s)),0 if d>0 else pi)
 B('oak',u-.54,v,.866,.198,.15,.183)
 B('ivory',u-.54,v-.019,.981,.137,.034,.074)
 for j in range(2):
  a=u-.345+.097*j
  cyl('lacquer' if j==1 else 'wine',*P(a,v,.782),.117,.041,8)
  cyl('trim',*P(a,v,.894),.023,.043,8)
 if i%3!=1:dishes(P,u+.124,v-.108,.782,q.r,2)
def pendant(q,x,y):
 h=2.317
 P=q.P
 cyl('lattice',*P(x,y,h+.368),q.h-h-.354,.012,6)
 cyl('gold',*P(x,y,h+.34),.089,.061,9)
 cyl('lamp',*P(x,y,h+.058),.167,.194,12,.087)
 cyl('reed',*P(x,y,h+.138),.219,.294,16,.093)
 cyl('reed',*P(x,y,h+.017),.127,.299,16,.294)
 for j in range(12):
  a=j*pi/6
  beam('oiledOak',P(x+.099*cos(a),y+.099*sin(a),h+.358),P(x+.31*cos(a),y+.31*sin(a),h+.149),.015)
 for z,r in [(0,.309),(.132,.307),(.357,.104)]:
  cyl('oiledOak',*P(x,y,h+z),.018,r,16,caps=False)
def soupbar():
 layer('S3 • Leshan beef • service pass',0)
 # ARR1-F-2E 141 square metres. The position and shop dimensions are a fit to the plan.
 q=Unit('T1-S3','冯四孃跷脚牛肉',(112.833,1318.643,.056),pi/2,17.625,8.,3.454)
 B=q.B;P=q.P;h=q.h
 shell(q,'lattice','bentWood')
 for j in range(126):
  B('walnutBar',-8.644+j*.138,-.457,h+.386,.046,.119,.831)
 for x in np.arange(-8.442,8.47,.227):B('lattice',x,3.902,h-.217,.096,7.806,.144)
 for y in [.37,3.871,6.442]:
  B('bronze',0,y,h-.305,17.233,.064,.045)
 for v in (.749,3.073,6.588):
  for u in np.arange(-8.04,8.23,2.363):q.light(u,v,h-.304)
 # Black grooved fascia. Shallow rounded returns on the two ends.
 B('lattice',0,-.507,h+.426,8.278,.063,.834)
 B('oldGold',0,-.413,h+.866,17.501,.068,.043)
 for j in [-1,1]:
  pts=[P(j*(4.107+.336*cos(t)),-.507,h+.043+.32*sin(t)) for t in np.linspace(pi,pi*1.5,8)]
  arc('lattice',pts,.13,.16)
  B('lattice',j*6.441,-.463,h+.147,4.78,.177,.485)
  B('oldGold',j*6.442,-.534,h+.34,4.733,.034,.031)
 q.txt('冯四孃',-1.525,-.555,3.905,2.575,.611,'neon','simkai',.045)
 q.txt('跷脚牛肉',1.838,-.555,3.905,3.513,.624,'neon','simkai',.045)
 q.txt('FENG  SI  NIANG',-1.531,-.567,3.509,1.509,.095,'neon','arialbd',0)
 tube('light',P(-3.432,-.569,3.907),P(-3.432,-.611,3.907),.344,28)
 tube('lattice',P(-3.432,-.615,3.907),P(-3.432,-.628,3.907),.303,28)
 q.txt('孃',-3.434,-.649,3.91,.481,.452,'neon','simkai',.013)
 for j,(x,name) in enumerate([(-4.95,'钵钵鸡'),(-.961,'跷脚牛肉'),(3.141,'担担面')]):
  B('lattice',x,.707,2.835,3.481,.179,.633)
  B('bronze',x,.608,2.835,3.467,.036,.587)
  B('lattice',x,.576,2.835,3.417,.074,.529)
  q.txt(name,x,.53,2.823,1.832,.356,'oldGold','simkai',.023)
 # Tiled soup kitchen. Separate steel sill, windows, counter and point of sale.
 B('marble',-.674,7.777,1.616,6.932,.221,3.199)
 q.sign('soup0',-.316,7.657,1.752,5.742,1.516,m='leshan')
 for k in range(5):B('trim',-3.159+k*1.42,7.61,1.771,.049,.072,1.568)
 for z in (.991,2.113,2.514):B('trim',-.317,7.599,z,5.728,.097,.054)
 B('oak',-.789,7.373,.473,7.153,.692,.912)
 B('marble',-.769,7.337,.972,7.279,.847,.097)
 B('shoplight',-.772,6.969,.883,7.016,.039,.036)
 B('lattice',-.779,7.633,2.887,7.167,.254,.557)
 q.txt('传统跷脚牛肉    舌尖上的乐山',-.768,7.483,2.911,6.573,.271,'oldGold','simkai',.012)
 B('oak',-3.576,6.863,.474,1.573,1.201,.909)
 B('marble',-3.576,6.822,.99,1.608,1.332,.077)
 till(P,B,-3.697,6.724,1.037,q.r)
 q.txt('收银台',-3.721,7.592,2.115,1.01,.231,'oldGold','simhei',.014)
 # Long serving bar returns at the shop front into a glazed takeaway case.
 B('oak',-5.312,4.149,.523,1.047,5.613,1.019)
 B('marble',-5.282,4.144,1.043,1.108,5.701,.111)
 B('shoplight',-4.765,4.128,.961,.045,5.643,.033)
 B('marble',-8.36,4.288,1.592,.341,6.859,3.084)
 q.sign('soup0',-8.166,4.029,1.667,6.14,1.444,pi/2,'leshan')
 B('steel',-7.836,4.166,.521,.739,5.915,1.016)
 for j in range(6):
  v=2.023+j*.75
  cyl('kettle',*P(-7.764,v,1.028),.425,.28,12)
  cyl('chrome',*P(-7.764,v,1.451),.083,.302,12,.102)
  cyl('rubber',*P(-7.764,v,1.532),.064,.067,8)
  for k in range(4):cyl('porcelain',*P(-5.194,v,1.103+.043*k),.061,.075,12,.12)
 B('lattice',-6.683,3.569,2.807,2.911,5.667,.736)
 q.sign('soup1',-6.668,.712,2.791,2.799,.672,m='leshanLit')
 q.sign('soup1',-5.21,3.559,2.781,5.568,.691,pi/2,'leshanLit')
 for a,k in enumerate('老汤现熬'):
  tube('oldGold',P(-5.256,1.497+a*.507,3.211),P(-5.186,1.497+a*.507,3.211),.146,14)
  q.txt(k,-5.175,1.497+a*.507,3.21,.204,.203,'lattice','simhei',0,pi/2)
 B('lattice',-6.559,.78,.517,3.438,1.012,.964)
 B('steel',-6.559,.774,1.001,3.481,1.071,.071)
 for z in [.924,1.231]:
  B('kettle',-6.559,.733,z,3.392,.954,.048)
  U,V,X,Y=atlas['soup3']
  plate('leshan',P(-6.559,.722,z+.026),3.309,.866,*axis(q.r),[(U,V),(X,V),(X,Y),(U,Y)])
  B('shoplight',-6.559,.364,z+.231,3.259,.034,.026)
 for s in [-1,1]:
  B('bal',-6.559+1.677*s,.771,1.22,.029,.916,.57)
  B('brushed',-6.559+1.684*s,.246,1.199,.057,.053,.516)
 B('displayGlaze',-6.559,.233,1.217,3.39,.038,.651)
 B('steel',-6.559,.731,1.544,3.471,1.094,.082)
 q.sign('soup3',-6.559,.254,.491,3.341,.747,m='leshanLit')
 q.txt('乐山卤味',-6.536,.234,.477,1.833,.327,'neon','simkai',.012)
 layer('S3 • Cane chairs, lanterns and Leshan panorama',0)
 q.sign('soup2',5.656,7.807,2.153,5.817,1.487,m='leshanLit')
 B('oiledOak',5.617,7.482,.416,5.747,.759,.826)
 B('oxblood',5.617,7.213,.512,5.712,.69,.111)
 B('eggshell',5.614,7.123,.993,5.707,.068,.043)
 for i,x in enumerate((-1.816,.807,3.557,6.524)):
  for j,y in enumerate((1.792,4.824)):
   restaurant_table(q,x,y,2*i+j)
   pendant(q,x,y)
 for u in [-2.446,1.317]:pendant(q,u,6.574)
 for u in [2.615,8.007]:q.pot(u,.388,.353)
def chicken():
 from mezzanine import fast_counters,order_pad
 layer('S2 • Southern arrivals / chicken restaurant',0)
 q=Unit('T1-S2','肯德基',(117.448,1265.631,.048),-pi/2,17.473,12.541,3.472)
 B=q.B;P=q.P
 shell(q,'sunred','wood',True)
 B('lightwall',0,-.477,3.849,9.344,.092,.799)
 q.txt('KFC',-1.396,-.538,3.868,2.246,.593,'sunred','arialbd',.041)
 q.txt('肯德基',1.391,-.535,3.891,2.297,.536,'sunred','simhei',.031)
 for s in [-1,1]:
  for j in range(4):B('ivory',s*(5.138+j*.943),-.458,3.843,.384,.062,.764)
 for j in range(8):
  u=-7.341+j*2.069
  B('wood',u,6.139,3.339,.318,12.257,.126)
  for v in (2.277,5.647,8.78):q.light(u,v,3.237)
 fast_counters(q,0,9.245,10.342)
 for j in range(3):order_pad(q,(j-1)*1.293,3.716,j)
 for s in [-1,1]:
  for k in range(4):
   fast_table(q,s*5.919,1.483+k*2.017,k+int(s>0))
   q.pendulum(s*5.919,1.483+k*2.017,2.399,'sunred' if k%2 else 'ivory',1.113)
   u=8.394*s;v=1.497+k*2.166
   q.sign('Fast'+str(k),u,v,1.977,1.445,1.443,-s*pi/2,'fastmenu')
  cooler(q,s*6.849,11.352,3)
  q.pot(s*3.226,.335,.353)
def tea():
 layer('S5 • Tea kiosk',0)
 q=Unit('T1-S5','茶百道',(110.378,1395.751,.052),pi/2,6.826,5.867,3.376)
 B=q.B;P=q.P
 shell(q,'ivory','porcelain')
 q.sign('northTea0',-1.556,-.453,3.751,.744,.754,m='northLED')
 q.txt('茶百道',-.061,-.483,3.782,1.737,.397,'blue','simhei')
 q.txt('CHA PANDA',1.539,-.48,3.757,1.311,.224,'blue','arialbd')
 for j in [-1,1]:B('blue',j*2.82,-.482,3.739,.794,.079,.093)
 B('porcelain',0,1.078,.589,6.129,1.013,1.103)
 B('blue',0,.586,.366,6.093,.081,.334)
 B('steel',0,1.076,1.134,6.168,1.072,.092)
 B('lamp',0,.558,1.046,6.023,.029,.039)
 B('brushed',0,4.912,.529,6.047,.914,.992)
 for i in range(5):
  x=(i-2)*1.175
  B('ink',x,1.434,2.681,1.171,.143,.914)
  if i==2:q.sign('teaMenu',x,1.354,2.695,1.099,.816,0,'sign')
  else:
   idx=i if i<2 else i-1
   q.sign('bubble'+str(idx),x,1.354,2.697,1.099,.821,0,'milkLED')
   B('blue',x,1.339,2.383,1.096,.021,.179)
   q.txt(['茉莉奶绿','西瓜波波','青柠茉莉','杨枝甘露'][idx],x,1.318,2.386,.694,.122,'ivory','simhei',0)
  B('steel',x,4.666,1.452,.673,.622,.892)
  B('trim',x,4.346,1.417,.504,.112,.516)
  cyl('chrome',*P(x,4.633,1.895),.371,.268,12,.226)
  B('aqua',x,4.271,1.633,.247,.041,.081)
  drinks(P,x-.152,4.033,1.023,q.r)
 for i in range(8):
  x=-.619+i*.209
  for k in range(4):
   cyl('ivory',*P(x,1.102,1.184+k*.061),.158,.054,9,.071)
   cyl('blue',*P(x,1.102,1.244+k*.061),.046,.063,9,.066)
 for s in [-1,1]:
  q.pendulum(s*2.679,.216,2.261,'porcelain',.913)
  till(P,B,s*1.687,1.068,1.195,q.r)
def mart():
 layer('S8 • FamilyMart / arrivals',0)
 q=Unit('T1-S8','全家便利店',(110.378,1403.957,.046),pi/2,9.518,5.867,3.376)
 B=q.B;P=q.P
 shell(q,'ivory','porcelain',True)
 for z,c in [(4.096,'forest'),(3.479,'blue')]:
  B(c,0,-.477,z,9.431,.033,.143)
 q.txt('FamilyMart',-.974,-.511,3.784,3.101,.352,'blue','arialbd')
 q.txt('全 家',1.516,-.503,3.782,1.305,.372,'blue','simhei')
 cooler(q,0,5.16,9)
 for j in range(3):
  x=2.936-1.338*j
  B('ivory',x,2.557,.839,.636,2.897,1.617)
  for s in [-1,1]:
   for k in range(4):
    z=.211+.344*k
    B('frame',x+.301*s,2.579,z,.41,2.913,.059)
    B('forest',x+.509*s,2.579,z,.026,2.907,.059)
    for h in range(2):
     q.sign('snacks'+str((h+k+j+s)%5),x+.459*s,1.853+h*1.439,z+.168,1.423,.287,s*pi/2,'foodShop')
   B('lamp',x+s*.346,2.581,1.613,.064,2.833,.046)
  B('steel',x,2.577,1.661,1.014,2.911,.052)
  q.sign('northTea1',x,1.089,1.369,.541,.481,m='northLED')
 B('ivory',-2.681,1.931,.564,3.157,.799,1.051)
 B('wood',-2.681,1.931,1.123,3.254,.869,.081)
 B('forest',-2.681,1.521,.743,3.115,.048,.105)
 till(P,B,-2.551,1.931,1.182,q.r)
 drinks(P,-3.782,1.717,1.173,q.r)
def make():
 soupbar();chicken();tea();mart()

