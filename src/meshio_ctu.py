"""Shared glTF packing for scenery nodes and animated SimObjects."""
from core import *
def rgb(s):
 a=np.array([int(s[i:i+2],16)/255 for i in [0,2,4]])
 return np.where(a<.04045,a/12.92,((a+.055)/1.055)**2.4)
def combine_material(k,lod):
 if lod>=3 and k!='walkdeck':return '_matte'
 if k=='walkdeck':return k
 d=M[k]
 if 'tex' in d or 'alpha' in d or d['emit']:return k
 if d['metal']>=.33:return '_metal'
 if d['rough']<=.32:return '_polish'
 return '_matte'
def export(name,path,groups,center,lod,lamps=(),build=None):
 gl=dict(asset=dict(version='2.0',generator='ZUUU procedural scenery for MSFS 2024'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(name=name,mesh=0)],meshes=[dict(name=name,primitives=[])],accessors=[],bufferViews=[],materials=[])
 buf=bytearray()
 def acc(a,typ,t=34962):
  a=np.ascontiguousarray(a)
  at=len(gl['accessors']);view=len(gl['bufferViews'])
  b=a.tobytes();gl['bufferViews'].append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b),target=t))
  if t is None:del gl['bufferViews'][-1]['target']
  buf.extend(b);buf.extend(b'\0'*(-len(buf)%4))
  dic=dict(bufferView=view,byteOffset=0,componentType={np.dtype('f'):5126,np.dtype('H'):5123,np.dtype('B'):5121}[a.dtype],count=len(a),type=typ)
  if typ=='VEC3':dic.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  if typ=='SCALAR' and a.dtype==np.float32:dic.update(min=[float(a.min())],max=[float(a.max())])
  if a.dtype==np.uint8:dic['normalized']=True
  gl['accessors'].append(dic)
  return at
 def material(k):
  if k[0]=='_':d=dict(color='ffffff',rough={'_metal':.34,'_matte':.58,'_polish':.23}[k],metal=.59 if k=='_metal' else .045,emit=0)
  else:d=M[k]
  rgbv=rgb(d['color']);pbr=dict(baseColorFactor=rgbv.tolist()+[d.get('alpha',1)],roughnessFactor=d['rough'],metallicFactor=d['metal'])
  mat=dict(name='CTU_'+k,pbrMetallicRoughness=pbr,doubleSided=True)
  if k=='walkdeck':
   mat['extensions']={'ASOBO_material_invisible':{'enabled':True},'ASOBO_tags':{'tags':['Collision','Ground']}}
   gl.setdefault('extensionsUsed',[]).extend(mat['extensions'])
  if 'alpha' in d:mat['alphaMode']='BLEND'
  if 'cutout' in d:mat.update(alphaMode='MASK',alphaCutoff=d['cutout'])
  if d['emit']:
   mat['emissiveFactor']=np.minimum(1,rgb(d.get('nightColor',d['color']))*d['emit']).tolist()
   mat.setdefault('extensions',{})['ASOBO_material_emissive']={'emissiveDayMultiplier':d.get('dayPower',1.),'emissiveNightMultiplier':d.get('nightPower',float(min(4.4,max(1.18,d['emit']*.56))))}
   if 'ASOBO_material_emissive' not in gl.setdefault('extensionsUsed',[]):gl['extensionsUsed'].append('ASOBO_material_emissive')
  if 'tex' in d:
   ix=len(gl.setdefault('images',[]));gl['images'].append(dict(uri=d['tex']));gl.setdefault('textures',[]).append(dict(source=ix))
   pbr['baseColorTexture']=dict(index=ix)
   if d['emit']:mat['emissiveTexture']=dict(index=ix)
   if 'comp' in d:
    ci=len(gl['images']);gl['images'].append(dict(uri=d['comp']));gl['textures'].append(dict(source=ci))
    pbr['metallicRoughnessTexture']=dict(index=ci)
    mat['occlusionTexture']=dict(index=ci)
  gl['materials'].append(mat)
  return len(gl['materials'])-1
 verts=tris=0
 indexes={}
 def draw(mesh,groups,skin=None):
  nonlocal verts,tris
  arraymap=defaultdict(list)
  for m,D in groups:
   arraymap[combine_material(m,lod)].append((m,D))
  for key,raw in sorted(arraymap.items()):
   if key not in indexes:indexes[key]=material(key)
   mat=indexes[key]
   for n in (3,4):
    B=[(m,D) for m,D in raw if D.shape[1]==n]
    if not B:continue
    a=np.concatenate([d for _,d in B])
    col=np.concatenate([np.broadcast_to(np.rint(rgb(M[m]['color'])*255).astype('B'),(len(d),3)) for m,d in B])
    # Local to glTF Y-up. MSFS heading convention is handled in placements.
    v=(a[:,:,[0,2,1]]-np.array([center[0],0,center[1]],'f'))*np.array([1,1,-1],'f')
    uv=a[:,:,3:5].copy()
    norm=np.cross(v[:,1]-v[:,0],v[:,-1]-v[:,0])
    lens=np.linalg.norm(norm,axis=1)
    good=lens>1.e-6
    norm=norm[good]/lens[good,None];v=v[good];uv=uv[good];col=col[good]
    normals=norm[:,None,:].repeat(n,axis=1)
    radial,xy=radial_normals(uv)
    if len(xy):normals[radial]=np.column_stack((xy[:,0],np.zeros(len(xy)),-xy[:,1]))
    uv-=np.floor(uv[:,0:1]);uv[:,:,1]=1-uv[:,:,1]
    for start in range(0,len(v),15000):
     sel=slice(start,start+15000);q=v[sel];count=len(q)
     if count==0:continue
     attr=dict(POSITION=acc(q.reshape(-1,3),'VEC3'),NORMAL=acc(normals[sel].reshape(-1,3),'VEC3'),TEXCOORD_0=acc(uv[sel].reshape(-1,2),'VEC2'))
     if skin:
      # The optional sixth packed channel stores a rigid joint number per vertex.
      if a.shape[2]==6:joints,weights=skin(q.reshape(-1,3),a[good][sel,:,5].reshape(-1))
      else:joints,weights=skin(q.reshape(-1,3))
      attr.update(JOINTS_0=acc(joints,'VEC4'),WEIGHTS_0=acc(weights,'VEC4'))
     if key[0]=='_':
      colors=np.full((count,4),255,'B');colors[:,:3]=col[sel]
      attr['COLOR_0']=acc(colors.repeat(n,axis=0),'VEC4')
     inds=(np.arange(count)[:,None]*n+np.array([0,1,2,0,2,3] if n==4 else [0,1,2])).astype('H').ravel()
     gl['meshes'][mesh]['primitives'].append(dict(attributes=attr,indices=acc(inds,'SCALAR',34963),material=mat,mode=4))
     verts+=count*n;tris+=len(inds)//3
 if build:
  gl['nodes']=[];gl['meshes']=[]
  build(gl,acc,draw)
 else:draw(0,groups)
 if lamps:
  gl.setdefault('extensionsUsed',[]).append('ASOBO_macro_light')
  for j,(x,y,z,I) in enumerate(lamps):
   gl['scenes'][0]['nodes'].append(len(gl['nodes']))
   mast=name.startswith('CTU_Apron_Masts_')
   # True is NIGHT ONLY in the simulator. Covered spaces still need illumination at noon.
   covered=('_Pickup_' in name or '_Base_' in name or '_Interior_' in name or
            I in (10,9.75) and name.startswith(('CTU_T1_','CTU_T2_','CTU_Satellite_')) or
            '_ParkingN_' in name and x>426.61 and 786.04<y<805.61 and z<4.49)
   # One downward flood represents each high-mast ring. Intensities in cd.
   power=26600 if mast else min(18400,max(425.,I*149.))
   angle=153. if mast else (106. if I<15 else 133.)
   color=[1,.808,.582] if mast else [1,.897,.752]
   rot=[.70710678,0,0,.70710678]
   if name.startswith('CTU_T1_Base_') and abs(I-1.73)<.001:
    # z-up light after the glTF axis conversion. Tilt down towards display wall.
    a=-.32 if x<59 else .32
    h=.70710678;rot=[h*cos(a),h*sin(a),h*sin(a),h*cos(a)]
    power=211.;angle=41.;color=[1.,.806,.554] if y<1718 else [.694,.852,1.]
   if name.startswith('CTU_Airport_Hotel_') and z>9:
    rot=[-.70710678,0,0,.70710678];power=1775. if z>18 else 6340.;angle=61. if z>18 else 48.;color=[1,.556,.195]
   gl['nodes'].append(dict(name='CTULight_%d'%j,translation=[x-center[0],z,center[1]-y],rotation=rot,extensions={'ASOBO_macro_light':dict(color=color,intensity=power,cone_angle=angle,has_simmetry=False,flash_frequency=0.,flash_duration=0.,flash_phase=0.,rotation_speed=0.,day_night_cycle=not covered)}))
 gl['buffers']=[dict(byteLength=len(buf),uri=name+'.bin')]
 (path/(name+'.bin')).write_bytes(buf)
 (path/(name+'.gltf')).write_text(json.dumps(gl,separators=(',',':'),allow_nan=False))
 return verts,tris,sum(len(m['primitives']) for m in gl['meshes'])
