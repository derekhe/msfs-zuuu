"""Native MSFS 2024 airport records for personal flight simulation.
Leave navigation aids and all procedures in the active database.
Charts are independent references only. No chart file is required to build the project.
"""
from pathlib import Path
from math import *
from collections import Counter,defaultdict
import json,sys
import xml.etree.ElementTree as ET
from pyproj import Transformer
from shapely import Polygon,Point,LineString,unary_union,prepare
from airfield import buildings,features,meta
from standdata import shift,direction
from airportsigns import sign_plan
import os
os.chdir(Path(__file__).resolve().parents[1])
def xml(path,node):
 path.parent.mkdir(parents=True,exist_ok=True);ET.indent(node);ET.ElementTree(node).write(path,encoding='utf-8',xml_declaration=True)
ROOT=Path('MSFS/PackageSources/Airports')
angle=meta['angle'];c=cos(radians(angle));s=sin(radians(angle))
tr=Transformer.from_crs('+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m','EPSG:4326',always_xy=True)
def coords(xy):
 x,y=xy;lon,lat=tr.transform(x*c+y*s,y*c-x*s)
 return dict(lat=f'{lat:.12f}',lon=f'{lon:.12f}')
def heading(v):return f'{(angle+v)%360:.6f}'
def boolean(b):return 'TRUE' if b else 'FALSE'
def obj(n,p,h,title):
 sc=ET.SubElement(n,'SceneryObject',**coords(p),alt='0.000',pitch='0.0',bank='0.0',heading=heading(h),imageComplexity='VERY_SPARSE',altitudeIsAgl='TRUE',snapToGround='TRUE',snapToNormal='FALSE')
 ET.SubElement(sc,'SimObject',containerTitle=title,scale='1.000000')
def park_name(stand):return 'GATE' if stand['jetway'] else stand.get('bus','PARKING')
from ramp import GUID,layout,pavement
ASPHALT=GUID['runway'];CONCRETE=GUID['slabs']
# Voice channels for the simulation only. Data-link ATIS is not a voice station.
RADIO=[
 ('ATIS','SHUANGLIU ARRIVAL',126.45),('ATIS','SHUANGLIU DEPARTURE',128.60),
 ('CLEARANCE','SHUANGLIU',121.60),
 ('GROUND','SHUANGLIU WEST',121.85),('GROUND','SHUANGLIU EAST',121.75),
 ('GROUND','SHUANGLIU APRON ONE',121.9),('GROUND','SHUANGLIU APRON TWO',121.8),('GROUND','SHUANGLIU APRON THREE',121.65),
 ('TOWER','SHUANGLIU WEST',123.0),('TOWER','SHUANGLIU EAST',130.35),
 *[('APPROACH','CHENGDU',v) for v in [119.25,119.425,123.825,124.85,125.25,126.35,127.70]]]
def airport_header(root,use_radio,replace_aprons=False,replace_paint=False):
 a=ET.SubElement(root,'Airport',country='China',state='Sichuan',city='Chengdu',name='Chengdu Shuangliu Intl',ident='ZUUU',**coords((-618.07,771.265)),alt='512.400000',magvar='2.20',trafficScalar='1.000000',airportTestRadius='8400.000',applyFlatten='FALSE',isOnTIN='FALSE',tinColorCorrection='TRUE',starAirport='TRUE')
 ET.SubElement(a,'ApronControl',airlineCodes='ASB1')
 ET.SubElement(a,'Services')
 need={'Taxiways','Jetways','TaxiwaySigns','Runways','Starts'}
 if use_radio:need.add('Frequencies')
 if replace_aprons:need.update(('Aprons','ApronLights'))
 if replace_paint:need.add('PaintedElements')
 tags='Approaches ApronLights Aprons Frequencies Helipads Runways Starts Taxiways VectorPlacement BoundaryFences Jetways ControlTowers Departures Arrivals PaintedElements LightSupports TaxiwaySigns ILSs TerminalWaypoints TerminalNDBs'
 ET.SubElement(a,'DeleteAirport',**{'deleteAll'+t:boolean(t in need) for t in tags.split()})
 if use_radio:
  for typ,name,f in RADIO:ET.SubElement(a,'Com',frequency=f'{f:.6f}',type=typ,name=name)
 return a
def airport_nodes(a,net):
 stands={b['index']:b for b in net['stands']}
 for i,pt in enumerate(net['points']):
  k=pt['type']
  if k=='PARKING':
   b=stands[i]
   n=ET.SubElement(a,'TaxiwayParking',index=str(i),type=b['category'],**coords(pt['xy']),heading=heading(b['heading']),radius=f"{b['radius']:.3f}",name=park_name(b),number=str(b['number']),suffix='NONE',numberMarking='TRUE',has3DMesh='FALSE',drawDirt='TRUE',numberBiasX='0.000',numberBiasZ='0.000',numberHeading='0.000')
   n.set('apronControlIndex','0')
   if b['jetway']:n.set('passengerAccessType','JETWAY')
   elif b.get('bus'):n.set('passengerAccessType','BUS')
   # Network connections, not legacy LEFT/RIGHT parking flags, drive pushback.
  elif k=='SERVICE':
   desc=pt['stand']
   ET.SubElement(a,'TaxiwayServiceStand',index=str(i),**coords(pt['xy']),heading=heading(desc['heading']),radius=f"{desc['radius']:.3f}",**desc['xml'])
  else:ET.SubElement(a,'TaxiwayPoint',index=str(i),type=k,orientation='FORWARD',**coords(pt['xy']))
def airport_paths(a,net):
 pts=net['points'];keys={''}
 for e in net['edges']:
  if e['type']!='RUNWAY':keys.add(e['name'])
 names={key:str(i) for i,key in enumerate(sorted(keys))}
 for k,v in names.items():ET.SubElement(a,'TaxiName',index=v,name=k)
 # Airfield packing orders both links through each runway hold point towards the runway.
 for e in net['edges']:
  i,j=e['start'],e['end'];r=e['name'];t=e['type'];u=pts[i]['xy'];v=pts[j]['xy']
  main=t=='TAXI'
  paint=t in ('TAXI','PARKING','PATH')
  # Paving is provided by contiguous MSFS apron polygons. Keep taxi edges off the runway.
  mid=Point([(u[k]+v[k])*.5 for k in (0,1)])
  near_runway=(abs(mid.x+618.07)<42 and -1100<mid.y<2642 or abs(mid.x-905.35)<49 and -5802<mid.y<-1939)
  mat=ASPHALT if t=='RUNWAY' and r.startswith('02L') else CONCRETE
  info=dict(type=t,surface=mat,centerLine=boolean(paint),start=str(i),end=str(j),width=f"{e['width']:.4f}",weightLimit='0')
  if t=='RUNWAY':
   info.update(number='02',designator='LEFT' if r.startswith('02L') else 'RIGHT')
  else:info['name']=names[r]
  if main:
   info.update(centerLineLighted='TRUE')
   if not near_runway and r:info.update(leftEdgeLighted='TRUE',rightEdgeLighted='TRUE')
   if pts[i]['type']=='HOLD_SHORT' or pts[j]['type']=='HOLD_SHORT':info['enhanced']='TRUE'
  info.update(drawSurface='FALSE',drawDetail='FALSE',groundMerging='TRUE',excludeVegetationAround=boolean(t not in ('VEHICLE','SERVICESTAND')),excludeVegetationInside=boolean(t not in ('VEHICLE','SERVICESTAND')))
  ET.SubElement(a,'TaxiwayPath',**info)
 return len(names)
def generate(net=None,rootdir=ROOT,voice=True,bridge_title='CTU_ZUUU_Jetway'):
 if net is None:net=json.loads(Path('data/airfield.json').read_bytes())
 root=ET.Element('FSData',version='9.0')
 plan=layout(net)
 signs=sign_plan(net,buildings)
 from motorpool import apply
 net,plan,bus=apply(net,plan,signs)
 a=airport_header(root,voice,True,True)
 from runways import add_runways
 from airfield import runways
 add_runways(a,runways,coords,heading,(ASPHALT,CONCRETE))
 airport_nodes(a,net)
 names=airport_paths(a,net)
 pavement(a,plan,coords,heading)
 for e in signs:
  ET.SubElement(a,'TaxiwaySign',**coords(e['xy']),heading=heading(e['heading']),label=e['label'],justification=e['side'],size=e['size'])
 for b in net['bridges']:
  jet=ET.SubElement(a,'Jetway',gateName='GATE',parkingNumber=str(b['id']),suffix='NONE')
  obj(jet,b['pivot'],b['objectHeading'],bridge_title)
 from guide_display import make,title,WASM
 from guide_plan import current
 from guide_points import calc
 import shutil,hashlib
 physical=current()
 assert set(physical)=={b['id'] for b in net['bridges']}
 source=Path('work/guidance')/WASM
 replay=json.loads(Path('data/guidance-replay.json').read_bytes())
 assert json.loads((source.parent/'gates.json').read_bytes())==calc(net)
 assert hashlib.sha256(source.read_bytes()).hexdigest()==replay['binary_sha256']
 make(rootdir.parent,physical)
 for n,t in physical.items():
  g=ET.SubElement(a,'VDGS',gateName='GATE',parkingNumber=str(n),suffix='NONE')
  obj(g,t['xy'],(t['heading']+180)%360,title(n))
 out=rootdir/'Wasm'
 out.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(source,out/WASM)
 ET.SubElement(a,'WasmModule',name='scenery\\ctu_zuuu\\wasm\\'+WASM)
 from travellers import write
 write(rootdir,net,coords,bus)
 from weather_field import write as windsocks
 windsocks(root,coords)
 xml(rootdir/'airport.xml',root)
 counts=Counter(t.tag for t in a)
 Path('data/signs.json').write_text(json.dumps(signs,indent=1))
 Path('data/facility.json').write_text(json.dumps(dict(ident='ZUUU',counts=counts,radio=RADIO if voice else 'inherited',bridge=bridge_title,taxiway_names=names,signs=Counter(k['kind']for k in signs),preserved=[n[9:] for n,v in a.find('DeleteAirport').items() if v=='FALSE']),indent=1))
 print('Native records:',dict(counts))
 return a
if __name__=='__main__':generate(voice='--inherit-radio' not in sys.argv)
