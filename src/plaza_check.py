"""Surface route clearances from the plaza deck and solid triangles of the actual model."""
import json, pickle
from pathlib import Path
from shapely import Polygon, Point, LineString, unary_union
import numpy as np
def test(g,record):
 report={};findings=[]
 for T,lines in record['paths'].items():
  deck=[];solids={}
  for (a,part,m,lod,n),data in g.items():
   if a!=T+'-Plaza' or lod<0:continue
   q=np.asarray(data).reshape(-1,n,5)[:,:,:3]
   if m=='walkdeck':
    deck.extend(Polygon(v[:,:2]) for v in q)
   else:
    q=q[(q[:,:,2].min(axis=1)<2.17)&(q[:,:,2].max(axis=1)>.301)]
    if len(q):
     solids.setdefault(part,[]).extend(Polygon(v[:,:2]).convex_hull for v in q)
  walk=unary_union(deck)
  n=0;length=0
  for j,r in enumerate(lines):
   p=LineString(r);length+=p.length;n+=int(p.length/.27)+1
   area=p.buffer(.387,cap_style='flat')
   if not walk.buffer(.02).covers(area):findings.append((T,j,'Gap',area.difference(walk).bounds))
   for part,shapes in solids.items():
    points=[s for s in shapes if s.intersects(area)]
    if points:findings.append((T,j,part,len(points),unary_union(points).bounds))
  report[T]=dict(deck_m2=round(walk.area,1),total_length_m=round(length,1),walks=len(lines),analysed_faces=sum(map(len,solids.values())))
 return report,findings
if __name__=='__main__':
 g=pickle.load(open('work/plaza.pkl','rb'))
 print(test(g,json.loads(Path('data/plaza.json').read_bytes())))
