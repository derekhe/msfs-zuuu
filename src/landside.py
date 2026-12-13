from core import *
from flow import ENTRY
from terminal import letters
def car(o,r,detail=False,T=None):
 m=T or rng.choice(['taxi','car','car','silver','screen','dark','white','indigo','lacquer'])
 def B(mat,x,y,z,w,d,h):box(mat,pos(o,r,x,y,z),w,d,h,r)
 B(m,0,0,.62,4.56,1.81,.75)
 B('blackglass',-.14,0,1.18,2.96,1.69,.58)
 B(m,-.26,0,1.51,2.39,1.66,.1)
 for s in [-1,1]:
  if detail:
   for j in [-1,1]:
    b=pos(o,r,1.44*j,s*.85,.36);tube('rubber',pos(b,r,0,-.139),pos(b,r,0,.139),.354,10)
    tube('alum',pos(b,r,0,s*.144),pos(b,r,0,s*.16),.208,10)
   B('light',2.297,s*.64,.74,.058,.46,.164)
   B('hot',-2.297,s*.66,.74,.058,.38,.164)
   B('trim',0,s*.85,1.23,.121,.041,.55)
   B(m,1.04,s*.946,1.17,.27,.23,.11)
  else:B('rubber',0,s*.79,.32,3.4,.14,.43)
  for j in [-1,1]:beam(m,pos(o,r,-.14+j*1.56,s*.796,.9),pos(o,r,-.26+j*1.12,s*.8,1.49),.116)
 B('blue',2.313,0,.45,.06,.45,.13)
 if m=='taxi':B('led',-.12,0,1.67,.34,.76,.19)
def bus(o,r):
 def B(m,x,y,z,w,d,h):box(m,pos(o,r,x,y,z),w,d,h,r)
 B('white',0,0,1.69,12.8,2.79,2.86);B('glaze',0,0,2.05,12.84,2.83,1.57)
 B('aqua',0,0,.83,12.86,2.84,.68);B('alum',0,0,3.2,7.6,2.23,.38)
 for s in [-1,1]:
  for j in range(9):B('frame',-6+j*1.5,s*1.425,2,.082,.052,1.59)
  for j in [-1,1]:
   b=pos(o,r,3.9*j,s*1.37,.53)
   tube('rubber',pos(b,r,0,-.19),pos(b,r,0,.19),.545,10)
   tube('grey',pos(b,r,0,-.21),pos(b,r,0,.21),.29,10)
  panel('bus',pos(o,r,0,s*1.47,.79),3.1,.77,r if s<0 else r+pi)
 B('blackglass',6.445,0,2.12,.05,2.69,1.87)
 for s in [-1,1]:B('cool',6.46,s*1.16,.76,.12,.38,.24)
def tree(o,s=1,l=-1):
 from camphor import tree as crown
 crown(o,s,l)
def curb(T):
 x,y0,y1,w,z=(245,117,631,47,8.4) if T==2 else (131,1219,1622,21,6.3)
 asset('T%d-Road'%T)
 layer('Departures viaduct',2)
 def lane(m,X,d,h,H,l=1):
  box(m,(X,(y0+y1)*.5,h),d,y1-y0,H,l=l)
 lane('slab',x+w/2,w,z-.68,1.28,2)
 lane('asphalt',x+w/2,w,z-.018,.06,2)
 lane('slab',x+4.12,8.22,z+.083,.16)
 lane('white',x+w-.34,.58,z+.34,.81)
 lane('steel',x+w-.34,.26,z+.94,.15)
 from pickup import structure
 for yy0 in range(y0+7,y1,19):
  y=structure(T,yy0)
  for i in [x+6,x+w-3]:
   cyl('slab',i,y,-1,z+.05,.73,10,l=1)
   cyl('slab',i,y,z-2.4,1.21,.78,10,1.61,l=1)
   box('steel',(i,y,z-1.02),4.3,3.45,.53,l=0)
  if y<y1-2:
   box('white',(x+w-.38,y,z+.73),.161,.23,.49,l=0)
  for j in [0,1,2,3,4,5]:
   b=y+j*3.14
   if b>y1:break
   if min(abs(b-yy) for _,yy in ENTRY[T])<2.38:continue
   import core
   previous=(core.part,core.cutoff)
   layer('Round curb bollards',0)
   for mat,base,ht,r in [('trim',.12,.065,.15),('chrome',.177,.612,.138),('red',.789,.133,.139),('chrome',.922,.09,.138)]:
    cyl(mat,x+7.42,b,z+base,ht,r,48,caps=False)
   cyl('brushed',x+7.42,b,z+1.012,.012,.138,48,.126)
   layer(*previous)
 for j in range(9,w-1,4):dashes('paint',(x+j,y0,z+.031),(x+j,y1,z+.031),.169,3,4,0)
 if T==2:
  lane('slab',x+20.6,2.78,z+.098,.193)
  lane('paint',x+22.26,.19,z+.03,.022)
  for y in range(y0+5,y1-8,16):
   cyl('steel',x+20.44,y,z,7.76,.102,8,l=0)
   for j in [-1,1]:
    beam('alum',(x+20.4,y,z+7.32),(x+20.4+j*1.76,y,z+8.04),.18,l=0)
    box('lamp',(x+20.4+1.76*j,y,z+7.95),.81,.29,.14,l=0)
   ell('slab',(x+20.44,y+3,z+.57),.51,.51,.56,8,5,l=0)
 for y in range(y0+17,y1-16,64):
  for j in range(11,w-1,4):
   if T==2 and j==19:continue
   beam('paint',(x+j,y,z+.04),(x+j,y+4,z+.04),.25,.019,0)
   for s in [-1,1]:strip('paint',(x+j,y,z+.04),(x+j+s*.76,y+1.7,z+.04),.3,0)
  if T==2:
   for j in range(9,21):strip('paint',(x+j,y+10,z+.039),(x+j,y+13.6,z+.039),.43,0)
   letters('快', (x+27,y+17,z+.038),2.5,3.4,'paint',pi,0,True,'simhei')
   letters('速', (x+27,y+21,z+.038),2.5,3.4,'paint',pi,0,True,'simhei')
  panel('T'+str(T),(x+5.5,y+2,z+3),1.81,2.43,0,l=0,two=True)
  cyl('steel',x+5.5,y+2,z,2,.084,l=0)
 from drive_geo import deck
 deck(T)
 # Keep subsequent procedural decoration deterministic with respect to the old Blender-only extras.
 for j in range(15,w-1,4):
  if T==2 and j==19:continue
  for y in range(y0+12,y1-11,36):
   if rng.random()<.24:continue
   rng.uniform(-3,3)
   if j<=22 or rng.random()>=.13:rng.choice(['car','silver','dark','indigo','car'])

def city():
 curb(2);curb(1)
 asset('City-Lots',-1)
 layer('Landside carriageways')
 flat('slab',rect(124,43,593,821),-.007)
 flat('slab',rect(128,1192,318,1650),-.007)
 flat('slab',rect(86,782,231,1180),-.009)
 for i,t,p in features:
  if 'highway' not in t or len(p)<2 or t['highway'] in ['footway','construction','cycleway','path']:continue
  if t.get('bridge') and i in [37389888,422103182,853600010,853600011,853600012,853600013,762409876]:continue
  if max(x for x,y in p)<72 and max(y for x,y in p)<1780 and min(y for x,y in p)>-49:continue
  w={'motorway':14,'secondary':11,'primary':13,'tertiary':9,'residential':6}.get(t['highway'],5.6)
  for a,b in zip(p,p[1:]):
   strip('asphalt',(*a,.006),(*b,.006),w)
   if w>=9:dashes('paint',(*a,.013),(*b,.013),.15,3,5)
 # Public parking, landscape strips and passenger routes come from parking.py.
 for x,y0,y1 in [(309,800,1077),(177,853,1151),(433,924,1380)]:
  for y in range(y0,y1,10):
   if x==433 and 1015<y<1164:continue
   tree((x+rng.uniform(-1,1),y,.035),rng.uniform(.85,1.52))
 for i in range(72):
  tree((rng.uniform(267,319),rng.uniform(980,1138),0),rng.uniform(.69,1.6))
 # The actual metro forecourts are separate exportable T1-Plaza and T2-Plaza assets.
 buildings()
def buildings():
 from precinct import out
 reserved={a['source_id'] for group in out.values() for a in group}
 from plazas import footprints
 custom=unary_union([Polygon(k['footprint']) for k in footprints])
 # Mirror the MSFS autogen masks in the Blender-only city preview.
 decks=json.loads(Path('data/plaza.json').read_bytes())['parking']['aprons']
 transit=unary_union([Polygon(x)for x in decks.values()])
 asset('City-Blocks',-1)
 layer('Hotels and industrial buildings')
 for i,t,p in features:
  if i in reserved or i in {1447979970,1447979971,1447979972,1447979973}:continue
  if not t.get('building') or len(p)<4 or t.get('aeroway') in ['terminal','tower'] or i in [1352940138,778928848]:continue
  poly=Polygon(p).buffer(0).simplify(.78)
  x,y,X,Y=poly.bounds
  if not poly.is_valid or poly.area<70 or poly.geom_type!='Polygon':continue
  if not custom.is_empty and poly.intersection(custom).area>poly.area*.05:continue
  if (x<275 and y>0 and Y<780) or (x<166 and 780<y<1790):continue
  h=float(t['height']) if t.get('height','').isdigit() else 3.38*int(t['building:levels']) if t.get('building:levels','').isdigit() else rng.choice([6,9,12,15,18,20,24,27])
  h=min(h,38)
  if i in (298745893,588616654,1463866524,1463866520):continue
  if y<-40 or y>1750:h=min(17,h)
  side=rng.choice(['white','sand','slab','ivory']);roof=rng.choice(['shingle','clad','grey','silver'])
  if transit.intersection(poly).area>.02*poly.area:continue
  extrude(side,poly,-.74,h+.74,roof)
  if h>=9 and poly.area>250:
   for z in np.arange(4.44,h-1,3.51):
    for a,b in zip(poly.exterior.coords,list(poly.exterior.coords)[1:]):
     if dist(a,b)>5:beam('blackglass',(*a,z),(*b,z),.57,1.67)
   if poly.area>540:box('alum',(*poly.representative_point().coords[0],h+1),5.1,8.7,2)
 if 'Cargo' in out:return
 asset('Cargo',2)
 for x,y,w,d,h,key in [(76,-935,407,123,15,'Cargo terminal'),(69,-1324,120,145,24,'Maintenance')]:
  layer(key,2)
  box('clad',(x,y,h*.46),w,d,h*1.08)
  box('roof',(x,y,h),w+3,d+3,.73)
  box('blue',(x,y,h-2.1),w+1,d+1,1.65,0,l=1)
  for j in range(round(w/17)):
   a=x-w*.5+8.48+j*17
   box('trim',(a,y+d*.5,h*.39),14,.55,h*.74,l=1)
   box('blackglass',(a,y+d*.5+.3,h*.55),13,.16,1.27,l=0)
   box('alum',(a,y+d*.5+1.1,h*.77),16,3.6,.41,l=0)
   box('sky',(a,y,h+.44),3.82,d*.81,.25,l=0)
  panel('welcome',(x,y+d*.5+1.14,h-1.07),23,3.1,pi,l=1)

