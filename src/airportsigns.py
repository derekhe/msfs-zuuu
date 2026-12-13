"""Procedural MSFS taxiway direction and holding-point boards for the ZUUU ground graph."""
from collections import defaultdict
from math import *
from shapely import STRtree,Polygon,LineString,Point
from standdata import shift,direction
def sign_plan(net,obstacles):
 pts=net['points'];edges=net['edges'];adj=defaultdict(dict)
 def xy(i):return pts[i]['xy']
 def tangent(i,j):return direction(xy(i),xy(j))
 barriers=[];seen=[];result=[]
 for e in edges:
  a,b=e['start'],e['end'];t=e['type']
  if t=='TAXI':adj[a][b]=e['name'];adj[b][a]=e['name']
  r=e['width']/2 if t in ('TAXI','RUNWAY') else 6
  barriers.append(LineString([xy(a),xy(b)]).buffer(r+.97,quad_segs=3))
 for park in net['stands']:barriers.append(Point(park['xy']).buffer(park['radius']+1))
 for b in net['bridges']:barriers.append(LineString([b['start'],b['pivot'],b['idle']]).buffer(3.041))
 tree=STRtree(barriers+[obstacles])
 def add(o,h,label,spot,side=0):
  # Face the viewer approaching the sign. MSFS labels face +90 degrees from sign orientation.
  radius=2.91 if len(label)>9 else 2.2
  for f in ([0,-3,3,-6] if spot=='runway' else [0,5,-7,9,-12]):
   for d in (17.51,20.75,24.21,28.46):
    for s in ([side] if side else [1,-1]):
     p=shift(o,h,f,d*s)
     if min((dist(p,u) for u in seen),default=100)<(8 if spot=='runway' else 21):continue
     if tree.query(Point(p).buffer(radius),predicate='intersects').size:continue
     seen.append(p)
     result.append(dict(xy=p,heading=round((h+90)%360,3),label=label,size='SIZE4' if spot=='runway' else 'SIZE3',side='LEFT' if s>0 else 'RIGHT',kind=spot))
     return True
  return False
 for i,point in enumerate(pts):
  if point['type']!='HOLD_SHORT':continue
  h=point['towards'];x,y=point['xy'];r1,r2=point['runway'].split('/')
  # Relative order follows the view from the particular taxiway.
  ref=next(iter(adj[i].values()),'')
  label=('l['+ref+']' if ref else '')+'r'+('-'.join([r1,r2] if h>=180 else [r2,r1]))
  placed=sum(int(add((x,y),h,label,'runway',s)) for s in [1,-1])
  if not placed:raise RuntimeError(('Hold sign missing',i))
 def further(i,j,limit):
  pts0=[i,j];length=dist(xy(i),xy(j))
  while length<limit and len(adj[j])==2:
   t=next(m for m in adj[j] if m!=i)
   if t in pts0:break
   length+=dist(xy(j),xy(t));i,j=j,t;pts0.append(j)
  return pts0,length
 for i,lst in adj.items():
  names={n for n in lst.values() if n}
  if len(names)<2 or len(lst)<3:continue
  for j,n in lst.items():
   if not n:continue
   seq,len0=further(i,j,42.)
   if len0<32.8:continue
   h=tangent(seq[-1],i)
   options={}
   for b,txt in lst.items():
    if j==b or not txt or n==txt:continue
    q,dist0=further(i,b,34.)
    if dist0<4:continue
    a=tangent(i,q[-1]);da=(a-h+180)%360-180
    if abs(da)>149:continue
    ar=('^' if abs(da)<22 else ('\x60' if da<0 else "'") if abs(da)<63 else ('<' if da<0 else '>') if abs(da)<118 else ('/' if da<0 else '\\'))
    options[txt,ar]=da
   if not options:continue
   left=[];right=[]
   for (txt,arrow),da in sorted(options.items(),key=lambda a:a[1]):
    if da<0:left.append('d'+arrow+txt)
    else:right.append('d'+txt+arrow)
   label=''.join(left[-2:])+'l['+n+']'+''.join(right[:2])
   line=LineString([xy(k) for k in seq]);d=min(47,line.length-3)
   p=line.interpolate(d).coords[0];h=direction(p,line.interpolate(d-6).coords[0])
   if any(dist(u,p)<37 for u in seen):continue
   add(p,h,label,'direction')
 return result
