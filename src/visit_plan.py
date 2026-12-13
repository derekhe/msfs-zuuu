"""A local model browser for ZUUU. All geometry and coordinates are from this workspace."""
from pathlib import Path
from math import *
import json
from pyproj import Transformer
from exclusions import masks
from visit_routes import taxi_preview
from visit_media import gallery,voice,stems,shop_image
def read(k):return json.loads(Path('data/'+k+'.json').read_bytes())
c=read('ctu');a=read('airfield');r=read('facility')
ang=radians(c['angle'])
tr=Transformer.from_crs('+proj=aeqd +lat_0=30.57 +lon_0=103.95 +datum=WGS84 +units=m','EPSG:4326',always_xy=True)
def ll(pos):
 x,y=pos[:2]
 lon,lat=tr.transform(x*cos(ang)+y*sin(ang),y*cos(ang)-x*sin(ang))
 return [round(lat,6),round(lon,6)]
def xy(q):return [round(x,2) for x in q[:2]]
def lines(q):return [xy(v)for v in q]
points=[xy(q['xy'])for q in a['points']]
spaces=read('campus')
buildings=[]
from shapely.geometry import Polygon
def add(shape,title):
 if shape.geom_type=='Polygon':
  for k in [shape.simplify(.34)]:buildings.append([title,lines(k.exterior.coords)])
 else:
  for p in shape.geoms:add(p,title)
for k,v in masks(c['features']).items():
 if k in ('T1','T2','Transfer','Satellite','TowerN','TowerS'):add(v,k)
for g,polys in spaces.items():
 for p in polys:
  if p['kind'] not in ['surface','equipment']:add(Polygon(p['footprint']),g)
rways=[]
for i,t,p in c['features']:
 if t.get('aeroway')=='runway':
  s,e=sorted([p[0],p[-1]],key=lambda q:q[1]);rways.append([t['ref'],xy(s),xy(e),int(t['width'])])
bridges=read('fixed-links');sign=read('guide-plan');media=read('bridge-media')
places=[]
def record(what,txt,spot,short,hint,tag='CTU',photo='',film='',**other):
 places.append(dict(k=what,n=txt,p=xy(spot),lat=ll(spot),s=short,h=hint,b=tag,im=photo,film=film,**other))
def loc(t):return t[0]+' '+t[1] if isinstance(t,list) else t
record('pick','109 号机位 · 停靠引导',sign['109']['ref'],'T1 · B 指廊','在自由飞行里选择 ZUUU 和 109 号机位。试用地勤菜单请求廊桥。查看引导屏时从机位正前方沿线慢速接近，直接出生在机位上不一定会显示完整序列。','109','NightDock17-See109.png','ZUUU-109-Guidance.mp4',target=109)
record('pick','T1 国际出发 · 免税店',[-101.88,1729.53],'A 指廊 / 约 6.3 米','在出发层面向免税柜台，身后是头等舱休息室。沿指廊向东可看到兑换柜台和巴蜀特产。','T1 A','RT18-DFEntire.png')
record('pick','T1 蜀锦文化长廊',[59.86,1710.42],'国际到达 / 近地面','在 A 指廊下层跟着步道走。从织锦展柜，经行李提取厅，到公共接机区。','T1','RT16-SilkHall.png','ZUUU-T1-Arrivals.mp4')
record('pick','T1 热餐与茶座',[-103.49,1712.6],'国际出发 / 约 6.3 米','从休息室前台进入就餐区，走道侧可以看到茶具、双语餐牌与热餐保温炉。','T1','Lounge19-DFTable.png')
record('pick','T2 143 · 廊桥画面',[75.647,418.221],'E 指廊 / 固定段','从机坪看两侧城市海报，升到通道内查看窗间画框、扶手和纵向灯带。','143','Link19-Media143.png',target=143)
record('pick','T2 行李提取厅',[169.39,284.351],'到达层 / 近地面','查看 21 号转盘的行李转弯和 20 号回程，沿旅客通道到 05 国内到达口。','T2','RT15-BeltL.png', 'ZUUU-T2-Arrivals.mp4')
record('pick','川航大厦 · 熊猫灯幕',[1269.6,843.8],'航站区东侧 / 夜间','建议把时间调到日落以后，靠近弧形幕墙查看熊猫灯幕和屋面标识。','川航','NightRT18-SCAL.png')
record('pick','送客高架 · 出租车',[145.811,1475.5],'T1 出发层 / 路面约 6.3 米','可在车流旁听高架回响。T2 高架也有另一组车流和环境声。','高架','Cab19-Green.png','ZUUU-Departure-Lanes.mp3')
record('pick','T1 到达 · 川味餐饮',[112.41,1313.36],'到达层 / 近地面','离开行李提取厅后向 06 号门移动，找乐山小吃、茶饮和公共服务柜台。','T1','RT16-Feng.png')
record('pick','T2 129 · 廊桥内部',[30.353,800.367],'D 指廊 / 固定段','沿廊桥向前看灯带与扶手。切到外部可看熊猫及锦江夜色画面。','129','RT19-Walk129.png',target=129)
record('pick','T1 高架与出发厅',[111,1323],'出发层 / 约 6.3 米','从高架送客层前往值机大厅，观察屋面和玻璃幕墙。','T1','Visit19-Wave.png')
record('pick','T2 值机大厅',[230,333],'出发层 / 约 6.3 米','由送客层进入值机大厅，向 E 指廊方向移动。','T2','Visit19-Checkin.png')
record('pick','T1 112 · 咖啡店',[-138,1418],'B 指廊 / 出发层','沿 B 指廊到达登机口附近，可看咖啡柜台和菜单。','112','RT12-B112Coffee.png',target=112)
record('pick','T2 乘车 · A 出口',[232.728,392.047],'到达层 / 近地面','跟随 A 出口标牌前往地面交通区。','T2','NightRT15-ExitA.png')
record('pick','T2 换乘广场',[389,368],'站前区 / 地面层','在高架外侧查看换乘广场、停车场和地铁入口。','T2','Visit19-Plaza2.png','CTU-outdoor.mp3')
record('pick','T1 到达 · 2 号转盘',[75.312,1513.994],'国际到达 / 近地面','观察箱包在转盘弯道的运动。','T1','RT16-IntCases.png','T1-Arrivals-mix.mp3')
pics={'MRO-North':'Visit19-Sichuan','MRO-WestA':'Visit19-WestRamp','MRO-East':'Visit19-EastDoor','Cargo':'Visit19-Cargo','Cargo-Express':'Visit19-Freighter','Airport-Hotel':'RT12-HotelAerial'}
names={'MRO-North':'北侧机库','MRO-WestA':'西区机库 A','MRO-WestB':'西区机库 B','MRO-South':'南区机库','MRO-SouthEnd':'南端维修区','MRO-East':'东侧机库','MRO-East2':'东侧维修区','Cargo':'货运站','Cargo-Express':'快件中心','Airport-Hotel':'机场酒店'}
for key,title in names.items():
 p=Polygon(max(spaces[key],key=lambda v:Polygon(v['footprint']).area)['footprint']).centroid
 record('pick',title,[p.x,p.y],'机场配套建筑','使用外部或无人机镜头查看场区体量和立面。',title,pics[key]+'.png' if key in pics else '')
for t,u,title in [([97.49,1030.02],'北塔','北侧塔台'),([224.5,89.7],'南塔','南侧塔台')]:
 record('pick',title,t,'塔台','在黄昏和白天比较玻璃、灯光与塔台轮廓。',u,'NightVisit19-Crown.png' if u=='南塔' else '')
for q in read('windsocks'):
 record('pick',q['end']+' 风向袋',q['xy'],'跑道端 / 原生对象','带灯原生风向袋。'+('此处位置为估计。'if q['end']=='02L'else '位置依据开放地图点位。'),q['end'])
for s in sorted(a['stands'],key=lambda v:v['number']):
 u=s['number'];g=str(u);k='jet' if s['jetway']else 'cargo' if s['category']=='RAMP_CARGO'else 'bus'
 t={'jet':'近机位','cargo':'货运机位','bus':'远机位'}[k]
 info=['模拟器停机位半径 %.1f 米'%s['radius']]
 if k=='jet':
  info+=['对应旅客通道 '+ ' / '.join(map(str,s['doors'])),'停靠引导屏及活动廊桥']
 elif k=='cargo':info+=['货运机位不设置旅客廊桥']
 else:info+=['已配置摆渡车服务连接。车辆和旅客是否出现由游戏控制']
 record(k,g+' 号机位',s['xy'],t+' / '+s['category'].replace('_',' '),'。'.join(info)+'。',g,{109:'Visit19-Apron109.png',129:'RT19-Walk129.png',143:'Link19-Media143.png',112:'RT12-B112Coffee.png',118:'RT12-By118.png'}.get(u,''),'ZUUU-109.mp4' if u==109 else '',ids=u,idx=s['index'],rad=s['radius'],heading=s['heading'],doors=s['doors'])
for q in read('storefronts'):
 z=q['front'][2];cat=q['group']
 record('shop',q['sign'],q['front'],cat+' / '+('到达或地面层' if z<1 else '楼面约 %.1f 米'%z),
        '模型内临街面宽 %.1f 米，进深 %.1f 米。画面参考公开资料并经重建。'%(q['length'],q['depth']),q['sign'],shop_image(q),unit=q['kind'])
for q in read('soundpoints'):
 pos=q['local_m']
 record('audio',voice(q['label']),pos,'空间声源 / 高 %.1f 米'%pos[2],'试听原始音轨，模拟器会按距离衰减音量。','声源',iname=q['label']+' '+' '.join(stems[f] for f in q['stems_m']),aud=list(q['stems_m']))
paths=read('paths')
tours={'A to claim':'A 指廊 → 行李厅','B to claim':'B 指廊 → 行李厅','C to claim':'C 指廊 → 行李厅','D to claim':'D 指廊 → 行李厅','E to claim':'E 指廊 → 行李厅','F to claim':'F 指廊 → 行李厅','T1 to T2':'T1 → T2 连廊','T1 check-in':'T1 值机大厅','A duty free cross aisle':'免税店横向通道','A hot meals':'休息室 → 热餐台','A brocade exhibits':'蜀锦展柜','A walkway 1':'国际到达步道','T2 F junction':'F 指廊换向处','T1 public levels':'T1 公共区换层','T2 public levels':'T2 公共区换层','T1 Leshan kitchen':'T1 乐山小吃','T1 tea counter':'T1 茶饮柜台','T2 A express passage':'T2 到达 A 出口'}
for k,title in tours.items():
 pts=paths[k]['points'];z0=pts[0][2];z1=pts[-1][2]
 record('path',title,pts[0],'动线样段 / %.0f 米'%paths[k]['length_m'],'从圆点向箭头移动。模型局部楼面标高约 %.1f → %.1f 米。该样段用于检查地面和建筑穿插。'%(z0,z1),'步行',route=lines(pts))
import base64,io
from PIL import Image, ImageStat
pan=read('panoramas') if Path('data/panoramas.json').is_file() else []
for n,s in enumerate(pan,1):
 data=(Path('views')/s['file']).read_bytes()
 with Image.open(io.BytesIO(data)) as im:
  assert im.size==(4096,2048),s['file']
  im.draft('L',(400,200))
  assert ImageStat.Stat(im.convert('L')).stddev[0]>6,s['file']+' lacks visible detail'
 s['data']='data:image/jpeg;base64,'+base64.b64encode(data).decode('ascii')
 record('pan',s['label'],s['xyz'],'360° / 镜头高度 %.1f 米'%s['xyz'][2],'从地景工程相机位置渲染。点击环看可查看周围环境并试听对应音轨。','P%02d'%n,pan=s['file'])
for p in places:
 if p['im'] and not Path('views',p['im']).exists():print('awaiting',p['im'])
from collections import Counter
counts=Counter(p['k']for p in places)
assert counts['jet']==70 and counts['bus']==81 and counts['cargo']==34 and counts['shop']==104 and counts['audio']==91
D=dict(pan=pan,taxi=taxi_preview(a),photos=gallery(),stems=stems,p=places,radio=r['radio'],pts=points,e=[[z['start'],z['end'],round(z['width'],1)]for z in a['edges']if z['type']!='RUNWAY'],run=rways,bld=buildings,links=[[q['portal'],q['rotunda'],q['stand']] for q in bridges.values()],az=c['angle'])
src=Path('src/visit_plan.html').read_text(encoding='utf8')
src=src.replace('/*__EXTRA_CSS__*/',Path('src/visit_extra.css').read_text(encoding='utf8')).replace('/*__GALLERY_JS__*/',Path('src/visit_gallery.js').read_text(encoding='utf8'))
out=src.replace('/*__LOCAL_DATA__*/null',json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
import sys
from visit_bundle import media,write
media(D)
temp=Path('ZUUU-Guide.pending')
temp.write_text(out,encoding='utf8')
temp.replace('ZUUU-Guide.html')
if '--zip' in sys.argv:write(D)
print('Local review map',counts,len(out))
