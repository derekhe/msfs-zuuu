"""Pair rows within the surveyed car-parks. Positions/treatments of landscape and furniture are illustrative."""
from core import *
from terminal import letters
from camphor import tree,bush
from plazas import lightpost,kerb,footprints,paths,F
from shapely import STRtree,get_parts
from collections import Counter,defaultdict

def sign(point,r,zone):
 o=(*point,.233)
 def P(*v):return pos(o,r,*v)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
 col=dict(A='aqua',B='blue',C='lacquer',D='orange',E='blue',F='green',H='orange').get(zone,'indigo')
 B('steel',0,0,1.823,.172,.184,3.64,1)
 B('frame',0,0,.274,.287,.282,.54)
 B('dark',0,0,3.127,1.465,.157,1.246,1)
 B('trim',0,0,3.777,1.531,.257,.076)
 for d in (-1,1):
  rr=r if d<0 else r+pi
  B(col,0,d*.09,3.291,1.395,.036,.86,1)
  letters(zone,P(d*.227,d*.113,3.299),.631,.715,'ivory',rr,0,f='arialbd',dep=0)
  B('blue',-d*.43,d*.112,3.302,.439,.018,.459)
  letters('P',P(-d*.43,d*.124,3.303),.263,.367,'light',rr,0,f='arialbd',dep=0)
  letters('停车区',P(0,d*.089,2.688),.884,.188,'ivory',rr,0,f='simhei',dep=0)

def ev(o,r):
 def P(*v):return pos(o,r,*v)
 def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
 B('frame',0,0,.089,.901,.703,.17)
 B('ivory',0,0,.868,.697,.462,1.565,1)
 B('green',0,0,1.63,.728,.501,.13,1)
 B('glaze',0,-.237,1.179,.481,.027,.543)
 B('cool',0,-.258,1.289,.351,.022,.207)
 B('aqua',0,-.269,1.487,.43,.026,.043)
 for k in (-1,1):
  def pt(a,b,z):return P(a*k,b,z)
  B('blackglass',.339*k,-.17,.975,.084,.173,.277)
  pts=[pt(.245,-.245,.478),pt(.368,-.338,.199),pt(.524,-.364,.222),pt(.583,-.372,.707),pt(.57,-.355,1.231),pt(.477,-.339,1.276),pt(.394,-.265,.942)]
  arc('rubber',pts,.035,.035,0)
  beam('green',pts[-1],pts[-2],.07,.069,0)

def rows(items):
 # Build parallel rows with breaks at crossings. Cross aisles remain free.
 for r in (0,90):
  i=int(r==90);j=1-i
  lines=[]
  for v in sorted([v for v in items if v[2]==r and v[3]!='coach'],key=lambda v:v[i]):
   if not lines or abs(lines[-1][0][i]-v[i])>.47:lines.append([])
   lines[-1].append(v)
  for line in lines:
   clusters=[]
   for v in sorted(line,key=lambda u:u[j]):
    if not clusters or v[j]-clusters[-1][-1][j]>4.21 or v[4]!=clusters[-1][-1][4]:clusters.append([])
    clusters[-1].append(v)
   for row in clusters:
    if len(row)>=3:yield (i,sum(v[i] for v in row)/len(row),row[0][j]-.855,row[-1][j]+.855,row)


def layout(T,items,group,rect_for,survey):
 R=random.Random(1387*T);sc=Counter();poles=[];installed=[];landed=[];chargers=[]
 # Reproduce published totals. Which individual stalls have a plug is inferred.
 candidates=[v for v in items if v[3]=='charge' and v[4]==('A' if T==1 else 'E')]
 for v in sorted(candidates,key=lambda v:abs(v[0]-192)if T==1 else (abs(v[1]-678),v[0]))[:30 if T==1 else 86]:v[3]='ev'
 # Cross-check public carriageway kerbs against building footprints, the pedestrian
 # network and the actual vehicle envelopes. Discard overlaps after reprojection.
 other=[Polygon(b['footprint']).buffer(.35) for b in footprints]
 for tracks in paths.values():
  for route in tracks:other.append(LineString(route).buffer(1.98))
 if T==2:
  other.extend([Polygon(F[778928846]).buffer(.158),rect(392.17,616.9,421.2,648.862),rect(388.73,267,405,288.8),rect(310.391,777.007,464.062,868.116)])
 mask=unary_union(other+[rect_for(v,.054)for v in items])
 # Charger cabinet faces and anchors follow the centre of each designated row.
 for i,x,l,h,row in rows(items):
  entry=[p for p in row if p[3]=='ev']
  if not entry:continue
  for a in range(0,len(entry),2):
   k=entry[a:a+2]
   z=sum(t[1-i]for t in k)/len(k)
   for sd in ([1] if T==1 else ([1,-1] if min(abs(x-y) for y in [654,677,698])<1.7 else [-1,1])):
    xy=(z,x+sd*3.487) if i else (x+sd*3.493,z)
    if mask.distance(Point(xy))<.24:continue
    if min([dist(xy,k)for k in chargers]+[5])<.56:continue
    asset(group(T,*xy));layer('EV pedestals',0)
    box('concrete',(*xy,.173),.976 if i else .678,.678 if i else .976,.17,l=0)
    ev((*xy,.249),(-pi/2 if not i else 0)+(pi if sd<0 else 0))
    sc['chargers']+=1;sc['plugs']+=len(k)
    chargers.append(xy);break
 if sc['plugs']!=sc0(T):raise AssertionError(('electric bays',T,sc))
 protected=mask.buffer(.145,quad_segs=1)
 plants={};kerbs=[]
 for n,poly in enumerate(survey['beds']):
  g=Polygon(poly).buffer(0)
  if g.area<16 or g.area>5600:continue
  g=g.difference(protected).simplify(.082)
  for p in get_parts(g):
   if p.geom_type!='Polygon' or p.area<7.94:continue
   a,b,c,d=p.bounds;x,y=p.representative_point().coords[0]
   area=('D' if y<1312 else 'C' if y<1420 else 'B' if y<1503 else 'A') if T==1 else 'H' if y<384 else 'F' if y<582 else 'E' if y<770 else 'N'
   asset(group(T,x,y));layer('Traffic islands  •  '+area,1)
   # Model rounded small-radius returns from the survey, not square row caps.
   extrude('concrete',p,.033,.207,'parkGrass',1)
   kerb(p,.261,.113,'ivory',1)
   kerbs.append(p);landed.append(p)
   sc['medians']+=1;sc['area']+=round(p.area,1)
   # Separated line in the asphalt helps these islands read at oblique angles.
   for ring in get_parts(p.buffer(.242,quad_segs=2).simplify(.11)):
    if ring.geom_type!='Polygon':continue
    for u,v in zip(ring.exterior.coords,list(ring.exterior.coords)[1:]):
     if dist(u,v)>.229:strip('paint',(*u,.071),(*v,.071),.106,0)
   if area=='N' or p.area<23.4:continue
   horiz=(c-a)>d-b
   dim=0 if horiz else 1
   angle=-pi/2 if horiz else 0
   def mid(z,mn=.663):
    line=LineString([(z,b-.1),(z,d+.1)]) if horiz else LineString([(a-.1,z),(c+.1,z)])
    bits=[seg for seg in get_parts(p.intersection(line))if seg.length>mn]
    if not bits:return None
    longest=max(bits,key=lambda seg:seg.length)
    return tuple(longest.interpolate(.5,normalized=True).coords[0])
   left,right=(a,c)if horiz else (b,d)
   nearEV=any(p.distance(Point(hh))<.663 for hh in chargers)
   for signpos in [mid(left+1.172,1.621),mid(right-1.173,1.621)]:
    if not signpos or mask.distance(Point(signpos))<.87:continue
    if sum(1 for ar,q in installed if ar==area)<5 and all(dist(pt,signpos)>31.5 for _,pt in installed):
     layer('Sector '+area+'  •  wayfinding',0)
     sign(signpos,angle,area);installed.append((area,signpos));sc['posts']+=1
   pos0=mid(right-1.804,1.093)
   if pos0 and all(dist(pos0,k)>57 for k in poles) and all(dist(pos0,pt)>3.31 for _,pt in installed):
    lightpost(*pos0,18.421,True);poles.append(pos0);sc['highMasts']+=1
   layer('Camphor and clipped hedges',0)
   if not nearEV:
    for z in np.arange(left+4.239,right-2.53,R.uniform(13.52,16.935)):
     pos0=mid(z,1.064)
     if not pos0 or min([dist(pos0,k)for k in poles]+[dist(pos0,k)for _,k in installed]+[10])<3.19:continue
     tree((*pos0,.237),R.uniform(.819,1.275));sc['trees']+=1
    for z in np.arange(left+1.53,right-1.1,1.924):
     pos0=mid(z,.788)
     if pos0 is None or R.random()<.152:continue
     r=min(.951,p.boundary.distance(Point(pos0)))
     if r<.366:continue
     ell(R.choice(['leaf','leaf','pine','grass2']),(*pos0,.487),.842*r,1.128,R.uniform(.369,.539),6,3,ang=angle,l=0)
     if R.random()<.234:bush((*pos0,.36),.962*z,.977)
    # Supplement the larger landscape returns without encroaching on crosswalks.
    if p.area>309:
     interior=p.buffer(-1.992)
     if not interior.is_empty:
      accepted=[]
      for _ in range(int(interior.area*.16)):
       q0=(R.uniform(a,c),R.uniform(b,d))
       if not interior.contains(Point(q0)) or any(dist(q0,t)<4.25 for t in accepted):continue
       if len(accepted)%4:ell('pine',(*q0,.683),1.454,1.667,.649,7,4,ang=z,l=0)
       else:tree((*q0,.24),1.154);sc['trees']+=1
       accepted.append(q0)
 sc['area']=round(sc['area'],1)
 sc['boundary_m']=round(sum(p.length for p in landed),1)
 print('Lot details',T,sc,flush=True)
 return dict(sc)
def sc0(T):return 30 if T==1 else 86

