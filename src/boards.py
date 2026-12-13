"""Pack native LED art on a single power-of-two sheet for MSFS.
Each panel uses a centred UV window. Typography is separate model geometry.
"""
from pathlib import Path
import json,subprocess,shutil
# 4096 x 2048. Pad every edge to leave space for mip filtering on lit screens.
cells={'Panda':(8,8,2032,677),'Peaks':(2056,8,2032,677),'Flight':(8,704,1520,855),
       'Lake':(1544,704,1520,855),'Shop':(3080,704,1008,1008)}
def pack(folder,atlas,mat):
 name='CTU_Billboards.png'
 fp=folder/name;prog=shutil.which('magick')
 if not prog:raise RuntimeError('ImageMagick 7 is needed to pack the SDK texture')
 cmd=[prog,'-size','4096x2048','xc:#18202b']
 for k,(x,y,w,h) in cells.items():
  src=Path('assets/boards')/(k+'.png')
  cmd+=['(',str(src),'-resize',str(w)+'x'+str(h)+'!','-bordercolor','#141c22','-border','2x2',')','-geometry','+'+str(x-2)+'+'+str(y-2),'-composite']
  atlas[k]=[(x+1.5)/4096,1-(y+h-1.5)/2048,(x+w-1.5)/4096,1-(y+1.5)/2048]
 subprocess.run([*cmd,'-strip','-depth','8','-define','png:compression-level=3','PNG24:'+str(fp)],check=True)
 mat('video','ffffff',.355,.021,.955,tex=name)
 mat('shelves','ffffff',.514,.01,.232,tex=name)
def window(key,ratio):
 from core import atlas
 x,y,X,Y=atlas[key];aspect=(X-x)*(1 if key in ("Cuisinewall","Fastwall") else 2)/(Y-y)
 u=(x+X)*.5;v=(y+Y)*.5
 w=(X-x)*.5*min(1,ratio/aspect);h=(Y-y)*.5*min(1,aspect/ratio)
 return u-w,v-h,u+w,v+h
def show(key,o,w,h,r=0,l=0,mt='video'):
 from core import axis,Z,plate
 x,y,X,Y=window(key,w/h)
 plate(mt,o,w,h,axis(r)[0],Z,[(x,y),(X,y),(X,Y),(x,Y)],l)
def slogan(o,w,h,r):
 from terminal import letters
 from core import pos
 # Set horizontal and vertical letter sizes independently of the screen aspect.
 b=min(h,w*.55)
 for txt,x,z,W,H,mt,f in [('从成都出发',-.222,.124,.409,.143,'halo','simkai'),('FLY   CHENGDU',-.247,-.079,.351,.045,'ivory','arialbd')]:
  letters(txt,pos(o,r,x*w,-.02,z*b),W*w,H*b,mt,r,0,f=f,dep=0)

def finishes(folder,materials):
 """Convert the full-resolution art to SDK textures. Distances in metres/repeat."""
 for name,source,span,roughness,metallic in (
    ('stand','ApronConcrete',20,.846,0),('workshop','Workshop',6.4,.52,.39), ('aggregate','Aggregate',1.6,.182,.062), ('paving','Slab',20,.818,0), ('zinc','Zinc',6.40,.395,.535), ('marble','Stone',1.65,.151,.062)):
  m=materials[name]
  m.update(tile=span,rough=roughness,metal=metallic)
  src=Path('assets/boards')/(source+'.png')
  subprocess.run([shutil.which('magick'),str(src),'-resize','1024x1024!','-strip','-depth','8','-define','png:compression-level=4','PNG24:'+str(folder/m['tex'])],check=True)
 # Netted shrink wrap spans one full pallet, not a repeating planar surface.
 f=folder/'CTU_Pallet.png'
 subprocess.run([shutil.which('magick'),'assets/boards/Pallet.png','-resize','1024x512!','-strip','-depth','8','PNG24:'+str(f)],check=True)
 materials['wrapped']=dict(tex=f.name,color='ffffff',rough=.428,metal=.026,emit=0)
def shops(folder,atlas,mat):
 # Each real-world reference has its own generated back wall, all one material.
 name='CTU_Stores.png';cmd=[shutil.which('magick'),'-size','4096x2048','xc:#2c211b']
 for i,key in enumerate(['Bookwall','Espressowall','Pandawall','Marketwall']):
  src=Path('assets/boards')/(key+'.png')
  x,y=i%2*2048,i//2*1024
  cmd+=['(',str(src),'-resize','2032x1008!','-virtual-pixel','edge','-set','option:distort:viewport','2048x1024-8-8','-distort','SRT','0','+repage',')','-geometry',f'+{x}+{y}','-composite']
  atlas[key]=[(x+10)/4096,1-(y+1014)/2048,(x+2038)/4096,1-(y+10)/2048]
 subprocess.run([*cmd,'-strip','-depth','8','-define','png:compression-level=4','PNG24:'+str(folder/name)],check=True)
 mat('merchandise','ffffff',.521,.008,.486,tex=name)

def kitchens(folder,atlas,mat):
 # Each real-world reference has its own generated back wall, all one material.
 name='CTU_Kitchen.png';cmd=[shutil.which('magick'),'-size','2048x2048','xc:#2c211b']
 for i,key in enumerate(['Cuisinewall','Fastwall']):
  src=Path('assets/boards')/(key+'.png')
  x,y=0,i*1024
  cmd+=['(',str(src),'-resize','2032x1008!','-virtual-pixel','edge','-set','option:distort:viewport','2048x1024-8-8','-distort','SRT','0','+repage',')','-geometry',f'+{x}+{y}','-composite']
  atlas[key]=[(x+10)/2048,1-(y+1014)/2048,(x+2038)/2048,1-(y+10)/2048]
 subprocess.run([*cmd,'-strip','-depth','8','-define','png:compression-level=4','PNG24:'+str(folder/name)],check=True)
 mat('kitchen','ffffff',.521,.008,.486,tex=name)

def signs(folder,atlas,mat):
 name='CTU_FoodSigns.png'
 subprocess.run([shutil.which('magick'),'assets/boards/NoodleLightbox.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for key,top,bottom in [('Deng',3,217),('Leshan',225,438),('Bowls',446,661),('Snacks',668,885)]:
  atlas[key]=[.003,1-bottom/887,.997,1-top/887]
 mat('foodsign','ffffff',.35,.04,.566,tex=name)

 name='CTU_FoodWall.png'
 subprocess.run([shutil.which('magick'),'assets/boards/DiningDetails.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i,key in enumerate(('Noodles','Tofu','River','Drinks')):
  atlas[key]=[i*.25+.003,.005,(i+1)*.25-.003,.995]
 mat('wallart','ffffff',.465,.017,.236,tex=name)
 name='CTU_Chengdu.png'
 subprocess.run([shutil.which('magick'),'assets/boards/ChaoshouPanels.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for key,top,bottom in [('Hong',4,216),('Fry',226,437),('Soup',448,657)]:
  atlas[key]=[.003,1-bottom/887,.997,1-top/887]
 for i in range(4):atlas['Old'+str(i)]=[i*.25+.003,.006,(i+1)*.25-.003,.248]
 for i in range(16):
  j=i%8;key='Dish'+str(i)
  a,b=(226,437) if i<8 else (448,657)
  atlas[key]=[j*.125+.0025,1-b/887,(j+1)*.125-.0025,1-a/887]
 mat('chaosign','ffffff',.411,.04,.778,tex=name)
 mat('chaophoto','ffffff',.47,.026,.041,tex=name)

 name='CTU_FastMenu.png'
 subprocess.run([shutil.which('magick'),'assets/boards/FastMenus.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i in range(8):
  j=i%4
  atlas['Fast'+str(i)]=[.25*j+.002,.506-(i//4)*.5,.25*(j+1)-.002,.995-(i//4)*.50]
 mat('fastmenu','ffffff',.34,.048,.651,tex=name)

 name='CTU_Murals.png'
 subprocess.run([shutil.which('magick'),'assets/boards/TerminalMurals.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i,key in enumerate(('Brunch','Rooster','Qingcheng','Kuanzhai')):
  j=i%2
  atlas[key]=[.5*j+.003,.506-(i//2)*.5,.5*(j+1)-.003,.994-(i//2)*.5]
 mat('mural','ffffff',.545,.025,.095,tex=name)

 name='CTU_Bakery.png'
 subprocess.run([shutil.which('magick'),'assets/boards/BakeryShelves.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for key,a,b,c,d in [('Breadwall',6,2,761,508),('Cakes',772,6,1530,508),('BrewWare',4,517,760,1019),
                     ('Beans0',0,517,377,1017),('Beans1',384,517,762,1017),
                     ('CoffeeA',775,522,1529,746),('CoffeeB',775,748,1529,1009)]:
  atlas[key]=[a/1536,1-d/1024,c/1536,1-b/1024]
 mat('bakery','ffffff',.452,.02,.406,tex=name)
 mat('barled','ffffff',.362,.05,.883,tex=name)


 name='CTU_FreshFood.png'
 subprocess.run([shutil.which('magick'),'assets/boards/FishNoodles.png','-resize','2048x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 for i,key in enumerate(('Fish','Lanzhou','Spicy','Roast')):
  j=i%2
  atlas[key]=[.5*j+.003,.506-(i//2)*.5,.5*(j+1)-.003,.994-(i//2)*.5]
 mat('gourmet','ffffff',.438,.04,.413,tex=name)

 for key,token,tile,rgh in [('CourtAsphalt','court',11.8,.862),('ParkGrass','parkGrass',5.7,.81)]:
  name='CTU_'+key+'.png'
  subprocess.run([shutil.which('magick'),'assets/boards/'+key+'.png','-resize','1024x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
  mat(token,'ffffff' if key=='CourtAsphalt' else 'd6ddcc',rgh,.01,tex=name,tile=tile)
 name='CTU_PlazaGranite.png'
 subprocess.run([shutil.which('magick'),'assets/boards/PlazaGranite.png','-resize','1024x1024!','-strip','-depth','8','PNG24:'+str(folder/name)],check=True)
 mat('plazaGranite','ffffff',.768,.038,tex=name,tile=4.8)
 name='CTU_Camphor.png'
 subprocess.run([shutil.which('magick'),'assets/boards/Camphor.png','-resize','1024x1024!','-strip','-depth','8','PNG32:'+str(folder/name)],check=True)
 mat('camphor','ffffff',.684,.016,tex=name,cutout=.41)

