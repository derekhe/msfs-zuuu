"""Trace the SDK's compiled visibility strings back to native VDGS objects."""
from pathlib import Path
from configparser import ConfigParser
import re,operator as op,hashlib,math,json
import xml.etree.ElementTree as ET

OPS={'==':op.eq,'!=':op.ne,'>':op.gt,'>=':op.ge,'/':op.truediv,'%':op.mod,'<<':op.lshift,
     '&':op.and_,'and':lambda a,b:bool(a and b),'or':lambda a,b:bool(a or b)}
def rpn(program,signal):
 stack=[]
 for x in program:
  if x=='flr':stack[-1]=math.floor(stack[-1])
  elif x in OPS:
   b=stack.pop();stack[-1]=OPS[x](stack[-1],b)
  elif x.lstrip('-').isnumeric():stack.append(int(x))
  else:stack.append(signal[x])
 assert len(stack)==1
 return bool(stack[0])
def decode(folder,stem):
 # Numeric string-table tags used by PackageTool are invalid for a standard XML parser.
 raw=(folder/(stem+'.behavior.xml')).read_text(encoding='utf8')
 doc=ET.fromstring(re.sub(r'<(/?)([0-9]+)>',r'<\1key\2>',raw))
 names=[x.get('Node') for x in doc.findall('./Components/Component')]
 strings={x.tag[3:]:x.text for x in doc.find('Strings')}
 codes={}
 for k in doc.find('VisibilityCodes'):
  item=names[int(k.get('OwnerID'))]
  prog=strings[k.find('Parameter/Code').get('StringID')]
  codes[item]=re.sub(r'\(L:CTU_ZUUU_(\w+), Number\)',r'\1',prog).split()
 assert len(names)==len(codes)==46
 return codes
def expected(state):
 mode=state['STATUS']
 nodes={'STATE'+str(mode)} if mode else set()
 if mode in [1,2]:
  nodes.update(['DECIMAL',{-1:'RIGHT',0:'CENTRE',1:'LEFT'}[state['OFFSET']]])
  nodes.update('BAR%02d'%j for j in range(state['BARS']))
  digits=['ABCDEF','BC','ABDEG','ABCDG','BCFG','ACDFG','ACDEFG','ABC','ABCDEFG','ABCDFG']
  for j,d in enumerate('%03d'%state['DECIMETRES']):
   nodes.update('D%d_%s'%(j,c) for c in digits[int(d)])
 elif mode==4:nodes.add('OKLINE')
 elif mode:nodes.add('STOPX')
 return nodes
def verify(source,out):
 def load(key):return json.loads(Path('data/'+key+'.json').read_bytes())
 plan=load('guide-plan');ref=load('guide-mesh')
 replay=load('guidance-replay')
 nodes=set(x.upper() for x in load('guide-conditions'))
 a=ET.parse(source/'Airports/airport.xml').getroot().find('Airport')
 d=out/'scenery/ctu_zuuu'
 raw=(d/'airport.bgl').read_bytes()
 wm=a.find('WasmModule').get('name')
 assert raw.count(wm.encode()+b'\0')==1
 module=(out/wm.replace('\\','/')).read_bytes()
 assert hashlib.sha256(module).hexdigest()==replay['binary_sha256'] and module.startswith(b'\0asm')
 assert b'__stack_chk_fail' not in module, 'Unsupported MSFS runtime import'
 assert set(replay['imports'])=={'env.fsVarsGetUnitId','env.fsVarsGetAVarId',
  'env.fsVarsRegisterLVar','env.fsVarsAVarGet','env.fsVarsLVarSet','wasi_snapshot_preview1.commit_pages'}
 assert replay['states']==list(range(7)) and replay['stands']==len(plan)==70
 deck=out/'SimObjects/Landmarks/CTU_ZUUU_Docking'
 cfg=ConfigParser();cfg.read(deck/'sim.cfg')
 variants={cfg[s]['model']:cfg[s]['title']for s in cfg if s.startswith('fltsim.')}
 signs={b.get('parkingNumber'):b for b in a.findall('VDGS')}
 assert set(variants)==set(plan)==set(signs)=={b.get('parkingNumber')for b in a.findall('Jetway')}
 origin={p.get('number'):p for p in a.findall('TaxiwayParking')if p.get('name')=='GATE'}
 obs=0;tot=0
 for key,t in plan.items():
  n=int(key);stem=variants[key];folder=deck/('model.'+key)
  obj=signs[key].find('SceneryObject')
  assert obj.find('SimObject').get('containerTitle')==stem=='CTU_ZUUU_Guide_'+key
  assert raw.count(stem.encode()+b'\0')==1
  assert abs((float(obj.get('heading'))-float(origin[key].get('heading')))%360-180)<1e-4
  assert t['clearance']>0
  f=ET.parse(folder/(stem+'.xml')).getroot()
  assert f.find('Behaviors').get('Compiled')=='True'
  levels=f.findall('LODS/LOD')
  assert len(levels)==3
  for j,v in enumerate(levels):
   g=json.loads((folder/v.get('ModelFile')).read_bytes())
   for b in g['buffers']:assert (folder/b['uri']).stat().st_size==b['byteLength']
   tags={x['name'].upper() for x in g['nodes']}
   assert 'HOUSING' in tags
   assert tags & nodes==(nodes if j==0 else set())
   faces=sum(p['extras']['ASOBO_primitive']['PrimitiveCount']for m in g['meshes'] for p in m['primitives'])
   assert faces==ref[key][j][1]
   if not j:tot+=faces
  code=decode(folder,stem)
  assert set(code)==nodes
  samples=[dict(STATUS=x,GATE=n,DECIMETRES=13,BARS=9,OFFSET=0)for x in range(7)]
  samples+=[dict(STATUS=1+i%2,GATE=n,DECIMETRES=(i*173)%921,BARS=i%14,OFFSET=i%3-1)for i in range(22)]
  samples+=[dict(STATUS=2,GATE=n+1,DECIMETRES=8,BARS=13,OFFSET=-1)]
  if n==109:
   samples+=json.loads(Path('work/guidance/approach109.json').read_bytes())
   samples+=[dict(STATUS=1,GATE=n,DECIMETRES=i,BARS=2,OFFSET=0) for i in range(921)]
  for s in samples:
   lit={k for k,c in code.items()if rpn(c,s)}
   wanted=expected(s) if s['GATE']==n else set()
   assert lit==wanted,(n,s,lit^wanted)
   obs+=1
 return dict(stands=len(plan),lods=3,led_rules=len(plan)*len(nodes),readout_tests=obs,triangles=tot,wasm=replay,reference='MSFS parking point',runtime_verified=False)
if __name__=='__main__':
 print(verify(Path('MSFS/PackageSources'),Path('MSFS/Packages/ctu-scenery-zuuu-shuangliu')))
