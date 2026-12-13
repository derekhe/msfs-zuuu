"""Passenger sedan in three rigid assemblies. +X forward. Scenic only, no real identifiers."""
from core import *
def sedan(o,r,taxi=False,suv=False,mt=None,axle=None,index=None):
 c='cabJade' if taxi else mt or 'car';belt='silver' if taxi else c
 suv=suv and not taxi
 def P(*v):return pos(o,r,*v)
 def B(mat,x,y,z,w,d,h):box(mat,P(x,y,z),w,d,h,r)
 def Q(mat,a,b,c,d):quad(mat,P(*a),P(*b),P(*c),P(*d))
 def E(m,a,b,w,h=None):beam(m,P(*a),P(*b),w,h)
 def light(mat,x,y,z,w,d,h):ell(mat,P(x,y,z),w,d,h,9,5,r)
 h=1.607 if suv else 1.462
 id=int(abs(o[0]*51.32+o[1]*17.43))%32 if index is None else index%32
 # Shoulder and curved front. Body narrows in plan as well as in profile.
 stations=[(-2.332,.62,.758),(-2.301,.738,.885),(-2.231,.813,.951),(-2.139,.855,.974),(-1.922,.89,1.006),(-1.06,.907,1.029),(.18,.91,1.024),(1.33,.895,.953),(1.782,.881,.891),(2.06,.852,.842),(2.211,.791,.792),(2.29,.664,.773),(2.321,.45,.762)]
 def sect(x):
  w=np.interp(x,[s[0]for s in stations],[s[1]for s in stations])
  z=np.interp(x,[s[0]for s in stations],[s[2]for s in stations])
  return float(w),float(z)
 ordinates=sorted([p[0]for p in stations]+[u+dx for u in (-1.435,1.419)for dx in (-.393,-.364,-.27,-.147,0,.147,.27,.364,.393)])
 last=None
 for x in ordinates:
  w,z=sect(x);end=max(0,abs(x)-1.89)
  gap=min(abs(x-u)for u in (-1.435,1.419))
  bottom=.184+.37*end if gap>.391 else .34+sqrt(max(.0,.386**2-gap**2))
  curve=[(w-.052,bottom),(w-.009,bottom+.22*(z-bottom)),(w,.557*(z-bottom)+bottom),(w-.005,.81*(z-bottom)+bottom),(w-.032,z-.029),(w-.126,z+.012),(w-.32,z+.032)]
  row=[(x,-v,u)for v,u in curve]+[(x,v,u)for v,u in reversed(curve)]
  if last:
   for j in range(len(row)-1):
    k=min(j,len(row)-j-2)
    m=belt if k==0 else c
    Q(m,last[j],row[j],row[j+1],last[j+1])
   for k in [0,-1]:
    a,b=last[k],row[k]
    Q('wheel',b,a,(a[0],a[1]*.647,a[2]),(b[0],b[1]*.647,b[2]))
    if min(a[2],b[2])>.282 and abs(x)<1.88:E(belt,a,b,.033,.023)
  if x in (ordinates[0],ordinates[-1]):
   for j in range(len(curve)-1):
    a=(row[j],row[j+1],row[-j-2],row[-j-1])
    Q(c,*(a if x<0 else a[::-1]))
  last=row
 B('rubber',0,0,.228,4.36,1.166,.084)
 # Greenhouse, sloping windscreen, B-pillars, black seals, metallic roofline.
 roof=[(-1.919 if suv else -1.731,.782,.961,1.012),(-1.61 if suv else -1.236,.728,.966,h-.103),(-1.341 if suv else -.934,.697,.985,h-.026),(-.683,.699,.992,h),(-.271,.698,.99,h+.014),(.237,.691,.974,h-.007),(.492,.686,.963,h-.067),(1.206,.779,.921,1.023),(1.347,.781,.92,.967)]
 last=None
 for i,(x,w,b,z)in enumerate(roof):
  row=[(x,-.861,b),(x,-w,z-.021),(x,-w*.767,z+.005),(x,0,z+.027),(x,w*.767,z+.005),(x,w,z-.021),(x,.861,b)]
  if last:
   for k in range(len(row)-1):
    glass=(k in (0,5) and i not in (1,8))or (k not in (0,5) and i in (1,2,7,8))
    Q('blackglass' if glass else c,last[k],row[k],row[k+1],last[k+1])
   for k in (1,5):E(c,last[k],row[k],.057,.049)
   for k in (0,6):E('chrome',last[k],row[k],.026,.017)
  last=row
 for s in (-1,1):
  # Side details and asymmetric lamps
  E('shadow',(-.181,.874*s,.951),(-.221,.708*s,h-.008),.098,.041)
  E(c,(-1.173,.85*s,.975),(-.968,.704*s,h-.048),.053,.048)
  E('shadow',(.982,.833*s,.996),(1.26,.801*s,.965),.062,.078)
  E('chrome',(-.986,.906*s,.27),(.963,.906*s,.27),.029,.018)
  for x in (-.998,-.151,.974):
   E('trim',(x,.916*s,.321),(x,.91*s,.976),.007)
  for x in (-.858,.013):B('chrome',x,.916*s,.891,.172,.027,.034)
  E('trim',(.821,.839*s,1.025),(.807,.988*s,1.086),.043)
  light(c,.792,.963*s,1.099,.113,.123,.06)
  B('screen',.721,.979*s,1.105,.025,.168,.073)
  # Tapered headlamp housings follow the fender.
  for x0,y0,x1,y1,z in [(2.323,.419,2.304,.654,.711),(2.304,.654,2.216,.797,.729),(2.216,.797,2.056,.856,.766)]:
   E('chrome',(x0,y0*s,z-.024),(x1,y1*s,z+.009),.041,.123)
   E('cabLens',(x0+.014,(y0+.013)*s,z-.024),(x1+.014,(y1+.013)*s,z+.009),.026,.033)
  light('cabLens',2.324,.532*s,.683,.026,.054,.039)
  E('hot',(-2.344,s*.431,.701),(-2.331,s*.698,.712),.059,.097)
  E('red',(-2.331,s*.698,.712),(-2.162,s*.871,.748),.046,.131)
  E('hot',(-2.341,s*.698,.753),(-2.177,s*.871,.779),.028,.035)
  B('shadow',2.286,.587*s,.405,.058,.308,.094)
  B('silver',2.321,.587*s,.415,.024,.237,.025)
  E('chrome',(-2.353,.575*s,.322),(-2.356,.753*s,.327),.037,.047)
  if taxi:
   sign('taxiLine',P(.397,s*.917,.646),.573,.194,r+(pi if s>0 else 0),0,'localID')
   sign('cabFuel',P(-.551,s*.918,.598),.664,.078,r+(pi if s>0 else 0),0,'localID')
  elif suv:
   E('silver',(-1.236,s*.538,h+.042),(.291,s*.538,h+.051),.044)
 B('ink',2.328,0,.607,.048,.875,.232)
 for i in range(5):B('trim',2.356,0,.523+i*.042,.018,.862-.037*abs(i-2),.011)
 B('blackglass',2.315,0,.385,.049,.738,.103)
 B('chrome',2.354,0,.733,.017,.867,.027)
 B('chrome',-2.345,0,.716,.026,.879,.029)
 for s in [-1,1]:
  B('trim',s*2.354,0,.503,.029,.458,.146)
  sign('reg'+str(id),P(2.371*s,0,.505),.444,.124,r+s*pi/2,0,'localID')
  for k in range(6):
   a=tau*k/6
   E('silver',(s*2.375,.042*cos(a),.664+.042*sin(a)),(s*2.375,.042*cos(a+tau/6),.664+.042*sin(a+tau/6)),.012)
 if taxi:
  B('rubber',-.173,0,h+.055,.432,.762,.044)
  for s in (-1,1):
   pts=[(-.173+x,s*y,h+z)for x,y,z in ((-.22,.374,.077),(.22,.374,.077),(.138,.322,.226),(-.138,.322,.226))]
   Q('white',*pts)
   x= -.173+s*.18
   Q('ivory',(-.173+s*.22,-.374,h+.077),(-.173+s*.22,.374,h+.077),(-.173+s*.138,.322,h+.226),(-.173+s*.138,-.322,h+.226))
   key='taxiTop' if s>0 else 'taxiBack'
   u,v,U,V=atlas[key]
   quad('localLit',P(-.173+s*.22,-s*.346,h+.091),P(-.173+s*.22,s*.346,h+.091),P(-.173+s*.148,s*.312,h+.217),P(-.173+s*.148,-s*.312,h+.217),[(u,v),(U,v),(U,V),(u,V)])
  B('white',-.173,0,h+.232,.278,.646,.018)
 for j in (-1,1):
  if axle:axle(j)
  x=-1.435 if j<0 else 1.419
  for s in (-1,1):
   def A(y):return P(x,s*y,.342)
   tube('wheel',A(.688),A(.904),.349,18)
   tube('wheel',A(.903),A(.933),.349,18,.319,caps=False)
   tube('rubber',A(.933),A(.937),.319,18,.236,caps=False)
   tube('silver',A(.936),A(.944),.239,16)
   tube('trim',A(.944),A(.948),.216,14)
   tube('alum',A(.948),A(.958),.068,9)
   for b in range(6):
    a=b*tau/6
    E('silver',(x,.951*s,.342),(x+.215*cos(a),.955*s,.342+.215*sin(a)),.044,.026)
 if axle:axle(0)

