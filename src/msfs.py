"""Build an MSFS 2024 scenery overlay. Standard glTF 2.0, meter scale.
Run build.py first. NO edits to the simulator or user preferences.
"""
from core import *
from pyproj import Transformer
import sys,uuid,shutil,math,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
from collections import Counter
root=Path("MSFS")
pkg='ctu-scenery-zuuu-shuangliu'
from jetway import TITLE,generate_bridge
from ramp import DIR as pavdir,materials as pave_materials
jetdir='SimObjects/Landmarks/'+TITLE+'/'
def xml(p,n):
 p.parent.mkdir(parents=True,exist_ok=True)
 ET.indent(n)
 ET.ElementTree(n).write(p,encoding='utf-8',xml_declaration=True)
def sube(n,key,v):ET.SubElement(n,key).text=v
import ambience
import guide_display as guidance
def project():
 n=ET.Element('Project',Version='2',Name='CTU_ZUUU',FolderName='Packages',MetadataFolderName='PackagesMetadata')
 sube(n,'OutputDirectory','.');sube(n,'TemporaryOutputDirectory','_PackageInt')
 sube(ET.SubElement(n,'Packages'),'Package','PackageDefinitions\\'+pkg+'.xml')
 xml(root/'ZUUU.xml',n)
 n=ET.Element('AssetPackage',Version='0.20.2')
 t=ET.SubElement(n,'ItemSettings')
 for k,v in [('ContentType','SCENERY'),('Title','Chengdu Shuangliu International | ZUUU'),('Manufacturer',''),('Creator','CTU Studio')]:sube(t,k,v)
 t=ET.SubElement(n,'Flags')
 sube(t,'VisibleInStore','false');sube(t,'CanBeReferenced','false')
 sube(n,'PackageOrderHint','CUSTOM_WORLD_SCENERY')
 groups=ET.SubElement(n,'AssetGroups')
 for name,typ,src,dst in [guidance.group(),*ambience.groups(),('ctu-pavement','MaterialLib','PackageSources/'+pavdir,pavdir),(TITLE,'SimObject','PackageSources/'+jetdir,jetdir),('ContentInfo','Copy','PackageDefinitions/'+pkg+'/ContentInfo/','ContentInfo/'+pkg+'/'),('ctu-zuuu-models','ModelLib','PackageSources/modelLib/','scenery/ctu_zuuu/'),('ctu-zuuu-airport','Airport','PackageSources/Airports/','scenery/ctu_zuuu/'),('ctu-zuuu-placement','BGL','PackageSources/scene/','scenery/ctu_zuuu/')]:
  g=ET.SubElement(groups,'AssetGroup',Name=name)
  ET.SubElement(g,'Type',Version='1' if typ in ('ModelLib','SimObject') else '0').text=typ
  sube(ET.SubElement(g,'Flags'),'FSXCompatibility','false')
  sube(g,'AssetDir',src.replace('/','\\'));sube(g,'OutputDir',dst.replace('/','\\'))
 xml(root/'PackageDefinitions'/(pkg+'.xml'),n)
 thumb=root/'PackageDefinitions'/pkg/'ContentInfo'/'Thumbnail.jpg'
 thumb.parent.mkdir(parents=True,exist_ok=True)
 if not thumb.exists():
  im=Image.new('RGB',(412,170),'#0d253b')
  d=ImageDraw.Draw(im);d.text((24,12),'ZUUU',fill='white',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',70));d.text((28,100),'CHENGDU  /  SHUANGLIU',fill='#f6c15b',font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',24))
  im.save(thumb,quality=95)
 for key,m in M.items():
  if 'tex' not in m:continue
  x=ET.Element('BitmapConfiguration');sube(x,'BitmapSlot','MTL_BITMAP_DECAL0')
  xml(root/'PackageSources'/'modelLib'/'texture'/(m['tex']+'.xml'),x)
  if 'comp' in m:
   x=ET.Element('BitmapConfiguration');sube(x,'BitmapSlot','MTL_BITMAP_METAL_ROUGH_AO');sube(x,'ForceNoAlpha','true')
   xml(root/'PackageSources'/'modelLib'/'texture'/(m['comp']+'.xml'),x)
project()
pave_materials()
tr=Transformer.from_crs('+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m','EPSG:4326',always_xy=True)
c=cos(radians(geo['angle']));s=sin(radians(geo['angle']))
def lonlat(x,y,c=c,s=s):return tr.transform(x*c+y*s,y*c-x*s)
ambience.make(root/'PackageSources',lonlat)
from meshio_ctu import export as pack_mesh
def export(name,path,groups,center,lod):
 # Native MSFS night emitters in the two terminal halls, galleries and apron.
 lamps=[]
 if lod<=1:
  if name.startswith('CTU_T2_Hall_'):lamps=[(x,y,24,76) for y in range(150,620,56) for x in (193,235)]
  if name.startswith('CTU_T1_Hall_'):lamps=[(97,y,18,59) for y in range(1280,1570,42)]
  # Use the actual pole centres, also when only LOD1 is drawn.
  if name.startswith('CTU_Apron_Masts_'):
   lamps=sorted(set((round(float(a[0]-.12),2),round(float(a[1]),2),round(float(a[2]-.85),2),135) for (g0,_,m,_,sides),d in src.items() if g0=='Apron-Masts' and m=='hot' and sides==4 for a in d[::6,1,:3]))
  if lod==0:
   for pref,cy,xx,zz in [('T1_A',1725,-125,15),('T1_B',1414.5,-125,15),('T1_C',1120,-125,15),('T2_D',756,-47,18),('T2_E',378,-47,18),('T2_F',0,-47,18),('T2_F_East',1.5,169,18)]:
    if name=='CTU_'+pref+'_LOD0':
     lamps=[(xx+i*41,cy,zz,46) for i in range(5)]
   if name=='CTU_T1_A_LOD0':
    from intl_plan import lights as intl_lights
    lamps+=intl_lights()
   if name.startswith('CTU_T1_Base_'):
    from casepath import NORTH
    # Keep cones below the halo, never inside the column, fascia or ceiling.
    lamps=[(x,c[2]+s*3.61,4.449,14) for c in NORTH for x,s in [(78.36,-1),(94.19,1)]]
    lamps+=[(x,y,5.178,16) for x in (67.45,116.633)for y in range(1270,1567,34)]
    lamps+=[(125.675,y,4.937,14) for y in (1300,1414.5,1457,1536)]
    lamps+=[(109.119,1313.751,2.976,7),(110.029,1324.91,3.031,8)]
   if name.startswith('CTU_T1_Base_'):
    lamps+=[(59.,1729.17-(j+.5)*10.74,3.061,9) for j in range(14)]
    # Museum display spots, warm and directed at the panel on each side.
    lamps+=[(59+s*2.49,1729.17-(j+.5)*10.74+k*2.176,2.85,1.73) for s in (-1,1) for j in ([2,7,9] if s<0 else [0,2,6,10,12]) for k in (-1,0,1)]
   if name.startswith('CTU_T1_Base_'):lamps+=[(59,y,3.55,19) for y in range(1142,1251,14)]
   if name.startswith('CTU_T2_Base_'):lamps=[(x,y,5.18,28) for y in range(134,622,32)for x in (168,193,210)]+[(229,y,5.144,19)for y in range(134,622,36)]+[(237.681,y,5.21,16)for y in (266,282,362,394,474,490)]
   if name.startswith('CTU_Gallery_'):lamps=[(76,y,11,25) for y in range(795,1092,48)]
   if name=='CTU_Satellite_LOD0':
    from satplan import lights
    lamps.extend(lights())
   lamps+=list(auxlamps.get(name,[]))
   lamps += [(*e['light'],10) for e in stores if name=='CTU_'+e['group'].replace('-','_')+'_LOD0']
  if lamps:
   if lod==0:nightlamps[name]=lamps
 return pack_mesh(name,path,groups,center,lod,lamps)
from distance import distant
import conveyor_export as conveyor
import drive_export as autos
import link_lods,room_lods
src=link_lods.split(room_lods.split(pickle.load(open('work/airport.pkl','rb'))))
scene=ET.Element('FSData',version='9.0')
from facility import generate
generate_bridge()
generate(bridge_title=TITLE)
from exclusions import apply_exclusions
mask=apply_exclusions(scene,features,lonlat)
from grade import emit as grade_airport
grade_airport(scene,lonlat)
print('MSFS exclusion polygons',len(scene.findall('Polygon')),'rectangles',len(scene.findall('ExclusionRectangle')))
stores=json.loads(Path('data/storefronts.json').read_bytes())
auxlamps={'CTU_'+k.replace('-','_')+'_LOD0':v for k,v in json.loads(Path('data/area-lights.json').read_bytes()).items()}
auxlamps.update({'CTU_'+k.replace('-','_')+'_LOD0':v for k,v in json.loads(Path('data/plaza.json').read_bytes())['lights'].items()})
nightlamps={};report={}
for g in sorted({q[0] for q in src}):
 if g.startswith(('Field-','City-','Display-')):continue
 if '--pilot' in sys.argv and g not in ['North-Tower','T2-Hall']:continue
 raw=[(m,k,autos.tagged(d,pt) if g in autos.GROUPS else d) for (gg,pt,m,k,n),d in src.items() if g==gg and k>=0]
 if not raw:continue
 lo=np.min([d[:,:,:3].min((0,1)) for _,_,d in raw],0);hi=np.max([d[:,:,:3].max((0,1)) for _,_,d in raw],0)
 center=[round(float(q),2) for q in ((lo+hi)*.5)[:2]]
 # Shared snap point for connected volumes. Prevent seams over sloping stock airport terrain.
 # Keep a link's anchor close to its stationary rotundas. A common hall
 # pivot can be hundreds of metres outside the visible gate cluster.
 local=g=='T2-Balcony' or '-Entry-' in g or '-Screening-' in g
 if not local and g not in link_lods.GROUPS and not room_lods.zone(g):
  if g.startswith('T2-'):center=[152,378]
  if g.startswith('T1-'):center=[66,1415]
 lon,lat=lonlat(*center)
 name='CTU_'+g.replace('-','_');guid='{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/'+name)).upper()+'}'
 path=root/'PackageSources'/'modelLib'/name;path.mkdir(exist_ok=True)
 node=ET.Element('ModelInfo',guid=guid,version='1.1');lods=ET.SubElement(node,'LODS')
 record=[];levels=[]
 for L in sorted(set(k for _,k,_ in raw)):
  levels.append((L,[(m,d) for m,k,d in raw if k>=L]))
 if g in autos.GROUPS:
  assert [q[0] for q in levels]==[0]
  levels.append((3,autos.far(g)))
  autos.definition(node,g)
 if g in conveyor.MOTION:
  assert [q[0] for q in levels]==[0]
  if g.startswith('T1-Walk-'):
   from peoplemover import hidden
   corner=hidden(g)
  else:
   from casepath import ALL
   i,x,y,_=next(v for v in ALL if v[0]==int(g[-2:]))
   corner=(x+3.04,y,.411 if i<10 else 1.47)
  levels.append((3,distant(g,corner,hi)))
  conveyor.definition(node,g)
 if local:
  # Keep the public envelope in view independently of the very large hall.
  assert [L for L,_ in levels]==[0,1],g
  if g=='T2-Balcony':
   # Silhouette: slab including its four openings, even at the last LOD.
   far=[('clad',d) for m,k,d in raw if m=='tile' and k==1 and d.shape[1]==3]
   assert 0<sum(d.size//5 for m,d in far)<=150
  else:far=[('alum',next(d for m,k,d in raw if k==1 and d.shape[1]==4)[:6])]
  levels.append((3,far))
 elif room_lods.zone(g):
  levels=room_lods.levels(g,raw)
 elif g in link_lods.GROUPS:
  assert [k for k,_ in levels]==[0,1],(g,[k for k,_ in levels])
  levels.extend([(2,link_lods.shells(g,True)),(3,link_lods.shells(g,False))])
 elif len(levels)>1 and (sum(d.size//5 for _,d in levels[-1][1])>150 or len({m for m,d in levels[-1][1]})>1 or g.endswith('-Road') or g=='Cargo'):
  if g.endswith(('-Forecourt','-Interior')) or g.startswith(('Apron-','Bridges-')):
   levels.append((3,[('trim',levels[-1][1][0][1][:2])]))
  else:levels.append((3,distant(g,lo,hi)))
 for ix,(lod,groups) in enumerate(levels):
  if g in autos.GROUPS and lod==0:
   nv,nt,nm=autos.dynamic(g,name+'_LOD0',path,groups,center)
  elif g in conveyor.MOTION and lod==0:
   nv,nt,nm=conveyor.dynamic(g,name+'_LOD0',path,groups,center)
  else:nv,nt,nm=export(name+'_LOD'+str(ix),path,groups,center,lod)
  sz=([100,48,10,0] if g.endswith('-Interior') else [65,16,4,0])[lod] if ix!=len(levels)-1 else 0
  if g in link_lods.GROUPS:
   sz=[26,9,3,0][lod]
  if local:sz=[12,2,1,0][lod]
  elif room_lods.zone(g):sz=[18,5,2,0][lod]
  elif g in room_lods.ROOMS and ix!=len(levels)-1:sz=[22,9,3,0][lod]
  if g in conveyor.MOTION and lod==0:sz=37
  if g in autos.GROUPS and lod==0:sz=72
  ET.SubElement(lods,'LOD',minSize=str(sz))
  record.append(dict(lod=ix,vertices=nv,triangles=nt,draws=nm,size=sz))
 xml(path/(name+'.xml'),node)
 s=ET.SubElement(scene,'SceneryObject',lat=f'{lat:.11f}',lon=f'{lon:.11f}',alt='0.0',pitch='0',bank='0',heading=f"{geo['angle']-180:.7f}",imageComplexity='VERY_SPARSE',altitudeIsAgl='TRUE',snapToGround='TRUE',snapToNormal='FALSE')
 ET.SubElement(s,'LibraryObject',name=guid,scale='1.000000')
 report[g]=dict(guid=guid,center=center,position=[lon,lat],lods=record)
xml(root/'PackageSources'/'scene'/'placements.xml',scene)
print(room_lods.audit(report))
json.dump(report,open('data/export.json','w'),indent=1)
json.dump(nightlamps,open('data/lights.json','w'),indent=1)
print('Scenery modules:',len(report),'LOD0 triangles:',sum(g['lods'][0]['triangles'] for g in report.values()))

