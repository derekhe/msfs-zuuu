"""Near-LOD merchandise and counters. Positions are in shop coordinates."""
from core import *
def card(key,o,w,h,r,x0,y0,x1,y1):
 # UVs selected in a generated photograph. Arguments measured from top left.
 x,y,X,Y=atlas[key]
 u,v=x+x0*(X-x),Y-y1*(Y-y)
 U,V=x+x1*(X-x),Y-y0*(Y-y)
 plate('kitchen' if key in ['Fastwall','Cuisinewall'] else 'merchandise',o,w,h,axis(r)[0],Z,[(u,v),(U,v),(U,V),(u,V)],0)
def plush(o,r,F=1.,wrap='orange',low=False):
 # Compact black and white panda souvenirs, with a tucked lower lip and short scarf.
 def puff(m,x,y,z,u,v,w,n=7,b=4):ell(m,pos(o,r,x*F,y*F,z*F),F*u,F*v,F*w,max(7,n-1) if low else n+2,max(4,b-1) if low else b+1,r,l=0)
 puff('ivory',0,0,.173,.166,.138,.165,9,5)
 puff('shadow',0,.001,.264,.174,.135,.09)
 puff('ivory',0,-.038,.389,.214,.171,.171,10,6)
 for s in [-1,1]:
  puff('rubber',s*.16,-.022,.494,.071,.047,.078)
  puff('rubber',s*.065,-.189,.394,.051,.025,.06)
  puff('ivory',s*.056,-.215,.404,.012,.008,.012,5,3)
  puff('rubber',s*.108,-.109,.074,.081,.103,.069)
  puff('rubber',s*.168,-.047,.195,.057,.071,.092)
 puff('rubber',0,-.208,.359,.037,.021,.019)
 puff(wrap,0,-.03,.266,.188,.155,.043)
 puff(wrap,.066,-.144,.19,.042,.02,.095)
def objects(key,x,y,b,r,P,B,seed,side):
 if key in ('panda','gift'):
  n=min(4,max(2,round(b/.84)))
  for i in range(n):
   scale=seed.uniform(.77,1.15)
   plush(P(x+(i+.5-n*.5)*b/n,y,.989),r+seed.uniform(-.44,.4),scale,['honey','blue','orange','mulberry'][i],key=='gift')
  return
 if key in ('flightbook','book','desk'):
  picks=[(.218,.254,.259,.371),(.265,.26,.304,.368),(.352,.253,.392,.371),(.406,.257,.451,.373),(.548,.239,.59,.365),(.655,.244,.696,.371),(.737,.266,.791,.378),(.614,.527,.67,.648),(.311,.535,.36,.652),(.711,.56,.76,.654)]
  n=round(b/.28)
  for i in range(n):
   a=x+(i+.5-n/2)*b/n;z=seed.uniform(.244,.327);col=seed.choice(['wood','green','denim','silver','ink','red','oak'])
   d=y-.123
   if i%5==0:
    for j in range(5):
     B('ivory',a,d,1.005+j*.045,.213,.314,.041)
     B(col,a,d-.159,1.005+j*.045,.212,.021,.044)
   else:
    B('ivory',a,d,.993+z/2,.179,.085,z)
    B(col,a-.095,d,.993+z/2,.013,.092,z+.013)
    B(col,a,d+.044,.993+z/2,.193,.019,z+.014)
    card('Bookwall',P(a,d-.046,.993+z/2),.194,z+.014,r,*picks[(i+side*4)%len(picks)])
   if i%3==1:B('bronze',a,d+.22,1.046,.244,.294,.12)
  B('oak',x,y+.245,1.067,b,.323,.163)
  card('Bookwall',P(x,y+.088,1.287),b-.1,.282,r,.201,.681,.79,.768)
  return
 for i in range(2):
  n=max(6,int(b/.289))
  for k in range(n):
   a=x+(k+.5-n/2)*b/n;d=y+(i-.5)*.391
   z=seed.uniform(.209,.367)+i*.158
   col=seed.choice(['gold','clay','white','ink','aqua','green','red','wine','chalk','orange','blue'])
   B(col,a,d,.992+z*.5,b/n*.908,.184,z)
   if key=='tea':
    B('honey',a,d-.095,.992+z*.61,.065,.008,z*.31)
    B('gold',a,d,.989+z,b/n*.934,.195,.018)
   else:
    u=(.255,.401,.538,.691,.835)[(k+side*7)%5]+.018;v=.184+.126*((k+i)%5)
    card('Marketwall',P(a,d-.095,.991+z*.5),b/n*.908,z,r,u,v,u+.063,v+.101)
def till(P,B,x,y,z,r):
 B('frame',x,y,z+.02,.347,.197,.038)
 B('trim',x,y,z+.127,.092,.052,.25)
 B('rubber',x,y,z+.276,.464,.054,.333)
 B('screen',x,y-.032,z+.276,.423,.021,.289)
 B('aqua',x,y-.046,z+.362,.401,.005,.054)
 for i in range(4):B('white',x-.069,y-.046,z+.171+i*.038,.246,.006,.01)
 B('ink',x+.35,y,z+.107,.152,.219,.209)
 B('mint',x+.35,y-.103,z+.113,.088,.039,.026)
def chair(o,r):
 def B(m,a,b,c,w,d,h):box(m,pos(o,r,a,b,c),w,d,h,r,l=0)
 B('pew',0,0,.462,.47,.468,.069)
 B('wood',0,.238,.667,.446,.064,.41)
 for j in (-1,1):
  for k in (-1,1):beam('frame',pos(o,r,.223*j,.214*k,.051),pos(o,r,.173*j,.185*k,.45),.04,l=0)
def table(P,B,u,t,r):
 B('ink',u,t,.069,.39,.39,.067);B('steel',u,t,.384,.096,.096,.712)
 B('oak',u,t,.741,1.22,.654,.084)
 for j in (-1,1):chair(P(u+.15*j,t+j*.622,.018),r+(pi if j<0 else 0))
 B('frame',u+.456,t,.864,.127,.192,.172)
 B('white',u+.456,t,.962,.083,.035,.071)
def kitchen(key,L,D,r,P,B):
 from boards import show
 cafe=key in ['cafe','star','latte'];hot=key in ['kfc','mac']
 W=L-.78;A=L*.5
 # Shallow ends are outlets with a standing take-away shelf, wider shops have tables.
 y=D-2.36
 if hot or cafe:y=max(1.63,y-.25)
 x=-.135*W;b=W*.662
 B('wood' if not hot else 'trim',x,y,.516,b,.824,.975)
 B('porcelain',x,y,1.031,b+.082,.924,.077)
 B('light',x,y-.423,.94,b,.032,.034)
 B('steel',x,y-.422,.116,b,.057,.15)
 for i in range(round(b/.189)):B('bronze' if not hot else 'greyblue',x-b/2+.09+i*.189,y-.429,.543,.052,.053,.771)
 till(P,B,x+b*.19,y,1.072,r)
 if b>6:till(P,B,x+b*.357,y,1.072,r)
 if cafe:
  for j in [0,1]:
   a=x-b*.28+1.37*j
   B('brushed',a,y,1.344,1.234,.678,.546)
   B('frame',a,y,1.623,1.28,.711,.087)
   for i in range(5):
    c=(i-2)*.182+a;v=P(c,y,1.669)
    cyl('ivory',*v,.16,.053,7,.071,l=0)
    cyl('green',*add(v,(0,0,.066)),.049,.064,7,.069,l=0)
  B('green',x,y-.47,.586,b-.18,.031,.52)
  from terminal import letters
  letters('COFFEE',P(x,y-.497,.591),1.524,.245,'white',r,0,dep=.008)
  # Stools and raised wall rail.
  for j in range(3):
   x1=L*.29+.728*j
   if x1>L*.435:continue
   cyl('frame',*P(x1,1.28,.098),.688,.04,8,l=0)
   cyl('pew',*P(x1,1.28,.731),.076,.221,9,l=0)
   cyl('steel',*P(x1,1.28,.038),.06,.18,8,l=0)
  B('oak',W*.344,.615,1.071,W*.216,.564,.077)
  for s in [-1,1]:B('bronze',W*(.344+.086*s),.615,.549,.069,.369,1.02)
 else:
  for i in range(3):
   cell=x-b*.38+.542*i
   B('steel',cell,y,1.11,.52,.583,.072)
   B('clay' if i==1 else 'honey',cell,y,1.142,.411,.501,.046)
  B('bal',x-b*.38+.54,y-.302,1.363,1.682,.024,.468)
  B('trim',x-b*.38+.54,y,1.624,1.773,.682,.072)
  for s in (-1,1): B('steel',x-b*.38+.54+s*.854,y-.27,1.352,.04,.042,.513)
  for i in range(3):
   u=x+b*.097-i*.249
   cyl('white',*P(u,y,1.074),.172,.073,10,.113,l=0)
  if y>2.91:
   for xx in (-W*.326,-W*.092,W*.221):table(P,B,xx,1.18,r)
 if hot:
  for j in range(2):
   a=W*.296+j*.775;B('brushed',a,.98,1.011,.55,.352,1.91);B('ink',a,.77,1.395,.514,.077,.904)
   card('Fastwall',P(a,.72,1.51),.434,.508,r,.204*j,.02,.204*j+.174,.252)
   B('mint',a,.718,1.037,.354,.011,.038)
 else:
  for i in range(4):
   p=P((i-1.5)*min(1.55,L*.178) if key!="leshan" else (-7.63,-6.21,1.44,2.93)[i],max(.61,y-.65),2.492)
   cyl('frame',*add(p,(0,0,.31)),.674,.012,5,l=0)
   cyl('bronze',*add(p,(0,0,.22)),.132,.166,9,.096,l=0)
   cyl('shoplight',*p,.22,.145,10,l=0)
   cyl('frame',*add(p,(0,0,-.02)),.036,.154,10,l=0)

