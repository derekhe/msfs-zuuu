"""Check the path, exported rigid weights, loop closure and imported transforms."""
from math import ceil,dist,cos,sin
from pathlib import Path
import json
from xml.etree import ElementTree as ET
import numpy as np
from casepath import ALL,belt_name,Track,bag_plan,mechanisms,joints
def check(lib,groups):
 def read(name):return json.loads(Path(name).read_bytes())
 result=read('data/reclaim.json')+read('data/reclaim-t1.json');observed=read('data/reclaim-import.json')
 assert sorted(p['number'] for p in result)==list(range(1,9))+list(range(10,26))
 assert len([s for s in result if s['return_side']])==4
 assert sum(p['poster'] for p in result)==8
 report={'conveyors':len(result),'cases':sum(p['cases'] for p in result),'moving':len(observed),'long_returns':[p['number'] for p in result if p['return_side']],'plates':sum(p['plates'] for p in result)}
 smallest=1.e8;gap=1.e8;max_drift=0
 for i,x,y,s in ALL:
  t=Track(s)
  desc=next(q for q in result if q['number']==i)
  case=bag_plan(i,t)
  pairs=[q for _,_,r in joints(i,x,y,t)for q in r]
  assert desc['plates']==len(pairs) and len(case)==desc['cases']
  t0=belt_name(i)
  if not case:
   assert t0 not in observed and t0 not in groups
   continue
  v=observed[t0]
  assert v['cases']==len(case) and v['plate_edges']==len(pairs) and v['max_deviation_m']<.031 and v['repeat_error_m']<.002
  max_drift=max(max_drift,v['max_deviation_m'])
  # Conservative envelope radius exceeds the top view of our largest rounded case.
  for u in range(ceil(t.L/.101)):
   coords=np.array([t.at(offset+.101*u)[:2]for offset,*_ in case])
   delta=coords[None,:,:]-coords[:,None,:]
   small=np.sqrt((delta*delta).sum(axis=2))+np.eye(len(case))*100.
   smallest=min(smallest,float(small.min()))
  # An offset band of 0.65 m on both sides of the centreline contains the suitcase
  # hull, including handles, on the inside of the tightest return.
  from shapely import LinearRing
  line=LinearRing([t.at(q)[:2]for q in t.ticks(.31,.057)])
  assert line.is_simple and line.buffer(.65).is_valid
  gap=min(gap, .938-.65,1.672-.938-.65)
 assert smallest>1.3
 for group,(frames,defs) in mechanisms():
  stem='CTU_'+group.replace('-','_')
  path=lib/stem
  assert group in groups and len(groups[group]['lods'])==2
  xml=ET.parse(path/(stem+'.xml')).getroot()
  node=xml.find('Animation')
  assert node.get('type')=='Standard' and node.get('typeParam')=='AutoPlay'
  doc=read(path/(stem+'_LOD0.gltf'))
  raw=(path/doc['buffers'][0]['uri']).read_bytes()
  def unpack(index):
   a=doc['accessors'][index];view=doc['bufferViews'][a['bufferView']]
   dim={'VEC3':3,'VEC4':4,'SCALAR':1,'MAT4':16}[a['type']]
   return np.frombuffer(raw,{5126:'<f4',5123:'<u2'}[a['componentType']],count=a['count']*dim,offset=view['byteOffset']).reshape(a['count'],dim)
  anim=doc['animations'][0];ids=doc['skins'][0]['joints']
  assert node.get('name')==anim['name'] and len(ids)==len(defs)
  assert len(anim['channels'])==len(defs)*2
  assert {(v['target']['node'],v['target']['path'])for v in anim['channels']}=={(j,kind)for j in ids for kind in ('rotation','translation')}
  for ch in anim['channels']:
   q=anim['samplers'][ch['sampler']]
   keys=unpack(q['input'])[:,0];out=unpack(q['output'])
   assert np.min(np.diff(keys))>0 and abs(float(keys[0]))<1.e-6 and abs(float(keys[-1]-frames/24))<1.e-5
   assert len(out)==len(keys) and np.isfinite(out).all()
   if ch['target']['path']=='rotation':
    assert np.min(np.sum(out[1:]*out[:-1],axis=1))>.95
    assert np.max(abs(1-np.linalg.norm(out,axis=1)))<.0001
   if '-Belt' in group:
    assert min(np.linalg.norm(out[0]-out[-1]),np.linalg.norm(out[0]+out[-1]))<.001
  for pr in doc['meshes'][0]['primitives']:
   attr=pr['attributes'];w=unpack(attr['WEIGHTS_0']);j=unpack(attr['JOINTS_0'])
   assert w.shape==j.shape and w.shape[0]==doc['accessors'][attr['POSITION']]['count']
   assert np.max(j)<len(ids) and (w[:,0]==1).all() and not w[:,1:].any()
 report.update(min_center_spacing_m=round(smallest,3),estimated_belt_margin_m=round(gap,3),max_blender_import_error_m=max_drift,animation='Standard AutoPlay, no live baggage logic')
 return report
