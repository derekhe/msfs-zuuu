"""Simplified walkable planes for the 2024 SDK. No flight surface or jetway collision changes."""
from core import *
from gateplan import width
from flow import LEVEL,WINGS,BOUNDS,stairs,well
def walk_surfaces():
 # Native glTF ASOBO_tags plus invisible material. Kept separate from detailed visual meshes.
 for t in (1,2):
  asset('T%d-Base'%t)
  layer('Walkable floor • simplified',2)
  h=LEVEL[t];x0,x1,y0,y1=BOUNDS[t]
  p=[rect(x0,y0,x1,y1)]
  p+=[rect(54,1090,88,1741)] if t==1 else [rect(126.5,-1,167.5,777),rect(145,-19.5,385,22.5)]
  half=17.5 if t==1 else 21
  for y in WINGS[t]:
   p.append(rect(-152 if t==1 else -65.8,y-half,72 if t==1 else 146,y+half))
  if t==2:
   # Continuous flared bays below the terminal D/E/F and G end windows.
   for y in (*WINGS[2],1.5):
    east=y==1.5
    xs=[385-i*61/12 if east else -65.8+i*61/12 for i in range(13)]
    p.append(Polygon([(x,y+width(x,east)) for x in xs]+[(x,y-width(x,east)) for x in xs[::-1]]))
  floor=unary_union(p).difference(unary_union([well(t,item) for item in stairs(t)]))
  flat('walkdeck',floor,h+.022)
  flat('walkdeck',rect(x0,y0,x1,y1),.03)
  for item in stairs(t):
   x,y,r,rear=item
   def P(a,b,z):return pos((x,y,z),r,a,b)
   # One continuous shallow collider avoids discrete step edges.
   d=h*1.84
   quad('walkdeck',P(-.18,-2.34,h+.023),P(d+.17,-2.34,.028),P(d+.17,2.34,.028),P(-.18,2.34,h+.023))
  if t==1:
   flat('walkdeck',rect(131,1219,139.2,1622),6.466)
  else:
   flat('walkdeck',rect(245,117,253.2,631),8.566)
   from mezzanine import collider
   collider()
   for y in (274,):
    flat('walkdeck',rect(145.2,y-36.4,158.86,y+36.4),14.696)
    quad('walkdeck',(158.8,y-20.03,14.696),(169.99,y-20.03,8.44),(169.99,y-15.97,8.44),(158.8,y-15.97,14.696))
 asset('Gallery')
 layer('Walkable floor • simplified',2)
 flat('walkdeck',rect(60,816,92,1096),6.335)
 quad('walkdeck',(60,776,8.424),(92,776,8.424),(92,816,6.335),(60,816,6.335))

