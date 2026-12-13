from core import *
from flow import ENTRY,ISLANDS
from airside import bench
from terminal import letters,T1,T2
def belt(o,r,cols,rows,color='red',size=2.32):
 for j in range(rows):
  for i in range(cols):
   p=pos(o,r,i*size,j*1.34)
   cyl('chrome',*p,.92,.042,5,l=0,caps=False);cyl('frame',*p,.05,.176,7,l=0)
   cyl('rubber',p[0],p[1],p[2]+.88,.12,.062,8,l=-1)
   if i<cols-1:box(color,pos(p,r,size*.5,0,.928),size,.04,.086,r,l=0)
   if (i==0 or i==cols-1) and j<rows-1 and (j%2==0)==(i==0):
    box(color,pos(p,r,0,.67,.928),.043,1.34,.086,r,l=0)
def planter(o,scale=1):
 x,y,z=o
 cyl('pearl',x,y,z,.75*scale,.36*scale,10,.55*scale,l=0)
 cyl('bark',x,y,z+.74*scale,.045,.49*scale,10,l=0)
 from camphor import pot
 pot(o,scale)
def kiosk(o,r,warm=False):
 def B(m,x,y,z,w,d,h):box(m,pos(o,r,x,y,z),w,d,h,r)
 B('white' if warm else 'alum',0,0,.67,.64,.54,1.34);B('frame',0,0,.06,.76,.68,.12)
 if warm:
  B('shuRed',0,0,1.41,.698,.52,1.09)
  B('shuRed',0,-.28,.92,.69,.13,.21)
  B('screen',0,-.279,1.48,.57,.046,.61)
  B('brushed',0,-.361,1.064,.58,.23,.054)
  B('rubber',0,-.349,.91,.34,.017,.084)
  B('shuRed',0,-.277,.56,.32,.022,.045)
  sign('kiosk',pos(o,r,0,-.307,1.5),.52,.51,r,0)
  return
 B('white',0,.06,1.37,.68,.38,.74)
 B('screen',0,-.16,1.47,.55,.085,.42)
 B('paper' if 'paper'in M else 'pearl',0,-.35,1.06,.72,.44,.064)
 B('rubber',0,-.288,.89,.37,.048,.05)
 B('mint',.27,-.282,.98,.041,.048,.032)
 sign('kiosk',pos(o,r,0,-.213,1.47),.493,.314,r,0)
def counter(o,r,i,j,T):
 def B(m,x,y,z,w,d,h,l=0):box(m,pos(o,r,x,y,z),w,d,h,r,l)
 m='lacquer' if T==2 else 'white'
 B(m,-.41,0,.55,1.74,.97,1.1);B('frame',-.41,-.49,.093,1.75,.035,.14)
 B('rubber',.91,.78,.295,.91,3.14,.5);B('steel',.91,-.79,.26,.92,.042,.42)
 B('chrome',.91,0,.56,.98,1.62,.045,-1);B('rubber',.91,0,.59,.84,1.6,.038,-1)
 for k in (-1,1):B('alum',.91+k*.475,.7,.643,.046,3.02,.24,-1)
 B('pearl',-.41,0,1.11,1.84,1.1,.105)
 if T==2:
  B('lacquer',-.41,-.07,1.22,1.83,1.11,.14)
  B('pearl',-.41,-.655,1.11,1.77,.032,.065)
  B('brushed',-.41,-.671,.43,1.47,.034,.69)
  B('lacquer',-.41,-.695,.43,1.42,.032,.66)
  for k in range(5):beam('white',pos(o,r,-.76+k*.07,-.727,.57-k*.043),pos(o,r,-.26+k*.07,-.727,.72-k*.043),.031,l=-1)
  B('blackglass',-.24,-.16,3.22,2.96,.13,1.22)
 B('chrome',-.41,-.55,.865,1.75,.04,.046,-1)
 B('rubber',-.53,.03,1.29,.083,.13,.33,-1);B('screen',-.53,.05,1.48,.66,.13,.4,-1)
 B('ink',.19,-.24,1.21,.22,.39,.13,0)
 B('steel',0,0,3.61,.075,.12,1.42,0)
 B('steel',-.69,0,2.1,.064,.063,1.94,0)
 B('shop',-.41,-.18,1.81,1.69,.024,1.34,-1)
 panel('ck'+str(i) if T==1 else j+str((i-1)%10+1),pos(o,r,0,-.335,2.98),2.13,.783,r,.14,0)
 if i in (1,10,11,20):B('alum',-1.38,.24,2.16,.15,.15,4.31)
 if i%3==0:
  B('indigo',.91,.15,.876,.62,.89,.58,-1);B('steel',.91,.15,1.175,.24,.07,.042,-1)
def island(y,t,pair,air):
 letter=pair[0]
 z=8.4
 layer('Island '+pair,1)
 for m,w,d,h,b in [('frame',35.6,11,.31,4.03),('pearl',36.2,11.56,.46,4.39),('alum',36.37,11.67,.12,4.67),('glaze',35.8,11.31,.1,4.79)]:
  box(m,(201.5,y,z+b),w,d,h)
 for s in [-1,1]:
  box('lamp',(201.5,y+5.26*s,z+3.83),35,.18,.082,l=0)
  box('ink',(201.5,y+s*3.9,z+3.57),34,.21,.16,l=0)
  r=0 if s<0 else pi
  for i in range(10):counter((201.5+(i-4.5)*3.37,y+3.96*s,z),r,i+1+(10 if s==1 else 0),pair[int(s>0)],2)
  for i in range(2):belt((185.7+16.8*i,y+(-13.48 if s<0 else 7.1),z),0,7,6,'red')
  for i in range(3):kiosk((223.8,y+s*(6+i*1.56),z),pi/2)
  box('tile',(201.5,y+14.2*s,z+.012),40,.43,.023,l=0)
  panel(air,(201.5,y+s*5.815,z+4.29),6,.83,r,.085,0)
 box('clad',(218,y,z+2),1.5,7.8,4.01)
 panel(air,(218.85,y,z+2.73),5.8,1.46,pi/2)
 panel('economy',(218.85,y,z+1.37),4,.85,pi/2,l=0)
 for s in [-1,1]:planter((220.4,y+s*3.4,z),.84)
 for a in [-1,1]:
  panel('isle'+pair[int(a>0)],(221.5,y+a*4.6,z+8.28),1.97,4.22,0,.2,0,two=True)
  for i in [-1,1]:cyl('steel',221.5+.83*i,y+a*4.6,z+10.37,T2(221.5)-z-10.92,.03,5,l=0,caps=False)
 panel(letter,(218.84,y+3.2,z+3.57),.96,1.51,pi/2,.064,0,back='white')

from retail import shop
def escalator(o,r,H):
 # Display stepped return towards mezzanine.
 def P(x,y,z):return pos(o,r,x,y,z)
 for j in [-1,1]:
  for i in range(31):
   p=P(.36*i,j*1.02,H*(i+1)/31)
   box('frame',p,.37,1.83,.19,r)
   box('yellow',pos(p,r,-.16,0,.106),.04,1.75,.019,r,l=-1)
  for s in [-1,1]:
   y=j*1.02+s*.89
   for m,d,w,h in [('alum',-.12,.19,.55),('bal',.6,.06,1.14),('rubber',1.2,.15,.12)]:
    beam(m,P(-.2,y,d+.13),P(10.92,y,H+d+.1),w,h)
def fids(o,r,ceiling,ad=False):
 w=8.15;h=4.44 if ad else 5.33
 panel('Lake' if ad else 'fids',o,w,h,r,.32,0,two=True)
 for s in [-1,1]:
  p=pos(o,r,s*w*.34,0,h*.5)
  beam('steel',p,(*p[:2],ceiling),.064,l=0)
 box('frame',pos(o,r,0,0,-h*.5-.08),w+.17,.38,.17,r,l=0)
from renewal import info
def doors(T):
 x,y0,n,step,z=(245,136,16,31.8,8.4) if T==2 else (131,1274,9,35.2,6.3)
 for num,y in ENTRY[T]:
  asset(f'T{T}-Entry-{num:02d}',1)
  layer('Vestibules',1)
  box('alum',(x+.93,y,z+4.24),4.35,9,.36)
  box('ink',(x+3.04,y,z+3.61),.37,9,.95)
  panel('depart',(x+3.27,y,z+3.59),5.2,.79,pi/2,l=1)
  for j in [-1,1]:
   box('blackglass',(x+1,y+3.98*j,z+1.6),3.45,.19,3.2,l=1)
   box('alum',(x+3,y+4.13*j,z+1.63),.21,.24,3.31,l=1)
   for k in [1,2]:
    b=y+j*(.68+1.32*k)
    plate('glass',(x+2.92,b,z+1.62),1.29,3.24,(0,1,0),Z,l=1)
    box('alum',(x+3.02,b-.62*j,z+1.62),.09,.13,3.24,l=1)
    box('safety',(x+3,b,z+1.37),.06,1.3,.13,l=1)
  panel('door'+str(num),(x+3.43,y+3.64,z+4.79),1.64,1.52,pi/2,l=1,two=True)
  panel('door'+str(num),(x+3.43,y+3.64,z+4.79),1.64,1.52,0,l=1,two=True)
  box('carpet',(x-2.4,y,z+.016),4.8,8,.028,l=0)
  for s in [-1,1]:cyl('white',x+.62,y+s*5.74,z,20.9 if T==2 else 10.4,.33,l=1)

def terminals():
 doors(1);doors(2)
 asset('T2-Interior',1)
 for i,(y,pair) in enumerate(ISLANDS):
  island(y,i,pair,'airchina' if i<3 else 'ceair')
 layer('Ceramic paving and retail',0)
 for x in (154,157,177,225,237):
  box('tile',(x,374,8.417),.46,511,.03)
 for y in range(122,628,32):
  if not (304<y<334 or 410<y<437):box('tile',(195,y,8.421),99,.62,.03)
  for s in [-1,1]:
   if y+s*5>162 and min(abs(y+s*5-v)for v in [526.4,570.6])>10.65 and abs(y-378)>38 and min(abs(y+s*5-v) for _,v in ENTRY[2])>5:bench((239,y+s*5,8.43),-pi/2,8)
  if abs(y-378)>38 and abs(y-210)>38:
   kind={122:'noodle',154:'book',250:'star',282:'gift',314:'shop',346:'tea',442:'book',474:'shop',506:'cafe',538:'panda',570:'tea',602:'shop'}.get(y,'cafe')
   shop((155.74,max(126.5,y),8.435),pi/2,kind,14.4,5.46)
 from retail import terminal_retail
 terminal_retail()
 from pier_food import apron154
 apron154()
 for y in (158,230,286,362,455,536,593):
  layer('Overhead directions',0)
  key='gate' if y%2 else 'sec'
  panel(key,(228,y,13.78),7.2,1.66,0,.25,0,two=True)
  for i in (-1,1):cyl('steel',228+i*2.72,y,14.6,T2(228)-15,.037,5,l=0,caps=False)
  fids((190,y,15.7),0,T2(190)-.39,y%2==0)
  panel('rest',(162,y,12.79),4.5,.98,0,.16,0,two=True)
  for i in (-1,1):cyl('steel',162+i*1.61,y,13.28,(13.974 if y>410 or 238<y<310 else T2(162)-.72)-13.28,.034,5,l=0,caps=False)
  if abs(y-378)>65:planter((233,y,8.43),1.34)

 layer('Transfer mezzanine',1)
 for y in (274,):
  box('clad',(152,y,14.26),13.62,73,.86)
  for ds,L in [(-28.5,16),(10.5,52)]:box('bal',(158.64,y+ds,15.44),.17,L,1.59,l=0)
  for ds,L in [(-28.5,16),(10.5,52)]:box('alum',(158.62,y+ds,16.24),.18,L,.12,l=0)
  for j in range(-34,36,5):
   if abs(j+18)>2.5:box('chrome',(158.7,y+j,15.4),.1,.072,1.54,l=0)
   cyl('white',154,y+j,14.56,T2(154)-15.27,.26,l=0)
  panel('Flight' if y>430 else 'Lake',(158.98,y,17.9),16.8,5.25,pi/2,l=0)
  escalator((169.65,y-18,8.46),pi,6.1)
 from mezzanine import upper
 upper()
 layer('Central access',0)
 info((199,369,8.45))
 for center,key in [(210,'FG'),(378,'DE')]:
  for s in (-1,1):
   security_bank(center,key,s)
 asset('T2-Interior',1);layer('Central access',0)
 panel('ef',(137.51,378,12.67),9.32,1.76,pi/2,.17,0)
 for j in [-1,1]:cyl('steel',137.51,378+3.87*j,13.51,4.87,.052,7)
 from renewal import hall1
 hall1()
def security_bank(center,key,s):
  from terminal import letters
  v=center+s*15.85
  asset('T2-Screening-'+str(int(v)),1)
  layer('Public hall fascia',1)
  box('porcelain',(150,v,14.19),10.2,30.64,2.96)
  box('brushed',(155.35,v,14.17),.22,30.64,2.99)
  panel(key,(155.54,v+s*9.82,14.23),9.31,2.38,pi/2,.16,0)
  panel('Peaks' if s>0 else 'Lake',(155.56,v-s*5.11,14.23),19.66,2.38,pi/2,.17,0)
  # Back fascia, ceiling slats and light shelves, visible on both approaches.
  panel(key,(144.72,v,14.23),9.31,2.38,-pi/2,.16,1)
  box('brushed',(144.86,v,14.17),.13,30.64,2.99)
  for k in range(12):
   box('brushed',(145.2+.88*k,v,12.68),.083,30.63,.104,l=0)
  for k in range(5):
   box('lamp',(146.1+2*k,v,12.616),.12,30.34,.044,l=0)
  for k in (-1,1):
   box('steel',(150,v+15.25*k,10.55),9.98,.095,4.29)
  layer('Lanes and trays',0)
  for j in [-1,1]:cyl('steel',155.47,v+14.92*j,12.7,3.08,.119,10)
  box('lamp',(155.64,v,12.75),.16,30.38,.095)
  for j in range(5):
   y=center+s*(3.51+6.1*j)
   for X,mat,w,h,height in [(150,'porcelain',6.9,.49,1.07),(154,'brushed',1.9,.38,1.32),(154.4,'bal',1.55,.081,1.68)]:
    box(mat,(X,y,8.4+height/2),w,h,height)
   box('mint',(154.67,y,9.72),.79,.36,.045)
   # Visual numbering is illustrative. Give each pod a legible sign and a single header.
   number=(1 if key=='DE' else 11)+(j+5 if s>0 else 4-j)
   box('ink',(155.35,y,11.97),.21,3.79,.86,l=1)
   letters(f'{number:02d}',(155.47,y-.95,11.97),.83,.554,'waygold',pi/2,l=0,dep=.025)
   sign('hold',(155.49,y+.53,11.965),1.85,.52,pi/2,l=0)
   for k in (-1,1):box('steel',(155.35,y+k*1.55,12.495),.06,.062,.32)
   box('brushed',(150,y,9.48),6.93,.74,.102,l=1)
   box('rubber',(150,y,9.552),6.84,.61,.064,l=1)
   for k in (-1,1):box('alum',(150,y+.36*k,9.592),6.9,.054,.119)
   box('greyblue',(149.19,y,10.135),1.78,1.01,1.19,l=1)
   for k in (-1,1):
    box('trim',(149.19+.903*k,y,10.026),.043,.795,.879,l=1)
    for t in range(9):box('rubber',(149.19+.932*k,y+.084*(t-4),10.039),.019,.078,.83)
   for k in range(2+j%2):
    X=151.02+.805*k
    box('greyblue',(X,y,9.61),.69,.512,.047)
    for t in (-1,1):
     box('alum',(X,y+t*.248,9.674),.69,.022,.104)
     box('alum',(X+t*.333,y,9.674),.022,.477,.104)
   box('navy',(154.16,y-.503,8.947),1.19,.781,1.072,l=1)
   box('brushed',(154.16,y-.503,9.512),1.248,.827,.083)
   box('steel',(154.07,y-.45,9.71),.055,.094,.366)
   box('ink',(154.07,y-.45,9.985),.087,.57,.379)
   box('mint',(154.123,y-.45,9.843),.018,.38,.023)
   for k in (-1,1):box('brushed',(150.24,y+1.5+k*.63,9.625),.318,.154,2.459,l=1)
   box('navy',(150.24,y+1.5,10.872),.337,1.442,.21,l=1)
   strip('yellow',(156.29,y-.91,8.459),(156.29,y+2.01,8.459),.069,l=0)
   for k in [-1,1]:cyl('alum',155,y+k*2,8.4,4.37,.074)
   box('lamp',(150,y,12.58),9,.12,.071)
   if j>0:belt((158,y-1.8,8.42),0,5,3,'navy')
