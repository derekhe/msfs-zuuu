"""Separate the local furnishing batches from large structural meshes.
Keep all individual faces, material assignments, walk decks and animations.
"""
import numpy as np
import json
from pathlib import Path
from collections import defaultdict
from link_lods import GROUPS
ROOMS={'T1-'+g for g in ('A','B','C','Hall','Base','Interior','Bus-Interior')} | {'T2-'+g for g in ('D','E','F','F-East','Hall','Base','Interior','E-Bus-Interior','F-Bus-Interior','G-Bus-Interior')} | {'Satellite'}
LOBBIES={name.replace('-Links-','-Lobby-').replace('-Gates','-Lobby-'+str(seq[0])):seq for name,seq in GROUPS.items()}
ZONE={n:g for g,seq in LOBBIES.items() for n in seq}
def zone(g):return g in LOBBIES or '-Room-' in g
def split(raw):
 out={}; details=defaultdict(list)
 for k,v in raw.items():
  g,p,m,l,n=k
  if p.startswith('Gate lobby | '):
   out[ZONE[int(p.split()[-1])],p,m,l,n]=v
   continue
  if (g not in ROOMS and not g.endswith('-Forecourt') and p!='Round curb bollards') or l>0 or m=='walkdeck':
   out[k]=v
   continue
  # Restore the close-range fittings that were previously only in Blender.
  xy=v[:,:,:2]; small=np.ptp(xy,axis=1).max(1)<12
  if g.endswith('-Forecourt'):small[:]=True
  if not small.all():out[k]=v[~small]
  if small.any():details[g].append((k,v[small]))
 for g,parts in details.items():
  # Split in the dominant horizontal direction. Quantise centres so most
  # fittings stay intact, including those at the same station on 2 levels.
  xy=np.concatenate([v[:,:,:2].mean(1) for k,v in parts])
  starts=np.cumsum([0]+[len(v) for k,v in parts])
  groups=[]
  def cut(ids):
   pts=xy[ids]; spans=np.ptp(pts,axis=0)
   if len(ids)<=21250 and (spans.max()<=135 or len(ids)<3200):
    groups.append(ids);return
   ax=spans.argmax();pos=pts[:,ax]
   h=np.median(pos) if len(ids)>21250 else np.mean([pos.min(),pos.max()])
   left=pos<round(h/2)*2
   if left.all() or not left.any():
    left=pos<h
    if left.all() or not left.any():left=np.arange(len(pos))<len(pos)//2
   cut(ids[left]);cut(ids[~left])
  cut(np.arange(len(xy)))
  for i,ids in enumerate(groups):
   tag=g+'-Room-%03d'%(i+1)
   ids.sort();bounds=ids.searchsorted(starts)
   for j in np.where(np.diff(bounds)>0)[0]:
    (_,p,m,l,n),v=parts[j]
    out[tag,p+(' • fittings' if l<0 else ''),m,0,n]=v[ids[bounds[j]:bounds[j+1]]-starts[j]]
 assert sum(v.size for v in out.values())==sum(v.size for v in raw.values())
 return out
def levels(g,raw):
 # Largest panels retain counters, partitions and seats at intermediate distances.
 full=[(m,v) for m,l,v in raw]
 scores=[]
 for m,v in full:
  u=v[:,:,:3]
  scores.append(np.linalg.norm(np.cross(u[:,1]-u[:,0],u[:,-1]-u[:,0]),axis=1))
 weights=np.concatenate(scores)
 def simplify(n,solid=False):
  rank=np.argpartition(-weights,n-1)[:n]
  active=np.zeros(len(weights),bool);active[rank]=True
  result=[];start=0
  for m,v in full:
   take=active[start:start+len(v)];start+=len(v)
   if take.any():
    a=v[take]
    if solid and a.shape[1]==3:a=a[:,[0,1,2,2]]
    result.append((m,a))
  return result
 result=[(0,full)]
 if len(weights)>1500:result.append((1,simplify(min(1650,len(weights)//4))))
 result.append((3,simplify(min(33,len(weights)),True)))
 return result
def audit(ex):
 zones={g:v for g,v in ex.items() if zone(g)}
 assert set(LOBBIES)<=set(zones)
 largest=max(o['lods'][0]['vertices'] for o in zones.values())
 assert largest<=85000,largest
 stats=dict(rooms=len(zones)-len(LOBBIES),gate_groups=len(LOBBIES),max_vertices=largest,
            detailed_triangles=sum(o['lods'][0]['triangles'] for o in zones.values()))
 Path('data/room-check.json').write_text(json.dumps(stats,indent=1))
 return stats

