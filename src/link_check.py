"""Measure continuous visible shelter from gate facade to jetway turntable.
Read actual glTF bytes rather than sampling generator geometry or collision planes."""
import json
from math import cos,sin,ceil
from pathlib import Path
import numpy as np
from shapely import Polygon,union_all,points,covers,prepare
from link_lods import GROUPS,source
from gateplan import mouth

def load(p):return json.loads(Path(p).read_bytes())
def roofs(group,r,lod):
    stem='CTU_'+group.replace('-','_')
    dest=Path('MSFS/PackageSources/modelLib')/stem
    gl=load(dest/(stem+'_LOD%d.gltf'%lod))
    buf=(dest/gl['buffers'][0]['uri']).read_bytes()
    def read(i):
        a=gl['accessors'][i];v=gl['bufferViews'][a['bufferView']]
        n={'SCALAR':1,'VEC3':3}[a['type']]
        return np.frombuffer(buf,{5126:'<f4',5123:'<u2'}[a['componentType']],a['count']*n,v['byteOffset']+a.get('byteOffset',0)).reshape(-1,n)
    roof=[]
    for p in gl['meshes'][0]['primitives']:
        m=gl['materials'][p['material']]
        if 'ASOBO_material_invisible' in m.get('extensions',{}) or 'alphaMode' in m:continue
        xyz=read(p['attributes']['POSITION'])[:,[0,2,1]].astype(float)*[1,-1,1]+[*r['center'],0.]
        f=xyz[read(p['indices']).reshape(-1,3)]
        n=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])
        keep=(f[:,:,2].min(1)>6.64)&(abs(n[:,2])>np.maximum(.002,.8*np.linalg.norm(n,axis=1)))
        roof.extend(Polygon(q[:,:2]) for q in f[keep])
    union=union_all(roof,grid_size=.0001).buffer(.001)
    prepare(union)
    return union

def samples(door,link):
    x,y,r=mouth(door)
    a=np.array(link['portal']);b=np.array(link['rotunda'])
    def line(p,q,margin):
        d=(q-p)/np.linalg.norm(q-p)
        normal=np.array([-d[1],d[0]])
        v=np.linspace(p,q-margin*d,ceil(np.linalg.norm(q-p)/.2)+1)
        return np.concatenate([v+shift*normal for shift in [-1.1,0,1.1]])
    return np.concatenate([line(np.array([x-cos(r),y-sin(r)]),a,0),line(a,b,1.68)])
def validate():
    links,bridges=source();ex=load('data/export.json')
    gaps=[];count=0;longest=0;bygroup={}
    for g,doors in GROUPS.items():
        r=ex[g]
        assert [t['lod'] for t in r['lods']]==[0,1,2,3]
        bygroup[g]=dict(doors=doors,samples=0)
        for lod in range(4):
            cover=roofs(g,r,lod)
            for d in doors:
                p=links[d];actual=bridges[p['stand']]['pivot']
                assert np.linalg.norm(np.subtract(p['rotunda'],actual))<.002
                longest=max(longest,float(np.linalg.norm(np.subtract(actual,r['center']))))
                check=samples(d,p);bad=check[~covers(cover,points(check))]
                if len(bad):gaps.append((d,lod,len(bad),bad[0].round(2).tolist()))
                count+=len(check);bygroup[g]['samples']+=len(check)
    print('Fixed-link roofs',len(links),'portals',count,'samples. Gaps',len(gaps),gaps[:8])
    info=dict(groups=len(GROUPS),portals=len(links),stands=len(bridges),levels=4,samples=count,gaps=gaps,max_pivot_to_anchor_m=round(longest,2),by_group=bygroup)
    Path('data/fixed-link-check.json').write_text(json.dumps(info,indent=1))
    assert not gaps,gaps[:3]
    return {k:v for k,v in info.items() if k!='by_group'}
if __name__=='__main__':print(validate())
