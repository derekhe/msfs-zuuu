"""Native terrain-conforming airfield pavements, paint and apron lighting positions.
This survey-derived layout is shared between the MSFS package and the Blender previews.
"""
from pathlib import Path
from math import *
from collections import Counter
import json,uuid,shutil,hashlib,xml.etree.ElementTree as ET
from shapely import LineString,Polygon,Point,box,prepare,unary_union,set_precision,orient_polygons
from shapely.geometry import MultiPoint
from shapely.ops import substring
from shapely.strtree import STRtree
from standdata import shift,direction,basis
ROOT=Path('MSFS/PackageSources')
DIR='MaterialLibs/ctu-zuuu-pavement/'
# Tile sizes in metres. Joints are authored at five metre intervals.
TILES={'asphalt':('ASPHALT','CTU_asphalt.png',9.,.88),'slabs':('CEMENT','CTU_paving.png',20.,.81),'concrete':('CEMENT','CTU_stand.png',20.,.846),'runway':('ASPHALT','CTU_tarmac.png',12.,.87)}
GUID={k:'{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'ctu-zuuu-paving/'+k)).upper()+'}' for k in TILES}
def materials():
 folder=ROOT/DIR;dst=folder;dst.mkdir(exist_ok=True,parents=True)
 (folder/'Library.xml').write_text('<Library Version="1.1.0">\n</Library>\n',encoding='ascii')
 for key,(s,file,_,r) in TILES.items():
  t=ET.Element('Material',Version='1.4.0',Name='CTU_'+key,Guid=GUID[key],SurfaceType=s,Type='CODE_DIFFUSE',Metal='0.000000',Rough=str(r),Opacity='1.000000',BlendMode='Transparent')
  ET.SubElement(t,'TagList');ET.SubElement(t,'FlagList')
  tex=ET.SubElement(t,'TextureList')
  ET.SubElement(tex,'Texture',FileName=file,Binding='MTL_BITMAP_DECAL0')
  shutil.copyfile(ROOT/'modelLib/texture'/file,dst/file)
  (dst/(file+'.FLAGS')).write_text('_DEFAULT=+PRECOMPUTEDINVAVG+QUALITYHIGH\n',encoding='ascii')
  a=ET.SubElement(t,'Attributes')
  ET.SubElement(a,'Diffuse',Red='1',Green='1',Blue='1')
  ET.SubElement(a,'Emissive',Red='0',Green='0',Blue='0')
  ET.SubElement(a,'UVOffset',U='0',V='0');ET.SubElement(a,'UVScale',U='1',V='1');ET.SubElement(a,'UVRotate').text='0'
  ex=ET.SubElement(a,'ExtraParameters')
  for _ in range(12):ET.SubElement(ex,'Parameter',Value='0')
  ET.indent(t);ET.ElementTree(t).write(folder/('CTU_'+key+'.material'),encoding='utf-8')
def rings(g,lower=1.):
 if g.is_empty:return
 if g.geom_type=='Polygon':
  if g.area>=lower:yield g
 else:
  for p in getattr(g,'geoms',[]):yield from rings(p,lower)
def lines(g,minlen=.44):
 if g.is_empty:return
 if g.geom_type in ['LineString','LinearRing']:
  if g.length>minlen:yield g
 else:
  for q in getattr(g,'geoms',[]):yield from lines(q,minlen)
def slabs(g):
 # The SDK apron has a single exterior contour. Split across a hole if necessary.
 for p in rings(g,1.):
  a,b,c,d=p.bounds
  if p.interiors:
   m=Polygon(p.interiors[0]).representative_point()
   s=m.x if c-a>d-b else m.y
  elif len(p.exterior.coords)>145 or max(c-a,d-b)>825:
   s=(a+c)/2 if c-a>d-b else (b+d)/2
  else:
   yield orient_polygons(p,exterior_cw=True);continue
  if c-a>d-b:pair=box(a-1,b-1,s,d+1),box(s,b-1,c+1,d+1)
  else:pair=box(a-1,b-1,c+1,s),box(a-1,s,c+1,d+1)
  for cover in pair:yield from slabs(p.intersection(cover))
def pts(a):return [[round(x,3),round(y,3)] for x,y in a]
def base(net):
 from airfield import of,runways,buildings
 stands=net['stands'];points=net['points'];links=net['edges']
 path=lambda e:LineString([points[e[k]]['xy'] for k in ['start','end']])
 apron=[Polygon(v).buffer(0) for i,t,v in of('apron') if len(v)>2]
 fill=[(-79,-84,456,34),(-65,-74,142,805),(-8,690,151,858),(-50,802,68,1101),(26,1030,79,1747),(-156,1090,69,1142),(-155,1392,66,1437),(-158,1701,71,1752),(-79,341,130,418),(-79,716,130,802)]
 apron.extend(box(*q) for q in fill)
 for r in stands:
  q=r['xy'];h=r['heading'];radius=r['radius']
  apron.append(Polygon([shift(q,h,f*radius,y*radius) for f,y in [(1.14,1.03),(1.14,-1.03),(-1.1,-1.03),(-1.1,1.03)]]))
 # The northern pier overhang at 101 extends past the outline of the mapped apron.
 for b in net['bridges']:
  apron.append(MultiPoint([b['start'],b['pivot'],b['idle'],b['door'][:2]]).convex_hull.buffer(4.92,quad_segs=3))
 apron.extend(path(e).buffer(10.8,quad_segs=3) for e in links if e['type'] in ('PARKING','PATH'))
 apron=unary_union(apron).buffer(2.2,quad_segs=3).buffer(-1.8,quad_segs=3).simplify(.123)
 # Runway pavement and blast pads are owned by native Runway objects. Extend each
 # taxi surface only to the edge of that rendered runway. This includes unnamed links.
 strip=[];shoulders=[]
 for name,(v,w) in runways.items():
  h=direction(v[0],v[-1]);x=60 if name.startswith('02L') else 120
  rwy=LineString([shift(v[0],h,-x),shift(v[-1],h,x)])
  strip.append(rwy.buffer(w*.5-.23,cap_style=2));shoulders.append(rwy.buffer(w*.5+7.5,cap_style=2))
 strip=unary_union(strip);shoulders=unary_union(shoulders)
 main=[path(e) for e in links if e['type']=='TAXI']
 taxi=unary_union([p.buffer(11.58,quad_segs=4) for p in main])
 taxi=taxi.buffer(12.0,quad_segs=5).buffer(-12.,quad_segs=5).simplify(.134)
 edges=taxi.boundary.difference(apron.buffer(1.4).union(shoulders))
 margin=taxi.buffer(5.75,quad_segs=3).union(shoulders).difference(strip).simplify(.132)
 ground=apron.union(taxi).difference(strip).simplify(.106)
 # Keep coverage continuous over all pathway centre lines.
 union=ground.buffer(.462).union(strip.buffer(1.12))
 prepare(union)
 gap=[(e['start'],e['end']) for e in links if e['type']!='VEHICLE' and not union.covers(path(e))]
 assert not gap,gap[:5]
 return apron,margin,ground,edges
def ramp_plan(net):
 from airfield import buildings
 apron,margin,ground,edges=base(net)
 plan={'surfaces':[],'lines':[],'hatch':[],'stands':[],'masts':[]}
 def surface(k,g,priority):
  for p in slabs(set_precision(g,.023)):
   if p.is_valid and p.area>1.:plan['surfaces'].append([k,priority,pts(list(p.exterior.coords)[:-1])])
 # Overlapping layers are clipped where possible to reduce overdraw.
 surface('asphalt',margin.difference(ground.buffer(-.46)),0)
 surface('slabs',ground.difference(apron.buffer(-.42)),1)
 surface('concrete',apron,2)
 def trace(k,l,desc):
  coords=pts(l)
  if len(coords)>1 and any(q!=coords[0] for q in coords[1:]):plan['lines'].append([k,desc,coords])
 for line in lines(edges,3.):
  if line.is_ring:
   # Split closed boundary into two proper lines to avoid an SDK zero end tangent.
   for a,b in [(0,.5),(.5,1)]:
    trace('EDGE_LINE_SOLID',substring(line,a,b,normalized=True).coords,'TWY')
  else:trace('EDGE_LINE_SOLID',line.coords,'TWY')
 paint_stands(plan,net,ground,trace)
 poles(plan,net,ground)
 return plan
def paint_stands(plan,net,ground,trace):
 from airfield import buildings
 points=net['points'];stands=net['stands']
 axes=[LineString([points[e[k]]['xy'] for k in ['start','end']]) for e in net['edges'] if e['type']=='TAXI']
 # Prevent the red boundary cutting across through taxiways or adjacent aircraft parking.
 clear=ground.difference(buildings.buffer(.28)).difference(unary_union([e.buffer(6.35,quad_segs=2) for e in axes]))
 prepare(clear)
 centers=STRtree([Point(s['xy']) for s in stands])
 bridges={b['id']:b for b in net['bridges']}
 for d in stands:
  n=d['number'];o=d['xy'];h=d['heading'];r=d['radius'];f=dist(d['nose'],o)
  def P(u,v):return shift(o,h,u,v)
  def put(k,l,msg,cut=False):
   if cut:
    for g in lines(LineString(l).intersection(clear),1.32):trace(k,g.coords,msg+' '+str(n))
   else:trace(k,l,msg+' '+str(n))
  # Last metres to the nose-wheel stop. Avoid a duplicate stripe on the path to the stand.
  put('DEFAULT',[P(-.05,0),P(f,0)],'Nose')
  U=[f] if r==15 else [f-2.02,f] if r<=19.5 else [f-6.3,f-3.19,f]
  for j,v in enumerate(U):
   w=2.43 if j==len(U)-1 else 1.97
   put('WIDE_YELLOW',[P(v,-w),P(v,w)],'Stop')
  # Portable stairs and ground handling boxes parallel to the parking centreline.
  neighbours=centers.query(Point(o),predicate='dwithin',distance=2*r+53)
  heavy=r>25
  fw=max(r*.988,f+4.25);tail=-r*.956
  for s in [-1,1]:
   # Safe boundary constrained by the measured pitch of this row.
   lim=r*.966
   for i in neighbours:
    a=stands[i]
    if a['number']==n:continue
    u,v=basis(h);vec=[x-y for x,y in zip(a['xy'],o)]
    ax=sum(x*y for x,y in zip(vec,u));lat=s*sum(x*y for x,y in zip(vec,v))
    if abs(ax)<.67*r and lat>r*.7:lim=min(lim,lat*r/(r+a['radius'])-.25)
   line=[P(tail,s*lim*.744),P(tail,s*lim),P(fw-3.37,s*lim),P(fw,s*(lim-3.37)),P(fw,s*6.03)]
   put('WIDE_RED',line,'Envelope',True)
   if lim<14:continue
   w1=lim-5.2;w2=lim-1.82;u=fw-4.38;v=u-(10.7 if heavy else 7.34)
   equipment=[P(u,s*w1),P(u,s*w2),P(v,s*w2),P(v,s*w1)]
   if n in bridges and s==1:continue
   if clear.covers(Polygon(equipment)):
    put('EDGE_SERVICE_SOLID',equipment+[equipment[0]],'Handling')
    put('EDGE_SERVICE_SOLID',[P(v+2.7,s*w1),P(v+2.7,s*w2)],'Handling')
    put('EDGE_SERVICE_SOLID',[P(v+5.5,s*w1),P(v+5.5,s*w2)],'Handling')
   if d['jetway']:
    q=fw+4.357
    put('EDGE_SERVICE_SOLID',[P(q,s*.09),P(q,s*lim)],'Service front',True)
    put('EDGE_SERVICE_DASHED',[P(q+3.188,s*.09),P(q+3.188,s*lim)],'Service front',True)
  if d['jetway']:
   # Hatched swept wheel-head pocket on the left side. No turf markings through a pier.
   b=bridges[n]
   p=b['pivot'];a=b['axis'];k=10.15
   g=[shift(p,a,k+t,w) for t,w in [(-4.03,-2.38),(-4.03,2.38),(3.488,2.38),(3.488,-2.38)]]
   if ground.covers(Polygon(g)) and not buildings.intersects(Polygon(g)):
    put('SLIM_RED',g+[g[0]],'Bridge')
    plan['hatch'].append(['SLIM_RED',a+46,.86,pts(g),n])
  plan['stands'].append([n,shift(o,h,-r*.766),h])
def poles(plan,net,ground):
 from airfield import buildings,outline
 # Check every lighting mast against the complete aircraft, lead-in, taxi and bridge envelopes.
 avoid=[buildings.buffer(3.)];pts0=net['points']
 for st in net['stands']:
  q=st['xy'];h=st['heading'];r=st['radius']
  avoid.append(outline(q,h,min(r*2-1,65)).buffer(5.316))
  avoid.append(LineString([q,shift(q,h,r*1.88)]).buffer(6.8))
 for e in net['edges']:
  if e['type']=='VEHICLE':continue
  line=LineString([pts0[e[k]]['xy'] for k in ['start','end']])
  avoid.append(line.buffer(28.3 if e['type'] in ('TAXI','RUNWAY') else 12.1,quad_segs=3))
 for item in net['bridges']:
  p=item['pivot'];avoid.append(MultiPoint([p,item['idle'],item['door'][:2]]).convex_hull.buffer(5.131,quad_segs=4))
 for r in json.loads(Path('data/fixed-links.json').read_bytes()).values():
  avoid.append(LineString([r['portal'],r['rotunda']]).buffer(4.97))
  avoid.append(Point(r['portal']).buffer(6.531))
 index=STRtree(avoid);prepared=ground.buffer(1.12)
 prepare(prepared)
 for st in [s for s in net['stands'] if s['jetway']]+[s for s in net['stands'] if not s['jetway']]:
  n=st['number'];q=st['xy'];h=st['heading'];r=st['radius']
  # Favor wide spacings. Each light serves multiple aircraft.
  if any(dist(q,p[:2])<65 for p in plan['masts']):continue
  best=(1.e7,None)
  for f in (r*1.31,r*1.08,r*1.57,r*.82,r*1.86):
   for s in (-1,1):
    for d in (.784,.978,.577,1.361,.414):
     x,y=shift(q,h,f,d*r*s);p=Point(x,y)
     if index.query(p,predicate='intersects').size or not prepared.covers(p):continue
     v=min([102.]+[dist((x,y),j[:2]) for j in plan['masts']])
     if v<48:continue
     val=abs(f-r*1.29)+abs(d-1.)*r-v*.157
     if val<best[0]:best=(val,[x,y,28 if n<129 else 31])
  if best[1]:plan['masts'].append(best[1])
def layout(net):
 path=Path('data/ramp.json')
 h=hashlib.sha256(Path(__file__).read_bytes()+json.dumps(net,separators=(',',':')).encode()+Path('data/fixed-links.json').read_bytes()+Path('data/ctu.json').read_bytes()).hexdigest()
 if path.exists():
  plan=json.loads(path.read_bytes())
  if plan.get('source')==h:return plan
 plan=ramp_plan(net)
 plan['source']=h;path.write_text(json.dumps(plan,separators=(',',':')))
 return plan
def pavement(airport,plan,coords,heading):
 a=ET.SubElement(airport,'Aprons')
 def vertices(node,line):
  for p in line:ET.SubElement(node,'Vertex',**coords(p))
 for i,(k,p,l) in enumerate(plan['surfaces']):
  f=ET.SubElement(a,'Apron',displayName='CTU '+k+str(i),surface=GUID[k],drawSurface='TRUE',drawDetail='TRUE',localUV='FALSE',flipUV='FALSE',isRectangle='FALSE',priority=str(p),tiling=str(TILES[k][2]),heading=heading(0),falloff='-1',opacity='255',groundMerging='TRUE',excludeVegetationAround='TRUE',excludeVegetationInside='TRUE')
  vertices(f,l)
 q=ET.SubElement(airport,'PaintedElements')
 for k,name,l in plan['lines']:
  f=ET.SubElement(q,'PaintedLine',displayName=name,type=k,trueAngle='NONE',outlineType='NO_OUTLINE' if 'SERVICE' in k or 'RED' in k else 'LINE')
  vertices(f,l)
 for kind,h,w,coords0,n in plan['hatch']:
  node=ET.SubElement(q,'PaintedHatchedArea',displayName='Bridge '+str(n),heading=f'{(float(heading(h))+90)%180-90:.5f}',spacing=str(w),type=kind)
  vertices(node,coords0)
if __name__=='__main__':
 data=layout(json.loads(Path('data/airfield.json').read_bytes()))
 print('Pavements',Counter(x[0] for x in data['surfaces']),'paint',Counter(x[0] for x in data['lines']),'pockets',len(data['hatch']),'masts',len(data['masts']))
