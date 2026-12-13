"""Wind at the four runway ends in MSFS. Terrain following and animation by the simulator.
Three recorded windsocks. The fourth position is reconstructed on the outer verge.
"""
from pathlib import Path
from math import *
import json,xml.etree.ElementTree as ET
def pads():
 features=json.loads(Path('data/ctu.json').read_bytes())['features']
 names={8501503919:'20R',8501503920:'20L',8501503921:'02R'}
 items=[dict(end=names[i],xy=p[0],source='OpenStreetMap',node=i)for i,t,p in features if i in names and t['aeroway']=='windsock']
 assert len(items)==3
 items.append(dict(end='02L',xy=[-741.84,-732.73],source='inferred outer verge, approximate',node=None))
 return items
def write(root,coords):
 items=pads()
 for item in items:
  x,y=item['xy']
  # Keep this local. Only remove windsocks supplied by lower packages.
  corners=[coords((x+u,y+v)) for u in (-39,39)for v in (-44,44)]
  rect={k+lab:f'{f(float(q[t])for q in corners):.11f}'for k,t in [('latitude','lat'),('longitude','lon')] for lab,f in [('Minimum',min),('Maximum',max)]}
  ET.SubElement(root,'ExclusionRectangle',excludeWindsockObjects='TRUE',**rect)
 for item in items:
  obj=ET.SubElement(root,'SceneryObject',**coords(item['xy']),alt='0.00',heading='0.0',pitch='0.0',bank='0.0',imageComplexity='VERY_SPARSE',altitudeIsAgl='TRUE',snapToGround='TRUE',snapToNormal='FALSE')
  ET.SubElement(obj,'Windsock',poleHeight='5.500',sockLength='3.600',lighted='TRUE',containerTitle='Windsock')
 Path('data/windsocks.json').write_text(json.dumps(items,indent=1))
def verify(airport,raw):
 from shapely import LineString,Point
 from facility import coords
 xml=ET.parse(airport)
 objects=xml.findall('./SceneryObject')
 exclusions=xml.findall('./ExclusionRectangle')
 assert len(exclusions)==len(objects)==4
 assert all(set(k for k,v in rect.attrib.items() if v=='TRUE')=={'excludeWindsockObjects'}for rect in exclusions)
 net=json.loads(Path('data/airfield.json').read_bytes())
 paths=[LineString([net['points'][e[k]]['xy']for k in ['start','end']])for e in net['edges']]
 clearance={}
 for obj,item in zip(objects,pads()):
  att=coords(item['xy'])
  assert all(obj.get(k)==v for k,v in att.items())
  w=obj.find('Windsock')
  assert w.get('containerTitle')=='Windsock' and w.get('lighted')=='TRUE'
  p=Point(item['xy'])
  distance=min(p.distance(k)for k in paths)
  assert distance>60
  clearance[item['end']]=round(distance,2)
 return dict(native=len(objects),lit=len(objects),approximate=['02L'],min_path_distance_m=clearance,compiled_titles=raw.count(b'Windsock'))
def draw():
 # Blender preview only. A static pose is never exported to replace the native windsock.
 from core import asset,layer,beam,cyl,quad,pos
 asset('Field-Wind',-1)
 for item in pads():
  x,y=item['xy'];r=radians(112.49)
  layer('Wind direction • '+item['end'],-1)
  base=(x,y,.038)
  def P(*u):return pos(base,r,*u)
  cyl('stone',x,y,-.25,.524,.724,18)
  cyl('steel',x,y,.265,.481,.147)
  for j in range(6):cyl('orange' if j%2==1 else 'paint',x,y,.419+j*.837,.841,.079-.0064*j,12)
  cyl('steel',x,y,5.341,.956,.037,12)
  cyl('hot',x,y,6.263,.131,.079,8)
  for j in range(3):
   a=2*pi*j/3
   beam('steel',P(0,0,6.16),P(.51*cos(a),.51*sin(a),6.214),.032)
   cyl('lamp',*P(.51*cos(a),.51*sin(a),6.133),.074,.061)
   beam('steel',P(0,0,5.24+j*.16),P(.613,.42*cos(a),5.369+.42*sin(a)),.014)
  prev=None
  for j in range(36):
   t=j/35;dia=.433-.266*t
   ring=[]
   for k in range(24):
    a=tau*k/24
    b=dia*(1+.021*sin(a*6+t*5)+.038*sin(t*38)*t)
    ring.append(P(.613+t*3.627,b*cos(a)+t*t*.041*sin(t*8),5.389+b*sin(a)-.758*t*t+.055*sin(17*t)))
   if prev:
    for a in range(24):quad('orange' if (j-1)//7%2==0 else 'paint',prev[a-1],prev[a],ring[a],ring[a-1])
   else:
    for a in range(24):beam('steel',ring[a-1],ring[a],.031)
   prev=ring
if __name__=='__main__':
 from facility import coords
 x=ET.Element('FSData',version='9.0');write(x,coords)
 p=Path('work/wd-test.xml');ET.ElementTree(x).write(p)
 print(verify(p,b''))
 draw()
 from core import dump
 dump('work/wind-preview.pkl')
