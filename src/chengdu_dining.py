"""Fitted retail from CTU's published photographs and unit listings.
Coordinates are local design estimates, not surveyed shop boundaries.
"""
from core import *
from terminal import letters
from shopfit import till
from cuisine import dishes,drinks,fridge
import core
class Unit:
 def __init__(self,k,txt,o,r,width,depth,h=3.45):
  from retail import stores
  self.o=o;self.r=r;self.w=width;self.a=width/2;self.d=depth;self.h=h
  stores.append(dict(group=core.group,kind=k,sign=txt,front=o,heading=r,length=width,depth=depth,light=self.P(0,depth*.422,h-.227)))
 def P(self,*v):return pos(self.o,self.r,*v)
 def B(self,m,x,y,z,w,d,h,l=0,angle=0):
  box(m,self.P(x,y,z),w,d,h,self.r+angle,l)
 def txt(self,t,x,y,z,w,h,m='neon',f='simkai',dep=.022,a=0):
  letters(t,self.P(x,y,z),w,h,m,self.r+a,l=0,f=f,dep=dep)
 def sign(self,t,x,y,z,w,h,a=0,m='chaosign'):
  sign(t,self.P(x,y,z),w,h,self.r+a,0,m)
 def light(self,x,y,h=None):
  h=h or self.h
  cyl('rubber',*self.P(x,y,h-.044),.062,.106,9,l=0)
  cyl('lamp',*self.P(x,y,h-.049),.016,.086,9,l=0)
 def pot(self,x,y,w):
  from interior import planter
  planter(self.P(x,y,.057),w)
 def pendulum(self,x,y,h,c='wood',v=1.):
  P=self.P
  cyl('ink',*P(x,y,h),self.h-h,.012,6,l=0)
  cyl('chrome',*P(x,y,h+.163*v),.087*v,.047*v,9,l=0)
  cyl(c,*P(x,y,h-.004),.164*v,.24*v,12,.057*v,l=0)
  cyl('lamp',*P(x,y,h-.014),.02,.229*v,12,l=0)
def bistro_seats(q,x,y,i=0,n=2):
 P=q.P;B=q.B
 # Traditional square oak table, four chair backs, chopsticks and condiments.
 B('wood',x,y,.773,1.346,.825,.072)
 B('oxblood',x,y,.69,1.215,.744,.115)
 for j in (-1,1):
  for k in (-1,1):B('wood',x+.562*j,y+k*.344,.36,.072,.072,.664)
  for k in ([-1,1] if n==4 else [0]):
   u=x+.32*k+.037*j*cos(i*2.067+k);v=y+j*(.73+.096*sin(i*3.7+j+k))
   B('wood',u,v,.475,.488,.476,.064)
   B('oxblood',u,v,.519,.453,.45,.033)
   for s in [-1,1]:
    B('wood',u+s*.194,v-.198*j,.263,.043,.045,.421)
    B('wood',u+s*.194,v+.208*j,.524,.047,.054,.949)
   B('wood',u,v+.208*j,.923,.48,.058,.127)
   B('wood',u,v+.208*j,.643,.394,.048,.048)
   for s in (-1,0,1):B('wood',u+s*.086,v+.211*j,.769,.034,.04,.212)
 u=x+.511;v=y+.04
 B('wood',u,v,.912,.187,.227,.197);B('eggshell',u,v-.04,1.021,.127,.022,.077)
 for j in range(2):
  a=u-.14-j*.096
  cyl('wine' if j else 'clay',*P(a,v,.808),.125,.041,8,l=0)
  cyl('gold',*P(a,v,.933),.028,.042,8,l=0)
 if i%3==1:dishes(P,x-.339,y-.116,.809,q.r,2)
def tiled(q,w,d):
 # Pale square paving with a dark four-point motif on the corners.
 B=q.B;P=q.P
 B('tile',0,d/2,.024,w-.016,d,.042)
 size=.519
 n=round(w/(2*size))
 for i in range(-n+1,n):
  u=i*size
  B('stone',u,d/2,.046,.011,d,.001)
  for j in range(1,int((d-.3)/size)+1):
   v=j*size
   quad('ink',P(u-.074,v,.048),P(u,v-.074,.048),P(u+.074,v,.048),P(u,v+.074,.048),l=0)
   if not i:B('stone',0,v,.046,w,.011,.001)
def hong():
 # Official photo for unit 1130 at T1 departure door 3 (2025 reopening).
 layer('T1 3 • Hand-wrapped wontons',0)
 q=Unit('hong','有紅雞毛店 · 八二小区抄手',(117.754,1282.153,6.324),-pi/2,15.54,11.637,3.592)
 B=q.B;P=q.P;d=q.d;w=q.w;h=q.h;a=q.a
 tiled(q,w,d)
 B('dark',0,d/2,4.331,w,d,.213,1)
 B('wood',0,d-.102,2.134,w,.21,4.268,1)
 B('rubber',0,d/2,h+.033,w-.12,d,.072)
 for s in (-1,1):
  B('eggshell',s*(a-.092),d/2,2.16,.186,d,4.32,1)
  B('wood',s*(a-.173),d/2,.57,.116,d,1.049)
  B('bronze',s*(a-.222),d/2,1.071,.058,d,.08)
  B('wood',s*(a-.2),.021,1.732,.331,.473,3.462)
  B('brushed',s*(a-.21),.022,.155,.362,.495,.246)
  for t in range(13):B('bronze',s*(a-.063-t*.024),-.218,1.749,.008,.02,2.991)
 # Sign, soffit fins, recessed linear lights. Upper screen hides the volume from the balcony.
 B('wood',0,.101,3.748,w,.368,1.16,1)
 B('bronze',0,-.094,4.31,w-.08,.071,.044)
 B('bronze',0,-.105,3.169,w-.08,.071,.052)
 q.sign('Hong',.635,-.096,3.743,w-1.683,1.082)
 for j in range(89):
  u=(j-44)*.174
  B('oak',u,-.196,4.429,.064,1.859,.194)
  if j%14==3:B('lamp',u,-.332,4.323,.087,1.186,.03)
 B('frame',0,-.193,4.532,w,1.891,.059)
 for j in range(49):B('oxblood',(j-24)*.31,d*.5,h-.031,.074,d-.15,.084)
 # Side marquee on dark timber, echo three backlit wall panels at the far end.
 B('lightwall',-a+.774,.19,1.763,1.427,.299,3.483)
 for i,t in enumerate(['招牌抄手','川渝面食','川味小吃']):
  z=3.043-i*.817
  B('wood',-a+.875,-.243,z,1.462,.168,.705)
  B('bronze',-a+.875,-.328,z+.348,1.462,.01,.018)
  q.txt(t,-a+.875,-.356,z,1.256,.278)
 B('wood',-a+.803,.068,3.766,1.525,.276,1.068)
 for j in range(11):B('bronze',-a+.126+.13*j,-.08,3.766,.024,.041,1.05)
 for j in range(36):B('oak',-5.94+j*.285,d-.236,1.931,.076,.089,3.163)
 for j,t in enumerate(['川渝小面','现包抄手','现烫兔头','家常川菜']):
  u=-2.14+3.127*(j%2);z=1.872+(j//2)*1.013
  B('wood',u,d-.321,z,3.033,.143,.874)
  q.txt(t,u,d-.43,z,2.488,.521,'redtube' if j==1 else 'neon')
 for x in [-5.973,-3.944,-1.922,.118,2.182]:
  for y in [1.46,4.58,7.96,10.36]:q.light(x,y)
 # Left historic-photo gallery and a small glazed patterned dado.
 for j in range(10):
  u=-a+.222;v=1.58+j*.987;z=2.317+sin(j*2.34)*.406
  W=.813-.125*(j%3);H=W*.597
  B('wood',u,v,z,.104,W+.121,H+.117)
  B('porcelain',u+.059,v,z,.025,W+.054,H+.057)
  q.sign('Old'+str(j%4),u+.076,v,z,W,H,pi/2,'chaophoto')
 for j in range(44):
  y=.791+j*.243
  B('jade',-a+.235,y,.547,.038,.236,.886)
  for k in range(3):
   z=.257+k*.281;u=-a+.26
   quad('bronze',P(u,y-.09,z),P(u,y,z-.09),P(u,y+.09,z),P(u,y,z+.09))
 for i,(x,y) in enumerate(((-5.498,2.277),(-2.354,2.657),(.69,2.661),
                            (-5.498,5.517),(-2.354,5.968),(.69,5.986),
                            (-5.498,8.912),(-2.354,9.096),(.69,9.093))):
  bistro_seats(q,x,y,i,4)
  q.pendulum(x,y,2.352,'silver',1.08)
 q.pot(-6.378,1.006,.705);q.pot(-4.003,7.591,.603);q.pot(2.023,8.432,.679)
 wok(q)

def wok(q):
 B=q.B;P=q.P;r=q.r
 B('brushed',7.261,5.24,1.744,.371,9.908,3.45)
 for i in range(4):
  y=1.1+2.417*i
  B('chrome',6.897,y,2.027,.407,2.394,.037)
  for k in range(8):
   u=y+.274*(k-3.5)
   cyl(('cinnabar','bronze','wine')[k%3],*P(6.937,u,2.047),.189,.094,8,l=0)
   cyl('gold',*P(6.937,u,2.234),.045,.102,8,l=0)
  B('lamp',6.759,y,1.989,.057,2.297,.033)
 B('steel',6.881,5.251,.586,.614,9.938,1.076)
 B('chrome',6.641,5.252,1.154,.978,9.937,.128)
 # Stainless extract canopy, lipped pots and stacks of china at the service pass.
 B('brushed',6.466,5.25,2.915,1.793,9.993,.827)
 for j in range(56):
  B('trim',5.97,.391+j*.175,2.512,.769,.071,.094)
 B('cool',6.303,5.247,2.472,.043,9.59,.073)
 for j in range(9):
  z=1.225
  y=1.11+j*.972
  B('rubber',6.61,y,z,.655,.777,.053)
  cyl('steel',*P(6.62,y,z+.036),.237,.206,13,.288,0)
  cyl('dark',*P(6.62,y,z+.274),.002,.253,13,l=0)
  B('trim',6.295,y,z+.243,.378,.069,.049)
 for i in range(12):
  y=.188+i*.84
  B('chrome',7.04,y,1.846,.169,.014,1.244)
 B('lightwall',4.146,4.712,.528,1.171,9.098,.941)
 B('frame',4.135,4.712,.149,1.18,9.114,.146)
 B('marble',4.124,4.709,1.056,1.267,9.239,.146)
 for j in range(5):B('brushed',3.548,4.749,.303+.13*j,.043,8.967,.011)
 B('light',3.537,4.742,.853,.05,8.916,.116)
 for j in range(44):B('brushed',3.503,.446+j*.197,.853,.012,.067,.115,0,pi/10)
 B('chrome',4.078,4.714,2.861,.742,9.13,1.257)
 B('wood',3.689,4.72,3.287,.063,9.15,.488)
 for j,t in enumerate(['招牌抄手','手工现包','家常川菜']):
  q.txt(t,3.607,1.672+j*3.067,3.261,1.945,.363,a=-pi/2)
 for j in (0,1):
  q.sign('Fry' if j else 'Soup',3.686,2.417+4.552*j,2.639,4.52,.785,-pi/2)
 B('lamp',3.803,4.705,2.234,.17,9.016,.041)
 for i in range(9):
  y=.191+i*1.119
  B('brushed',4.375,y,1.691,.038,.039,1.132)
  if i in [0,8]:continue
  B('glass',4.382,y-.557,1.691,.015,1.078,1.116)
  for j in range(4):cyl('porcelain',*P(4.245,y,1.13+.053*j),.093,.098,10,.168,l=0)
  if i%2:drinks(P,3.716,y,1.13,r)
 B('marble',5.238,.518,.547,3.381,.827,.992)
 B('brushed',5.235,.508,1.074,3.423,.914,.112)
 B('wood',6.269,.086,.626,1.176,.058,.932)
 B('light',4.851,.091,.72,1.512,.04,.15)
 for j in range(15):B('brushed',4.148+j*.099,.068,.72,.031,.021,.15)
 for i,t in enumerate(['手  工','现  包']):q.txt(t,6.269,.028,.828-i*.416,1.106,.343,'neon','simhei')
 B('wood',5.273,.243,2.777,3.409,.375,1.234)
 for i in range(4):q.sign('Dish'+str([4,14,3,8][i]),4.012+.843*i,.043,2.762,.83,1.092)
 for i in range(3):
  u=4.062+i*1.08
  B('oak',u,.39,1.167,.89,.463,.061)
  for j in range(12):
   p=P(u-.347+.14*(j%6),.311+.174*(j//6),1.226)
   ell('eggshell',p,.054,.036,.043,6,3)
   tube('white',add(p,(-.034,-.012,.032)),add(p,(.04,.013,.031)),.011,5,l=0)
 fridge(P,B,6.758,10.956,.04,r,1.262)
 till(P,B,3.889,2.19,1.137,r-pi/2)
 for i in range(2):
  u=-5.532 if not i else 2.955;v=-.48 if not i else -.173
  B('frame',u,v,.082,.864,.401,.057)
  B('chrome',u,v,.889,.083,.07,1.598)
  B('wood',u,v,1.043,.871,.079,1.341)
  B('porcelain',u,v-.049,1.044,.844,.025,1.298)
  q.sign('Dish'+str(3+5*i),u,v-.065,.841,.776,.782,0,'chaophoto')
  q.txt('红油抄手' if not i else '牛肉面',u,v-.077,1.445,.673,.153,'lacquer','simkai',.002)

