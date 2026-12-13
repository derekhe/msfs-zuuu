"""Power-of-two concession inserts, UV guards for type, cabinet and menu screens."""
from pathlib import Path
import subprocess,shutil,json
def make(folder,atlas,mat):
 def pack(key,pics):
  file='CTU_'+key+'.png'
  cmd=[shutil.which('magick'),'-size','2048x2048','xc:#24201f']
  for source,w,h,x,y in pics:
   cmd+=['(',str(Path('assets/boards')/(source+'.png')),'-resize',f'{w}x{h}!','-virtual-pixel','edge','-set','option:distort:viewport',f'{w+10}x{h+10}-5-5','-distort','SRT','0','+repage',')','-geometry',f'+{x-5}+{y-5}','-composite']
  subprocess.run([*cmd,'-strip','-depth','8','-define','png:compression-level=3','PNG24:'+str(folder/file)],check=True)
  return file
 def uv(key,x,y,r,b):
  atlas[key]=[(x+3)/2048,1-(b-3)/2048,(r-3)/2048,1-(y+3)/2048]
 file=pack('PickupFood',[('AirportKitchen',2032,854,8,8),('McCounter',2032,1152,8,881)])
 uv('openpass',8,8,2040,862)
 uv('drawers',8,558,2040,862)
 uv('sodacups',1278,10,2038,563)
 uv('fryer',8,12,1268,563)
 uv('cakes',18,1388,2032,2029)
 for i in range(3):uv(f'swiss{i}',18,1409+i*207,2032,1610+i*207)
 for i in range(5):uv('orderMeal'+str(i),12+i*406,885,410+i*406,1361)
 mat('pickTile','ffffff',.416,.066,.258,tex=file)
 mat('pickLED','ffffff',.343,.033,.797,tex=file)
 mat('amberHood','e35917',.335,.031,.275)
 mat('lemoHide','c37f48',.458,.027,0)
 mat('plumShell','5e3126',.317,.035,0)
 mat('seaChair','1fabbf',.308,.063,0)
 mat('sandSeat','ebcfb0',.502,.081,0)
 mat('walnutBar','80583d',.429,.036,0)
 file=pack('Wangji',[('WangjiFood',1011,1011,7,7),('DiningDetails',1010,1011,1031,7),('ArrivalCoolers',2032,1009,8,1031)])
 for i in range(4):uv(f'wang{i}',8+(i%2)*506,8+(i//2)*506,510+(i%2)*506,510+(i//2)*506)
 uv('shopMural',1031,7,2041,1018)
 uv('panorama',1537,358,1788,651)
 uv('highland',1537,50,1788,345)
 uv('lowtown',1537,602,1788,897)
 uv('crystal',1792,11,2039,1009)
 uv('chill',8,1031,1017,2040)
 uv('crisps',1033,1031,2040,2040)
 for i in range(3):uv(f'fridge{i}',10+i*335,1039,339+i*335,2033)
 for i in range(5):uv(f'snacks{i}',1034,1034+i*201,2036,1233+i*201)
 mat('wangLit','ffffff',.381,.065,.712,tex=file)
 mat('foodShop','ffffff',.435,.022,.295,tex=file)
 name=pack('ShuTrips',[('ShuTrips',2032,1008,8,8),('NoodlePrep',2032,1008,8,1031)])
 for j in range(4):uv('shuTrip'+str(j),9+j*508,13,513+j*508,1011)
 uv('noodlePrep',11,1033,2038,2037)
 mat('tripLED','ffffff',.371,.043,.674,tex=name)
if __name__=='__main__':
 d=Path('MSFS/PackageSources/modelLib/texture')
 m,a=map(lambda k:json.loads(Path('data/'+k+'.json').read_bytes()),('materials','atlas'))
 def mat(k,c,r,v,i,**kw):m[k]=dict(color=c,rough=r,metal=v,emit=i,**kw)
 make(d,a,mat)
 for n,data in (('materials',m),('atlas',a)):Path('data/'+n+'.json').write_text(json.dumps(data,indent=1 if n=='materials' else None))
