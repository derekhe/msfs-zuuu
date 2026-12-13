"""Original bilingual signage for the circulating galleries. Static flights are illustrative."""
def graphics(mat,make,label,tx):
 mat('archgold','ffb306',.29,.155,1.055)
 mat('coffeem','292323',.37,.115)
 mat('redtube','fc3549',.31,.07,3.4)
 blue='#091727';yellow='#ffda36';mint='#70e0ae'
 def guide(key,cn,en,icon='↗',bg='#198257',w=480):
  def paint(d,w,h):
   d.rounded_rectangle((13,13,85,85),radius=9,fill=bg)
   tx(d,48,47,icon,46,'white','zh')
   tx(d,106,31,cn,37,'white','zh','lm',w-118)
   tx(d,106,74,en,22,'#ebf8ff','en','lm',w-118)
  make(key,w,98,'#0b1623',paint)
 guide('to4f','餐饮   上夹层','Restaurants   /   4F','↑',w=381)
 guide('from4f','出发大厅','Departures   /   3F','↓',w=368)
 guide('umwc','卫生间','Restrooms','↑',w=310)
 guide('rB','登机口   22 – 24','Boarding Gates   /   1F','↓',w=392)
 guide('rC','登机口   25 – 26','Boarding Gates   /   1F','↓',w=392)
 guide('backB','出发层    B 指廊','Departures   /   2F','↑',w=358)
 guide('backC','出发层    C 指廊','Departures   /   2F','↑',w=358)
 for name,ids in [('E','32 – 35'),('F','36 – 38'),('G','39 – 45')]:
  guide('r'+name,'登机口   '+ids,'Boarding Gates   /   1F','↓',w=392)
  guide('back'+name,'出发层    '+name+' 指廊','Departures   /   3F','↑',w=354)
 label('eDoors','←  34 · 35         32 · 33  →','登机口   /   Boarding Gates',blue,yellow,391,95)
 label('fDoors','←  37 · 38          36  →','登机口   /   Boarding Gates',blue,yellow,391,95)
 label('gDoors','39 · 40 · 41    →    42 – 45   ↑','登机口   /   Boarding Gates',blue,yellow,435,95)
 for s in map(str,[*range(22,27),*range(32,46)]):
  label('coach'+s,s,'登机口   GATE',blue,yellow,149,114)
 label('boardBus','摆渡车登机','Boarding by Bus',blue,'white',307,82)
 label('bDoors','←   24       23   ↑       22   →','登机口   /   Boarding Gates',blue,yellow,439,104)
 label('cDoors','←   26            25   →','登机口   /   Boarding Gates',blue,yellow,384,97)
 guide('claim','行李提取','Baggage Claim','↑')
 guide('down','到达    行李提取','Arrivals   /   Baggage Claim','↓')
 guide('right','行李提取   到达','Baggage Claim    Arrivals','→')
 guide('town','出口   出租车   地铁','Exit    Taxi    Metro','↑',w=512)
 guide('metro','地铁    停车场','Metro   /   Parking','↓','#0877b9')
 guide('lift','电梯','Elevator','↕','#0980bd',292)
 guide('trains','地铁   高铁','Metro   /   Railway','↕','#0786be',334)
 guide('depg','出发大厅','Departures','↑','#2977b3',353)
 guide('artwalk','登机口  118 – 177','Boarding Gates','→','#cc971a',483)
 guide('cross','登机口  101 – 108','Boarding Gates','←','#cd9621',483)
 for k,cn,en in [('gA','A   101 – 108','Boarding Gates'),('gC','C   118 – 125','Boarding Gates'),('gD','D   129 – 142','Boarding Gates'),('gF','F   154 – 169','Boarding Gates'),('gG','G   170 – 177','Boarding Gates'),('cSec','国内安检   C','Domestic Security Check'),('bSec','国内安检   B','Domestic Security Check'),('flights','航班信息','Flight Information'),('gateRus','↑   登机口  109 – 155','Boarding Gates'),('gateL','←  登机口  156 – 177','Boarding Gates')]:
  label(k,cn,en,'#101a23',yellow if k[0]=='c' or k[0]=='b' else 'white',356,93)
 for i in [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16]:
  label('id'+str(i),str(i),'',blue,'white',94,114)
 for i in range(109,118):
  label('gt'+str(i),str(i),'登机口  /  GATE','#07121a',yellow,142,113)
 for i in ['2F','3F','1F','B1','B2']:label('level'+i,i,'',blue,'white',122,117)
 for a in ['H','J','K','L','M','N','P','Q','R','S','T','U']:
  label('isle'+a,a,'',blue,'white',158,286)
 for key,city,en,code,tm in [('out1','北京首都','BEIJING','3U 8883','11:30'),('out2','昆明','KUNMING','MU 5852','18:20'),('out3','广州','GUANGZHOU','CZ 3404','16:30'),('out4','上海虹桥','SHANGHAI','CA 4501','13:45')]:
  def display(d,w,h):
   for i in range(h):d.line((0,i,w,i),(11,54+round(62*i/h),118+round(89*i/h)))
   d.ellipse((14,14,49,49),'#ffeff4');d.polygon([(21,32),(46,26),(33,44)],'#db193e')
   tx(d,63,31,code,33,'white','en','lm')
   tx(d,w-17,32,tm,35,'white','en','rm')
   d.line((20,63,w-20,63),'#8bc7e2',2)
   tx(d,w/2,111,city,55,'white','zh')
   tx(d,w/2,158,en,23,'#d3f0ff','en')
   d.rectangle((0,h-39,w,h),'#0c325c')
   tx(d,w/2,h-21,'请在此候机   PLEASE WAIT',19,'white','zh')
  make(key,409,221,'#11378a',display)
 def claim(d,w,h):
  d.rectangle((0,0,w,75),'#103366')
  tx(d,21,32,'到达航班',38,'white','zh','lm');tx(d,212,38,'Arrivals',25,'white','en','lm')
  for j,(air,cn,t) in enumerate([('3U 8884','北京首都','10:37'),('CZ 3403','广州','11:23'),('MU 5405','上海虹桥','11:46'),('CA 4112','北京首都','12:33'),('3U 8608','深圳','13:00'),('CA 4492','杭州','13:16'),('MU 5851','昆明','13:30'),('3U 8824','拉萨','13:42'),('CZ 3468','广州','13:55'),('3U 8666','深圳','14:55'),('MU 5411','上海虹桥','15:30'),('CA 4322','长沙','15:48')]):
   y=100+j*37
   d.rectangle((0,y-18,w,y+18),'#06285a' if j%2==0 else '#113c7f')
   tx(d,12,y,t,20,'white','en','lm');tx(d,82,y,air,19,yellow,'en','lm')
   tx(d,183,y,cn,20,'#f1fbff','zh','lm');tx(d,w-17,y,'已到达' if j<3 else '预计',17,mint,'zh','rm')
  tx(d,16,h-26,'成都双流国际机场     CHENGDU',18,'white','zh','lm')
 make('arrivals',352,574,'#0c3970',claim)
 def directory(d,w,h):
  d.rectangle((0,0,w,58),'#152837')
  tx(d,w/2,29,'航站楼导览   DIRECTORY',23,'white','zh')
  for j in (0,1):
   y=95+136*j
   d.rounded_rectangle((22,y+66,w-22,y+84),radius=6,fill='#ddb168')
   for i in (0,1,2):
    x=31+112*i
    d.rounded_rectangle((x,y,x+18,y+79),radius=6,fill='#ddb168')
    tx(d,x+9,y+12,'ABCDEF'[j*3+i],14,blue,'en')
   d.rectangle((74,y+85,w-74,y+115),'#7e9da6')
   tx(d,w/2,y+100,'T'+str(j+1),19,'white','en')
  for i,cap in enumerate(['出发大厅  Departures','到达大厅  Arrivals','地铁站    Metro Station']):
   y=404+i*42
   d.line((20,y-22,w-20,y-22),'#37516d',1);tx(d,23,y,cap,20,'white','zh','lm')
 make('directory',301,524,blue,directory)
 def jade(d,w,h):
  for y in range(h):d.line((0,y,w,y),(21,110+y//2,142+y//3))
  for j in range(5):
   x=w*.62+j*52
   d.line((x,0,x-36,h),'#79bca2',3)
   for i in range(5):
    y=i*h/5
    d.polygon([(x-13,y),(x-30,y+6),(x-54,y+35),(x-24,y+18)],fill='#90b58d')
  tx(d,34,66,'蜀风雅韵  ·  安逸成都',46,'white','zh','lm')
  tx(d,35,130,'WELCOME   TO   CHENGDU',24,'#f6d995','en','lm')
 make('jadeAd',856,177,'#145b5a',jade)
 def menu(d,w,h):
  tx(d,w/2,31,'蓉城茶饮    CHENGDU',26,'#f3c580','zh')
  for i,(a,b) in enumerate([('竹叶青','Zhuyeqing'),('茉莉花茶','Jasmine'),('盖碗茶','Gaiwan'),('拿铁咖啡','Latte')]):
   y=i*35+73
   d.line((21,y-18,w-21,y-18),'#86734e',1)
   tx(d,21,y,a,20,'#faf5e4','zh','lm')
   tx(d,w-21,y,b,17,'#ece2d1','en','rm')
 make('teaMenu',338,204,'#163333',menu)
 label('shuBar','巴山蜀水','TEA  AND  COFFEE','#1d3b31','#ffd78b',358,104)
 label('bronzeBar','古蜀文明','TEA  AND  COFFEE','#3f2921','#ffd78b',358,104)
 mat('silk','e0bd88',.48,.22,.125,alpha=.294)
 for i,color in enumerate(('c57449','c98761','be9077','948f87','728e8e','448992','228b9b')):
  mat('shuOxide'+str(i),color,.292,.57,.162)
 def paired(d,w,h):
  for i,n in enumerate(['113','114']):tx(d,w/2,41+76*i,n,69,yellow,'en')
 make('dual',156,166,'#101416',paired)
 def upright(d,w,h,lower=False):
  d.ellipse((36,16,89,69),outline='white',width=3)
  tx(d,62,43,'↑' if not lower else '←',39,'white','zh')
  tx(d,62,95,'登机口',20,'white','zh')
  tx(d,62,115,'Gates',14,'white','en')
  tx(d,62,146,'113–114' if not lower else '118',24,'white','en')
  d.rectangle((3,174,122,239),'#ffd129' if not lower else '#bb165a')
  tx(d,64,205,'112 →' if not lower else '25–26 ↗',25,'#121518' if not lower else 'white','zh')
 make('to112',125,242,'#0a111c',upright)
 make('to118',125,242,'#0a111c',lambda d,w,h:upright(d,w,h,True))
 mat('burgundy','603144',.494,.14)
 mat('roast','177451',.32,.136,.119)
 mat('sage','9eafa1',.576,.017)
 mat('hotgold','ebbb59',.372,.181,.226)
 mat('espressobrown','50362a',.49,.062)
 mat('birch','d2a378',.482,.051)
 mat('milktea','d0bc9f',.354,.077)

 label('to121','121','',blue,yellow,156,154)
 label('to123','122  /  123','',blue,yellow,237,116)
 from river import murals
 murals(make,label,tx)
 mat('lightwall','e2e2dd',.41,.07)
 mat('signblue','131b24',.51,.13)
 mat('clayseat','ae6541',.61,0)
 mat('halo','fff5ee',.39,.14,3.3)
 mat('oolong','765134',.54,.05)
 mat('forest','3e7645',.65,.1)

