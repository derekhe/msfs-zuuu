"""Contiguous airport platform in local metres. No generic building or traffic excludes here."""
from pathlib import Path
from xml.etree import ElementTree as ET
import json
from shapely import Polygon,Point,LineString,box,unary_union
from shapely.geometry.polygon import orient
from exclusions import guid

NAME='CTU_FieldGrade'
HEIGHT=512.4
MARKERS={
 # MSFS 1.9.36.0 in-sim A/B test. 1 applies constant height, 0 left
 # the original apron slope in place. Do not infer this from GUID presence.
 'FlattenMode':('065E9D4D-6984-4D2A-91FD-3C33C4F53B22','UINT8','1'),
 'FlattenFalloff':('5548FDB5-2267-4328-8E6F-FD0A45ADEC8F','FLOAT32','165.000000'),
 'Layer':('9E2B4C3E-7D84-453F-9DCC-B6498FF46703','UINT32','40')}
def platform():
 net=json.loads(Path('data/airfield.json').read_bytes())
 # Both piers, landside curbs, maintenance and midfield ramps. Retain
 # the gap between the two staggered runway strips outside the airport.
 core=[box(-350,-350,505,1100),box(-310,960,385,1860),box(-380,1800,75,2560),
       box(-365,-1375,535,-300),box(130,-1950,1035,-515),box(1205,-1960,1520,-1100),
       box(-1150,430,-690,960),box(-735,-1120,-430,2660),box(560,-5780,1020,-2060)]
 nodes=[p['xy'] for p in net['points']]
 core.extend(LineString([nodes[e['start']],nodes[e['end']]]).buffer(59,quad_segs=2) for e in net['edges'])
 core.extend(Point(s['xy']).buffer(s['radius']+45,quad_segs=3) for s in net['stands'])
 shape=unary_union(core).buffer(96,quad_segs=3).buffer(-65,quad_segs=3).simplify(10)
 assert shape.geom_type=='Polygon',shape.geom_type
 p=orient(Polygon(shape.exterior),sign=1.)
 assert p.is_valid
 for pt in nodes:assert p.contains(Point(pt)),pt
 for s in net['stands']:assert p.contains(Point(s['xy']).buffer(s['radius'])),s['number']
 for b in net['bridges']:assert p.contains(Point(b['pivot']).buffer(22))
 return p,net
def emit(scene,ll):
 p,net=platform()
 node=ET.SubElement(scene,'Polygon',displayName=NAME,altitude=f'{HEIGHT:.6f}')
 ET.SubElement(node,'Attribute',name='UniqueGUID',guid='{359C73E8-06BE-4FB2-ABCB-EC942F7761D0}',type='GUID',value=guid(NAME))
 for n,(g,t,v) in MARKERS.items():ET.SubElement(node,'Attribute',name=n,guid='{'+g+'}',type=t,value=v)
 for x,y in list(p.exterior.coords)[:-1]:
  lon,lat=ll(x,y);ET.SubElement(node,'Vertex',lat=f'{lat:.12f}',lon=f'{lon:.12f}')
 report=dict(elevation_m=HEIGHT,falloff_m=165,area_km2=round(p.area/1e6,3),stands=len(net['stands']),pivots=len(net['bridges']),nodes=len(net['points']),outline=list(p.exterior.coords))
 Path('data/terrain-grade.json').write_text(json.dumps(report,indent=1))
def validate(scene,ex,ll,raw=None):
 n,=scene.findall(f"Polygon[@displayName='{NAME}']")
 assert float(n.get('altitude'))==HEIGHT
 for k,(g,t,v) in MARKERS.items():
  a=n.find(f"Attribute[@name='{k}']")
  assert (a.get('guid'),a.get('type'),a.get('value'))==('{'+g+'}',t,v)
  if raw and k.startswith('Flatten'):
   import uuid
   assert uuid.UUID(g).bytes_le in raw,k
 p=Polygon([(float(t.get('lon')),float(t.get('lat'))) for t in n.findall('Vertex')])
 assert p.is_valid and p.exterior.is_ccw
 for g,m in ex.items():
  if g.startswith(('T1-','T2-')):assert p.contains(Point(m['position'])),g
 net=json.loads(Path('data/airfield.json').read_bytes())
 for q in net['points']:assert p.contains(Point(ll(*q['xy'])))
 for q in net['bridges']:assert p.contains(Point(ll(*q['pivot'])))
 return {k:v for k,v in json.loads(Path('data/terrain-grade.json').read_bytes()).items() if k!='outline'}

