"""Local, positional audio. Standard non-player soundai.xml with Wave Data slots.
No edits to AI aircraft, global audio, sound banks, or simulator settings.
"""
from pathlib import Path
import math,json,uuid,shutil,xml.etree.ElementTree as ET
from collections import Counter
from core import geo,box,asset,layer,V,np
import wave
# The camera state test excludes cockpit (enum 2). FullScaleDistance is the start
# of the attenuation curve, not an absolute cutoff and not a test for occlusion.
ZONE={
 'Hall':(('hall',4.4),('welcome',4.74)),
 'Pier':(('pier',3.86),('gates',3.54)),
 'Claim':(('belt',2.71),('claim',3.21)),
 'Bistro':(('cafe',2.38),),
 'Textiles':(('silkhall',2.731),),
 'Walk':(('tread',1.775),),
 'Travelator':(('moving',1.31),('move',1.73)),
 'Entry':(('threshold',1.793),),
 'Local':(('noodle',2.267),),
 'Retail':(('market',1.681),),
 'Curb':(('curb',4.86),),
 'Overpass1':(('overpass1',2.843),),
 'Overpass2':(('overpass2',3.194),),
 'Garden':(('promenade',4.94),),
 'Service':(('apron',4.83),)
}
def title(zone):return 'CTU_ZUUU_Amb_'+zone
def root(zone):return 'SimObjects/Landmarks/'+title(zone)+'/'
def groups():
 for k in ZONE:
  loc=root(k)
  yield (title(k),'SimObject','PackageSources/'+loc,loc)
def points():
 # Model frame, metres AGL. Place the source, not an artificial ground object.
 P=[]
 def add(k,tag,*locs):
  for i,xyz in enumerate(locs):P.append((k,tag+' '+str(i+1),xyz))
 add('Hall','T1 departures',(113.42,1298.23,9.517),(110.231,1415,9.267),(114.11,1537,9.515))
 add('Hall','T2 departures',(221.363,215.162,11.731),(214.662,378.43,11.832),(219.564,540.349,11.623))
 add('Pier','T1 A',(-38.145,1724.956,9.219))
 add('Pier','T1 B',(-86.51,1414.511,9.756))
 add('Pier','T1 C',(-65.12,1120,9.523))
 add('Pier','T2 D/E/F',(39.4,755.784,11.531),(40.221,378.233,11.864),(50.794,.45,11.838))
 add('Pier','T2 G',(254.641,1.517,11.567))
 add('Claim','T1 arrivals',(88.817,1278.123,1.653),(89.132,1315.214,1.511),(88.673,1384.978,1.652),(88.553,1449.071,1.53),(88.614,1518.71,1.652),(89.127,1551.016,1.51))
 add('Claim','T2 arrivals',(191.017,241.312,1.276),(193.17,272.262,1.34),(189.783,336.29,1.314),(192.918,415.715,1.731),(195.524,450.818,1.394),(190.681,528.917,1.313))
 add('Retail','T1 gate 102',(-10.045,1735.522,7.891))
 add('Retail','T1 A fragrance',(-95.315,1734.197,7.79))
 add('Bistro','T1 gate 106',(-99.425,1714.571,7.682))
 add('Bistro','T1 gate 112',(-138.239,1417.64,7.836))
 add('Bistro','T1 gate 118',(10.591,1112.674,7.662))
 add('Bistro','T1 gate 121',(-142.971,1122.219,7.832))
 add('Bistro','T1 gate 117',(20.934,1403.372,7.825))
 add('Bistro','T1 door 3',(120.611,1278.749,7.716))
 add('Local','T1 door 06 kitchen',(111.409,1318.608,1.692))
 add('Bistro','T1 south restaurant',(123.674,1263.518,1.568))
 add('Retail','T1 convenience',(108.791,1401.482,1.357))
 add('Entry','T1 arrival vestibule',(131.231,1300.46,1.256),(131.193,1414.999,1.252),(131.224,1536.48,1.266))
 add('Bistro','T2 food gallery',(171.089,461.262,16.215))
 add('Bistro','T2 gate 154',(133.449,247.717,9.797))
 add('Bistro','T2 arrivals restaurant 04',(219.693,533.388,1.561))
 add('Bistro','T2 express station',(233.974,372.188,1.446))
 add('Local','T2 S2 kitchen',(219.043,378.417,1.592))
 add('Retail','T2 S9 counter',(220.29,326.365,1.372))
 add('Entry','T2 arrival vestibule',(245.917,266.49,1.22),(245.921,362.49,1.223),(245.917,393.503,1.217),(245.82,489.411,1.22))
 add('Bistro','T2 gate 170',(158.11,-9.621,9.992))
 add('Textiles','T1 A gallery',(60.237,1721.843,1.662),(60.031,1680.241,1.293),(60.132,1620.141,1.434),(60.329,1596.781,1.61))
 add('Walk','T1 A machinery',(57.302,1702.671,.489),(57.22,1642.306,.623))
 add('Walk','T1 C machinery',(56.687,1141.129,.527),(61.41,1196.421,.531))
 add('Travelator','T1 A walkway end',(57.241,1650.474,1.066),(57.142,1592.677,1.143))
 add('Travelator','T1 arrivals link',(58.968,1190.311,1.101),(59.118,1245.538,1.097))
 # The public side has wheel / door Foley, no apron PA or flight effects.
 add('Overpass1','T1 departure road',(145.81,1299.42,7.098),(145.76,1414.81,7.11),(145.978,1534.91,7.19))
 add('Overpass2','T2 departure road',(271.65,209.84,9.189),(271.516,378.89,9.201),(271.482,548.71,9.153))
 add('Curb','T1 arrival lane',(139.45,1253.421,1.16),(154.369,1400.247,1.614),(153.529,1528.743,1.37))
 add('Curb','T2 arrival lane',(292.194,190.254,1.711),(255.119,319.653,1.316),(255.511,434.733,1.638),(288.994,378.159,1.23),(294.119,556.035,1.528))
 add('Curb','T2 north taxis',(403.017,812.351,1.731),(327.31,847.65,1.324))
 add('Bistro','Taxi service kiosk',(431.177,792.644,2.337))
 add('Garden','T1 station plaza',(187.249,1420.152,1.423),(228.175,1411.41,1.146))
 add('Garden','T2 station plaza',(371.552,329.398,1.448),(400.471,439.71,1.539),(443.451,381.363,1.148))
 # Non-radio apron sound at the service side of each pier; leave the runways quiet.
 add('Service','T1 apron',(-61.36,1696.8,1.531),(-55.29,1447.207,1.479),(-65.19,1091.751,1.653))
 add('Service','T2 apron',(43.384,728.082,1.456),(82.448,406.638,1.327),(73.278,-30.787,1.405),(306.357,-26.98,1.644))
 return P
def xml(p,node):
 p.parent.mkdir(parents=True,exist_ok=True);ET.indent(node);ET.ElementTree(node).write(p,encoding='utf-8',xml_declaration=True)
def make(src,lonlat):
 from meshio_ctu import export
 scene=ET.Element('FSData',version='9.0')
 receipt=[]
 for k,sounds in ZONE.items():
  stem=title(k);path=src/root(k);model=path/'model';model.mkdir(parents=True,exist_ok=True)
  (path/'sim.cfg').write_text('[fltsim.0]\ntitle='+stem+'\nmodel=\ntexture=\nsoundai=\n\n[General]\ncategory=StaticObject\nDistanceToNotAnimate=105\n\n[Surface]\nIgnoreObjectsCollision=1\n',encoding='ascii')
  (model/'model.cfg').write_text('[models]\nnormal='+stem+'.xml\n',encoding='ascii')
  guid='{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-audio/'+stem)).upper()+'}'
  m=ET.Element('ModelInfo',guid=guid,version='1.1')
  ET.SubElement(ET.SubElement(m,'LODS'),'LOD',MinSize='0',ModelFile=stem+'_LOD0.gltf')
  xml(model/(stem+'.xml'),m)
  # A dedicated invisible non-colliding source. No ground, collision or road tag.
  asset(stem,0);layer('Spatial sound anchor',0)
  box('trim',(0,0,0),3.81,.415,1.58,l=0)
  groups=[(a,np.array(d,dtype='f').reshape(-1,n,5)) for (g,p,a,l,n),d in V.items() if g==stem]
  file=stem+'_LOD0'
  export(file,model,groups,(0,0),0)
  fn=model/(file+'.gltf');gl=json.loads(fn.read_bytes())
  gl['materials'][0]['extensions']={'ASOBO_material_invisible':{'enabled':True}}
  gl['extensionsUsed']=['ASOBO_material_invisible']
  fn.write_text(json.dumps(gl,separators=(',',':')))
  snd=ET.Element('SoundInfo',Version='0.1')
  sv=ET.SubElement(snd,'SimVarSounds')
  folder=path/'soundai'
  folder.mkdir(exist_ok=True)
  for i,(sample,radius) in enumerate(sounds):
   with wave.open('assets/ambience/'+sample+'.wav','rb') as f:
    assert (f.getsampwidth(),f.getnchannels(),f.getframerate())==(2,1,24000)
   name='ctu_'+sample
   shutil.copyfile(Path('assets/ambience')/(sample+'.wav'),folder/(name+'.wav'))
   a=ET.SubElement(sv,'Sound',WwiseEvent=f'custom_sound_{i+1:02}',WwiseData='False',FileName=name,ViewPoint='Outside',Continuous='True',SimVar='CAMERA STATE',Units='Enum',FullScaleDistance=str(radius),FadeOutType='2',FadeOutTime='0.86')
   ET.SubElement(a,'Range',LowerBound='2.5',UpperBound='28.5')
  xml(folder/'soundai.xml',snd)
 for k,label,(x,y,h) in points():
  lon,lat=lonlat(x,y)
  s=ET.SubElement(scene,'SceneryObject',lat=f'{lat:.11f}',lon=f'{lon:.11f}',alt=f'{h:.3f}',pitch='0',bank='0',heading=f"{geo['angle']-180:.7f}",imageComplexity='VERY_SPARSE',altitudeIsAgl='TRUE',snapToGround='FALSE',snapToNormal='FALSE')
  ET.SubElement(s,'SimObject',containerTitle=title(k),scale='1.000000')
  receipt.append(dict(label=label,group=k,local_m=[x,y,h],lon=lon,lat=lat,stems_m=dict(ZONE[k])))
 xml(src/'scene'/'soundpoints.xml',scene)
 Path('data/soundpoints.json').write_text(json.dumps(receipt,indent=1))
 print('Sound: zones',len(ZONE),'sources',len(receipt),'stems',sum(map(len,ZONE.values())))
if __name__=='__main__':
 from facility import coords
 def ll(x,y):
  d=coords((x,y));return float(d['lon']),float(d['lat'])
 make(Path('MSFS/PackageSources'),ll)


def validate(src,out):
 # Check the compiled object records, their SoundAI configs and the audio bytes staged by the SDK.
 import struct,hashlib,configparser
 raw=(out/'scenery/ctu_zuuu/soundpoints.bgl').read_bytes()
 assert struct.unpack_from('<II',raw)==(0x19920201,56)
 assert struct.unpack_from('<I',raw,20)[0]==1
 kind,code,count,idx,n=struct.unpack_from('<5I',raw,56)
 assert kind==0x25 and n==16*count
 refs=list(struct.iter_unpack('<4I',raw[idx:idx+n]))
 assert sum(q[1]for q in refs)==len(points()) and all(a+b<=len(raw)for _,_,a,b in refs)
 xmlpts=ET.parse(src/'scene/soundpoints.xml').getroot().findall('SceneryObject')
 pos=json.loads(Path('data/soundpoints.json').read_bytes())
 assert len(xmlpts)==len(points())==len(pos)
 for e,(k,label,(x,y,h)),p in zip(xmlpts,points(),pos):
  assert e.find('SimObject').get('containerTitle')==title(k)
  assert p['label']==label and p['local_m']==[x,y,h]
  assert e.get('altitudeIsAgl')=='TRUE' and e.get('snapToGround')=='FALSE' and math.isclose(float(e.get('alt')),h)
  assert abs(float(e.get('lat'))-p['lat'])<1e-8 and abs(float(e.get('lon'))-p['lon'])<1e-8
 num=Counter(p[0] for p in points());wavs={}
 for k,items in ZONE.items():
  path=out/root(k);cfg=configparser.ConfigParser();cfg.read(path/'sim.cfg')
  stem=title(k);assert cfg['fltsim.0']['title']==stem and cfg['General']['category']=='StaticObject'
  assert raw.count(stem.encode())==num[k]
  mdl=ET.parse(path/'model'/(stem+'.xml')).getroot().find('LODS/LOD')
  fp=path/'model'/mdl.attrib['ModelFile']
  doc=json.loads(fp.read_bytes())
  # PackageTool writes marker extensions as an empty object in optimized glTF.
  invis=doc['materials'][0]['extensions']['ASOBO_material_invisible']
  assert invis in ({},{'enabled':True}),invis
  assert json.loads((src/root(k)/'model'/fp.name).read_bytes())['materials'][0]['extensions']['ASOBO_material_invisible']['enabled']
  assert 'ASOBO_tags' not in doc['materials'][0]['extensions']
  path=path/'soundai'
  lst=ET.parse(path/'soundai.xml').getroot().findall('SimVarSounds/Sound')
  assert len(lst)==len(items)
  for i,(a,(sample,radius)) in enumerate(zip(lst,items)):
   assert a.get('WwiseEvent')==f'custom_sound_{i+1:02}' and a.get('WwiseData').lower()=='false'
   assert a.get('ViewPoint')=='Outside' and a.get('Continuous').lower()=='true' and a.get('SimVar')=='CAMERA STATE'
   cond=a.find('Range');assert 2<float(cond.get('LowerBound'))<3 and float(cond.get('UpperBound'))>=25
   assert float(a.get('FullScaleDistance'))==radius
   snd=path/(a.get('FileName')+'.wav')
   assert snd.read_bytes()==(Path('assets/ambience')/(sample+'.wav')).read_bytes()
   with wave.open(str(snd),'rb') as f:
    assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,24000)
    v=np.frombuffer(f.readframes(f.getnframes()),'<i2').astype('f')/32768
    assert not np.isnan(v).any() and np.max(abs(v))<.998 and np.max(abs(v))>.022
    # Seam is a consecutive sample after the crossfade.
    assert abs(float(v[-1]-v[0]))<.029
    wavs[sample]=round(len(v)/24000,3)
 from jetway import TITLE
 jet=out/'SimObjects/Landmarks'/TITLE/'soundai';js=ET.parse(jet/'soundai.xml').getroot().find('SimVarSounds/Sound')
 assert js.get('NodeName')=='WheelSuspension' and js.get('SimVar')=='JETWAY MOVING' and js.get('Units')=='Bool'
 assert float(js.find('Range').get('LowerBound'))>0 and float(js.find('Range').get('UpperBound'))>=1
 w=jet/(js.get('FileName')+'.wav')
 assert w.read_bytes()==Path('assets/ambience/jetway.wav').read_bytes()
 with wave.open(str(w),'rb') as f:
  assert (f.getnchannels(),f.getsampwidth(),f.getframerate())==(1,2,24000)
  wavs['jetway']=round(f.getnframes()/24000,3)
 return dict(emitters=len(points()),dynamic_jetways=len(json.loads(Path('data/airfield.json').read_bytes())['bridges']),zone_counts=dict(num),stems_s=wavs,pcm_mono_hz=24000,engine_playback='needs an in-sim check')


def moving_jetway(folder):
 path=folder/'soundai';path.mkdir(exist_ok=True)
 shutil.copyfile(Path('assets/ambience/jetway.wav'),path/'ctu_jetway.wav')
 sound=ET.Element('SoundInfo',Version='0.1')
 sv=ET.SubElement(sound,'SimVarSounds')
 a=ET.SubElement(sv,'Sound',WwiseEvent='custom_sound_01',WwiseData='False',FileName='ctu_jetway',
   NodeName='WheelSuspension',ViewPoint='Outside',Continuous='True',SimVar='JETWAY MOVING',Units='Bool',
   FullScaleDistance='5.6',FadeOutType='2',FadeOutTime='0.46')
 ET.SubElement(a,'Range',LowerBound='0.5',UpperBound='1.5')
 xml(path/'soundai.xml',sound)

