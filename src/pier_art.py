"""Fictional destination campaign. Typography is a separate material from the ImageGen photograph."""
import subprocess,shutil,json
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
def make(folder,uv,mat):
 folder=Path(folder);folder.mkdir(exist_ok=True,parents=True)
 # Exact normalized image coordinates used by the UV map; independent of storage dimensions.
 subprocess.run([shutil.which('magick'),'assets/boards/BridgeCulture.png','-resize','2048x1024!','-strip',str(folder/'CTU_Destinations.png')],check=True)
 subprocess.run([shutil.which('magick'),'assets/boards/SichuanBuffet.png','-resize','1024x1024!','-strip',str(folder/'CTU_FreshTrays.png')],check=True)
 mat('fresh','ffffff',.429,.003,.045,tex='CTU_FreshTrays.png')
 mat('dest','ffffff',.432,.01,.423,tex='CTU_Destinations.png',dayPower=.34,nightPower=1.964)
 for j in range(3):
  uv['destination'+str(j)]=[.003,1-(j+1)/3+.006,.997,1-j/3-.006]
 paper=Image.new('RGBA',(2048,1024),(248,245,237,0))
 d=ImageDraw.Draw(paper)
 def item(name,rect):
  x,y,X,Y=rect
  uv[name]=[(x+.5)/2048.,1-(Y-.5)/1024.,(X-.5)/2048.,1-(y+.5)/1024.]
 def tx(x,y,s,h,c,face):
  d.text((x,y),s,font=ImageFont.truetype('C:/Windows/Fonts/'+face,h),fill=c,anchor='mm')
 for j,(colour,big,sub,line) in enumerate([('#ffbc62','锦江夜色','CHENGDU','安 顺 廊 桥'),('#c3ed88','熊猫故乡','CHENGDU','遇 见 熊 猫'),('#ffa775','雪山之窗','SICHUAN','贡 嘎 晨 曦')]):
  x=j*680;u=x+334
  tx(u,104,'天  府  之  国',48,colour,'msyhbd.ttc')
  tx(u,258,big,147,'#fff7ec','simkai.ttf')
  d.rectangle((x+80,361,x+593,369),fill=colour)
  tx(u,449,' '.join(sub),65,'#fcfcf8','arialbd.ttf')
  item('destinationTitle'+str(j),(x+9,7,x+660,536))
  d.rounded_rectangle((x+18,563,x+650,997),radius=11,fill=['#15243a','#123935','#37263a'][j],outline='#e3c29c',width=7)
  tx(u,672,line,71,'#fff3de','msyhbd.ttc')
  tx(u,786,['JINJIANG AT DUSK','GIANT PANDAS','MOUNT GONGGA'][j],44,colour,'arialbd.ttf')
  for s in [-1,1]:
   d.line((u+63*s,852,u+238*s,852),fill='#dfc8ad',width=4)
   d.polygon([(u,842),(u+21*s,852),(u,862)],fill=colour)
  tx(u,919,'成 都 双 流     /     C T U',41,'#fff8ea','msyhbd.ttc')
  item('destinationCard'+str(j),(x+19,564,x+649,997))
 paper.save(folder/'CTU_DestinationTitles.png')
 mat('destType','ffffff',.421,0.,.636,tex='CTU_DestinationTitles.png',cutout=.469,dayPower=.40,nightPower=1.48)
if __name__=='__main__':
 P=Path('work/pierart')
 M={};A={}
 def m(key,color,rough=.5,metal=0,emit=0,**kwargs):M[key]=dict(color=color,rough=rough,metal=metal,emit=emit,**kwargs)
 make(P,A,m)
 (P/'spec.json').write_text(json.dumps([M,A],indent=1))

