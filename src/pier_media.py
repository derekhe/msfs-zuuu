"""Exterior T2 panels based on airport-published dual bay widths, and fixed-link interior art.
Every face follows the actual slope. Omitted alternative aircraft nose layouts are not extra gates.
"""
from core import *
from collections import defaultdict
raw=json.loads(Path('data/bridge-signs.json').read_bytes())
bydoor=defaultdict(list)
for idx,(key,w,b,h) in enumerate(raw['measurements'],1):
 bydoor[int(key)].append((idx,w,b,h))
exterior=[];interior=[]
def add(n,stand,y,angle,L,P):
 if n<126:
  if L>12.2:panel('welcome',P(.418,y*1.08,1.45),min(7.76,L*.441),1.331,angle+(pi if y>0 else 0),.077,0)
  return
 # Each side of a paired portal uses its own rear and forward opening measurement.
 s=1 if y>0 else -1
 options=bydoor[n]
 idx,wa,wb,h=options[0 if s<0 or len(options)==1 else 1]
 gap=.34 if wb else 0.
 shrink=min(1.,(L-1.117-gap)/(wa+wb))
 h=min(h,2.236)
 assert shrink>.50 and h>1.51
 group=0 if n<143 else 1 if n<160 else 2
 theme=(group+(1 if n%4==0 else 0)+(0 if s>0 else 1))%3
 def canvas(a,b,m,uvkey,v,bottom,top,inside=False,l=0,crop=None):
  u,U=(a,b) if (s<0)!=inside else (b,a)
  pts=(P(u/L,v,bottom),P(U/L,v,bottom),P(U/L,v,top),P(u/L,v,top))
  left,lo,right,hi=atlas[uvkey]
  if crop:
   left,right=left+crop[0]*(right-left),left+crop[1]*(right-left)
  quad(m,*pts,[(left,lo),(right,lo),(right,hi),(left,hi)],l=l)
 def frame(a,b,h,v,z,m,t,l):
  for x in [a,b]:beam(m,P(x/L,v,z-h*.5),P(x/L,v,z+h*.5),t,t,l)
  for k in (-1,1):beam(m,P(a/L,v,z+k*h*.5),P(b/L,v,z+k*h*.5),t,t,l)
 a=max(.62,(L-(wa+wb)*shrink-gap)*.468)
 for j,w in enumerate([wa,wb]):
  if w<.01:break
  b=a+w*shrink
  v=1.866*s
  z=1.493
  # Recessed tray stops the front graphic showing through the inside of the glass.
  beam('pearl',P(a/L,v,z),P(b/L,v,z),.106,h,1)
  frame(a,b,h,v+.054*s,z,'brushed',.061,1)
  for x in (a+.183,b-.183):
   for k in [-1,1]:
    beam('steel',P(x/L,s*1.743,z+.421*h*k),P(x/L,s*1.85,z+.421*h*k),.082,l=0)
  t=(theme+j)%3
  width=b-a-.059;ht=h-.077
  if width/ht>=2.36:
   crop=(.0,min(.993,.225*width/ht)) if width/ht>3.8 else (.008,.94)
   # Positive side faces the reverse direction of the link.
   canvas(a+.029,b-.029,'dest','destination'+str(t),v+.063*s,z-ht*.5,z+ht*.5,l=1,crop=crop)
   cen=a+.205*width if s<0 else b-.205*width
   txw=min(width*.355,ht*1.541);txh=txw*.776
   canvas(cen-.5*txw,cen+.5*txw,'destType','destinationTitle'+str(t),v+.072*s,z-txh*.5,z+txh*.5,l=1)
  else:
   # Narrow secondary openings have a full bleed photograph over the destination title.
   canvas(a+.029,b-.029,'dest','destination'+str(t),v+.063*s,z-.041*ht,z+.5*ht,l=1,crop=(.343,.979))
   canvas(a+.029,b-.029,'destType','destinationCard'+str(t),v+.063*s,z-ht*.5,z-.04*ht,l=1)
  beam('brushed',P(a/L,s*1.921,z+.5*h+.068),P(b/L,s*1.921,z+.5*h+.068),.196,.063,0)
  beam('light',P(a/L,s*1.986,z+.5*h+.037),P(b/L,s*1.986,z+.5*h+.037),.034,.024,0)
  exterior.append(dict(door=n,stand=stand,side=s,reference=idx,bay=j,width_m=round(b-a,3),height_m=round(h,3),scale=round(shrink,4),theme=t,along_m=[round(a,3),round(b,3)]))
  a=b+gap
 # Inside only cover selected glazed bays, retaining a view of the stand.
 # 1.25m high by 0.93–1.59m long per airport fixed-end notice.
 cells=ceil(L/2.524);pitch=L/cells
 v=1.635*s
 for j in range(1,cells-1):
  if (j+n+s)%3==0:continue
  u=(j+.5)*pitch
  width=min(1.564,pitch-.28)
  t=(j+n+(1 if s>0 else 0))%3
  a=u-.5*width;b=u+.5*width
  assert .93<=width<=1.59
  beam('ink',P(a/L,v,1.785),P(b/L,v,1.785),.047,1.298,0)
  frame(a,b,1.278,v-.025*s,1.785,'alum',.037,0)
  canvas(a+.016,b-.016,'dest','destination'+str(t),v-.029*s,1.638,2.409,True,crop=(.492,.943))
  canvas(a+.016,b-.016,'destType','destinationCard'+str(t),v-.029*s,1.159,1.639,True)
  interior.append([n,s,round(u,3),round(width,3),1.25,t])
def receipt(path='data/bridge-media.json'):
 note=dict(source=raw['source'],reference_layout_year=2022,reference_rows=len(raw['measurements']),art='Original destination campaigns, approximate fit to the model',
  external=exterior,inside=interior)
 Path(path).write_text(json.dumps(note,indent=1))
 print('T2 fixed link media',len(exterior),'exterior and',len(interior),'inside')
def validate():
 note=json.loads(Path('data/bridge-media.json').read_bytes())
 links=json.loads(Path('data/fixed-links.json').read_bytes())
 ext=note['external'];inside=note['inside']
 targets={int(n) for n in links if int(n)>=126}
 assert {i['door'] for i in ext}=={i[0]for i in inside}==targets
 for n in targets:
  L=dist(links[str(n)]['portal'],links[str(n)]['rotunda'])-3.311
  for s in (-1,1):
   last=.53
   for q in [k for k in ext if k['door']==n and k['side']==s]:
    assert q['stand']==links[str(n)]['stand']
    a,b=q['along_m']
    assert a>last and b<=L-.29 and q['width_m']>1.33 and q['height_m']<2.29
    last=b
 assert all(.93<=x[3]<=1.59 and x[4]==1.25 for x in inside)
 return dict(doors=len(targets),stands=len({v['stand']for v in ext}),exterior=len(ext),fitted=sum(q['scale']<.9999 for q in ext),inside=len(inside),size_groups=note['reference_rows'])

