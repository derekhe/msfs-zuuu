"""Assemble ground-vehicle routing constraints from scenery meshes and apron data.
Coordinates in the airport reference frame. These are simulation service paths only."""
from math import *
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import shapely as sh
from shapely import Point,LineString,box,Polygon,unary_union
from standdata import shift,direction
from airfield import buildings,outline,features
import numpy as np
import pickle,json
from scipy import ndimage
from scipy.spatial import cKDTree
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

def sampled_obstacles():
 # The graph generator runs after Blender source assembly. Project all exported ground-level
 # fixtures on the field, including the feet of static bridges, pallets, stairs and shuttle shelter.
 pieces=[]
 data=pickle.load(open('work/airport.pkl','rb'))
 for (g,n,m,d,k),a in data.items():
  if d<0 or g.startswith(('Display','City','Field')) or m=='walkdeck':continue
  if not (g.endswith(('-Gates','-Base')) or n in ('Pier end mullions','Louvred plant bays') or g in ['North-Tower','South-Tower','Satellite','Apron-Masts','Gallery'] or g.startswith(('Cargo','MRO'))):continue
  if g.endswith('-Base') and not (n in ('Baggage and arrival levels','Louvred plant bays') or n.startswith(('L1 |','Bus gates','154 |','G • undercroft'))):continue
  raw=a[:,:,:3]
  z=raw[:,:,2];p=raw[(z.min(1)<3.82)&(z.max(1)>.235),:,:2]
  if not len(p):continue
  # Identical bounding boxes are common for repeated rods, tyres, vertical rail and cabinet faces.
  lo=p.min(1);hi=p.max(1);span=hi-lo
  angled=(span.min(1)>1.3)&(span.max(1)>3.4)
  if angled.any():
   polys=sh.convex_hull(sh.multipoints(p[angled]))
   pieces.append(sh.buffer(polys,.083,quad_segs=1))
  b=np.hstack((lo[~angled],hi[~angled]))
  if len(b):
   r=np.unique(np.rint(b/.213).astype('i'),axis=0)*.213
   pieces.append(sh.box(r[:,0]-.123,r[:,1]-.123,r[:,2]+.123,r[:,3]+.123))
 # Merge near-identical rows before performing computational geometry operations.
 out=[]
 for a in pieces:
  if len(a):out.append(unary_union(a,grid_size=.05).simplify(.113))
 return unary_union(out,grid_size=.05).simplify(.123)
def projection():
 dest=Path('work/groundfixtures.wkb')
 if not dest.exists() or dest.stat().st_mtime<Path('work/airport.pkl').stat().st_mtime:
  dest.write_bytes(sh.to_wkb(sampled_obstacles()))
 return sh.from_wkb(dest.read_bytes())

def plane(s):
 span=min(64.98 if s['radius']>=33 else 51.98 if s['radius']>=26 else 35.97,2*s['radius']-1)
 return outline(s['xy'],s['heading'],span)
class Map:
 def __init__(self,net,plan,signs,fixtures=True):
  self.net=net
  self.area=box(-503,-2174,1527,3136).difference(box(819,-2201,992,-1887))
  self.roadlist=[LineString(v) for i,t,v in features if t.get('highway')=='service' and len(v)>1]
  self.paving=unary_union([Polygon(v).buffer(0)for _,k,v in plan['surfaces'] if k>0],grid_size=.02).intersection(self.area)
  self.roads=unary_union(self.roadlist).intersection(self.area).intersection(self.paving)
  self.highways=unary_union([LineString([net['points'][e[k]]['xy'] for k in ('start','end')]) for e in net['edges'] if e['type']=='TAXI']).intersection(self.area)
  # Exclude each aircraft outline, hinged jetways in the parked and extended poses,
  # poles, antennae, direction boards, static ground equipment and all visible structures.
  self.planes=unary_union([plane(q)for q in net['stands']])
  rigid=[]
  for b in net['bridges']:
   rigid.append(sh.MultiPoint([b['pivot'],b['idle'],b['door'][:2]]).convex_hull.buffer(2.629,quad_segs=2))
  self.mobile=unary_union(rigid)
  rigid=[Point(t['xy']).buffer(1.48,quad_segs=2) for t in signs]
  rigid.extend(Point(q[:2]).buffer(.818,quad_segs=2) for q in plan['masts'])
  if fixtures:rigid.append(projection())
  self.structure=unary_union([buildings,*rigid],grid_size=.05)
  self.fixed=unary_union([self.structure,self.mobile],grid_size=.05)
  self.blocked=self.fixed.union(self.planes)
  self.walk=self.paving.difference(self.blocked)
  for g in [self.paving,self.walk,self.planes,self.structure,self.mobile,self.fixed,self.blocked]:sh.prepare(g)
 def free(self,p):
  return self.walk.covers(p)

def current():
 from airportsigns import sign_plan
 from ramp import layout
 n=json.loads(Path('data/airfield.json').read_bytes())
 return Map(n,layout(n),sign_plan(n,buildings))


class Grid:
 """8-neighbour apron guide. Exact swept-line checks supplement this raster."""
 def __init__(self,m,h=2.):
  self.env=m;self.h=h
  x0,y0,x1,y1=m.area.bounds
  x=np.arange(x0+h*.5,x1,h);y=np.arange(y0+h*.5,y1,h)
  # A true geometric clearance mask reduces diagonal corner cutting.
  def contains(g):
   sh.prepare(g)
   return sh.contains_xy(g,x[None,:],y[:,None])
  good=contains(m.walk.buffer(-2.575,quad_segs=2))
  good[[0,-1]]=False;good[:,[0,-1]]=False
  # A single connected apron for both terminals. Avoid cul-de-sacs between double lead-in variants.
  codes,count=ndimage.label(good)
  c=np.bincount(codes.ravel())[1:];self.islands=sorted(c.tolist(),reverse=True)[:6]
  good=codes==(np.argmax(c)+1)
  # Use mapped service roads where possible; prefer apron shoulders to taxiway centres.
  pref=contains(m.roads.buffer(3.74,quad_segs=1))
  tax=contains(m.highways.buffer(11.5,quad_segs=2))
  rawdist=ndimage.distance_transform_edt(good)*h
  cost=1+.892*np.maximum(0,1-rawdist/9)+2.2*tax
  cost[pref]*=.416
  # Keep fixed terminal service roads close to the facade and out of movement lanes.
  weights=cost[good].astype('f')
  n=len(weights);self.index=np.full(good.shape,-1,'i');self.index[good]=np.arange(n,dtype='i')
  yi,xi=good.nonzero()
  self.nodes=np.column_stack((x[xi],y[yi]))
  self.tree=cKDTree(self.nodes)
  ii=[];jj=[];costs=[]
  for i,j in [(1,0),(0,1),(1,1),(1,-1)]:
   a=self.index[yi,xi];b=self.index[yi+i,xi+j];q=b>=0
   if i*j:q&=good[yi+i,xi]&good[yi,xi+j]
   a=a[q];b=b[q]
   ii.extend([a,b]);jj.extend([b,a])
   val=(weights[a]+weights[b])*(.5*h*hypot(i,j))
   costs.extend([val,val])
  self.graph=csr_matrix((np.concatenate(costs),(np.concatenate(ii),np.concatenate(jj))),shape=(n,n))
 def near(self,p,k=1):return self.tree.query(p,k)
 def trace(self,root):
  return dijkstra(self.graph,indices=int(root),return_predecessors=True)
 def point(self,i):return tuple(float(v) for v in self.nodes[i])


def cache_grid(net,plan,signs):
 import hashlib
 digest=hashlib.sha256(Path(__file__).read_bytes()+plan['source'].encode()+json.dumps(signs,sort_keys=True).encode()+str(Path('work/airport.pkl').stat().st_mtime_ns).encode()).hexdigest()
 fp=Path('work/servicegrid.pkl')
 if fp.exists():
  with fp.open('rb') as f:
   if f.readline().decode().strip()==digest:
    g=pickle.load(f)
    for p in [g.env.paving,g.env.walk,g.env.planes,g.env.blocked,g.env.structure,g.env.fixed]:sh.prepare(p)
    return g
 g=Grid(Map(net,plan,signs))
 with fp.open('wb') as f:
  f.write((digest+'\n').encode());pickle.dump(g,f,5)
 return g
def active():
 from airportsigns import sign_plan
 from ramp import layout
 n=json.loads(Path('data/airfield.json').read_bytes())
 return cache_grid(n,layout(n),sign_plan(n,buildings))

