"""T1 • Shu brocade. Original typesetting and UV layout. No pasted airport photos."""
from pathlib import Path
import subprocess,shutil,json
def cloth(folder,atlas,mat):
 name='CTU_ChengduBrocade.png'
 cmd=[shutil.which('magick'),'-size','2048x2048','xc:#523221']
 for key,w,h,x,y in [('ShuPanelsA',1024,1024,0,0),('ShuPanelsB',2048,1024,0,1024),('ShuTimeline',1024,1024,1024,0)]:
  cmd+=['(',str(Path('assets/boards')/(key+'.png')),'-resize',f'{w}x{h}!',')','-geometry',f'+{x}+{y}','-composite']
 subprocess.run([*cmd,'-strip','-depth','8','-define','png:compression-level=3','PNG24:'+str(folder/name)],check=True)
 def uv(k,x,y,w,h,b=6):atlas[k]=[(x+b)/2048,1-(y+h-b)/2048,(x+w-b)/2048,1-(y+b)/2048]
 for i in range(4):uv('woven'+str(i),i%2*512,i//2*512,512,512)
 for i in range(8):uv('woven'+str(4+i),i%4*512,1024+i//4*512,512,512)
 for i in range(4):uv('scroll'+str(i),1024,i*256,1024,256)
 mat('brocade','ffffff',.392,.195,.187,tex=name)
 mat('displayGlaze','b5cfd4',.196,.117,0,alpha=.088)
 file='CTU_SilkCarpet.png'
 subprocess.run([shutil.which('magick'),'assets/boards/BrocadeCarpet.png','-resize','1024x1024!','-strip','-depth','8','PNG24:'+str(folder/file)],check=True)
 mat('cloudCarpet','ffffff',.931,.015,0,tex=file,tile=3.867)
 for key,c,rough,metal,emit in [('champagne','af967d',.334,.659,0),('silkIvory','dddbd7',.309,.187,0),('silkBlue','202b42',.483,.039,0),('silkRed','7e1922',.484,.043,0),('silkGold','e0bd73',.318,.601,.118),('silkGreen','164b3d',.529,.032,0),('silkPlum','6f4155',.564,.069,0),('carpetEdge','817982',.886,.021,0),('silkGlow','fff2d9',.267,.032,3.981),('silkLine','f3dabe',.29,.077,1.774)]:
  mat(key,c,rough,metal,emit)
# Interpretive panels written for this model. The arrangement follows the official
# nine-wall / five-period count. Neither the wording nor the order is a transcription.
INTRO=[
 ('云锦风华','SHU BROCADE','丝经与彩纬，在成都相遇。','经线纵贯布面，纬线穿行其间。','移步细看，色彩随光线变换。','Follow the warp and weft of Chengdu silk.'),
 ('锦官故里','CHENGDU','锦江水畔，织机声声。','一束蚕丝经过缫丝、染色和整经，','在织工手中成为一幅锦。','The story begins with a single thread.'),
 ('经纬成章','EARLY WEAVES','先秦｜几何之美','回纹与菱形依次相接，','方寸之间，自有节律。','Small shapes form a continuous pattern.'),
 ('云气流转','HAN','秦汉｜云与兽','云气纹舒卷起伏，奔兽穿行其中。','留意每一个图案的起点和终点。','Watch the cloud scrolls take shape.'),
 ('丝路锦程','TANG','隋唐｜联珠成环','一颗颗圆珠围合成团窠。','对称的鸟兽和花叶，装点其间。','Paired motifs sit within beaded circles.'),
 ('繁花入锦','SONG','宋代｜花与枝','花朵、叶片和细长的藤蔓相连。','花枝向两侧延伸，图案绵延不绝。','A trail of blossoms crosses the silk.'),
 ('织机上的成都','THE LOOM','提经、引纬、打纬。','一个纹样在反复交织中渐渐显现。','换个角度，看看丝线的光泽。','From a loom to a length of brocade.'),
 ('锦衣华裳','DRESS','当代｜衣与锦','云纹落在衣襟，花枝绕过袖口。','锦缎随衣褶起伏，色泽也随之变化。','Brocade finds a place in dress today.'),
 ('锦绣天府','SICHUAN','欢迎来到成都','走出长廊，锦江两岸是今日蓉城。','愿这段锦绣记忆，伴你一路同行。','Welcome to Chengdu, city of brocade.')]
THEMES=['silkBlue','silkBlue','silkGreen','silkBlue','silkRed','silkPlum','silkGreen','silkRed','silkBlue']
LABELS=['团花纹','双鸟纹','云鹤纹','青莲纹','菱形纹','回纹','云气纹','联珠对鹿纹','联珠马纹','花枝纹','海水纹','芙蓉纹']
def signs(folder,atlas,mat):
 # Rasterise text labels at a fixed scale, independently from the image atlas.
 from PIL import Image,ImageDraw,ImageFont
 from functools import lru_cache
 @lru_cache(None)
 def font(f,n):return ImageFont.truetype('C:/Windows/Fonts/'+{'h':'msyhbd.ttc','r':'msyh.ttc','k':'simkai.ttf','s':'simsun.ttc','e':'arial.ttf','b':'arialbd.ttf','t':'times.ttf'}[f],n)
 W=2048
 img=Image.new('RGB',(W,W),'#172433')
 d=ImageDraw.Draw(img)
 def slot(key,x,y,w,h,bg):
  d.rectangle((x,y,x+w-1,y+h-1),fill=bg)
  atlas[key]=[(x+2)/W,1-(y+h-2)/W,(x+w-2)/W,1-(y+2)/W]
  def t(u,v,txt,n,f='k',c='#ffeed1',a='lm'):
   d.text((x+u,y+v),txt,font=font(f,n),anchor=a,fill=c)
  return t
 colors={'silkBlue':'#222d43','silkGreen':'#153c34','silkRed':'#711c28','silkPlum':'#66404d'}
 for i,(title,en,line1,line2,line3,subtitle) in enumerate(INTRO):
  x=7+680*(i%3);y=5+506*(i//3)
  t=slot('story'+str(i),x,y,671,497,colors[THEMES[i]])
  t(46,53,'CHENGDU     /     SHU BROCADE      '+str(i+1).zfill(2),16,'e','#cdaa70')
  t(41,132,title,83)
  t(46,204,en,21,'t','#f4d7a3')
  d.line((x+45,y+247,x+619,y+247),fill='#a88658',width=1)
  for j,line in enumerate((line1,line2,line3)):t(45,287+j*43,line,27,'s')
  t(46,448,subtitle,22,'t')
 for i,label in enumerate(LABELS):
  x=8+i%6*340;y=1524+i//6*106
  t=slot('swatch'+str(i),x,y,332,96,'#d2c8b0')
  t(17,35,str(i+1).zfill(2),32,'t','#312821')
  t(73,33,label,25,'h','#282529')
  t(17,73,'SHU  BROCADE    /    CHENGDU',15,'e','#383233')
 # Actual black suspended boards have a lime square and an arrow over baggage.
 t=slot('aClaim',8,1743,1021,290,'#101827')
 d.rounded_rectangle((41,1780,240,1985),20,'#9aca26')
 for x in (81,199):d.rounded_rectangle((x,1859,x+13,1940),4,'#182031')
 d.rounded_rectangle((96,1859,197,1940),7,'#172138')
 d.rounded_rectangle((124,1841,172,1882),6,None,'#162032',6)
 d.polygon([(139,1830),(139,1814),(113,1814),(146,1787),(178,1814),(155,1814),(155,1830)],fill='#162032')
 t(286,91,'行李提取',101,'r','#ffffff')
 t(291,208,'Baggage Claim',75,'e','#ffffff')
 for i,(cn,en) in enumerate([('自动步道','Moving Walkway'),('请握好扶手','Hold the handrail')]):
  t=slot('aBelt'+str(i),1046,1744+148*i,988,140,'#132039')
  t(59,70,cn,57,'r','#ffffff')
  t(509,69,en,46,'e','#ffffff')
 name='CTU_BrocadeSigns.png'
 img.save(folder/name,compress_level=3)
 mat('brocadeType','ffffff',.531,.048,.246,tex=name)
 mat('brocadeLED','ffffff',.312,.017,.904,tex=name)
def make(folder,atlas,mat):
 cloth(folder,atlas,mat);signs(folder,atlas,mat)
if __name__=='__main__':
 folder=Path('MSFS/PackageSources/modelLib/texture')
 m,a=map(lambda k:json.loads(Path('data/'+k+'.json').read_bytes()),('materials','atlas'))
 def mat(k,c,r,v,i,**kw):m[k]=dict(color=c,rough=r,metal=v,emit=i,**kw)
 make(folder,a,mat)
 for n,data in (('materials',m),('atlas',a)):Path('data/'+n+'.json').write_text(json.dumps(data,indent=1 if n=='materials' else None))
