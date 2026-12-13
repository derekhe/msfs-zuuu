"""A-S-1 money exchange, local gifts and seating near the international lounge."""
from core import *
from international import Unit,show,sign,till,shell,lightbox,flacon,EXCHANGE,LOCAL,LOUNGE
def exchange():
 q=Unit('A-S-1','货币兑换',EXCHANGE,0,4,3,3.16);P=q.P;B=q.B
 layer('A-S-1 • 12 m² | currency',0)
 shell(q,'dfTeal','dfWhite','plazaGranite')
 for s in (-1,1):
  B('dfTeal',s*1.939,.108,1.409,.179,.392,2.929)
  B('dfBrass',s*1.854,-.084,1.41,.033,.056,2.882)
  B('dfMilk',s*1.916,-.109,1.447,.033,.027,2.896)
  B('dfBrass',0,-.087,2.897+s*.348,4.06,.075,.046)
 for s in [-1,1]:
  D=q.r+pi*.5*s
  sign('changeDesk',P(s*2.008,1.576,2.337),2.473,.507,D,0,'dfLetters')
 B('dfTeal',0,.152,2.919,4.068,.659,.724,1)
 sign('changeDesk',P(0,-.185,2.921),3.623,.677,0,0,'dfLetters')
 B('dfTeal',0,1.144,.561,3.779,.739,1.077)
 B('dfBrass',0,.766,.169,3.789,.036,.097)
 B('dfWhite',0,1.125,1.116,3.799,.824,.081)
 B('dfBlack',-1.313,.645,1.607,.964,.249,1.798)
 sign('exchangeBoard',P(-1.313,.514,1.624),.909,1.654,0,0,'dfLetters')
 B('dfTeal',-1.313,.752,.625,1.027,.126,.282)
 B('dfBrass',-1.309,.502,.754,.965,.051,.027)
 for j in range(2):
  x=-.073+1.313*j
  B('shop',x,1.152,1.915,1.272,.035,1.232)
  for s in (-1,1):B('dfBrass',x+.649*s,1.159,1.869,.042,.053,1.359)
  B('dfTeal',x,1.161,2.393,1.274,.075,.213)
  q.txt('EXCHANGE  0'+str(j+1),x,1.106,2.396,.903,.084,'dfMilk','arialbd',.009)
  B('brushed',x,.941,1.165,.431,.396,.022)
  B('rubber',x,.925,1.181,.371,.238,.014)
  B('dfTeal',x+.406,.883,1.219,.154,.133,.141)
  till(P,B,x-.218,1.487,1.154,q.r)
  cyl('dfBlack',*P(x,1.986,.062),.404,.073,8)
  B('leather',x,2.004,.552,.576,.523,.172)
  B('leather',x,2.235,.856,.559,.098,.598)
  q.light(x,1.343)
  cyl('steel',*P(x+.318,.837,1.166),.233,.011,6)
  cyl('rubber',*P(x+.318,.837,1.389),.044,.022,7)
 B('dfWhite',.562,.754,.641,2.404,.029,.782)
 q.txt('外 币 兑 换',.589,.721,.763,1.463,.226,'dfTeal','simhei')
 q.txt('EXCHANGE',.589,.718,.461,1.511,.149,'dfBrass','arialbd')
 for x in [.107,1.396]:B('yellow',x,-.667,.03,.871,.09,.012)
 for s in [-1,1]:
  for i in (0,1):
   p=P(.293+1.429*s,-.476-i*1.612,.018)
   cyl('brushed',*p,.062,.172,9)
   cyl('chrome',*p,.969,.039,8)
   cyl('dfTeal',*add(p,(0,0,.878)),.101,.046,8)
  B('dfTeal',.293+s*1.429,-1.282,.948,.016,1.625,.076)
def local():
 q=Unit('A-R-3','巴蜀特产',LOCAL,0,11.482,8.317,3.62);B=q.B;P=q.P
 layer('A • 巴蜀特产 | Chengdu gifts',0)
 shell(q,'oiledOak','dfWhite','wood')
 B('dfCherry',0,.003,3.346,11.593,.714,.772,1)
 B('dfBrass',0,-.354,3.712,11.61,.067,.04)
 B('dfMilk',0,-.377,2.979,11.608,.069,.054)
 q.txt('巴 蜀 特 产',0,-.407,3.455,3.937,.369,'oldGold','simkai',.051)
 q.txt('SICHUAN SPECIALITIES',0,-.399,3.129,2.876,.119,'dfMilk','arialbd')
 for s in (-1,1):
  for i in range(14):
   x=s*(2.41+.227*i)
   B('bentWood',x,-.338,3.389,.083,.094,.648)
  B('dfCherry',s*5.508,.152,1.491,.429,.664,3.072)
  B('dfBrass',s*5.508,-.194,1.526,.292,.041,2.789)
  lightbox(q,'poster'+str(6+int(s>0)),s*4.803,-.059,1.65,1.104,1.299,mat='postLight')
  B('dfCherry',s*4.831,.145,.477,1.206,.563,.956)
  B('dfCherry',s*4.831,.149,2.71,1.206,.541,.665)
  for j in range(2):
   X=s*5.467;Y=2.491+3.417*j;r=q.r-s*pi*.5
   show('Marketwall'if s>0 else 'Pandawall',P(X,Y,1.593),3.419,2.231,r,0,'merchandise')
   for k in range(5):B('oiledOak',X-s*.083,Y,.482+k*.547,.221,3.42,.039)
  show('Shop',P(s*2.655,8.051,1.618),5.313,2.793,0,0,'shelves')
  for k in (-1,0,1):
   for i in range(3):q.light(2.593*s+.913*k,1.61+i*2.217)
  B('dfMilk',s*4.712,4.091,3.513,.056,8.026,.049)
 for s in [-1,1]:
  B('dfCherry',s*5.823,4.094,1.803,.216,8.194,3.605)
  for i in range(26):B('bentWood',s*5.94,.216+i*.307,1.803,.064,.061,3.492)
  for i,key in enumerate(['poster7','poster6','poster4']):
   lightbox(q,key,6.011*s,1.524+2.476*i,1.891,1.758,1.879,angle=pi*.5*s,mat='postLight',trim='dfBrass')
 for x in [-3.196,0,3.146]:
  for j in (0,1):
   y=2.362+j*3.352
   B('dfCherry',x,y,.514,1.853,1.244,.977);B('wood',x,y,1.061,2.022,1.287,.142)
   for t in (-1,1):show('Shop',P(x,y+.631*t,.543),1.731,.746,0 if t<0 else pi,0,'shelves')
   for a in range(5):
    for b in range(3):
     color=['dfRed','ivory','wine','pine','dfCherry','dfHoney'][(a//2+j*2+int(abs(x)))%6]
     u=x+(a-2)*.355;v=y+(b-1)*.357
     B(color,u,v,1.296+.034*b,.308,.272,.313+.068*b)
     B('dfBrass',u,v-.141,1.297,.028,.015,.319+.068*b)
     B('dfBrass',u,v-.141,1.309,.309,.017,.021)
 B('dfCherry',-2.989,.224,.532,2.015,.744,1.014)
 B('porcelain',-2.989,.214,1.067,2.094,.781,.073)
 till(P,B,-3.274,.153,1.108,0)
def lounge():
 from shopfit import chair
 q=Unit('A-VIP','头等舱休息室',LOUNGE,pi,23.218,9.773,3.807)
 B=q.B;P=q.P
 layer('A • Lounge | hot buffet and tasting',0)
 shell(q,'bentWood','pearl','carpet')
 # Warm brass reveals on the smoked glass partition.
 for s in [-1,1]:
  B('dfCherry',6.827*s,.122,1.884,9.582,.239,3.747,1)
  B('faGlass',6.852*s,-.022,1.949,9.294,.088,2.832)
  for i in range(33):B('bentWood',s*(2.201+i*.289),-.117,1.956,.051,.202,3.126)
  B('dfBrass',s*2.074,.091,1.933,.126,.557,3.827)
  B('dfMilk',s*2.003,-.178,1.855,.034,.084,3.737)
  B('dfPewter',s*6.837,.12,3.46,9.633,.542,.6)
 B('dfPewter',0,.061,3.378,4.863,.679,.889)
 sign('dfLounge',P(0,-.292,3.367),4.413,.856,pi,0,'dfLetters')
 B('oiledOak',1.626,2.549,.578,2.796,.907,1.109)
 B('dfWhite',1.61,2.512,1.172,2.917,.997,.098)
 B('dfBrass',1.601,2.036,.208,2.812,.083,.076)
 till(P,B,1.761,2.555,1.224,pi)
 for s in (-1,1):
  B('dfMilk',s*6.367,4.81,3.773,9.398,.076,.064)
  for i in range(4):
   for j in range(3):q.light(s*(2.383+2.413*i),1.616+j*3.113,3.701)
 def arm(x,y,a,m):
  def piece(c,u,v,z,w,d,h):box(c,pos(P(x,y,0),q.r+a,u,v,z),w,d,h,q.r+a)
  piece('dfPewter',0,0,.186,.766,.752,.194)
  piece(m,0,.026,.389,.967,.941,.212)
  piece(m,0,.371,.721,.993,.233,.723)
  for s in [-1,1]:
   piece(m,s*.449,.03,.631,.156,.891,.295)
   piece('bentWood',s*.453,.024,.793,.141,.811,.044)
  piece('dfHoney' if m=='leather'else 'dfCherry',0,.212,.61,.531,.176,.223)
  # Upholstered head roll, stitched back, metal feet.
  beam('dfBrass',pos(P(x,y,0),q.r+a,-.456,.251,.94),pos(P(x,y,0),q.r+a,.456,.251,.94),.009,.013)
  tube(m,pos(P(x,y,0),q.r+a,-.486,.377,1.034),pos(P(x,y,0),q.r+a,.486,.377,1.034),.117,10,l=0)
  for s in [-1,1]:
   for k in [-1,1]:cyl('dfBrass',*pos(P(x,y,0),q.r+a,.331*s,.327*k,.017),.116,.039,7,l=0)
  tube(m,pos(P(x,y,0),q.r+a,-.474,-.389,.422),pos(P(x,y,0),q.r+a,.474,-.389,.422),.078,9,l=0)
 # Framed silk panels, planters and low skirting light, walls kept clear of the lounge entrance.
 for x in [-11.384,11.384]:
  s=1 if x>0 else -1
  B('dfBrass',x,4.817,2.146,.126,9.436,2.434)
  for j in range(4):
   B('dfCherry',x-s*.065,1.452+2.188*j,2.138,.084,2.103,2.302)
   lightbox(q,'poster'+str((5-j)%6),x-s*.147,1.452+2.188*j,2.146,1.866,1.955,-s*pi/2,'postLight','dfBrass')
  B('dfMilk',x,4.821,.212,.139,9.427,.054)
  for j in range(12):B('dfPewter',x, .843+j*.725,3.481,.109,.075,.329)
 B('dfMilk',0,9.279,3.595,22.719,.066,.045)
 B('dfCherry',0,9.41,3.684,22.946,.186,.082)
 B('dfPewter',0,9.437,.227,22.817,.139,.436)
 for pidx in range(3):
  a=-10.694+3.522*pidx
  B('lattice',a,8.542,.316,1.49,.622,.605)
  B('dfBrass',a,8.542,.63,1.559,.656,.063)
  for v in range(9):
   u=a+.13*(v-4)
   for i in range(4):
    o=P(u,8.552,.643)
    tip=P(u+.184*sin(3*v+i),8.542+.216*cos(2*v+i),1.143+.197*cos(i+v))
    beam('pine' if i%2 else 'leaf',o,tip,.109,.024,0)
 for j in range(3):
  x=-9.977+3.272*j
  for i in range(2):
   y=2.026+i*3.696
   for t in (-1,1):arm(x+t*.991,y,-t*pi/2,'leather' if i else 'pew')
   cyl('bronze',*P(x,y,.036),.472,.091,9)
   cyl('dfWhite',*P(x,y,.499),.063,.396,18)
   cyl('dfBottle',*P(x,y,.562),.256,.054,8)
   for k in range(3):
    beam('leaf',P(x,y,.713),P(x+.114*cos(k*2),y+.1*sin(k*2),.927),.033,.019)
 for j in [0,1]:
  x=3.833+4.135*j
  y=5.124
  cyl('dfBrass',*P(x,y,.039),.693,.126,9)
  cyl('wood',*P(x,y,.736),.082,.925,40)
  cyl('dfBrass',*P(x,y,.748),.012,.928,40)
  for k in range(4):
   a=k*pi/2
   chair(P(x+1.312*cos(a),y+1.312*sin(a),.026),q.r+a-pi*.5)
   cyl('porcelain',*P(x+.671*cos(a),y+.671*sin(a),.817),.021,.151,26,.157)
 # Only red wine in the two displays, based on the airport's announcement.
 for idx,(x,y) in enumerate([(3.868,1.195),(8.925,8.531)]):
  B('dfCherry',x,y,.551,2.712,.682,1.059)
  B('dfBrass',x,y,1.101,2.757,.719,.07)
  B('oiledOak',x,y+.29,1.788,2.689,.113,1.933)
  for j in range(3):
   B('dfMilk',x,y-.025,1.151+j*.426,2.559,.481,.032)
   for i in range(10):flacon(q,x+.237*(i-4.5),y-.108,1.174+j*.426,2,2)
  B('dfCherry',x,y,2.612,2.736,.666,.388)
  q.txt('W I N E',x,y-.351,2.621,1.272,.195,'dfMilk','arialbd')
 B('bentWood',3.391,8.861,.482,7.869,1.037,.94)
 B('dfWhite',3.391,8.861,1.019,7.987,1.147,.139)
 for j in range(6):
  x=.21+1.172*j
  B('brushed',x,8.734,1.224,.887,.695,.192)
  if j in (1,5):
   B('chrome',x,8.817,1.409,.861,.611,.163,angle=.025)
   B('dfBlack',x,8.783,1.519,.179,.081,.063)
  B('dfWhite',x,8.331,1.175,.257,.046,.148)
 B('bal',3.336,8.413,1.733,7.462,.043,.359)
 for x in [0,3.35,6.978]:B('chrome',x,8.462,1.505,.056,.056,.796)
 for i in range(4):lightbox(q,'poster'+str((i+2)%6),-10.111+i*2.543,9.496,2.023,1.895,1.572,mat='postLight',trim='bentWood')
 from buffet import service
 service(q)
def build():
 exchange();local();lounge()

