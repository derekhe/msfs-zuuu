"""Stand configuration for the simulator. Coordinates are local X east, Y along 02.
The survey contains alternative nose-wheel lines. One occupiable spot per physical bay.
Never select a source feature by its position in the input file.
"""
from math import *
# Passenger portals use wayfinding numbering. The simulator refers to airside stands.
# Where the G pier was re-marked for larger aircraft, two passenger doors share a bay.
BRIDGE_PORTALS={n:(n,) for n in range(101,168) if n not in (133,148,163)}
BRIDGE_PORTALS.update({168:(168,169),169:(170,171),170:(172,173),171:(174,175),172:(176,),173:(177,)})
EXTERIOR_ID={gate:stand for stand,group in BRIDGE_PORTALS.items() for gate in group}
# Positions in this table are unambiguous OSM line endpoints near the given rounded coordinates.
# Fewer than half the mapped remote positions have individual OSM ref tags.
REMOTE={}
def row(start,points):
 for k,p in enumerate(points):
  assert (start+k) not in REMOTE
  REMOTE[start+k]=p
row(201,[(-262,1944),(-263,1985),(-267,2026),(-262,2065),(-263,2106),(-264,2148),(-266,2189),(-270,2230),(-268,2264),(-268,2350),(-268,2389),(-263,2429)])
row(213,[(-239,1965),(-240,2036),(-216,2093),(-212,2134),(-214,2175),(-215,2217),(-218,2256)])
row(224,[(-40,2246),(-118,2367),(-159,2376),(-201,2374),(-236,2368)])
row(229,[(-30,1964),(-40,2019)])
row(231,[(-228,2491),(-229,2566),(-228,2637),(-228,2711),(-230,2785),(-260,2885),(-260,2928),(-260,2971),(-270,3016)])
# Select centre lines, not simultaneous left and right variants.
row(313,[(-160,-515),(-115,-515),(-46,-493),(36,-489),(127,-491),(216,-490),(303,-489)])
row(320,[(494,-380),(494,-421),(484,-461)])
row(324,[(485,-521)])
row(326,[(690,-181),(688,-223),(686,-267),(686,-310),(692,-356),(694,-399),(691,-444),(692,-492),(688,-533),(691,-579)])
row(357,[(550,-814),(486,-825),(407,-827)])
row(361,[(297,-824),(200,-831),(133,-836),(0,-816),(-85,-838)])
row(401,[(728,-538),(814,-537),(923,-580),(1011,-662),(997,-806),(937,-866),(844,-967),(783,-1026),(722,-1086)])
row(410,[(671,-915),(701,-883),(736,-850)])
row(420,[(485,-992),(433,-1045),(380,-1097),(490,-1315),(551,-1256)])
# Merging to wider stands removes the older lead-ins at 309-312.
def provisional(n):
 if n in [102,103,104,106,107,112,114,120,121,123,124,131,132,134,135,146,147,149,150,161,162,164,165,168,169,170,171,172]:
  return 33.
 if n in (213,214,231,232,233,234,235) or 301<=n<=308 or 313<=n<=319 or 357<=n<=365 or 401<=n<=408 or 501<=n<=508:return 33.
 return 19.5
def basis(h):
 t=radians(h)
 return (sin(t),cos(t)),(-cos(t),sin(t))
def shift(a,h,f=0.,left=0.):
 F,L=basis(h)
 return tuple(round(v+u*f+w*left,3) for v,u,w in zip(a,F,L))
def direction(a,b):return degrees(atan2(b[0]-a[0],b[1]-a[1]))%360
def clean_heading(h):
 for unit in (90,45):
  y=round(h/unit)*unit
  if abs(y-h)<2.35:return y%360
 return round(h,2)%360

def source_lines(features):
 import networkx as nx
 p=nx.Graph();tax=set();refs={};line_refs={}
 for i,t,v in features:
  kind=t.get('aeroway')
  if kind=='taxiway':tax.update(map(tuple,v))
  if kind!='parking_position':continue
  pts=list(map(tuple,v));ref=t.get('ref','')
  if len(pts)==1:
   if ref.isdigit():refs[int(ref)]=pts[0]
   continue
  for a,b in zip(pts,pts[1:]):p.add_edge(a,b,weight=dist(a,b))
  if ref.isdigit():line_refs[int(ref)]=[pts[0],pts[-1]]
 ends={a for a in p if p.degree(a)==1 and a not in tax}
 for n,coords in line_refs.items():refs[n]=next(a for a in coords if a in ends)
 for n,target in REMOTE.items():
  tip=min(ends,key=lambda a:dist(a,target))
  if dist(tip,target)>1.5:raise ValueError((n,tip,target))
  refs[n]=tip
 assert len(set(refs.values()))==len(refs)
 return p,tax,refs
def slots(features):
 p,tax,ref=source_lines(features)
 result={}
 for n,tip in sorted(ref.items()):
  if 168<=n<180 or 301<=n<313:continue
  h=clean_heading(direction(next(iter(p[tip])),tip))
  result[n]=(tip,h,tip)
 # Repainted G pier and south apron. Keep the leading edge and local clearances.
 for n,members in BRIDGE_PORTALS.items():
  if n<168:continue
  if n>=172:
   tip=ref[members[0]]
   result[n]=(tip,clean_heading(direction(next(iter(p[tip])),tip)),tip)
  else:
   x=sum(ref[k][0] for k in members)*.5
   result[n]=((round(x,2),-62.5),0.,None)
 for n,x in enumerate([420.96,362.31,282.0,197.0,112.0,27.0,-58.0,-143.0],301):
  result[n]=((x,-413.),180.,None)
 # Centre of each 80-90 m composite stand. Do not enable its L/R subspots at the same time.
 for n,x in enumerate([-158.,-73.,12.,97.,182.,267.,352.],313):
  result[n]=((x,-492.),0.,None)
 return p,tax,dict(sorted(result.items()))

