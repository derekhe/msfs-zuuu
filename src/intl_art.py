"""Retail lightboxes and static currency service displays. All images are original artwork."""
from pathlib import Path
from north_art import font
from PIL import Image,ImageDraw,ImageFont
import json,shutil,subprocess
def make(P,atlas,mat):
 name='CTU_International.png'
 cmd=[shutil.which('magick')]
 for stem in ['IntlShelves','IntlBeauty']:
  cmd+=['(',f'assets/boards/{stem}.png','-resize','2048x1024!',')']
 subprocess.run([*cmd,'-append','-strip','-depth','8','PNG24:'+str(P/name)],check=True)
 for i in range(4):
  atlas['dfShelf'+str(i)]=[i*.25+.004,.503,i*.25+.246,.995]
  atlas['dfBeauty'+str(i)]=[i*.25+.003,.004,i*.25+.247,.497]
 mat('dfWall','ffffff',.344,.066,.349,tex=name)
 mat('dfLight','ffffff',.325,.036,1.115,tex=name)
 for k,c,r,s,e in [('dfBlack','161415',.174,.326,0),('dfWhite','eeeae5',.211,.064,0),('dfRed','951126',.263,.176,0),('dfBrass','ce9d5d',.243,.67,0),('dfCherry','5c2726',.213,.23,0),('dfMilk','ffefd6',.226,.136,.7),('dfTeal','073349',.261,.233,0),('dfPink','dda296',.186,.185,0),('dfHoney','c57428',.233,.185,0),('dfBottle','104338',.112,.382,0),('dfPewter','665548',.336,.41,0)]:
  mat(k,c,r,s,e)
 signs(P,atlas,mat)
def signs(P,atlas,mat):
 W,H=2048,1024;cream='#fff9e9';ink='#141315';red='#911424';blue='#04263a';gilt='#ebc77e';lime='#71eac5'
 im=Image.new('RGB',(W,H),ink)
 def panel(key,x,y,w,h,base=ink):
  paint=Image.new('RGB',(w,h),base);d=ImageDraw.Draw(paint)
  def t(u,v,s,n,f='b',col=cream,a='mm'):
   F=font(f,n) if f not in ['serif','roman'] else ImageFont.truetype('C:/Windows/Fonts/'+('times.ttf' if f=='serif' else 'timesbd.ttf'),n)
   d.text((u,v),s,anchor=a,font=F,fill=col)
  atlas[key]=[(x+1)/W,1-(y+h-1)/H,(x+w-1)/W,1-(y+1)/H]
  return d,t,lambda:im.paste(paint,(x,y))
 d,t,end=panel('exchangeBoard',0,0,544,764,blue)
 d.rectangle((0,0,543,115),'#176678')
 t(30,41,'货币兑换',42,'m',cream,'lm');t(29,91,'CURRENCY EXCHANGE',22,'b',cream,'lm')
 t(498,61,'¥',69,'a',cream)
 for x,label in [(98,'币种   CCY'),(298,'买入   BUY'),(446,'卖出   SELL')]:t(x,148,label,20,'m',gilt)
 for j,(abbr,currency) in enumerate([('USD','美元'),('HKD','港币'),('EUR','欧元'),('GBP','英镑'),('JPY','日元'),('MOP','澳门元'),('CAD','加元'),('SGD','新加坡元')]):
  y=202+j*62
  if j%2==0:d.rectangle((17,y-28,522,y+28),'#103a4a')
  t(31,y,abbr,28,'b',cream,'lm');t(112,y,currency,20,'c',cream,'lm')
  t(300,y,'— . —',26,'a',lime);t(450,y,'— . —',26,'a',cream)
 d.line((23,685,517,685),'#49788f',2)
 t(272,722,'实时汇率请咨询柜台    PLEASE ASK AT COUNTER',19,'c',cream)
 end()
 d,t,end=panel('changeDesk',0,768,1152,256,blue)
 t(115,127,'¥',155,'a',gilt);t(639,85,'货 币 兑 换',95,'m');t(637,196,'C U R R E N C Y    E X C H A N G E',44,'a',gilt)
 d.line((219,39,219,218),gilt,3);end()
 d,t,end=panel('dfBanner',544,0,1504,202)
 t(173,92,'cdf',144,'b')
 d.rectangle((294,51,397,158),'#cf1227')
 t(346,78,'中国',40,'m');t(346,126,'中免',40,'m')
 t(685,97,'免税店',125,'m');t(1164,98,'DUTY FREE',101,'b');end()
 for j,label in enumerate(['CLARINS','SHISEIDO','Sulwhasoo','SK-II','ESTĒE LAUDER','LANCÔME','Dior','BIOTHERM','LA MER','WINE & SPIRITS','CHINA SELECT','CHENGDU']):
  d,t,end=panel('dfLogo'+str(j),544+j%3*501,208+(j//3)*139,498,134,red if j in (0,1,3,10)else ink)
  t(249,65,label,51 if len(label)<11 else 42,'roman' if j in (0,3,6) else 'serif');end()
 d,t,end=panel('dfLounge',1152,768,896,256,'#30291f')
 t(448,84,'头等舱休息室',82,'m');t(448,186,'FIRST CLASS LOUNGE',42,'a',gilt);end()
 name='CTU_InternationalSigns.png';im.save(P/name)
 mat('dfLetters','ffffff',.402,.024,1.412,tex=name)
if __name__=='__main__':
 m=json.loads(Path('data/materials.json').read_bytes());a=json.loads(Path('data/atlas.json').read_bytes())
 def mat(k,c,r,t,e,**kw):m[k]=dict(color=c,rough=r,metal=t,emit=e,**kw)
 make(Path('MSFS/PackageSources/modelLib/texture'),a,mat)
 Path('data/materials.json').write_text(json.dumps(m,indent=1));Path('data/atlas.json').write_text(json.dumps(a))
