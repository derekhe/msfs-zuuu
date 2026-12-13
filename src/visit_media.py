"""Chinese review captions for actual Blender renders and local sound stems."""
from pathlib import Path
from re import fullmatch,sub

groups={
 'departures':'出发值机大厅','D/E/F':'D、E、F 指廊','A':'A 指廊','B':'B 指廊','C':'C 指廊','G':'G 指廊',
 'arrivals':'行李提取厅','A fragrance':'A 指廊香化区','door 06 kitchen':'06 号门餐饮','south restaurant':'南侧餐饮',
 'convenience':'便利店','arrival vestibule':'到达门厅','food gallery':'餐饮街','arrivals restaurant 04':'04 到达口餐饮',
 'express station':'快捷小站','S2 kitchen':'S2 小吃店','S9 counter':'S9 便利店','A gallery':'蜀锦长廊',
 'A machinery':'A 指廊步道机组','C machinery':'C 指廊步道机组','A walkway end':'A 指廊步道末端','arrivals link':'到达连廊',
 'departure road':'送客高架','arrival lane':'接客车道','north taxis':'北侧出租车区','station plaza':'换乘广场','apron':'机坪',
 'Taxi service kiosk':'出租车服务亭'}
stems={'hall':'大厅底声','welcome':'欢迎广播','pier':'指廊人声','gates':'候机提醒','belt':'行李转盘','claim':'行李提取广播',
       'market':'零售区','cafe':'餐饮区','noodle':'小吃店','threshold':'门厅','silkhall':'蜀锦展廊','tread':'步道机组',
       'moving':'步道运行','move':'步道提示','overpass1':'T1 高架车流','overpass2':'T2 高架车流','curb':'路侧车流',
       'promenade':'广场','apron':'机坪','jetway':'廊桥'}
def voice(tag):
    prefix,k,n=fullmatch(r'(T[12] )?(.+) (\d+)',tag).groups()
    s=groups.get(k,k)
    s=sub(r'gate (\d+)',r'\1 登机口',s)
    s=sub(r'door (\d+)',r'\1 号门',s)
    return (prefix or '')+s+' · '+n

# Each row is a caption for a local render, with a relevant sound mix if available.
sets=[
 ('全景',None,[('Visit19-Overview','航站区与西侧跑滑系统'),('NightVisit19-T2','暮色中的 T2'),('Visit19-Plaza2','T2 换乘广场'),('Visit19-Forepark','T1 站前区')]),
 ('机坪','CTU-109-audio',[('Visit19-Apron109','T1 · 109 号机位'),('NightVisit19-RampB','B 指廊机坪灯光'),('NightDock17-See109','109 号机位停靠引导'),('NightRT19-PCUWide','廊桥下方的桥载设备'),('RT19-PCU','收纳状态的送风软管'),('RT19-PCUElectric','桥载电源卷盘'),('Link19-Media143','143 号通道外侧'),('NightLink19-Media129','129 号通道 · 成都夜景与熊猫'),('RT19-Walk129','129 号通道内侧')]),
 ('出发','CTU-audio-preview',[('Visit19-Wave','T1 出发大厅'),('RT12-B112Coffee','112 登机口旁的咖啡店'),('RT12-By118','118 登机口商业区'),('RT18-DFEntire','A 指廊出境免税区'),('RT18-DFStore','免税店的货架与展示灯箱'),('RT18-DFWine','头等舱休息室入口'),('RT19-DFDining','休息室用餐区'),('Lounge19-DFTable','茶座与餐具'),('RT19-DFMeal','川味热餐台'),('Visit19-Checkin','T2 值机大厅')]),
 ('T1 到达','T1-Arrivals-mix',[('RT16-SilkHall','国际到达 · 蜀锦文化长廊'),('RT16-SilkGown','蜀锦服饰展柜'),('RT16-IntCases','2 号行李转盘'),('RT16-Meet1','01 到达口接机区'),('RT16-Feng','冯四孃跷脚牛肉'),('RT16-MilkTea','茶百道'),('NightRT16-Cab6','06 号门')]),
 ('T2 到达','CTU-T2-shops',[('RT15-BeltL','20 号转盘长回程'),('RT15-AtA','A 出口与餐饮区'),('RT15-Noodles','王记肥肠粉'),('RT15-Mart','便利店货架'),('RT15-Travel04','地面出行柜台'),('NightRT15-ExitA','A 出口与导向标识'),('RT14-TaxiWelcome','前往出租车上客区')]),
 ('高架','ZUUU-Departure-Lanes',[('RT19-Curb1D','送客层与车道'),('Cab19-Green','双流出租车'),('NightRT19-Moving','T1 高架夜景'),('NightDrive19-High2','T2 高架夜景')]),
 ('场区','CTU-outdoor',[('NightVisit19-Crown','南侧塔台'),('NightRT18-SCAL','川航大厦外立面'),('RT12-HotelAerial','机场酒店'),('Visit19-Sichuan','北侧维修机库'),('Visit19-WestRamp','西区维修区'),('Visit19-EastDoor','东侧机库'),('Visit19-Cargo','货站前场'),('Visit19-Freighter','快件中心与货机坪'),('Visit19-SatApron','卫星厅外侧'),('Visit19-SatEntry','卫星厅换乘通道')])
]
shop_photo={'冯四孃跷脚牛肉':'RT16-Feng','茶百道':'RT16-MilkTea','王记肥肠粉':'RT15-Noodles','出境免税店':'RT18-DFStore','头等舱休息室':'RT18-DFWine'}
def shop_image(q):
    x,y,z=q['front']
    if abs(y-1418)<6 and abs(x+138)<5 and q['sign']=='STARBUCKS COFFEE':return 'RT12-B112Coffee.png'
    if y<330 and q['sign']=='便利店':return 'RT15-Mart.png'
    if 435<y<445 and q['sign']=='空港神鸟出行服务中心':return 'RT15-Travel04.png'
    return shop_photo[q['sign']]+'.png' if q['sign'] in shop_photo else ''
def gallery():
    return [[k,m,[[f+'.png',title]for f,title in items if Path('views',f+'.png').is_file()]]for k,m,items in sets]
