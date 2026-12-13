"""Preserve every fixed boarding link even when MSFS requests the last LOD.
Split only the library export so Blender paths, collision and ground traffic
continue to use the detailed source. No baked copy of an animated jetway.
"""
from collections import defaultdict
from pathlib import Path
from math import cos,sin,atan2,dist,tau
import json
import numpy as np

# Group nearby terminal doors. Paired portals must stay with their common hub.
# One multicolour, single-draw mesh of at most 3 x 12 quads per far group.
SECTIONS=(
 (101,102,103),(104,105,106),(107,108),
 (109,110,111),(112,113,114),(115,116,117),
 (118,119,120),(121,122,123),(124,125),
 (126,127,128),(129,130,131),(132,134,135),(136,137,138),
 (139,140),(141,142),
 (143,144,145),(146,147),(149,150),(151,152,153),
 (154,155),(156,157),
 (158,159,160),(161,162),(164,165,166),
 (167,168,169),(170,171),(172,173),(174,175),(176,177))
def section(seq):
    t='T1' if seq[0]<126 else 'T2'
    return t+('-Gates' if seq[0] in (101,126) else '-Links-'+str(seq[0]))
GROUPS={section(seq):seq for seq in SECTIONS}

def source():
    links={int(k):v for k,v in json.loads(Path('data/fixed-links.json').read_bytes()).items()}
    pivot={b['id']:b for b in json.loads(Path('data/airfield.json').read_bytes())['bridges']}
    assert len(links)==sum(map(len,SECTIONS))==74
    assert {k for seq in SECTIONS for k in seq}==set(links)
    return links,pivot

def split(raw):
    links,pivot=source()
    bydoor={n:g for g,seq in GROUPS.items() for n in seq}
    bystand={}
    for d,q in links.items():
        assert bystand.setdefault(q['stand'],bydoor[d])==bydoor[d]
    assert set(bystand)==set(pivot)
    doors=sorted(links)
    portals=np.asarray([links[d]['portal'] for d in doors])
    bucket=np.asarray([bydoor[d] for d in doors])
    result={}
    for key,batch in raw.items():
        g,part,m,l,n=key
        if g in ('T1-Gates','T2-Gates') and '|' not in part:
            # Older source batches combine signs and minor equipment for a
            # whole terminal. Assign their faces to the nearest link cluster
            # so neither group's bounds span the airport.
            xy=batch[:,:,:2].mean(axis=1)
            which=bucket[np.argmin(((xy[:,None]-portals)**2).sum(axis=2),axis=1)]
            for name in np.unique(which):
                assert str(name).startswith(g[:2])
                result[str(name),part,m,l,n]=batch[which==name]
            continue
        if g in ('T1-Gates','T2-Gates') and '|' in part:
            i=int(part.rsplit(' ',1)[-1])
            if part.startswith('Boarding house | '):g=bydoor[i]
            elif part.startswith(('Rotunda flashings | stand ','Fixed link | stand ')):g=bystand[i]
            else:raise ValueError(part)
        dst=g,part,m,l,n
        assert dst not in result
        result[dst]=batch
    assert set(GROUPS).issubset({k[0] for k in result})
    assert sum(t.size for t in result.values())==sum(t.size for t in raw.values())
    return result

def shells(group,detail):
    """Outer shells follow the measured centreline, including the raised
    transition from the pier and the slope towards the rotating joint.
    The airport simobject is the sole provider of the movable tunnel."""
    from gateplan import mouth
    links,pivot=source()
    faces=defaultdict(list)
    def quad(m,a,b,c,d):
        faces[m].append([(*p,0.,0.) for p in (a,b,c,d)])
    def axes(o,r):
        u,v=cos(r),sin(r)
        return lambda x,y,z:(o[0]+x*u-y*v,o[1]+x*v+y*u,z)
    def prism(P,a,b,w,za,zb,ha,hb,roof='pearl',side='greyblue',cap=True,bottom=True):
        quad(roof,P(a,-w,ha),P(b,-w,hb),P(b,w,hb),P(a,w,ha))
        for j in (-w,w):
            quad(side,P(a,j,za),P(b,j,zb),P(b,j,hb),P(a,j,ha))
        if cap:quad(side,P(b,-w,zb),P(b,w,zb),P(b,w,hb),P(b,-w,hb))
        if bottom:quad('steel',P(a,-w,za),P(a,w,za),P(b,w,zb),P(b,-w,zb))
    def drum(o,r,z,h,num=8,m='brushed'):
        def t(i,k):return o[0]+r*cos(i*tau/num),o[1]+r*sin(i*tau/num),k
        for i in range(num):
            quad(m,t(i,z),t(i+1,z),t(i+1,h),t(i,h))
        for i in range(1,num-1,2):
            quad('pearl',t(0,h),t(i,h),t(i+1,h),t(i+2,h))
    for d in GROUPS[group]:
        link=links[d];b=pivot[link['stand']]
        s,e=link['portal'],link['rotunda']
        assert dist(e,b['pivot'])<.005 and dist(s,e)>5.
        x,y,heading=mouth(d)
        H=6.3 if d<129 else 8.4
        F,h=4.76,b['floor']
        r=atan2(e[1]-s[1],e[0]-s[0])
        L=dist(s,e);A=axes((x,y),heading);B=axes(s,r)
        # At least 2 m of overlap under the pier cladding, and 0.75 m
        # under the roof of the simulated jetway rotunda.
        prism(A,-2.75,7.94,2.37,H-.41,F-.43,H+3.52,H+3.52,'chalk')
        prism(B,-.42,L-.37,1.99,F-.44,h-.44,F+3.17,h+3.17,'pearl','greyblue',False)
        if not detail:
            # 12 quads including the transfer-house collar and one support.
            quad('chalk',A(3.49,-2.48,H+3.57),A(8.34,-2.48,H+3.57),A(8.34,2.48,H+3.57),A(3.49,2.48,H+3.57))
            quad('concrete',A(5.1,-1.62,-.79),A(5.1,1.62,-.79),A(5.1,1.62,F),A(5.1,-1.62,F))
            x1=.5*L
            quad('concrete',B(x1,-.42,-.6),B(x1,.42,-.6),B(x1,.42,(h+F)*.5),B(x1,-.42,(h+F)*.5))
            continue
        drum(s,2.49,F-.43,H+3.67,12)
        for v in (-1,1):
            drum(A(4.91,v*1.36,0),.325,-.8,F-.32,6,'concrete')
            for z1,z2,m in [(-.27,.51,'brushed'),(2.48,3.04,'porcelain')]:
                quad(m,B(1.64,2*v,F+z1),B(L-1.18,2*v,h+z1),B(L-1.18,2*v,h+z2),B(1.64,2*v,F+z2))
            quad('clad',A(-1.25,v*2.396,H+2.6),A(6.29,v*2.396,H+2.6),A(6.29,v*2.396,H+3.28),A(-1.25,v*2.396,H+3.28))
        spans=max(1,int(np.ceil((L-3.311)/12.51)))
        for k in range(1,spans):
            f=k/spans;t=1.8+(L-3.311)*f;z=F+(h-F)*f
            drum(B(t,0,0),.443,-.54,z-.43,6,'concrete')
            prism(B,t-.36,t+.36,1.81,z-.66,z-.66,z-.38,z-.38,'steel','frame')
        prism(B,.52*L-.66,.52*L+.66,.84,(h+F)/2+3.04,(h+F)/2+3.04,(h+F)/2+3.7,(h+F)/2+3.7,'brushed','steel')
    res=[(m,np.array(batch,dtype='f')) for m,batch in faces.items()]
    if not detail:assert sum(a.shape[0]*4 for _,a in res)<=150
    return res
