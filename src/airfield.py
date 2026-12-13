"""Build a single MSFS taxi network from surveyed OSM centre lines, including parking.
All XY coordinates live in the same metric frame as the terminals (see layout.py).
The exported airport adds ground facilities. Procedures and electronic navaids
are provided by the active simulator database.
"""
import json,os
from pathlib import Path
from math import *
from collections import defaultdict,Counter
from itertools import combinations
import networkx as nx
from shapely.geometry import Point,LineString,Polygon,box
from shapely import unary_union,prepare
from standdata import basis,shift,direction,clean_heading,BRIDGE_PORTALS,slots,provisional
from exclusions import masks
os.chdir(Path(__file__).resolve().parents[1])
meta=json.loads(Path("data/ctu.json").read_bytes())
features=meta['features']
def of(k):return [(fid,t,list(map(tuple,v))) for fid,t,v in features if t.get('aeroway')==k]
def xy(p):return tuple(round(float(x),3) for x in p)
def mid(a,b,t=.5):return xy(tuple(i*(1-t)+j*t for i,j in zip(a,b)))
def delta(a,b):return abs((a-b+180)%360-180)
runways={t['ref']:(line if line[0][1]<line[-1][1] else line[::-1],float(t['width'])) for _,t,line in of('runway')}
def surfaces():
 # Actual boarding floor geometry for parking clearance. The antiautogen polygons include
 # overhangs and buffer strips that would be too conservative for the pier openings.
 from gateplan import width
 objs=[box(54,1090,112,1742.5),box(69,1254,155,1575),box(60,776,92,1096),box(126.5,-20,168,777),box(145,117,298,631)]
 for y in [1725,1414.5,1120]:objs.append(box(-152,y-17.5,72,y+17.5))
 for x,X,y,east in [(-65.8,146,y,False)for y in [756,378,0]]+[(145,385,1.5,True)]:
  u=[x+(X-x)*i/16 for i in range(17)]
  objs.append(Polygon([(v,y+s*width(v,east)) for s in [1,-1] for v in (u if s>0 else u[::-1])]))
 objs.extend([shape.buffer(-4.75) for k,shape in masks(features).items() if k not in ('T1','T2','Transfer')])
 return unary_union(objs)
buildings=surfaces()
prepare(buildings)
publishedHolds={v[0] for _,t,v in of('holding_position')}
def raw():
 g=nx.Graph()
 for i,t,line in of('taxiway'):
  ref=t.get('ref','')
  if not ref:
   if abs(line[0][0]+618)<3 and abs(line[0][1]-1332)<3:ref='A6'
   elif any(y>1880 and abs(x-53)<5 for x,y in line):ref='H5'
   elif len(line)>15 and -20<line[0][0]<-10 and 1570<line[0][1]<1590:ref='H4'
  for a,b in zip(line,line[1:]):
   if a!=b and (ref or not g.has_edge(a,b)):g.add_edge(a,b,ref=ref,kind='TAXI',width=23.)
 for ref,(v,w) in runways.items():
  for a,b in zip(v,v[1:]):g.add_edge(a,b,ref=ref,kind='RUNWAY',width=w)
 assert nx.is_connected(g)
 return g
def split(g,a,b,p):
 p=xy(p)
 if p==a or p==b:return p
 attrs=g[a][b].copy();g.remove_edge(a,b)
 g.add_edge(a,p,**attrs);g.add_edge(p,b,**attrs)
 return p
def place_holds(g):
 # Existing HPs include apron reporting points. Only runway entries are ATC HOLD_SHORT.
 hp={}
 for ref,(line,w) in runways.items():
  r=LineString([line[0],line[-1]])
  limit=90. if w==45 else 105.
  entries=[]
  for a,b,k in list(g.edges(data='kind')):
   if k!='TAXI':continue
   da,db=r.distance(Point(a)),r.distance(Point(b))
   if (da<limit)==(db<limit):continue
   if da>db:a,b,da,db=b,a,db,da
   if max(abs(a[0]-line[0][0]),abs(b[0]-line[0][0]))>390:continue
   p=mid(a,b,(limit-da)/(db-da))
   if dist(a,p)<2.5:p=a
   elif dist(b,p)<2.5:p=b
   elif a in publishedHolds and dist(a,p)<5:p=a
   elif b in publishedHolds and dist(b,p)<5:p=b
   p=split(g,a,b,p)
   entries.append(p)
  inside=set(n for n in g if r.distance(Point(n))<limit+4 and n not in entries)
  component=nx.node_connected_component(g.subgraph(inside),line[0])
  for p in entries:
   inbound=[a for a in g[p] if a in component]
   if not inbound:continue
   hp[p]={'runway':ref,'towards':round(direction(p,inbound[0]),3)}
 return hp
def contact_edges(g,stand,h,max_m=252):
 # Intersection along the stand axis gives straight pushback with a generous turning radius.
 a=LineString([stand,shift(stand,h,-max_m)])
 options=[]
 x0,y0,x1,y1=a.bounds
 for s,e,k in g.edges(data=True):
  if k['kind']!='TAXI' or min(dist(s,stand),dist(e,stand))>max_m+220:continue
  if (max(s[0],e[0])<x0 or min(s[0],e[0])>x1 or max(s[1],e[1])<y0 or min(s[1],e[1])>y1):continue
  v=LineString([s,e]).intersection(a)
  if v.is_empty or v.geom_type!='Point':continue
  u=xy(v.coords[0]);d=dist(stand,u)
  if d<9:continue
  angle=abs(90-delta(direction(s,e),h))
  priority=(0 if k['ref'] else 16)+angle*.48+d
  if angle<68:options.append((priority,d,u,s,e))
 return sorted(options)
def outline(o,h,span):
 # Approximate clearance envelope (nose, tips, swept wing, tailplane) for static checks.
 length=span*1.086 if span>47 else span*1.135
 pts=[(.5,.009),(.45,.049),(.11,.066),(-.114,.5),(-.16,.493),(-.073,.068),(-.339,.053),(-.441,.181),(-.49,.171),(-.46,.044),(-.5,.012)]
 return Polygon([shift(o,h,length*f,span*y*j) for j in (1,-1) for f,y in (pts if j==1 else pts[::-1])]).buffer(.34)
from functools import lru_cache
@lru_cache(None)
def sizing(num,nose,h,r):
 shift_m=min(25.3,r*.62)
 o=shift(nose,h,-shift_m)
 return o,outline(o,h,min(64.98 if r>=33 else 51.98 if r>=26 else 35.97,2*r-1))
def parking():
 p,tax,src=slots(features)
 sizes={n:provisional(n) for n in src}
 # Closely spaced, angled positions cannot all accept the nominal maximum wingspan.
 # Select the largest non-overlapping static arrangement for each neighbourhood.
 while True:
  dims={k:sizing(k,a,h,sizes[k]) for k,(a,h,_) in src.items()}
  reductions=Counter()
  for n,(o,poly) in dims.items():
   if not buildings.disjoint(poly.buffer(1.8)):reductions[n]+=2
   for j,(b,p2) in dims.items():
    if j>=n or dist(o,b)>90:continue
    if poly.distance(p2)<2 or dist(o,b)<sizes[n]+sizes[j]+.25:
     worst=n if sizes[n]>sizes[j] or (sizes[n]==sizes[j] and n%2==0) else j
     if sizes[worst]<=15:worst=j if worst==n else n
     reductions[worst]+=1
  if not reductions:break
  ok=[n for n in reductions if sizes[n]>15]
  if not ok:break
  k=max(ok,key=lambda k:(reductions[k],sizes[k],-k))
  sizes[k]={33.:26.5,26.5:19.5,19.5:18.5,18.5:15.}[sizes[k]]
 rec={}
 for n,(a,h,tip) in src.items():
  pos=dims[n][0];r=sizes[n];contact=n in BRIDGE_PORTALS
  cat=('GATE_HEAVY' if r>=26 else ('GATE_MEDIUM' if r>=18 else 'GATE_SMALL')) if contact else ('RAMP_CARGO' if n>=500 or 357<=n<=365 else ('RAMP_GA_LARGE' if r>22 else 'RAMP_GA_MEDIUM'))
  rec[n]=dict(number=n,xy=pos,nose=a,heading=h,radius=r,ref=tip,category=cat,jetway=contact,doors=BRIDGE_PORTALS.get(n,()))
 return rec,p,tax
if __name__=='__main__' and '--inspect' in __import__('sys').argv:
 g=raw();hp=place_holds(g);print('raw',len(g),'holds',len(hp))
 rec,p,tax=parking();print(Counter((r['category'],r['radius']) for r in rec.values()))
 for r in rec.values():
  if r['radius']<18 or not contact_edges(g,r['xy'],r['heading']):print('review',r['number'],r['xy'],r['radius'],r['heading'])

def link_stands(g,rec,p,tax):
 # Native parking IDs and normal points share the same MSFS index space.
 # Direct connections are preferred. Keep OSM curves at confined pier heads.
 _,chains=nx.multi_source_dijkstra(p,sorted(tax.intersection(p)),weight='weight')
 for n,r in rec.items():
  o,h,tip,rad=r['xy'],r['heading'],r.pop('ref'),r['radius']
  opts=contact_edges(g,o,h)
  src=chains.get(tip,[]) if tip else []
  heading_err=0
  if src:
   heading_err=delta(h,direction(src[0],o))
   if len(src)>2 and dist(src[-2],tip)<rad*.6:heading_err=180
  # Use surveyed turn-in at angle stands. Ordinary T-junctions are interpolated.
  if src and (not opts or (heading_err>12.5 and opts[0][1]>108) or opts[0][1]>1.3*dist(src[0],o)):
   seq=src[:-1]
   while len(seq)>1 and dist(seq[-1],o)<max(rad+2.,29.):seq=seq[:-1]
   chain=[xy(a) for a in LineString(seq+[o]).simplify(1.55).coords]
   if delta(direction(chain[-2],o),h)>4.25:
    align=shift(o,h,-max(23.,rad+1))
    chain.insert(-1,align)
  else:
   if not opts:raise ValueError(('no lead',n))
   _,d,u,a,b=opts[0]
   if dist(u,a)<2.8:u=a
   elif dist(u,b)<2.8:u=b
   foot=split(g,a,b,u)
   chain=[foot,o]
  if chain[0] not in g:raise ValueError(('missing toe',n))
  if o in g:raise ValueError(('parking on existing node',n))
  for a,b in zip(chain,chain[1:]):
   if g.has_edge(a,b):continue
   g.add_edge(a,b,ref='',kind='PARKING' if b==o else 'PATH',width=18. if rad<23 else 24.)
  r.update(entry=chain[0])
def simplify(g,protected,eps=.74):
 # Collapse only along a homogeneous degree-2 path, never through an intersection.
 skip=set(protected)|{a for a in g if g.degree(a)!=2 or len({(d['kind'],d['ref']) for d in g[a].values()})>1}
 seen=set();out=nx.Graph()
 for a in sorted(skip):
  for b in g[a]:
   if (a,b) in seen:continue
   line=[a,b];seen.add((b,a));seen.add((a,b))
   while b not in skip:
    c=next(n for n in g[b] if n!=line[-2])
    seen.add((c,b));seen.add((b,c));b=c;line.append(c)
   attrs=g[a][line[1]]
   if len(line)>2:
    reduced=list(LineString(line).simplify(eps,preserve_topology=False).coords)
    if len(reduced)>2 or not g.has_edge(a,b) and not out.has_edge(a,b):line=reduced
   for s,e in zip(line,line[1:]):
    if s!=e:out.add_edge(s,e,**attrs)
 assert len(seen)==g.number_of_edges()*2
 # Remove near-duplicates left by curved OSM splines at the intersection seams.
 for a,b in sorted(list(out.edges()),key=lambda v:dist(*v)):
  if not out.has_edge(a,b) or dist(a,b)>=1.48:continue
  if b in protected or (out.degree[b]>out.degree[a] and a not in protected):a,b=b,a
  if b in protected:continue
  for e,d in list(out[b].items()):
   if e!=a and not out.has_edge(a,e):out.add_edge(a,e,**d)
  out.remove_node(b)
 assert nx.is_connected(out)
 return out
def decorate(g):
 # Preserve surveyed names, including H4 / H5. Label short turn fillets
 # with the road they join most closely. Avoid propagating across intersections.
 for n in sorted(g):
  if g.degree[n]==2:continue
  for p,attrs in list(g[n].items()):
   if attrs['kind']!='TAXI' or attrs['ref']:continue
   line=[n,p]
   while g.degree[p]==2 and len(line)<30:
    q=next(x for x in g[p] if x!=line[-2])
    if g[p][q]['ref'] or g[p][q]['kind']!='TAXI':break
    line.append(q);p=q
   matches=[]
   for a,b in [(line[0],line[1]),(line[-1],line[-2])]:
    for t,info in g[a].items():
     if info['ref'] and info['kind']=='TAXI':matches.append((delta(direction(t,a),direction(a,b)),info['ref']))
   if matches and min(matches)[0]<40 and LineString(line).length<230:
    for a,b in zip(line,line[1:]):g[a][b]['ref']=min(matches)[1]
def pack(g,hp,rec):
 idx={p:i for i,p in enumerate(sorted(g))}
 spot={r['xy']:k for k,r in rec.items()}
 points=[];edges=[]
 for p,i in idx.items():
  pt=dict(xy=p,type='NORMAL')
  if p in hp:pt.update(type='HOLD_SHORT',**hp[p])
  elif p in spot:pt.update(type='PARKING',number=spot[p])
  elif p in publishedHolds:pt.update(intermediate=True)
  points.append(pt)
 for a,b,d in g.edges(data=True):
  if (a in spot) or d['kind']=='RUNWAY' and a[1]>b[1]:a,b=b,a
  if a in hp and delta(direction(a,b),hp[a]['towards'])>90:a,b=b,a
  elif b in hp and delta(direction(b,a),hp[b]['towards'])<90:a,b=b,a
  edges.append(dict(start=idx[a],end=idx[b],type=d['kind'],name=d['ref'],width=d['width']))
 for k,r in rec.items():
  r.update(index=idx[r['xy']],entry=idx[r['entry']])
 return dict(points=points,edges=sorted(edges,key=lambda v:(v['start'],v['end'])),stands=list(rec.values()))
def generate():
 g=raw();hp=place_holds(g)
 rec,p,tax=parking();link_stands(g,rec,p,tax)
 fixed=set(hp)|{p for p in publishedHolds if p in g}|{a for v,w in runways.values() for a in v if g.degree[a]>2 or a in (v[0],v[-1])}
 fixed.update(a for r in rec.values() for a in (r['entry'],r['xy']))
 g=simplify(g,fixed);decorate(g)
 from contact import plans
 bridges=plans(rec,buildings,outline)
 data=pack(g,hp,rec);data['bridges']=list(bridges.values())
 return data
def report(net):
 pts=net['points'];links=net['edges'];stands=net['stands']
 print('Points',len(pts),Counter(r['type'] for r in pts),'connections',len(links),Counter(r['type'] for r in links))
 print('Stands',len(stands),'contact',sum(r['jetway'] for r in stands),'holds',sum(p['type']=='HOLD_SHORT' for p in pts),'named',len({p['name'] for p in links if p['name']}))
 print('Shortest segment',min(dist(pts[e['start']]['xy'],pts[e['end']]['xy']) for e in links))
if __name__=='__main__' and '--inspect' not in __import__('sys').argv:
 net=generate()
 report(net)
 Path('data/airfield.json').write_text(json.dumps(net,separators=(',',':')))

