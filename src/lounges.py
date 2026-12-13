"""Plan back-to-back banks and charging bars between boarding queues.
Counts, not seat coordinates, follow the Feb 2025 T1 report in Sichuan Daily.
"""
from core import *
from gateplan import mouth,STANDS
from shapely.ops import unary_union
from shapely.geometry import box as rect
from functools import lru_cache

def intervals(name,s):
 t=name.startswith('T1');east=name.endswith('East')
 y={'T1-A':1725,'T1-B':1414.5,'T1-C':1120,'T2-D':756,'T2-E':378,'T2-F':0,'T2-F-East':1.5}[name]
 end=43 if t else 119
 if name=='T1-B':lo,hi=-133.2,8.7
 elif east:lo,hi=172,369
 else:lo,hi=(-139 if t else -49.5),end
 blocked=[]
 def avoid(a,b):blocked.append(rect(a,-2,b,2))
 for n in STANDS:
  x,v,r=mouth(n)
  if abs(v-y)<32 and .02<(v-y)*s and abs(cos(r))<.01:avoid(x-4.24,x+4.24)
 if name=='T1-B':
  for x in [-60.8,-10.1]:avoid(x-7.13,x+7.13)
  for x in (-90,-47,-2):avoid(x-1.94,x+1.94)
 elif not east:
  if s==1:
   a=16 if t else 81;avoid(a-4.91,a+(17.54 if t else 21.9))
  start=-152 if t else -65.8
  shop=start+34+(54 if s==1 else 108)+5
  from gateplan import available
  if name=='T1-C' and s<0:
   avoid(-29.661,-16.763);avoid(-.417,48.25)
  elif name=='T1-A':
   if s>0:
    avoid(-131.92,-84.283);avoid(-24.227,-3.58)
   else:avoid(-112.96,-86.773)
  elif available(shop,y+s*((17.5 if t else 21)-4.58),6,3.66):avoid(shop-6.6,shop+6.6)
  if name=='T1-C' and s>0:avoid(-17.916,-6.097)
  if name=='T2-D' and s>0:avoid(60,93.5)
 p=rect(lo,-1,hi,1).difference(unary_union(blocked))
 return sorted((q.bounds[0],q.bounds[2]) for q in getattr(p,'geoms',[p]) if q.area>7.25)

def stations(name,pitch):
 slots=[]
 if name in ('T1-C','T1-B','T1-A'):
  # Preserve the published seat and worktable totals. Add rows first in the widest gaps.
  spans=[(a,b,s)for s in (-1,1)for a,b in intervals(name,s)]
  counts=[1]*len(spans)
  while sum(counts)<{'T1-A':64,'T1-C':63,'T1-B':25}[name]:
   i=max(range(len(counts)),key=lambda j:(spans[j][1]-spans[j][0])/(counts[j]+1))
   counts[i]+=1
  for (a,b,s),n in zip(spans,counts):
   assert (b-a)/n>2.675,(a,b,n)
   for j in range(n):slots.append((a+(j+.5)*(b-a)/n,s,min(j,n-1-j)))
  return slots
 for s in (-1,1):
  for a,b in intervals(name,s):
   n=max(1,int((b-a)/pitch))
   for j in range(n):
    slots.append((a+(j+.5)*(b-a)/n,s,min(j,n-1-j)))
 return slots
if __name__=='__main__':
 for n in ['T1-A','T1-B','T1-C','T2-D','T2-E','T2-F','T2-F-East']:
  print(n,len(stations(n,3.85)),len(stations(n,4.54)),len(stations(n,5.17)))


def shellbank(x,y,z,n,m,plugs):
 # One moulded shell per position. A common aluminium chase carries the power outlets.
 pitch=.68;h=pitch*n/2
 def B(col,xx,yy,d,a,b,c,l=0):box(col,(x+xx,y+yy,z+d),a,b,c,l=l)
 B('frame',0,0,.307,1.02,pitch*n,.117)
 for k in (-1,1):
  B('steel',0,k*(h-.56),.105,1.21,.092,.106)
  for j in (-1,1):beam('chrome',(x+j*.47,y+k*(h-.56),z+.055),(x+j*.27,y+k*(h-.56),z+.32),.071,.088,0)
 for s in (-1,1):
  # Clean profile with a curled lip, a sloped cushion and a silver top strip.
  for i in range(n):
   d=pitch*(i+.5)-h
   def P(a,b,c):return (x+a*s,y+d+b,z+c)
   profile=[(.783,.389),(.734,.465),(.234,.417),(.159,.476),(.044,.979),(.071,1.02),(.125,1.024)]
   for j,((a,c),(b,D)) in enumerate(zip(profile,profile[1:])):
    quad('brushed' if j>=5 else m,P(a,-.313,c),P(a,.313,c),P(b,.313,D),P(b,-.313,D),l=0)
   for e in [-.313,.313]:
    quad('frame',P(.049,e,.973),P(.16,e,.418),P(.245,e,.437),P(.112,e,.971),l=0)
   if ((i+1)*plugs//n-i*plugs//n):
    B('shadow',s*.692,d,.351,.121,.249,.095)
    B('mint',s*.762,d,.359,.036,.108,.029)
   if i%2==0 or i==n-1:
    j=d+(.332 if i!=n-1 else -.332)
    B('steel',s*.327,j,.523,.049,.049,.29)
    B('rubber',s*.417,j,.682,.411,.054,.049)
  if n>=8:B('chrome',s*.233,0,.258,.099,.093,.272)
def workbar(x,y,z):
 def B(m,a,b,d,w,l,h,k=0):box(m,(x+a,y+b,z+d),w,l,h,l=k)
 B('pew',0,0,1.124,.953,3.49,.098)
 B('wood',0,0,1.077,.949,3.47,.029)
 for j in [-1,1]:
  B('brushed',0,1.48*j,.56,.815,.094,1.05)
  B('ink',0,.789*j,1.185,.206,.537,.044)
  for i in [-1,1]:
   B('mint',.059*i,.789*j,1.21,.027,.101,.011)
   p=(x+i*.931,y+j*.789,z)
   cyl('chrome',*p,.78,.042,6,l=0,caps=False);cyl('frame',*p,.058,.23,8,l=0)
   cyl('leather',*add(p,(0,0,.764)),.087,.252,10,l=0)
   B('steel',i*.822,j*.789,.293,.31,.262,.037)
def banks(name,cy,z,T):
 stats=loads()
 slots=stations(name,3.85 if T==1 else 4.71)
 nt,extra,plugs={'T1-A':(18,1,189),'T1-B':(8,9,72),'T1-C':(17,20,157)}.get(name,(len(slots)//5,0,0))
 tables={int((i+.5)*len(slots)/nt) for i in range(nt)}
 nr=len(slots)-nt
 layer('Window worktables and charging seats',0)
 seats=0;k=0
 for i,(x,s,bay) in enumerate(slots):
  if i in tables:
   workbar(x,cy+(13.91 if T==1 else 17.11)*s,z+.026)
  else:
   n=((11 if name=='T1-A' else 9)+int((k+1)*extra//nr-k*extra//nr)) if T==1 else (11 if bay%2 else 10)
   ports=(k+1)*plugs//nr-k*plugs//nr
   shellbank(x,cy+(11.62 if T==1 else 13.41)*s,z+.026,n,('burgundy' if name=='T1-C' and s<0 and -32<x<0 else 'pew' if T==1 else 'leather'),ports)
   k+=1;seats+=2*n
 if name=='T1-B':
  seats+=sum(6 for i in range(6) if available_end(cy-10+i*4.14))
 stats[name]=dict(chairs=seats,charging_positions=2*plugs,worktables=nt,stools=4*nt)
 Path('data/seating.json').write_text(json.dumps(stats,indent=1))
def available_end(y):
 from gateplan import available
 return available(-147.75,y,3.46,1.44)
def loads():
 return json.loads(Path('data/seating.json').read_bytes()) if Path('data/seating.json').exists() else {}


def drink_counter(x,y,h):
 # View 9 in the T1 commercial series. Low, open circular bar either side of a working aisle.
 from chengdu_dining import Unit
 from pier_food import espresso,grinders,cake_case
 from shopfit import till
 layer('121–123 • Cocktail and snack bar',0)
 q=Unit('mancun','蛮村小馆',(x+1.789,y,h+.056),pi*.5,8.47,3.579,3.242)
 P=q.P;B=q.B;r=q.r;V=1.789;X=2.441
 def cap(d):
  a=V+d
  return [P(.583,V+a,0)]+[P(X+a*sin(j*pi/22),V+a*cos(j*pi/22),0)for j in range(23)]+[P(-X-a*sin(j*pi/22),V-a*cos(j*pi/22),0)for j in range(23)]+[P(-.583,V+a,0)]
 def rim(m,d,e,z,h):
  out=cap(d);inside=cap(e)
  for j in range(len(out)-1):
   a,b,c,d=[add(p,(0,0,z)) for p in [out[j+1],out[j],inside[j],inside[j+1]]]
   A,B,C,D=[add(p,(0,0,h))for p in (a,b,c,d)]
   quad(m,a,b,B,A,l=0);quad(m,A,B,C,D,l=0)
   quad(m,d,D,C,c,l=0);quad(m,d,c,b,a,l=0)
   if j==0:quad(m,b,c,C,B,l=0)
   if j+2==len(out):quad(m,a,A,D,d,l=0)
 flat('porphyry',Polygon([a[:2] for a in cap(.215)]),q.o[2]+.002,l=0)
 rim('coffeem',-.079,-.711,.01,.141)
 rim('light',-.063,-.741,.151,.038)
 rim('eggshell',-.054,-.756,.189,.747)
 rim('brushed',-.037,-.762,.936,.043)
 rim('lamp',.018,-.034,.979,.037)
 rim('coffeem',.171,-.808,1.016,.081)
 rim('ivory',.159,-.797,1.097,.031)
 for j in (-1,1):
  y0=V+j*V
  B('brushed',0,y0-.306*j,.542,4.646,.479,.66)
  B('coffeem',0,y0-.035*j,.593,4.633,.049,.521)
  B('bronze',0,y0-.004*j,.35,4.481,.028,.034)
  # Six stools on the public side only. Staff opening and entrance on reverse left clear.
  if j<0:
   for i in range(6):
    a=(i-2.5)*.871
    p=P(a,-.638,.004)
    cyl('brushed',*p,.061,.217,11,l=0)
    cyl('ink',*add(p,(0,0,.049)),.717,.038,9,l=0)
    cyl('chrome',*add(p,(0,0,.254)),.031,.142,9,l=0)
    cyl('coffeem',*add(p,(0,0,.762)),.062,.262,15,l=0)
    cyl('sage',*add(p,(0,0,.815)),.062,.245,15,.222,0)
    for t in [-1,1]:B('brushed',a+t*.143,-.812,.864,.021,.038,.302)
    B('sage',a,-.843,1.026,.423,.077,.139)
 for i in [-1,1]:
  a=i*3.475
  B('coffeem',a,1.799,1.189,.773,1.581,.116)
  B('brushed',a,1.848,1.536,.713,1.309,.611)
  B('rubber',a,1.163,1.579,.664,.082,.326)
  B('chrome',a,1.169,1.739,.73,.187,.069)
  for k in range(5):
   u=a+(k-2)*.131
   cyl('ivory',*P(u,1.546,1.845),.117,.033,9,.056,0)
   cyl('oolong',*P(u,1.546,1.961),.005,.048,9,l=0)
 # Tall slim left-hand side panel, freestanding cold case and bar equipment.
 a=-2.876
 B('brushed',a,1.819,2.16,1.073,.356,2.057)
 for j in range(12):B('alum',a-.495+j*.091,1.623,2.117,.011,.041,1.929)
 B('light',a,1.606,3.093,1.037,.052,.031)
 for i,t in enumerate('蛮村小馆'):q.txt(t,a,1.558,2.787-i*.363,.349,.296,'coffeem','simhei',.029)
 B('brushed',0,2.047,2.918,4.359,.151,.884)
 for j in [-1,1]:
  B('chrome',j*2.054,2.049,2.137,.082,.082,1.282)
  B('chrome',j*2.054,2.737,1.368,.113,1.467,.478)
  q.sign('CoffeeA' if j<0 else 'CoffeeB',j*1.066,1.952,2.916,2.082,.776,0,'barled')
  for k in range(3):
   b=j*(.216+k*.181)
   cyl('milktea',*P(b,.647,1.134),.164,.043,9,.063,0)
   cyl('ivory',*P(b,.647,1.296),.031,.069,9,l=0)
  for k in range(7):
   u=(k-3)*.146+j*1.411
   cyl(('wine','roast','forest','honey')[k%4],*P(u,2.951,1.13),.263,.053,9,l=0)
   cyl('eggshell',*P(u,2.951,1.237),.086,.055,9,l=0)
   cyl('bronze',*P(u,2.951,1.394),.098,.027,7,l=0)
 espresso(q,1.232,.366,1.128,'chrome')
 grinders(q,2.146,.386,1.13)
 till(P,B,-.415,.242,1.135,r)
 cake_case(q,-1.714,.341,1.128,5,2,'brushed')
 # Small circles of lounge seating and a fixed circular table outside the concession.
 for x0,y0,t0 in [(-147.16,1131.459,.26),(-136.062,1113.784,2.1),(-147.346,1129.041,1.951)]:
  o=(x0,y0,h+.038)
  cyl('coffeem',*o,.136,.959,24,l=0)
  cyl('sage',*add(o,(0,0,.129)),.298,1.083,26,1.103,0)
  cyl('sage',*add(o,(0,0,.407)),.057,1.079,26,1.041,0)
  for j in range(12):
   u=t0+j*.258;v=u+.258
   beam('sage',pos(o,u,.995,0,.624),pos(o,v,.995,0,.624),.191,.424,0)
  if y0<1120:continue
  cyl('brushed',x0+1.646,y0,h+.035,.658,.064,9,l=0)
  cyl('milktea',x0+1.646,y0,h+.688,.073,.467,18,l=0)
