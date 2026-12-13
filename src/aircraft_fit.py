"""Geometric checks in metres for a narrow-body reference at the marked stop.
Airbus AC A320, chapters 2-2-0, 2-3-0 and 2-7-0. For scenery preview only.
"""
from math import radians,cos,sin,pi
NOSE_GEAR=5.07
FRONT_DOOR=5.04
HALF_WIDTH=1.98
THRESHOLD=3.45
def point(stand,x,y,h):
 a=pi-radians(stand['heading'])
 u,v=stand['nose']
 return (u+cos(a)*x-sin(a)*(y-NOSE_GEAR),v+sin(a)*x+cos(a)*(y-NOSE_GEAR),h)
def ref_bridge(net,b):
 stand=next(s for s in net['stands'] if s['number']==b['id'])
 return dict(b,door=point(stand,HALF_WIDTH,FRONT_DOOR,THRESHOLD))
