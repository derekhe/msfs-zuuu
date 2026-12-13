"""T1 A • public departures. Architectural reconstructions and authored merchandising.
Airport photos: black fascia, bronze grille, side totems, red and pearl make-up bays.
The shop depth / run is a fit to the published area, not a measured lease line.
"""
from core import *
from chengdu_dining import Unit
from shopfit import till
from terminal import letters
from boards import show
from intl_plan import *
def shell(q,skin='dfWhite',roof='dfWhite',floor='tile'):
 P,B=q.P,q.B;a=q.a;D=q.d;H=q.h
 B(floor,0,.5*D,.003,q.w+.22,D+.33,.038,1)
 for s in (-1,1):
  B(skin,s*(a-.072),D*.5,H*.5,.144,D,H,1)
  B('dfBrass',s*(a-.153),D*.5,.104,.032,D,.183)
 B(skin,0,D-.097,H*.5,a*2,.182,H,1)
 B(roof,0,D*.5,H+.088,q.w+.08,D+.08,.181,1)
 B('dfBrass',0,-.135,.029,q.w+.19,.073,.017)
 B('dfPewter',0,-.067,.032,q.w+.19,.041,.019)
def lightbox(q,key,x,y,z,w,h,angle=0,mat='dfLight',trim='dfBlack'):
 q.B(trim,x,y,z,w+.108,.122,h+.114,angle=angle)
 o=pos(q.P(x,y,z),q.r+angle,0,-.067,0)
 sign(key,o,w,h,q.r+angle,0,mat)
def stock(q,x,y,z,w,h,num,angle=0,rails=True):
 # Face, shelves and projecting lip sit at different depths, allowing parallax.
 a=q.r+angle;o=q.P(x,y,z)
 if rails:
  sign('dfShelf'+str(num%4),o,w,h,a,0,'dfWall')
 else:
  # A waist-high cabinet is only two product rows, with a little variation per bay.
  u,v,U,V=atlas['dfShelf'+str(num%4)]
  sec=(int(round(x*4))+int(y))%3
  b=v+(V-v)*(.005,.182,.381)[sec]
  c=v+(V-v)*(.382,.577,.772)[sec]
  plate('dfWall',o,w,h,axis(a)[0],Z,[(u,b),(U,b),(U,c),(u,c)],0)
  box('dfBrass',pos(o,a,0,-.021,-.013),w,.046,.013,a,0)
 if rails:
  for j in (.011,.196,.383,.58,.777,.991):
   box('dfBrass',pos(o,a,0,-.028,(j-.5)*h),w,.093,.011,a,0)
   box('dfMilk',pos(o,a,0,-.079,(j-.5)*h-.009),w,.009,.009,a,0)
def flacon(q,x,y,z,idx,kind=0):
 P=q.P;B=q.B
 c=['dfRed','dfPink','dfMilk','dfHoney','dfWhite','scSky','dfBrass','blue'][idx%8]
 if kind==2:
  c=['dfBottle','wine','dfCherry','dfBottle'][idx%4]
  cyl(c,*P(x,y,z),.202,.048,7,l=0)
  cyl(c,*P(x,y,z+.202),.044,.048,7,.019,l=0,caps=False)
  cyl('dfBrass' if idx%3 else 'dfRed',*P(x,y,z+.241),.099,.019,7,l=0)
  cyl('ivory' if idx%4 else 'dfBlack',*P(x,y,z+.036),.103,.049,7,caps=False,l=0)
 elif idx%3==0:
  cyl(c,*P(x,y,z),.094,.065,10,l=0)
  cyl('chrome',*P(x,y,z+.09),.044,.068,10,l=0)
  B('dfWhite',x,y-.065,z+.055,.052,.007,.026)
 elif idx%3==1:
  B(c,x,y,z+.069,.088,.065,.138)
  B('dfBrass',x,y,z+.159,.057,.049,.045)
  B('dfWhite',x,y-.035,z+.072,.055,.006,.051)
  B('dfPewter',x,y-.039,z+.08,.034,.004,.006)
 else:
  B(c,x,y,z+.102,.104,.076,.204)
  B('dfBrass',x,y-.041,z+.142,.082,.008,.012)
  for d in (.069,.079,.089):B('dfPewter',x,y-.041,z+d,.064,.004,.004)
def salon(q,ix,brand):
 # The back wall is split into twelve bays with projecting cabinets.
 P=q.P;B=q.B
 pitch=(q.w-1.864)/12
 x=(ix-5.5)*pitch
 y=q.d-.413
 base=brand in (8,9,10,11)
 trim='dfBlack' if brand in (1,2,4,5,6,7,8,9) else 'dfRed'
 if base:trim='dfCherry' if ix%2 else 'dfBlack'
 B(trim,x,y,1.797,pitch-.016,.418,3.612,1)
 B('dfBrass',x-pitch/2+.017,y-.226,1.739,.039,.091,3.401)
 B('dfBlack',x,y-.343,.145,pitch-.156,.473,.229)
 B('dfWhite' if not base else 'dfCherry',x,y-.387,.367,pitch-.183,.469,.38)
 # Fixed racks and lightboxes vary with the photographed brand.
 back=ix%2+2 if base else [0,1,0,0,1,1,0,1][brand]
 for i in [-1,1]:
  stock(q,x+i*1.195,y-.224,1.745,.798,2.305,back)
  B('dfBrass',x+i*1.66,y-.305,1.747,.047,.168,2.413)
 if base:
  stock(q,x,y-.225,1.755,1.428,2.304,2+(1-ix%2))
  lightbox(q,'poster'+str(4+ix%4),x,y-.562,2.383,1.283,1.061,mat='postLight',trim='dfBrass')
 else:
  B('dfWhite',x,y-.238,1.554,1.496,.053,1.91)
  lightbox(q,'dfBeauty'+str([1,2,1,0,3,0,2,3][brand]),x,y-.359,2.078,1.149,1.645,trim=trim)
  for j in range(2):
   B('dfBrass',x,y-.517,.621+.351*j,1.482,.55,.037)
   B('dfMilk',x,y-.802,.612+.351*j,1.413,.026,.023)
   for t in range(8):flacon(q,x+(t-3.5)*.161,y-.717,.642+.351*j,3*(t%2)+brand+j)
 B(trim,x,y-.199,3.22,pitch-.088,.351,.536)
 sign('dfLogo'+str(brand),P(x,y-.381,3.222),2.332,.432,q.r,0,'dfLetters')
 B('dfMilk',x,y-.451,2.948,pitch-.078,.066,.036)
 # Articulated light tracks.
 for k in [-1,0,1]:
  u=x+k*.86
  B('dfBlack',u,y-1.393,3.728,.086,.097,.164)
  tube('dfBlack',P(u,y-1.415,3.711),P(u,y-1.327,3.534),.066,8,l=0)
  tube('neon',P(u,y-1.327,3.533),P(u,y-1.318,3.516),.053,8,l=0)
def island(q,x,y,number,brand,kind=0):
 # Peninsula counters, sample products, tester mirrors and small spot-lit ends.
 B=q.B;P=q.P
 w=2.764 if kind!=2 else 3.131
 c=['dfBlack','dfWhite','dfRed','dfWhite','dfBlack','dfCherry'][number%6]
 trim='dfBrass' if c not in ('dfCherry','dfWhite') else 'dfBlack'
 B('dfBlack',x,y,.122,w-.056,1.209,.209)
 B(c,x,y,.569,w,1.241,.77)
 B('dfBrass',x,y,.251,w+.016,1.26,.037)
 B(trim,x,y,.972,w+.037,1.293,.093)
 B('dfWhite',x,y,1.018,w,.1+1.164,.045)
 B(c,x,y+.072,1.258,w-.05,.535,.434)
 for i in (-1,0,1):
  stock(q,x+i*(w-.171)/3,y-.628,.605,(w-.231)/3,.542,number%2+(2 if kind==2 else 0),rails=False)
  B('dfMilk',x+i*(w-.171)/3,y-.661,.888,(w-.198)/3,.043,.026)
 for cut in [-1,1]:
  B('dfBrass',x+cut*(w-.171)/6,y-.661,.587,.022,.105,.593)
 B('dfPewter',x,y-.667,.334,w-.073,.104,.025)
 if kind!=2:
  B(trim,x,y+.154,1.616,w-.36,.108,.358)
  sign('dfLogo'+str(brand),P(x,y+.154-.061,1.623),1.866,.241,q.r,0,'dfLetters')
  for j in [-1,1]:
   for i in range(4):
    u=x+j*(.261+.166*i)
    B('dfMilk',u,y-.377,1.075,.152,.279,.066)
    flacon(q,u,y-.416,1.11,brand*2+i%2)
  for s in [-1,1]:
   off=s*w*.5
   B(trim,x+off,y,.904,.082,.822,1.783)
   lightbox(q,'dfBeauty'+str((brand+number)%4),x+off+s*.049,y,.885,.693,1.411,angle=pi*.5*s,trim=trim)
  if number%2:
   p=P(x,y-.197,1.33)
   cyl('chrome',*P(x,y-.351,1.044),.269,.023,8)
   tube('dfBrass',P(x,y-.299,1.411),P(x,y-.359,1.411),.162,14,l=0)
   tube('chrome',P(x,y-.361,1.411),P(x,y-.365,1.411),.147,14,l=0)
 else:
  for i in range(9):
   flacon(q,x+.293*(i-4),y-.373,1.042,number*6+i,2)
   B(['dfRed','dfCherry','dfBottle'][number%3],x+.293*(i-4),y+.022,1.687,.225,.214,.429)
   B('dfBrass',x+.293*(i-4),y-.089,1.735,.169,.013,.022)
  B('dfCherry',x,y-.327,1.70,2.513,.074,.367)
  sign('dfLogo'+str(brand),P(x,y-.368,1.704),1.963,.245,q.r,0,'dfLetters')
def duty():
 a=WIDTH/2
 q=Unit('A-DF','出境免税店',DUTY,0,WIDTH,10.4,3.826)
 P,B=q.P,q.B
 layer('A • international duty free | canopy and display',0)
 shell(q,'dfBlack','porcelain','dfWhite')
 for x in (-17.291,-5.803,5.803,17.291):
  B('dfMilk',x,4.81,3.806,10.584,7.817,.012)
  B('dfWhite',x,4.81,3.76,10.344,7.578,.044)
  for s in (-1,1):
   B('dfBlack',x,4.81+s*3.132,3.726,9.351,.131,.067)
   for j in range(-4,5):
    q.light(x+j*1.046,4.81+s*3.132,3.691)
 for x in (-15.11,-10.45,-5.6,0,5.6,10.45,15.11):
  B('dfBlack',x,5.291,3.68,.089,7.691,.073)
  for j in range(5):q.light(x,2.042+1.31*j,3.654)
 B('dfBlack',0,8.267,3.821,q.w-.175,.161,.103)
 # Set in a champagne perforated pelmet as in the official storefront photos.
 B('dfBlack',0,-.237,3.518,q.w+.193,.532,.934,1)
 B('dfBrass',0,-.148,3.965,q.w+.231,.791,.058,1)
 B('dfMilk',0,-.499,3.036,q.w+.17,.071,.04,1)
 for j in range(178):
  x=(j-88.5)*.255
  B('dfBrass',x,.456,3.015,.033,1.848,.107)
  if min(abs(x-11.297),abs(x+11.297))>4.552:
   B('dfBrass',x,-.53,3.516,.036,.073,.849)
 for j in range(9):B('dfBrass',0,-.368+j*.219,3.031,q.w,.016,.062)
 for x in (-11.297,11.297):
  B('dfBlack',x,-.55,3.518,9.266,.148,.919)
  sign('dfBanner',P(x,-.634,3.512),8.466,.885,q.r,0,'dfLetters')
 for j,x in enumerate([-a+.861,-5.648,0,5.648,a-.861]):
  B('dfBlack',x,.133,1.493,1.643,.842,3.1,1)
  key='dfBeauty'+str((j*5+1)%4) if j>1 else ('ring' if j==1 else 'time')
  lightbox(q,key,x,-.373,1.574,1.287,2.533,mat='dfLight' if j>1 else 'adLed')
  for s in (-1,1):
   B('dfBrass',x+s*.751,-.44,1.545,.031,.061,2.952)
   B('dfBrass',x+s*.819,.166,1.545,.029,.906,2.879)
 # Cream glazed floor panels and low thresholds.
 for i in range(38):B('silver',(i-18.5)*1.2,5.117,.022,.007,10.402,.002)
 for i in range(9):B('silver',0,.352+i*1.17,.022,q.w,.007,.002)
 layer('A • 香化与精品 | beauty hall',0)
 for ix,brand in enumerate([10,9,11,10,9,8,0,1,2,3,4,5]):salon(q,ix,brand)
 for i,x in enumerate([2.711,7.621,14.999,19.711]):
  for j,y in enumerate([2.814,6.176]):
   island(q,x,y,2*i+j,[3,2,1,0,6,7,5,4][2*i+j])
 # Dior and biotherm detail on the side walls, face towards the centre aisle.
 for side in [-1,1]:
  x=(a-.249)*side;r=-side*pi*.5
  brand=6 if side>0 else 9
  for j in range(6):
   y=1.477+j*1.366
   stock(q,x,y,1.401,1.316,1.861,j%2+(2 if side<0 else 0),r)
   B('dfBlack',x-side*.017,y,.196,.408,1.362,.389)
   if j in (1,4):lightbox(q,'dfBeauty'+str(j%4) if side>0 else ('time' if j==4 else 'ring'),x-side*.138,y,1.553,1.261,2.07,angle=r,mat='dfLight' if side>0 else 'adLed')
   B('dfBlack',x-side*.016,y,2.839,.495,1.375,.588)
   if j in (1,4):sign('dfLogo'+str(brand),P(x-side*.273,y,2.852),2.019,.422,r,0,'dfLetters')
 layer('A • spirits and Chengdu gifts',0)
 for i,x in enumerate([-19.532,-15.013,-7.49,-2.79]):
  for j,y in enumerate([2.754,6.212]):
   island(q,x,y,2*i+j,[10,11,9,9,11,10,8,9][i*2+j],2)
 # Staff tills, card readers and drawered sample boxes.
 for x in (-3.175,3.175):
  B('dfWhite',x,.409,.498,3.024,.837,.979)
  B('dfBlack',x,.403,1.029,3.058,.885,.08)
  B('dfBrass',x,-.016,.167,3.026,.035,.136)
  q.txt('收银台',x,-.022,.709,.756,.242,'dfBlack','simhei')
  q.txt('CASHIER',x,-.021,.412,.926,.141,'dfPewter','arialbd')
  till(P,B,x-.36,.487,1.072,0)
  B('dfTeal',x+.74,.416,1.148,.27,.246,.151)
def build():
 asset('T1-A')
 duty()
 from intl_service import build as service
 service()
if __name__=='__main__':
 from airside import pier
 from retail import stores
 pier('T1-A',-152,72,1725,1)
 Path('work/a-stores.json').write_text(json.dumps(stores,ensure_ascii=False,indent=1),encoding='utf8')
 dump('work/international.pkl')
