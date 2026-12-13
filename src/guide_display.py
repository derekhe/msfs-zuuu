"""Native TS-style LED cabinets for contact stands. Model in local Blender metres.
Front is -Y, right is +X. The MSFS heading compensates for glTF +Z.
"""
from core import *
from pathlib import Path
import xml.etree.ElementTree as ET
import uuid,shutil
from meshio_ctu import export
from guide_plan import current
from collections import defaultdict
ROOT='SimObjects/Landmarks/CTU_ZUUU_Docking/'
WASM='ctu_airport.wasm'
NAME='CTU_ZUUU_Guide_'
def title(n):return NAME+str(n)
def group():
 return ('ctu-zuuu-guidance','SimObject','PackageSources/'+ROOT,ROOT)
def xml(path,element):
 ET.indent(element);ET.ElementTree(element).write(path,encoding='utf-8',xml_declaration=True)
def colors(fn):
 for k,c,e in [('gLime','7efe65',3.212),('gAmber','ffb418',2.632),('gStop','ff2718',3.206),('gWhite','fff6d7',1.519),('gNumber','ffca26',.471),('gBlack','0c1015',0),('gArmor','343938',0),('gRim','52565b',0),('gBacking','191e1c',0)]:
  fn(k,c,.31 if e else .493,.042 if e else .217,e)
def setup():
 def register(k,c,r,s,e):M[k]=dict(color=c,rough=r,metal=s,emit=e)
 colors(register)
# A seven-segment readout cut in planes. All LED areas are independent of day/night light sources.
patterns=['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
def segs(x,z,h,m,y):
 w=h*.549;t=h*.127
 for i,(u,v)in enumerate([(0,.5),(.5,.25),(.5,-.25),(0,-.5),(-.5,-.25),(-.5,.25),(0,0)]):
  a=x+u*w;b=z+v*h
  yield 'abcdefg'[i],(m,(a,y,b),w-.011 if not u else t,t if not u else .5*h-.021,(1,0,0),Z)
glyphs={
 'S':'1111100011100011111','L':'100100100100111','O':'111101101101111','W':'1000110001101011010101010',
 'T':'1111100100001000010000100','P':'111101111100100','K':'101101110101101','V':'101101101101010',
 'E':'111100111100111','R':'111101110101101','I':'111010010010111',
 'N':'1000111001101011001110001','A':'010101111101101','G':'111100101101111','M':'1000111011101011000110001',
 'D':'110101101101110','H':'101101111101101','X':'101101010101101','F':'111100111100100'}
glyphs['S']='111100111001111'
def led(txt,x,z,c,size,depth=-.311):
 widths=[len(glyphs[k])//5 for k in txt]
 pitch=size/5
 a=x-(sum(widths)+len(txt)-1)*pitch*.5
 for k,n in zip(txt,widths):
  gl=glyphs[k]
  for j,v in enumerate(gl):
   if v=='1':plate(c,(a+(j%n+.5)*pitch,depth,z+(2-j//n)*pitch),pitch*.795,pitch*.797,(1,0,0),Z)
  a+=pitch*(n+1)
def model(t):
 n=t['id'];h=t['board_z'];group=title(n)
 asset(group,2)
 layer('Housing',0)
 # Main post and rounded mount, drainage, recess, bracket and equipment access.
 box('stone',(0,0,.183),1.349,.921,.317,l=1)
 box('steel',(0,0,.372),.864,.68,.114)
 box('gRim',(0,.062,h*.47),.407,.362,h*.914,l=2)
 for s in (-1,1):
  for k in (-1,1):cyl('chrome',.331*s,.249*k,.431,.057,.042,6)
  box('yellow',(.529*s,.041,.435),.114,.73,.551)
  for j in range(2):box('gArmor',(.535*s,.039,.23+j*.286),.123,.744,.116)
  box('alum',(.178*s,-.128,h*.37),.027,.033,h*.525)
 box('steel',(0,-.167,1.37),.283,.079,1.394)
 box('gArmor',(0,-.215,1.37),.239,.032,1.302)
 for j in range(7):box('rubber',(0,-.238,1.837+j*.026),.184,.024,.014)
 for s in (-1,1):
  beam('steel',(0,.178,h-1.844),(s*.754,.176,h-1.083),.103,.112)
  box('brushed',(s*.468,.159,h+.222),.116,.107,3.67)
 box('gArmor',(0,0,h),2.236,.489,2.586,l=2)
 box('gBlack',(0,-.249,h),2.119,.077,2.446,l=1)
 box('gBacking',(0,-.286,h),2.037,.017,2.353)
 for s in [-1,1]:
  box('gRim',(s*1.064,-.279,h),.044,.087,2.499)
  box('gArmor',(s*1.121,.009,h),.057,.487,2.511)
  for j in range(13):box('trim',(s*1.151,.09,h-.923+j*.079),.022,.206,.021)
  for j in range(5):cyl('steel',s*.644,.258,h-.509+j*.193,.036,.079,8)
 for z in [-1.224,1.223]:box('gRim',(0,-.271,h+z),2.182,.126,.041)
 box('gArmor',(0,-.251,h+1.318),2.337,.968,.084,l=1)
 box('gBlack',(0,-.726,h+1.241),2.336,.059,.149)
 box('rubber',(0,.298,h+.24),1.873,.155,1.833)
 for k in range(17):box('gArmor',(0,.386,h+.32+.045*k),1.349,.084,.023)
 for j in range(5):box('chrome',(0,.385,h-.536+j*.026),1.577,.045,.015)
 # Stand identifier visible without the WASM or without an active aircraft.
 box('gBlack',(0,.021,h+1.966),2.031,.291,1.059,l=1)
 box('gNumber',(0,-.142,h+1.966),1.954,.051,.999,l=1)
 for j,num in enumerate(str(n)):
  for k,p in segs(.526*(j-1),h+1.965,.709,'gBlack',-.174):
   if k in patterns[int(num)]:plate(*p,l=1)
 for s in (-1,1):
  box('gBlack',(1.06*s,.124,h+1.944),.061,.107,.847)
  for j in range(10):box('gRim',(.879*s,-.298,h-1.007+j*.068),.168,.006,.023)
 box('rubber',(0,-.271,h-1.379),.878,.169,.177)
 for j in [-1,0,1]:tube('blackglass',(j*.144,-.338,h-1.388),(j*.144,-.387,h-1.388),.047,10)
 for v in [-.128,.521]:box('gBlack',(0,-.296,h+v),1.96,.017,.017)
 for s in [-1,1]:
  box('gRim',(s*.108,-.297,h-.678),.014,.014,.787)
  box('gRim',(s*.108,-.297,h-.252),.202,.014,.042)
 # The conditions are rendered to RPN for MSFS and reused by our Blender replay.
 cond={}
 def light(id,op,*value):
  cond[id]=[op,*value];layer(id,0)
 for j,(word,c) in enumerate([('IN','gLime'),('SLOW','gAmber'),('STOP','gStop'),('OK','gLime'),('OVER','gStop'),('ALIGN','gStop')]):
  light('State'+str(j+1),'mode',j+1)
  led(word,0,h+.838,c,.464 if len(word)<5 else .383)
 for j in range(3):
  for letter,p in segs([-.639,-.268,.256][j],h+.183,.437,'gAmber',-.316):
   light('D%d_'%j+letter,'digit',j,letter)
   plate(*p)
 light('Decimal','range')
 plate('gAmber',(-.017,-.316,h+.004),.077,.077,(1,0,0),Z)
 led('M',.667,h+.156,'gAmber',.271)
 for j in range(13):
  light('Bar%02d'%j,'bar',j+1)
  for s in [-1,1]:
   plate('gAmber',(.826*s,-.316,h-1.037+j*.062),.224,.047,(1,0,0),Z)
 light('Centre','centre')
 plate('gLime',(0,-.317,h-.648),.091,.759,(1,0,0),Z)
 for s in [-1,1]:
  light('Left' if s<0 else 'Right','arrow',-s)
  # right-of-line means steer towards the left as seen from aircraft.
  for j in range(2):
   x=s*(.581-j*.184)
   for k in [-1,1]:
    quad('gAmber',(x,-.319,h-.671),(x-s*.139,-.319,h-.671+k*.199),(x-s*.257,-.319,h-.671+k*.199),(x-s*.113,-.319,h-.671))
 light('StopX','stop')
 for s in [-1,1]:
  quad('gStop',(-.373,-.323,h-.664-.312*s),(-.24,-.323,h-.664-.312*s),(.373,-.323,h-.664+.312*s),(.241,-.323,h-.664+.312*s))
 light('OKLine','ok')
 plate('gLime',(0,-.311,h-.652),1.071,.156,(1,0,0),Z)
 parts=defaultdict(list)
 for (g,pt,mat,lod,sides),a in list(V.items()):
  if g==group:
   parts[pt].append((lod,mat,np.frombuffer(a,dtype='f').reshape(-1,sides,5)))
   del V[g,pt,mat,lod,sides]
 return parts,cond
def rule(n,q):
 gate='(L:CTU_ZUUU_GATE, Number) '+str(n)+' =='
 mode='(L:CTU_ZUUU_STATUS, Number)'
 align='(L:CTU_ZUUU_OFFSET, Number)'
 moving=mode+' 1 == '+mode+' 2 == or'
 if q[0]=='mode':op=mode+' '+str(q[1])+' =='
 if q[0]=='digit':
  _,i,letter=q
  val='(L:CTU_ZUUU_DECIMETRES, Number) '+str([100,10,1][i])+' / flr 10 %'
  # RPN bit mask: one bit per decimal value; no repeated gauge lookups.
  mask=sum(1<<num for num,v in enumerate(patterns) if letter in v)
  op=moving+' 1 '+val+' << '+str(mask)+' & 0 != and'
 if q[0]=='range':op=moving
 if q[0]=='bar':op=moving+' (L:CTU_ZUUU_BARS, Number) '+str(q[1])+' >= and'
 if q[0]=='centre':op=moving+' '+align+' 0 == and'
 if q[0]=='arrow':op=moving+' '+align+' '+str(q[1])+' == and'
 if q[0]=='stop':op=mode+' 3 == '+mode+' 4 > or'
 if q[0]=='ok':op=mode+' 4 =='
 return gate+' '+op+' and'
def draw_cabinet(path,t):
 n=t['id'];stem=title(n)
 parts,conditions=model(t)
 path.mkdir(parents=True,exist_ok=True)
 (path/'model.cfg').write_text('[models]\nnormal='+stem+'.xml\n',encoding='ascii')
 cfg=ET.Element('ModelInfo',version='1.1',guid='{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/'+stem)).upper()+'}')
 lods=ET.SubElement(cfg,'LODS');stats=[]
 for ix,sz in enumerate([2.3,.9,0]):
  k=stem+'_LOD'+str(ix)
  ET.SubElement(lods,'LOD',MinSize=str(sz),ModelFile=k+'.gltf')
  def rig(gl,acc,draw):
   gl['nodes']=[dict(name=stem,children=[])];gl['meshes']=[]
   for pt,bag in parts.items():
    group=[(c,d)for level,c,d in bag if level>=ix]
    if not group:continue
    gl['nodes'][0]['children'].append(len(gl['nodes']))
    gl['nodes'].append(dict(name=pt,mesh=len(gl['meshes'])))
    gl['meshes'].append(dict(name=pt,primitives=[]))
    draw(len(gl['meshes'])-1,group)
  stats.append(export(k,path,[],(0,0),3 if ix==2 else ix,build=rig))
 c=ET.SubElement(cfg,'CompileBehaviors',version='2')
 for name,q in conditions.items():
  node=ET.SubElement(c,'Component',ID='CTU_'+name,Node=name)
  p=ET.SubElement(ET.SubElement(node,'Visibility',Once='False'),'Parameter')
  ET.SubElement(p,'Code').text=rule(n,q)
 xml(path/(stem+'.xml'),cfg)
 return conditions,stats
def make(src,plan,statsdir=Path('data')):
 setup()
 folder=src/ROOT;folder.mkdir(parents=True,exist_ok=True)
 conf=[];catalog={}
 for i,(n,t) in enumerate(plan.items()):
  suffix=str(n)
  conf.append('[fltsim.%d]\ntitle=%s\nmodel=%s\ntexture=\n'%(i,title(n),suffix))
  values,stats=draw_cabinet(folder/('model.'+suffix),t)
  catalog[n]=stats
 conf.append('[General]\ncategory=StaticObject\nDistanceToNotAnimate=238\n\n[Surface]\nIgnoreObjectsCollision=1\n')
 (folder/'sim.cfg').write_text('\n'.join(conf),encoding='ascii')
 (statsdir/'guide-plan.json').write_text(json.dumps(plan,indent=1))
 (statsdir/'guide-conditions.json').write_text(json.dumps(values,indent=1))
 (statsdir/'guide-mesh.json').write_text(json.dumps(catalog,indent=1))
 print('Guidance models',len(catalog),'example',next(iter(catalog.values())))
if __name__=='__main__':
 p=current()
 make(Path('work/guide-pilot'),{n:p[n]for n in [109,114]},Path('work/guide-pilot'))
