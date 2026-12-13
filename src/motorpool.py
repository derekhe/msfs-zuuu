"""Vehicle lane graph. The orientation of service links follows the parking path convention."""
from pathlib import Path
import json,math,copy,hashlib
from collections import defaultdict,Counter
from math import dist
import numpy as np
from shapely import Point,LineString,unary_union,STRtree
import shapely as sh
import networkx as nx
from groundservices import Fleet,STOPS,door,stop,vehicle
from groundmap import active,cache_grid
from scipy.sparse.csgraph import dijkstra

def paths(f):
 """Find apron-sharing paths between aircraft service areas, parking and boarding gates."""
 g=f.g;n=len(g.nodes)
 r=nx.Graph()
 # Penalise using staging places as through roads. Leave the leads themselves connected.
 occupied=unary_union(f.carparks).buffer(2.189,quad_segs=2)
 sh.prepare(occupied)
 mask=sh.contains_xy(occupied,g.nodes[:,0],g.nodes[:,1])
 lanes=g.graph.copy()
 w=lanes.data
 w[mask[lanes.indices]]*=12
 def route(sources,endpoints):
  source=set(sources)
  dd,pr,which=dijkstra(lanes,indices=sorted(source),min_only=True,return_predecessors=True)
  for pt in sorted(set(endpoints)):
   if not math.isfinite(dd[pt]):raise RuntimeError('Disconnected stop '+str(g.point(pt)))
   seen={pt}
   while pt not in source:
    start=pt;pt=int(pr[start]);assert pt>=0 and pt not in seen
    seen.add(pt)
    if r.has_edge(start,pt):continue
    r.add_edge(start,pt)
    # Encourage inter-sector travel on an already selected road.
    for a,b in [(start,pt),(pt,start)]:
     i=lanes.indptr[a]+np.searchsorted(lanes.indices[lanes.indptr[a]:lanes.indptr[a+1]],b)
     w[i]*=.692
  return dd
 roots={b['xml']['planeStandName']:f.link[i] for i,b in enumerate(f.rows) if b['xml']['standRole']=='GATE'}
 ends=defaultdict(list);depot=[]
 for i,row in enumerate(f.rows):
  x=row['xml']
  if x['standRole']=='PLANE':ends[x['planeStandName']].append(f.link[i])
  if x['standRole']=='PARKING':depot.append(f.link[i])
 # Do not force a detour via the central terminal. Shortest routings from the assigned bus bay.
 for k,p in roots.items():route([p],ends[k])
 route(list(r.nodes),depot)
 # Along the north-south ground-service corridor, connect the separate service branches.
 comp=sorted(nx.connected_components(r),key=len,reverse=True)
 if len(comp)>1:
  for q in comp[1:]:
   big=nx.node_connected_component(r,next(iter(comp[0])))
   if big.intersection(q):continue
   dd,pr,_=dijkstra(lanes,indices=list(big),min_only=True,return_predecessors=True)
   i=min(sorted(q),key=dd.__getitem__)
   while i not in big:
    j=int(pr[i]);assert j>=0
    r.add_edge(i,j);i=j
 # A raster corner cannot be crossed diagonally without a shared node.
 for a,b in list(r.edges):
  if not r.has_edge(a,b):continue
  x,y=g.point(a);u,v=g.point(b)
  if x==u or y==v:continue
  c,d=int(g.near((x,v))[1]),int(g.near((u,y))[1])
  if r.has_edge(c,d):
   r.remove_edge(a,b)
   r.add_edge(a,c);r.add_edge(c,b)
 assert nx.is_connected(r)
 return r

def compact(f,graph):
 g=f.g
 keys={x for x,d in graph.degree if d!=2}|set(f.link.values())
 roads=nx.Graph()
 def reduce(chain):
  pp=[g.point(i)for i in chain]
  # Limit corner changes; only merge if the entire drivable width still lies on the apron.
  def dp(a,b):
   if b==a+1:return
   A,B=pp[a],pp[b]
   x=B[0]-A[0];y=B[1]-A[1];L=math.hypot(x,y)
   if L<.001:
    cut=(a+b)//2
   else:
    dev,cut=max((abs((pp[i][0]-A[0])*y-(pp[i][1]-A[1])*x)/L,i)for i in range(a+1,b))
    if dev<2.12 and L<149 and f.m.free(LineString([A,B]).buffer(1.681,quad_segs=2)):
     roads.add_edge(chain[a],chain[b])
     return
    if dev<.01:cut=(a+b)//2
   for j,k in ((a,cut),(cut,b)):
    if k==j+1:roads.add_edge(chain[j],chain[k])
    else:dp(j,k)
  if len(chain)==2:roads.add_edge(*chain)
  else:dp(0,len(chain)-1)
 done=set()
 for i in sorted(keys):
  for j in sorted(graph.neighbors(i)):
   if (i,j) in done:continue
   seq=[i,j]
   while seq[-1] not in keys:
    seq.append(next(u for u in graph.neighbors(seq[-1])if u!=seq[-2]))
   done.add((i,j));done.add((seq[-1],seq[-2]))
   reduce(seq)
 # Terminal branches all lead to an actual service stand.
 assert set(f.link.values()).issubset(roads) and nx.is_connected(roads)
 return roads

def position(rows):
 v=Counter(r['xml']['standType']+' '+r['xml']['standRole'] for r in rows)
 print('Service inventory',dict(v))
def build(g):
 f=Fleet(g)
 miss=f.assigned();assert not miss,miss
 f.park()
 position(f.rows)
 graph=paths(f)
 r=compact(f,graph)
 keys=sorted(r)
 ix={i:j for j,i in enumerate(keys)}
 nodes=[{'xy':list(g.point(i)),'type':'NORMAL'}for i in keys]
 links=[[ix[a],ix[b]]for a,b in sorted(r.edges)]
 for i,b in enumerate(f.rows):
  links.append([ix[f.link[i]],len(nodes)])
  nodes.append(dict(xy=b['xy'],type='SERVICE',stand=b))
 edges=[dict(start=a,end=b,type='VEHICLE' if b<len(keys) else 'SERVICESTAND',width=5.281 if b<len(keys) else 4.561,name='') for a,b in links]
 # Graph report in local metres; all link indices use the service sub-graph.
 length=sum(dist(nodes[e['start']]['xy'],nodes[e['end']]['xy'])for e in edges if e['type']=='VEHICLE')
 data=dict(points=nodes,edges=edges,aircraft={str(n):door(n) for n in sorted(f.busmap)},laneLength=round(length,1))
 print('Vehicle graph',len(graph),len(nodes),len(links),'metres',data['laneLength'],'total airport nodes',len(g.env.net['points'])+len(nodes))
 return data

def check(g,d):
 nodes,edges=d['points'],d['edges']
 line=lambda e:LineString([nodes[e[k]]['xy']for k in ['start','end']])
 p=nx.Graph()
 failures=[]
 active=[]
 for j,e in enumerate(edges):
  a,b=e['start'],e['end']
  assert not p.has_edge(a,b) and a!=b
  assert nodes[a]['type']=='NORMAL'
  assert (nodes[b]['type']=='SERVICE')==(e['type']=='SERVICESTAND')
  s=line(e);p.add_edge(a,b,weight=s.length)
  if e['type']=='VEHICLE':active.append(s)
  if s.length<1.5 or not g.env.free(s.buffer(1.552,quad_segs=3)):
   failures.append((j,s.wkt))
 assert len(p)==len(nodes) and nx.is_connected(p)
 starts={};gates={};services={};positions=[];airframes={}
 bynumber={t['number']:t for t in g.env.net['stands']}
 for i,pt in enumerate(nodes):
  if pt['type']=='SERVICE':
   assert p.degree[i]==1
   x=pt['stand'];z=x['xml'];m=z['standType'];k=z['standRole']
   assert z['apronControlIndex']=='0'
   if k=='PARKING':
    starts.setdefault(m,[]).append(i)
    positions.append(vehicle(pt['xy'],x['heading'],m))
   if k=='GATE':gates[z['planeStandName']]=i
   if k=='PLANE':
    n=int(z['planeStandNumber']);services[n,m]=i
    assert z['planeStandSuffix']=='NONE'
    assert z['planeStandName']==STOPS[d['aircraft'][str(n)]][0]
 distances={t:nx.multi_source_dijkstra_path_length(p,L)for t,L in starts.items()}
 distance={}
 for n,b in bynumber.items():
  if b['jetway'] or b['category']=='RAMP_CARGO':continue
  gate=d['aircraft'][str(n)]
  x=gates[STOPS[gate][0]];bus=services[n,'BUS'];ramp=services[n,'RAMP']
  distance[n]=dict(gate=gate,gate_to_aircraft=round(nx.shortest_path_length(p,x,bus,weight='weight'),1),
    depot_to_gate=round(distances['BUS'][x],1),ramp_to_aircraft=round(distances['RAMP'][ramp],1))
 index=STRtree(active)
 conflicts=[(i,list(map(int,index.query(q,predicate='intersects'))))for i,q in enumerate(positions) if len(index.query(q,predicate='intersects'))]
 summary=dict(aircraft=len(distance),lanes=len(active),vehicle_stations=len(services),depots={k:len(v)for k,v in starts.items()},gates=len(gates),min_checked_half_width=1.552,bad_segments=failures,routes=distance,parked_vehicle_conflicts=conflicts)
 Path('data/service-audit.json').write_text(json.dumps(summary,indent=1))
 print('Service audit',len(distance),'stands',len(failures),'bad legs',len(conflicts),'occupied crossings',failures[:2],conflicts[:3])
 print('Longest bus and ramp legs',[(r,max((v[r],k)for k,v in distance.items()))for r in ('gate_to_aircraft','depot_to_gate','ramp_to_aircraft')])
 return summary

if __name__=='__main__':
 g=active();d=build(g)
 Path('work/test-vehicles.json').write_text(json.dumps(d,indent=1))
 check(g,d)


def paint(g,d):
 """Recover substantial through lanes as paired service edge lines. No centreline on a bus bay."""
 from shapely import MultiLineString
 m=g.env;nodes=d['points'];out=[]
 bounds=m.paving.buffer(-.84)
 edges=sh.line_merge(MultiLineString([[nodes[e[k]]['xy']for k in ('start','end')]for e in d['edges'] if e['type']=='VEHICLE']))
 keep=[]
 for p in getattr(edges,'geoms',[edges]):
  if p.length>16.1:keep.append(p)
 merged=unary_union(keep)
 no_paint=m.highways.buffer(15.2,quad_segs=2)
 stands=unary_union([Point(s['xy']).buffer(s['radius']*1.041,quad_segs=2) for s in m.net['stands']])
 apron=m.walk.difference(stands.union(no_paint))
 sh.prepare(apron)
 def put(kind,label,path):
  if len(path)>1:out.append([kind,label,[[round(x,3),round(y,3)]for x,y in path]])
 # Derive outside edges of the lane union. Intersections remain open.
 curb=merged.buffer(2.756,cap_style='flat',quad_segs=3).boundary.intersection(apron)
 def each(p):
  for a in getattr(p,'geoms',[p]):
   if a.geom_type in ['LineString','LinearRing'] and a.length>7.62:yield a.simplify(.214)
 for i,t in enumerate(each(curb)):
  if t.is_ring:
   cs=list(t.coords);half=len(cs)//2
   for side,l in enumerate((cs[:half+1],cs[half:])):put('EDGE_SERVICE_SOLID','Ground lane '+str(i)+'-'+str(side),l)
  else:put('EDGE_SERVICE_SOLID','Ground lane '+str(i),list(t.coords))
 for i,b in enumerate(nodes):
  if b['type']!='SERVICE':continue
  s=b['stand'];x=s['xml']
  if x['standRole']=='PLANE':continue
  v=vehicle(b['xy'],s['heading'],x['standType'])
  if not bounds.covers(v):continue
  corners=list(v.exterior.coords)[:4]
  for j in (0,2):
   put('EDGE_SERVICE_DASHED','Vehicle position '+str(i)+'-'+str(j),[corners[(j+1)%4],corners[(j+2)%4]])
 return out

def release(net,plan,signs):
 root=Path('data/services.json')
 src=Path('src')
 ref=['motorpool.py','groundservices.py','groundmap.py','buspaths.py','t2buspaths.py','satplan.py']
 identity=hashlib.sha256(b''.join((src/s).read_bytes()for s in ref)+str(Path('work/airport.pkl').stat().st_mtime_ns).encode()+plan['source'].encode()+json.dumps(signs,sort_keys=True).encode()).hexdigest()
 d=json.loads(root.read_bytes()) if root.exists() else {}
 if d.get('source')!=identity:
  g=cache_grid(net,plan,signs)
  d=build(g);res=check(g,d)
  assert not res['bad_segments'] and not res['parked_vehicle_conflicts']
  d['paint']=paint(g,d)
  d['source']=identity
  root.write_text(json.dumps(d,separators=(',',':')))
 return d
def apply(net,plan,signs):
 d=release(net,plan,signs)
 out=copy.deepcopy(net);n=len(out['points'])
 out['points'].extend(d['points'])
 for e in d['edges']:out['edges'].append(dict(e,start=e['start']+n,end=e['end']+n))
 bus={}
 for i,s in enumerate(out['stands']):
  k=s['number']
  if str(k) not in d['aircraft']:continue
  name,_,_,q,p=stop(d['aircraft'][str(k)])
  s['bus']=name;bus[k]=(name,list(q),list(p))
 return out,dict(plan,lines=plan['lines']+d['paint']),bus

