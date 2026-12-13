"""CTU airside telescoping bridge, MSFS 2024 scenery SimObject.
Metres. Local +X from apron pivot to sill, +Y left, Z up. glTF export is Y-up.
"""
from core import *
import core,uuid,xml.etree.ElementTree as ET
from meshio_ctu import export
TITLE='CTU_ZUUU_Jetway'
FOLDER=Path('MSFS/PackageSources/SimObjects/Landmarks')/TITLE
H=4.06;PIVOT=7.175;SILL=3.2;TYRE=.518
RAMPS=['RampSlide%d'%i for i in range(1,5)]
REST=[2.368,.359,.322,.276]
TRAVEL=[(2.10,7.132),(.015,6.53),(.03,6.382),(.013,5.989)]
WHEEL_X=4.63;WHEEL_FIX=1.98
CHAINS=[('IK_MainHandle','Rotation_Base','Pivot',.42,3),('IK_SecondaryHandle','Rotation_End','Contact',.4,30),('IK_WheelsGroundLock','IK_Wheels_Ctrl_01','IK_Wheels_Ctrl_03',10,90)]
BEHAV={
 'CuffL':('Hood_Left_Deployment',dict(DEGREE_PER_SECOND=20,MIN_ANGLE=0,MAX_ANGLE=45)),
 'CuffR':('Hood_Right_Deployment',dict(DEGREE_PER_SECOND=20,MIN_ANGLE=0,MAX_ANGLE=45)),
 'BendL':('Hood_Left_Bend',dict(PERCENT_PER_SECOND=50)),
 'BendR':('Hood_Right_Bend',dict(PERCENT_PER_SECOND=50)),
 'TopH':('Hood_Top_Horizontal',dict(PERCENT_PER_SECOND=100)),
 'TopV':('Hood_Top_Vertical',dict(PERCENT_PER_SECOND=100)),
 'WheelRoll':('Wheel_Roll',dict(WHEEL_RADIUS=TYRE)),
 'WheelSteer':('Wheel_Orientation',dict(MIN_ANGLE=-90,MAX_ANGLE=90,MIN_TO_MAX=1,SPEED=30,SMOOTH_TIME_FACTOR=.3))}
ANIM={k:'CTU_Bridge_'+k for k in BEHAV}
def qb(a):return [0,0,sin(a/2),cos(a/2)]
def qh(a):return [0,sin(a/2),0,cos(a/2)]
def xyz(x,y,z):return [x,z,-y]
def node_plan():
 # Local node origins match the SDK contract for the three independently solved IK chains.
 zero=(0.,0.,0.)
 nodes={}
 def node(k,p,d=zero,q=None):nodes[k]=(p,xyz(*d),q)
 node('SOL',None);node('Rotation_Base','SOL',(0,0,H))
 for i,(k,t) in enumerate(zip(RAMPS,REST)):node(k,RAMPS[i-1] if i else 'Rotation_Base',(t,0,0))
 node('Pivot',RAMPS[-1],(PIVOT,0,0))
 node('Rotation_End','Pivot');node('Contact','Rotation_End',(SILL,0,0))
 node('IK_Wheels_Ctrl_01',RAMPS[-1],(WHEEL_X,0,0),qb(-pi/2))
 node('IK_Wheels_Ctrl_02','IK_Wheels_Ctrl_01',(H-WHEEL_FIX,0,0))
 node('IK_Wheels_Ctrl_03','IK_Wheels_Ctrl_02',(WHEEL_FIX,0,0))
 node('WheelSuspension','IK_Wheels_Ctrl_03',zero,qb(pi/2))
 node('WheelSteer','WheelSuspension');node('WheelRoll','WheelSteer',(0,0,TYRE))
 node('CuffRoot','Rotation_End')
 for k,s1 in [('L',1),('R',-1)]:
  node('Cuff'+k,'CuffRoot',(3.075,1.213*s1,.069))
  node('Bend'+k,'Cuff'+k,(0,0,1.837))
 node('TopH','CuffRoot',(3.059,0,2.682));node('TopV','TopH')
 node('Gaiter',None)
 return nodes
def B(m,x,y,z,w,d,h,l=0):box(m,(x,y,z),w,d,h,l=l)
def plinth():
 layer('SOL',1)
 # Tongue of the support remains stationary when the deck pitches and rotates.
 cyl('concrete',0,0,-1.14,1.43,1.065,16,l=2)
 cyl('brushed',0,0,.189,H-.72,.784,14,l=3)
 cyl('trim',0,0,H-1.01,.691,1.021,16,1.855,l=2)
 cyl('steel',0,0,H-.52,.29,1.86,20,l=2)
 cyl('silver',0,0,H-.273,.264,2.027,20,l=3)
 cyl('epoxy',0,0,H-.018,.023,1.978,20,l=1)
 cyl('brushed',0,0,H+2.731,.317,2.059,20,l=3)
 cyl('white',0,0,H+3.039,.073,2.114,20,l=2)
 cyl('lamp',0,0,H+2.698,.048,.664,12,l=1)
 for j in range(6):
  cyl('yellow' if j%2 else 'rubber',0,0,.316+j*.168,.17,.806,14,l=0,caps=False)
 for j in range(12):
  a=j*pi/6
  cyl('alum',.909*cos(a),.909*sin(a),.274,.116,.049,6,l=0)
 B('white',0,0,H+3.251,1.17,1.663,.359,1)
 B('frame',0,0,H+3.452,1.047,1.508,.049)
 for j in range(8):B('silver',0,-.65+.18*j,H+3.506,1.05,.12,.071)
 for side in (-1,1):
  B('brushed',.936,1.703*side,H+1.353,.224,.216,2.769,1)
  B('yellow',.968,1.69*side,H+.253,.262,.247,.351,0)
def span():
 # Nested steel boxes. The last two are opaque, with embossed standing seams.
 for i,k in enumerate(['Rotation_Base',*RAMPS]):
  layer(k,0)
  l=[7.725,7.421,7.22,6.964,6.214][i];a=.674 if i==0 else -.125
  w=1.063+.104*i;h=2.358+.137*i
  f=.072-.041*i
  u=(a+l)*.5
  B('frame',u,0,f-.166,l-a,2*w+.06,.302,3)
  B('epoxy',u,0,f-.012,l-a,2*w,.034,1)
  B('pearl',u,0,h+.055,l-a,2*w+.03,.151,3)
  B('white',u,0,h+.153,l-a,2*w+.07,.066,1)
  B('trim',a+.216,0,f-.293,.326,2*w+.11,.152,1)
  B('safety',a+.07,0,f+.013,.102,2*w,.009)
  for side in [-1,1]:
   y=w*side
   if i<3:
    quad('glass',(a,y,f+.19),(l,y,f+.19),(l,y,h-.129),(a,y,h-.129),l=2)
    B('brushed',u,y,f+.141,l-a,.072,.32,3)
    B('silver',u,y,h-.11,l-a,.098,.336,3)
    B('chrome',u,y*.918,f+.94,l-a,.051,.069)
    for j in range(4):
     p=a+(l-a)*j/4;q=p+(l-a)/4
     B('brushed',p,y,(h+f)*.5,.112,.094,h-f,1)
     beam('pearl',(p,y-.018*side,f+.266 if j%2 else h-.244),(q,y-.018*side,h-.244 if j%2 else f+.266),.069,.116,0)
   else:
    B('ivory',u,y,(h+f)*.5,l-a,.0812,h-f,3)
    B('silver',u,y,f+.116,l-a,.107,.235,1)
    B('brushed',u,y,h-.093,l-a,.115,.178,1)
    B('trim',u,y*.927,f+.91,l-a,.044,.063)
    for j in range(23):B('pearl',a+.148+(l-a-.31)*j/22,y+side*.045,(h+f)*.5,.044,.027,h-f-.251)
   B('cool',u,.663*side,h-.039,l-a,.075,.046,1)
   B('trim',a+.111,y,(h+f)*.5,.174,.148,h-f+.297,2)
   B('silver',l-.056,y,(h+f)*.5,.129,.089,h-f+.19,1)
   B('steel',u,y,f-.276,l-a,.11,.198,1)
   B('rubber',u,y*.81,f-.37,l-a,.051,.054)
  B('safety',l-.07,0,f+.014,.087,w*1.927,.024)
def neck():
 # Sliding cheeks are attached to the non-yawing tunnel pivot. The inner drum
 # still turns with the cab. This maintains the overlapping enclosure near EL1.
 layer('Pivot',1)
 for s in (-1,1):
  a=99.1 if s>0 else 47.61
  n=8 if s>0 else 19
  for i in range(n):
   def edge(u,z,r=1.737):
    t=radians(a+(123.83-a)*u/n)
    return r*cos(t),s*r*sin(t),z
   for mt,z0,z1,rd in [('trim',-.342,.179,1.756),('pearl',.157,2.636,1.742),('brushed',2.628,2.924,1.741)]:
    quad(mt,edge(i,z0,rd),edge(i+1,z0,rd),edge(i+1,z1,rd),edge(i,z1,rd),l=2)
   beam('silver',edge(i,.149,1.758),edge(i,2.628,1.758),.031,l=0)
   for z in (.182,2.57):beam('silver',edge(i,z,1.756),edge(i+1,z,1.756),.056,.081,1)
  beam('metalblue',edge(0,.151),edge(0,2.688),.091,l=1)
  B('rubber',-.937,1.458*s,1.327,.176,.163,2.817,1)
 layer('Rotation_End',0)
 cyl('trim',0,0,-.434,.404,1.714,20,l=3)
 cyl('epoxy',0,0,-.051,.049,1.666,20,l=1)
 cyl('pearl',0,0,2.676,.36,1.75,20,l=3)
 cyl('silver',0,0,3.028,.072,1.788,20,l=2)
 for k in (-1,1):
  def pt(i,z):return (cos(i*.094)*1.675,k*sin(i*.094)*1.675,z)
  for j in range(7,21):
   a,b,c,d=pt(j,0),pt(j+1,0),pt(j+1,2.7),pt(j,2.7)
   quad('pearl',a,b,c,d,l=2)
   if j%2==0:beam('brushed',a,d,.044,l=0)
  # Pilot's side windows with a real open cabin throat.
  B('ivory',1.702,1.253*k,.496,1.52,.146,1.026,2)
  B('tinted',1.722,1.253*k,1.735,1.43,.059,1.381,2)
  B('metalblue',1.726,1.277*k,2.569,1.526,.099,.363,2)
  for y in (1.067,1.885,2.439):B('pearl',y,1.278*k,1.548,.116,.14,2.198,1)
  B('steel',2.058,1.15*k,1.149,.882,.204,.099)
  B('yellow',2.716,1.239*k,.015,.766,.063,.145,1)
  B('rubber',3.114,1.247*k,-.123,.176,.176,.223)
  B('brushed',2.32,1.247*k,2.642,.32,.186,.634,1)
  cyl('orange',2.28,1.143*k,2.984,.164,.079,8,l=0)
  B('hot',2.198,1.347*k,2.513,.117,.045,.085)
 B('grey',1.62,0,-.174,2.67,2.692,.325,3)
 B('alum',2.66,0,-.061,.987,2.457,.121,2)
 B('safety',3.037,0,.008,.13,2.458,.017,1)
 B('rubber',3.132,0,-.104,.136,2.577,.205,2)
 B('pearl',1.614,0,2.817,1.642,2.671,.346,3)
 B('cool',1.546,0,2.612,.78,1.034,.051,0)
 B('trim',1.934,-1.041,.562,.65,.39,1.155,1)
 B('ink',1.96,-1.047,1.193,.653,.449,.151)
 for j in range(4):cyl(('red','mint','led','yellow')[j],1.78+.107*j,-.94,1.282,.039,.031,6,l=0)
 B('white',-.096,0,3.249,1.178,1.824,.289,1)
 for j in (-1,1):
  cyl('trim',-.096,.436*j,3.391,.081,.374,12,l=0)
  cyl('rubber',-.096,.436*j,3.459,.027,.361,12,l=0)
  for k in range(5):box('silver',(-.096,.436*j,3.496),.731,.025,.029,pi*k/5,0)
def undercarriage():
 layer(RAMPS[-1],0)
 B('frame',WHEEL_X,0,-.538,1.156,3.464,.424,2)
 for k in [-1,1]:
  y=k*1.516
  B('brushed',WHEEL_X,y,-1.316,.459,.427,1.945,2)
  B('steel',WHEEL_X,y,-.441,.904,.51,.46,1)
  B('ink',WHEEL_X+.02,y*1.137,-1.289,.424,.062,1.466,1)
  B('grey',WHEEL_X+.02,y*1.159,-1.295,.35,.049,1.322,1)
  B('safety',WHEEL_X,y,-2.157,.464,.441,.221,2)
  B('trim',2.174,y*.71,-.441,1.833,.12,.463,0)
  beam('steel',(WHEEL_X-1.41,y*.88,-.401),(WHEEL_X,y,-1.42),.112,.143,0)
 # Integrated PCA cabinet with louvers and hose reels below the large tunnel.
 B('white',2.25,0,-1.052,2.16,2.475,1.059,1)
 for k in [-1,1]:
  for j in range(3):
   B('trim',1.536+j*.718,1.245*k,-1.043,.651,.035,.894,0)
   for i in range(7):B('silver',1.536+j*.718,1.268*k,-1.414+i*.125,.643,.051,.028)
  tube('ink',(.954,.974*k,-1.381),(1.151,.974*k,-1.381),.263)
 from bridge_kit import kit
 kit()
 layer('WheelSuspension',1)
 B('steel',0,0,1.098,.786,3.357,.352,3)
 for k in [-1,1]:
  cyl('chrome',0,1.517*k,1.09,1.875,.133,10,l=2)
  cyl('trim',0,1.517*k,1.118,.419,.202,10,l=1)
  for j in range(5):B('yellow' if j%2 else 'rubber',0,k*1.511,1.393+j*.077,.463,.407,.072,0)
  B('hot',0,k*1.68,1.106,.281,.055,.159)
  beam('alum',(0,.739*k,1.239),(0,1.502*k,1.799),.092,l=0)
 cyl('frame',0,0,.698,.34,.682,12,l=2)
 layer('WheelSteer',1)
 tube('frame',(0,-1.606,TYRE),(0,1.606,TYRE),.158,10,l=2)
 B('trim',0,0,.716,.829,1.558,.387,2)
 for k in [-1,1]:
  B('silver',0,1.205*k,1.103,1.114,.799,.073,1)
  B('rubber',0,.722*k,.557,.609,.231,.506,1)
  B('yellow',0,1.585*k,1.11,1.127,.058,.093)
 layer('WheelRoll',1)
 for k in [-1,1]:
  tube('rubber',(0,.872*k,0),(0,1.552*k,0),TYRE,14,l=3)
  tube('wheel',(0,1.549*k,0),(0,1.587*k,0),.342,12,l=2)
  tube('alum',(0,1.585*k,0),(0,1.607*k,0),.281,12,l=1)
  tube('frame',(0,1.599*k,0),(0,1.686*k,0),.139,10,l=1)
  for j in range(6):
   a=j*pi/3;x=.208*cos(a);z=.208*sin(a)
   tube('steel',(x,1.606*k,z),(x,1.63*k,z),.036,5,l=0)
  for v in [1.175,1.238]:
   tube('ink',(0,v*k,0),(0,(v+.045)*k,0),TYRE+.009,14,l=0,caps=False)
JOINTS=['CuffRoot','CuffL','CuffR','BendL','BendR','TopH','TopV']
def gaiter():
 layer('Gaiter',1)
 # The flexible bellows have a continuous section up each side and over the crown.
 def ring(x,d):
  Y=1.244+d;Z=2.679+d
  a=[(Y,.036),(Y,.875),(Y,1.467),(Y,1.893),(Y,2.292),(Y,2.448),(Y-.056,Z-.079),(Y-.187,Z),(.648,Z)]
  return [(sum(REST)+PIVOT+x,y,H+z) for y,z in a+[(0,Z)]+[(-y,z) for y,z in a[::-1]]]
 def surface(m,a,b,l):
  for u,v,p,q in zip(a,a[1:],b,b[1:]):quad(m,u,p,q,v,l=l)
 for j in range(14):
  a=2.325+j*.051
  surface('rubber' if j%2 else 'trim',ring(a,.077*(j%2)),ring(a+.051,.077*(1-j%2)),0)
 surface('rubber',ring(2.317,-.034),ring(3.08,-.034),2)
 surface('ink',ring(3.027,.041),ring(3.121,.041),2)
 surface('rubber',ring(3.121,.041),ring(3.121,-.088),2)
 surface('rubber',ring(3.121,-.088),ring(3.028,-.088),1)
def bind_hood(gl,acc,mesh,ids,nodes):
 # Skin in bind space. All joint bind rotations are identity.
 rest={}
 for k,(parent,t,_) in nodes.items():
  rest[k]=np.array(t,'f')+rest.get(parent,0)
 mat=np.repeat(np.eye(4,dtype='f')[None],len(JOINTS),axis=0)
 mat[:,3,:3]=-np.array([rest[q] for q in JOINTS])
 gl['skins']=[dict(name='CTU_Sill',inverseBindMatrices=acc(mat.reshape(-1,16),'MAT4',None),skeleton=ids['CuffRoot'],joints=[ids[q] for q in JOINTS])]
 gl['nodes'][ids['Gaiter']]['skin']=0
 def weights(verts):
  # Returned attributes describe the final triangle/quad vertices, not a welded approximation.
  xyz=verts[:,[0,2,1]]*[1,-1,1]-[sum(REST)+PIVOT,0,H]
  x,y,z=xyz.T;side=np.where(y>0,1,2)
  t=np.clip((x-2.38)/.656,0,1);cap=np.maximum(np.clip((1.28-abs(y))/1.222,0,1),np.clip((z-1.933)/.661,0,1));b=np.clip((z-1.494)/.867,0,1)
  w=np.array([1-t,t*(1-cap)*(1-b),t*(1-cap)*b,t*cap]).T
  j=np.array([np.zeros_like(side),side,side+2,np.full_like(side,6)]).T
  return j.astype('H'),w.astype('f')
 return weights
def rig(gl,acc,draw,lod):
 nodes=node_plan();ids={k:i for i,k in enumerate(nodes)}
 gl['scenes'][0]['nodes']=[ids['SOL']]
 gl['animations']=[]
 for k,(parent,t,rot) in nodes.items():
  n=dict(name=k,translation=t)
  if rot:n['rotation']=rot
  if parent is not None:gl['nodes'][ids[parent]].setdefault('children',[]).append(ids[k])
  gl['nodes'].append(n)
 for k,i in ids.items():
  data=[(m,np.frombuffer(buf,'f').reshape(-1,n,5)) for (g,part,m,lv,n),buf in V.items() if g==TITLE and part==k and lv>=lod]
  if not data:continue
  q=len(gl['meshes'])
  gl['nodes'][i]['mesh']=q;gl['meshes'].append(dict(name=k+'Mesh',primitives=[]))
  if k=='Gaiter':
   gl['scenes'][0]['nodes'].append(i)
   weights=bind_hood(gl,acc,q,ids,nodes)
   draw(q,data,weights)
  else:draw(q,data)
 # Remove an unused root in the smallest silhouette LOD.
 if 'mesh' not in gl['nodes'][-1]:gl['nodes'].pop()
 def channel(k,method,values):
  t=acc(np.linspace(0.,4.,len(values),dtype='f'),'SCALAR',None)
  out=acc(np.array(values,'f'),'VEC4' if method=='rotation' else 'VEC3',None)
  gl['animations'].append(dict(name=ANIM[k],channels=[dict(sampler=0,target=dict(node=ids[k],path=method))],samplers=[{'input':t,'output':out,'interpolation':'LINEAR'}]))
 for k in ['CuffL','CuffR','BendL','BendR']:
  a=-pi/4 if k.startswith('Cuff') else -.276
  channel(k,'rotation',[qb(a*t/4) for t in range(5)])
 channel('TopH','translation',[xyz(3.059+t,0,2.682) for t in (-.77,0,.77)])
 channel('TopV','translation',[xyz(0,0,t) for t in (-.61,0,.61)])
 channel('WheelRoll','rotation',[qb(-tau*i/8) for i in range(9)])
 channel('WheelSteer','rotation',[qh(t*pi/4) for t in [-2,-1,0,1,2]])
def write_model(model,lods):
 uid=lambda k:str(uuid.uuid5(uuid.NAMESPACE_URL,'zuuu-ctu/PBB/'+k))
 root=ET.Element('ModelInfo',version='1.1',guid='{'+uid(TITLE)+'}')
 levels=ET.SubElement(root,'LODS')
 for i,(size,name) in enumerate(lods):
  ET.SubElement(levels,'LOD',MinSize=str(size),ModelFile=name+'.gltf')
 for k,v in ANIM.items():
  ET.SubElement(root,'Animation',name=v,guid=uid(k),type='Standard')
 for name,start,end,t,r in CHAINS:
  node=ET.SubElement(root,'IKChain',Name=name)
  for key,v in [('Start',start),('End',end),('TranslationSpeed',t),('RotationSpeed',r)]:ET.SubElement(node,key).text=str(v)
 def ik(key,limits):
  node=ET.SubElement(root,'IKConstraint')
  ET.SubElement(node,'Node').text=key
  for axis,span in limits.items():
   attr={} if span is None else dict(min=str(span[0]),max=str(span[1]))
   ET.SubElement(node,axis,attr)
 ik('Rotation_Base',dict(Heading=None,Bank=(-12.,10.)))
 for k,ab in zip(RAMPS,TRAVEL):ik(k,dict(X=ab))
 ik('Rotation_End',dict(Pitch=None,Bank=None,Heading=None))
 ik('IK_Wheels_Ctrl_01',{})
 ik('IK_Wheels_Ctrl_02',dict(X=(.32,5.72)))
 ik('IK_Wheels_Ctrl_03',{})
 group=ET.SubElement(root,'Behaviors')
 ET.SubElement(group,'Include',ModelBehaviorFile='Asobo\\Misc\\SimObjects.xml')
 comp=ET.SubElement(group,'Component',ID='CTUJetway')
 for k,(name,params) in BEHAV.items():
  node=ET.SubElement(comp,'UseTemplate',Name='ASOBO_Jetway_'+name)
  ET.SubElement(node,'ANIM_NAME').text=ANIM[k]
  for field,v in params.items():ET.SubElement(node,field).text=str(v)
 ET.indent(root);ET.ElementTree(root).write(model/'Bridge.xml',encoding='utf-8',xml_declaration=True)
def generate_bridge(folder=FOLDER):
 model=folder/'model'
 model.mkdir(parents=True,exist_ok=True)
 from ambience import moving_jetway
 moving_jetway(folder)
 (folder/'sim.cfg').write_text('[fltsim.0]\ntitle='+TITLE+'\nmodel=\ntexture=\nsoundai=\n\n[General]\ncategory=StaticObject\nDistanceToNotAnimate=2000\n\n[Surface]\nIgnoreObjectsCollision=1\n',encoding='ascii')
 (model/'model.cfg').write_text('[models]\nnormal=Bridge.xml\n',encoding='ascii')
 for k in list(V):
  if k[0]==TITLE:del V[k]
 asset(TITLE,3);plinth();span();neck();undercarriage();gaiter()
 assert all(not M[m].get('tex') for (g,p,m,l,n) in V if g==TITLE)
 lods=[];out=[]
 for i,size in enumerate([24,12,5,1]):
  name=f'Bridge_LOD{i:02d}';lods.append((size,name))
  v,t,m=export(name,model,None,(0,0),i,build=lambda gl,acc,draw:rig(gl,acc,draw,i))
  out.append(dict(minSize=size,lod=i,vertices=v,triangles=t,draws=m))
 write_model(model,lods)
 print('Animated CTU Jetway',[(q['triangles'],q['draws']) for q in out])
 Path('data/jetway.json').write_text(json.dumps(dict(title=TITLE,lods=out,chains=CHAINS,animations=ANIM,nodes=node_plan(),rest=REST,travel=TRAVEL,height=H,contact=SILL,pivot=PIVOT,wheelx=WHEEL_X,fix=WHEEL_FIX,tyre=TYRE),indent=2))
if __name__=='__main__':generate_bridge()
