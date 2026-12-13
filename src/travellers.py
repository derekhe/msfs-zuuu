"""MSFS 2024 airport passenger graphs. Only airport-owned waypoints, no aircraft overrides."""
import json,math
from pathlib import Path
from standdata import shift,direction
from gateplan import mouth
from collections import defaultdict
BASE=512.4  # Airport reference altitude in m AMSL. Recalibrate against measured MSFS ground.
def approach(n):
 x,y,r=mouth(n);z=6.34 if n<129 else 8.44
 h=90-math.degrees(r)
 def P(u,v):return (*shift((x,y),h,-u,v),z)
 # Passenger pickup zone at the front of the waiting area, then the clear queue lane.
 return [P(u,.519) for u in [13.2,11.85,10.46,9.13,7.28,5.04,2.08]]
def save_graph(folder,name,chains,coords):
 path=folder/('navigation_graph_ZUUU_'+name+'.cfg')
 lines=['[version]','major = 1','minor = 0','']
 ids=[];edges=[]
 nodes=[]
 for uid,pts,tags,world in chains:
  prev=None
  for i,p in enumerate(pts):
   title=f'{uid}n{i}'
   if prev:edges.append((f'{uid}e{i-1}',prev,title))
   ids.append(title)
   latlon=coords(p[:2]);alt=BASE+p[2]
   q=[f'[Node.{len(nodes)}]',f'name = {title}',f"pos = {latlon['lat']}, {latlon['lon']}, {alt:.5f}"]
   if not world:q+=['projectOnGround = 1']
   if tags.get(i):q+=['tag = '+tags[i]]
   if i==0 and 'GATE_TO_STAND_' in tags.get(i,''):q+=['isEnter = 1']
   if i==len(pts)-1:q+=['isExit = 1']
   nodes.append(q);prev=title
 lines+=['[MainGraph.0]','coordinate_system = world','nodes = '+', '.join(ids)]
 if edges:lines+=['edges = '+', '.join(k for k,_,_ in edges)]
 for q in nodes:lines+=['']+q
 for i,(key,a,b) in enumerate(edges):
  lines+=['',f'[Edge.{i}]',f'name = {key}',f'nodeStart = {a}',f'nodeEnd = {b}']
 path.write_text('\n'.join(lines)+'\n',encoding='ascii')
 return dict(graph=name,nodes=len(ids),edges=len(edges),components=len(chains),max_line=max(map(len,lines)))
def write(folder,net,coords,bus=None):
 folder=folder/'navigation_graph'
 folder.mkdir(parents=True,exist_ok=True)
 records=[];gates=defaultdict(list)
 links=json.loads(Path('data/fixed-links.json').read_bytes())
 plans={b['id']:b for b in net['bridges']}
 for s in net['stands']:
  n=s['number']
  if not s['jetway'] and not (bus and n in bus):continue
  if s['jetway']:
   gate=plans[n]['gate'];r=links[str(gate)];assert r['stand']==n
   queue=approach(gate)
   path=[tuple(q) for q in r['path'][1:]]
   # Last point just inside the stationary transfer ring. The articulated part is controlled by the sim.
   p=r['rotunda'];u=direction(p,r['portal'])
   path+=[(*shift(p,u,1.684),plans[n]['floor']+.026)]
   group='GATE';end='JETWAY_WAITING_SPOT'
  else:
   group,queue,path=bus[n]
   end='BUS_WAITING_SPOT'
  key=group+'_'+str(n)+'_NONE'
  tag='GATE_TO_STAND_'+key
  tags={i:'GATE_SEAT' for i in range(min(4,len(queue)-1))}
  tags[len(queue)-1]=tag
  gates[group].append((f'g{n}',queue,tags,True))
  assert math.dist(queue[-1],path[0])<.06,(n,queue[-1],path[0])
  path[0]=queue[-1]
  records.append(save_graph(folder,'gateToStand_'+key,[(f'w{n}',path,{0:tag,len(path)-1:end},True)],coords))
 for group,chains in gates.items():records.append(save_graph(folder,'gate_'+group,chains,coords))
 Path('data/passengers.json').write_text(json.dumps(records,indent=1))
 print('Passenger graphs',len(records),'nodes',sum(r['nodes'] for r in records),'max record',max(r['max_line'] for r in records))
 return records
