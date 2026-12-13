"""Repeating joints on T1 A/C arrivals travelators.
Static collision decks are independent: no on-foot locomotion is imposed by this model.
"""
from math import dist
from pathlib import Path
import json
# entry to exit (the direction of arriving passengers), width between stringers and seam height
LANES={
 'A1':(57.176,1702.641,1650.113,1.257,.219),
 'A2':(57.176,1642.216,1591.623,1.257,.219)}
for j,(a,b)in enumerate([(1141.15,1190.25),(1196.41,1245.51)]):
 for k in [-1,1]:LANES['C'+str(j*2+1+int(k>0))]=(59+k*2.513,a,b,1.426,.204)
period=20
def spec(tag):
 x,a,b,w,z=LANES[tag]
 c=round(abs(b-a)/.418)
 pitch=(b-a)/c
 return x,a,b,w,z,c,pitch
def name(tag):return 'T1-Walk-'+tag
def motions():
 for tag in LANES:
  x,a,b,w,z,c,pitch=spec(tag)
  yield name(tag),(period,[('Travelator '+tag,[(0.,x,a,0.),(1.,x,a+pitch,0.)])])
def hidden(group):
 x,a,b,w,z,c,pitch=spec(group[-2:])
 return x-w*.41,.5*(a+b),-.06
def build():
 from core import asset,layer,quad,box
 for tag in LANES:
  x,a,b,w,z,c,pitch=spec(tag)
  asset(name(tag),0);layer('Travelator '+tag,0)
  # A single rigid palette cycles a narrow set of joints. End pieces run behind
  # opaque stationary combs, leaving every visible seam in phase across the cut.
  for j in range(c):
   v=a+j*pitch
   for key,l,h,Z in [('frame',-.012,.011,z),('silver',.011,.017,z+.00063)]:
    quad(key,(x-w*.5,v+l,Z),(x+w*.5,v+l,Z),(x+w*.5,v+h,Z),(x-w*.5,v+h,Z))
  asset('T1-Base')
  layer('Travelator • comb plates',0)
  for y,s in [(a,1),(b,-1)]:
   y+=s*pitch*.303
   box('brushed',(x,y,z+.0034),w+.054,abs(pitch)*.734,.0042,l=0)
   for i in range(34):
    box('rubber',(x+(i-16.5)*w/34,y,z+.0059),.009,.238,.0015,l=0)
   box('gold',(x,y+.301*s*pitch,z+.007),w+.042,.036,.003,l=0)
  if tag.startswith('C'):
   for s in (-1,1):box('gold',(x+w*.497*s,(a+b)*.5,z+.0008),.025,abs(b-a),.003,l=0)
def check_import(scene,path):
 import bpy,numpy as np
 stats={}
 start=scene.frame_current
 for tag in LANES:
  x,a,b,w,z,c,pitch=spec(tag)
  item=next(ob for ob in scene.objects if ob.get('Source asset')==name(tag) and ob.type=='MESH')
  def coords(f):
   scene.frame_set(f)
   m=item.evaluated_get(bpy.context.evaluated_depsgraph_get())
   q=np.empty(len(m.data.vertices)*3,'f')
   m.data.vertices.foreach_get('co',q)
   mat=np.array(m.matrix_world)
   return q.reshape(-1,3)@mat[:3,:3].T+mat[:3,3]
  initial=coords(0)
  assert len(initial)==c*8
  worst=0.
  for j in (1,7,14,20,27,34,47):
   data=coords(j)
   target=initial+np.array([0.,pitch*(j%period)/period,0.])
   err=min(np.max(abs(data-target)),np.max(abs(data-target-[0,pitch,0])) if j==period else 100)
   worst=max(worst,float(err))
   assert err<.001,(tag,j,err)
  stats[tag]=dict(length_m=round(abs(b-a),3),direction='toward T1 claim',plates=c,pitch_m=round(abs(pitch),5),mps=round(abs(pitch)*24/period,4),max_phase_error_m=round(worst,6))
 scene.frame_set(start)
 Path(path).write_text(json.dumps(stats,indent=1))
 print('Travelator phases',len(stats),'max deviation',max(s['max_phase_error_m']for s in stats.values()))
def verify(lib,groups):
 import xml.etree.ElementTree as ET
 checked=json.loads(Path('data/travelators.json').read_bytes())
 assert set(checked)==set(LANES)
 for tag in LANES:
  group=name(tag)
  x,a,b,w,z,c,pitch=spec(tag)
  assert group in groups and groups[group]['center']==groups['T1-Base']['center']
  assert checked[tag]['max_phase_error_m']<.001 and checked[tag]['plates']==c
  stem='CTU_'+group.replace('-','_')
  folder=lib/stem
  gl=json.loads((folder/(stem+'_LOD0.gltf')).read_bytes())
  anim=ET.parse(folder/(stem+'.xml')).find('Animation')
  assert anim.get('typeParam')=='AutoPlay' and anim.get('name')==gl['animations'][0]['name']
  assert len(gl['skins'])==1 and len(gl['skins'][0]['joints'])==1
  assert len(gl['meshes'][0]['primitives'])==1
 return dict(sections=len(checked),total_m=round(sum(t['length_m'] for t in checked.values()),3),plates=sum(q['plates']for q in checked.values()),phase_error_m=max(q['max_phase_error_m']for q in checked.values()),collision='stationary ramps and top, no passenger transport')

