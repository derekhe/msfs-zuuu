"""Recessed shops with a real walk-in floor. Shelf inserts use the same atlas in both renderers."""
from core import *
from terminal import letters
from boards import show
from shopfit import objects,till,kitchen,table,card
import core
from shopplan import WEST
stores=[]
spec={
 'liangfen':('洞子口张老二凉粉','Cuisinewall','bronze','oak','simkai'),
 'dandan':('成都担担面','Cuisinewall','wood','oak','simkai'),
 'marketE':('成都特产','Marketwall','navy','oak','simhei'),
 'duck':('老鸭粉丝汤','Cuisinewall','wine','wood','simkai'),
 'eastSnack':('成都小面','Cuisinewall','wood','oak','simkai'),
 'eastMarket':('川渝特产商行','Marketwall','navy','oak','simkai'),
 'kioskG':('旅行便利店','Marketwall','blue','porcelain','simhei'),
 'flightbook':('飞行书店','Bookwall','bronze','pew','simkai'),
 'book':('几何之厦书店','Bookwall','wood','oak','simhei'),
 'panda':('熊猫生活馆','Pandawall','ink','lightwall','simhei'),
 'shop':('四川特产汇','Marketwall','navy','oak','simkai'),
 'cafe':('COFFEE','Espressowall','wood','wood','arialbd'),
 'latte':('luckin coffee','Espressowall','navy','pew','arialbd'),
 'mac':("McDonald's",'Fastwall','rubber','oak','arialbd'),
 'food':('途食汇','Cuisinewall','wood','pew','simhei'),
 'soup':('龙抄手','Cuisinewall','wood','mulberry','simkai'),
 'bean':('兵哥豌杂面','Cuisinewall','wood','oak','simkai'),
 'star':('STARBUCKS COFFEE','Espressowall','frame','wood','arialbd'),
 'tea':('天府茗茶','Bookwall','green','wood','simkai'),
 'noodle':('川味面馆','Cuisinewall','wine','oak','simkai'),
 'desk':('旅客服务','Bookwall','navy','porcelain','simhei'),
 'kfc':('KFC','Fastwall','lacquer','oak','arialbd'),
 'leshan':('豆相识  乐山小吃','Cuisinewall','bronze','wood','simhei'),
 'lawson':('LAWSON','Marketwall','blue','lightwall','arialbd'),
 'gift':('锦里伴手礼','Pandawall','green','pew','simkai'),
}
def shop(o,r,key,L,depth=5.64):
 txt,wall,coat,wood,f=spec[key]
 seed=random.Random(round(1e3+o[0]*19+o[1]*63))
 D=depth;A=L/2;H=3.47
 eat=wall in ('Cuisinewall','Fastwall','Espressowall')
 room='kitchen' if wall in ('Cuisinewall','Fastwall') else 'merchandise'
 def P(*v):return pos(o,r,*v)
 def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
 stores.append(dict(group=core.group,kind=key,sign=txt,front=o,heading=r,length=L,depth=D,light=P(0,D*.415,H-.255)))
 def lamp(x,y):
  cyl('trim',*P(x,y,H-.094),.097,.115,8,l=0)
  cyl('lamp',*P(x,y,H-.101),.015,.094,8,l=0)
 B('slab',0,D*.5,.01,L-.12,D,.032)
 B('ink',0,D-.08,2.09,L,.14,4.18,1)
 B('ivory',0,D*.49,H+.051,L,D+.46,.13)
 B('clad',0,D*.5,4.126,L,D,.18,1)
 B('wood' if key=='cafe' else 'porcelain',0,D-.255,H-.14,L-.29,.31,.28)
 for s in (-1,1):
  B('lightwall',s*(A-.09),D*.5,2.07,.18,D,4.09,1)
  B(coat,s*(A-.14),-.078,1.755,.27,.33,3.52)
  B('brushed',s*(A-.14),-.082,.11,.282,.34,.22)
  B('alum',s*(A-.22),D/2,.119,.12,D,.225)
  if key!='flightbook' and not eat:
   B(wood,s*(A-.35),D*.52,1.69,.34,D-.56,3.26)
   show(wall,P(s*(A-.555),D*.51,1.69),D-.61,3.24,r-s*pi/2,0,'merchandise')
 for j in (0,1):
  y=.74+j*(D-.74)*.57
  B('alum',0,y,H-.03,L-.58,.076,.056)
  n=round(L/1.22)
  for i in range(n):lamp((i+.5-n/2)*(L-.84)/n,y)
 B('shoplight',0,D-.72,H-.034,L-.56,.096,.034)
 # Independently placed rear bays provide real depth. End panels differ on wider outlets.
 m=max(1,round((L-.62)/6.91));w=(L-.62)/m
 for i in range(m):
  x=w*(i+.5-m*.5)
  art=wall
  if key=='leshan' and i==2:continue
  if i>0 and not eat:
   art={'Bookwall':'Pandawall','Espressowall':'Bookwall','Marketwall':'Pandawall','Pandawall':'Bookwall'}[wall] if i%2 else wall
  B(wood,x,D-.34,1.68,w,.42,3.38)
  show(art,P(x,D-.56,1.695),w-.034,3.29,r,0,room)
  for a in (-1,1):B(wood,x+a*(w*.5-.035),D-.57,1.68,.075,.105,3.36)
  B('brushed',x,D-.56,.06,w,.12,.099)
 # Merchandising modules. Place actual shelving about 3 m in front of the image plane.
 if eat:kitchen(key,L,D,r,P,B)
 for s in ([] if eat else [-1,1]):
  x=s*L*.264;y=1.64 if s<0 else 2.47
  b=min(L*.349,4.5)
  B('frame',x,y,.09,b-.17,.8,.12)
  B(wood,x,y,.506,b,.925,.8)
  B('porcelain',x,y,.945,b+.093,1.012,.086)
  B('light',x,y-.494,.852,b-.049,.056,.039)
  show(wall,P(x,y-.477,.473),b-.21,.579,r,0,'merchandise')
  for q in (-1,1):
   B(wood,x+q*(b/2-.04),y-.479,.535,.084,.071,.722)
  objects(key,x,y,b,r,P,B,seed,s)
  if s>0:till(P,B,.078*L,D-1.08,.996,r);B(wood,.078*L,D-1.08,.514,1.443,.771,.96)
  for a in (-1,1):
   B('white',x+a*b*.26,y-.24,1.061,.236,.026,.143)
   B('steel',x+a*b*.26,y-.23,.997,.275,.168,.024)
 if key in ('star','cafe'):
  B('frame',L*.211,-.022,1.761,.14,.246,3.52)
  B('frame',L*.451,-.032,1.747,.079,.227,3.5)
  v=P(.364*L,-.519,2.609)
  tube('green',v,add(v,mul(axis(r)[1],-.1)),.413,22,l=0)
  # Thin enamel cup and steam icon on a steel blade mount.
  B('frame',L*.364,-.15,3.14,.042,.94,.06)
  B('frame',L*.364,-.55,3.086,.037,.057,.203)
  def line(points,w):
   arc('white',[pos(v,r,i,-.112,j) for i,j in points],w,l=0)
  line([(-.219,.042),(.168,.042),(.157,-.071),(.124,-.137),(.063,-.162),(-.116,-.162),(-.175,-.127),(-.201,-.068),(-.219,.042)],.032)
  line([(.17,.011),(.244,.011),(.251,-.056),(.23,-.089),(.149,-.102)],.027)
  line([(-.236,-.204),(.211,-.204)],.028)
  for q in [-.097,-.018,.061]:line([(q+.014,.089),(q-.01,.151),(q+.018,.211),(q+.015,.242)],.023)
 if key in ('soup','leshan','food','noodle'):
  for i in range(round(L*6)):B('wood',-A+.08+i/6,.569,H-.087,.081,1.136,.215)
  for j in (-1,1):B('wood',j*(A-.21),.034,1.767,.373,.447,3.36)
 B(coat,0,-.196,H+.516,L,.55,1.13,1)
 B('shoplight',0,-.454,H-.025,L-.13,.102,.045)
 B('light',0,-.452,H+1.039,L-.097,.064,.056)
 size=.54 if f!='arialbd' else .474
 W=min(L*.828,(.826 if f!='arialbd' else .46)*len(txt))
 if key=='leshan':
  from cuisine import leshan
  leshan(L,D,r,P,B,H)
 else:letters(txt,P(0,-.536,H+.51),W,size,'neon',r,0,f=f,dep=.061)
 if key=='flightbook':
  for j in range(round(L*13)):
   B('gold',-A+.041+j/13,-.483,H+.508,.026,.036,.986)
  B('brushed',0,-.25,H-.12,L,.81,.136)
  for j in range(17):B('ivory',0,.389+j*.29,H-.081,L-.87,.104,.13)

def terminal_retail():
 # T2, integrated from 3F concession guide and official shop listings.
 # This occupies the secure side of the check-in concession strip. X=139-141 remains through traffic.
 layer('T2 • Gate-side shopping',0)
 for y,L,key in WEST:
  shop((144.03,y,8.437),-pi/2,key,L,5.64)
 # 13 door food market. Low two-seater tables and an upturned timber batten canopy.
 layer('T2 • 13 Food market',0)
 o=(239.29,141.3,8.44);r=-pi/2
 def P(*args):return pos(o,r,*args)
 def B(m,x,y,z,w,d,h):box(m,P(x,y,z),w,d,h,r,l=0)
 for s in [-1,1]:shop(P(s*7.64,0,0),r,'food' if s<0 else 'bean',15.21,4.97)
 B('ink',0,.06,4.77,30.66,1.18,.43)
 B('bronze',0,-.53,4.982,30.66,.127,.085)
 for i in range(113):
  x=(i-56)*.274;a=1.43*(abs(x)/15.344)**8
  beam('oak',P(x,-.11,4.99),P(x,-1.574,5.715+a),.095,.145,0)
  beam('bronze',P(x,-1.574,5.715+a),P(x,-1.047,6.06+a),.096,.144,0)
  if i:
   beam('wood',P(x,-1.047,6.06+a),P(x-.274,-1.047,6.06+1.43*(abs(x-.274)/15.344)**8),.223,.167,0)
 B('frame',0,-1.584,5.589,10.62,.224,1.094)
 letters('美食集市',P(-2.132,-1.786,5.602),4.553,.783,'neon',r,0,f='simkai',dep=.087)
 letters('Food Market',P(2.31,-1.786,5.477),4.019,.481,'eggshell',r,0,f='arialbd',dep=.055)
 for xx in (-9.35,0,9.35):
  B('oak',xx,-4.46,.63,7.55,.22,1.17)
  B('gold',xx,-4.46,1.226,7.67,.266,.042)
  for m in range(35):B('wood',xx+(m-17)*.211,-4.46,.67,.09,.26,1.019)
  for ix in [-2.72,-.902,.902,2.72]:
   a=xx+ix
   for j in [-1,1]:table(P,B,a,-4.46+j*1.183,r)
   v=P(a,-4.46,2.54)
   cyl('bronze',*v,2.385,.033,7,l=0)
   cyl('lamp',*add(v,(0,0,-.588)),.622,.188,9,l=0)
   for z in (-.616,.038):cyl('wood',*add(v,(0,0,z)),.06,.205,9,l=0)
  for j in (-1,1):B('brushed',xx+j*3.69,-4.46,2.511,.054,.054,4.981)
  B('wood',xx,-4.46,4.961,7.522,.129,.131)
 from snacks import market9
 market9()
 # Small stores either side of the 9 entrance. Maintain the vertical circulation paths.
 shop((239.29,570.6,8.44),r,'shop',12.91,4.98)
 shop((239.29,526.4,8.44),r,'tea',11.71,4.96)

