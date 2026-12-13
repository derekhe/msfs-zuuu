"""Airport reception wayfinding. Timetable and times are atmospheric, not live.
T1 outer 6 / 5 / 5 / 4 and international arrivals 01 based on the airport public guide.
"""
from pathlib import Path
import subprocess,shutil,json
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
@lru_cache(None)
def font(key,size):
 return ImageFont.truetype('C:/Windows/Fonts/'+dict(b='arialbd.ttf',a='arial.ttf',m='msyhbd.ttc',c='msyh.ttc',k='simkai.ttf',h='simhei.ttf')[key],size)
def panels(P,atlas,mat):
 W,H=2048,2048
 navy='#10172c';white='#f6f9ff';yellow='#ffd033'
 im=Image.new('RGB',(W,H),navy)
 def tex(key,x,y,w,h,bg=navy):
  assert 0<=x<=W-w and 0<=y<=H-h
  tile=Image.new('RGB',(w,h),bg);d=ImageDraw.Draw(tile)
  def t(u,v,label,size,key='m',c=white,anchor='mm'):
   d.text((u,v),label,font=font(key,size),fill=c,anchor=anchor)
  atlas[key]=[(x+2)/W,1-(y+h-2)/H,(x+w-2)/W,1-(y+2)/H]
  return d,t,lambda:im.paste(tile,(x,y))
 data=[('香港','Hong Kong','3U 3959','15:04'),('澳门','Macau','3U 3957','15:08'),None,('西安','Xi’an','3U 8354','15:21'),('广州','Guangzhou','CZ 3401','15:19'),None,('深圳','Shenzhen','CZ 3433','15:26'),('北京大兴','Beijing','CZ 8847','15:27')]
 for i,station in enumerate(data):
  d,t,end=tex('northFlight'+str(i+1),i%4*512+3,i//4*248+3,506,242,'#084275')
  if station:
   zh,city,flight,time=station
   d.rectangle((0,0,507,64),fill='#14589b')
   t(32,34,flight,43,'b',white,'lm');t(471,34,time,39,'b',white,'rm')
   t(40,123,zh,49,'m',white,'lm');t(463,126,city,37,'a',white,'rm')
   d.rectangle((0,180,507,242),fill='#072e55')
   t(253,209,'行李提取中    Bags arriving',32,'m','#74f6bb')
  else:
   t(253,79,'成 都 双 流 国 际 机 场',38,'m')
   t(253,133,'CHENGDU SHUANGLIU',32,'b')
   t(253,188,'欢迎来到成都    Welcome to Chengdu',23,'c','#b4e0f5')
  end()
 for i,(key,ch,en,top,sub) in enumerate([('04','出口','Exit','地铁 10 号线','Metro Line 10'),('05','入口','Entrance','接机大厅','Arrival Hall'),('06','出口','Exit','机场巴士','Airport Bus')]):
  d,t,end=tex('northExit'+key,4,500+156*i,1497,148)
  d.rounded_rectangle((478,24,578,124),9,outline=white,width=6)
  d.line((499,78,499,103,557,103,557,78),white,6)
  d.line((528,83,528,46),white,8);d.polygon([(509,62),(528,40),(547,62)],white)
  t(661,54,ch,61);t(661,110,en,36 if i!=1 else 26,'b')
  t(833,79,key,104,'b')
  t(1304,62,top,39);t(1304,106,sub,26,'a')
  end()
  d,t,end=tex('guide'+key,1509,502+i*241,174,235,yellow)
  t(88,34,ch+'  '+key,29,'m',navy)
  t(87,69,top,20,'m',navy);t(87,92,sub,14,'b',navy)
  t(87,127,'停车场',20,'m',navy);t(87,149,'Parking',15,'b',navy)
  t(87,184,'出租车',20,'m',navy);t(87,206,'Taxi',15,'b',navy)
  end()
 for i,(k,zh,en,n) in enumerate([('Intl','国际 / 港澳台到达',"Int’l / HK, Macau, Taiwan Arrivals",'01'),('Dom','国内到达','Domestic Arrivals',''),('Town','出口','Exit',''),('Mtr','双流机场1航站楼站','Terminal 1 of Shuangliu International Airport Station','A 口')]):
  d,t,end=tex('north'+k,3,972+183*i,1499,175,'#0a1221')
  if k=='Mtr':
   t(551,64,zh,77)
   t(551,135,en,29,'b')
   d.rounded_rectangle((1016,39,1172,136),13,fill='#007bc9',outline='#ddfcff',width=3)
   t(1092,69,'10号线',32);t(1092,108,'LINE 10',24,'b')
   t(1315,90,n,71)
  else:
   a=277 if not i else 395 if i==1 else 489
   d.rounded_rectangle((a,25,a+122,150),12,outline=white,width=7)
   if i!=2:
    d.line((a+15,127,a+106,127),white,7)
    d.polygon([(a+23,48),(a+29,48),(a+43,73),(a+65,85),(a+83,58),(a+90,64),(a+82,94),(a+105,108),(a+102,115),(a+22,83)],white)
   else:
    d.line((a+28,89,a+28,122,a+94,122,a+94,89),yellow,7)
    d.line((a+61,93,a+61,48),yellow,9);d.polygon([(a+38,68),(a+61,43),(a+84,68)],yellow)
   left=a+163;w=647 if not i else 418 if i==1 else 235
   t(left,60,zh,75 if not i else 80,'m',white,'lm')
   t(left,133,en,36 if not i else 42,'b',white,'lm')
   if n:t(left+w+47,95,n,119,'b')
   if i==2:
    t(1035,62,'地面交通',54,'m',yellow)
    t(1035,124,'Ground Transport',32,'b',yellow)
  end()
 for i,(k,zh,en) in enumerate([('lost','行李查询','Baggage Service'),('cars','汽车租赁','Car Rental'),('exchange','货币兑换','Currency Exchange'),('bus','双流  →  天府','Airport Shuttle')]):
  d,t,end=tex('north'+k,3+512*i,1711,505,132,'#12427a' if i!=2 else '#08725c')
  t(253,46,zh,51,'m');t(252,103,en,29,'b');end()
 for i,(zh,en) in enumerate([('接机大厅','Arrivals'),('行李提取','Baggage Claim'),('前往市区','City Centre'),('国际及地区','International')]):
  d,t,end=tex('nh'+str(i),3+512*i,1853,505,140)
  t(297,49,zh,49);t(295,106,en,31,'b')
  d.line((70,108,70,42),yellow,13);d.polygon([(36,61),(70,24),(104,61)],yellow);end()
 for i,cn in enumerate(['茶百道','全家','成都']):
  d,t,end=tex('northTea'+str(i),1694,502+i*377,347,366,['#f4fbff','#fff8e3','#a53d29'][i])
  if i==0:
   d.ellipse((60,18,287,245),fill='#0078ca')
   for u in [113,233]:d.ellipse((u-28,45,u+28,105),fill=navy)
   d.ellipse((95,66,251,215),fill='white')
   for u in [137,211]:
    d.ellipse((u-17,116,u+16,156),fill=navy);d.ellipse((u-2,124,u+7,135),fill=white)
   d.ellipse((162,150,185,165),fill=navy);d.arc((147,145,199,184),14,166,fill=navy,width=4)
   t(173,284,cn,55,'m','#0067b6');t(173,333,'CHA PANDA',24,'b','#0067b6')
  elif i==1:
   d.rectangle((0,0,347,52),fill='#00aa65');d.rectangle((0,313,347,366),fill='#0083c2')
   t(173,136,cn,103,'m','#0078b1');t(173,238,'FamilyMart',50,'b','#0078b1')
  else:
   t(173,147,cn,109,'k');t(173,242,'CHENGDU',43,'b')
  end()
 file='CTU_T1_Reception.png'
 im.save(P/file,compress_level=3)
 mat('northLED','ffffff',.341,.02,.704,tex=file)
def make(P,atlas,mat):
 panels(P,atlas,mat)
 if Path('assets/boards/FengDining.png').exists():
  out='CTU_Leshan.png'
  subprocess.run([shutil.which('magick'),'assets/boards/FengDining.png','-resize','1024x1024!','-strip','-depth','8','PNG24:'+str(P/out)],check=True)
  mat('leshan','ffffff',.365,.029,.273,tex=out)
  mat('leshanLit','ffffff',.308,.077,.713,tex=out)
  for i in range(4):atlas['soup'+str(i)]=[.006,1-(i+1)/4+.007,.994,1-i/4-.007]
 tea='CTU_ChaPanda.png'
 subprocess.run([shutil.which('magick'),'assets/boards/NorthTea.png','-resize','1024x1024!','-strip','-depth','8','PNG24:'+str(P/tea)],check=True)
 mat('milkLED','ffffff',.313,.021,.581,tex=tea)
 for i in range(4):
  x=i%2*.5;y=.5-i//2*.5
  atlas['bubble'+str(i)]=[x+.012,y+.045,x+.488,y+.46]
 for k,hex,r,s,e in [('oldGold','f7c956',.23,.164,1.439),('lattice','41261f',.444,.189,0),('bentWood','b3916d',.392,.087,0),('kettle','baa88f',.255,.675,0),('oiledOak','a97948',.353,.1,0),('reed','dbbf8a',.535,.093,.313)]:
  mat(k,hex,r,s,e)
if __name__=='__main__':
 M=json.loads(Path('data/materials.json').read_bytes());a=json.loads(Path('data/atlas.json').read_bytes())
 def mat(k,color,rough,metal,emit,**kw):M[k]=dict(color=color,rough=rough,metal=metal,emit=emit,**kw)
 make(Path('MSFS/PackageSources/modelLib/texture'),a,mat)
 Path('data/materials.json').write_text(json.dumps(M,indent=1));Path('data/atlas.json').write_text(json.dumps(a))
