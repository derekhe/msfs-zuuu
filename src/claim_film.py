"""A walk across the T2 belt hall. Real glTF case animation with the scenery source."""
from movie import setup
SHOTS=[
 ('成都双流 · 到达层','ZUUU    /    T2   •   BLENDER',108,24,(167.914,319.88,1.663),(170.525,318.291,1.595),(175.439,315.18,1.978),(178.539,313.336,2.027),False,0),
 ('21 号转盘','T2    /    BAGGAGE CLAIM',120,26,(179.93,280.26,1.711),(183.86,279.04,1.679),(193.76,273.5,2.533),(192.6,273.605,2.054),False,69),
 ('行李提取中','T2    /    BELT 21',120,32,(186.74,270.84,1.389),(190.211,267.335,1.16),(189.694,272.744,1.087),(191.274,270.971,.914),False,89),
 ('核对行李牌','T2    /    LUGGAGE TAGS',108,38,(194.451,267.711,1.47),(197.215,267.316,1.326),(196.824,270.851,.925),(199.305,270.928,.956),False,4),
 ('长转盘的转弯段','T2    /    BELT 20',102,23,(181.205,284.811,2.583),(184.426,282.865,2.89),(193.13,296.282,1.611),(193.798,295.173,1.371),False,222),
 ('锦江夜色','T2    /    BELT 10',102,26,(211.547,556.181,1.752),(212.235,550.782,1.735),(199.75,547.772,1.888),(199.338,547.953,1.86),False,364),
 ('接机大厅','T2    /    EXIT B',96,25,(232.555,364.078,1.719),(236.992,363.38,1.755),(243.589,364.488,2.302),(242.046,363.684,2.045),False,124),
 ('欢迎来到成都','T2    /    EXIT A   •   DUSK',108,25,(232.73,391.578,1.696),(237.087,393.433,1.677),(242.474,391.146,2.344),(243.51,393.121,1.971),True,234)]
def film(root,day,night,rig,args):setup(root,day,night,rig,args,'claim15',SHOTS,1440,15)
def stage(root,scene):
 import bpy
 from mathutils import Vector
 scene.render.fps=24
 for path in sorted((root/'work/baggage').glob('T2_*.gltf')):
  before=set(scene.objects)
  bpy.ops.import_scene.gltf(filepath=str(path),import_pack_images=False,merge_vertices=False,disable_bone_shape=True,guess_original_bind_pose=False)
  for o in set(scene.objects)-before:
   o['Source asset']=path.stem.replace('_','-')
   if not o.parent:o.location+=Vector((152,378,0))
 from conveyor_view import loop_import
 loop_import(scene)
 scene.frame_set(0)
def sound():
 from soundscape import SR,n,load,save,steps,luggage,peak,fade
 import numpy as np
 from pathlib import Path
 import subprocess
 t=sum(s[2]for s in SHOTS)/24
 assert t==36.
 time=np.arange(n(t))/SR
 # Different send levels for the near belt and PA field in the concourse.
 env=lambda a:np.interp(time,[0.,4.15,5.25,10.,17.7,22.31,27.1,28.78,32.,36.],a)
 left=env([.32,.45,.83,.953,.856,.917,.916,.1,.018,0])
 right=env([.48,.49,.66,.835,.975,.869,.898,.085,.027,0])
 voice=load('claim')[n(39.71):n(39.71+t)]
 base=load('hall')[n(1.1):n(1.1+t)]
 curb=load('curb')[n(6.21):n(6.21+t)]
 roll=luggage(t+1)
 walk=steps(t+1)
 y=[]
 for i,b in enumerate([left,right]):
  mech=np.resize(np.roll(load('belt'),i*63),n(t))
  bed=b*mech+.69*voice+(.223-.038*i)*np.roll(base,i*485)
  bed+=np.interp(time,[0,5,8,19,28.3,34],[.42,.37,.055,.104,.376,.278])*walk[i*25:i*25+n(t)]
  bed+=np.interp(time,[0,5,7,25,28,34],[.453,.315,.059,.068,.265,.194])*roll[i*193:i*193+n(t)]
  bed+=np.interp(time,[0.,27.1,30.5,35.9],[0,0,.525,.816])*np.roll(curb,i*127)
  y.append(fade(bed,.467,1.107))
 mix=peak(np.column_stack(y),-1.72)
 save('work/claim15-mix.wav',mix)
 subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i','work/claim15-mix.wav','-c:a','libmp3lame','-b:a','160k','views/CTU-claim.mp3'],check=True)
 print('T2 baggage stereo mix',mix.shape,SR)
if __name__=='__main__':sound()
