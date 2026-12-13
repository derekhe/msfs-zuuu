"""Verify routing topology, hold-short cuts, static clearances and bridge kinematics.
These are geometric tests in model metres. Runtime testing is separate.
"""
from airfield import *
from contact import PROFILE
from shapely.strtree import STRtree
def check(data):
 pts=data['points'];ss={r['number']:r for r in data['stands']};bridges={b['id']:b for b in data['bridges']};problems=[]
 def issue(kind,*values):
  problems.append((kind,*values))
 def P(i):return pts[i]['xy']
 g=nx.Graph();taxi=nx.Graph();onrun=defaultdict(set);hp=[]
 for e in data['edges']:
  i,j,t=e['start'],e['end'],e['type']
  if g.has_edge(i,j) or i==j:issue('dup',i,j)
  d=dist(P(i),P(j))
  if d<1.45:issue('tiny',i,j)
  g.add_edge(i,j,weight=d,kind=t)
  if t=='TAXI':taxi.add_edge(i,j,weight=d)
  elif t=='RUNWAY':onrun[e['name']].update([i,j])
  if t=='PARKING':
   h=ss[pts[j]['number']]['heading'];err=delta(h,direction(P(i),P(j)))
   if err>4.4:issue('park-angle',pts[j]['number'],round(err,2))
 if not nx.is_connected(g):issue('disjoint')
 if len(pts)>4000:issue('point-limit',len(pts))
 if len(g)!=len(pts):issue('orphan',len(pts)-len(g))
 for i,k in enumerate(pts):
  if k['type']=='HOLD_SHORT':
   hp.append(i)
   if g.degree[i]!=2:issue('hp-degree',i)
 graph=g.copy()
 graph.remove_nodes_from(hp)
 rw=set.union(*onrun.values())
 air=nx.node_connected_component(graph,next(iter(ss.values()))['index'])
 if air.intersection(rw):issue('unguarded-runway',sorted(air.intersection(rw)))
 for n,r in ss.items():
  i=r['index']
  if i not in air or g.degree(i)!=1:issue('isolated-stand',n)
  if r['entry'] not in taxi:issue('taxi-entry',n)
  if (n in bridges)!=r['jetway']:issue('jetway-id',n)
 lengths={}
 for ref,nodes in onrun.items():
  left=sorted(nodes,key=lambda p:P(p)[1])
  for k,j in zip(ref.split('/'),(left[0],left[-1])):
   route=nx.single_source_dijkstra_path_length(g,j)
   lengths[k]=[round(f(route[r['index']] for r in ss.values())) for f in (min,max)]
 shapes={n:outline(r['xy'],r['heading'],{33.:64.99,26.5:51.96,19.5:35.95,18.5:35.95,15.:27.93}[r['radius']])for n,r in ss.items()}
 for n,v in shapes.items():
  if v.distance(buildings)<1.78:issue('wall',n)
  for m,k in shapes.items():
   if m>n and dist(ss[n]['xy'],ss[m]['xy'])<92 and k.distance(v)<1.99:issue('wing',n,m)
 for n,b in bridges.items():
  if b['fit']>50:issue('rotunda-fit',n)
  path=LineString([b['pivot'],b['door'][:2]])
  for j,poly in shapes.items():
   if j!=n and poly.distance(path)<2.3:issue('jetway-neighbour',n,j)
  if not 13.9<path.length<33.:issue('door-reach',n)
 rpt=dict(points=len(pts),links=len(g.edges),simulator_stands=len(ss),jetways=len(bridges),hold_short=len(hp),routed_threshold_pairs=len(ss)*len(lengths),distance_range_m=lengths,findings=problems)
 print('Network QA',json.dumps(rpt)[:710])
 return rpt
if __name__=='__main__':
 net=json.loads(Path('data/airfield.json').read_bytes());report=check(net)
 Path('data/network-test.json').write_text(json.dumps(report,indent=2))
 if report['findings']:raise SystemExit(1)

