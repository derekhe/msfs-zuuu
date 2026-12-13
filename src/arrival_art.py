"""Hand-lettered terminal sign and original LED artworks for T2. No photo is used as a texture."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json,shutil
def wayfinding(folder,atlas,mat):
 name='CTU_ArrivalSigns.png'
 W,H=4096,2048
 img=Image.new('RGB',(W,H),'#131d34')
 ink='#111933';white='#f9fbff';yellow='#ffcd1b'
 def card(k,x,y,w,h,c=ink):
  im=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(im)
  def t(a,b,s,n,f='c',color=white):
   font=ImageFont.truetype('C:/Windows/Fonts/'+{'c':'msyhbd.ttc','z':'msyh.ttc','a':'arialbd.ttf','l':'arial.ttf','b':'timesbd.ttf','s':'times.ttf'}[f],n)
   d.text((a,b),s,color,font=font,anchor='mm')
  def arrow(u,v,scale=1,r=0,color=white):
   from math import sin,cos
   d.polygon([(u+scale*(cos(r)*i-sin(r)*j),v+scale*(sin(r)*i+cos(r)*j))for i,j in [(-23,6),(-23,-6),(3,-6),(3,-17),(24,0),(3,17),(3,6)]],color)
  def box(u,v,n,col=white):
   d.rounded_rectangle((u-n*.5,v-n*.5,u+n*.5,v+n*.5),n*.11,outline=col,width=round(n*.076))
   arrow(u,v-n*.056,n/96,-1.5708,col)
   d.line([(u+n*i,v+n*j)for i,j in [(-.286,-.029),(-.286,.278),(.286,.278),(.286,-.029)]],fill=col,width=round(n*.077))
  atlas[k]=((x+2)/W,1-(y+h-2)/H,(x+w-2)/W,1-(y+2)/H)
  return d,t,box,arrow,lambda:img.paste(im,(x,y))
 for i,key in enumerate(('A','B','04','05')):
  s='出口' if i<2 else '入口';en='Exit' if i<2 else 'Entrance'
  d,t,ex,a,save=card('exit'+key,(i%2)*2048+6,i//2*231+5,2036,220)
  ex(787,109,156);t(974,77,s,90);t(974,156,en,54 if i<2 else 39,'a')
  t(1173,114,key,154,'a')
  if i<2:
   u=1821 if i==0 else 214
   t(u,137,('B' if not i else 'A')+'出口',49);t(u,181,'Exit',27,'a')
   a(u+(133 if not i else -133),153,1.459,0 if not i else 3.14159)
  save()
  d,t,ex,a,save=card('travel'+key,6+i*475,469,464,687,yellow)
  ex(117,121,135,ink);t(269,94,s,70,'c',ink);t(269,159,en,37 if i<2 else 27,'a',ink)
  t(381,115,key,83 if i<2 else 61,'a',ink)
  for j,(zh,latin) in enumerate([('公共汽车','Bus'),('长途汽车','Coach'),('出租车','Taxi'),('停车场','Parking')] if i<2 else [('接机大厅','Arrival Hall'),('问讯','Information'),('旅客服务','Passenger Service'),('餐饮','Restaurants')]):
   t(232,255+j*109,zh,48,'z',ink);t(232,301+j*109,latin,24,'l',ink)
  save()
 for i,no in enumerate(('04','05')):
  d,t,ex,a,save=card('dom'+no,1912,469+i*255,2169,241)
  ex(691,120,173);t(1092,90,'国内到达出口',84);t(1092,181,'Domestic Arrivals',49,'a')
  t(1534,123,no,174,'a');save()
 d,t,ex,a,save=card('welcomeBlue',1912,979,2169,138,'#137ab7')
 for i in range(3):
  u=i*720+368;d.arc((u-234,27,u-156,100),14,330,fill=white,width=7);a(u-197,63,.92,-.67)
  t(u+49,48,'成都双流国际机场',42);t(u+45,97,'CHENGDU SHUANGLIU INTERNATIONAL AIRPORT',18,'a')
 save()
 d,t,ex,a,save=card('kindNotice',7,1170,377,546,'#f4f4e9')
 t(186,65,'温馨提示',44,'c',ink);t(186,119,'Kindly Reminder',25,'a',ink)
 for i,line in enumerate(['请携带好随身物品','并照看好同行的儿童','乘坐公共交通时','请留意沿途的引导标识','祝您旅途愉快']):
  t(188,204+i*51,line,27,'z',ink)
 t(188,492,'成都双流国际机场',19,'c','#14759c');save()
 for i in range(16):
  x=403+(i%8)*452;y=1164+428*(i//8)
  num=i+10
  d,t,ex,a,save=card('beltNo'+str(num),x,y,217,208,'#0c111a')
  t(107,109,str(num),154,'a');save()
  d,t,ex,a,save=card('collect'+str(num),x,y+218,441,189,'#0b3b77')
  if num in (12,16,19,22,24):
   t(220,61,'成都双流国际机场',40,'c')
   t(220,108,'CHENGDU SHUANGLIU',27,'a')
   d.rectangle((0,137,441,189),fill='#092e5f')
   t(220,162,'欢迎来到成都   Welcome to Chengdu',22,'c')
  else:
   cn,en,flight,tm=[('上海虹桥','Shanghai','CA 4502','15:26'),('杭州','Hangzhou','CA 4534','15:31'),None,('北京首都','Beijing','CA 4108','15:21'),('南京','Nanjing','MU 2805','15:32'),('广州','Guangzhou','CZ 3403','15:24'),None,('厦门','Xiamen','CA 4532','15:23'),('深圳','Shenzhen','ZH 9403','15:30'),None,('海口','Haikou','3U 8752','15:25'),('昆明','Kunming','MU 5851','15:36'),None,('武汉','Wuhan','CZ 3427','15:33'),None,('长沙','Changsha','3U 8768','15:24')][i]
   d.rectangle((0,0,441,51),fill='#135eac')
   t(104,26,flight,38,'a');t(360,26,tm,33,'a')
   t(118,97,cn,41);t(325,99,en,30,'l')
   d.rectangle((0,141,441,189),fill='#093762')
   t(220,162,'行李提取中    Bags arriving',26,'c','#90ffdc')
  save()
 d,t,ex,a,save=card('beltInfo',14,1729,350,183)
 t(175,65,'行李提取',61);t(175,134,'Baggage Claim',39,'a');save()
 d,t,ex,a,save=card('beltCart',14,1928,350,106,'#ac2619')
 t(176,51,'成 都 欢 迎 您',38);save()
 img.save(folder/name,compress_level=3)
 mat('arrivalSign','ffffff',.394,.021,.615,tex=name)
def campaigns(folder,atlas,mat):
 name='CTU_ArrivalMedia.png'
 cmd=[shutil.which('magick'),'-size','2048x1024','xc:#151925']
 for i,key in enumerate(['ArrivalLuxe','ArrivalWater']):
  cmd+=['(',str(Path('assets/boards')/(key+'.png')),'-resize','1024x1024!',')','-geometry',f'+{i*1024}+0','-composite']
 subprocess.run([*cmd,'-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i,key in enumerate(('ring','time','pool','sea')):
  atlas[key]=[i*.25+.004,.011,(i+1)*.25-.004,.989]
 mat('adLed','ffffff',.357,.022,1.354,tex=name)
 name='CTU_ClaimCampaigns.png'
 cmd=[shutil.which('magick'),'-size','2048x1024','xc:#191e22']
 for i,key in enumerate(['ClaimCity','ClaimProducts']):
  cmd+=['(',str(Path('assets/boards')/(key+'.png')),'-resize','1024x1024!',')','-geometry',f'+{i*1024}+0','-composite']
 subprocess.run([*cmd,'-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i in range(8):
  col=i%2+2*(i//4);row=(i%4)//2
  atlas['poster'+str(i)]=[col*.25+.002,.504-.5*row,(col+1)*.25-.002,.996-.5*row]
 mat('postLight','ffffff',.392,.055,.711,tex=name)
 mat('beltSlat','2b2a2c',.364,.186,0)
 mat('sheetEdge','999a98',.294,.68,0)
 mat('deepSlat','3a393b',.382,.224,0)
 name='CTU_Grille.png'
 subprocess.run([shutil.which('magick'),'assets/boards/Grille.png','-resize','512x512!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 mat('grille','ceccd1',.56,.166,0,tex=name,tile=1.793)
 mat('claimShade' ,'68666b',.61,.244,0)
def make(folder,atlas,mat):
 wayfinding(folder,atlas,mat);campaigns(folder,atlas,mat)
if __name__=='__main__':
 folder=Path('MSFS/PackageSources/modelLib/texture')
 m,a=map(lambda k:json.loads(Path('data/'+k+'.json').read_bytes()),('materials','atlas'))
 def mat(k,c,r,v,i,**kw):m[k]=dict(color=c,rough=r,metal=v,emit=i,**kw)
 make(folder,a,mat)
 for n,data in (('materials',m),('atlas',a)):Path('data/'+n+'.json').write_text(json.dumps(data,indent=1 if n=='materials' else None))
