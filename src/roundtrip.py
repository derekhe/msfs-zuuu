"""Read the actual intermediate MSFS glTFs back with the stock Blender importer.
Only the texture and buffer paths are resolved because MSFS uses a shared texture directory.
"""
import bpy,json,os
from pathlib import Path
def load_all(root,selection=None):
 report=json.loads((root/'data/export.json').read_text())
 folder=root/'work/roundtrip';folder.mkdir(exist_ok=True)
 scene=bpy.context.scene;scene.render.fps=24
 stats={}
 for group,rec in report.items():
  if selection is not None and not selection(group):continue
  stem='CTU_'+group.replace('-','_')
  src=root/'MSFS/PackageSources/modelLib'/stem
  path=stem+'_LOD0.gltf'
  g=json.loads((src/path).read_bytes())
  for a in g['buffers']:a['uri']=Path(os.path.relpath(src/a['uri'],folder)).as_posix()
  for a in g.get('images',[]):a['uri']=Path(os.path.relpath(src.parent/'texture'/a['uri'],folder)).as_posix()
  fp=folder/path;fp.write_text(json.dumps(g),encoding='utf8')
  before=set(scene.objects)
  bpy.ops.import_scene.gltf(filepath=str(fp),import_pack_images=False,merge_vertices=False,disable_bone_shape=True,guess_original_bind_pose=False)
  triangles=0
  for o in set(scene.objects)-before:
   if not o.parent:
    o.location.x+=rec['center'][0];o.location.y+=rec['center'][1]
   o['Source asset']=group
   if o.type=='MESH':
    triangles+=len(o.data.polygons)
    o.name=group+' · MSFS LOD0'
    for mat in o.data.materials:
     if mat and mat.name.startswith('CTU_walkdeck'):
      # Blender does not provide the ASOBO invisible material extension.
      mat.use_nodes=True
      nt=mat.node_tree;nt.nodes.clear()
      nt.links.new(nt.nodes.new('ShaderNodeBsdfTransparent').outputs[0],nt.nodes.new('ShaderNodeOutputMaterial').inputs[0])
  assert triangles==rec['lods'][0]['triangles'],(group,triangles,rec['lods'][0]['triangles'])
  stats[group]=triangles
 bad=[im.name for im in bpy.data.images if im.source=='FILE' and not im.has_data and not Path(bpy.path.abspath(im.filepath)).is_file()]
 assert not bad,bad
 print('REIMPORTED',len(stats),'glTF models /',sum(stats.values()),'triangles, missing textures',len(bad))
 if selection is None:(root/'data/roundtrip.json').write_text(json.dumps(dict(models=stats,missing=bad),indent=2))

