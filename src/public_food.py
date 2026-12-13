"""S2 / S4 / S6 in the public arrivals gallery. Storefront orientation in local meters.
S4 counter finish, menu curve, espresso case and bucket chairs from the T2 passenger view.
"""
from core import *
from chengdu_dining import Unit,bistro_seats
from shopfit import till
from pier_food import arches
from cuisine import dishes

def shell(q,frame='coffeem',inside='wood',glaze=False):
 B=q.B;P=q.P;H=q.h;w=q.w;a=q.a;d=q.d
 B('tile',0,d*.5,.023,w,d,.043)
 B('lightwall',0,d*.5,H+.059,w,d,.109)
 B('clad',0,d*.5,H+.867,w,d,.132,1)
 B('porcelain',0,d-.071,H*.59,w,.132,H*1.17,1)
 for s in (-1,1):
  B(inside,s*(a-.105),d*.5,H/2,.207,d,H,1)
  B(frame,s*(a-.126),-.019,H/2,.268,.329,H)
  B('brushed',s*(a-.115),.036,.141,.279,.435,.194)
  B('brushed',s*(a-.204),d*.5,.134,.083,d,.151)
  if glaze:
   B('glass',s*(a-1.319),.122,1.519,2.337,.041,2.914)
   B('chrome',s*(a-2.514),.122,1.517,.084,.084,2.924)
   B('brushed',s*(a-1.315),.117,.135,2.331,.082,.169)
 B(frame,0,-.172,H+.393,w,.543,.917,1)
 B('chrome',0,-.454,H-.069,w-.104,.082,.051)
 B('trim',0,.055,H-.134,w-.341,.442,.177)
 B('lamp',0,-.139,H-.219,w-.562,.053,.021)
 for x in np.arange(-a+.674,a-.47,1.26):
  for v in [.394,1.999,d-2.921,d-1.346]:q.light(x,v)
def menu(q,x,y,j,w=1.05,h=.823,z=2.621):
 # Eight strips bent vertically around the horizontal axis of a black bezel.
 P=q.P
 left,bottom,right,top=atlas['orderMeal'+str(j)]
 def A(u,v,shift=0):return P(x+u*w,y-.111*(v-.08)**2+shift,z+h*(v-.5))
 for k in range(8):
  a=k/8;b=(k+1)/8
  quad('rubber',A(-.5,a),A(.5,a),A(.5,b),A(-.5,b))
  lo=bottom+(top-bottom)*a;hi=bottom+(top-bottom)*b
  quad('pickLED',A(-.478,a,-.008),A(.478,a,-.008),A(.478,b,-.008),A(-.478,b,-.008),[(left,lo),(right,lo),(right,hi),(left,hi)])
  for s in (-1,1):quad('trim',A(.5*s,a),A(.5*s,b),A(.5*s,b,.109),A(.5*s,a,.109))
 for v in [0,1]:beam('rubber',A(-.5,v),A(.5,v),.052,.039)
 q.B('trim',x,y+.194,z,w-.133,.216,h-.013)
def dessert(q,x,y):
 B=q.B;P=q.P;w=1.916
 B('walnutBar',x,y,.443,w+.057,.711,.768)
 B('brushed',x,y-.349,.503,w,.032,.573)
 B('brown' if 'brown' in M else 'trim',x,y-.321,.193,w,.08,.117)
 B('rubber',x,y+.156,1.282,w,.55,.941)
 B('chrome',x,y,1.734,w+.054,.72,.054)
 for i in range(3):
  h=1.532-i*.284
  q.sign('swiss'+str(i),x,y-.19,h,w-.083,.264,0,'pickLED')
  B('brushed',x,y-.174,h-.144,w-.054,.341,.021)
  B('lamp',x,y-.235,h+.144,w-.103,.031,.017)
  for k in range(4):B('ivory',x+(k-1.5)*.426,y-.318,h-.104,.091,.029,.047)
 for s in (-1,1):B('chrome',x+s*(w/2-.018),y-.308,1.287,.036,.093,.907)
 quad('sky',P(x-w*.5+.021,y-.346,.848),P(x+w*.5-.021,y-.346,.848),P(x+w*.5-.021,y-.346,1.717),P(x-w*.5+.021,y-.346,1.717))
 for s in (-1,1):
  B('rubber',x+s*(w/2-.021),y+.021,1.298,.017,.636,.853)
  B('chrome',x+s*(w/2-.012),y+.004,1.296,.012,.621,.849)
 B('frame',x,y,1.871,w,.481,.251)
 B('gold',x,y-.241,1.881,w-.061,.033,.202)
 q.txt('现磨咖啡    新鲜烘焙',x,y-.272,1.889,1.383,.105,'ink','simhei',0)
def scoop(o,r,tint='seaChair'):
 # Molded shell with wraparound rim, turned lip, separate seam and splayed steel legs.
 def P(*v):return pos(o,r,*v)
 def B(m,a,b,c,w,d,h):box(m,P(a,b,c),w,d,h,r)
 prev=None
 for level in range(7):
  row=[]
  for i in range(20):
   a=tau*i/20;t=(1+sin(a))*.5
   z=.487+.445*t**1.93
   u,h=[(.52,.388),(.91,.432),(1.04,.469),(.994,z-.022),(.907,z),(.842,z-.042),(.743,.471)][level]
   row.append(P(cos(a)*.307*u,sin(a)*.313*u,h))
  if prev:
   for i in range(20):quad(tint,prev[i-1],prev[i],row[i],row[i-1])
  prev=row
 ell(tint,P(0,-.016,.469),.248,.251,.052,12,4,r,l=0)
 B('shadow',0,0,.385,.296,.244,.048)
 for i in (-1,1):
  for j in (-1,1):
   a=P(i*.182,j*.195,.045)
   beam('steel',a,P(i*.117,j*.143,.39),.024,.026)
   cyl('rubber',*a,.033,.021,6)
def fast_table(q,u,v,j):
 P=q.P;B=q.B
 cyl('frame',*P(u,v,.048),.051,.318,12)
 cyl('steel',*P(u,v,.098),.624,.059,8)
 cyl('oak',*P(u,v,.729),.061,.499,16)
 for i in [-1,1]:scoop(P(u+i*.742,v+.079*sin(i+2*j),.017),q.r-i*pi/2+.053*sin(3*j+i))
 if not j%2:
  B('shadow',u,v,.804,.501,.283,.022)
  B('coffeem',u-.089,v,.841,.19,.174,.049)
  B('red',u-.089,v,.877,.197,.178,.04)
  cyl('pearl',*P(u+.107,v-.013,.819),.125,.054,8,.073)
  cyl('rubber',*P(u+.107,v-.013,.944),.018,.074,8)
  B('ivory',u-.179,v+.115,.823,.13,.069,.002)
def full():
 layer('S4 • Arrivals 04 / main restaurant',0)
 q=Unit('arrMac',"McDonald's",(223.318,533.4,.043),pi/2,23.15,7.921,3.486)
 B=q.B;P=q.P
 shell(q,glaze=True)
 # Separate checkout / collection / bakery. Desks face the passenger flow, with a rear staff lane.
 q.txt("McDonald's",-1.026,-.481,3.865,5.649,.524,'neon','arialbd',.054)
 q.txt('麦当劳',7.676,-.482,3.873,1.685,.347,'neon','simhei',.032)
 B('rubber',-9.831,-.497,3.894,1.338,.143,.846)
 arches(q,-9.837,-.606,3.517,1.194)
 B('coffeem',-.276,4.895,3.264,14.461,4.727,.307)
 B('trim',-.274,4.937,3.115,14.087,4.505,.047)
 B('walnutBar',-7.128,5.089,1.591,.727,4.894,3.085)
 for j in range(12):B('oak',-7.402+j*.049,2.628,1.593,.019,.041,2.992)
 for j in range(8):
  u=-6.32+j*1.762
  for k in (-1,1):q.light(u+.086*k,3.11,3.111)
 for i in range(15):B('coffeem',-.02,.15+i*.15,3.415,22.622,.057,.113)
 for i in range(7):
  x=-10.76+i*3.47
  B('brushed',x,.918,3.329,.217,.251,.076)
  B('cool',x,.918,3.28,.153,.186,.039)
 for s in (-1,1):lightbox(q,s*(q.a+.049),2.211,1.755,1+s,s*pi*.5)
 # Service bulkhead and five bent menu screens.
 q.txt('取餐',-5.408,2.512,3.271,.538,.149,'white','simhei',0)
 q.txt('COLLECT',-4.483,2.512,3.265,1.121,.124,'ivory','arialbd',0)
 q.txt('点餐   ORDER',-.267,2.51,3.259,1.891,.153,'ivory','simhei',0)
 for j in range(5):menu(q,-2.926+j*1.259,4.34,j,1.245,.843)
 B('rubber',1.112,4.653,2.464,10.43,.181,1.153)
 # Textured work area set back behind physical equipment instead of a facade photograph.
 q.sign('openpass',-1.89,7.745,1.558,9.226,3.078,0,'pickTile')
 q.sign('sodacups',4.844,7.743,1.886,4.139,2.37,0,'pickTile')
 B('steel',-.211,7.4,.904,12.863,.721,.108)
 for j in range(12):B('sheetEdge',-6.061+j*1.065,7.317,.475,1.049,.628,.796)
 B('trim',-1.557,3.997,.575,10.177,.956,1.046)
 for j in range(6):
  x=-5.804+j*1.674
  B('porcelain' if j<4 else 'oak',x,3.508,.659,1.664,.053,.789)
 B('marble',-1.578,3.977,1.117,10.266,1.088,.112)
 B('light',-1.566,3.454,1.026,10.214,.028,.025)
 for x in (-2.473,-.127,2.076):till(P,B,x,3.839,1.18,q.r)
 # Drink dispenser, stack of cups, takeaway bags and till stands.
 B('steel',.882,4.444,1.664,1.169,.671,.982)
 B('shadow',.886,4.119,1.477,1.08,.048,.529)
 for j in range(4):
  x=.519+j*.247
  B('rubber',x,4.033,1.694,.128,.147,.131)
  cyl('chrome',*P(x,4.019,1.536),.136,.034,7)
  B(['red','blue','orange','green'][j],x,4.035,1.859,.173,.124,.215)
 for j in range(3):
  for k in range(7):cyl('white' if k!=3 else 'red',*P(-1.35+j*.177,4.131,1.174+k*.023),.122,.05,8,.066)
  B('sandSeat',-5.686+.327*j,3.96,1.33,.231,.186,.305)
  B('oak',-5.686+.327*j,3.96,1.474,.236,.195,.038)
 for j in range(6):
  x=-5.394+j*1.207
  B('trim',x,3.611,1.189,.241,.161,.022)
  if j%2==0:
   B('white',x,3.563,1.338,.166,.042,.277)
   q.sign('orderMeal'+str(j),x,3.535,1.349,.148,.172,0,'pickTile')
 dessert(q,4.511,3.678)
 B('rubber',4.425,4.336,2.536,1.827,.16,.885)
 for j in range(2):menu(q,4.018+j*.828,4.233,j+3,.819,.754,2.542)
 B('walnutBar',6.122,5.464,1.589,.439,4.504,3.055)
 B('clad',-7.03,2.576,1.745,1.577,.058,1.284)
 q.sign('Fast4',-7.033,2.531,1.739,1.501,1.244,0,'fastmenu')
 # Blue bucket seats and wall benches leave the main queue clear.
 for s in (-1,1):
  B('wood',s*10.92,4.536,1.235,.523,6.134,2.373)
  B('sandSeat',s*10.556,4.507,.543,.684,5.973,.464)
  for j in range(3):
   u=s*8.761;v=2.139+j*2.083
   fast_table(q,u,v,j+(s==1))
   q.pendulum(u,v,2.529,'coffeem',1.25)
  q.sign('Brunch',s*10.629,4.73,1.865,4.946,1.713,-s*pi/2,'mural')
  B('glass',s*6.577,1.842,.721,.091,2.34,1.283)
  B('chrome',s*6.577,1.842,1.369,.11,2.363,.052)
 for line in range(3):
  u=-2.64+line*2.478
  for k in range(9):B('yellow' if k%2 else 'rubber',u-.372+.096*k,2.477,.051,.091,.098,.005,angle=.406)
 for i in (0,1):
  from mezzanine import order_pad
  order_pad(q,5.186-i*1.183,.682,2+i)
def express():
 layer('S6 • Arrival express',0)
 q=Unit('express','麦当劳 · 快捷小站',(233.368,372.486,.049),-pi/2,8.174,4.17,3.129)
 B=q.B;P=q.P
 shell(q,frame='coffeem')
 B('lacquer',-3.195,-.471,3.544,1.353,.092,.845)
 arches(q,-3.198,-.578,3.176,1.121)
 q.txt("McDonald's",-.642,-.495,3.534,2.912,.31,'neon','arialbd',.047)
 q.txt('快捷小站',2.686,-.499,3.55,1.726,.226,'light','simhei',.027)
 B('walnutBar',-1.367,.736,.598,4.747,.882,1.069)
 B('marble',-1.402,.729,1.172,4.844,.989,.113)
 B('archgold',-1.388,.287,.936,4.738,.044,.061)
 q.sign('openpass',0,3.989,1.532,7.841,2.951,0,'pickTile')
 for j in range(5):
  menu(q,-2.648+j*1.242,1.602,j,1.221,.832,2.632)
  B('frame',-2.648+j*1.242,2.031,2.836,.039,.091,.643)
 B('coffeem',0,1.937,2.642,7.127,.167,.997)
 for x in (-2.591,-.652):till(P,B,x,.628,1.232,q.r)
 dessert(q,1.971,.522)
 for j in range(3):
  cyl('white',*P(.036+.17*j,.597,1.227),.181,.058,9,.073)
  cyl('red',*P(.036+.17*j,.597,1.275),.064,.064,9,.071)
 q.pot(3.634,-.133,.67)
 lightbox(q,q.a+.049,2.293,1.763,0,pi*.5)

def cooler(q,x,y,n=3):
 # separate plane, gray mullion, handle, fan grille, glass and cooler lighting
 B=q.B;ww=.81;w=n*ww+.047
 B('trim',x,y,1.226,w,.714,2.337)
 B('brushed',x,y-.337,.216,w,.082,.248)
 for i in range(5):B('rubber',x,y-.38,.159+i*.027,w-.244,.012,.011)
 for j in range(n):
  u=x+(j-.5*(n-1))*ww
  B('steel',u,y-.37,1.339,ww-.021,.028,2.035)
  q.sign('fridge'+str(j%3),u,y-.395,1.345,ww-.058,1.994,0,'wangLit')
  quad('sky',*[q.P(u+a,y-.418,b) for a,b in [(-.375,.351),(.375,.351),(.375,2.321),(-.375,2.321)]])
  B('light',u-.376,y-.4,1.335,.01,.016,1.938)
  B('steel',u-.342,y-.488,1.373,.021,.039,.731)
  for t in (-1,1):B('brushed',u-.342,y-.436,1.373+.342*t,.032,.092,.033)
def sichuan():
 layer('S2 • Wang Ji / noodle bar',0)
 q=Unit('wangjiL1','王记肥肠粉',(222.92,378,.044),pi/2,22.802,7.531,3.569)
 B=q.B;P=q.P
 shell(q,frame='shadow',inside='walnutBar')
 for s in (-1,1):lightbox(q,s*(q.a+.049),2.468,1.759,2+s,s*pi*.5)
 # Black lacquer fascia, cove lighting and small seal at the right.
 q.txt('王记肥肠粉',0,-.491,3.973,4.926,.701,'hotgold','simkai',.043)
 B('lacquer',2.882,-.474,3.946,.296,.064,.462)
 for i,c in enumerate('成都'):q.txt(c,2.882,-.519,4.047-i*.204,.179,.179,'white','simkai',.004)
 for s in (-1,1):
  for i in range(17):
   B('bronze',s*(7.182+i*.239),-.459,3.956,.023,.045,.678)
   B('oak',s*(7.182+i*.239),-.487,3.65+(i%3)*.27,.099,.013,.092)
  q.txt('手工鲜粉' if s<0 else '现打锅盔',s*5.469,-.493,3.967,2.11,.304,'neon','simkai',.013)
  B('wood',s*10.987,3.572,1.323,.368,6.935,2.532)
  B('wood',s*7.823,7.113,1.597,6.441,.41,3.121)
  for z in (.467,1.004,2.722):
   B('bronze',s*7.813,6.881,z,6.334,.08,.059)
  # Printed wall of Qingcheng with solid timber uprights.
  for i in range(4):
   u=s*(5.377+i*1.554)
   B('walnutBar',u-s*.785,6.765,1.769,.121,.313,3.367)
   key=(('highland' if s>0 else 'lowtown') if i==3 else 'panorama') if i in [1,3] else 'wang'+str((i//2+(s>0)*2))
   q.sign(key,u,6.857,1.851,1.481,1.618,0,'foodShop')
  for j in range(20):B('walnutBar',s*11.048,1.324+.282*j,2.018,.09,.043,2.694)
  q.sign('panorama',s*10.725,3.888,1.998,2.394,1.632,-s*pi/2,'foodShop')
  for i in range(3):
   u=s*(5.951+i*1.965)
   for j in (0,1):
    v=1.94+j*3.091
    bistro_seats(q,u,v,i+j,4)
    q.pendulum(u,v,2.416,'wine' if (i+j)%2 else 'bronze')
  for j in range(21):
   B('wood',s*(4.624+j*.309),3.652,3.433,.101,6.659,.205)
  B('walnutBar',s*7.75,.284,.45,6.349,.457,.757)
  for j in range(24):
   u=s*(4.802+.257*j)
   B('oak',u,.055,.483,.036,.041,.692)
   from camphor import bush
   bush(P(u,.297,.841),j*1.799,.319+.093*sin(j*1.261))
  B('bark',s*7.75,.287,.842,6.277,.439,.023)
  B('bronze',s*7.75,.277,.818,6.422,.542,.046)
  B('shadow',s*4.471,5.621,1.735,.319,3.556,3.418)
 # Pitched framed pass with plated samples and a drinks refrigerator.
 B('steel',0,6.972,1.556,8.745,.651,2.92)
 q.sign('noodlePrep',-1.489,6.638,1.748,5.449,2.608,0,'tripLED')
 cooler(q,2.789,6.295)
 B('steel',-1.439,6.319,.613,5.546,.832,1.101)
 for i in range(7):
  u=-3.783+i*.664
  for j in range(i%3+2):cyl('porcelain',*P(u,6.215,1.165+.067*j),.1,.083,9,.172,0)
 B('shadow',0,3.982,.627,8.668,.917,1.074)
 for i in range(62):B('walnutBar',-4.27+i*.14,3.496,.626,.101,.091,.884)
 B('jade',0,3.938,1.137,8.733,1.063,.086)
 B('light',0,3.417,1.066,8.64,.059,.024)
 till(P,B,-2.723,3.745,1.18,q.r)
 dishes(P,-1.473,3.638,1.184,q.r,9)
 quad('sky',*[P(a,3.502,z) for a,z in [(-1.849,1.191),(1.193,1.191),(1.193,1.676),(-1.849,1.676)]])
 B('brushed',-.328,3.692,1.677,3.067,.423,.047)
 B('light',-.328,3.563,1.649,3.005,.037,.021)
 for j in (-1,1):B('brushed',-.328+j*1.492,3.722,1.412,.042,.191,.498)
 q.txt('点单',-2.987,3.398,.625,.595,.206,'neon','simhei',.023)
 q.txt('取餐',2.827,3.398,.625,.595,.206,'neon','simhei',.023)
 for i,name in enumerate(['肥肠粉','军屯锅盔','红油抄手','鸡汤米粉']):
  u=-2.875+i*1.904
  B('wood',u,3.878,2.823,1.867,.225,1.339)
  B('eggshell',u,3.752,2.821,1.761,.039,1.221)
  q.sign('wang'+str(i),u-.258,3.727,2.816,1.102,1.096,0,'wangLit')
  for j,c in enumerate(name):q.txt(c,u+.58,3.715,2.813+.249*((len(name)-1)*.5-j),.217,.202,'oxblood','simkai',.016)
 for s in [-1,1]:
  q.pot(3.952*s,.394,.844)
  q.pendulum(3.994*s,2.648,2.432,'lacquer',1.524)

def convenience():
 layer('S9 • L1 convenience',0)
 q=Unit('marketL1','便利店',(221.47,322,.044),pi/2,14.422,6.285,3.351)
 B=q.B;P=q.P
 shell(q,'forest','lightwall',True)
 q.txt('便利店',-1.721,-.488,3.741,2.081,.499,'neon','simhei',.033)
 q.txt('CONVENIENCE STORE',1.576,-.489,3.752,3.748,.241,'neon','arialbd',.023)
 for j in (-1,1):
  B('hotgold',j*5.49,-.448,3.794,2.836,.023,.189)
  B('white',j*5.49,-.454,3.638,2.836,.025,.032)
 # A staggered run of cold cabinets and longitudinal dry goods gondolas.
 for j in (-1,1):
  cooler(q,j*5.329,5.591,3)
  q.txt('冷藏饮料' if j<0 else '鲜食冷藏',j*5.293,5.977,2.811,1.499,.251,'forest','simhei',.016)
 def gondola(u,v,r,count,rows,k):
  L=count*1.152
  chair=1 if rows>3 else 0
  h=rows*.311
  def G(m,x,y,z,w,d,H):B(m,u+x*cos(r)-y*sin(r),v+x*sin(r)+y*cos(r),z,w,d,H,angle=r)
  G('frame',0,0,.149,L+.019,.655,.183)
  G('shadow',0,0,.233+h*.5,L,.077,h)
  for s in ([-1,1] if not chair else [-1]):
   for j in range(rows):
    z=.25+j*.311
    G('white',0,.165*s,z,L,.319,.047)
    G('ink',0,.328*s,z,L,.03,.044)
    for b in range(count):
     x=(b-.5*(count-1))*1.152;face=r+(pi if s==1 else 0)
     q.sign('snacks'+str((k+j+b+2*s)%5),u+x*cos(r)-.192*s*sin(r),v+x*sin(r)+.192*s*cos(r),z+.163,1.146,.277,face,'foodShop')
     for c in range(3):
      G('ivory',x+(c-1)*.369,.351*s,z,.083,.009,.037)
    G('shoplight',0,.304*s,z-.026,L-.039,.021,.011)
  G('brushed',0,0,h+.232,L,.688,.033)
  for t in (-1,1):
   G('oak',t*(L*.5),0,.237+.5*h,.057,.659,h+.041)
   if not chair:
    G('forest',t*(L*.5+.033),0,.237+.5*h,.018,.633,h-.076)
    q.sign('poster'+str((k+4)%8),u+t*(L*.5+.047)*cos(r),v+t*(L*.5+.047)*sin(r),.237+.5*h,.576,.588,r+t*pi*.5,'postLight')
    G('gold',t*(L*.5+.049),0,.337,.529,.044,.032)
 gondola(0,5.761,0,6,5,0)
 B('forest',0,5.744,2.355,6.921,.536,.761)
 q.txt('休闲零食',-.922,5.461,2.368,1.423,.279,'neon','simhei',0)
 q.txt('SNACKS',.91,5.457,2.357,1.218,.186,'neon','arialbd',0)
 for i in (-1,1):
  gondola(i*6.514,2.873,-i*pi*.5,3,5,3+(i>0))
 for i,u in enumerate((-3.93,-1.824,.448,2.683)):
  gondola(u,2.855,pi*.5,2,3,i)
 # Till at the right, leaving an open 2m corridor to the central shelving.
 B('wood',4.893,1.094,.591,2.727,.921,1.064)
 B('forest',4.893,.608,.786,2.712,.051,.24)
 B('marble',4.893,1.092,1.131,2.808,1.017,.08)
 till(P,B,4.182,1.142,1.176,q.r)
 B('trim',5.547,1.092,1.243,.528,.39,.158)
 q.txt('收银',4.903,.577,.778,.522,.152,'white','simhei',.013)
 for i in range(2):
  for j in range(3):
   u=5.413+j*.127
   cyl('chalk',*P(u,1.024+i*.144,1.326),.105,.049,8,.055,0)
   cyl('cinnabar',*P(u,1.024+i*.144,1.427),.022,.056,8,l=0)
 for k in range(9):B('forest',-5.273,.913,.21+k*.036,.505,.353,.27)
 B('brushed',-5.271,.912,.064,.597,.434,.076)
 q.pot(-6.483,-.312,.764)


def travel(posy,num):
 layer('S'+str(num)+' • Shenniao travel service',0)
 q=Unit('shenniao','空港神鸟出行服务中心',(220.296,posy,.044),pi/2,10.212,5.009,3.071)
 B=q.B;P=q.P
 shell(q,'navy','brushed')
 q.txt('空港神鸟出行服务中心',-.066,-.481,3.64,5.161,.338,'neon','simhei',.028)
 q.txt('AIRPORT TRAVEL SERVICE CENTER',-.071,-.482,3.247,4.536,.137,'neon','arialbd',.006)
 for s in (-1,1):
  for j in range(4):
   u=s*4.127-.076*s*j
   beam('hotgold',P(u-.195*s,-.495,3.322+j*.105),P(u+.227*s,-.495,3.377+j*.105),.039,.045)
  beam('neon',P(3.901*s,-.492,3.28),P(4.203*s,-.492,3.78),.031,.036)
  B('brushed',s*3.431,-.456,3.456,.017,.022,.471)
  B('navy',s*3.867,.89,1.588,1.56,.315,2.927)
  q.sign('shuTrip'+str((num//2+(s>0))%4),s*3.865,.723,1.591,1.387,2.77,0,'tripLED')
  q.pot(s*4.569,-.32,.575)
 B('porcelain',0,1.4,.583,6.305,.817,1.102)
 B('brushed',0,.989,.163,6.317,.065,.176)
 B('navy',0,.958,.638,6.262,.063,.558)
 B('cool',0,.925,.969,6.277,.021,.021)
 B('marble',0,1.374,1.138,6.434,1.023,.136)
 q.txt('地面交通',-.924,.919,.654,1.022,.191,'light','simhei',.004)
 q.txt('出行服务',.924,.919,.654,1.022,.191,'light','simhei',.004)
 B('gold',0,.921,.654,.021,.017,.197)
 for j in range(3):
  u=(j-1)*1.946
  B('trim',u,1.57,1.224,.481,.231,.028)
  B('trim',u,1.608,1.421,.096,.073,.416)
  B('shadow',u,1.612,1.565,.623,.072,.421)
  B('brushed',u,1.576,1.53,.381,.036,.163)
  B('mint',u+.216,1.542,1.437,.048,.013,.017)
  B('porcelain',u+.512,1.089,1.323,.157,.047,.232)
  q.sign('shuTrip'+str((j+num)%4),u+.512,1.059,1.329,.136,.21,0,'tripLED')
  scoop(P(u,2.656,.041),q.r+.169*cos(j+num),'indigo')
  for k in range(4):B('chalk' if k%2 else 'navy',u-.558,1.333,1.212+k*.016,.227,.301,.013,angle=.132*k)
 B('indigo',0,4.791,1.488,9.588,.114,2.867)
 B('brushed',0,4.593,.611,8.772,.467,1.123)
 for j in range(14):B('lightwall',-4.079+j*.627,4.328,.616,.617,.041,.977)
 for j,name in enumerate(['成都城区','机场接送','市际班车']):
  u=(j-1)*2.516
  B('trim',u,4.61,2.037,2.429,.323,1.357)
  B('screen',u,4.426,2.045,2.328,.067,1.284)
  q.txt(name,u,4.378,2.178,1.341,.254,'neon','simhei',0)
  q.txt(['CITY','TRANSFER','COACH'][j],u,4.377,1.861,1.032,.112,'light','arialbd',0)
def exchange():
 layer('S15 • cash services island',0)
 q=Unit('servicesL1','外币兑换  ATM',(233.369,381.01,.044),-pi/2,8.795,4.159,3.129)
 B=q.B;P=q.P
 shell(q,'navy','ivory')
 q.txt('外币兑换',-2.871,-.492,3.565,1.764,.272,'neon','simhei',.039)
 q.txt('EXCHANGE',-1.164,-.49,3.541,1.318,.154,'light','arialbd',.016)
 q.txt('ATM',1.91,-.483,3.556,1.512,.407,'neon','arialbd',.016)
 # Three self-service kiosks recessed behind a shallow curved privacy wing.
 B('brushed',0,3.229,1.159,8.191,1.658,2.218)
 for i,name in enumerate(['外币兑换','境外银行卡取现','自动取款机','自动取款机']):
  u=-3.054+i*2.035
  col=['teagreen','indigo','wine','navy'][i]
  B('white',u,2.451,1.532,2.024,.259,2.937)
  B(col,u,2.269,2.639,2.012,.133,.659)
  q.txt(name,u,2.19,2.687,1.342,.19,'neon','simhei',.018)
  B('lamp',u,2.173,2.325,1.508,.034,.022)
  B('frame',u,2.051,.506,1.219,.811,.927)
  B('brushed',u,1.618,.549,1.154,.072,.795)
  B(col,u,1.827,1.546,1.218,.552,1.069)
  B('trim',u,1.513,1.622,.664,.157,.459)
  B('screen',u,1.429,1.631,.591,.035,.38)
  B('white',u,1.733,1.029,1.21,.896,.124)
  B('shadow',u,1.752,1.164,.491,.473,.238)
  B('mint',u,1.511,1.174,.341,.018,.022)
  for side in [-1,1]:
   B('brushed',u+side*.571,1.647,1.554,.088,.531,.969)
   B('blue',u+side*.505,1.547,1.452,.041,.046,.083)
  if i!=0:
   B('brushed',u-1.017,1.787,1.18,.096,1.102,2.209)
   B('bal',u-1.017,1.053,1.491,.085,.511,1.211)
 for side in (-1,1):
  B('navy',side*4.409,2.187,1.717,.092,4.012,3.253)
  q.sign('shuTrip'+str(side+2),side*4.462,2.244,1.808,1.419,2.721,side*pi/2,'tripLED')


def recliner(q,x,y,t):
 # One-piece side fairings and six separate bolsters on a tilting spine.
 P=lambda a,b,c:q.P(x+a,y+b,c)
 B=q.B
 B('rubber',x,y,.126,.746,1.189,.143)
 B('frame',x,y,.231,.859,1.246,.103)
 cover=['lemoHide','sandSeat','lemoHide'][t%3]
 shell='plumShell' if t%3!=1 else 'walnutBar'
 def pad(m,u,v,h,wx,wy,wz,lean=0):
  # Lateral rings of a soft rectangular pillow in its own pitched frame.
  def sp(value,p):return (1 if value>=0 else -1)*abs(value)**p
  prev=None
  for j in range(7):
   a=pi*(j/6-.5);d=sp(cos(a),.509)
   row=[]
   for i in range(12):
    b=tau*i/12;l=d*wy*sp(cos(b),.585);k=d*wz*sp(sin(b),.585)
    row.append(P(u+wx*sp(sin(a),.529),v+l*cos(lean)+k*sin(lean),h+k*cos(lean)-l*sin(lean)))
   if prev:
    for i in range(12):
     vtx=(prev[i-1],prev[i],row[i],row[i-1])
     face(m,vtx[1:] if j==1 else vtx[:3] if j==6 else vtx)
   prev=row
 pad(shell,0,.034,.441,.424,.636,.203)
 pad(cover,0,-.178,.609,.343,.424,.123,.146)
 pad(shell,0,.386,1.047,.456,.211,.621,.319)
 pad(cover,0,.176,.964,.312,.143,.434,.319)
 pad(cover,0,.354,1.413,.289,.13,.219,.337)
 pad('eggshell',0,.231,1.454,.187,.042,.111,.337)
 for j in [-1,1]:
  pad(shell,j*.394,-.111,.587,.097,.542,.29,-.104)
  pad(cover,j*.394,-.149,.842,.103,.41,.085,-.136)
  pad(cover,j*.347,.249,1.244,.106,.173,.293,.31)
  B('chrome',x+j*.331,y-.635,.729,.037,.067,.326)
  pad(shell,j*.188,-.632,.408,.184,.168,.267,-.402)
  pad(cover,j*.183,-.764,.443,.129,.099,.204,-.4)
 B('shadow',x+.392,y-.43,.958,.127,.233,.035)
 B('screen',x+.392,y-.43,.979,.097,.196,.012)
 B('mint',x+.391,y-.371,.987,.026,.013,.007)
def relax():
 layer('S13 • Lemobar relaxation lounge',0)
 q=Unit('massage','乐摩吧',(221.382,423.916,.045),pi/2,15.105,6.08,3.245)
 B=q.B;P=q.P
 shell(q,'lightwall','wood',True)
 # Tangerine capsule with two lines of small inset lettering.
 B('amberHood',0,-.479,3.664,2.44,.128,.734)
 for j in (-1,1):
  o=P(j*1.217,-.478,3.664)
  tube('amberHood',pos(o,q.r,0,-.063),pos(o,q.r,0,.063),.366,32,l=0)
 q.txt('乐摩吧',-.32,-.565,3.665,1.69,.497,'neon','simhei',.022)
 for j,name in enumerate(('专业','按摩')):q.txt(name,.864,-.565,3.8-.27*j,.55,.233,'neon','simhei',.013)
 for j in (-1,1):
  B('amberHood',j*5.324,-.455,3.657,4.382,.043,.063)
  B('amberHood',j*3.138,.828,1.536,.334,.38,3.011)
  B('light',j*3.138,.628,1.536,.057,.043,2.978)
  q.pot(j*6.251,1.317,.818)
  q.pot(j*2.227,1.027,.561)
  B('walnutBar',j*3.093,2.731,.431,.162,4.376,.781)
  B('silk',j*3.093,3.431,1.437,.036,3.815,1.289)
  B('brushed',j*3.093,3.439,2.101,.058,3.831,.036)
  for i in range(3):
   u=j*(4.032+i*1.129)
   recliner(q,u,4.189,i+int(j>0))
   q.pendulum(u,2.473,2.443,'oak',.938)
 for j in range(4):
  u=-1.986+j*1.316
  recliner(q,u,3.376,j+1)
  q.pendulum(u,1.332,2.288,'amberHood',.988)
 B('walnutBar',0,5.701,1.663,14.814,.478,3.096)
 for j in range(84):B('oak',-7.317+.176*j,5.412,1.687,.044,.071,3.05)
 B('shoplight',0,5.347,2.925,14.687,.104,.05)
 q.txt('乐摩吧',-.239,5.294,2.22,2.253,.499,'light','simhei',.042)
 for i in range(2):q.sign('shuTrip'+str(3-i*2),-4.97+i*9.94,5.296,1.629,1.234,2.481,0,'tripLED')
def lightbox(q,x,v,z,k,r):
 # End-wall campaigns keep a continuous circulation route along +X.
 q.B('trim',x,v,z,1.355,.089,2.658,angle=r)
 q.sign('shuTrip'+str(k),x+.05*sin(r),v-.05*cos(r),z,1.296,2.59,r,'tripLED')
def make():
 full();express();sichuan();convenience()
 travel(303.638,12)
 relax()
 travel(439.938,14)
 exchange()
