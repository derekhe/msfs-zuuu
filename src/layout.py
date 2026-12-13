import json,math
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import LineString,Polygon
from collections import Counter
from pyproj import Transformer
origin=(103.95,30.57)
tr=Transformer.from_crs('epsg:4326','+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m',always_xy=True)
source=json.load(open('work/osmfull.json',encoding='utf8'))
line=next(l for i,t,l in source if t.get('ref')=='02L/20R')
a,b=tr.transform(*line[0]),tr.transform(*line[-1])
theta=math.atan2(a[0]-b[0],a[1]-b[1])
print('rotation',math.degrees(theta))
c=math.cos(theta);s=math.sin(theta)
def xy(lon,lat):
 x,y=tr.transform(lon,lat)
 return [round(x*c-y*s,2),round(x*s+y*c,2)]
out=[]
for i,t,l in source:
 p=[xy(*v) for v in l]
 if len(p)>1:
  x,y,X,Y=LineString(p).bounds
 else:x,y=p[0];X,Y=x,y
 if X<-1250 or x>2070 or Y<-5650 or y>3300:continue
 if not t.get('aeroway') and (X<-820 or x>1740 or Y<-3050 or y>2680):continue
 if not (t.get('aeroway') or t.get('building') or t.get('highway') or t.get('amenity')=='parking' or t.get('landuse') in ('grass','forest') or t.get('natural')=='water'): continue
 if t.get('aeroway') in ('runway','terminal','tower','stopway'): print(i,t.get('ref'),t.get('name'),[round(v) for v in (x,y,X,Y)],p[0],p[-1])
 out.append([i,{k:v for k,v in t.items() if k in ['name','aeroway','building','highway','bridge','ref','width','height','surface','amenity','landuse','natural','building:levels','lanes']},p])
json.dump(dict(origin=origin,angle=math.degrees(theta),features=out),open('data/ctu.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def draw(box,w,fn):
 x0,y0,x1,y1=box
 k=w/(x1-x0);h=round((y1-y0)*k)
 im=Image.new('RGB',(w,h),'#112333');d=ImageDraw.Draw(im)
 for i in range(x0,x1,100):
  x=(i-x0)*k;d.line((x,0,x,h),'#243544');d.text((x,h-20),str(i))
 for i in range(y0,y1,100):
  y=(y1-i)*k;d.line((0,y,w,y),'#243544');d.text((5,y),str(i))
 for i,t,p in sorted(out,key=lambda q:q[1].get('aeroway') in ['terminal','parking_position','gate','tower']):
  f=t.get('aeroway');l=[((x-x0)*k,(y1-y)*k) for x,y in p]
  if len(l)==1:
   if f in ['parking_position','gate']:d.text(l[0],t.get('ref','x'),'#ffd43a')
   continue
  if t.get('building') and len(l)>2:d.polygon(l,'#617179' if f!='terminal' else '#1cbbab','#a7e9f5')
  if f:d.line(l,dict(taxiway='#c49252',runway='#fffbfb',terminal='cyan',parking_position='#bb6b66',apron='#60a363').get(f,'#84847a'),max(1,int(8*k)) if f=='runway' else 1)
  if t.get('highway'):d.line(l,'#889399' if not t.get('bridge') else 'pink',1)
 im.save('work/'+fn+'.png')
draw((-500,-1500,1100,2000),960,'plan')
draw((-1200,-5700,2100,3300),520,'wide')
