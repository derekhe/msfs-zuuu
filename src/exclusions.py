"""Autogen masks matching LFPG2024 in the MSFS 2024 SDK. Coordinates in local metres."""
from xml.etree import ElementTree as ET
from shapely.geometry import Polygon,Point,box, mapping
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
import json,uuid
def guid(name):return '{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/'+name)).upper()+'}'
flags={'ExcludeDetectedBuildings':'5C1A2387-1F07-47DF-A569-962CF6258E55',
 'ExcludeOSMBuildings':'F3C2635D-9F2F-458F-8663-90B3837BED09',
 'ExcludeMSBuildings':'F78A3074-8AD5-4B8B-92C4-C1C948BB7AA5',
 'ExcludeTIN':'18B58CBF-AE02-4A19-8AA9-3809E8E73400'}
# Standard UINT32 masks from the 2024 Polygon XML schema. Suppress trees in
# the model footprint. The planted rows are part of the custom mesh.
plant_flags={'VegetationScale':'6A043F59-E6F2-4117-A2E4-D510E7317C29',
             'VegetationDensity':'41EFF715-C392-4B31-A457-50A504353A90'}
def masks(features):
 footprints={i:Polygon(p).buffer(0) for i,t,p in features if i in [372544412,854222293,372544411,588616650,1352940138,1191239246,298745893,588616654]}
 boxes={
 'T1': [footprints[372544412],box(47,1253,155,1576),box(52,1085,90,1743),*[box(-154,y-19,68,y+19) for y in (1120,1414.5,1725)]],
 'T2': [footprints[854222293],box(143,117,298,631),box(124,-23,170,781),box(114.11,282.23,127.1,307.31),box(145,-22,388,25),*[box(-56,y-23,147,y+23) for y in (0,378,756)],*[Point(-46,y).buffer(30,quad_segs=5) for y in (0,378,756)]],
 'Transfer': [footprints[372544411],box(58,775,94,1097)],
 'TowerN':[footprints[588616650],Point(97.49,1030.02).buffer(12)],
 'TowerS':[footprints[1352940138],Point(224.5,89.7).buffer(14),box(193,68,226,87)],
 'Satellite':[footprints[1191239246]],
 'Cargo':[footprints[298745893],box(-129,-998,281,-872)],
 'MRO':[footprints[588616654],box(8,-1399,130,-1250)]}
 from pathlib import Path
 p=Path('data/campus.json')
 campus=json.loads(p.read_bytes()) if p.exists() else {}
 for name,buildings in campus.items():
  for i,b in enumerate(buildings):
   if b['kind'] in ('canopy','equipment','surface'):continue
   boxes.setdefault(name+'-'+str(i),[]).append(Polygon(b['footprint']))
 plaza=json.loads(Path('data/plaza.json').read_bytes())
 for t,points in plaza['parking']['aprons'].items():boxes[t+'-public-transport']=[Polygon(points)]
 for i,b in enumerate(plaza['buildings']):
  boxes['Metro-'+str(i)]=[Polygon(b['footprint'])]
 return {k:unary_union(v).buffer(5,quad_segs=3,join_style=2,mitre_limit=1.36).simplify(.28) for k,v in boxes.items()}
def apply_exclusions(scene,features,lonlat):
 src=masks(features)
 # Build disjoint footprints with no holes (SDK Polygon has one ring).
 full=unary_union(list(src.values())).simplify(.26)
 outlines=sorted(getattr(full,'geoms',[full]),key=lambda p:-p.area)
 items=[]
 for ix,poly in enumerate(outlines):
  poly=orient(Polygon(poly.exterior),sign=1.)
  nm='CTU_BuildingMask_'+str(ix+1)
  node=ET.SubElement(scene,'Polygon',displayName=nm,altitude='512.400000')
  ET.SubElement(node,'Attribute',name='UniqueGUID',guid='{359C73E8-06BE-4FB2-ABCB-EC942F7761D0}',type='GUID',value=guid(nm))
  for n,k in flags.items():ET.SubElement(node,'Attribute',name=n,guid='{'+k+'}',type='UINT8',value='1')
  for n,k in plant_flags.items():ET.SubElement(node,'Attribute',name=n,guid='{'+k+'}',type='UINT32',value='0')
  coords=[lonlat(x,y) for x,y in list(poly.exterior.coords)[:-1]]
  for lon,lat in coords:ET.SubElement(node,'Vertex',lat=f'{lat:.12f}',lon=f'{lon:.12f}')
  assert Polygon(coords).is_valid
  items.append(dict(type='Feature',properties={'name':nm,'area_m2':round(poly.area)},geometry=mapping(Polygon(coords))))
 # Rectangles remove legacy generic buildings, library objects and MSFS 2024 SimPropContainers.
 # Restrict them to cores so pier-side operational SimObjects and apron equipment remain intact.
 for poly in outlines:
  core=poly.buffer(-3)
  if core.is_empty:continue
  x,y,X,Y=map(round,core.bounds)
  for a in range(x,X,30):
   for b in range(y,Y,30):
    cut=core.intersection(box(a,b,a+30.25,b+30.25))
    if cut.area<6:continue
    coords=[lonlat(u,v) for u,v in cut.convex_hull.exterior.coords]
    lon,lat=zip(*coords)
    ET.SubElement(scene,'ExclusionRectangle',latitudeMinimum=f'{min(lat):.12f}',latitudeMaximum=f'{max(lat):.12f}',longitudeMinimum=f'{min(lon):.12f}',longitudeMaximum=f'{max(lon):.12f}',excludeGenericBuildingObjects='TRUE',excludeLibraryObjects='TRUE',excludeSimPropContainer='TRUE')
 json.dump(dict(type='FeatureCollection',features=items),open('data/building-masks.geojson','w'))
 return full

