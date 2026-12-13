"""Domestic shuttle satellite. Seat total and gate range per the Jan 2020 opening coverage.
Local +Y faces the apron service road, +X follows the long axis to the northeast."""
from core import *
from satplan import r,world as P,roof,plan,gates
from terminal import letters
from retail import shop
def B(m,x,y,z,w,d,h,l=0):box(m,P(x,y,z),w,d,h,r,l)
def shape(p):return Polygon([P(x,y)[:2] for x,y in p])
def shell():
 layer('Satellite | stone floor and glazed concourse',2)
 body=shape(plan)
 extrude('concrete',body.buffer(.63,join_style=2),-1.52,1.674,'slab',2)
 flat('aggregate',body,.18,0)
 flat('walkdeck',body,.179,2)
 for y in (8.01,9.86,-.76,-6.91):B('steel',0,y,.183,115 if y<-4 else 128,.046,.003)
 B('slab',0,23.46,.051,135.38,6.34,.202,1)
 plate('walkdeck',P(0,23.46,.151),135.38,6.34,*axis(r),l=2)
 for x in [-67.71,-66.78]:B('slab',x,9,.079,3.93,14,.171,1)
 plate('walkdeck',P(-68.83,9,.162),2.46,14,*axis(r),l=2)
 for x,y in [(-68.8,8.88),*[(x,25.6) for n,x in gates]]:
  B('waygold',x,y,.17,3.29,.15,.017)
 for i,(a,b) in enumerate(zip(plan,plan[1:]+plan[:1])):
  L=dist(a,b);A=r+atan2(b[1]-a[1],b[0]-a[0])
  def E(u,z,offset=0):return pos(P(*mix(a,b,u/L),z),A,0,offset,0)
  if i in [4,5]:
   doors=[(a[0]-x,n) for n,x in gates] if i==4 else [(20.3-8.88,49)]
   ends=[0,*sorted([w+j*1.69 for w,n in doors for j in [-1,1]]),L]
   for c,d in zip(ends,ends[1:]):
    door=next((n for w,n in doors if abs(w-(c+d)*.5)<.01),None)
    H=2.929 if door else .09
    count=1 if door else max(1,round((d-c)/1.66))
    for j in range(count):
     a1,b1=c+(d-c)*j/count,c+(d-c)*(j+1)/count
     quad('glass',E(a1,H),E(b1,H),E(b1,5.29),E(a1,5.29),l=2)
     beam('frame',E(a1,H),E(a1,5.33),.097,.136,1)
     if not door:
      beam('brushed',E(a1,.199),E(b1,.199),.155,.198,1)
      for z in (1.14,1.253):beam('frosted',E(a1,z),E(b1,z),.038,.038,0)
    if door:
     x=(c+d)/2
     for side in [-1,1]:
      u=x+side*1.703
      box('brushed',E(u,1.61),.19,.26,3.11,A,1)
      box('bal',E(u+side*.79,1.526,.163),1.44,.069,2.681,A,0)
      box('frame',E(u+side*1.51,1.526,.163),.052,.079,2.72,A,0)
     box('alum',E(x,2.974),3.61,.49,.432,A,1)
     box('screen',E(x,3.537),1.63,.224,.683,A,0)
     if door!=49:
      letters(str(door),E(x,3.544,-.128),.77,.482,'cool',A,0,dep=.015)
      panel('satbus',E(x,3.44,.15),2.36,.482,A+pi)
     else:panel('satbus',E(x,3.537,-.19),3.81,.711,A)
   for z in (2.976,4.219):beam('frame',E(0,z),E(L,z),.153,.117,1)
  else:
   beam('porcelain',E(0,2.725),E(L,2.725),.338,5.377,2)
   beam('trim',E(0,.447),E(L,.447),.398,.635,1)
   for k in range(round(L/1.64)):
    x=L*(k+.5)/round(L/1.64)
    box('silver',E(x,2.84,-.17),.023,.027,4.429,A,0)
   for j in range(round(L/8.9)):
    x=L*(j+.5)/round(L/8.9)
    box('frame',E(x,2.411,-.197),2.371,.216,3.931,A,1)
    box('blackglass',E(x,2.45,-.305),2.184,.037,3.66,A,1)
    for k in [-1,1]:box('alum',E(x+k*.492,2.36,-.34),.058,.037,3.71,A)
    box('alum',E(x,3.203,-.34),2.36,.037,.065,A)
    if j%4==1:
     box('zinc',E(x,3.5,-1.17),4.21,2.197,.218,A,1)
     box('lamp',E(x,3.37,-1.17),2.29,.158,.06,A)
     box('steel',E(x,1.61,-.337),2.22,.066,2.95,A,1)
     for s in (-.52,.52):box('screen',E(x+s,1.707,-.376),.847,.078,1.3,A)
 layer('Satellite | overhanging roof',2)
 top=shape(roof);extrude('veil',top,5.04,2.86,'zinc',2)
 flat('soffit',top,5.029,1)
 for a,b in zip(roof,roof[1:]+roof[:1]):
  for z in [5.08,6.516,7.895]:beam('trim',P(*a,z),P(*b,z),.124,.114,1)
  for k in range(round(dist(a,b)/2.54)):
   q=mix(a,b,k/round(dist(a,b)/2.54))
   beam('frame',P(*q,5.08),P(*q,7.9),.054,.055,0)
  cyl('rubber',*P(*a,7.89),.23,.151,8,l=1);cyl('hot',*P(*a,8.126),.208,.083,7,l=1)
 for j in range(-4,5):
  x=14.44*j;B('zinc',x,-4.1,8.23,3.14,4.061,.68,1)
  B('vent',x,-4.1,8.596,2.49,3.502,.095)
  for i in [-1,1]:cyl('frame',*P(x,-4.1+i*.91,8.644),.072,.698,12,l=0)
 for i in range(29):
  x=(i-14)*4.83
  for y in (22.34,25.77):
   B('frame',x,y,4.984,.61,.393,.116,1)
   B('lamp',x,y,4.914,.418,.246,.047,1)
  if i%4==2:
   B('rubber',x,27.23,5.46,.851,.215,.42,1)
   for s in [-1,1]:tube('hot' if s<0 else 'mint',P(x+s*.18,27.32,5.46),P(x+s*.18,27.436,5.46),.091,8,l=0)
 for i in range(-3,4):
  x=i*18.4
  B('brushed',x+4.24,19.7,2.647,.71,.71,5.07,1)
  for y in (-6.1,2.07):
   if y<0 and abs(i)==3:continue
   B('porcelain',x+8.1,y,2.615,.79,.79,5.08,1)
   B('brushed',x+8.1,y,.46,.821,.821,.58,0)
 for i in range(-19,20):
  x=i*3.39
  bottom=max(-22.95,abs(x)-66.84)
  B('diffuser',x,(20.3+bottom)/2,4.963,.064,20.3-bottom,.066)
  for s in (-.63,.63):
   for d in [-.042,0,.042]:B('frame',x+s+d,(20.3+bottom)/2,5.016,.019,20.3-bottom,.019)
  for j in range(-6,7):
   if 3.2*j>bottom:
    for s in (-.91,.91):cyl('cool',*P(x+s,3.2*j,4.98),.039,.091,7,l=0,caps=True)
 for j in range(-4,5):
  y=j*4.4;B('cool',0,y,4.915,min(132,132+y*2),.075,.063)

def seatbank(x,y,count,single=False):
 # Formed polyurethane shell with radiused lip. Common beam, feet and arm supports.
 pitch=.633
 B('frame',x,y,.54,.433 if not single else .143,pitch*count,.116)
 profile=[(.071,1.189),(.075,1.228),(.117,1.232),(.219,.784),(.24,.69),(.283,.657),(.633,.675),(.699,.657),(.691,.593),(.641,.616),(.247,.59),(.191,.639),(.145,.76)]
 for s in ([1] if single else [-1,1]):
  for k in range(count):
   b=y+(k+.5-count/2)*pitch
   for w in [-1,1]:
    v=[P(x+s*u,b+w*.268,z) for u,z in profile]
    face('satchair',v[:3])
    for h in [(0,2,12),(2,3,12),(3,4,11,12),(4,5,10,11),(5,6,9,10),(6,7,8,9)]:face('satchair',[v[i] for i in h])
   for i,(a,z) in enumerate(profile):
    c,d=profile[i-1]
    quad('satchair',P(x+s*a,b-.268,z),P(x+s*a,b+.268,z),P(x+s*c,b+.268,d),P(x+s*c,b-.268,d))
  for i in range(count+1):
   b=y+(i-count/2)*pitch
   beam('chrome',P(x+s*.205,b,.563),P(x+s*.275,b,.855),.047,.044,0)
   B('chrome',x+s*.437,b,.844,.41,.052,.057)
   B('veil',x+s*.437,b,.877,.413,.052,.018)
  for b in ([y] if single else [y-(count-2)*pitch/2,y+(count-2)*pitch/2]):
   for t in [-1,1]:
    beam('steel',P(x+s*.346,b,.544),P(x+s*(.366+t*.179),b,.214),.066,.068,0)
    B('rubber',x+s*(.366+t*.179),b,.208,.116,.076,.051)
   B('brushed',x+s*.314,b,.561,.542,.071,.055)
def furnish():
 layer('Satellite | departure islands 50–56')
 for n,x in gates:
  # Dark indigo gate totem, desk and flanking monitors.
  a=x+3.112
  B('gateblue',a,13.71,2.53,1.29,.727,4.752,1)
  B('alum',a,13.71,.299,1.342,.764,.254)
  for h,dy,A in [(3.832,-.386,r),(3.832,.38,r+pi)]:letters(str(n),P(a,13.71+dy,h),.871,.682,'cool',A,0,dep=.009)
  for s in [-1,1]:
   B('frame',a+s*.627,13.71,2.033,.063,.746,2.509)
   panel('out'+str(n%4+1),P(a+s*.689,13.71,2.704),1.04,.638,r+s*pi/2)
  B('alum',a+1.25,13.671,.752,3.047,.923,1.12,1)
  B('gateblue',a+1.25,13.171,.741,2.811,.087,.881)
  B('porcelain',a+1.25,13.562,1.351,3.179,1.09,.112)
  B('screen',a+1.698,13.622,1.653,.611,.179,.49)
  panel('out'+str(n%4+1),P(a+1.86,13.611,3.351),1.754,.977,r)
  B('frame',a+1.86,13.611,4.356,.075,.075,1.132)
  for u in [-1.25,1.25]:
   for v in [10.86,12.31,13.76,15.21]:
    cyl('steel',*P(x+u,v,.19),.975,.033,6,l=0)
    cyl('chrome',*P(x+u,v,.187),.057,.179,8,l=0)
    cyl('trim',*P(x+u,v,1.11),.112,.062,7,l=0)
   B('blue',x+u,13.035,1.185,.023,4.34,.072)
  for j in [-1,1]:
   B('alum',x+j*.893,13.56,.823,.277,1.443,1.27)
   B('ink',x+j*.893,13.56,1.477,.288,1.454,.068)
   B('mint',x+j*.893,12.823,1.384,.226,.024,.083)
  B('waygold',x,11.607,.192,1.891,.113,.008)
  if n%2==0:
   panel('satdoor',P(x,9.16,3.836),3.148,.694,r-pi/2,two=True)
   for j in [-1,1]:B('veil',x,9.16+j*1.293,4.601,.026,.026,.9)
 layer('Satellite | ivory sling seats')
 seats=[]
 for n,x in gates:
  for i in range(-2,3):
   a=x+i*3.12
   for y,lim in [(-10.62,45.51),(-3.2,56.22),(4.464,63.01)]:
    if abs(a)<=lim:seats.append((a,y))
 assert len(seats)<=100 and len(seats)>=86,len(seats)
 more=600-len(seats)*6
 for j,(x,y) in enumerate(seats):seatbank(x,y,6+(j+1)*more//len(seats)-j*more//len(seats))
 seatbank(-58.28,-3.2,1,True)
 assert 2*(len(seats)*6+more)+1==1201
 layer('Satellite | concessions and services')
 for x,kind in [(-20.86,'panda'),(0,'shop'),(20.86,'cafe')]:shop(P(x,-17.69,.177),r+pi,kind,15.92,5.45)
 for x,k in [(-36.22,'satlounge'),(36.22,'satclinic')]:
  B('wood' if x<0 else 'lightwall',x,-20.42,2.52,14.421,5.392,4.728,1)
  B('alum',x,-17.711,1.67,4.23,.149,3.055)
  B('blackglass',x,-17.597,1.665,3.96,.129,2.941)
  for u in [-1,1]:B('chrome',x+u*.089,-17.519,1.566,.04,.041,.601)
  panel(k,P(x,-17.589,3.895),4.262,1.009,r+pi)
 for s in [-1,1]:
  for x in (10.49,31.24,46.62):
   y=3.3;B('brushed',s*x,y,.294,.637,.887,.175)
   B('frame',s*x,y,1.406,.205,.721,2.183)
   for j in [-1,1]:panel('out'+str((int(x)+j)%4+1),P(x*s+j*.121,y,1.527),.745,1.271,r+j*pi/2)
 panel('satbus',P(-63.55,8.88,3.622),3.685,.815,r+pi/2,two=True)
 for j in [-1,1]:B('frame',-63.55,8.88+j*1.436,4.516,.035,.035,1.01)
def build_satellite():
 asset('Satellite');shell();furnish()
 from coach import shuttle as bus
 layer('Satellite | transfer bus')
 bus(P(-71.23,10.26,.06),r+pi/2)

