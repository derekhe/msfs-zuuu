"""Reusable airside props. Static and kept clear of stand envelopes."""
from precinct import *
def tires(q,x,y,r,w,detail=True):
 for s in [-1,1]:
  q.tube('rubber',(x,s*(y-w),r+.056),(x,s*y,r+.056),r,12 if detail else 8)
  q.tube('trim',(x,s*(y+.004),r+.056),(x,s*(y+.026),r+.056),r*.62,9)
  if detail:
   q.tube('alum',(x,s*(y+.027),r+.056),(x,s*(y+.061),r+.056),r*.367,9)
   q.B('wheel',x+.02,y*s,r*1.83+.134,r*2.34,.115,.117)
def tractor(q,color='freight'):
 # +X faces the tow direction. Cabin, mirror struts, differential, battery housing.
 P,B=q.P,q.B
 B('rubber',0,0,.468,3.732,1.331,.49)
 B(color,0,0,.85,3.726,1.572,.699)
 B('trim',-.824,0,1.247,2.06,1.528,.124)
 B('rubber',1.882,0,.461,.233,1.62,.216)
 B('blackglass',.994,0,1.737,1.545,1.533,1.123)
 B(color,.987,0,2.334,1.691,1.625,.162)
 B('steel',-.846,0,1.398,1.655,1.173,.209)
 B('vent',-.896,0,1.526,1.57,1.081,.054)
 B('wheel',1.868,0,.889,.067,.905,.324)
 B('brushed',-1.892,0,.515,.183,.321,.351)
 cyl('trim',*P(-1.989,0,.34),.42,.079,8,l=0)
 for i in [-1,1]:
  B(color,.225,i*.767,1.738,.125,.085,1.206)
  q.beam(color,(1.788,i*.767,1.133),(1.649,i*.767,2.358),.085)
  B('frame',.756,i*.772,1.752,.053,.05,1.149)
  B('trim',.957,i*.773,1.188,1.574,.073,.072)
  B('ivory',.923,i*.794,1.023,1.077,.023,.246)
  B('red',.659,i*.812,1.051,.344,.027,.043)
  B('navy',.941,i*.812,.995,.756,.027,.037)
  B('alum',.758,i*.808,.691,.947,.094,.075)
  B('grey',-.739,i*.719,1.352,2.098,.135,.337)
  for j in range(5):B('ivory',-1.645+.364*j,i*.794,1.064,.181,.022,.061)
  B('cool',1.852,i*.576,.922,.082,.222,.143)
  B('hot',-1.867,i*.571,.872,.027,.156,.109)
  q.beam('frame',(1.491,i*.769,2.162),(1.64,i*1.067,2.067),.032)
  B('trim',1.64,i*1.068,1.976,.068,.129,.296)
 for x in (-1.067,1.174):tires(q,x,.826,.389,.241)
 B('rubber',1.633,0,1.259,.194,1.574,.054)
 cyl('rubber',*P(.833,0,2.396),.072,.151,9,l=0)
 cyl('orange',*P(.833,0,2.463),.197,.124,9,l=0)
 B('led',.84,0,2.626,.177,.177,.041)
def lading(q,x,y,z,w,d,h):
 # Corners are chamfered, with a rounded cap under the lashings.
 p=[(-1,-.941),(-.958,-1),(.958,-1),(1,-.941),(1,.941),(.958,1),(-.958,1),(-1,.941)]
 def profile(t,g):return [q.P(x+a*w*.5*g,y+b*d*.5*g,z+t*h) for a,b in p]
 for k,(a,b,c,e) in enumerate([(0,.083,.968,1),(.083,.91,1,.982),(.91,1,.982,.911)]):
  l=profile(a,c);u=profile(b,e)
  for i in range(8):
   U=1 if i in (2,6) else .662 if i in (0,4) else .057
   quad('wrapped',l[i-1],l[i],u[i],u[i-1],[(0,a),(U,a),(U,b),(0,b)],0)
 q.plank('wrapped',x,y,z+h+.009,.879*w,.913*d)
 for i in range(8):
  quad('wrapped',u[i-1],u[i],mix(u[i],q.P(x,y,z+h),.18),mix(u[i-1],q.P(x,y,z+h),.18),l=0)
def container(q,x,y,z,wide=True):
 # Lower-deck ULD with bevel, rounded ridge, reinforced frame and roll-up blue access panel
 w=1.995 if wide else 1.523
 shape=[(-w/2,.621),(w*-.282,0),(w/2,0),(w/2,1.578),(w/2-.062,1.638),(-w/2+.055,1.638),(-w/2,1.564)]
 def p(j,t):return q.P(x+shape[j][0],y+t,z+shape[j][1])
 for j in range(len(shape)):
  quad('alum',p(j-1,-.758),p(j-1,.758),p(j,.758),p(j,-.758),l=0)
 for s in [-1,1]:
  v=s*.754
  for j in range(2,7):face('silver',[p(0,v),p(j-1,v),p(j,v)],l=0)
  for j in range(7):beam('frame',p(j-1,v),p(j,v),.044,.061,0)
  q.B('bluedoor',x+.184,y+v,.818+z,w-.561,.062,1.43)
  for j in range(3):q.B('grey',x+.184,y+v+s*.044,z+.441+j*.378,w-.597,.026,.028)
  q.B('ivory',x+.421,y+v+s*.056,z+1.242,.521,.028,.176)
  q.B('red',x+.415,y+v+s*.077,z+1.255,.441,.027,.056)
def dolly(q,mode='pallet',variant=0):
 P,B=q.P,q.B
 B('steel',0,0,.448,3.45,2.249,.17)
 B('indigo',0,0,.334,3.552,2.306,.136)
 B('alum',0,0,.551,3.492,2.177,.09)
 for x in [-1.3,1.27]:tires(q,x,.993,.203,.226,False)
 for i in [-1,1]:
  q.beam('steel',(i*1.694,0,.362),(i*2.17,0,.349),.088,.091)
  for j in range(7):B('ivory' if j%2 else 'red',-1.46+j*.47,i*1.159,.421,.291,.043,.112)
  for j in [-1,1]:B('red',j*1.74,.84*i,.432,.069,.516,.127)
 if mode=='pallet':lading(q,.021,0,.614,3.28,2.141,1.706+.152*(variant%3))
 elif mode=='empty':
  for k in range(17):B('brushed',-1.515+k*.189,0,.61,.113,2.071,.064)
 elif mode=='uld':
  for t in [-1,1]:container(q,t*.846,0,.606,False)
def train(o,r,count=2,style='pallet',color='freight'):
 layer('Freight | cargo dollies and tractors',0)
 q=Site('Tow',0,*o[:2],0,0,degrees(r));q.o=o
 tractor(q,color)
 for i in range(count):
  t=Site('Pallet',0,*o[:2],0,0,degrees(r));t.o=q.P(-4.138-i*4.241,0,.002)
  dolly(t,style if i==0 else ['pallet','uld','pallet','empty'][i%4],i)
def truck(o,r,color='white',long=False):
 q=Site('Truck',0,*o[:2],0,0,degrees(r));q.o=o;P,B=q.P,q.B
 L=10.58 if long else 7.31
 B('frame',0,0,.883,L+2.28,1.867,.324)
 B('workshop',-1.036,0,2.396,L,2.452,2.613)
 B('ivory',-1.036,0,3.748,L+.126,2.49,.182)
 a=L/2-.911
 B(color,a+1.052,0,1.616,2.071,2.445,1.806)
 B('blackglass',a+1.085,0,2.614,2.049,2.477,1.179)
 B(color,a+1.073,0,3.354,2.181,2.471,.426)
 B('trim',a+2.106,0,1.478,.163,2.11,.668)
 B('silver',a+2.093,0,.713,.281,2.542,.29)
 for x in [-L/2,-L/2+1.21,a+1.152]:tires(q,x,1.229,.499,.414)
 for s in (-1,1):
  B(color,a+.38,s*1.237,2.413,.539,.072,1.846)
  B(color,a+2.066,s*1.216,2.614,.116,.094,1.222)
  B('cool',a+2.183,s*.863,.976,.095,.443,.213)
  B('blackglass',a+1.722,s*1.359,2.672,.216,.197,.423)
  B('brushed',-1.03,s*1.261,2.011,L,.074,.564)
  B('red',-1.03,s*1.282,1.256,L,.022,.052)
  B('trim',-L/2-1.123,s*.676,2.394,.077,.056,2.19)
  B('blue',a+.02,s*1.212,1.578,.224,.046,.236)

