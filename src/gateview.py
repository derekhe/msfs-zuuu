"""Draw a scaled parking plan from simulated nose-wheel and pivot coordinates."""
from airfield import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
from contact import portal
from gateplan import mouth
@lru_cache(None)
def typeface(size,bold):
 return ImageFont.truetype('C:/Windows/Fonts/'+('msyhbd.ttc' if bold else 'msyh.ttc'),size*2)
ink='#eaf3f6';gold='#ffcf6a';teal='#57dfc3';muted='#9db9c4';base='#081821'
def word(d,x,y,s,k=15,c=ink,b=True,anchor='lm',stroke=0):
 d.text((round(2*x),round(2*y)),s,font=typeface(k,b),fill=c,anchor=anchor,stroke_width=stroke,stroke_fill='#0c2330')
net=json.loads(Path('data/airfield.json').read_bytes())
def paint(bounds,W,H,cap):
 included={'B':range(109,118),'E':range(143,154),'F':range(158,174)}[cap[0][2]]
 x0,y0,x1,y1=bounds
 im=Image.new('RGB',(2*W,2*H),'#112935');d=ImageDraw.Draw(im)
 k=2*min(W/(x1-x0),H/(y1-y0))
 def pt(p):
  x,y=p[:2];return (round(W+(x-(x1+x0)/2)*k),round(H-(y-(y0+y1)/2)*k))
 def line(v,c,w):
  d.line([pt(q)for q in v],fill=c,width=max(1,round(k*w)),joint='curve')
 def poly(p,c,outline=None):
  for j in getattr(p,'geoms',[p]):
   if not j.is_empty:d.polygon([pt(a)for a in j.exterior.coords],fill=c,outline=outline,width=2)
 for i in range(int(x0//50)-2,int(x1//50)+3):line([(i*50,y0-20),(i*50,y1+20)],'#183646',.36)
 for i in range(int(y0//50)-2,int(y1//50)+3):line([(x0-70,i*50),(x1+70,i*50)],'#183646',.36)
 pts=net['points']
 for col,w,types in [('#1a4150',23.,['TAXI']),('#4ca299',.49,['TAXI']),('#7799aa',.57,['PARKING','PATH'])]:
  for e in net['edges']:
   if e['type'] in types:line([pts[e['start']]['xy'],pts[e['end']]['xy']],col,w)
 poly(buildings,'#865943','#ffb780')
 for v in BRIDGE_PORTALS.values():
  for g in v:line([portal(g,-1),portal(g,6.2)],'#ffbd8e',4.9)
 labels=[]
 for s in net['stands']:
  o,h,r=s['xy'],s['heading'],s['radius']
  if s['number'] not in included or not s['jetway'] or o[0]<x0-40 or o[0]>x1+40 or o[1]<y0-40 or o[1]>y1+40:continue
  span=64.7 if r>29 else 50.7 if r>23 else 35.9
  def P(x,y):return shift(o,h,x,y)
  m=span*(.565 if span<40 else .533)
  for side in (-1.,1.):
   line([P(m-6,side*(r-1)),P(-m+2,side*(r-1)),P(-m-1,side*(r-4))],'#975653',.59)
  poly(outline(o,h,span),'#e3eaec')
  line([P(.38*m,0),P(.47*m,0)],'#42808b',1.24)
  line([P(-.69*m,0),P(-.94*m,0)],'#e5965e',1.04)
  x,y=pt(P(-m-8.,0));labels.append((x/2,y/2,str(s['number'])))
 for br in net['bridges']:
  if br['id'] not in included:continue
  m=br['start'];o=br['pivot'];t=br['idle']
  line([m,o],'#fbcb71',3.9)
  line([o,t],teal,3.17);poly(Point(o).buffer(2.37,quad_segs=4),gold);poly(Point(t).buffer(1.94,quad_segs=4),teal)
  line([t,br['door']],teal,.49)
 for x,y,v in labels:
  if 7<y<H-6:word(d,x,y,v,14,gold,True,'mm',3)
 for a,b,txt in cap:
  x,y=pt((a,b));word(d,x/2,y/2,txt,18,ink,True,'mm')
 return im
if __name__=='__main__':
 W,H=1560,1420;img=Image.new('RGB',(W*2,H*2),base);d=ImageDraw.Draw(img)
 word(d,39,48,'ZUUU',37,gold);word(d,191,49,'双流机场    /    机位与廊桥间距',29)
 word(d,1522,49,'CTU    ·    MSFS 2024      /      平面检验',18,muted,False,'rm')
 for x,y,w,h,b,title,labs in [
 (40,141,728,515,(-254,1289,83,1544),'01    T1    /    B 指廊',[(-64,1415,'B')]),
 (791,141,728,515,(-201,241,181,515),'02    T2    /    E 指廊',[(43,379,'E')]),
 (40,735,1479,552,(-211,-158,551,126),'03    T2    /    F、G 指廊',[(-4,0,'F'),(278,1.5,'G'),(284,89,'塔台')])]:
  word(d,x,y-32,title,20);img.paste(paint(b,w,h,labs),(2*x,2*y))
 for x,c,z in [(41,'#dc9873','航站楼'),(239,ink,'机型轮廓'),(472,gold,'固定段'),(665,teal,'活动段及对接方向'),(1005,'#7799aa','机位进线')]:
  d.rectangle([x*2,2654,x*2+47,2668],c);word(d,x+36,1330,z,17)
 word(d,41,1380,'© OpenStreetMap contributors   ·   ODbL 1.0',14,muted,False)
 word(d,1519,1380,'按模型尺寸计算，机型轮廓仅用于间距检查    /    非游戏实拍    /    不可用于导航',15,muted,False,'rm')
 img.resize((W,H),Image.Resampling.LANCZOS).save('views/StandFit.png')

