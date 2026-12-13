"""Detail kit on the last moving tunnel. Both reels are stowed, within the bogie width."""
from core import *
def kit():
 def B(m,x,y,z,a,b,c,l=0):box(m,(x,y,z),a,b,c,l=l)
 # Metal bracketry for bridge-mounted A/C and power carts. Coordinates local to RampSlide4.
 for s in [-1,1]:
  y=s*1.329
  for x in (1.24,3.207):
   B('steel',x,y,-1.026,.122,.121,1.31)
   beam('brushed',(x,y,-1.624),(x,y-.555*s,-1.624),.074,.115,0)
   B('yellow',x,y,-1.526,.136,.137,.134)
  B('silver',2.221,y,-.612,2.072,.079,.063)
  B('frame',2.21,y,-1.549,2.08,.104,.061)
  for k in range(2):
   B('mint'if k==0 else 'led',3.212,1.394*s,-.671-k*.105,.064,.011,.048)
 # Folded ribbed PCA hose on the left. Keep the reel centred inside the tunnel envelope.
 def sweep(points,radius,m,segments,clamp=0):
  last=None
  for i,a in enumerate(points):
   u=unit(sub(points[min(i+1,len(points)-1)],points[max(0,i-1)]))
   v=unit(cross(u,(0,1,0)));w=unit(cross(u,v))
   rad=radius*(1. if i%2 else 1.056)
   ring=[add(a,add(mul(v,rad*cos(tau*j/segments)),mul(w,rad*sin(tau*j/segments))))for j in range(segments)]
   if last:
    color='alum'if i in (1,len(points)-1)else 'gold'if clamp and i%clamp==0 else m
    for j in range(segments):quad(color,last[j-1],last[j],ring[j],ring[j-1])
   last=ring
  for idx in (0,-1):tube('rubber',points[idx],mix(points[idx],points[1 if idx==0 else -2],.387),radius*.91,segments)
 pts=[]
 for i in range(63):
  a=2.96-i/62*8.41
  pts.append((2.136+.706*cos(a),1.461+.095*i/62,-1.162+.457*sin(a)))
 sweep(pts,.118,'yellow',8,3)
 for x in [1.688,2.631]:
  B('frame',x,1.631,-1.165,.083,.027,1.161)
  B('brushed',x,1.645,-1.229,.119,.042,.152)
 for a in (0,1):
  o=pts[0 if not a else -1]
  tube('brushed',o,add(o,(0,.118,0)),.129,10)
  tube('ink',add(o,(0,.121,0)),add(o,(0,.133,0)),.094,10)
 # Integrated electrical cable drum on the other side.
 for y0 in [-1.287,-1.586]:
  tube('steel',(2.187,y0,-1.169),(2.187,y0-.028,-1.169),.446,17)
 tube('rubber',(2.187,-1.301,-1.169),(2.187,-1.589,-1.169),.406,16)
 for j in range(5):
  a=-1.334-j*.047
  tube('shadow',(2.187,a,-1.169),(2.187,a-.023,-1.169),.415,16,caps=False)
 tube('yellow',(2.187,-1.615,-1.169),(2.187,-1.652,-1.169),.341,16)
 tube('frame',(2.187,-1.653,-1.169),(2.187,-1.693,-1.169),.126,11)
 for j in range(6):
  a=tau*j/6;x=2.187+.25*cos(a);z=-1.169+.25*sin(a)
  tube('ink',(x,-1.653,z),(x,-1.661,z),.049,6)
 for k in range(2):
  pts=[(2.562+i*.052,-1.517+.028*k,-1.199-.216*sin(i*pi/11)+i*.043-k*.042)for i in range(12)]
  sweep(pts,.036,'rubber',6)
 B('ink',3.168,-1.44,-.834,.21,.215,.38)
 B('red',3.164,-1.574,-.794,.237,.086,.094)
 # Service hatch beside the controller and amber work lamps.
 for s in (-1,1):
  B('frame',5.393,s*1.536,1.168,1.047,.045,2.228)
  B('ivory',5.394,s*1.566,1.168,.949,.031,2.099)
  B('trim',5.385,s*1.592,1.695,.603,.035,.782)
  B('blackglass',5.385,s*1.616,1.697,.551,.019,.731)
  B('chrome',5.728,s*1.637,.98,.193,.029,.044)
  B('yellow',5.389,s*1.593,.171,.935,.038,.099)
  B('light',5.395,s*1.614,2.372,.424,.067,.066)
  for j in range(5):
   x=4.851+.227*j
   beam('rubber',(x,s*1.616,.126),(x+.071,s*1.616,.219),.027,.048,0)
  B('steel',5.392,s*1.542,-.083,1.224,.379,.113)
  B('yellow',5.392,s*1.727,-.085,1.228,.033,.081)
  for j in range(6):B('rubber',4.894+.197*j,s*1.749,-.083,.092,.016,.078)
  for j in range(2):
   B('ink',4.65,s*1.588,1.496+j*.151,.269,.062,.121)
   B('hot' if j else 'led',4.653,s*1.629,1.496+j*.151,.189,.031,.074)
  B('brushed',2.171,s*1.509,2.757,4.157,.089,.076)
  for i in range(6):B('steel',.405+i*.695,s*1.516,2.731,.069,.063,.183)

