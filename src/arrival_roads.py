"""Passenger vehicle approach and exit, markings and payment islands.
All barriers are static scenery, physically separate from MSFS taxiways.
"""
from core import *
from terminal import letters
from shapely import get_parts
from plazas import kerb,building,lamp,meadow,lightpost,footprints,paths
from curbtaxis import sedan
from collections import Counter
F={i:p for i,t,p in features}
def arrow(o,r,L=4.015,m='paint',l=0):
 def P(x,y):return pos(o,r,x*L,y*L,0)
 strip(m,P(-.5,0),P(.204,0),L*.096,l)
 face(m,[P(.154,-.151),P(.50,0),P(.154,.151)],l=l)
def portal(o,r,message,subtitle,width=9.611):
 # suspended over the middle lanes, readable from the driver's side
 def P(*v):return pos(o,r,*v)
 def B(mt,x,y,z,w,d,h,l=0):box(mt,P(x,y,z),w,d,h,r,l)
 B('frame',.036,0,0,.176,width+.089,1.419,1)
 B('blue',-.067,0,0,.054,width,1.327,1)
 B('cool',-.105,0,-.638,.031,width-.081,.036)
 B('cool',-.105,0,.638,.031,width-.081,.036)
 B('ivory',-.122,width*.384,0,.041,1.23,1.16)
 B('blue',-.151,width*.384,0,.026,1.105,1.061)
 letters('P',P(-.175,width*.384,0),.723,.881,'light',r-pi/2,0,f='arialbd',dep=0)
 letters(message,P(-.11,-.615,.184),min(width*.643,len(message)*.988),.636,'light',r-pi/2,0,f='simhei',dep=0)
 letters(subtitle,P(-.11,-.615,-.357),min(width*.65,len(subtitle)*.211),.198,'ivory',r-pi/2,0,f='arialbd',dep=0)
def tollbanks(T,survey,group,sc):
 rng=random.Random(T*162523)
 for name,g in survey['islands'].items():
  x,y,r,L=g[0];r=radians(r);U,Y=axis(r)
  slots=sorted(g,key=lambda p:-sin(r)*p[0]+cos(r)*p[1])
  x,y=((a+b)*.5 for a,b in zip(slots[0][:2],slots[-1][:2]))
  entering=name.endswith('in')
  hail=name.startswith('H')
  width=dist(slots[0][:2],slots[-1][:2])
  asset(group(T,x,y));layer(name+'  •  access canopy',1)
  def Q(*c):return pos((x,y,.054),r,*c)
  def Beam(m,a,b,c,u,v,w,l=1):box(m,Q(a,b,c),u,v,w,r,l)
  from parkroof import canopy,booth,edging
  length=12.44 if T==2 else 10.45
  canopy((x,y,.054),r,width,length,entering)
  # Projected roof outline only. Leave drive lanes free at street level.
  building('Car park '+name+' canopy',Polygon([Q(a*length*.5,b*width*.5,0)[:2]for a,b in [(-1,-1),(1,-1),(1,1),(-1,1)]]))
  for k,entry in enumerate(slots):
   a,b,_,D=entry;h=1.821 if T==1 else 1.469
   o=(a,b,.056)
   def P(*c):return pos(o,r,*c)
   def B(m,a,b,c,w,d,h,l=0):box(m,P(a,b,c),w,d,h,r,l)
   path=LineString([P(s*(D-h)*.5,0,0)[:2]for s in (-1,1)])
   base=path.buffer(h*.5,quad_segs=4)
   extrude('concrete',base,.022,.213,'slab',1)
   edging(P,D,h,entering)
   sc['islands']+=1
   for side in (-1,1):
    v0=side*(.287*length)
    cyl('ivory',*P(v0,0,.183),4.981,.181,10,l=1)
    for ss in (-1,1):
     beam('ivory',P(v0,0,3.727),P(v0+ss*1.212,0,5.152),.123,.113,0)
     beam('ivory',P(v0,0,3.819),P(v0,ss*1.325,5.167),.095,.108,0)
    if not entering and side<0 and k%2==1:
     a=P(v0+1.136,-.242,4.613)
     cyl('gold',*add(a,(0,0,-.46)),.968,.041,6,l=0)
     ell('red',a,.305,.312,.229,10,5,l=0)
     cyl('gold',*add(a,(0,0,-.259)),.087,.116,7,l=0)
   if k==0:continue
   sc['lanes']+=1
   gap=dist(entry[:2],slots[k-1][:2])
   if not 3.94<gap<7.35:raise AssertionError(('toll pitch',name,k,gap))
   Lq=gap-h+.212
   open0=k in [1,4,8] or (k==2 and name in ['Ain','Fout'])
   ymid=-gap*.5
   B('frame',0,ymid,5.044,3.112,.314,.097)
   B('light',0,ymid,4.981,3.027,.277,.039,1)
   if k%3==1:lamp(*P(0,ymid,4.863),18)
   # Booth or unattended pay/display column serving the left window of a vehicle.
   if not entering:booth(P,r)
   else:
    B('dark',-.667,-.274,.971,.561,.448,1.551,1)
    B('glaze',-.667,-.522,1.432,.486,.065,.534)
    B('cool',-.667,-.563,1.472,.413,.036,.198)
    B('frame',-.667,-.542,.941,.335,.117,.119)
    B('ivory',-.667,-.271,1.814,.643,.591,.132)
   B('dark',1.341,-.394,.712,.384,.381,1.089,1)
   B('rubber',1.341,-.401,1.318,.408,.411,.163)
   tilt=radians(rng.uniform(61,73)if open0 else .33)
   def pt(t):return P(1.34,-h*.47-Lq*cos(tilt)*t,1.199+Lq*t*sin(tilt))
   # Keep raised arms below the canopy. All geometry stays inside the lane pitch.
   Lq=min(Lq,3.634)
   for j in range(9):beam('ivory' if j%2 else 'blue',pt(j/9),pt((j+1)/9),.086,.131,0)
   z1=P(-2.719,-.293,.19)
   cyl('dark',*z1,1.544,.064,6,l=0)
   B('frame',-2.781,-.299,1.637,.31,.42,.372)
   B('silver',-2.784,-.3,1.866,.407,.481,.093)
   B('glaze',-2.895,-.297,1.629,.059,.328,.271)
   t0=(-5.767 if T==1 else -6.742)
   strip('paint',P(t0,ymid-gap*.288,.017),P(t0,ymid+gap*.288,.017),.296,0)
   if not (entering and name!='Ein'):arrow(P(t0-3.163,ymid,.017),r,3.399)
   else:arrow(P(-4.018,ymid,.017),r,2.911)
   if k in [2,5] and name not in ['Hout','Ain','Hin']:sedan(P(-4.387,ymid,.004),r,False,k%2,'car' if k%2 else 'greyblue')


def routes(T,survey,group,sc,items,rect_for):
 # Drive paths fitted to plotted medians and road crossings. They are not AI waypoints.
 ob=[Polygon(p['footprint']).buffer(.25) for p in footprints]
 ob +=[Polygon(p).buffer(.13) for p in survey['beds'] if Polygon(p).area>5.]
 ob +=[rect_for(p,.039).buffer(.06) for p in items]
 if T==2:ob.extend([rect(325.945,309.213,381.46,439.99),Polygon(F[778928846]),rect(386,296,413,473),rect(388.73,267,405,288.8)])
 else:ob.extend([rect(164,1347,204.943,1487),rect(182.683,1404.96,281.27,1436.62),rect(158.69,1391.512,175.136,1444.653)])
 mask=unary_union(ob)
 def zone(x,y):
  asset(group(T,x,y))
  layer('Public access • lane markings',0)
 def line(p,q,colour='paint',width=.132,seg=2.91,gap=3.87,level=0,height=.071):
  v=LineString([p,q])
  for bit in get_parts(v.difference(mask)):
   if bit.geom_type!='LineString' or bit.length<1.03:continue
   a,b=bit.coords[0],bit.coords[-1]
   zone(*bit.centroid.coords[0])
   if gap:dashes(colour,(*a,height),(*b,height),width,seg,gap,level)
   else:strip(colour,(*a,height),(*b,height),width,level)
   sc['paintSpan_m']+=round(bit.length)
 def road(axis,value,st,en,lanes=1,spacing=3.23):
  def pt(x,d=0):return (x,value+d) if axis==0 else (value+d,x)
  if lanes>1:
   for i in range(1,lanes):
    d=(i-lanes*.5)*spacing
    line(pt(st,d),pt(en,d),'paint',.153,3.32,3.81,1)
   for i in [-1,1]:
    d=i*lanes*.5*spacing
    line(pt(st,d),pt(en,d),'paint',.137,0,0,1)
  r=atan2(*sub(pt(en),pt(st))[::-1])
  for j in range(lanes):
   d=(.5+j-.5*lanes)*spacing
   for x in np.linspace(st,en,max(1,int(abs(en-st)/27.747)),endpoint=False):
    y=x+copysign(min(9,abs(en-st)*.226),en-st)
    p=pt(y,d)
    if mask.distance(Point(p))<2.192:continue
    zone(*p);arrow((*p,.073),r,3.791);sc['arrows']+=1
 if T==1:
  for x in (185.97,206.65,225.98,246.071,266.44):
   road(1,x,1616,1502)
   if x>205:
    road(1,x,1504,1441)
    road(1,x,1402,1321)
    road(1,x,1312,1222)
  road(1,288.748,1613,1263,2,3.972)
  road(1,210.266,1220,1604)
  road(1,169.49,1222,1355,2)
  road(1,169.49,1488,1612,2)
  road(1,187.133,1627,1648)
  for k,y in enumerate([1613.819,1558.65,1501.467,1440.08,1401.51,1309.314,1321.785,1224.135]):
   road(0,y,183 if k%2==1 else 286,286 if k%2==1 else 183)
  for x in [171.29,179.98,189.16,204.651]:
   line((x,1619.543),(x,1647.241),'paint',.151,0,0)
  for y in [1621.83,1626.152,1630.41,1634.688,1639.258]:
   line((192.197,y),(279.196,y),'paint',.136,0,0)
   road(0,y,278.722,216.21)
  for x in [226.219,246.193,266.421]:
   for st,en in [(1504.96,1497.543),(1436.62,1441.69),(1398.296,1404.816),(1326.005,1317.471)]:
    for u in np.arange(min(st,en)+.38,max(st,en),.722):
     zone(x,u);strip('paint',(x-1.71,u,.081),(x+1.71,u,.081),.369,0)
  return
 # Four south-to-north through lanes, separated from the T2 apron parking by a planted divider.
 # Small breaks in the side stripes at marked pedestrian crossings.
 for a,b in [(115.3,313.88),(325.33,429.245),(440.796,659.714)]:
  road(1,306.483,b,a,4,3.745)
  road(1,320.806,a,b,2,3.229)
 # Site through lanes. Main axis has reversible wayfinding at the garden.
 for b,e in [(114.228,290.337),(302.79,462.46),(473.721,767.46)]:
  road(1,385.324,e,b,2,3.338)
 road(1,499.372,246,564)
 road(1,503.762,752,247)
 road(1,558.27,762,425,2)
 road(1,472.883,444.979,579.248)
 road(1,478.815,747.74,583.211)
 for x,start,end in [(346.242,581,468.5),(367.227,469,583),(346.231,299,214),(366.424,224,294),(406.34,471,127),(438.613,127,241),(343.334,583,746),(390.051,746,591),(433.635,743,586),(410.653,731,590),(454.702,586,743),(477.803,733,606),(431.543,476,581),(414.829,572,477),(440.058,550,475),(476.077,276,125)]:
  road(1,x,start,end)
 for j,y in enumerate([227.355,246.966,295.865,301.538,463.132,488.58,580.889,590.36,669.182,751.831,766.28]):
  road(0,y,326.296 if j%2 else 548.886,547.78 if j%2 else 325.114)
 for i,y in enumerate([270.896,301.52,323.69,446.475,467.441,487.829,509.603,531.43,648.133,669.347,691.458,712.241,732.442]):
  road(0,y,501.418 if i%2 else 553.583,553.583 if i%2 else 501.418)
 for i,y in enumerate([139.392,173.648,197.058,220.811]):
  road(0,y,326 if i%2 else 465,465 if i%2 else 326)
 # Circular split around the outward end of the metro garden.
 for j,sgn in enumerate((-1,1)):
  a=[(395.,383.3+sgn*90.4),(412.334,383.3+sgn*90.3),(431.66,383.3+sgn*85.452),(452.903,383.3+sgn*76.241),(473.884,383.3+sgn*60.02),(494.19,383.3+sgn*41.198),(505.41,383.3+sgn*24.12),(506.004,383.3)]
  for u,v in zip(a,a[1:]):line(u,v,'paint',.126,2.448,3.278)
 for a,b in [(398.53,424.454),(464.42,468.44),(560.043,577.199)]:
  road(1,a,593,747)
 # Stacking at the central outbound payment station.
 for v in survey['islands']['Fout']:
  a,y,_,L=v
  line((508.25,y),(a-L*.5+.059,y),'paint',.118,3.558,2.391)
  line((a+L*.5,y),(576.46,y),'paint',.118,2.786,3.64)
  if y>361:
   for x in (516.752,533.079):
    zone(x,y)
    arrow((x,y-2.309,.074),0,3.671)

