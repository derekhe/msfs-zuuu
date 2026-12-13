"""Metric scenery geometry. Local X east-southeast, Y along 02, Z up.
Detail cutoffs: -1 Blender, 0 close, 1 medium, 2 distant, 3 silhouette.
"""
from math import *
from pathlib import Path
import json,pickle,random,os
from collections import defaultdict
from array import array
import numpy as np
from shapely.geometry import Polygon,LineString,Point,box as rect
from shapely import constrained_delaunay_triangles as cdt,unary_union
os.chdir(Path(__file__).resolve().parents[1])
geo=json.load(open('data/ctu.json',encoding='utf8'))
features=geo['features']
M=json.load(open('data/materials.json'))
atlas=json.load(open('data/atlas.json'))
rng=random.Random(304)
V=defaultdict(lambda:array('f'))
group=''; part=''; cutoff=-1;limit=2
def asset(g,maxlod=2):
 global group,limit
 group=g;limit=maxlod
def layer(n,lod=0):
 global part,cutoff
 part=n;cutoff=min(limit,lod)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(a,s):return tuple(x*s for x in a)
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(a):return mul(a,1/max(1e-10,hypot(*a)))
def axis(r):return (cos(r),sin(r),0),(-sin(r),cos(r),0)
Z=(0,0,1)
def pos(o,r,x=0,y=0,z=0):return (o[0]+cos(r)*x-sin(r)*y,o[1]+sin(r)*x+cos(r)*y,o[2]+z)
def face(m,v,uv=None,l=None):
 n=len(v);lod=cutoff if l is None else min(limit,l)
 a=V[group,part,m,lod,n]
 if uv is None:
  q=M[m].get('tile')
  if q:
   x,y,z=cross(sub(v[1],v[0]),sub(v[-1],v[0]))
   j,k=((0,1) if abs(z)>=max(abs(x),abs(y)) else ((1,2) if abs(x)>abs(y) else (0,2)))
   uv=[(p[j]/q,p[k]/q) for p in v]
  else:uv=((0,0),(1,0),(1,1),(0,1))
 for p,(u,w) in zip(v,uv):a.extend((*p,u,w))
def quad(m,a,b,c,d,uv=None,l=None):face(m,(a,b,c,d),uv,l)
def plate(m,o,w,h,U=(1,0,0),T=(0,1,0),uv=None,l=None):
 u=mul(U,w*.5);v=mul(T,h*.5)
 quad(m,sub(sub(o,u),v),sub(add(o,u),v),add(add(o,u),v),add(sub(o,u),v),uv,l)
def cub(m,o,u,v,w,l=None):
 # Half-vectors in a right handed frame
 a=sub(sub(o,u),v);b=sub(add(o,u),v);c=add(add(o,u),v);d=add(sub(o,u),v)
 p=[sub(x,w) for x in (a,b,c,d)]+[add(x,w) for x in (a,b,c,d)]
 for i,j,k,h in ((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):quad(m,p[i],p[j],p[k],p[h],l=l)
def box(m,o,x,y,z,r=0,l=None):
 u,v=axis(r);cub(m,o,mul(u,x*.5),mul(v,y*.5),(0,0,z*.5),l)
def beam(m,a,b,w,h=None,l=None):
 t=sub(b,a)
 if hypot(*t)<.0001:return
 u=unit(cross(Z,t)) if hypot(*t[:2])>1e-5 else (1,0,0)
 v=unit(cross(t,u))
 cub(m,mix(a,b,.5),mul(u,w*.5),mul(v,(h or w)*.5),mul(t,.5),l)
def strip(m,a,b,w,l=None):
 u=mul(unit(cross(Z,sub(b,a))),w*.5)
 quad(m,sub(a,u),sub(b,u),add(b,u),add(a,u),l=l)
def tube(m,a,b,r,n=8,r2=None,l=None,caps=True,phase=0):
 t=sub(b,a)
 if hypot(*t)<.0001:return
 vertical=t[:2]==(0,0) and t[2]>0 and r2 is None and group.startswith(('T1-','T2-','Satellite')) and not any(k in group for k in ('Walk-','Belt-','Traffic'))
 if vertical and .08<r<1.3:n=max(n,32 if r>.18 else 24)
 smooth=vertical and 'tex' not in M[m]
 u=unit(cross(Z,t)) if hypot(*t[:2])>1e-5 else (1,0,0)
 v=unit(cross(t,u))
 dirs=[add(mul(u,cos(i*tau/n+phase)),mul(v,sin(i*tau/n+phase))) for i in range(n)]
 A=[add(a,mul(d,r)) for d in dirs]; B=[add(b,mul(d,r if r2==None else r2)) for d in dirs]
 for i in range(n):
  # Untiled side walls use the unused UV pair to transport radial XY normals.
  xy=[(-4096+dirs[j][0],-4096+dirs[j][1]) for j in (i-1,i,i,i-1)] if smooth else None
  quad(m,A[i-1],A[i],B[i],B[i-1],uv=xy,l=l)
  if caps and 1<i:face(m,(A[0],A[i],A[i-1]),l=l);face(m,(B[0],B[i-1],B[i]),l=l)
def cyl(m,x,y,z,h,r,n=12,r2=None,l=None,caps=True):tube(m,(x,y,z),(x,y,z+h),r,n,r2,l,caps)
def radial_normals(uv):
 mask=(abs(uv+4096)<1.01).all(axis=-1)
 xy=uv[mask]+4096
 if len(xy):xy/=np.linalg.norm(xy,axis=-1,keepdims=True)
 uv[mask]=0
 return mask,xy
def arc(m,pts,w,h=None,l=None):
 for a,b in zip(pts,pts[1:]):beam(m,a,b,w,h,l)
def dashes(m,a,b,w,d,gap,l=None):
 D=dist(a,b)
 for i in range(ceil(D/(d+gap))):
  k=i*(d+gap)
  if D-k>.02:strip(m,mix(a,b,k/D),mix(a,b,min(1,(k+d)/D)),w,l)
def flat(m,poly,z,l=None):
 if poly.is_empty:return
 for tri in cdt(poly).geoms:
  coords=list(tri.exterior.coords)[:3]
  if not tri.exterior.is_ccw:coords.reverse()
  face(m,[(x,y,z) for x,y in coords],l=l)
def extrude(m,poly,z,h,roof=None,l=None):
 for a,b in zip(poly.exterior.coords, list(poly.exterior.coords)[1:]):
  quad(m,(*a,z),(*b,z),(*b,z+h),(*a,z+h),l=l)
 flat(roof or m,poly,z+h,l)
def sign(key,o,w,h,r=0,l=None,mt='sign'):
 if key in ('Flight','Panda','Peaks','Lake','Shop'):
  from boards import show,slogan
  if key=='Shop':
   blocks=max(1,round(w/h))
   for j in range(blocks):show(key,pos(o,r,w*((j+.5)/blocks-.5)),w/blocks,h,r,l,'shelves')
  else:
   show(key,o,w,h,r,l)
   if key=='Flight' and w>=5:slogan(o,w,h,r)
  return
 # facing local -Y
 x,y,X,Y=atlas[str(key)]
 plate(mt,o,w,h,axis(r)[0],Z,[(x,y),(X,y),(X,Y),(x,Y)],l)
def panel(key,o,w,h,r=0,d=.14,l=None,back='ink',two=False):
 box(back,o,w+.08,d,h+.08,r,l)
 sign(key,pos(o,r,0,-d/2-.015),w,h,r,l)
 if two:sign(key,pos(o,r,0,d/2+.015),w,h,r+pi,l)
def ell(m,o,rx,ry,rz,n=8,q=5,ang=0,l=None):
 prev=None
 for j in range(q+1):
  a=pi*(j/q-.5);b=cos(a)
  P=[pos(o,ang,rx*b*cos(tau*i/n),ry*b*sin(tau*i/n),rz*sin(a)) for i in range(n)]
  if prev:
   for i in range(n):
    v=(prev[i-1],prev[i],P[i],P[i-1])
    face(m,v[1:] if j==1 else (v[:3] if j==q else v),l=l)
  prev=P
def dump(path='work/airport.pkl'):
 a={k:np.frombuffer(v,dtype='f').reshape(-1,k[-1],5) for k,v in V.items() if len(v)}
 print(len(a),'batches',sum(len(v)*(k[-1]-2) for k,v in a.items()),'triangles')
 for k in sorted(set(x[0] for x in a)):
  print(k,*(sum(len(v)*(x[-1]-2) for x,v in a.items() if x[0]==k and x[3]>=i) for i in [-1,0,1,2]))
 with open(path,'wb') as f:pickle.dump(a,f,5)

