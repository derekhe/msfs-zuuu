"""Airport South 4th Rd. SCAL offices seen from the elevated road.
Approximate floor heights, modular facade. No aerial photo or billboard baked onto the geometry.
"""
from precinct import *
from camphor import tree

ID=464338783
R=radians(-1.03)
origin=(1238.856,809.32,0)
def P(x,y,z=0):return pos(origin,R,x,y,z)
def B(m,x,y,z,a,b,h,l=0):box(m,P(x,y,z),a,b,h,R,l)
def track(m,a,b,w,l=0):beam(m,P(*a),P(*b),w,w,l)
def shape(a,b,x,y):return Polygon([P(u,v)[:2]for u,v in [(a,b),(x,b),(x,y),(a,y)]])
def facade_mark(x,z):
 # Original nocturnal panda pattern drawn in the coordinates of the folded facade.
 def oval(x,y,a,b,t=0):
  c,s=cos(t),sin(t)
  return ((c*x+s*y)/a)**2+((c*y-s*x)/b)**2<1
 a=abs(x)
 if oval(a-2.93,z-2.4,.47,.472):return 'scPearl'
 if oval(a-2.59,z-2.06,.934,.943):return 'scDim'
 if oval(a-3.66,z-1.49,2.05,3.18,.58):return 'scDim'
 if oval(a,z+1.596,1.4,.926) or a<.31 and -3.12<z<-1.42:return 'scDim'
 if a<3.07 and abs(z-(-3.86+.236*(a-1.57)**2))<.311:return 'scDim'
 if oval(x,z-.83,10.28,9.763):return 'scPearl'
 if oval(a-7.61,z-8.471,3.56,3.37):return 'scDim' if oval(a-7.61,z-8.471,2.99,2.83) else 'scPearl'
 if oval(a-5.84,z+10.16,3.66,4.89,.53):return 'scDim'
 if oval(x,z+12.49,9,6.04):return 'scPearl'
 return 'scBlue' if z<(-7.44+3.33*cos(.23*a+.42)) or z>(13.67-3.46*cos(a*.38)) else 'scDim'
def envelope():
 layer('绿玻璃窗带与铝板 · bands and mullions',1)
 def curve(x,y,r,p,q,N):return [(x+r*cos(radians(i)),y+r*sin(radians(i))) for i in np.linspace(p,q,N+1)]
 # Points progress right to left as seen from the airport road.
 route=[(0,19.41),(5.48,19.41)]+curve(8.99,20.354,3.51,180,90,7)+[(23.566,23.864),(37.841,38.15)]+curve(41.351,50.87,3.51,180,90,7)+[(41.44,59.56),(59.59,59.56),(59.59,17.9),(48.162,-.21),(0.,-.21)]
 xtra=[(0,19.41)]
 wall=Polygon([P(*p)[:2]for p in route])
 extrude('scUmber',wall,-1.23,6.927,'stone',2)
 flat('scPanel',wall,36.932,2)
 def screen(a,b,idx):
  ax,ay=a;bx,by=b
  w=dist(a,b);r=atan2(by-ay,bx-ax);tx,ty=cos(r),sin(r)
  def V(u,z,d=0):return P(ax+u*tx-d*ty,ay+u*ty+d*tx,z)
  def belt(m,u,v,z,h,d=0,l=1):
   quad(m,V(u,z,d),V(u,z+h,d),V(v,z+h,d),V(v,z,d),l=l)
  centre=idx==10
  curved=2<=idx<=8 or 12<=idx<=18
  front=1<=idx<=19
  wing=idx in (0,19)
  k=round(w/(1.128 if centre else 1.344)) if w>1.347 else 1
  glass=['scSea','scPane','scSky','scDark','scSky','scFog','scSea']
  top=36.91 if front and not wing else 42.16
  if wing:top=42.16
  base=5.663
  belt('scSea' if centre else 'scPanel',0,w,base,top-base,-.042,2)
  belt('scCap',0,w,top-.19,.197,.001,2)
  belt('scSky',0,w,1.246,3.015,.052)
  for j in range(k):
   u=j*w/k;v=(j+1)*w/k
   belt('scAlloy',u,u+.041,1.23,3.103,.064,0)
   for i in range(8 if top<40 else 9):
    z=base+i*3.78
    z0=z if centre else z+.234
    h=3.766 if centre else (1.613 if curved else 2.036)
    col=glass[(i*541+j*13+idx*3+i*j*23)%7]
    if not centre and not front and (i*3+j*19+i*j)%11 in [3,7]:col='scOffice'
    if not wing:
     belt(col,u,v,z0,h,.018)
     if centre:belt('scAlloy',u,v,z0+2.315,.049,.063,0)
     else:
      belt('scPanel' if (i+j)%5 else 'scTile',u,v,z0+h,3.772-h,.029,1)
      belt('scCap',u,v,z0+h,.036,.065,0)
      if j%5==2:belt('scCap',u,v,z0+.543,.043,.063,0)
     belt('scAlloy',u,u+.052,z0,h,.061,0)
    else:
     belt('scPanel',u,v,z,3.74,.009)
     belt('scCap',u,u+.027,z,3.77,.038,0)
   belt('scCap',u,u+.017,base,top-base,.053,0)
  if centre:
   belt('scSea',0,w,35.893,1.176,.043)
   belt('scCap',0,w,36.854,.077,.093)
  if not wing and not centre and front:
   for i in range(3):
    belt('scAlloy',0,w,36.341+.235*i,.067,.049,0)
  if front and not wing:
   # Narrow LED bars fold continuously over the three front planes.
   count=max(1,round(w/.717))
   for j in range(count):
    u=(j+.5)*w/count
    x=(ax+(bx-ax)*u/w-30.704+ay+(by-ay)*u/w-31.007)*.7071
    last=None;start=0
    for iz in range(53):
     m=facade_mark(x,(iz-24)*.58)if iz<52 else None
     if last!=m and last:
      belt(last,u-.038,u+.038,5.79+start*.59,(iz-start)*.59,.133,1)
      start=iz
     last=m
   belt('scHeat',0,w,36.93,.107,.013,1)
 for i,(a,b)in enumerate(zip(route,route[1:]+xtra)):screen(a,b,i)
 # The main parapets and two curved glazed stairs.
 layer('Crown | 幕墙收口',1)
 for x,y,w,d in [(24.106,9.581,48.224,19.64),(50.434,35.052,18.327,49.143)]:
  B('scTile',x,y,39.506,w-.116,d-.116,5.163,2)
  B('scPanel',x,y,42.158,w,d,.209,2)
  B('zinc',x,y,42.284,w-.749,d-.748,.089,1)
  for s in (-1,1):
   B('scPanel',x+s*(w-.1)/2,y,42.59,.144,d,.639)
   B('scPanel',x,y+s*(d-.1)/2,42.59,w,.144,.639)
  for i in range(5):
   u=x+(i-2)*(w-.59)*.17
   B('alum',u,y,43.013,2.041,3.694,1.532)
   for s in [-1,1]:cyl('scAlloy',*P(u,y+s*.839,43.775),.172,.706,9,l=0)
 for x,y in [(2.694,18.769),(42.03,57.741),(35.21,26.424)]:
  boss=x>30 and x<40;r=6.982 if boss else 3.082
  lo=36.817 if boss else .014;H=3.73 if boss else 42.319
  cyl('scDark',*P(x,y,lo),H,r,20,l=2)
  for i in range(16):
   a=i*pi/8
   xx=x+(r+.023)*cos(a);yy=y+(r+.023)*sin(a)
   cyl('scAlloy',*P(xx,yy,lo),H,.055,5,l=0,caps=False)
  for j in range(1 if boss else 10):
   z=lo+1.23+j*4.146
   cyl('scCap',*P(x,y,z),.182,r+.075,20,l=1,caps=False)
   cyl('scHeat',*P(x,y,z+.179),.093,r+.084,20,l=1,caps=False)
  cyl('scAlloy',*P(x,y,lo+H),.189,r+.113,20,l=1)
  cyl('scRim',*P(x,y,lo+H+.19),.089,r+.08,20,l=1)
  if not boss:
   cyl('steel',*P(x,y,lo+H),1.77,.052,7,l=0)
   cyl('hot',*P(x,y,lo+H+1.77),.167,.113,l=0)
 for i in range(2):
  # Clad end piers, horizontal caps and recessed upper service floors.
  def wall(m,x,y,z,w,d,h,l=0):
   if i:B(m,60.941-y,60.69-x,z,d,w,h,l)
   else:B(m,x,y,z,w,d,h,l)
  wall('scPanel',6.008,19.757,24.063,4.866,1.475,36.677,1)
  for k in range(5):
   wall('scTile',3.88+k*.994,20.526,24.109,.036,.051,36.23)
  for k in range(20):
   wall('scCap',5.98,20.519,6.423+k*1.812,4.897,.051,.023)
  for j in range(22):
   wall('scTile',8.683+j*1.357,19.514,39.328,.051,.17,5.296)
  wall('scDark',21.39,19.634,40.941,26.196,.291,.775,1)
  wall('scHeat',21.39,19.742,41.675,25.996,.102,.139,1)
  wall('scPanel',21.384,19.754,41.924,26.331,.362,.321,1)
 # Dimensional roof signage and its open braced lattice.
 layer('四川航空 | rooftop lettering',1)
 def L(x,z,d=0):return P(41.264+d,42.087-x,z)
 for j in range(89):beam('scCap',L((j-44)*.34,42.274),L((j-44)*.34,49.64),.062,.066,1)
 for i in range(4):beam('scAlloy',L(-15.01,43.176+i*2.069),L(15.01,43.176+i*2.069),.125,.11,1)
 for j in range(-14,15,4):beam('steel',L(j,48.97),L(j,42.53,3.416),.185,.122,0)
 letters('四川航空',L(2.635,47.042,-.247),19.52,3.436,'scSign',R-pi/2,1,f='simhei',dep=.237)
 letters('SICHUAN AIRLINES',L(2.635,44.349,-.227),18.783,1.015,'scSign',R-pi/2,1,dep=.133)
 for j in range(36):
  a=tau*j/36;b=tau*(j+1)/36
  beam('scSign',L(-9.74+2.613*cos(a),46.202+2.613*sin(a),-.211),L(-9.74+2.613*cos(b),46.202+2.613*sin(b),-.211),.223,.186,1)
 for i in range(3):
  pts=[(-12.041,45.59+i*.415),(-10.897,45.21+i*.419),(-9.609,44.994+i*.407),(-8.451,45.47+i*.483),(-7.529,45.677+i*.474)]
  for a,b in zip(pts,pts[1:]):beam('scSign',L(*a,-.338),L(*b,-.338),.277,.199,1)
 for a,b in [((-9.612,45.721),(-9.833,46.947)),((-9.833,46.947),(-10.829,48.117)),((-9.833,46.947),(-8.746,46.728))]:
  beam('scSign',L(*a,-.373),L(*b,-.373),.308,.222,1)
def forecourt():
 from landside import car
 layer('机场南四路 • visitor loop',0)
 B('plazaGranite',30.4,36.845,.053,77.61,73.264,.127,1)
 B('asphalt',-3.15,21.81,.131,8.102,43.59,.056,1)
 B('asphalt',44.58,68.493,.133,48.096,8.613,.054,1)
 B('asphalt',26.36,63.639,.136,7.124,10.616,.06,1)
 r=R+pi*.248
 o=P(12.526,48.825,.14)
 box('asphalt',o,43.244,9.116,.054,r,1)
 for s in (-1,1):
  box('stone',pos(o,r,s*14.647,s*0+.0,.015),1.006,8.592,.051,r)
  for i in range(16):
   box('paint',pos(o,r,s*14.647,.505*(i-7.5),.047),3.126,.269,.024,r)
  for j in range(7):
   posx=(j-3)*3.56
   box('yellow',pos(o,r,posx,.013,.037),1.723,.071,.03,r) if s<0 else None
   if j!=3:box('scPanel',pos(o,r,posx,s*4.593,.084),3.544,.161,.15,r)
 for j in [-4,-3,-2,-1,0,1,2,3,4]:
  cyl('scAlloy',*pos(o,r,j*1.813,-5.133,.016),.793,.084,8)
  cyl('scHeat',*pos(o,r,j*1.813,-5.133,.648),.046,.087,8)
 for i in [0,1,3,4,6,7,8]:
  B('asphalt',31.19+i*3.129,61.978,.144,3.081,5.142,.066)
  B('white',29.63+i*3.129,61.978,.188,.073,5.142,.033)
  car(P(31.19+i*3.129,62.012,.186),R+pi/2*(-1 if i%3 else 1),True,['car','silver','indigo','car','dark','white','screen','car','taxi'][i])
 for j in [0,1]:
  a=P(6.454+j*14.93,59.703+j*13.304,.169)
  box('plazaGranite',a,19.7,5.082,.434,r)
  box('lawn',add(a,(0,0,.252)),19.365,4.792,.105,r)
  for i in range(10):
   p=pos(a,r,(i-4.5)*1.799,.5,.308)
   ell('pine' if i%3 else 'leaf',p,1.314,1.023,.927,7,4,r)
 for k in range(3):
  a=pos(o,r,(k-1)*3.653,7.934,.079)
  cyl('steel',*a,10.614,.095,9,.033)
  cyl('scHeat',*add(a,(0,0,10.614)),.167,.094,8)
 step=pos(o,r,0,10.233,.051)
 box('scAlloy',pos(step,r,0,0,.936),13.654,.587,1.675,r)
 box('scUmber',pos(step,r,0,.317,.936),13.261,.066,1.575,r)
 letters('四川航空',pos(step,r,0,.363,1.177),6.753,.764,'scSign',r+pi,0,f='simhei',dep=.062)
 letters('SICHUAN AIRLINES',pos(step,r,0,.363,.594),5.914,.213,'scRim',r+pi,0,dep=.025)
 for j in range(3):
  x,y=[(-6,17.25),(6.28,61.37),(51.77,71.48)][j]
  cyl('steel',*P(x,y,.17),7.972,.139,9,.077)
  B('scAlloy',x,y+.641,8.161,.307,1.552,.172)
  B('scRim',x,y+1.16,8.046,.297,.53,.068)
  glows(P(x,y+1.16,7.91),54)
def create():
 asset('SCAL-HQ')
 for i,(a,b,c,d,h)in enumerate([(0,-.12,48.34,20.76,42.28),(40.9,12.1,59.81,60,42.28),(5.45,17.85,42.179,24.218,36.98),(37.43,19.3,42.2,55.18,36.98)]):
  register('SCAL-HQ',ID,shape(a,b,c,d),h,'scPanel','scSea')
 register('SCAL-HQ',ID,Polygon([P(*p)[:2]for p in [(23.55,23.98),(39.04,39.47),(45.76,32.75),(30.27,17.26)]]),36.97,'scPanel','scSky')
 envelope()
 forecourt()
 layer('团结路 • office forecourt',0)
 r=R+pi*.25
 base=P(30.63,30.95,.067)
 box('porcelain',pos(base,r,0,6.89,.038),19.,13.77,.148,r,1)
 box('scUmber',pos(base,r,0,2.03,4.684),16.06,4.15,.516,r,1)
 for k in [-6.716,-3.372,3.372,6.716]:
  cyl('brushed',*pos(base,r,k,3.513,.059),4.637,.29,10,l=1)
 for j in range(7):
  o=pos(base,r,2.018*(j-3),.388,1.916)
  box('scDark',o,1.956,.399,3.57,r,1)
  box('alum',pos(o,r,.964,.23,0),.104,.124,3.82,r)
 for j in range(11):
  box('scHeat',pos(base,r,(j-5)*1.274,4.139,4.689),.893,.053,.107,r,1)
 for i,(x,y) in enumerate([(-5.9,45),(1.8,53),(4,57),(11,64),(14,68),(19,70),(26,74),(34,74),(43,74),(5,30),(23,48),(32,53)]):
  B('lawn',x,y,.131,5.97,6.319,.294)
  tree(P(x,y,.298),1.678+.314*cos(2.15*i))
 for j in (-5,0,5):glows(pos(base,r,j,3.32,4.397),63)
if __name__=='__main__':create();dump('work/headquarters.pkl')
