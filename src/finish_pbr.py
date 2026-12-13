"""Linear occlusion / roughness / metal channels for the existing CTU surfaces."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
def finish(M,P):
    M['tread']=dict(color='ffffff',rough=.43,metal=.54,emit=0,tex='CTU_TravelRib.png')
    rng=np.random.default_rng(109117)
    for k,gloss,metal,variation in [
        ('tile',.49,0,.032),('aggregate',.51,0,.033),('clad',.411,.35,.051),
        ('wood',.447,.02,.047),('zinc',.472,.59,.052),('roof',.49,.47,.058),
        ('carpet',.818,0,.047),('slab',.692,0,.061),
        ('marble',.51,0,.031),('jade',.48,0,.026),('porphyry',.49,0,.027)]:
        d=M[k]
        a=np.asarray(Image.open(P/d['tex']).convert('L'),dtype='f')
        def noise(s):
            v=gaussian_filter(rng.standard_normal(a.shape,dtype='f'),s,mode='wrap')
            return v/(v.std()+1.e-6)
        detail=np.clip((gaussian_filter(a,2,mode='wrap')-a)/32,0,1)
        wear=.42*noise(1.1)+.59*noise(13)+.43*noise(38)
        joint=0
        if k=='tile':
            y,x=np.indices(a.shape);pitch=a.shape[0]//8
            joint=((x%pitch<2)|(y%pitch<2)).astype('f')
            wear+=.48*rng.normal(size=(8,8))[y//pitch,x//pitch]
        occlusion=1-.22*detail-.13*joint
        rough=np.clip(gloss+wear*variation+detail*.14+joint*.2,(.415 if metal==0 else gloss*.61),.98)
        spec=metal*(1-.4*detail)
        d.update(comp='CTU_'+k+'_COMP.png',rough=1.,metal=1.)
        Image.fromarray(np.rint(np.stack([occlusion,rough,spec],axis=2)*255).astype('uint8')).save(P/d['comp'])
    for k,color,rough,metal in [('porcelain','deddd6',.383,.036),('pearl','d3d3cb',.395,.135),
        ('brushed','a7afae',.389,.69),('alum','b7bfbe',.374,.62),('steel','65757c',.316,.72)]:
        M[k].update(color=color,rough=rough,metal=metal)
if __name__=='__main__':
    f=Path('data/materials.json');m=json.loads(f.read_bytes())
    finish(m,Path('MSFS/PackageSources/modelLib/texture'))
    f.write_text(json.dumps(m,indent=1))

