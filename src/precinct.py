"""Shared positions and geometry helpers for airport structures outside the main terminal."""
import core
from core import *
from terminal import letters
from functools import lru_cache
from shapely import orient_polygons
from shapely.affinity import rotate
from shapely.geometry import mapping
from dataclasses import dataclass
out={}
outline={}
lights={}
footprints={i:Polygon(v).buffer(0) for i,t,v in features if (t.get('building') or t.get('aeroway')=='hangar') and len(v)>2}
def frame(fid,bearing):
 q=footprints[fid].minimum_rotated_rectangle
 a,b,c=list(q.exterior.coords)[:3];w=dist(a,b);d=dist(b,c)
 R=atan2(b[1]-a[1],b[0]-a[0])
 options=[(R+i*pi/2) for i in range(4)]
 theta=min(options,key=lambda r:1-cos(r-radians(bearing)))
 if abs(cos(theta-R))<.5:w,d=d,w
 x,y=q.centroid.coords[0]
 return x,y,w,d,(degrees(theta)+180)%360-180
def glows(p,power,group=None):lights.setdefault(group or core.group,[]).append([*(round(float(a),3) for a in p),power])
def register(g,fid,p,h,material='chalk',wall='greyblue',kind='building',z=-1.4):
 q=orient_polygons(p.simplify(.18))
 attrs=dict(source_id=fid,footprint=[(round(x,3),round(y,3)) for x,y in list(q.exterior.coords)[:-1]],height=round(h,2),top=material,wall=wall,kind=kind,base=z)
 out.setdefault(g,[]).append(attrs)
@dataclass
class Site:
 name:str
 fid:int
 x:float
 y:float
 w:float
 d:float
 bearing:float
 def __post_init__(self):
  self.r=radians(self.bearing)
  self.u,self.v=axis(self.r)
  self.a=self.w*.5;self.b=self.d*.5
  self.o=self.x,self.y,0
 def P(self,x,y,z=0):return pos(self.o,self.r,x,y,z)
 def B(self,m,x,y,z,w,d,h,l=0):box(m,self.P(x,y,z),w,d,h,self.r,l)
 def plank(self,m,x,y,z,w,d,l=0):plate(m,self.P(x,y,z),w,d,self.u,self.v,l=l)
 def bounds(self):return Polygon([self.P(i*self.a,j*self.b)[:2] for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))])
 def beam(self,m,a,b,w,h=None,l=0):beam(m,self.P(*a),self.P(*b),w,h,l)
 def tube(self,m,a,b,w,n=7,l=0):tube(m,self.P(*a),self.P(*b),w,n,l=l)
 def panel(self,key,x,y,z,w,h,s=-1,l=0):panel(key,self.P(x,y,z),w,h,self.r+(pi if s>0 else 0),l=l)
 def word(self,txt,x,y,z,w,h,m='navy',s=-1,l=0,font='simhei',dep=.083):
  letters(txt,self.P(x,y,z),w,h,m,self.r+(pi if s>0 else 0),l,f=font,dep=dep)
 def place(self,h,material='chalk',wall='greyblue',kind='building',z=-1.4):
  asset(self.name)
  register(self.name,self.fid,self.bounds(),h,material,wall,kind,z)
  return self
 def lamp(self,x,y,z,power):glows(self.P(x,y,z),power)
def save_precinct():
 Path('data/campus.json').write_text(json.dumps(out,ensure_ascii=False,indent=1),encoding='utf8')
 Path('data/area-lights.json').write_text(json.dumps(lights,indent=1),encoding='utf8')

