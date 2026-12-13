import bpy,sys,os,pickle,json,math
from mathutils import Vector
from pathlib import Path
from collections import defaultdict
import numpy as np
os.chdir(Path(__file__).resolve().parents[1])
root=Path.cwd()
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name='ZUUU  •  Chengdu Shuangliu'
S.unit_settings.system='METRIC'
S.render.engine='CYCLES'
S.cycles.samples=32
S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=16;S.cycles.diffuse_bounces=3;S.cycles.glossy_bounces=3
S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True
S.cycles.sample_clamp_indirect=7
S.render.resolution_x=1920;S.render.resolution_y=1080;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG'
S.view_settings.view_transform='AgX'
S.view_settings.look='AgX - Medium High Contrast'
S.view_settings.exposure=.24
def col(name,parent=None):
 c=bpy.data.collections.new(name);(parent or S.collection).children.link(c);return c
def obj(k,d,c):
 o=bpy.data.objects.new(k,d);c.objects.link(o);return o
rig=col('00  |  Cameras & lighting')
world=S.world=bpy.data.worlds.new('Sichuan • Daylight');world.use_nodes=True
nt=world.node_tree
sky=nt.nodes.new('ShaderNodeTexSky');sky.sun_elevation=math.radians(29);sky.sun_rotation=math.radians(220);sky.sun_size=.018;sky.sun_disc=False
nt.links.new(sky.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.047
def light(k,kind,loc,energy,c=(1,1,1),size=1):
 d=bpy.data.lights.new(k,kind);o=obj(k,d,rig);o.location=loc;d.energy=energy;d.color=c
 if kind=='AREA':d.shape='DISK';d.size=size;o.visible_glossy=False
 return o
sun=light('Afternoon','SUN',(-500,-280,430),6.5,(1,.847,.68));sun.data.angle=.025;sun.rotation_euler=Vector((.83,.43,-.68)).to_track_quat('-Z','Y').to_euler()
def rgb(c):
 def s(x):return x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4
 return tuple(s(int(c[i:i+2],16)/255) for i in (0,2,4))+(1.,)
spec=json.load(open('data/materials.json'))
mats={}
def material(k):
 if k in mats:return mats[k]
 d=spec[k];m=mats[k]=bpy.data.materials.new(k);m.use_nodes=True
 n=m.node_tree.nodes;link=m.node_tree.links.new
 p=n.get('Principled BSDF');out=n.get('Material Output');c=rgb(d['color'])
 m.diffuse_color=c;m.roughness=d['rough'];m.metallic=d['metal']
 p.inputs['Base Color'].default_value=c;p.inputs['Roughness'].default_value=d['rough'];p.inputs['Metallic'].default_value=d['metal']
 if 'tex' in d:
  t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(str(root/'MSFS/PackageSources/modelLib/texture'/d['tex']),check_existing=True)
  t.location=(-660,230);link(t.outputs[0],p.inputs[0])
  if 'comp' in d:
   comp=n.new('ShaderNodeTexImage');comp.image=bpy.data.images.load(str(root/'MSFS/PackageSources/modelLib/texture'/d['comp']),check_existing=True)
   comp.image.colorspace_settings.name='Non-Color';comp.location=(-680,-155)
   separate=n.new('ShaderNodeSeparateColor');separate.location=(-350,-125)
   link(comp.outputs[0],separate.inputs[0]);link(separate.outputs[1],p.inputs['Roughness']);link(separate.outputs[2],p.inputs['Metallic'])
  if k=='lawn':
   tex=n.new('ShaderNodeTexNoise'); uv=n.new('ShaderNodeTexCoord');tex.inputs['Scale'].default_value=.012;tex.inputs['Detail'].default_value=9;tex.inputs['Roughness'].default_value=.68;link(uv.outputs['Object'],tex.inputs['Vector']);ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=rgb('414931');ramp.color_ramp.elements[1].color=rgb('889353');link(tex.outputs[0],ramp.inputs[0]);link(ramp.outputs[0],p.inputs[0])
  if 'cutout' in d:
   a=n.new('ShaderNodeMath');a.operation='GREATER_THAN';a.inputs[1].default_value=d['cutout']
   a.location=(-316,23);link(t.outputs[1],a.inputs[0]);link(a.outputs[0],p.inputs['Alpha'])
  elif d['emit']:link(t.outputs[0],p.inputs['Emission Color'])
  elif k not in ('marble','tile','jade','porphyry'):
   v=n.new('ShaderNodeBump');v.location=(-320,-190)
   v.inputs['Strength'].default_value=.35;v.inputs['Distance'].default_value=.038
   link(t.outputs[0],v.inputs['Height']);link(v.outputs[0],p.inputs['Normal'])
 if d['emit']:
  if 'tex' not in d:p.inputs['Emission Color'].default_value=c
  p.inputs['Emission Strength'].default_value=d['emit']*d.get('dayPower',1.)
 if 'alpha' in d:
  a=d['alpha'];m.diffuse_color=(*c[:3],a)
  n1=n.new('ShaderNodeBsdfTransparent');n1.inputs[0].default_value=(.901,.956,.988,1);n1.location=(0,-460)
  fs=n.new('ShaderNodeLayerWeight');fs.inputs[0].default_value=.32;fs.location=(-360,580)
  f=n.new('ShaderNodeMath');f.operation='MULTIPLY_ADD';f.inputs[1].default_value=1-a;f.inputs[2].default_value=a;f.location=(0,560)
  mix=n.new('ShaderNodeMixShader');mix.location=(360,120);out.location=(590,100)
  p.inputs['Metallic'].default_value=.57
  link(fs.outputs[1],f.inputs[0]);link(f.outputs[0],mix.inputs[0]);link(n1.outputs[0],mix.inputs[1]);link(p.outputs[0],mix.inputs[2]);link(mix.outputs[0],out.inputs[0])
 return m
if 'fromgltf' in args:
 sys.path.insert(0,str(root/'src'))
 from roundtrip import load_all
 load_all(root)
else:
 A=pickle.load(open('work/'+('headquarters' if 'hqstudy' in args else 'campus' if 'campus' in args else 'airport')+'.pkl','rb'));batches=defaultdict(list)
 if 'drivestudy' in args:
  A={q:v for q,v in A.items() if q[1]!='Connector ramps' and q[0] not in ('Display-Road','T1-Traffic','T2-Traffic')}
  A.update(pickle.load(open('work/traffic.pkl','rb')))
 if 'windpreview' in args:A.update(pickle.load(open('work/wind-preview.pkl','rb')))
 if 'asection' in args:
  A={k:v for k,v in A.items() if k[0]!='T1-A'}
  A.update(pickle.load(open('work/international.pkl','rb')))
 if 'silkstudy' in args:A.update(pickle.load(open('work/silk.pkl','rb')))
 if 'foodstudy' in args:A.update(pickle.load(open('work/service-store.pkl','rb')))
 if 'hallstudy' in args:
  if 'claimfilm' in args:A={q:v for q,v in A.items()if not (q[1].startswith(('T2 bag ','T2 slats ')) or q[0].startswith(('T2-Belt','T2-Slats')))}
  A.update({q:v for q,v in pickle.load(open('work/reclaim.pkl','rb')).items()if not q[0].startswith(('T2-Belt','T2-Slats'))})
  A.update({q:v for q,v in pickle.load(open('work/reclaim-bags.pkl','rb')).items()if q[0]=='T2-Base'})
 if 'plazastudy' in args:A.update(pickle.load(open('work/plaza.pkl','rb')))
 if 'aircraft' in args:A.update(pickle.load(open('work/fitplane.pkl','rb')))
 if 'withpool' in args:A.update(pickle.load(open('work/showpool.pkl','rb')))
 for (g,pt,m,cut,n),data in A.items():
  if 'only' in args and not g.startswith(tuple(args[args.index('only')+1].split(','))):continue
  if m!='walkdeck':batches[g,pt].append((m,n,data))
 cs={};parents={}
 for (g,pt),B in batches.items():
  if g not in cs:
   name={'T1':'01  |  Terminal 1  ·  一号航站楼','T2':'02  |  Terminal 2  ·  二号航站楼','Bridges':'03  |  Jetways  ·  廊桥','Field':'05  |  Airfield  ·  飞行区','Cargo':'10  |  Air freight  ·  货运站','MRO':'09  |  Hangars  ·  机库','Satellite':'08  |  Satellite  ·  国内远机位卫星厅','City':'06  |  Landside  ·  站前区','Display':'07  |  Blender extras  ·  展示配景'}.get(g.split('-')[0],'04  |  Towers & link  ·  塔台及连廊')
   if name not in parents:parents[name]=col(name)
   cs[g]=col(g) if g=='SCAL-HQ' else col(g,parents[name])
  me=bpy.data.meshes.new(pt);o=obj(g+' · '+pt,me,cs[g])
  matlist=list(dict.fromkeys(x[0] for x in B))
  for mat in matlist:me.materials.append(material(mat))
  coords=np.concatenate([d.reshape(-1,5) for m,n,d in B]);nv=len(coords)
  o.location=origin=(coords[:,:3].min(0)+coords[:,:3].max(0))*.5
  me.vertices.add(nv);me.vertices.foreach_set('co',(coords[:,:3]-origin).ravel())
  ns=np.concatenate([np.full(len(d),n,'i') for m,n,d in B])
  me.loops.add(nv);me.loops.foreach_set('vertex_index',np.arange(nv,dtype='i'))
  me.polygons.add(len(ns));me.polygons.foreach_set('loop_start',np.cumsum(ns,dtype='i')-ns)
  me.polygons.foreach_set('material_index',np.concatenate([np.full(len(d),matlist.index(m),'i') for m,n,d in B]))
  me.update(calc_edges=True)
  uvs=coords[:,3:5]
  mask=(abs(uvs+4096)<1.01).all(axis=-1)
  xy=uvs[mask]+4096
  uvs[mask]=0
  if len(xy):xy/=np.linalg.norm(xy,axis=1,keepdims=True)
  if len(xy):
   normals=np.zeros((nv,3),'f');normals[mask,:2]=xy
   me.polygons.foreach_set('use_smooth',mask[np.cumsum(ns)-ns])
   me.normals_split_custom_set_from_vertices(normals)
  uv=me.uv_layers.new(name='CTU_UV',do_init=False);uv.uv.foreach_set('vector',coords[:,3:].ravel())
  if g.startswith('Display-Stand-') and ('Fuselage loft' in pt or 'Cockpit and cabin' in pt):
   # Average surface normals across the unwelded display mesh without changing UV seams.
   import bmesh
   bm=bmesh.new();bm.from_mesh(me)
   bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00021)
   bm.normal_update()
   for f in bm.faces:f.smooth=True
   for edge in bm.edges:
    edge.smooth=edge.calc_face_angle(3.14)<.39
   bm.to_mesh(me);bm.free()
  o['Source asset']=g
 del A,batches
if 'fromgltf' not in args and ('save' in args or 'drivestudy' in args or 'drive' in args):
 sys.path.insert(0,str(root/'src'))
 from drive_view import animate as road_animation
 n_cars=road_animation(S)
 if 'save' in args:assert n_cars==32
if 'guide109' in args or 'save' in args or 'fromgltf' in args:
 sys.path.insert(0,str(root/'src'))
 from guide_scene import install as add_signs
 add_signs(S,root,args)
if 'hallstudy' in args and 'claimfilm' in args:
 sys.path.insert(0,str(root/'src'))
 from claim_film import stage
 stage(root,S)
if 'fromgltf' not in args and ('save' in args or 'cases' in args):
 sys.path.insert(0,str(root/'src'))
 from conveyor_view import animate
 num_cases=animate(S)
 if 'save' in args:assert num_cases==sum(v['cases']for key in ('reclaim','reclaim-t1') for v in json.loads((root/('data/'+key+'.json')).read_bytes()))
if 'fromgltf' in args:
 from conveyor_view import check_import,loop_import
 if 'bridgecheck' in args:
  check_import(S,root/'data/reclaim-import.json')
  from drive_view import check_import as drive_check
  drive_check(S,root/'data/traffic-import.json')
  from peoplemover import check_import as walk_test
  walk_test(S,root/'data/travelators.json')
 else:loop_import(S)
if ('campus' not in args and 'nojet' not in args) and Path('data/jetway.json').exists():
 sys.path.insert(0,str(root/'src'))
 from bridge_scene import load_bridges
 bridges=load_bridges(root,S,args,col)
if Path('data/plaza.json').exists():
 for k,lights in json.loads(Path('data/plaza.json').read_bytes())['lights'].items():
  if k.endswith('-Pickup'):
   for x,y,z,power in lights:light('Daytime • Arrivals','AREA',(x,y,z-.22),power*47,(.983,.964,.918),9.331)
if Path('data/area-lights.json').exists():
 for k,spots in json.loads(Path('data/area-lights.json').read_bytes()).items():
  for x,y,z,w in spots:
   if k=='Airport-Hotel':continue
   if w<50:light('Workshop task light','AREA',(x,y,z),w*(58 if not k.startswith('Cargo') else 91),(.94,.97,1),7.82)
for x in [172,207,233]:
 for y in range(144,620,48):light('Skylight T2','AREA',(x,y,23),3600,(1,.9,.8),20)
for y in range(1267,1572,26):
 for x in (87,117):light('Skylight T1','AREA',(x,y,17.06),5030,(.965,.975,1),19)
 p=light('T1 bounce','AREA',(101,y,10.07),3280,(1,.99,.95),19)
 p.rotation_euler[0]=math.pi
for y in [1120,1414.5,1725,0,378,756]:
 for x in (range(-137,64,34) if y>900 else range(-46,384 if y==0 else 134,35)):
  light('Gallery skylight','AREA',(x,y,14 if y>900 else 18),1940 if y>900 else 2850,(1,.958,.9),17)
 for j in [-1,1]:
  p=light('Curtain wall','AREA',(-152 if y>900 else -65,y+j*6,10.2 if y>900 else 13.4),2490,(.89,.93,1),11)
  p.rotation_euler=Vector((1,0,-.5)).to_track_quat('-Z','Y').to_euler()
for T in (1,2):
 for y in (range(131,621,47) if T==2 else range(1267,1565,47)):
  light('Baggage','AREA',(218 if T==2 else 103,y,6.85 if T==2 else 5.22),2450,(.975,.963,1),12)
  for i in (-1,1):light('Baggage','AREA',(233 if T==2 else 116,y+i*9,6.85 if T==2 else 5.22),1720,(.961,.962,.992),11)
sys.path.insert(0,str(root/'src'))
from intl_plan import lights as intl_lights
for x,y,z,w in intl_lights():light('A • commercial lighting','AREA',(x,y,z-.027),w*35.75,(1.,.942,.876),3.697)
for shop in (json.loads((root/'work/a-stores.json').read_bytes()) if 'asection' in args else json.loads((root/'data/storefronts.json').read_bytes()))+(json.loads((root/'work/service-store.json').read_bytes()) if 'foodstudy' in args else []):
 x,y,z=shop['light'];r=shop['heading']
 for side in (-1,1):
  d=side*shop['length']*.227
  light('Shop downlight','AREA',(x+d*math.cos(r),y+d*math.sin(r),z),636 if shop['kind'] in ('chengdu','mstand') else 93 if shop['kind'] in ('S1','S4','S6','S7') else 144 if shop['front'][0]>150 else 238,(1,.849,.682),3.45)
p=light('LED bounce B' ,'AREA',(35,1414.5,14.15),1250,(.74,.89,1),7)
p.rotation_euler=Vector((1,0,-.2)).to_track_quat('-Z','Y').to_euler()
for x,y0,y1 in ((59,1122,1730),(138,10,770)):
 for y in range(y0,y1,22):
  light('Arrival walk','AREA',(x,y,5.03),900,(1,.91,.84),7)
for y in [1729.17-(j+.5)*10.74 for j in range(14)]:
 light('Cloud light','AREA',(59,y,3.137),142,(1,.874,.767),3.914)
 for s in (-1,1):
  for j in [-1,0,1]:
   p=light('Silk accent','SPOT',(59+s*2.49,y+j*2.176,2.849),99.417 if s>0 else 89.31,(1,.819,.657) if y<1718 else (.611,.806,1))
   p.data.spot_size=math.radians(39)
   p.data.spot_blend=.779;p.data.shadow_soft_size=.094
   p.rotation_euler=Vector((s*.88,0,-1.17)).to_track_quat('-Z','Y').to_euler()
for y in range(1142,1251,8):light('Gallery art','AREA',(59,y,3.551),349,(1,.874,.747),5.1)
for y in (1369,1383,1397,1416):
 light('B arrivals access','AREA',(60.77,y,10.37),962,(1,.936,.851),6)
for y in (1120,1414.5,1725,0,378,756):
 for x in ((25,41,65) if y>900 else (89,111,132)):
  light('Lower transfer','AREA',(x,y+(11 if y>900 else 13),4.66),1120,(1,.93,.88),7)
for T in [1,2]:
 for y in (range(1259,1572,21) if T==1 else range(127,624,24)):
  for x in ((79,108,122) if T==1 else (160,186,206,229)):
   if T==2 and x<215:continue
   light('Arrivals','AREA',(x,y,4.93 if T==1 else 6.81),1870,(.976,.966,1),13)
for y in range(1265,1574,17):
 for x in [68.913,83.082,92.718,99.831]:
  light('Belt ring','AREA',(x,y,4.399),468,(.969,.977,1),7.998)
for x,y,p,k in [(109.24,1313.292,416,3.6),(107.912,1319.13,317,3.672),(109.512,1324.476,334,3.757),(128.214,1265.683,399,5.337),(119.93,1262.883,402,4.227),(119.761,1270.571,334,4.427),(107.941,1395.922,332,3.943),(107.931,1404.084,482,3.779)]:
 light('Tea and Jiao Jiao','AREA',(x,y,3.028),p,(1,.846,.671) if y>1310 and y<1330 else (.953,.974,.994),k)
for y in range(126,630,16):
 for x in [155,171,186,202,212]:
  light('Claim soffit','AREA',(x,y,5.231),996 if x not in (171,212) else 809,(.988,.958,.914),9.42)
for y in range(802,1077,22):light('Walkway','AREA',(83,y,11.68),930,(1,.9,.77),6)
sys.path.insert(0,str(root/'src'))
import satplan
for x,y,z,power in satplan.lights():
 light('Satellite lobby','AREA',(x,y,z+.43),1065 if power>15 else 426,(.959,.974,1) if power>15 else (1,.906,.721),8)
def camera(k,loc,look,L):
 c=bpy.data.cameras.new(k);o=obj(k,c,rig);o.location=loc
 o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
 c.lens=L;c.clip_start=.12;c.clip_end=40000;return o
cams={
 'WDI':camera('270 • 20R wind',(-752.41,2171.25,4.03),(-742.39,2182.11,4.449),48),
 'WDI2':camera('271 • 20R and T1',(-760.74,2187.97,6.74),(-731.,2178.33,3.812),35),
 'PCU':camera('300 • 109 · 桥载空调',(12.634,1460.511,2.267),(17.882,1464.806,3.239),38),
 'PCUWide':camera('301 • 109 · 桥载设备',(7.526,1461.956,2.281),(18.235,1466.185,3.627),32),
 'PCUElectric':camera('302 • 109 · 电缆卷盘',(23.977,1471.693,1.754),(19.614,1466.809,3.15),35),
 'Media129':camera('303 • 129 · 锦江夜色',(17.528,805.071,6.593),(29.642,799.271,5.918),31),
 'Media143':camera('304 • 143 · 熊猫故乡',(61.77,426.981,7.193),(76.614,418.419,5.936),32),
 'Balcony':camera('310 • T2 夹层楼板',(196,583,11.2),(172,575,13.8),24),
 'Screening':camera('311 • 安检厅',(167,355,10.26),(151,362,11.44),28),
 'TravelRib':camera('312 • 步道',(218.3,.15,9.55),(224,.15,8.73),23),
 'Seam169':camera('313 • 南立面',(120,-70,16),(128,-18,13),34),
 'Inside169':camera('314 • 指廊交汇',(101,1,10.15),(157,3,15),21),
 'Noodle':camera('315 • 商店端墙',(178,142,10),(151,124,13),23),
 'Media159':camera('305 • 159 · 雪山之窗',(5.299,45.116,8.451),(19.025,35.215,5.774),32),
 'Walk129':camera('306 • 129 · 廊桥内景',(30.353,800.367,6.027),(33.934,809.982,5.892),22),
 'Inside143':camera('307 • 143 · 廊桥内景',(73.952,413.992,6.239),(79.986,420.89,5.878),21),
 'MediaG':camera('308 • G · 远景',(115.477,-88.511,22.136),(69.483,-40.318,4.804),37),
 'DFMeal':camera('298 • 头等舱热餐',(-102.747,1711.01,8.384),(-103.287,1709.787,7.719),23),
 'DFTable':camera('299 • 茶具',(-106.163,1714.63,7.657),(-108.076,1713.196,7.263),31),
 'DFTea':camera('295 • 休息室 · 热餐区',(-102.714,1712.289,7.873),(-103.982,1709.282,8.102),22),
 'DFTray':camera('296 • 休息室 · 餐台',(-101.012,1711.215,7.89),(-102.412,1709.838,7.793),25),
 'DFDining':camera('297 • 休息室 · 茶盏',(-109.516,1715.18,7.53),(-106.631,1712.851,7.477),28),
 'Green':camera('291 • 绿色出租车',(149.918,1469.84,7.534),(145.787,1476.25,7.169),38),
 'Lamp':camera('292 • T1 · 城市出租车',(142.919,1471.411,7.643),(146.232,1476.685,7.25),35),
 'Draw':camera('293 • T2 · 到港车流',(279.572,384.11,9.837),(267.419,397.371,10.421),35),
 'Moving':camera('294 • T1 送客',(150.446,1455.26,7.576),(143.411,1481.628,8.054),46),
 'Curb1':camera('284 • T1 · 落客车道',(149.94,1405.236,7.877),(142.684,1421.47,8.263),35),
 'Curb1D':camera('285 • T1 · 进港高架',(165.81,1646.223,18.538),(141.985,1560.28,10.386),39),
 'High2':camera('286 • T2 · 高架车流',(288.235,371.954,10.114),(267.117,405.627,11.117),42),
 'North2':camera('287 • T2 · 机场高速匝道',(330.79,922.419,51.215),(268.,684.,11.787),36),
 'High1':camera('288 • T1 · 送客',(150.914,1471.512,9.214),(141.739,1481.968,8.237),36),
 'Flyover':camera('289 • T1 · 高架连接线',(196.441,1223.41,36.162),(150.49,1221.326,6.361),28),
 'Via2':camera('290 • T2 · 分流',(302.171,76.398,35.125),(253.862,189.72,9.845),34),
 'DFStore':camera('281 • A · 美妆区',(-99.184,1724.024,8.149),(-96.761,1733.966,8.292),24),
 'DFEntire':camera('282 • A · 连廊',(-109,1720.96,8.8),(-102,1733.66,8.225),21),
 'DFHot':camera('283 • 头等舱热餐',(-99.17,1713.51,7.942),(-105.35,1710.5,7.76),24),
 'DFEntry':camera('272 • A国际出发 · 免税店',(-99.79,1728.623,7.849),(-95.91,1735.927,8.332),19),
 'DFDior':camera('273 • Fragrance',(-90.798,1732.118,7.91),(-88.741,1738.896,8.13),24),
 'DFBeauty':camera('274 • 化妆品区',(-99.555,1734.942,7.816),(-102.11,1740.691,8.127),21),
 'DFStyle':camera('275 • A指廊',(-72.842,1729.21,7.976),(-105.742,1731.928,8.346),31),
 'DFCash':camera('276 • A-S-1',(-24.123,1731.342,7.914),(-20.48,1737.012,7.886),32),
 'DFLocal':camera('277 • 巴蜀特产',(-14.32,1727.977,7.903),(-10.865,1733.641,8.31),22),
 'DFWine':camera('278 • 头等舱休息室',(-101.78,1723.04,7.935),(-98.662,1716.29,8.079),21),
 'DFSeats':camera('279 • Lounge',(-95.876,1716.44,7.711),(-91.985,1711.472,7.619),23),
 'DFSpirit':camera('280 • 地方礼品',(-119.927,1732.247,7.898),(-126.338,1738.141,7.695),26),
 'Airline':camera('267 • 四川航空大厦',(1192.012,904.88,10.19),(1268.98,842.49,23.194),31),
 'SCAL':camera('268 • HQ at blue hour',(1188.15,916.84,18.45),(1269.63,843.83,23.51),41),
 'SCALRoof':camera('269 • Roofline',(1200.92,855.19,66.54),(1272.41,845.59,26.34),28),
 'Guide':camera('263 • Centreline',(4.329,1485.337,4.126),(3.84,1461.84,5.585),66),
 'Display109':camera('264 • Approach',(8.518,1478.437,3.569),(3.833,1461.87,5.488),84),
 'See109':camera('265 • Gate guidance',(3.912,1484.814,4.26),(7.843,1460.533,5.289),28),
 'IntClaim':camera('250 • T1 international',(70.963,1510.957,1.681),(84.277,1518.007,2.163),25),
 'IntCases':camera('251 • Belt two',(75.312,1513.994,1.477),(80.412,1517.735,1.785),23),
 'Domestic5':camera('252 • T1 domestic five',(96.788,1391.732,1.643),(86.379,1384.938,2.161),23),
 'Meet1':camera('253 • Welcome to Chengdu',(119.447,1491.332,1.687),(104.103,1497.79,2.112),23),
 'Meet2':camera('254 • T1 arrivals',(116.319,1332.391,1.695),(110.448,1344.146,1.932),24),
 'Cab6':camera('255 • T1 bus exit',(115.835,1301.271,1.587),(130.331,1299.932,2.445),23),
 'Feng':camera('256 • S3 Leshan',(121.027,1316.767,1.686),(112.933,1318.122,2.036),15.8),
 'FengDine':camera('257 • Bentwood seats',(113.642,1320.693,1.587),(107.087,1318.851,1.676),21),
 'FengStall':camera('258 • Takeaway',(114.541,1311.735,1.551),(109.885,1313.62,1.692),23),
 'MilkTea':camera('259 • S5 tea',(116.833,1393.463,1.611),(109.772,1396.381,2.027),24),
 'Family':camera('260 • S8',(115.698,1400.844,1.63),(109.628,1404.393,1.897),19),
 'SouthK':camera('261 • S2',(110.891,1268.968,1.699),(117.163,1264.913,1.941),20),
 'Rental':camera('262 • Rental cars',(114.63,1349.71,1.697),(107.92,1354.19,1.759),21),
 'Overview':camera('01 • CTU',(-1090,-685,913),(50,658,0),38),
 'T2':camera('02 • Terminal 2',(-380,-275,350),(100,323,0),36),
 'Ramp':camera('03 • E gates',(-145,216,7),(49,391,8),39),
 'Checkin':camera('04 • T2 check-in',(230,333,10.2),(208,389,15.6),22),
 'Wave':camera('05 • T1 departures',(111,1323,8.08),(86,1394,13.13),22),
 'Curb':camera('06 • Departures',(267,107,10.1),(242,176,19),22),
 'F176':camera('08 • F176',(477,-33,8.3),(335,8,13.3),49),
 'Ewing':camera('09 • Resurfaced E',(-163,309,7),(-34,380,11.6),43),
 'B112':camera('10 • B112',(-119,1414.5,7.98),(-151,1414.5,10.2),27),
 'Bcheck':camera('11 • Domestic B',(127.1,1414.5,8.02),(58,1414.5,13.55),22),
 'Tea':camera('12 • Spring',(106.6,1378.24,8.12),(119.2,1371.6,11.16),22),
 'Info':camera('15 • Information',(103.66,1443.33,7.93),(103.65,1454.6,10.02),22),
 'S':camera('13 • CTU S',(227,218,10.2),(208,240,12),27),
 'Einside':camera('14 • E domestic',(90,382.2,10.16),(-40,375,15.8),26),
 'Bag':camera('16 • Arrivals',(212.3,306.9,1.69),(188,319.1,2.31),22),
 'Link':camera('17 • Transfer',(82.46,832.3,8.02),(83.8,876,9.1),21),
 'Gate':camera('18 • Ramp arrivals',(-401,149.5,11.5),(13,388,25.8),55),
 'Tower':camera('19 • South Tower',(525,-45,34.79),(180,143,32.1),47),
 'T1Walk':camera('20 • Departures',(99.46,1367.5,7.98),(91.2,1426,11.71),20),
 'T1Door':camera('21 • Entry',(137.72,1414.5,8.12),(86,1414.5,12.4),23),
 'Drop':camera('22 • Bag drop',(100,1511.82,8.02),(83.5,1531.19,9.66),24),
 'T1Arr':camera('23 • Arrival gallery',(63.35,1399,1.8),(60,1452,2.77),21),
 'T2Arr':camera('24 • Terminal 2 ground floor',(220,376,1.75),(241.1,384.42,2.68),20),
 'T2DE':camera('25 • Departure lobby',(188,377.2,10.07),(149,378,13.71),22),
 'Kiosk':camera('26 • T1 counters',(103.1,1341.76,7.99),(118,1353,9.04),23),
 'Bscreen':camera('27 • Art screen',(16.3,1414.26,8.04),(42.33,1414.5,11.58),24),
 'B109':camera('28 • Gate 109',(-14.44,1414.97,7.98),(51.04,1413.74,10.81),25),
 'T1Down':camera('29 • T1 claim stairs',(60.46,1387.32,8.02),(60.4,1370,7.78),21),
 'Blook':camera('30 • Pier B',(-98.17,1413.9,8.01),(21,1414.42,13.74),26),
 'Reclaim':camera('31 • Carousel 5',(72.62,1441.19,1.71),(89,1451.8,2.35),24),
 'T1City':camera('32 • Arrivals',(116.8,1429.51,1.71),(117.9,1492,3.06),23),
 'T1Esc':camera('33 • Baggage escalator',(60.52,1371.8,4.04),(62.21,1358.91,1.9),20),
 'Metro':camera('34 • T2 elevators',(232.94,409.21,1.65),(236.19,421.43,2.91),25),
 'Gstand':camera('35 • Gate 176',(454,-22,5.13),(381,-3.2,11.26),32),
 'Spine':camera('36 • D and E',(65,335,5.55),(73,521,11.73),29),
 'Drive':camera('37 • Curb canopy',(318,83,13.12),(263,263,17.26),33),
 'Apron':camera('38 • Gate 144',(-17,447.93,5.15),(3.44,398,8.41),30),
 'Crown':camera('39 • Tower from apron',(445,-69,13.66),(238,87,48.91),44),
 'Taxi':camera('40 • Taxi rank',(258.64,250.2,10.13),(247.12,289,13.26),23),
 'Entry2':camera('41 • Door 11',(260,383.7,10.3),(244,378,11.61),20),
 'T1land':camera('42 • Terminal 1 street',(174,1308,2.08),(143,1426,6.92),18),
 'Command':camera('43 • T2 from west',(-184,173,84),(140,437,19),31),
 'Queue109':camera('44 • Boarding door 109',(1.25,1417.78,7.99),(5.45,1431.15,8.77),27),
 'Queue176':camera('45 • End window 176',(366.47,-4.69,10.1),(383.1,-8.47,11.35),24),
 'GateD':camera('46 • Lounge D',(24,762.2,9.97),(-53,759,12.91),28),
 'Queue131':camera('47 • Gate 131',(-42.14,761.22,10.01),(-52.1,779.91,11.68),25),
 'Work':camera('48 • Charging benches',(-25.5,1729.53,7.99),(-11.1,1738.34,8.46),25),
 'T2Rows':camera('49 • T2 gate lounge',(-23.8,372.5,10.06),(20.2,359,10.75),25),
 'Bside':camera('50 • Gate B110',(-88.04,1418.67,7.98),(-63.44,1425.7,8.74),24),
 'Counter':camera('51 • Ba Shan Shu Shui',(-130.42,1412.66,7.99),(-143.01,1416.33,9.88),24),
 'Cend':camera('52 • C lounge',(-130.46,1119.69,8.02),(-144,1122.38,10.46),22),
 'Shu':camera('53 • Gilt reliefs',(-115.23,1119.8,8.04),(-135.52,1120,12.94),24),
 'SilkHall':camera('247 • After landing',(59.867,1710.421,1.557),(58.937,1697.139,1.761),23),
 'SilkLogo':camera('248 • Arrival embroidery',(57.467,1731.814,1.591),(62.722,1724.483,1.569),24),
 'SilkGown':camera('249 • Dress showcase',(58.946,1592.984,1.693),(61.827,1595.66,1.502),20),
 'Cloud':camera('54 • C • 121 to 123',(-143.19,1119.06,8.16),(-126.2,1120,14.86),21),
 'Art':camera('55 • Art corridor',(59.11,1137.57,1.681),(57.06,1156.47,2.034),21),
 'River':camera('56 • Moving walkway',(58.88,1186.86,1.696),(55.4,1191.17,1.991),22),
 'Walkway':camera('57 • Sichuan paintings',(56.49,1182.12,1.859),(56.69,1200.17,2.034),22),
 'Ad':camera('58 • B display',(-97,1414.69,8.03),(-75.25,1414.5,10.93),27),
 'Shelf':camera('59 • Sichuan tea',(13.64,1419.57,8.03),(19.77,1423.91,8.61),22),
 'Panda':camera('60 • B display front',(26.49,1414.5,8.01),(42.49,1414.5,12.43),25),
 'FlightBook':camera('61 • Flying books',(109.5,1482.6,7.95),(121.8,1490,8.68),23),
 'Souvenir':camera('62 • Sichuan gifts',(14.5,1412.8,8.03),(23,1425.6,8.56),22),
 'PandaShop':camera('63 • Panda life',(32.7,1413.4,8.05),(35.6,1403.2,8.5),25),
 'BookIn':camera('64 • Bookshop aisle',(119.4,1490.8,7.9),(125.5,1489.3,7.65),19),
 'Market13':camera('65 • Food market',(218.45,159.6,11.26),(237.2,141.7,11.35),27),
 'Diner':camera('66 • Food island',(231.7,149.1,10.17),(238.4,141.5,10.19),21),
 'Coffee':camera('67 • 141 coffee',(134.9,547.6,10.09),(146.96,553.07,10.43),25),
 'Panda141':camera('68 • Panda gifts',(136.1,541.8,10.0),(145.4,536.78,10.5),23),
 'B112Coffee':camera('69 • Coffee bar by 112',(-130.353,1414.936,7.993),(-139.001,1418.681,8.697),26),
 'B112Glass':camera('155 • Cake counter',(-135.628,1419.781,7.813),(-138.048,1417.668,7.732),25),
 'B112Sign':camera('156 • B directional',(-101.113,1414.673,8.034),(-118.461,1414.5,10.733),26),
 'B112Tree':camera('157 • Timber bench',(-129.364,1411.472,7.721),(-136.084,1413.847,8.712),24),
 'BookDetail':camera('70 • Travel books',(117.4,1496.71,7.922),(122.07,1493.53,7.54),32),
 'Plush':camera('71 • Gifts by the gate',(143.31,537.35,9.982),(145.96,539.81,9.78),36),
 'Satellite':camera('72 • Satellite gates',satplan.world(66.37,4.94,1.459),satplan.world(36,8.06,1.797),33),
 'SatApron':camera('73 • Shuttle station',satplan.world(-124,95,3.62),satplan.world(-20,6,3.87),36),
 'SatEntry':camera('74 • Transfer concourse',satplan.world(-67.94,8.49,1.82),satplan.world(-52,9.61,2.05),21),
 'SatGate':camera('75 • Gate fifty six',satplan.world(51.46,8.924,1.847),satplan.world(57.48,13.471,2.388),22),
 'SatMarket':camera('76 • Shuttle concessions',satplan.world(-6.17,-13.88,1.862),satplan.world(-3.404,-17.488,2.207),18),
 'Sichuan':camera('77 • Maintenance north',(-208.83,2388.77,6.81),(-42,2491.33,11.33),42),
 'EastDoor':camera('78 • East heavy maintenance',(1263,-948,5.57),(1381,-1036,14.896),34),
 'WestRamp':camera('79 • West hangars',(-782,430,83),(-1121,754,10),39),
 'MRO':camera('80 • Service gallery',(-126.81,2531.62,3.28),(-52,2513.61,10.008),25),
 'Truss':camera('81 • Workshop structure',(-53.6,2504.51,2.86),(-32,2532.53,11.01),21),
 'Cargo':camera('82 • International cargo',(276,-802,13),(123,-890,7.72),38),
 'Load':camera('83 • Dock 15',(38.26,-873.98,1.954),(30,-886.97,2.59),27),
 'Tug':camera('84 • Tug and dollies',(236.81,-871.16,1.63),(225.86,-877.91,1.413),33),
 'Truck':camera('85 • Freight depot',(135,-1034.91,4.312),(55,-984,6.23),31),
 'RampCargo':camera('86 • Apron 3 cargo',(-54,-781,23.7),(-40,-891.17,3.367),39),
 'SF':camera('87 • Express ramp',(1780.65,-2127.1,299.374),(1475,-1852,5.74),41),
 'Freighter':camera('88 • Ramp 5',(1141,-1642,66.446),(1407,-1802,13.4),35),
 'Sort':camera('89 • Sorting centre',(1304,-1910,5.105),(1390,-1820,16.412),28),
 'Tugs':camera('90 • Cargo train',(236.61,-867.72,2.196),(223.84,-878.36,1.31),36),
 'Skybridge':camera('91 • Airbridge apron',(3.65,1481.1,5.22),(12.4,1440.4,8.56),31),
 'Link109':camera('92 • Link 109',(7.4,1441.16,6.243),(19.11,1457.56,5.96),21),
 'GateExit':camera('93 • Boarding house',(4.4,1427.1,7.96),(4.46,1433,7.11),25),
 'Lobby109':camera('109 • Entrance',(7.25,1415.73,8.02),(5,1430.2,8.56),26),
 'Pier109':camera('109 • Concourse',(32.97,1414.79,7.98),(0,1414.6,9.58),25),
 'Airside109':camera('94 • CTU telescoping bridge',(34.73,1488.47,5.12),(16.89,1462.36,5.86),34),
 'Cab':camera('95 • Pilot view',(5.33,1472.64,5.324),(14.41,1470.77,5.215),27),
 'BridgeSide':camera('96 • Bridge mechanics',(28.46,1479.13,3.612),(17.36,1468.12,3.863),27),
 'Gates':camera('97 • Row B',(-90.1,1505.2,46.64),(-30.2,1449.56,5.32),32),
 'Docked':camera('98 • Sill test',(1.483,1464.58,5.11),(12.74,1471.77,4.155),23),
 'PBBFront':camera('99 • 109 apron-side',(4.11,1476.91,5.668),(16.92,1467.68,4.266),27),
 'PBBLong':camera('100 • Deployed bridge',(-7.387,1464.19,4.544),(13.88,1470.07,5.35),29),
 'PBBGround':camera('101 • On the ramp',(7.374,1482.667,1.913),(15.573,1467.96,4.989),29),
 'Apron109':camera('102 • Bridge parking pocket',(-14.22,1495.68,12.43),(10.21,1465.231,4.02),34),
 'Stop109':camera('103 • Stand 109',(2.97,1511.22,6.611),(4.27,1476.29,3.781),33),
 'RampB':camera('104 • Stand row B',(62.34,1516.38,59.234),(-5.24,1478.56,0),31),
 'RampSouth':camera('105 • G and 300s',(639.24,-197.45,128.71),(156.21,-254.7,1),38),
 'BridgeGlow':camera('106 • Night ramp',(-15.374,1499.261,8.042),(11.211,1464.316,5.18),32),
 'BShort':camera('107 • B holdroom apron',(-78.87,1490.74,7.015),(-46.0,1438.61,5.74),41),
 'Shuttle154':camera('108 • Transfer from 154',(134.6,263.938,10.147),(130.12,271.456,10.319),21),
 'ShuttleHall':camera('109 • Satellite shuttle stop',(131.82,287.16,1.783),(121.98,294.854,2.163),23),
 'ShuttleFloor':camera('110 • Transfer to gates 50-56',(129.035,275.22,7.824),(129.023,287.162,2.532),25),
 'ShuttleApron':camera('111 • Bus bay',(94.16,312.94,3.117),(122.51,292.84,3.744),32),
 'Stand37':camera('137 • Service alignment F',(33.924,-39.17,3.551),(20.418,-26.817,2.258),28),
 'From37':camera('138 • Board bus 37',(20.193,-13.473,1.726),(20.418,-27.318,1.636),25),
 'Crew39':camera('139 • Curb at 39',(200.463,-39.27,3.581),(214.502,-26.66,2.704),28),
 'CrewB':camera('140 • B remote apron',(-31.77,1450.45,5.099),(-51.831,1438.821,2.902),24),
 'CrewC':camera('141 • Shuttle bus boarding C',(8.974,1089.32,2.041),(20.331,1096.1,2.011),23),
 'CrewSat':camera('142 • South transfer',(426.84,-1803.31,3.677),(453.312,-1786.28,2.122),27),
 'Ebus':camera('130 • Transfer concourse E',(43.334,378.33,1.653),(26.749,383.264,2.056),25),
 'Fbus':camera('131 • Transfer concourse F',(47.18,-1.701,1.712),(30.346,4.666,1.869),27),
 'Gbus':camera('132 • East boarding doors',(367.833,.19,1.696),(381.62,1.223,2.051),23),
 'G42':camera('133 • Apron view of 42–45',(410.52,1.52,3.104),(382,2.25,3.304),23),
 'F37':camera('134 • Remote 37',(19.666,-10.337,1.668),(20.498,-19.33,1.968),24),
 'Gcon':camera('135 • At the travelator',(228.95,1.11,1.646),(317.13,1.138,3.505),33),
 'EGifts':camera('136 • Regional market E',(22.355,382.226,1.636),(7.534,388.77,2.046),30),
 'Gate26':camera('127 • Approach from C',(26.278,1111.363,1.666),(14.89,1106.364,1.872),24),
 'Bashu':camera('128 • Bashu Gifts',(-61.561,1417.056,1.574),(-65.91,1428.161,1.854),26),
 'AboveB':camera('129 • Upper B wayfinding',(-64.583,1412.168,8.02),(-50.737,1410.74,8.218),27),
 'RemoteB':camera('120 • Remote gates 22–24',(-41.318,1416.355,1.665),(-57.627,1424.631,1.769),25),
 'RemoteC':camera('121 • Gates 25 and 26',(30.88,1111.55,1.668),(8.75,1112.4,1.913),26),
 'BusFood':camera('122 • Hualin at 26',(17.961,1108.33,1.718),(7.682,1109.396,2.022),25),
 'Bus24':camera('123 • T1 boarding by bus',(-46.89,1405.591,1.72),(-51.875,1397.1,1.784),24),
 'Bus25':camera('124 • Boarding gate 25',(11.412,1122.06,1.701),(11.504,1136.785,2.056),31),
 'BusBStair':camera('125 • Upper approach B',(-59.99,1412.19,7.99),(-46.43,1410.01,7.92),26),
 'BusCStair':camera('126 • Upper approach C',(51.878,1118.547,8.061),(39.41,1114.773,7.767),24),
 'Snacks':camera('117 • Chengdu street food',(214.32,598.17,11.935),(215,621.46,11.32),26),
 'SnacksIn':camera('118 • Specialty counters',(215.348,610.71,10.048),(211.024,620.93,11.231),26),
 'SnacksAir':camera('119 • Dining upper landing',(224.551,603.568,13.77),(211.041,620.34,11.043),28),
 'Noodle':camera('114 • Shibati at 170',(157.98,-1.58,10.044),(157.94,-8.65,10.572),28),
 'NoodleSide':camera('115 • Shibati counter',(160.22,-4.54,10.027),(157.773,-9.68,10.062),26),
 'NoodleIn':camera('116 • Shibati seating',(158.536,-7.66,10.005),(158.581,-13.5,9.867),24),
 'Leshan':camera('112 • Leshan at 117',(17.26,1415.5,8.022),(20.98,1405.542,8.42),25),
 'LeshanMenu':camera('113 • Sichuan food service',(20.34,1406.7,7.92),(24.56,1401.61,7.713),27),
 'Hong':camera('137 • T1 wonton house',(106.46,1281.806,8.042),(119.72,1282.204,8.072),23),
 'Wonton':camera('138 • Open kitchen',(118.844,1282.164,7.961),(123.168,1277.49,8.064),25),
 'Teahouse':camera('139 • Corner by the windows',(120.202,1287.549,7.612),(128.323,1280.783,7.871),22),
 'UMAll':camera('140 • Upper food gallery',(197.747,437.56,24.74),(163.346,471.52,13.624),26),
 'UMTop':camera('141 • Upper level',(175.078,448.708,16.306),(171.526,462.576,16.813),23),
 'UMKFC':camera('142 • Fried chicken',(180.587,460.482,16.41),(167.313,460.384,16.856),21),
 'UMBar':camera('143 • Upper bar',(169.863,466.047,16.101),(166.976,480.551,16.287),22),
 'UMRice':camera('144 • Yunnan rice noodles',(165.134,498.221,16.31),(174.967,498.783,16.832),17),
 'UMNoodle':camera('145 • Noodles 4F',(169.593,511.918,16.26),(175.34,515.012,16.316),23),
 'UMEsc':camera('146 • Food court upstairs',(178.167,461.22,10.166),(179.817,474.916,13.167),23),
 'UMInside':camera('147 • Gallery upper foyer',(165.238,486.853,16.316),(167.621,501.765,16.965),22),
 'MStand':camera('148 • M Stand',(11.004,1121.742,7.946),(10.598,1110.024,8.512),30),
 'MCorner':camera('149 • 118 terrace',(3.133,1116.981,7.921),(10.071,1110.217,8.336),24),
 'At118':camera('150 • Boarding at C',(-18.369,1120.17,7.981),(16.342,1120.001,8.881),25),
 'Mac154':camera('151 • Cafe facing 154',(142.179,248.637,10.113),(132.433,248.431,10.625),23),
 'MacView':camera('152 • View through 154',(133.228,249.052,10.086),(124.641,244.137,9.975),24),
 'MacPass':camera('153 • Service side 154',(132.45,248.02,10.136),(129.732,253.911,10.047),24),
 'Mac118':camera('154 • Window dining C',(-12.134,1123.083,7.973),(-12.032,1132.243,8.463),18),
 'Paris':camera('158 • T1 bakery',(24.526,1120.341,7.996),(21.531,1111.166,8.628),22),
 'Loaves':camera('159 • Bread display',(22.347,1111.162,7.961),(21.169,1105.145,7.892),22),
 'PBDetail':camera('160 • Counter close-up',(20.629,1112.76,7.843),(18.674,1109.829,7.712),26),
 'Fish':camera('161 • T1 dining by 118',(28.524,1117.273,7.988),(32.301,1109.684,8.252),23),
 'By118':camera('162 • 118 shopping gallery',(14.888,1116.155,7.936),(24.576,1111.587,8.306),24),
 'Chuan':camera('163 • Sichuan dinner',(30.696,1111.478,7.921),(34.638,1105.243,7.682),21),
 'Cbar':camera('164 • C espresso terrace',(-135.582,1120.176,7.911),(-143.937,1122.38,8.692),27),
 'Hotel':camera('165 • Airport hotel',(338.42,999.241,12.258),(419.022,1076.006,17.081),32),
 'HotelCurb':camera('166 • Hotel canopy',(362.881,1092.749,2.651),(402.954,1088.14,7.988),28),
 'HotelAerial':camera('167 • Air hotel and T1',(297.711,1188.799,87.245),(416.988,1088.162,14.737),37),
 'HotelT1':camera('168 • Looking towards T1',(559.735,985.322,104.721),(188.025,1359.401,7.252),38),
 'Welcome':camera('169 • T1 PA listening point',(112.672,1414.523,8.014),(78.079,1414.532,11.922),25),
 'CListen':camera('170 • T1 gate 118 coffee counter',(11.126,1115.236,7.983),(10.728,1112.489,7.761),23),
 'GListen':camera('171 • G concourse announcement',(255.634,1.17,10.098),(306.68,1.423,12.698),25),
 'Line10':camera('189 • T1 D entrance',(190.077,1450.947,1.86),(197.231,1461.143,2.718),24),
 'Boulevard1':camera('190 • T1 paths',(292.663,1424.76,8.735),(164.957,1415.117,7.987),37),
 'Square1':camera('191 • T1 arrival forecourt',(254.816,1346.491,68.871),(184.246,1421.411,4.163),30),
 'ExitC':camera('183 • T2 metro C',(384.419,432.161,2.065),(398.617,448.78,3.038),32),
 'ExitD':camera('184 • T2 metro D',(405.89,333.89,1.891),(398.971,323.016,2.621),23),
 'Line30':camera('185 • Line 30 forecourt',(432.21,390.843,1.742),(469.22,381.624,2.501),31),
 'ParkLeaf':camera('186 • T2 public garden',(524.46,390.213,128.64),(416.252,382.758,1.284),29),
 'Traffic2':camera('187 • Interchange canopy view',(454.442,382.313,8.116),(261.918,382.694,9.663),35),
 'Bench2':camera('188 • Plaza promenade',(414.246,364.151,1.67),(405.58,393.118,2.714),27),
 'NorthRank':camera('204 • T2 taxi staging',(522.166,840.259,84.945),(347.38,813.158,1.601),31),
 'Bowl':camera('205 • Taxi service counter',(421.954,789.032,1.807),(431.379,792.699,2.303),34),
 'Stop':camera('206 • T1 ground mobility',(186.117,1224.542,7.962),(204.15,1277.172,2.019),43),
 'Roof2':camera('207 • South service buildings',(629.336,59.367,81.392),(423.17,239.142,1.419),35),
 'Coach':camera('208 • T2 bus pick up',(303.88,767.413,42.837),(366.232,652.192,3.116),33),
 'RankDrive':camera('209 • Taxi queue',(382.85,825.981,2.116),(310.132,815.802,1.817),37),
 'CabFood':camera('210 • Shift break',(426.933,792.077,1.655),(431.374,792.146,1.949),21),
 'Basket':camera('222 • Baggage carts',(168.932,318.354,1.438),(175.648,314.588,1.854),24),
 'Facing20':camera('223 • North from the bend',(183.138,288.53,1.66),(196.481,298.374,1.839),24),
 'Belt21':camera('216 • Baggage reclaim 21',(179.886,280.142,1.689),(194.018,273.321,2.785),26),
 'Belt10':camera('217 • Return 10',(211.756,554.145,1.761),(199.593,547.9,1.979),23),
 'BeltL':camera('218 • Oversize 20',(181.374,283.632,3.87),(196.925,298.344,1.42),21),
 'Trolleys':camera('219 • Collect a trolley',(167.422,312.276,1.695),(177.719,308.618,1.883),26),
 'Slats':camera('220 • Inclined plates',(193.712,267.73,1.521),(196.645,270.484,.889),31),
 'BeltWall':camera('221 • Campaign',(212.248,268.325,1.751),(204.263,274.618,2.466),26),
 'NoodleL1':camera('229 • S2 / Wang Ji counter',(226.807,375.572,1.669),(219.952,378.129,1.833),21),
 'Wangji':camera('230 • S2 / dining',(222.052,373.893,1.568),(218.491,369.766,1.359),21),
 'Travel04':camera('234 • Ground transportation',(230.467,441.257,1.718),(219.435,440.098,2.128),29),
 'Lemo':camera('235 • Chairs',(225.213,419.423,1.673),(219.885,424.928,1.442),25),
 'Relax':camera('236 • Rest',(226.416,426.368,1.719),(219.37,424.233,2.237),22),
 'SilkHall':camera('247 • After landing',(59.867,1710.421,1.557),(58.937,1697.139,1.761),23),
 'SilkLogo':camera('248 • Arrival embroidery',(57.467,1731.814,1.591),(62.722,1724.483,1.569),24),
 'SilkGown':camera('249 • Dress showcase',(58.946,1592.984,1.693),(61.827,1595.66,1.502),20),
 'Cloud':camera('238 • Shu brocade / entrance',(57.554,1731.465,1.049),(61.574,1720.746,1.368),20),
 'T1Weave':camera('245 • Golden textile',(57.06,1710.761,1.602),(59.518,1698.128,1.692),25),
 'Textile':camera('246 • Brocade',(56.87,1706.407,1.678),(62.292,1701.689,1.646),28),
 'Cloth':camera('239 • Golden silk textile',(59.272,1708.234,1.573),(59.141,1683.522,1.522),21),
 'Loom':camera('240 • Old loom',(56.512,1620.539,1.631),(62.344,1616.918,1.525),23),
 'Silk':camera('241 • Contemporary garments',(56.182,1592.492,1.373),(61.914,1594.759,1.449),21),
 'Dress':camera('242 • Brocade gowns',(57.867,1592.289,1.43),(61.738,1593.481,1.294),32),
 'Woven':camera('243 • T1 arrivals walk',(59.704,1709.996,1.619),(59.838,1694.566,1.641),22),
 'AHistory':camera('244 • Ink and thread',(58.021,1637.544,1.574),(62.32,1637.222,1.576),21),
 'Noodles':camera('237 • S2 counter',(230.414,382.114,1.636),(218.724,378.353,2.426),25),
 'AtB':camera('231 • Door B towards A',(226.752,356.347,1.69),(228.158,382.93,2.113),24),
 'AtA':camera('232 • Door A towards B',(229.117,398.341,1.697),(227.079,376.201,2.374),26),
 'Mart':camera('233 • S9',(223.87,320.674,1.596),(219.169,322.012,1.495),21),
 'Order04':camera('224 • Arrivals 04 counter',(221.63,539.113,1.596),(219.335,532.07,1.746),24),
 'Door04':camera('225 • Arrivals fast food',(233.01,531.326,1.703),(222.85,533.476,2.001),24),
 'Cake04':camera('226 • Cabinet',(221.118,539.615,1.544),(219.827,537.55,1.341),30),
 'Seats04':camera('228 • S4 Lounge',(220.762,543.324,1.522),(219.176,535.431,1.602),25),
 'QuickB':camera('227 • Express kiosk',(225.041,371.48,1.68),(233.665,372.231,1.922),30),
 'ExitA':camera('212 • Public exit A',(232.728,392.047,1.701),(242.272,391.246,2.219),29),
 'ExitB':camera('213 • T2 public exit B',(233.792,363.517,1.73),(242.29,364.223,2.162),26),
 'DoorWatch':camera('214 • T2 watch LED',(235.421,362.446,1.618),(242.674,366.112,2.426),33),
 'Arrival04':camera('215 • T2 claim to arrivals',(199.739,485.784,1.718),(214.294,482.122,2.55),29),
 'TaxiSee':camera('202 • Shuangliu pick-up',(286.081,402.257,1.789),(278.019,442.938,2.163),33),
 'TaxiWelcome':camera('203 • Chengdu taxis',(247.218,420.417,1.713),(251.039,440.558,2.233),30),
 'Taxi2':camera('197 • T2 taxi queue',(287.146,367.318,1.805),(273.556,320.295,2.346),28),
 'TaxiFront':camera('198 • T2 cab rank',(252.723,322.148,1.774),(253.211,350.216,2.059),27),
 'Taxi1':camera('199 • T1 cab rank',(137.183,1249.618,1.777),(139.439,1277.121,2.334),26),
 'TaxiRide':camera('200 • T2 arrivals',(286.077,437.856,1.742),(271.675,402.319,1.838),31),
 'Curb2':camera('201 • T2 arrivals canopy',(292.649,320.686,1.716),(245.114,320.868,2.331),24),
 'Pout':camera('192 • Exit lanes',(507.996,374.898,2.218),(553.849,379.388,3.316),42),
 'Pin':camera('193 • T2 parking entrance',(565.971,594.691,3.804),(529.089,585.347,3.729),36),
 'Haven':camera('194 • T2 garden aerial',(644.571,528.981,143.423),(376.765,420.493,1.689),32),
 'GateP1':camera('195 • T1 exit',(271.669,1255.195,2.498),(310.259,1260.326,3.426),32),
 'Forepark':camera('196 • T1 looking north',(324.753,1142.569,119.443),(220.774,1438.218,4.785),31),
 'DriveIn':camera('189 • T2 drop and ride',(561.91,710.916,55.087),(374.73,458.685,1.66),36),
 'ParkA':camera('190 • T1 parking',(307.46,1608.856,82.294),(185.46,1458.281,3.059),30),
 'Charge':camera('191 • Electric parking',(551.251,674.492,2.436),(514.388,677.92,1.355),36),
 'Front2':camera('178 • T2 public plaza / facing terminal',(425.427,382.15,1.783),(243.67,379.371,14.223),26),
 'Plaza2':camera('179 • T2 forecourt',(613.77,386.45,272.73),(333.402,382.5,2.28),26),
 'Plaza1':camera('180 • T1 forecourt',(407.67,1511.33,145.5),(212.42,1416.5,3.92),27),
 'P1D':camera('181 • T1 D pick-up',(220.214,1297.65,2.1),(231.205,1273.01,2.29),28),
 'PlazaTop':camera('182 • T2 gardens',(367.57,282.43,67.87),(439.52,383.12,4.9),30),
 'Walk109':camera('172 • Stand survey',(25.753,1454.492,8.394),(5.314,1488.814,4.225),26),
 'Bird109':camera('173 • PBB 109',(-23.539,1455.469,13.671),(7.664,1486.652,4.394),27),
 'Hood109':camera('174 • Cabin sill',(13.566,1486.428,5.418),(5.933,1479.952,4.366),29),
 'Park109':camera('175 • GSE perspective',(27.845,1482.667,3.814),(4.74,1481.163,4.321),33),
 'Reach109':camera('176 • Bridge reach',(27.642,1486.617,16.09),(10.644,1473.899,4.023),30),
 'Nose109':camera('177 • Nose station',(-7.281,1464.772,3.642),(4.313,1478.493,4.009),26),
 'D132':camera('310 • T2 132 · 转台与固定段',(-111,804,17.8),(-83,768,6.2),34),
 'Side132':camera('311 • T2 132 · 登机通道',(-92,754,8.7),(-77,774,6.4),34),
 'Roof132':camera('312 • D 指廊全景',(-173,793,141),(3,755,0),29),
 'T1':camera('07 • T1',(-325,1890,213),(30,1420,0),32)}
S.camera=cams['Overview']
if 'routes' in args:
 sys.path.insert(0,str(root/'src'))
 from routecheck import test
 test(S)
if 'test' in args:
 bpy.ops.mesh.primitive_plane_add(size=26000,location=(0,0,-.05));bpy.context.object.data.materials.append(material('paving'))
day=S;night=None
if 'night' in args or 'save' in args:
 sys.path.insert(0,str(root/'src'))
 from night import evening
 night=evening(S,rig,root,cams)
if 'save' in args and 'fromgltf' not in args:
 from speakers import setup as audio_scene
 audio_scene(root,S,night)
 for s1 in [S,night]:
  for name1,t1 in [('T1 / T2 • 迎宾广播',6.23),('步道提示',11.72),('候机提醒',20.811),('行李提取',41.91)]:
   s1.timeline_markers.new(name1,frame=1+round(t1*24))
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.clip_end=45000;space.clip_start=.15
   space.region_3d.view_rotation=S.camera.rotation_euler.to_quaternion();space.region_3d.view_distance=1640;space.region_3d.view_location=(55,664,0)
   space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.shading.light='STUDIO';space.shading.show_cavity=True;space.shading.cavity_type='WORLD'
 bpy.ops.file.pack_all();bpy.context.preferences.filepaths.save_version=0
 print('Packed audio:',sum(1 for x in bpy.data.sounds if x.packed_file))
 assert len(bpy.data.sounds)==len({k for row in json.loads((root/'data/soundpoints.json').read_bytes()) for k in row['stems_m']}) and all(x.packed_file for x in bpy.data.sounds)
 bpy.ops.wm.save_as_mainfile(filepath=str(root/'ZUUU.blend'),compress=True)
if 'guidefilm' in args:
 from guide_scene import film
 film(root,day,night,args)
if 'silkfilm' in args:
 from silk_film import film
 film(root,day,night,rig,args)
if 'claimfilm' in args:
 from claim_film import film
 film(root,day,night,rig,args)
if 'dockshow' in args:
 from dockshow import dockshow
 dockshow(root,S,rig,bridges[109],args)
if 'tour' in args:
 from tour import tour
 tour(root,day,night,rig,args)
if 'render' in args:
 pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
 for d in pr.devices:d.use=d.type=='OPTIX'
 S.cycles.device='GPU'
 for setting in args[args.index('render')+1:]:
  cam,width,samples,prefix=setting.split(':')
  S=night if prefix.startswith('Night') else day
  S.cycles.device='GPU'
  if 'atframe' in args:S.frame_set(int(args[args.index('atframe')+1]))
  S.camera=cams[cam];S.render.resolution_x=int(width);S.render.resolution_y=int(width)*9//16;S.cycles.samples=int(samples)
  S.render.filepath=str(root/'views'/(prefix+cam+'.png'));bpy.ops.render.render(write_still=True,scene=S.name)




