"""Original procedural surfaces, illuminated wayfinding and fictional timetable atlas."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,math,json,os,random
from pathlib import Path
from scipy.ndimage import gaussian_filter
os.chdir(Path(__file__).resolve().parents[1])
P=Path('MSFS/PackageSources/modelLib/texture');P.mkdir(parents=True,exist_ok=True)
M={}
def mat(key,color,rough=.5,metal=0,emit=0,**kwargs):
 M[key]=dict(color=color,rough=rough,metal=metal,emit=emit,**kwargs)
for key,c in dict(white='e1e3e1',ivory='f5f1e7',chalk='cec9bc',grey='80878a',dark='394048',rubber='1e242a',ink='102337',navy='123066',water='356175',glaze='28505d',sand='b5ac9a',grass2='546d40',leaf='285b37',lime='78a54a',pine='173e2c',bark='584435',gold='c69855',oak='b28552',red='b1252e',clay='ba5432',orange='ff8023',yellow='ffbd10',paint='ebece6',safety='bd4134',blue='25659d',green='188677',wine='692532',skin='ba8161',skin2='e3b899',hair='24212a',aqua='219689',denim='37465c',suit='253247',stone='88877e',silver='b8c3c7',wheel='27282b',trim='535d64').items():mat(key,c)
for n,c,r,s in [('alum','d1d3d1',.3,.63),('steel','7c8b92',.26,.64),('chrome','b6bfc1',.16,.86),('pearl','edece5',.29,.21),('frame','4d6066',.32,.72),('veil','394a51',.32,.44),('bronze','b2874f',.34,.54),('blackglass','24404b',.14,.44),('screen','0d1e2b',.11,.36),('car','f6f5ef',.18,.34),('indigo','163365',.25,.35),('lacquer','aa1d28',.23,.28),('taxi','178c72',.2,.23),('shingle','b7b5af',.38,.5),('louvers','a2a3a0',.47,.4)]:mat(n,c,r,s)
for n,c,s in [('lamp','fff0ca',6),('cool','e2f6ff',4.6),('led','ffa541',4),('hot','ff3212',5),('edge','386fff',3),('mint','3bfbb7',3.5),('light','fce5bb',1.1),('cinnabar','f62f1b',.42),('neon','fff7dd',2.3)]:mat(n,c,.32,0,s)
for n,c,a in [('glass','76b5c9',.32),('sky','8db7c6',.48),('bal','adc9d3',.22),('tinted','356071',.64),('shop','98b7bd',.38)]:mat(n,c,.085,.23,alpha=a)
rg=np.random.default_rng(77)
N=1024;Y,X=np.indices((N,N))
def noise(s):
 a=rg.normal(size=(N,N))
 if s:a=gaussian_filter(a,s,mode='wrap')
 return a/(a.std()+1e-10)
a,b,c,d,e=noise(0),noise(1.5),noise(6),noise(31),noise(89)
def surf(n,rgb,q,tile,rough,metal=0):
 file='CTU_'+n+'.png'
 Image.fromarray(np.clip(np.asarray(rgb)[None,None,:]+q[:,:,None],0,255).astype(np.uint8)).save(P/file,compress_level=3)
 mat(n,'ffffff',rough,metal,tex=file,tile=tile)
def grid(n,w=1):return ((X%n<w)|(Y%n<w))*1.0
surf('paving',[165,161,151],a*7+b*3+c*2+d*4+e*5-43*grid(256,2)+rg.normal(0,5,(4,4))[Y//256,X//256],20,.82)
surf('asphalt',[70,72,75],a*8+b*4+c*1+d*2+e*4,9,.87)
surf('tarmac',[55,54,53],a*7+b*3+c*2+d*2+e*4,12,.85)
surf('lawn',[95,108,62],a*7+b*4+c*4+d*6+e*8+np.sin(X*math.pi/128)*3,52,.93)
surf('slab',[182,180,170],a*5+b*2+d*3+e*4-24*grid(512,2),6,.63)
surf('marble',[200,193,184],a*5+b*2+d*2+1.2*c-32*grid(128,1)+rg.normal(0,2.3,(8,8))[Y//128,X//128],8,.127,.13)
surf('tile',[124,131,134],a*3+b*2+d*1.5-22*grid(128),8,.146,.14)
surf('roof',[193,191,182],a*2+d*4+e*3-38*(Y%32<2)+14*(Y%32==2)-12*(X%512<2),13.6,.43,.51)
surf('soffit',[205,203,194],a*3+d*3-90*(X%16<5)-14*(Y%256<2),3.2,.5,.25)
surf('clad',[195,197,195],a*3+c*1+e*3-49*grid(256,2),5.6,.4,.44)
surf('carpet',[83,102,111],a*6+b*3+d*5-13*grid(128,2)+6*np.cos(X*math.pi/16),6,.87)
grains=(a,b,c,d,e)
# Atlas coordinates are stored bottom left first for Blender.
S=4096
img=Image.new('RGB',(S,S),'#111e29');atlas={}
fontDir=Path('C:/Windows/Fonts')
def ft(h,k='zh'):return ImageFont.truetype(str(fontDir/dict(zh='msyhbd.ttc',cn='msyh.ttc',en='arialbd.ttf',thin='arial.ttf',brush='simkai.ttf',narrow='ARIALNB.TTF')[k]),max(2,round(h)))
def tx(dr,x,y,t,h,col='white',font='zh',anc='mm',width=None):
 f=ft(h,font)
 if width and (L:=dr.textlength(t,font=f))>width:f=ft(h*width/L,font)
 dr.text((x,y),t,col,font=f,anchor=anc)
xc=yc=row=0
cards={}
def make(key,w,h,bg,func):
 global xc,yc,row

 im=Image.new('RGB',(w,h),bg);dr=ImageDraw.Draw(im)
 func(dr,w,h)
 # Leave mip guard space. Preserve display resolution on thin number plates.
 if w>245 and key not in ['fids','snow','display','arrivals']:
  im=im.resize((round(w*.795),round(h*.795)),Image.Resampling.LANCZOS)
 cards[str(key)]=im
def pack(key,im):
 global xc,yc,row
 w,h=im.size
 # Lowest skyline packing accommodates irregular displays.
 candidates=[(max(skyline[j:j+w+12]),j) for j in range(0,S-w-11,2) if j==0 or skyline[j]!=skyline[j-1] or skyline[j]!=skyline[j-2] or j==S-w-12]
 yc,xc=min(candidates)
 if yc+h+12>S:raise Exception((key,'atlas full',yc,h))
 cap=yc+h+12
 skyline[xc:xc+w+12]=[cap]*(w+12)
 x,y=xc+6,yc+6;img.paste(im,(x,y))
 for r in range(1,6):
  img.paste(im.crop((0,0,1,h)),(x-r,y));img.paste(im.crop((w-1,0,w,h)),(x+w+r-1,y))
  img.paste(im.crop((0,0,w,1)),(x,y-r));img.paste(im.crop((0,h-1,w,h)),(x,y+h+r-1))
 atlas[str(key)]=[(x+.5)/S,1-(y+h-.5)/S,(x+w-.5)/S,1-(y+.5)/S]
 xc+=w+12;row=max(row,h+12)
ink='#0a1828';yellow='#ffcf32';sky='#32bdf7';warm='#f6e4c4'
def fids(d,w,h):
 d.rectangle((0,0,w,82),'#002d59')
 tx(d,22,40,'国内出发   Departures',47,'white','zh','lm');tx(d,w-20,40,'09:27',50,yellow,'en','rm')
 for i,t in enumerate(['时间 TIME','航班 FLIGHT','目的地 DESTINATION','登机口 GATE','状态 STATUS']):tx(d,[15,148,374,710,837][i],110,t,23,sky,'zh','lm')
 for i,(city,en,id) in enumerate([('北京首都','Beijing','CA 4101'),('上海虹桥','Shanghai','MU 5406'),('广州','Guangzhou','CZ 3404'),('杭州','Hangzhou','3U 8911'),('深圳','Shenzhen','CA 4321'),('西安','Xi’an','3U 8363'),('昆明','Kunming','MU 5848'),('拉萨','Lhasa','CA 4403'),('南京','Nanjing','MU 2806'),('厦门','Xiamen','MF 8402'),('武汉','Wuhan','CA 8222'),('海口','Haikou','3U 8751')]):
  y=151+i*43
  d.rectangle((0,y-20,w,y+20),'#13375c' if i%2 else '#0b2952')
  tx(d,18,y,'%02d:%02d'%(9+(40+i*9)//60,(40+i*9)%60),29,'white','en','lm')
  tx(d,149,y,id,29,yellow,'en','lm')
  tx(d,375,y,city+'   '+en,26,'white','zh','lm')
  tx(d,768,y,str(131+i*3),32,yellow,'en')
  tx(d,840,y,'正在登机' if i<3 else '办理值机',27,'#74edac' if i<3 else 'white','zh','lm')
make('fids',1024,672,'#071e3c',fids)
def panda(d,w,h):
 for y in range(h):d.line((0,y,w,y),(18+y//6,94+y//4,99+y//7))
 for i in range(44):
  x=rg.integers(0,w);y=rg.integers(0,h)
  d.line((x,y,x+26,y-43),'#78b879',4)
 for x in (780,928):d.ellipse((x-40,48,x+33,121),'#132333')
 d.ellipse((746,69,962,257),'white')
 for x in (811,900):
  d.ellipse((x-29,122,x+25,184),'#132333');d.ellipse((x-5,139,x+4,151),'white')
 d.ellipse((844,174,865,188),'#132333');tx(d,58,112,'成都，安逸。',78,'white','zh','lm')
 tx(d,60,212,'A LITTLE TIME IN CHENGDU',30,warm,'en','lm')
make('panda',1024,320,'#2c675e',panda)
def label(key,zh,en='',bg=ink,col='white',w=512,h=128):
 def paint(d,w,h):
  tx(d,w/2,h*(.32 if en else .46),zh,h*(.46 if en else .7),col,'zh',width=w*.93)
  if en:tx(d,w/2,h*.795,en,h*.235,col,'zh' if any(ord(c)>255 for c in en) else 'en',width=w*.94)
 make(key,w,h,bg,paint)
for k,a,b in [('gate','↑  登机口  129 – 177','Boarding Gates'),('exit','↓  出口  ·  行李提取','Exit  /  Baggage Claim'),('sec','←  安检   01 – 35','Security Check'),('sec1','安检  ↑   101 – 125','Security Check  /  Gates'),('depart','国内出发    ↑','Domestic Departures'),('check','→   值机  H – U','Check-in'),('info','?  问讯   Information',''),('arrival','到达   Arrivals',''),('transfer','中转   Transfers  →',''),('baggage','行李提取','Baggage Claim'),('sichuan','四川航空','SICHUAN AIRLINES'),('airchina','中国国际航空','AIR CHINA'),('ceair','中国东方航空','CHINA EASTERN'),('south','中国南方航空','CHINA SOUTHERN'),('economy','经济舱  ·  国内值机','Economy   |   Check-in'),('cafe','锦里咖啡','JINLI   COFFEE'),('tea','蜀 茶   SHU  TEA',''),('noodle','川味面馆','SICHUAN   KITCHEN'),('book','天府书屋','BOOKS   &   GIFTS'),('shop','成都伴手礼','GIFTS   OF   CHENGDU'),('rest','卫生间  90 m    →','Restrooms'),('welcome','成都双流国际机场','CHENGDU SHUANGLIU INTERNATIONAL AIRPORT'),('bus','机场巴士','Airport Shuttle'),('hold','请在黄线外等候','Please wait behind the line')]:
 bg={'sichuan':'#ae1821','airchina':'#152952','ceair':'#123e83','south':'#006fa7','cafe':'#45271b','book':'#b6773e','tea':'#214339','shop':'#783327','noodle':'#a62d20','economy':'#153d82'}.get(k,ink)
 label(k,a,b,bg,yellow if k in ['gate','sec','exit','sec1','depart'] else 'white',1024 if k=='welcome' else 512,160 if k=='welcome' else 128)
for n in 'ABCDEFGHJKLMNPQRSTU':
 label(n,n,'', '#101d38' if n in 'LMNPQRS' else ink,'white',156,210)
for n in range(1,17):label('door'+str(n),str(n),'出发   Departures','#112e63','white',170,144)
for k in ['T1','T2']:label(k,k,'航站楼 TERMINAL','#12366c','white',246,230)
for k in ['02L','20R','02R','20L','A1','A3','B2','C1','C3','D1','D2','E2','T1 →','T2 →','T3 →','S1','S2']:label(k,k,'','#080a0d',yellow,192,92)
for n in range(101,178):label(n,str(n),'',yellow,'#12151b',160,92)
for n in [*range(1,30),*range(40,76)]:label('ck'+str(n),('自助行李托运  ' if 40<=n<=47 else '人工值机  ')+str(n).zfill(2),'SELF BAG DROP' if 40<=n<=47 else 'CHECK-IN','#039ec4' if 40<=n<=47 else '#133d69','white',174,70)
from surfaces import finishes
finishes(mat,surf,make,label,tx,M,X,Y,*grains,np,rg)
mat('walkdeck','ffffff')
mat('stand','ffffff',.846,0,tex='CTU_stand.png',tile=20)
mat('aggregate','ffffff',.188,.062,tex='CTU_Aggregate.png',tile=1.6)
mat('freight','bb2734',.263,.11)
mat('sfring','393937',.489,.144)
mat('ullight','ffebb2',.32,0,2.21)
mat('sftop','b4b2ab',.51,.17)
mat('workshop','ffffff',.52,.39,tex='CTU_Workshop.png',tile=6.4)
mat('bluedoor','295085',.46,.32)
mat('facadeblue','234276',.39,.32)
mat('sandwall','c4a478',.53,.05)
mat('wiredglass','75878a',.31,.25,alpha=.63)
mat('dockglass','477290',.173,.55)
mat('epoxy','737e81',.249,.074)
mat('satchair','ddd2bb',.381,.071)
mat('gateblue','222750',.33,.08)
label('satbus','穿梭巴士     卫星厅','Satellite Hall Shuttle','#191e41','white',421,92)
label('satdoor','登机口    50 – 56','Boarding Gates','#191e41','white',421,92)
label('satclinic','医疗服务点','First Aid','#16785a','white',227,94)
label('satlounge','贵宾休息室','First Class Lounge','#352e2b','white',364,87)
from graphics import graphics
graphics(mat,make,label,tx)
skyline=[0]*S
for key,card in sorted(cards.items(),key=lambda it:(-it[1].height,-it[1].width)):pack(key,card)
print('Atlas',max(skyline),S)
img.save(P/'CTU_FIDS.png')
mat('sign','ffffff',.36,0,.44,tex='CTU_FIDS.png')
from boards import pack as pack_boards
pack_boards(P,atlas,mat)
from boards import finishes
finishes(P,M)
from boards import shops
shops(P,atlas,mat)
from boards import kitchens
kitchens(P,atlas,mat)
from boards import signs
signs(P,atlas,mat)
from arrival_art import make as arrival_media
arrival_media(P,atlas,mat)
from service_art import make as concessions
concessions(P,atlas,mat)
from brocade_art import make as brocade_design
brocade_design(P,atlas,mat)
from north_art import make as north_illustrations
north_illustrations(P,atlas,mat)
from intl_art import make as international_boards
international_boards(P,atlas,mat)
from hq_material import add as office_media
office_media(mat)
from road_art import make as local_detail
local_detail(P,atlas,mat)
from pier_art import make as bridge_ads
bridge_ads(P,atlas,mat)
from finish_pbr import finish
finish(M,P)
json.dump(M,open('data/materials.json','w'),indent=1);json.dump(atlas,open('data/atlas.json','w'))


