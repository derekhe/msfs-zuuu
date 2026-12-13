"""Photo-led fit-out of the piers. Sources / limitations in data/sources.
A shop faces local -Y and is dimensioned in metres, allowing a walk-through aisle.
"""
from core import *
from chengdu_dining import Unit
from cuisine import drinks,fridge
from shopfit import till,chair
from terminal import letters
def msign(q,x,y,z,w,a=0,dark=False):
 # White outline logotype on the parapet, black on the rear wall.
 pts=[(-.5,-.282),(-.269,.285),(-.013,-.232),(.247,.285),(.502,-.282)]
 def P(u,v):return pos(q.P(x,y,z),q.r+a,u*w,0,v*w)
 arc('coffeem' if dark else 'neon',[P(u,v)for u,v in pts],.093*w,.062*w,l=0)
def grinders(q,x,y,z):
 B=q.B;P=q.P
 B('trim',x,y,z+.027,.214,.281,.054)
 B('coffeem',x,y+.036,z+.186,.177,.185,.28)
 cyl('steel',*P(x,y+.023,z+.296),.059,.079,8,l=0)
 cyl('coffeem',*P(x,y+.023,z+.351),.144,.051,11,.121,0)
 cyl('coffeem',*P(x,y+.023,z+.495),.061,.122,11,l=0)
 B('chrome',x,y-.042,z+.252,.121,.156,.043)
 cyl('white',*P(x,y-.082,z+.056),.124,.041,9,.055,0)
def espresso(q,x,y,z,m='chrome'):
 B=q.B;P=q.P
 B('trim',x,y,z+.061,1.151,.635,.088)
 B(m,x,y+.115,z+.292,1.131,.395,.438)
 B('frame',x,y-.156,z+.444,1.161,.297,.225)
 B('brushed',x,y,z+.569,1.184,.633,.043)
 for i in range(3):
  u=x+(i-1)*.318
  cyl('brushed',*P(u,y-.191,z+.28),.103,.092,11,l=0)
  B('trim',u,y-.327,z+.315,.041,.232,.043)
  cyl('eggshell',*P(u,y-.19,z+.107),.099,.038,9,.069,0)
  for j in range(3):
   v=x-.411+(3*i+j)*.102
   cyl('porcelain',*P(v,y+.074,z+.592),.094,.03,8,.048,0)
   cyl('coffeem',*P(v,y+.074,z+.684),.005,.039,8,l=0)
def barchair(q,u,v,r):
 P=q.P
 p=P(u,v,.055)
 cyl('frame',*p,.451,.034,8,l=0)
 cyl('rubber',*p,.053,.194,8,l=0)
 cyl('coffeem',*add(p,(0,0,.429)),.062,.244,12,l=0)
 for s in [-1,1]:beam('frame',pos(p,r,s*.167,.129,.411),pos(p,r,s*.196,.142,.788),.029,.029,0)
 box('coffeem',pos(p,r,0,.145,.748),.443,.094,.196,r,0)
def mstand():
 # Rounded corner, return sign and two rows of cards on T1 reopening photographs 5, 6 and 7.
 layer('118 • M Stand',0)
 q=Unit('mstand','M Stand',(10.541,1112.817,6.328),pi,6.77,6.498,3.649)
 B=q.B;P=q.P;r=q.r;w=q.w;d=q.d
 B('coffeem',0,d/2,.053,w,d,.077)
 B('lamp',0,d-1.182,3.365,4.58,.674,.039)
 B('light',0,d-.643,3.228,5.94,.316,.091)
 B('coffeem',0,d-.099,2.229,w,.185,4.442,1)
 B('eggshell',0,d-.227,1.994,w-.461,.177,3.938)
 for j in range(54):B('oak',-3.051+j*.115,d-.317,1.947,.015,.021,3.851)
 B('coffeem',-3.226,d*.5,2.206,.308,d,4.414,1)
 B('frame',0,d*.5,4.957,7.177,d+.546,.22,1)
 B('coffeem',0,d*.5,4.154,6.99,d+.299,1.449,1)
 B('trim',0,d*.5,4.883,7.219,d+.537,.091)
 B('light',0,d*.5,4.779,7.026,d+.389,.092)
 B('coffeem',0,d*.5,4.105,6.992,d+.308,1.233)
 B('dark',0,d*.5,3.51,7.601,d+.902,.167)
 B('rubber',.222,d*.504,3.424,7.369,d+.964,.108)
 for signX,signY,a in [(0,-.218,0),(3.54,d*.482,pi/2),(-3.546,d*.506,-pi/2)]:
  v=pos(P(signX,signY,4.125),r+a,-.991)
  msign(q,signX-.991*cos(a),signY-.991*sin(a),4.124,.544,a)
  letters('Stand',pos(v,r+a,1.35,0),1.877,.322,'neon',r+a,0,f='arialbd',dep=.034)
 msign(q,0,d-.398,2.375,1.097,dark=True)
 q.txt('Stand',0,d-.397,1.857,.996,.172,'coffeem','arialbd')
 q.txt('COFFEE',0,d-.399,1.534,.879,.095,'light','arialbd')
 for x in [-3.182,3.169]:
  B('frame',x,.042,1.778,.215,.351,3.405)
  B('cool',x-.106*(1 if x>0 else -1),-.094,1.905,.025,.041,2.734)
  B('frame',x,d-1.311,1.759,.157,.243,3.402)
  for i in range(6):q.light(x*.91,.606+i*1.011,3.354)
 # Espresso island with the service side open on the right.
 B('frame',0,.568,.645,6.342,1.257,1.063)
 B('brushed',0,.568,1.194,6.469,1.314,.085)
 B('coffeem',0,.553,1.252,6.513,1.359,.064)
 B('chrome',0,-.108,.173,6.355,.057,.091)
 for t in (0,1):
  z=.299+t*.445
  B('chrome',0,-.114,z+.281,6.341,.082,.02)
  B('light',0,-.142,z+.254,6.319,.045,.015)
  for i in range(12):
   u=(i-5.5)*.516
   B('eggshell',u,-.167,z+.114,.236,.018,.302)
   B('ink',u,-.183,z+.058,.138,.009,.011)
   B('pew' if (i+t)%4 else 'silver',u,-.184,z+.113,.093,.012,.058)
   B('trim',u,-.184,z+.015,.117,.009,.009)
 for i,name in enumerate(('ORDER','COFFEE','PICK UP')):
  u=(i-1)*1.961
  B('white',u,.027,3.105,1.738,.094,.284)
  q.txt(name,u,-.029,3.105,1.225,.151,'coffeem','arialbd',.003)
  for k in (-1,1):B('chrome',u+.62*k,.045,3.305,.017,.025,.153)
 espresso(q,0,.551,1.285,'trim')
 for u in [-1.373,-.961,1.063]:grinders(q,u,.464,1.288)
 till(P,B,-2.448,.428,1.282,r)
 B('steel',1.972,.584,1.308,.705,.323,.042)
 for j in range(5):
  u=1.747+j*.108
  cyl('eggshell',*P(u,.571,1.332),.151,.033,8,.047,0)
  cyl('coffeem',*P(u,.571,1.474),.024,.052,8,l=0)
 # Dark side canopy and seating terrace with a waist-high frame, four warm bulbs.
 B('frame',3.252,d-.956,1.839,.145,1.954,3.461)
 B('coffeem',3.289,4.73,1.746,.214,2.73,3.381)
 B('light',3.409,3.249,3.279,.039,5.898,.112)
 for offset in (4.77,6.66,8.552):
  for v in (2.256,5.496):
   p=P(offset,v,.08)
   cyl('ink',*p,.748,.044,7,l=0)
   cyl('frame',*p,.041,.259,9,l=0)
   cyl('coffeem',*add(p,(0,0,.74)),.046,.377,14,l=0)
   for t in [-1,1]:barchair(q,offset,v+t*.658,r if t==1 else r+pi)
 B('rubber',6.974,3.77,.049,6.627,7.413,.064)
 for j in range(4):
  u=3.859+j*2.103
  cyl('chrome',*P(u,.218,.074),1.089,.036,8,l=0)
  cyl('bronze',*P(u,.218,1.106),.114,.067,8,l=0)
  ell('lamp',P(u,.218,1.315),.122,.122,.122,10,6,l=0)
 for z in (.201,.966):B('chrome',7.022,.23,z,6.311,.044,.061)
 B('coffeem',7.017,.239,.487,6.297,.043,.477)
 q.txt('M Stand',7.019,.201,.493,1.011,.143,'ivory','arialbd')
 for i in range(3):B('coffeem',3.921,3.268,3.343+i*.039,.662-i*.249,6.311-i*.149,.043)
 # Metal bistro menu outside the corner.
 B('ivory',-3.679,-.558,.781,.621,.076,.928)
 for s in [-1,1]:B('chrome',-3.681+s*.343,-.534,.654,.039,.084,1.109)
 msign(q,-3.67,-.611,1.038,.212,dark=True)
 for j in range(6):B('rubber',-3.747,-.611,.831-.048*j,.354-.018*(j%3),.023,.009)
def arches(q,x,y,z,size):
 # Twin formed-metal arcs with a shared centre stem.
 P=q.P
 for k in (-1,1):
  pts=[P(x+size*k*(.226+.224*cos(j/26*pi)),y,z+size*(.016+.586*sin(j/26*pi)**.83))for j in range(27)]
  arc('archgold',pts,.072*size,.054*size,0)

def burger(o,r,w,d,code):
 # Long double fascia with a view to the apron between the seated area and open kitchen.
 from mezzanine import order_pad
 layer(str(code)+' • Window restaurant',0)
 q=Unit('mac',"McDonald's",o,r,w,d,3.702)
 B=q.B;P=q.P;a=w/2
 B('tile',0,d/2,.044,w-.01,d,.058)
 B('clad',0,d/2,4.602,w,d,.149,1)
 B('lightwall',0,d/2,3.796,w-.034,d-.139,.135)
 for k in [-1,1]:
  B('coffeem',k*(a-.101),d*.5,2.264,.195,d,4.541,1)
  B('metalblue',k*(a-.159),0,1.938,.274,.308,3.835,1)
  B('brushed',k*(a-.212),.031,.146,.168,.365,.212)
  B('chrome',k*(a-.179),d-1.384,1.931,.244,2.763,3.842)
 # Black secondary header, white interior letters and wood-lined soffit.
 B('coffeem',0,.967,3.235,w,.331,.543,1)
 q.txt('麦当劳',-.301,.747,3.248,1.993,.347,'neon','simhei',.049)
 B('porcelain',0,.114,3.541,w,1.735,.126)
 for i in range(13):B('lightwall',0,i*.132-.692,3.464,w-.088,.117,.068)
 for u in np.arange(-a+.772,a-.43,1.511):
  q.light(u,-.172,3.425)
  for j in range(3):q.light(u,2.337+j*2.046,3.732)
 B('coffeem',0,-.62,3.795,w,.342,.629,1)
 B('chrome',0,-.72,3.468,w,.221,.048)
 q.txt("McDonald's",-.021,-.851,3.804,5.25,.491,'neon','arialbd',.057)
 # Original warm-colour print translated from the top of 154's reference photo.
 B('porcelain',0,-.238,4.417,w,.942,.643,1)
 for k in [-1,1]:
  B('bronze',k*w*.319,-.734,4.418,w*.353,.041,.637)
  for i in range(round(w*1.42)):
   B('oak',k*(w*.157+i*.232),-.764,4.421,.083,.099,.624)
 q.sign('Brunch',0,-.723,4.423,min(4.612,w*.423),.646,0,'mural')
 U=.864-a
 B('glass',U+.702,.857,1.532,2.772,.049,2.947)
 for i in [-1,1]:B('chrome',U+.702+i*1.387,.837,1.577,.032,.069,2.941)
 arches(q,U+.769,.738,.924,1.924)
 # Window seating has no opaque back plane, the real curtain wall remains visible.
 B('oak',-1.125,d-.764,1.022,w-3.279,.706,.111)
 for i in range(int((w-3.33)/1.353)):
  u=-a+1.229+1.348*i
  B('frame',u,d-.769,.538,.082,.457,.876)
  cyl('trim',*P(u,d-1.297,.078),.631,.048,7,l=0)
  cyl('ink',*P(u,d-1.297,.084),.069,.203,9,l=0)
  cyl('wood',*P(u,d-1.297,.702),.103,.25,11,l=0)
  q.pendulum(u,d-.796,2.486,'trim',.923)
 # Tables with individual trays, napkins, drinks.
 for i in range(2 if w>12 else 1):
  u=-a+1.413+i*2.574;v=3.601
  B('trim',u,v,.449,.14,.14,.696)
  B('oak',u,v,.823,1.47,.775,.084)
  B('chrome',u,v,.139,.807,.392,.061)
  B('rubber',u,v,.88,.479,.314,.021)
  B('lacquer',u,v,.955,.218,.16,.144)
  cyl('white',*P(u+.193,v,.891),.174,.051,9,.067,l=0)
  for t in (-1,1):
   for s in (-1,1):chair(P(u+t*.363,v+s*.744,.042),r if s>0 else r+pi)
 B('wood',-a+.276,d*.55,1.827,.132,4.437,2.413)
 q.sign('Brunch',-a+.362,d*.55,1.854,4.192,2.188,pi/2,'mural')
 # The service pass occupies a return wall clear of the main aisle.
 x=a-2.395
 y=4.836
 B('oak',x,y,.584,.846,4.947,1.028)
 B('coffeem',x-.426,y,.225,.052,4.941,.238)
 B('marble',x,y,1.139,.979,5.069,.122)
 B('yellow',x-.471,y,.943,.056,4.946,.147)
 B('light',x-.456,y,1.074,.061,4.958,.044)
 B('trim',x,y,2.746,.227,5.046,1.31)
 for i in range(4):
  q.sign('Fast'+str(4+i),x-.131,y+1.859-i*1.238,2.747,1.212,1.219,-pi/2,'fastmenu')
 B('lamp',x,y,2.069,.125,4.98,.034)
 for i in range(4):
  t=y-1.844+i*1.222
  B('chrome',a-.57,t,.721,.619,1.19,1.33)
  B('trim',a-.668,t,1.705,.644,1.013,.653)
  B('steel',a-1.015,t,1.78,.11,.977,.277)
  for j in range(3):B('red',a-1.04,t+.254*(j-1),1.512,.189,.195,.142)
 for j in (0,1):till(P,B,x,y-1.576+j*1.036,1.202,r-pi/2)
 for j in range(6):
  v=y+.338+.178*j
  cyl('eggshell',*P(x-.106,v,1.213),.189,.043,8,.061,0)
  cyl('red',*P(x-.106,v,1.256),.071,.05,8,.057,0)
 for j in range(2 if w>12 else 1):
  order_pad(q,a-1.134-1.109*j,.681,4+j)
 # Slim front promotional stand.
 B('brushed',.991,.224,.091,.619,.339,.058)
 B('chrome',.991,.224,.512,.048,.047,.817)
 B('coffeem',.991,.224,1.28,.65,.06,.866)
 q.sign('Fast6',.991,.177,1.28,.614,.796,0,'fastmenu')
def apron154():
 burger((134.72,248.327,8.439),pi/2,14.84,7.974,154)
def pier118():
 mstand()
 hotfish()
 baguette((21.78,1111.549,6.335),pi)
 burger((-11.973,1128.172,6.339),0,9.962,8.364,118)


def cake_case(q,x,y,z,n=5,rows=2,colour='chrome'):
 # Open at the staff side. Glass, individual trays, pastries, price tickets and a light at each shelf.
 P=q.P;B=q.B
 w=n*.272;h=.288*rows+.07
 B('coffeem',x,y,z+.046,w,.598,.081)
 B('glass',x,y-.284,z+h/2,w,.017,h)
 for k in (-1,1):
  B('glass',x+k*w*.5,y,z+h/2,.016,.587,h)
  for s in (-1,1):B(colour,x+k*w*.5,y+s*.284,z+h/2,.023,.026,h)
 B('glass',x,y,z+h,w,.58,.019)
 for j in range(rows):
  H=z+.09+.281*j
  B(colour,x,y,H,w,.58,.019)
  B('lamp',x,y-.244,H+.231,w,.026,.018)
  B(colour,x,y-.282,H+.246,w,.031,.036)
  for i in range(n):
   u=x+.272*(i-(n-1)/2)
   B('porcelain',u,y,H+.022,.236,.429,.023)
   B('coffeem',u,y-.222,H+.051,.145,.018,.086)
   B('ivory',u,y-.237,H+.059,.109,.008,.018)
   for f in (-.057,.12):
    v=y+f
    if (i+j)%3==0:
     cyl('oolong',*P(u,v,H+.034),.082,.069,9,.08,l=0)
     cyl('white',*P(u,v,H+.111),.038,.081,9,.055,l=0)
     cyl('lacquer',*P(u,v,H+.145),.035,.03,8,.019,l=0)
    elif (i+j)%3==1:
     B('wood',u,v,H+.045,.158,.129,.025)
     B('milktea',u,v,H+.088,.16,.126,.054)
     B('coffeem',u,v,H+.124,.16,.126,.024)
     for k in (-.041,0,.041):B('white',u+k,v,H+.139,.009,.129,.005)
    else:
     ell('pew',P(u,v,H+.067),.087,.069,.058,8,4,.13,l=0)
     for k in (-.04,0,.04):B('milktea',u+k,v,H+.12,.014,.056,.012,angle=-.52)
def roundel(q,x,y,z,s=.56):
 # An original enamel cup pictogram on the hanging green light box.
 B=q.B;P=q.P
 for m,r,v in [('frame',1,.079),('neon',.978,.089),('roast',.913,.096)]:
  tube(m,P(x,y-v,z),P(x,y+v,z),s*r,40,l=0)
 for side in [-1,1]:
  def line(pts,w):
   arc('neon',[P(x+u*side*s,y+.112*side,z+v*s)for u,v in pts],s*w,l=0)
  line([(-.536,.055),(.41,.055),(.396,-.136),(.32,-.305),(.175,-.391),(-.266,-.391),(-.397,-.319),(-.498,-.189),(-.536,.055)],.074)
  line([(.418,.024),(.538,.034),(.613,-.037),(.603,-.135),(.53,-.227),(.374,-.25)],.057)
  line([(-.543,-.511),(.462,-.511)],.066)
  for u in [-.264,-.062,.141]:line([(u+.025,.181),(u-.028,.309),(u+.039,.456),(u+.026,.573)],.056)
def islandB():
 layer('112 • Coffee island and merchandise',0)
 q=Unit('star-island','STARBUCKS COFFEE',(-137.88,1418.401,6.356),pi/2,7.511,4.338,3.734)
 B=q.B;P=q.P;r=q.r
 L=1.728;R=2.046
 # A U-shaped island leaves an actual staff aisle on the far side.
 def contour(d):
  t=R+d
  return [P(.563,R+t,0)]+[P(L+t*sin(i*pi/21),R+t*cos(i*pi/21),0)for i in range(22)]+[P(-L-t*sin(i*pi/21),R-t*cos(i*pi/21),0)for i in range(22)]+[P(-.563,R+t,0)]
 def band(m,d1,d2,z,h):
  out=contour(d1);ins=contour(d2)
  A=[add(v,(0,0,z)) for v in out];B=[add(v,(0,0,z)) for v in ins]
  a=[add(v,(0,0,h))for v in A];b=[add(v,(0,0,h))for v in B]
  for i in range(len(A)-1):
   quad(m,A[i+1],A[i],a[i],a[i+1],l=0)
   quad(m,B[i],B[i+1],b[i+1],b[i],l=0)
   quad(m,a[i+1],a[i],b[i],b[i+1],l=0)
   quad(m,A[i],A[i+1],B[i+1],B[i],l=0)
  quad(m,A[0],B[0],b[0],a[0],l=0)
  quad(m,B[-1],A[-1],a[-1],b[-1],l=0)
 ring=contour(.168)
 flat('wood',Polygon([p[:2] for p in ring]),q.o[2]+.004,l=0)
 band('coffeem',-.081,-.782,.005,.154)
 band('lamp',-.052,-.802,.159,.028)
 band('oolong',-.043,-.812,.187,.842)
 band('bronze',.027,-.825,1.029,.046)
 band('marble',.104,-.909,1.075,.084)
 band('lamp',.041,-.013,1.044,.02)
 outer=contour(-.017)
 for a,b in zip(outer,outer[1:]):
  steps=max(1,round(dist(a,b)/.091))
  for i in range(steps):
   o=mix(a,b,(i+.5)/steps)
   box('birch',add(o,(0,0,.609)),.058,.053,.827,atan2(b[1]-a[1],b[0]-a[0]),0)
 B('coffeem',0,-.077,.635,3.47,.123,.558)
 q.txt('STARBUCKS COFFEE',0,-.151,.638,3.231,.212,'neon','arialbd')
 cake_case(q,-.854,.353,1.162,6,2,'bronze')
 till(P,B,.459,.313,1.159,r)
 for j in range(5):
  u=.929+.125*j
  cyl('eggshell',*P(u,.437,1.165),.127+j*.031,.036,9,.062,l=0)
  cyl('roast',*P(u,.437,1.214),.071,.051,9,.055,l=0)
  cyl('white',*P(u,.437,1.289+j*.031),.012,.068,9,l=0)
 espresso(q,-1.421,3.662,1.159)
 espresso(q,1.475,3.64,1.159,'coffeem')
 for i in (-2.226,-.711,.706,2.279):grinders(q,i,3.49,1.159)
 # Oak merchandise risers and stainless lidded containers on the rounded returns.
 for s in (-1,1):
  x=3.259*s
  B('wood',x,2.476,1.852,.521,.116,1.383)
  B('birch',x+.221*s,1.774,1.852,.032,1.397,1.384)
  B('wood',x,1.129,1.852,.821,.17,1.384)
  q.sign('Beans0' if s<0 else 'Beans1',x,1.026,1.846,.756,1.318,0,'bakery')
  for j in range(4):
   z=1.193+.324*j
   B('birch',x,1.95,z,.556,1.238,.046)
   B('lamp',x,1.482,z-.025,.49,.095,.032)
   for i in range(3):
    for k in range(3):
     v=1.485+k*.219;u=x+(i-1)*.155
     m=('eggshell','roast','milktea','coffeem')[(k+j)%4]
     cyl(m,*P(u,v,z+.024),.195,.052,8,.063,l=0)
     cyl('brushed',*P(u,v,z+.215),.031,.067,8,l=0)
     B('white' if m!='eggshell' else 'roast',u,v-.059,z+.133,.055,.018,.053)
  B('brushed',x,1.26,1.813,.057,.054,1.31)
  for i in range(4):cyl('trim',*P(2.634*s,1.439+.259*i,1.162),.244,.101,10,l=0)
 # Low bridge with bevelled ends and a projecting two-sided illuminated sign.
 for s in (-1,1):
  x=3.241*s
  B('coffeem',x,2.152,3.09,.137,.108,1.188)
  B('bronze',x,2.152,3.329,.164,.132,.092)
 B('coffeem',0,2.15,3.711,6.816,.246,.185)
 B('lamp',0,2.058,3.608,6.597,.046,.031)
 B('coffeem',2.649,.995,3.722,.119,2.422,.156)
 B('brushed',2.649,-.136,3.507,.06,.062,.33)
 roundel(q,2.649,-.136,2.769,.578)
 for j in (-1,1):
  x=1.133*j
  B('coffeem',x,2.157,3.043,2.224,.116,.853)
  for s in (-1,1):
   sign('CoffeeA' if j<0 else 'CoffeeB',P(x,2.157+s*.073,3.044),2.167,.791,r+(pi if s>0 else 0),0,'barled')
  for s in (-1,1):B('trim',x+.881*s,2.153,3.534,.041,.039,.242)


def low_annex(q,skin):
 # A narrow glazed clerestory sits above the low soffit; set it back from the inclined ribs.
 B=q.B;P=q.P;d=q.d;a=q.a;w=q.w
 B('tile',0,d/2,.043,w-.019,d,.053)
 B('clad',0,d-.122,2.118,w,.22,4.23,1)
 B('lightwall',0,d*.5,3.628,w,d,.137)
 B('porcelain',0,d*.5,4.242,w+.122,d+.319,.143,1)
 B('silver',0,d*.5,4.368,w+.188,d+.397,.112)
 B('metalblue',0,1.942,4.953,w,.367,1.083,1)
 B('faGlass',0,1.046,4.939,w,.038,1.081)
 B('brushed',0,d*.5+.318,5.514,w+.117,d-.63,.107,1)
 for j in range(7):B('silver',-a+j*w/6,1.024,4.961,.064,.086,1.066)
 for j in [-1,1]:
  B('faGlass',j*(a-.037),d*.5+.463,4.939,.051,d-1.063,1.084)
  B('milktea',j*(a-.105),d*.5+.521,2.065,.191,d-1.052,4.125,1)
  B(skin,j*(a-.167),.37,2.068,.323,1.625,4.132,1)
  B('chrome',j*(a-.167),.36,.164,.353,1.65,.225)
 for i in range(8):
  for k in [.441,2.564,d-1.615]:q.light((i-3.5)*w/8.31,k,3.561)
def baguette(o,r,W=10.151,D=7.876,code='118'):
 layer(str(code)+' • Paris Baguette',0)
 q=Unit('baguette','巴黎贝甜',o,r,W,D,3.554)
 B=q.B;P=q.P;a=q.a;w=q.w;d=q.d
 low_annex(q,'navy')
 # Rolled portal at the corner with continuous double edging and a cream underside.
 b=a-.921;ra=.764
 B('navy',-.404,.057,3.69,w-.862,1.096,1.086,1)
 B('navy',b+.392,1.481,3.692,.756,2.438,1.084,1)
 for i in range(18):
  u=i*pi/36;v=(i+1)*pi/36
  def corner(t,z,f=ra):return P(b+f*sin(t),.288-f*cos(t),z)
  quad('navy',corner(u,3.148),corner(v,3.148),corner(v,4.233),corner(u,4.233),l=1)
  face('birch',(corner(v,3.149),corner(u,3.149),P(b,.288,3.149)),l=0)
  for z in (3.238,4.129):beam('gold',corner(u,z,ra+.018),corner(v,z,ra+.018),.031,l=0)
 for z in (3.238,4.129):B('gold',-.417,-.507,z,w-.953,.035,.042)
 q.txt('PARIS  BAGUETTE',-.428,-.53,3.719,6.891,.47,'neon','timesbd',.034)
 for j in [-1,1]:
  x=j*(a-.889)-.226
  tube('neon',P(x,-.51,3.716),P(x,-.547,3.716),.371,31,l=0)
  tube('navy',P(x,-.551,3.716),P(x,-.574,3.716),.334,31,l=0)
  q.txt('B',x,-.59,3.719,.432,.473,'neon','timesbd')
 B('birch',0,1.014,3.081,w-.617,2.719,.124)
 for i in range(12):
  x=(i-5.5)*(w-.817)/12
  B('oak',x,1.019,2.99,.057,2.683,.107)
  q.light(x+.293,.006,3.041)
 # Warm cellar wall with inlaid gold title, open windows framing the illuminated displays.
 B('wood',0,d-.285,1.851,w-.426,.239,3.51)
 B('birch',0,d-.433,1.714,w-.551,.093,3.358)
 for k in (-1,1):
  u=k*(w*.25-.193);v=d-.721
  B('coffeem',u,v,1.693,w*.5-.431,.438,2.218)
  q.sign('Breadwall' if k>0 else 'Cakes',u,v-.237,1.71,w*.5-.636,2.097,0,'bakery')
  B('pew',u,v-.045,.359,w*.5-.477,.635,.62)
  B('marble',u,v-.097,.661,w*.5-.385,.768,.073)
  B('lamp',u,v-.276,2.812,w*.5-.61,.12,.041)
 B('navy',0,d-.878,3.139,w-.621,.183,.623)
 q.txt('巴黎贝甜',0,d-.983,3.15,2.316,.346,'neon','simhei')
 # The entrance is between the two glazed islands.
 for k in (-1,1):
  x=k*(a-1.879);v=1.645
  B('navy',x,v,.496,2.673,1.052,.841)
  B('chrome',x,v,.126,2.713,1.097,.129)
  for j in range(15):B('metalblue',x+.175*(j-7),v-.534,.519,.032,.046,.658)
  B('marble',x,v,.951,2.782,1.157,.087)
  B('lamp',x,v-.544,.872,2.691,.048,.045)
  cake_case(q,x+.284*k,v-.155,.999,7,2 if k<0 else 3,'bronze')
  if k<0:till(P,B,x+1.055,v-.12,.995,r)
  else:
   for j in range(4):cyl('ivory',*P(x-1.098,v-.356+j*.167,1.001),.131,.081,9,l=0)
  B('glass',k*(a-.21),.723,1.684,.018,1.918,2.88)
  q.pendulum(x,v,2.496,'gold',1.29)
  # Snack counters face a 2.4 m central aisle.
  B('birch',x,4.563,.525,2.266,1.387,.915)
  B('coffeem',x,4.563,.949,2.351,1.437,.141)
  for f in range(3):
   Y=4.146+.399*f
   B('pew',x,Y,1.066+.039*f,2.254,.386,.065+.078*f)
   for j in range(7):
    X=x+.302*(j-3)
    ell('honey' if (f+j)%2 else 'oolong',P(X,Y,1.163+.078*f),.144,.111,.081,9,4,-.19,l=0)
    for t in [-1,0,1]:B('milktea',X+.052*t,Y,1.241+.078*f,.015,.089,.009,angle=-.59)
  B('glass',x,3.849,1.254,2.366,.017,.416)


def hotfish():
 from chengdu_dining import bistro_seats,dishes
 from boards import show
 layer('118 • Pickled mustard fish',0)
 q=Unit('acidfish','山城外 酸菜鱼 · 川菜',(32.628,1110.159,6.335),pi,10.44,6.547,3.554)
 B=q.B;P=q.P;a=q.a;w=q.w;d=q.d
 low_annex(q,'wood')
 B('bronze',0,-.143,3.67,w,.635,1.275,1)
 B('honey',0,-.486,3.67,w-.121,.096,1.136)
 for k in [-1,1]:
  B('gold',0,-.564,3.67+.501*k,w-.234,.081,.041)
  B('wood',k*(a-.238),.111,1.598,.484,1.24,2.956)
  B('lamp',k*(a-.237),-.521,1.631,.042,.048,2.617)
 q.txt('山城外',-.669,-.591,3.704,2.543,.751,'neon','simkai',.059)
 q.txt('酸菜鱼',1.637,-.624,3.714,1.511,.398,'coffeem','simhei',.025)
 q.txt('川菜',3.516,-.624,3.714,1.035,.398,'coffeem','simhei',.025)
 tube('coffeem',P(2.696,-.625,3.725),P(2.696,-.663,3.725),.061,12,l=0)
 # Twin stylised fish in a red seal.
 B('ivory',-2.771,-.56,3.677,.746,.084,.895)
 for j in [-1,1]:
  x=-2.764;y=-.624;z=3.675+j*.115
  arc('clay',[P(x+.216*cos(i*pi/10),y,z+.118*sin(i*pi/10)) for i in range(21)],.049,l=0)
  tube('clay',P(x+.129*j,y,z),P(x+.129*j,y-.043,z),.033,8,l=0)
  arc('clay',[P(x-.181,y,z+.241*j),P(x,y,z+.119*j),P(x+.181,y,z+.241*j)],.047,l=0)
 B('gold',0,.019,2.981,w,.951,.174)
 B('lamp',0,-.423,2.881,w-.689,.037,.034)
 for i in range(34):B('pew',-4.817+i*.293,.562,3.43,.101,1.385,.241)
 B('clay',0,d-.278,1.796,w-.441,.258,3.433)
 for t in [-1,1]:
  q.sign('Fish' if t==-1 else 'Spicy',t*2.296,d-.43,1.82,4.468,2.986,0,'gourmet')
  B('lamp',t*2.296,d-.443,3.338,4.452,.061,.061)
 B('wood',3.244,3.673,.606,.859,4.337,1.069)
 B('marble',3.244,3.673,1.189,1.024,4.543,.105)
 B('lamp',2.801,3.673,1.096,.099,4.421,.034)
 B('wood',4.126,3.674,2.794,2.211,4.394,1.26)
 show('Cuisinewall',P(4.781,3.661,1.514),4.581,2.833,pi/2,0,'kitchen')
 for j in range(4):
  v=5.284-j*1.071
  q.sign('Dish'+str(3+j),3.003,v,2.823,1.048,1.142,-pi/2,'chaosign')
  dishes(P,3.146,v,1.248,q.r,1)
 B('wood',3.904,1.274,.623,2.148,.719,1.088)
 B('marble',3.884,1.274,1.18,2.299,.836,.099)
 till(P,B,3.577,1.23,1.23,pi)
 B('coffeem',3.888,.89,.646,1.847,.081,.751)
 q.txt('点餐取餐',3.894,.842,.705,1.416,.325,'lamp','simhei',.018)
 for j in range(3):
  x=-3.877+j*2.13
  for k in range(2):
   y=1.569+k*2.824
   bistro_seats(q,x,y,3*k+j,4)
   q.pendulum(x,y,2.433,'clay',1.339)
 B('wood',-4.299,-.511,.885,1.026,.201,1.624)
 q.sign('Fish',-4.301,-.629,1.201,.959,.689,0,'gourmet')
 q.txt('感受山城味',-4.277,-.634,.646,.884,.158,'lamp','simkai')

