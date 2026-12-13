"""Check native scenery data, compiled package, Blender routes and exported collision triangles.
Run from the project root after the MSFS 2024 SDK build. No simulator files are changed.
"""
from pathlib import Path
import struct,uuid,json,hashlib,math,sys,zipfile
import xml.etree.ElementTree as ET
from pyproj import Transformer
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
from exclusions import flags,masks,plant_flags
from deckcheck import test as test_mesh,read,lib
pkg='ctu-scenery-zuuu-shuangliu'
source=Path('MSFS/PackageSources')
out=Path('MSFS/Packages')/pkg
scene=ET.parse(source/'scene/placements.xml').getroot()
data=read('data/ctu.json')
ex=read('data/export.json')
angle=math.radians(data['angle'])
tr=Transformer.from_crs('+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m','EPSG:4326',always_xy=True)
def ll(x,y):
 c,s=math.cos(angle),math.sin(angle)
 return tr.transform(x*c+y*s,y*c-x*s)
def rectangles():
 for a in scene.findall('ExclusionRectangle'):
  assert {k for k,v in a.items() if v=='TRUE'}=={'excludeLibraryObjects','excludeGenericBuildingObjects','excludeSimPropContainer'}
  yield box(*[float(a.get(k)) for k in ('longitudeMinimum','latitudeMinimum','longitudeMaximum','latitudeMaximum')])
def polys():
 for p in scene.findall('Polygon'):
  if p.get('displayName')=='CTU_FieldGrade':continue
  attributes={a.get('name'):a for a in p.findall('Attribute')}
  assert set(attributes)==set(flags)|set(plant_flags)|{'UniqueGUID'}
  for k,v in flags.items():
   a=attributes[k]
   assert a.get('value')=='1' and a.get('guid').strip('{}').upper()==v and a.get('type')=='UINT8'
  for k,v in plant_flags.items():
   a=attributes[k]
   assert a.get('value')=='0' and a.get('guid').strip('{}').upper()==v and a.get('type')=='UINT32'
  q=Polygon([(float(v.get('lon')),float(v.get('lat'))) for v in p.findall('Vertex')])
  assert not q.is_empty and q.is_valid and q.exterior.is_ccw
  yield q
def zones():
 pp=list(polys());rr=list(rectangles());P=unary_union(pp);R=unary_union(rr)
 assert len(pp)>=1 and len(rr)>0
 assert set(child.tag for child in scene)=={'SceneryObject','Polygon','ExclusionRectangle'}
 footprints=masks(data['features'])
 ref=[(t.get('ref','-'),Point(*ll(*v[0]))) for _,t,v in data['features'] if t.get('aeroway')=='parking_position' and len(v)==1]
 outside=[n for n,p in ref if P.intersects(p) or R.intersects(p)]
 assert not outside,outside
 samples=0
 for i,t,v in data['features']:
  if i not in (372544412,854222293,372544411,588616650,1352940138,298745893,588616654,1191239246):continue
  p=Polygon([ll(*a) for a in v]).buffer(0)
  assert P.covers(p),i
  samples+=1
 for g,specs in read('data/campus.json').items():
  for b in specs:
   if b['kind'] in ('equipment','canopy','surface'):continue
   samples+=1
   assert P.covers(Polygon([ll(*a) for a in b['footprint']])),g
 for b in read('data/plaza.json')['buildings']:
  samples+=1
  assert P.covers(Polygon([ll(*a) for a in b['footprint']])),b['name']
 for t,points in read('data/plaza.json')['parking']['aprons'].items():
  samples+=1
  assert P.covers(Polygon([ll(*a) for a in points])),t
 assert samples==len(footprints),(samples,len(footprints))
 for s0 in read('data/airfield.json')['stands']:
  t=Point(*ll(*s0['xy']))
  assert not P.intersects(t) and not R.intersects(t),s0['number']
 area=sum(v['properties']['area_m2'] for v in read('data/building-masks.geojson')['features'])
 return dict(outlines=len(pp),flags=list(flags),area_m2=area,legacy_rectangles=len(rr),source_footprints=samples,osm_points=len(ref),stand_points=len(read('data/airfield.json')['stands']),stand_points_inside=outside)
def modeldata():
 libs={p.find('LibraryObject').get('name'):p for p in scene.findall('SceneryObject')}
 assert len(ex)==len(libs) and {'Satellite','T1-B','T2-Hall','Cargo','Cargo-Express','MRO-North'}.union(read('data/campus.json')).issubset(ex) and all(not g.startswith(('Field','City','Bridges','Display')) for g in ex)
 tri=0;mcount=0;near_lights=0;lit_day=0;tex=set();far_d=0;far_v=0
 for g,r in ex.items():
  stem='CTU_'+g.replace('-','_');p=lib/stem;guid=r['guid']
  place=libs[guid]
  assert place.get('altitudeIsAgl')=='TRUE' and place.get('snapToGround')=='TRUE'
  assert abs(float(place.get('heading'))-(data['angle']-180))<1e-5
  assert math.dist([float(place.get('lon')),float(place.get('lat'))],ll(*r['center']))<.00000001
  node=ET.parse(p/(stem+'.xml')).getroot()
  assert node.get('guid')==guid
  sizes=[int(z.get('minSize')) for z in node.iter('LOD')]
  assert sizes==[q['size'] for q in r['lods']] and sizes[-1]==0 and all(a>b for a,b in zip(sizes,sizes[1:]))
  for info in r['lods']:
   lod=info['lod'];fp=p/(stem+'_LOD'+str(lod)+'.gltf');gl=read(fp)
   buf=gl['buffers'][0]
   assert (p/buf['uri']).stat().st_size==buf['byteLength']
   for v in gl['bufferViews']:assert v['byteOffset']%4==0 and v['byteLength']+v['byteOffset']<=buf['byteLength']
   for im in gl.get('images',[]):
    assert (lib/'texture'/im['uri']).is_file()
    tex.add(im['uri'].lower())
   prim=gl['meshes'][0]['primitives']
   assert sum(gl['accessors'][q['indices']]['count'] for q in prim)==info['triangles']*3
   assert all(gl['accessors'][q['attributes']['POSITION']]['count']<=65535 for q in prim)
   for mesh in gl['meshes']:
    for surface in mesh['primitives']:
     sizes={gl['accessors'][v]['count']for v in surface['attributes'].values()}
     assert len(sizes)==1,(g,lod,'mismatched attributes',surface['material'],sizes)
   if lod==0:
    native=[n['extensions']['ASOBO_macro_light'] for n in gl['nodes'] if 'ASOBO_macro_light' in n.get('extensions',{})]
    near_lights+=len(native)
    lit_day+=sum(not q['day_night_cycle'] for q in native)
    if g.endswith('-Pickup'):assert native and all(not q['day_night_cycle'] for q in native)
    if g=='SCAL-HQ':
     signage={v['name']:v.get('extensions',{}).get('ASOBO_material_emissive',{}) for v in gl['materials']}
     for item in ('CTU_scPearl','CTU_scSign','CTU_scBlue','CTU_scRim','CTU_scOffice'):
      assert signage[item]['emissiveDayMultiplier']==0. and signage[item]['emissiveNightMultiplier']>0,item
    if g=='Apron-Masts':assert native and all(q['day_night_cycle'] for q in native)
    tri+=info['triangles']
   mcount+=1
  far_d=max(far_d,r['lods'][-1]['draws']);far_v=max(far_v,r['lods'][-1]['vertices'])
 assert far_d==1 and far_v<=150
 return dict(placements=len(ex),gltfs=mcount,near_triangles=tri,tex=sorted(tex),native_lights=near_lights,always_on=lit_day,night_only=near_lights-lit_day,max_far_draws=far_d,max_far_vertices=far_v)
def routes():
 p=read('data/paths.json');deck=test_mesh()
 assert deck['missing']==0
 assert all(not x['mesh_hits'] and not x['missing_floor'] for x in p.values())
 queue=sum(k.startswith('Queue ') for k in p)
 assert len(read('data/gates.json'))==queue
 seats=read('data/seating.json')
 report={k:sum(s[k] for n,s in seats.items() if n.startswith('T1-')) for k in seats['T1-A']}
 assert report['chairs']==2224 and report['worktables']==43
 return dict(main_routes=len(p)-queue,queue_approaches=queue,floor_samples=sum(x['samples'] for x in p.values()),mesh_hits=0,missing_floor=0,collision_samples=deck['samples'],collision_gaps=0,walk_triangles=sum(deck['colliders'].values()),T1_seating=report)
if __name__=='__main__' and '--masks' in sys.argv:
 print(zones())


def sha(a):return hashlib.sha256(a).hexdigest().upper()
def compiled(model,zones):
 h=read(out/'manifest.json');layout=read(out/'layout.json')['content']
 assert h['package_version']==ET.parse(Path('MSFS/PackageDefinitions')/(pkg+'.xml')).getroot().get('Version') and h['content_type']=='SCENERY' and h['export_type']=='Community'
 assert h['builder']=='Microsoft Flight Simulator 2024' and h['package_order_hint']=='CUSTOM_WORLD_SCENERY'
 files={f.relative_to(out).as_posix().lower():f for f in out.rglob('*') if f.is_file()}
 listed={v['path'].replace('\\','/').lower():v['size'] for v in layout}
 assert len(listed)==len(layout) and set(listed)|{'layout.json','manifest.json'}==set(files)
 assert all(files[k].stat().st_size==v for k,v in listed.items())
 assert all('scenery/ctu_zuuu/texture/'+name+'.ktx2' in files for name in model['tex'])
 terrain=files['scenery/ctu_zuuu/placements.bgl'].read_bytes()
 models=files['scenery/ctu_zuuu/modellib.bgl'].read_bytes()
 sections={}
 for raw in (models,terrain):
  assert struct.unpack_from('<II',raw)==(0x19920201,56)
  for rec in ex.values():assert uuid.UUID(rec['guid']).bytes_le in raw,rec['guid']
 for k,v in {**flags,**plant_flags}.items():assert uuid.UUID(v).bytes_le in terrain,k
 for i in range(struct.unpack_from('<I',terrain,20)[0]):
  kind,code,count,idx,n=struct.unpack_from('<5I',terrain,56+i*20)
  assert count>0 and n==16*count
  parts=list(struct.iter_unpack('<4I',terrain[idx:idx+n]))
  assert all(offset+size<=len(terrain) and c>0 and size>0 for q,c,offset,size in parts)
  sections[hex(kind)]=dict(records=sum(r[1] for r in parts),bytes=sum(r[3] for r in parts),tiles=count)
 assert sections['0x2e']['records']==zones['legacy_rectangles'] and sections['0x25']['records']==model['placements']
 assert sections['0x65']['bytes']>0
 rp=ET.parse('MSFS/_PackageInt/_RPTErrors.xml').getroot()
 assert not list(rp),ET.tostring(rp)[:600]
 rt=read('data/roundtrip.json')
 assert not rt['missing'] and rt['models']=={n:g['lods'][0]['triangles'] for n,g in ex.items()}
 # PackageTool stamps BGLs with the source timestamp at second precision.
 assert (out/'layout.json').stat().st_mtime >= (source/'scene/placements.xml').stat().st_mtime
 assert files['scenery/ctu_zuuu/modellib.bgl'].stat().st_mtime+1>=max(f.stat().st_mtime for f in lib.rglob('*.gltf'))
 assert files['scenery/ctu_zuuu/placements.bgl'].stat().st_mtime+1>=(source/'scene/placements.xml').stat().st_mtime
 return dict(builder=h['builder'],version=h['package_version'],sdk_errors=0,model_GUIDs=len(ex),embedded_flags=list(flags)+list(plant_flags),bgl_sections=sections,files=len(files),bytes=sum(f.stat().st_size for f in files.values()),roundtrip_sources=len(rt['models']),missing_textures=rt['missing'])
def archive():
 old=Path('work/original0180/ZUUU-MSFS2024.zip')
 if old.exists():
  with zipfile.ZipFile(old) as f:
   o={q.filename.replace('\\','/').split('/',1)[1]:sha(f.read(q)) for q in f.infolist() if not q.is_dir() and q.filename.startswith(pkg+'/')}
  Path('work/sha-old.json').write_text(json.dumps(o,indent=1))
 name=Path('ZUUU-MSFS2024.zip');zname=Path('work/CTU-validated.zip')
 new={}
 with zipfile.ZipFile(zname,'w',zipfile.ZIP_DEFLATED,compresslevel=8) as f:
  for p in sorted(x for x in out.rglob('*') if x.is_file()):
   n=p.relative_to(out).as_posix()
   f.write(p,pkg+'/'+n)
   new[n]=sha(p.read_bytes())
 with zipfile.ZipFile(zname) as f:
  assert len(new)==len(f.infolist()) and all(sha(f.read(pkg+'/'+n))==v for n,v in new.items())
 Path('work/sha-new.json').write_text(json.dumps(new,indent=1))
 zname.replace(name)
 return dict(zip=name.name,sha256=sha(name.read_bytes()),bytes=name.stat().st_size)
def main():
 z=zones();m=modeldata();p=routes()
 from airportcheck import check_package
 from guide_check import verify as guidance
 from ambience import validate as audio_check
 plazas=read('data/plaza.json')
 from streetcheck import check_file
 from reclaim_check import check as baggage_check
 from peoplemover import verify as moving_walks
 street=check_file()
 assert len(plazas['portals'])==5 and all(n+'-Plaza' in ex for n in plazas['clearance'])
 r=dict(masks=z,models=m,paths=p,claim=baggage_check(lib,ex),travelators=moving_walks(lib,ex),transport=plazas['clearance'],street=street,parking={k:v for k,v in plazas['parking'].items() if k in ['counts','details']},audio=audio_check(source,out),compiled=compiled(m,z),airport=check_package(source,out),guidance=guidance(source,out),runtime='Not tested. Inspect in MSFS 2024 after a full restart.')
 counters=read('data/storefronts.json')
 units={q['kind']:q for q in counters if q['group']=='T1-A'}
 assert {'A-DF','A-S-1','A-R-3','A-VIP'}<=set(units)
 assert len(counters)>=104 and 'SCAL-HQ' in ex
 for key,sqm in [('A-DF',474),('A-S-1',12)]:
  assert abs(units[key]['length']*units[key]['depth']-sqm)<.01
 r['retail']=dict(registered=len(counters),T1_A={k:dict(title=q['sign'],footprint_m2=round(q['length']*q['depth'],2))for k,q in units.items()})
 from pier_media import validate as ad_fit
 r['fixed_link_media']=ad_fit()
 from link_check import validate as check_links
 r['fixed_links']=check_links()
 from deckcheck import test_pivots
 r['jetway_ground_clearance_xy_m']=test_pivots()
 import room_lods,grade
 r['interiors']=room_lods.audit(ex)
 r['terrain']=grade.validate(scene,ex,ll,(out/'scenery/ctu_zuuu/placements.bgl').read_bytes())
 from drive_check import check as viaducts
 from drive_plan import GROUPS
 receipts=read('data/traffic-import.json')
 r['vehicle_animation']=viaducts()
 for tag in GROUPS:
  rec=r['vehicle_animation'][tag]
  assert rec['vehicles']==receipts[tag]['vehicles'] and receipts[tag]['turning_axles']==rec['vehicles']*2
  assert rec['frames']==receipts[tag]['frames'] and receipts[tag]['max_centre_error_m']<.028
  stem='CTU_'+tag.replace('-','_')
  track=read(lib/stem/(stem+'_LOD0.gltf'))
  anim=track['animations'][0]
  control=ET.parse(lib/stem/(stem+'.xml')).getroot().find('Animation')
  assert control.get('name')==anim['name'] and control.get('typeParam')=='AutoPlay'
  assert len(track['skins'][0]['joints'])==rec['vehicles']*3 and len(anim['channels'])==rec['vehicles']*4
  rec.update(receipts[tag])
 if '--zip' in sys.argv:r['delivery']=archive()
 elif Path('data/verification.json').is_file():
  # Retain an earlier delivery receipt only if both the current package and the
  # archive are still exactly what was checked. No archive is rebuilt in this mode.
  old=read('data/verification.json').get('delivery')
  if old and old.get('zip')=='ZUUU-MSFS2024.zip' and Path(old['zip']).is_file():
   name=Path(old['zip'])
   if sha(name.read_bytes())==old['sha256'] and Path('work/sha-new.json').is_file():
    curr={p.relative_to(out).as_posix():sha(p.read_bytes())for p in out.rglob('*')if p.is_file()}
    if curr==read('work/sha-new.json'):r['delivery']=old
 Path('data/verification.json').write_text(json.dumps(r,indent=2))
 print('PASS',r['compiled'],r.get('delivery'))
if __name__=='__main__' and '--masks' not in sys.argv:main()

