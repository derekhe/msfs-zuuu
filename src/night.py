"""Linked Blender evening scene. Uses MSFS light anchors, with Cycles-specific exposure."""
import bpy,json,math
from mathutils import Vector
def evening(day,rig,root,cams):
 s=bpy.data.scenes.new('ZUUU  •  Blue hour  |  暮色')
 s.unit_settings.system='METRIC';s.render.engine='CYCLES'
 s.cycles.max_bounces=6;s.cycles.transparent_max_bounces=16;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3
 s.cycles.samples=44;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True;s.cycles.sample_clamp_indirect=8
 s.render.resolution_x=1920;s.render.resolution_y=1080;s.render.resolution_percentage=100
 s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX'
 s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.58
 offices={}
 spec=json.loads((root/'data/materials.json').read_bytes())
 def hq(o):
  twin=o.copy()
  for slot,source in zip(twin.material_slots,o.material_slots):
   if not source.material:continue
   name=source.material.name.split('.')[0].removeprefix('CTU_')
   d=spec.get(name,{})
   if 'nightColor' not in d:continue
   if name not in offices:
    mat=source.material.copy();mat.name=name+' • 灯幕'
    offices[name]=mat
    p=next(n for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    c=d['nightColor']
    p.inputs['Emission Color'].default_value=[(int(c[i:i+2],16)/255)**2.2 for i in [0,2,4]]+[1.]
    p.inputs['Emission Strength'].default_value=d['nightPower']
    bs=next(n for n in source.material.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
    bs.inputs['Emission Strength'].default_value=0.
   slot.link='OBJECT';slot.material=offices[name]
  return twin
 for c in day.collection.children:
  if c.name=='SCAL-HQ':
   nightset=bpy.data.collections.new('SCAL-HQ · 熊猫灯幕');s.collection.children.link(nightset)
   for o in c.objects:nightset.objects.link(hq(o))
  elif c!=rig:s.collection.children.link(c)
 for o in day.collection.objects:
  if o.type=='MESH':s.collection.objects.link(hq(o) if o.get('Source asset')=='SCAL-HQ' else o)
 lights=bpy.data.collections.new('00  |  Evening · 灯光与机位')
 s.collection.children.link(lights)
 for o in rig.objects:
  if o.type=='CAMERA':lights.objects.link(o)
  elif o.type=='LIGHT':
   a=o.copy();a.data=o.data.copy();lights.objects.link(a)
   if a.data.type=='SUN':
    a.data.energy=.31;a.data.color=(.48,.612,1);a.data.angle=.16
   else:a.data.energy*=.46
 w=s.world=bpy.data.worlds.new('Chengdu · after sunset');w.use_nodes=True
 nt=w.node_tree;L=nt.links.new;N=nt.nodes.new
 tc=N('ShaderNodeTexCoord');sep=N('ShaderNodeSeparateXYZ')
 L(tc.outputs['Normal'],sep.inputs[0]);f=N('ShaderNodeMath');f.operation='MULTIPLY_ADD';f.inputs[1].default_value=-2.61;f.inputs[2].default_value=.06
 L(sep.outputs[2],f.inputs[0]);sky=N('ShaderNodeValToRGB')
 r=sky.color_ramp;r.elements[0].color=(.164,.162,.219,1);r.elements[1].color=(.004,.009,.041,1)
 r.elements.new(.18).color=(.051,.074,.156,1);r.elements.new(.52).color=(.012,.026,.087,1)
 L(f.outputs[0],sky.inputs[0]);L(sky.outputs[0],nt.nodes['Background'].inputs[0])
 nt.nodes['Background'].inputs[1].default_value=.551
 def illuminant(loc,watts,color,size):
  d=bpy.data.lights.new('CTU • area lighting','AREA');o=bpy.data.objects.new(d.name,d);lights.objects.link(o)
  d.shape='DISK';d.size=size;d.color=color;d.energy=watts;o.location=loc;o.visible_glossy=False
  return o
 lamps=json.loads((root/'data/lights.json').read_text())
 # Use the same positions for individual uplights when previewing the hotel in isolation.
 for k,v in json.loads((root/'data/area-lights.json').read_text()).items():
  if k in ('Airport-Hotel','SCAL-HQ'):lamps['CTU_'+k.replace('-','_')+'_LOD0']=v
 if (root/'data/plaza.json').exists():
  for g0,q in json.loads((root/'data/plaza.json').read_bytes())['lights'].items():lamps['CTU_'+g0.replace('-','_')+'_LOD0']=q
 for group,L in lamps.items():
  for x,y,z,power in L:
   if group.startswith('CTU_Airport_Hotel'):
    if z>9:
     a=illuminant((x,y,z),224 if z>18 else 750,(1,.513,.173),.811 if z>18 else 1.442)
     a.rotation_euler=Vector((.229 if z>18 else .078,0,1)).to_track_quat('-Z','Y').to_euler()
    else:illuminant((x,y,z-.21),power*34,(1,.753,.481),4.416)
   elif '_Pickup_' in group:illuminant((x,y,z-.47),power*21,(1,.86,.795),9.873)
   elif '_Plaza_' in group or '_Park' in group:
    illuminant((x,y,z-.21),power*(227 if z>15 else 42),(1,.864,.691) if z>6 else (.87,.917,1),5.1 if z>6 else 2.557)
   elif group.startswith('CTU_Satellite') and power!=10:illuminant((x,y,z+.31),401 if power>15 else 393,(.977,.978,1) if power>15 else (1,.87,.54),7.1)
   elif power==10:illuminant((x,y,z),209,(1,.887,.713),4.2)
   elif group.startswith('CTU_Apron_Masts'):
    illuminant((x,y,z-.71),power*241,(1,.792,.554),5.87)
   elif '_Gates_' in group:
    if power==9:illuminant((x,y,z),797,(1,.824,.638),3.78)
    else:illuminant((x,y,z),396,(1,.902,.79),3.92)
   elif group.endswith('_Hall_LOD0'):
    illuminant((x,y,z),power*32,(1,.887,.71),16)
   elif group.startswith(('CTU_MRO','CTU_Cargo')):illuminant((x,y,z-.22),power*48,(.94,.98,1) if power<50 else (1,.862,.61),6)
   elif 'Base' not in group:
    illuminant((x,y,z-1.26),power*49,(1,.874,.712),10)
 for y in range(133,631,32):
  illuminant((258,y,18),1520,(1,.86,.72),11)
 for y in range(1267,1574,26):illuminant((137,y,14),1080,(1,.881,.776),9)
 s.camera=cams['Crown']
 return s

