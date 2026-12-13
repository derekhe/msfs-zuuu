"""Original Chinese display and label artwork. Registration-like text is fictitious."""
import json
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
def make(folder,uv,mat):
 S=2048;H=1024
 image=Image.new('RGB',(S,H),'#172832')
 font=Path('C:/Windows/Fonts')
 def text(d,x,y,st,s,c,f='msyhbd.ttc'):
  d.text((x,y),st,font=ImageFont.truetype(str(font/f),s),fill=c,anchor='mm')
 def tile(key,x,y,w,h,c):
  a=Image.new('RGB',(w,h),c);d=ImageDraw.Draw(a)
  def attach():
   image.paste(a,(x,y))
   uv[key]=[(x+.5)/S,1-(y+h-.5)/H,(x+w-.5)/S,1-(y+.5)/H]
  return d,attach
 for j in range(32):
  d,done=tile('reg'+str(j),j%4*320+4,j//4*86+4,312,78,'#134fa2')
  d.rounded_rectangle((3,3,309,74),6,outline='#dfedfe',width=3)
  text(d,155,38,'川A·CTU%02d'%(j+1),51,'#f2f4f3')
  for x in [50,262]:
   for y in [7,70]:d.ellipse((x-3,y-3,x+3,y+3),'#8aa4cc')
  done()
 d,done=tile('taxiTop',1286,5,752,150,'#eff7ea')
 text(d,120,68,'空车',86,'#dd4834')
 d.rounded_rectangle((243,6,744,143),29,fill='#166d53')
 text(d,498,77,'T A X I',126,'#f2fff4','arialbd.ttf')
 done()
 d,done=tile('taxiBack',1286,164,752,150,'#fbfff6')
 text(d,376,70,'成都  •  CHENGDU',80,'#188569')
 done()
 d,done=tile('taxiLine',1286,322,752,265,'#16836b')
 d.rectangle((6,6,745,259),outline='#d6eee2',width=6)
 text(d,376,80,'成  都  出  租',100,'#f0fffa')
 text(d,376,205,'CHENGDU     TAXI',74,'#aedcca','arialbd.ttf')
 done()
 d,done=tile('cabFuel',1286,595,752,88,'#126c60')
 text(d,376,44,'C N G        •        成 都 出 租',61,'#fff8d7')
 done()
 for j,(cn,en) in enumerate([('担担面','DANDAN NOODLES'),('鲜肉烧卖','PORK SIU MAI'),('时令蔬菜','SEASONAL GREENS'),('宫保鸡丁','KUNG PAO CHICKEN'),('扬州炒饭','FRIED RICE'),('红糖糍粑','RICE CAKE')]):
  d,done=tile('vipdish'+str(j),j*340+5,696,330,187,'#fff6df')
  d.rectangle((7,7,322,179),outline='#87512c',width=3)
  text(d,165,63,cn,52,'#3b2012')
  text(d,165,137,en,23,'#663b1d','arialbd.ttf')
  done()
 for j,(cn,en) in enumerate([('蓉城小食','CHENGDU  SPECIALTIES'),('热餐区','HOT  BUFFET'),('休息区','LOUNGE')]):
  d,done=tile('viplounge'+str(j),j*680+6,895,665,116,'#2b221d')
  text(d,332,31,cn,42,'#fcf0d6')
  text(d,332,88,en,26,'#ecd5ab','arialbd.ttf')
  done()
 image.save(folder/'CTU_LocalDetail.png')
 mat('localID','ffffff',.37,.016,.047,tex='CTU_LocalDetail.png')
 mat('localLit','ffffff',.3,.073,1.10,tex='CTU_LocalDetail.png',dayPower=.47,nightPower=1.61)
 mat('cabJade','127f5e',.226,.304)
 mat('cabLens','d9eeff',.21,.091,2.04,dayPower=.58,nightPower=3.11)
if __name__=='__main__':
 P=Path('MSFS/PackageSources/modelLib/texture')
 M=json.load(open('data/materials.json'))
 A=json.load(open('data/atlas.json'))
 def m(key,color,rough=.5,metal=0,emit=0,**kwargs):M[key]=dict(color=color,rough=rough,metal=metal,emit=emit,**kwargs)
 make(P,A,m)
 json.dump(M,open('data/materials.json','w'),indent=1)
 json.dump(A,open('data/atlas.json','w'))

