"""Convert measurements from the landside guide plans into local kerb centre lines.
Scenery geometry is regenerated in metres. Page graphics and drawings are not included.
"""
from transit_plan import *
from collections import defaultdict
from scipy.spatial import cKDTree
from shapely import get_parts, snap, line_merge
from shapely.ops import polygonize

def CAD(T):
 if T==2:return geom4()
 if (folder/'drawingsT1.txt').exists():data=(folder/'drawingsT1.txt').read_bytes()
 else:
  import pymupdf as pdf
  with pdf.open(folder/'hire1.pdf') as doc:data=doc[0].read_contents()
 chunks=re.split(rb'/OC /oc(\d+)\s+BDC\s+',data)
 layer=defaultdict(bytes)
 for j in range(1,len(chunks),2):
  k=int(chunks[j])
  if k in (8,15,19,34):layer[k]+=chunks[j+1]
 return layer
def xform(T,x,y):
 return site(x,y) if T==2 else (417.83-.016702*x,1670.118-.0167*y)
def paths(T,content):
 for b in content.split(b'q\n')[1:]:
  if b' cm\n'not in b:continue
  u,path=b.split(b' cm\n',1)
  q=u.rstrip().split(b'\n')[-1].split()
  if len(q)!=6:continue
  a,b0,c,d,e,f=map(float,q)
  def point(x,y):return xform(T,(x*a+y*c+e)/.12,(x*b0+y*d+f)/.12)
  coords=[]
  for s in path.split(b'\nS')[0].splitlines():
   parts=s.split()
   if len(parts)<2 or parts[-1] not in (b'm',b'l',b'c',b're'):continue
   nums=list(map(float,parts[:-1]))
   if parts[-1]==b're':
    x,y,w,h=nums
    coords=[point(i,j)for i,j in [(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]]
   elif parts[-1]==b'c':
    A=np.array([coords[-1],*[point(i,j)for i,j in zip(nums[::2],nums[1::2])]])
    for f0 in np.linspace(0,1,7)[1:]:
     f1=1-f0
     coords.append(tuple(np.array([f1**3,3*f1*f1*f0,3*f1*f0*f0,f0**3])@A))
   else:coords.append(point(*nums))
  if len(coords)>1 and LineString(coords).length>.155:yield coords
def measure(T,layer):
 # Reconnect short open arcs where the plotter rounded line ends separately.
 raw=list(paths(T,layer[12 if T==2 else 34]))
 endpoints=np.array([s[k] for s in raw for k in [0,-1]])
 tree=cKDTree(endpoints)
 for a in raw:
  for k in [0,-1]:
   pts=tree.query_ball_point(a[k],.188)
   if len(pts)>1:a[k]=tuple(np.mean(endpoints[pts],axis=0))
 paths0=[LineString(v).simplify(.068) for v in raw]
 net=unary_union(paths0)
 polys=[p.simplify(.127)for p in polygonize(net)if p.area>.51]
 # Store distinct curb chains for visual guidance even when imperfect survey joins
 # prevent closing a planting bed.
 lines=list(get_parts(line_merge(net)))
 print('Site T'+str(T),'edges',len(lines),'enclosures',len(polys),'arc m',round(net.length))
 def snap3(pts):return [[round(x,2),round(y,2)]for x,y in pts]
 return dict(chains=[snap3(g.simplify(.147).coords) for g in lines if g.length>.781],beds=[snap3(p.exterior.coords)for p in polys])
def tolls(T,layer):
 out=defaultdict(list)
 if T==2:
  for _,(u,v,w,h) in elements(layer[16]):
   if min(w,h)<45:continue
   x,y=site(u,v)
   name='Hout' if w<h else 'Hin' if y<320 else 'Fout' if y<430 else 'Ein'
   angle={'Hout':-90,'Hin':180,'Fout':0,'Ein':191.57}[name]
   out[name].append([x,y,angle,round(max(w,h)*.02864,2)])
 else:
  xs=defaultdict(list)
  for _,(u,v,w,h) in elements(layer[8]):
   x,y=xform(T,u,v)
   if 580<w<620 and h<96 and x>280:xs['Ain' if y>1500 else 'Dout'].append((x,y))
  for key,V in xs.items():
   a=sorted(V,key=lambda v:v[1])
   assert len(a)%2==0
   for p,q in zip(a[::2],a[1::2]):
    x,y=(np.array(p)+q)/2
    out[key].append([round(float(x),3),round(float(y),3),180.58 if key=='Ain' else 8.21,10.03])
 for key,g in out.items():g.sort(key=lambda q:q[0] if key=='Hout' else q[1])
 return dict(out)
if __name__=='__main__':
 data={}
 for T in (1,2):
  layer=CAD(T)
  result=measure(T,layer)
  result['islands']=tolls(T,layer)
  print('toll gates',[(k,len(v))for k,v in result['islands'].items()])
  data['T'+str(T)]=result
 Path('data/park-edges.json').write_text(json.dumps(data,separators=(',',':')))

