"""Photo-specific fitted counters. Common lightbox artwork, metres, local -Y frontage."""
from core import *
def dishes(P,x,y,z,r,n=5):
 for i in range(n):
  a=x+i*.271;b=y-.056*(i%2)
  cyl('porcelain',*P(a,b,z),.094,.068,12,.119,0)
  cyl(('clay','orange','honey','wine')[i%4],*P(a,b,z+.093),.003,.109,12,l=0)
  for k in range(6):
   u=cos(k*2.4)*.061;v=sin(k*2.4)*.059
   cyl(('ivory','honey','green')[k%3],*P(a+u,b+v,z+.096),.007,.022,5,l=0)
  for j in (-1,1):beam('oak',P(a+.103,b-.12+j*.009,z+.104),P(a-.097,b+.084+j*.009,z+.104),.007,.007,0)
def drinks(P,x,y,z,r):
 for a in range(5):
  for j in range(2):
   u=x+.075*a;v=y+j*.08
   c=('lacquer','wine','honey','bronze','green')[a]
   cyl(c,*P(u,v,z),.146,.032,8,l=0)
   cyl('gold' if a<3 else 'ivory',*P(u,v,z+.063),.039,.033,8,l=0)
   cyl(c,*P(u,v,z+.146),.026,.032,8,.014,l=0)
   cyl('steel',*P(u,v,z+.172),.022,.016,8,l=0)
def menu(key,x,y,z,w,h,r,P,B):
 B('frame',x,y,z,w+.054,.058,h+.056)
 sign(key,P(x,y-.033,z),w,h,r,0,'foodsign')
def leshan(L,D,r,P,B,H):
 # Long outlet has one open live kitchen, a shelving pass and a separate cold end.
 for s in (-1,1):
  u=s*(L/2-.241)
  B('oak',u,D/2,.619,.114,D-.42,1.186)
  B('bronze',u-.069*s,D/2,1.225,.038,D-.438,.052)
  B('shoplight',u-.073*s,D/2,1.187,.037,D-.46,.014)
  for j,key in enumerate((('Tofu','River','Noodles') if s<0 else ('Noodles','River','Tofu'))):
   poster(P,B,u-.028*s,1.381+1.44*j,2.203,.922,1.764,r,key,s)
 # Slotted service pass over a stack of nested bowls.
 B('brushed',.019,D-.562,1.697,6.228,.229,3.318)
 for i in range(29):B('trim',.037,D-.702,1.255+i*.063,6.185,.053,.009)
 B('oak',.037,D-.721,.546,6.198,.374,1.031)
 B('marble',.037,D-.727,1.109,6.233,.603,.101)
 for j in range(12):
  u=2.614-.477*j
  if 4<=j<=7:
   drinks(P,u-.066,D-.964,1.164,r)
  else:
   for i in range(4+j%4):cyl('porcelain',*P(u,D-.846,1.164+i*.056),.077,.092,10,.166,0)
 for j in range(2):
  B('steel',.023,D-.884,1.907+j*.548,6.228,.572,.067)
  B('shoplight',.023,D-1.152,1.873+j*.548,6.177,.037,.027)
  for i in range(13):
   u=(i-6)*.457
   cyl('bronze',*P(u,D-.904,1.941+j*.548),.282,.137,10,l=0)
   cyl('wood',*P(u,D-.904,2.223+j*.548),.041,.144,10,l=0)
   cyl('white',*P(u,D-.904,2.042+j*.548),.111,.138,10,l=0)
 B('brushed',6.043,D-.359,1.543,6.051,.336,3.08)
 B('wood',6.043,D-.53,1.573,6.047,.208,3.16)
 for j in range(38):B('oak',3.126+j*.159,D-.661,1.572,.069,.09,3.142)
 for j in (3.965,5.26):fridge(P,B,j,D-1.113,.039,r,1.27)
 for j,art in enumerate(('River','Tofu','Noodles')):poster(P,B,6.451+j*.974,D-.751,1.978,.862,1.697,r,art)
 # Corner seating against the wood panelling.
 from shopfit import table
 table(P,B,7.42,2.979,r)
 w=8.69
 B('wood',0,-.493,H+.51,L-.122,.048,1.023)
 for s in (-1,1):
  for i in range(int((L-w-.18)/.078/2)):
   B('bronze',s*(w/2+.084+.078*i),-.54,H+.51,.03,.089,1.035)
  B('gold',s*(w/2+.018),-.551,H+.51,.032,.078,1.076)
  for a in [.008,1.014]:
   B('shoplight',s*(L+w)*.25,-.531,H+a,(L-w)*.5-.076,.052,.035)
 sign('Leshan',P(0,-.541,H+.51),w,1.039,r,0,'foodsign')
 W=L-.78;x=-.135*W;y=D-2.36;b=W*.662
 menu('Snacks',x-.114*b,y-.50,.55,5.316,.652,r,P,B)
 # Long suspended lightbox, two metal channels and split service hatch.
 v=y-.229
 menu('Bowls',x+.018*b,v,2.802,5.78,.695,r,P,B)
 for s in (-1,1):
  B('brushed',x+.018*b+s*2.691,v,3.284,.047,.045,.324)
 B('shoplight',x+.018*b,v,2.413,5.721,.105,.04)
 dishes(P,x-.223*b,y-.119,1.072,r)
 drinks(P,x+.255*b,y-.332,1.072,r)
 for xx in (-W*.326,-W*.092,W*.221):
  dishes(P,xx-.294,1.177,.784,r,2)
  drinks(P,xx+.126,1.18,.784,r)
 for a in [-1,1]:
  u=x+a*b*.41
  B('oak',u,y-.27,1.089,.448,.188,.036)
  menu('Snacks',u,y-.31,1.238,.404,.208,r,P,B)

def poster(P,B,x,y,z,w,h,r,art,s=0):
 # s=+1 on the right wall, -1 on the left, zero at the rear.
 dx=-s if s else 0;dy=0 if s else -1
 v=P(x,y,z);a=r-s*pi*.5
 box('bronze',v,w+.066,.053,h+.069,a,0)
 box('wood',P(x+.03*dx,y+.03*dy,z),w+.03,.021,h+.03,a,0)
 sign(art,P(x+.045*dx,y+.045*dy,z),w,h,a,0,'wallart')
def fridge(P,B,x,y,z,r,w=1.18):
 B('frame',x,y,z+1.085,w,.736,2.17)
 B('steel',x,y-.357,z+1.079,w-.03,.049,2.07)
 for j in (-1,1):
  u=x+j*w*.233
  sign('Drinks',P(u,y-.387,z+1.131),w*.456,1.727,r,0,'wallart')
  B('alum',x+j*w*.017,y-.397,z+1.161,.019,.041,1.779)
  B('rubber',x+j*w*.054,y-.461,z+1.049,.032,.069,.43)
  for t in [-1,1]:B('trim',x+j*w*.054,y-.424,z+1.049+t*.202,.032,.07,.032)
  B('light',x+j*w*.454,y-.411,z+1.15,.016,.017,1.681)
 B('lamp',x,y-.397,z+2.044,w-.12,.03,.056)
 for i in range(4):B('trim',x,y-.391,z+.096+.033*i,w*.819,.032,.009)
def chongqing(o,r):
 import core
 from retail import stores
 from shopfit import till
 from terminal import letters
 layer('170 • Shibati | Chongqing noodles',0)
 def P(*args):return pos(o,r,*args)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 L=5.73;A=L*.5;D=8.89;H=3.19
 stores.append(dict(group=core.group,kind='shibati',sign='十八梯邓凳面 · 重庆小面',front=o,heading=r,length=L,depth=D,light=P(0,3.21,H-.19)))
 B('slab',0,D/2,.008,L-.04,D,.046)
 B('ink',0,D-.084,2.34,L,.163,4.644,1)
 B('porcelain',0,D/2,H+.08,L,D+.461,.174)
 B('frame',0,D/2,4.482,L,D,.146,1)
 for s in (-1,1):
  u=s*(A-.099)
  B('ink',u,D/2,2.272,.186,D,4.541,1)
  B('glaze',s*(A-.198),D/2,1.61,.041,D-.016,3.132)
  B('porcelain',s*(A-.235),D/2,.54,.093,D-.19,1.035)
  B('brushed',s*(A-.262),D/2,.107,.082,D-.18,.159)
  B('shoplight',s*(A-.249),D/2,1.089,.069,D-.16,.038)
  # Glossy narrow tiled wall, stagger-free joints as in the photographic reference.
  for i in range(1,54):B('grey',s*(A-.224),.164*i,2.121,.013,.008,2.038)
  for i in range(13):B('grey',s*(A-.223),D/2,1.174+.162*i,.015,D-.25,.008)
  B('rubber',s*(A-.168),-.04,1.649,.339,.57,3.226,1)
  B('steel',s*(A-.341),-.043,1.58,.035,.54,3.142)
 # Recessed glossy canopy and circular nozzles. The top steps back under the barrel vault.
 B('rubber',0,-.051,3.586,L,.669,.847,1)
 sign('Deng',P(0,-.393,3.591),L-.108,.708,r,0,'foodsign')
 B('glaze',0,-.011,4.651,L,.576,1.261,1)
 B('rubber',0,-.028,5.489,L,.579,.435,1)
 B('glaze',0,-.004,5.835,L,.552,.262,1)
 B('glaze',0,.238,5.172,L,.235,1.558,1)
 for i in range(-2,3):
  u=i*1.155
  tube('frame',P(u,-.325,5.489),P(u,-.382,5.489),.194,14,l=0)
  tube('rubber',P(u,-.383,5.489),P(u,-.436,5.489),.147,14,.127,0)
  tube('screen',P(u,-.437,5.489),P(u,-.46,5.489),.087,12,l=0)
 for u in (-A+.015,-1.392,1.392,A-.015):B('rubber',u,-.312,4.634,.019,.052,1.284)
 # Right counter and shutter, satin plinth, mint glow, order window.
 B('brushed',0,.737,2.947,L-.562,.326,.478)
 B('wine',1.241,.955,2.488,2.632,.232,.446)
 letters('地道重庆小面',P(1.241,.822,2.477),2.01,.184,'neon',r,0,f='simhei',dep=.014)
 B('shoplight',1.241,.874,2.247,2.596,.094,.034)
 B('brushed',1.201,1.062,.523,2.433,.845,.979)
 B('shoplight',1.201,.627,.144,2.385,.048,.034)
 B('marble',1.202,1.066,1.033,2.537,.956,.096)
 B('steel',1.207,.638,.087,2.399,.095,.105)
 menu('Bowls',1.255,.603,.586,2.118,.442,r,P,B)
 till(P,B,1.068,1.282,1.086,r)
 drinks(P,.18,.776,1.081,r)
 B('white',.793,.744,1.254,.404,.058,.334)
 sign('Bowls',P(.795,.702,1.278),.366,.137,r,0,'foodsign')
 sign('Snacks',P(.795,.702,1.137),.366,.112,r,0,'foodsign')
 # Worktop, food handover shelf and open kitchen.
 B('brushed',.369,3.993,.513,.739,5.141,.965)
 B('marble',.362,4.003,1.033,.86,5.177,.096)
 dishes(P,.277,2.16,1.084,r,2)
 for j in range(2):
  for i in range(6):cyl('porcelain',*P(.225+j*.257,3.52,1.083+i*.039),.068,.072,10,.102,0)
 B('brushed',2.241,4.31,.527,.731,5.18,1.04)
 B('alum',2.236,4.309,1.041,.77,5.327,.085)
 B('steel',2.191,4.342,2.272,.955,5.02,.338)
 for i in range(3):
  u=3.199+i*.987
  cyl('steel',*P(2.17,u,1.079),.339,.24,16,l=0)
  cyl('frame',*P(2.17,u,1.427),.026,.25,16,l=0)
  cyl('trim',*P(2.17,u,1.454),.047,.042,8,l=0)
 for i in range(17):B('frame',1.697,2.08+i*.276,2.252,.051,.104,.185)
 B('light',1.727,4.31,2.093,.089,5.016,.044)
 for j in range(11):B('alum',2.216,1.748,1.709+j*.086,.705,.081,.075)
 B('ink',.087,3.934,2.547,.145,5.739,.769)
 sign('Bowls',P(.01,3.934,2.547),5.612,.678,r-pi/2,0,'foodsign')
 for j in (-1,1):B('steel',.082,3.934+j*2.4,3.053,.066,.058,.34)
 fridge(P,B,1.381,D-.598,.034,r,1.664)
 # Side two-tops, stainless box-frame stools with terracotta pads.
 for i in range(4):
  v=1.587+i*1.721
  B('frame',-1.875,v,.395,.216,.24,.745)
  B('steel',-1.875,v,.055,.61,.45,.054)
  B('oak',-1.875,v,.761,1.391,.727,.098)
  B('wood',-2.371,v,.916,.143,.213,.197)
  B('white',-2.371,v,1.031,.066,.127,.099)
  if i in [0,3]:dishes(P,-2.038,v,.813,r,2)
  for j in (-1,1):
   for u in (-2.226,-1.518):
    h=v+.609*j
    for s in (-1,1):
     B('steel',u+.18*s,h,.244,.035,.356,.427)
     B('wood',u,h+.172*s,.349,.384,.044,.068)
    B('clay',u,h,.466,.442,.387,.075)
 B('clay',-1.193,D-.581,.459,2.646,.574,.182)
 B('clay',-1.193,D-.326,.786,2.646,.185,.748)
 B('wood',-1.193,D-.277,1.819,2.712,.153,1.28)
 B('bronze',-1.193,D-.371,1.816,2.58,.056,1.179)
 letters('重 庆',P(-1.193,D-.422,1.88),1.32,.512,'neon',r,0,f='simkai',dep=.021)
 for k in (-1,1):B('shoplight',-1.193,D-.421,1.814+k*.54,2.497,.072,.032)
 for i,key in enumerate(('Noodles','River','Tofu','Noodles')):
  poster(P,B,-2.601,1.752+1.748*i,1.975,.824,1.531,r,key,-1)
 # Standing chalkboard on a timber easel does not cross the queue line.
 for j in [-1,1]:
  u=2.177+j*.243
  for s in [-1,1]:beam('wood',P(u,.029+s*.223,.039),P(u,.034,1.244),.044,.048,0)
 B('wood',2.177,-.062,.396,.55,.044,.055)
 poster(P,B,2.177,-.118,.896,.492,.906,r,'Noodles')
 for j in range(5):
  for i in range(5 if j==0 else 3):
   u=(i-2)*1.023
   v=.347+j*1.865
   cyl('alum',*P(u,v,3.137),.054,.097,9,l=0)
   cyl('lamp',*P(u,v,3.131),.013,.075,9,l=0)

