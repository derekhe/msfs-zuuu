"""Sample actual exported Collision/Ground triangles along the passenger paths.
Local metres. Does not assume terrain height or simulate the runtime walking controller.
"""
from pathlib import Path
import json,numpy as np,math
lib=Path('MSFS/PackageSources/modelLib')
def read(fp):return json.loads(Path(fp).read_bytes())
def load_triangles(lod=0):
 out=[];library={}
 for k,r in read('data/export.json').items():
  name='CTU_'+k.replace('-','_')
  p=lib/name
  if lod>=len(r['lods']):continue
  g=read(p/(name+'_LOD%d.gltf'%lod))
  def values(ix):
   a=g['accessors'][ix];v=g['bufferViews'][a['bufferView']]
   t={'SCALAR':1,'VEC3':3}[a['type']]
   return np.frombuffer(raw,dtype={5126:'<f4',5123:'<u2'}[a['componentType']],count=a['count']*t,offset=v['byteOffset']+a.get('byteOffset',0)).reshape(-1,t)
  for prim in g['meshes'][0]['primitives']:
   m=g['materials'][prim['material']]
   if m['name']!='CTU_walkdeck':continue
   tag=m['extensions']
   assert tag['ASOBO_material_invisible']['enabled'] and {'Collision','Ground'}<=set(tag['ASOBO_tags']['tags'])
   raw=(p/g['buffers'][0]['uri']).read_bytes()
   vertices=values(prim['attributes']['POSITION'])[:,[0,2,1]].astype('d')*[1,-1,1]+[*r['center'],0]
   triangles=vertices[values(prim['indices']).reshape(-1,3)]
   out.append(triangles)
   library[k]=library.get(k,0)+len(triangles)
 return np.concatenate(out) if out else np.empty((0,3,3)),library
def test_pivots():
 # MSFS can treat a walkable bridge at the jetway origin as terrain.
 # Check all elevations and exported LODs, including neighbouring groups.
 from shapely import Point,polygons,STRtree
 net=read('data/airfield.json')
 bridges=net['bridges']
 assert len(bridges)==70
 results={}
 for level in range(max(len(r['lods']) for r in read('data/export.json').values())):
  tri,_=load_triangles(level)
  if not len(tri):continue
  triangles=polygons(tri[:,:,:2])
  index=STRtree(triangles)
  ds={}
  for b in bridges:
   pt=Point(b['pivot'])
   d=pt.distance(triangles[index.nearest(pt)])
   assert d>1.30,(level,b['id'],d)
   ds[b['id']]=round(d,4)
  results[level]=ds
 Path('data/jetway-clearance.json').write_text(json.dumps(results,indent=1))
 return {k:min(ds.values()) for k,ds in results.items()}
def test():
 tri,library=load_triangles()
 p=tri[:,0];u=tri[:,1]-p;v=tri[:,2]-p
 def cross(a,b):return a[...,0]*b[...,1]-a[...,1]*b[...,0]
 area=cross(u,v)
 assert (area>0).all(),(area.min(),sum(area<0))
 result={}
 checks=read('data/paths.json')
 plazas=read('data/plaza.json')
 for t,V in plazas['street'].items():
  for j,row in enumerate(V):checks[t+' • Arrivals curb '+str(j+1)]={'points':[[*a,.133] for a in row]}
 for t,V in plazas['paths'].items():
  for j,row in enumerate(V):checks[t+' • Station '+str(j+1)]={'points':[[*a,.191] for a in row]}
 for name,rec in checks.items():
  pts=rec['points'];miss=[];mx=0;total=0
  for a,b in zip(pts,pts[1:]):
   a,b=np.array(a),np.array(b)
   steps=int(math.ceil(np.linalg.norm(b-a)/.48))
   q=np.linspace(a,b,steps+1)
   delta=q[:,None,:]-p
   r=cross(delta,v)/area;s=cross(u,delta)/area
   inside=(r>=-1e-5)&(s>=-1e-5)&(r+s<=1+1e-5)
   dz=np.abs(r*u[:,2]+s*v[:,2]-delta[:,:,2])
   errors=np.min(np.where(inside,dz,np.inf),axis=1)
   miss.extend(q[errors>.221].round(3).tolist());total+=len(q)
   if np.any(errors<=.221):mx=max(mx,np.max(errors[errors<=.221]))
  result[name]=dict(samples=total,max_deviation_m=round(float(mx),3),gaps=miss[:5],missing=len(miss))
 report=dict(colliders=library,samples=sum(t['samples'] for t in result.values()),missing=sum(t['missing'] for t in result.values()),routes=result)
 Path('data/deckcheck.json').write_text(json.dumps(report,indent=1))
 print('Exported deck',library,'samples',report['samples'],'missing',report['missing'])
 if report['missing']:print([(k,v['missing'],v['gaps'][0]) for k,v in result.items() if v['missing']])
 return report
if __name__=='__main__':test()

