"""Render a project-local diagram from simulation geometry, not a navigation chart."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math
from functools import lru_cache
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
from exclusions import masks
from pyproj import Transformer
@lru_cache(None)
def font(s,b):
 return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if b else 'msyh.ttc'),s*2)
def reader(f):return json.loads(Path(f).read_bytes())
def draw_sheet(operational=False):
 data=reader('data/ctu.json');features=data['features']
 outs=unary_union(list(masks(features).values()))
 gates=reader('data/gates.json')
 w,h=1840,1150;scale=2;bg='#091924';white='#edf4f5';soft='#99b3c3';gold='#ffc865';blue='#5dd6ca';terr='#ee9266'
 img=Image.new('RGB',(w*scale,h*scale),bg);pen=ImageDraw.Draw(img)
 def label(p,text,s=16,color=white,b=False,anchor='lm',d=None,stroke=0):
  (d or pen).text((p[0]*2,p[1]*2),text,font=font(s,b),fill=color,anchor=anchor,stroke_width=stroke,stroke_fill=bg)
 def line(x,y,X,Y,c):pen.line([2*x,2*y,2*X,2*Y],c,2)
 title='机位、廊桥和滑行路径' if operational else '航站楼与机坪测绘底图'
 label((48,55),'ZUUU',39,gold,True);label((193,55),'成都双流   /   '+title,31,white,True)
 label((1792,40),'CTU  ·  MSFS 2024',19,white,True,'rm')
 label((1792,71),'模型坐标系     |     仅供飞行模拟',15,soft,False,'rm')
 line(48,104,1792,104,'#456071')
 if operational:net=reader('data/airfield.json')
 regions=[(48,334,(-1000,-5810,1970,3290),'01    全场','02L · 20R    /    02R · 20L'),(412,740,(-707,-210,860,1870),'02    航站区','T1   /   T2'),(1182,610,(-672,-2730,1303,36),'03    南机坪与联络道','M   /   N   /   T10')]
 for idx,(left,W,(x0,y0,x1,y1),caption,small) in enumerate(regions):
  top=176;H=838
  label((left,140),caption,21,white,True)
  label((left+W,143),small,14,soft,False,'rm')
  region=Image.new('RGB',(W*2,H*2),'#112836');d=ImageDraw.Draw(region)
  f=min((W-24)/(x1-x0),(H-25)/(y1-y0))
  def p(x,y):return (round(W+2*(x-(x1+x0)/2)*f),round(H-2*(y-(y1+y0)/2)*f))
  def path(seq,c,sz):d.line([p(*pt) for pt in seq],c,max(1,round(2*sz)),joint='curve')
  def dot(v,r,c):
   a,b=p(*v);r=2*r;d.ellipse((a-r,b-r,a+r,b+r),fill=c)
  def tag(a,b,s,sz=15,c=white,anchor='mm'):
   X,Y=p(a,b);label((X/2,Y/2),s,sz,c,True,anchor,d,3)
  step=500 if idx==0 else 250
  for x in range(-1400,2600,step):path([(x,-6700),(x,3999)],'#183441',.5)
  for y in range(-6000,4000,step):path([(-2000,y),(2400,y)],'#183441',.5)
  for kind in ('apron','building','taxiway','parking_position','runway','terminal'):
   for i,t,v in features:
    if t.get('aeroway','building' if t.get('building') else '')!=kind or len(v)<2:continue
    if kind in ('apron','building','terminal'):
     d.polygon([p(*q) for q in v],{'building':'#233e4e','apron':'#324957','terminal':'#d78a60'}[kind])
    elif kind=='runway':
     path(v,'#e4eaf0',max(3,f*int(t['width'])))
     path(v,'#c3cace',1.25)
    elif kind=='taxiway':
     path(v,'#204b57',max(2,f*20))
     if not operational:path(v,blue,.94 if idx else .64)
    elif not operational:path(v,'#7c9eac',.86 if idx else .52)
  if not operational:
   for poly in getattr(outs,'geoms',[outs]):path(poly.exterior.coords,'#ffd0a6',1.19)
   for n,(a,r,dist) in gates.items():
    def local(u,v):return (a[0]+u*math.cos(r)-v*math.sin(r),a[1]+u*math.sin(r)+v*math.cos(r))
    path([local(0,-5.96),local(6,-5.96)],'#fff1e2',2)
   for i,t,v in features:
    if t.get('aeroway')!='parking_position' or len(v)!=1:continue
    dot(v[0],2.2 if idx else .98,gold)
    ref=t.get('ref')
    if idx==1 and ref and ref in ('101','103','106','109','111','115','117','121','123','127','129','132','138','142','144','147','153','156','163','166','170','174','177'):
     x,y=v[0];tag(x,y+(29 if ref in ('101','103','109','111','121','129','144') else -29),ref,11,gold)
  else:
   for edge in net['edges']:
    if edge['type']!='RUNWAY':path([net['points'][edge['start']]['xy'],net['points'][edge['end']]['xy']],blue if edge['type']!='PARKING' else '#779cad',1.18 if idx else .7)
   for obj in net['stands']:
    dot(obj['xy'],2.58 if idx else 1.05,gold if obj.get('jetway') else white)
   for obj in net['points']:
    if obj['type'].startswith('HOLD_SHORT'):dot(obj['xy'],2.9 if idx else 1.39,'#ff824e')
  if idx==0:
   for x,y,s in [(-618,2780,'20R'),(-618,-1218,'02L'),(903,-1875,'20L'),(904,-5857,'02R')]:tag(x,y,s,14,white)
   tag(747,1363,'T1',16,gold);tag(821,365,'T2',16,gold)
  if idx==1:
   for x,y,s in [(256,1429,'T1'),(426,375,'T2'),(12,1727,'A'),(-67,1414.5,'B'),(-29,1120,'C'),(42,756,'D'),(50,378,'E'),(46,0,'F'),(269,1.5,'G')]:tag(x,y,s,22 if s.startswith('T') else 13)
   for y in (1429,375):path([(198 if y>1000 else 288,y),(230 if y>1000 else 383,y)],white,1.2)
  if idx==2:
   for x,y,s in [(938,-495,'南机坪'),(84,-941,'货站'),(90,-1310,'机库'),(-557,-1193,'02L'),(972,-1996,'20L'),(-252,-1926,'M / N'),(610,-1721,'T10')]:tag(x,y,s,15,white)
  width=500 if idx==0 else 200
  d.rectangle((28,2*H-64,68+2*f*width,2*H-14),fill=bg)
  d.line((42,2*H-34,42+2*f*width,2*H-34),white,4)
  label((21+f*width/2,H-27),str(width)+' m',10,white,False,'mm',d)
  img.paste(region,(left*2,top*2))
 for (x,c,s) in [(48,terr,'航站楼'),(232,blue,'滑行道'),(404,gold,'廊桥机位' if operational else '机位参考点'),(626,white,'跑道'),(786,'#ff824e' if operational else '#ffd0a6','等待点' if operational else '建筑排除范围')]:
  pen.rectangle((x*2,2091,(x+25)*2,2103),fill=c);label((x+38,1047),s,16,white)
 line(48,1080,1792,1080,'#456071')
 label((48,1112),'© OpenStreetMap contributors   ·   ODbL 1.0',14,soft)
 label((1792,1112),'上方沿 02 跑道方向    /    模拟场景平面示意    /    不可用于实际导航',15,soft,False,'rm')
 img.resize((w,h),Image.Resampling.LANCZOS).save('views/'+('Network' if operational else 'Site')+'.png')
if __name__=='__main__':
 import sys
 draw_sheet('--network' in sys.argv)

