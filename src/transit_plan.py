"""Measure selected surface parking dimensions from the public T2 site diagram.
No drawing sheets, PDF paths, title blocks or original technical data in the game.
The coordinates are approximate. Only the synthetic scenery markers are generated.
"""
from pathlib import Path
from math import *
import json,collections,os,sys
import numpy as np
import re
from shapely.geometry import box,Polygon,LineString,Point
from shapely import unary_union,STRtree
os.chdir(Path(__file__).resolve().parents[1])
folder=Path('work/research/parking')
def geom4():
 if (folder/'drawings.txt').exists():
  data=(folder/'drawings.txt').read_bytes()
 else:
  import pymupdf as pdf
  with pdf.open(folder/'T2store.pdf') as doc:data=doc[0].read_contents()
 # The published plan is a rotated A0 sheet, in 0.12pt drawing units.
 layers=re.split(rb'/OC /oc(\d+)\s+BDC\s+',data)
 zones=collections.defaultdict(bytes)
 for j in range(1,len(layers),2):
  i=int(layers[j])
  if i in [3,4,8,10,12,13,16,25,32]:zones[i]+=layers[j+1]
 return zones
def elements(z):
 for k in z.split(b'q\n')[1:]:
  if b' cm\n' not in k:continue
  color=k.split(b' rg')[0][:20].decode('ascii',errors='ignore')
  path=k.split(b' cm\n')[1].split(b'\nS')[0]
  m=re.match(rb'(\d+) (\d+) (-?\d+) (-?\d+) re\n?',path)
  if m:
   x,y,w,d=map(int,m.groups())
   yield color,(x+w/2,y+d/2,abs(w),abs(d));continue
  q=[(int(x),int(y))for x,y in re.findall(rb'(\d+) (\d+) [ml]',path)]
  if not q:continue
  x,y=zip(*q);l=min(x);r=max(x);b=min(y);t=max(y)
  yield color,((l+r)*.5,(b+t)*.5,r-l,t-b)
# Control points from the central metro exits and the outer interchange kerbs.
# Smoothly absorb survey offsets at the edges. Dimensions stay in local metres.
def site(x,y):
 x,y=2384/.12-x,3370/.12-y
 xk=[3800,5100,5860,7644,8890,10910,11588,13958,14550,16350]
 xv=[255.9,291.5,318.9,365.84,398.47,462.93,488.21,550.72,568.5,619]
 yk=[0,1440,3405,5422,7931,10480,13056,16370,20170,23400,27460,28900]
 yv=[83.,125.49,179.46,236.08,313.92,384.38,457.8,553.77,657.63,747.95,861.42,901.46]
 return round(float(np.interp(x,xk,xv)),3),round(float(np.interp(y,yk,yv)),3)
def t2():
 layers=geom4()
 boxes=[];types=collections.Counter()
 for color,(x,y,w,d) in elements(layers[4]):
  # One or two stalls per rectangular marker. Group 4 also includes disabled
  # aisles, an employee yard on the north side and a separate coach pocket.
  if min(w,d)<80 or max(w,d)<157 or color=='0.867 0.867 0' and min(w,d)>130:continue
  bus=color=='1 0 1'
  if not bus and max(w,d)>218:continue
  for j in (0,):
   a,b=site(x+(w*.25*j if w<d else 0),y+(d*.25*j if w>=d else 0))
   code='coach' if bus else ('wide' if min(w,d)>130 and not j else 'charge' if color=='0 0 1' else 'service' if color=='0.867 0.867 0' else 'auto')
   zone='Bus' if bus else 'N' if b>778 else 'E' if b>564 else 'F' if b>382 else 'H'
   if not 299<a<574 or not 97<b<865:continue
   A=round(min(w,d)*.02864/(2 if j else 1),2)
   box0=[a,b,0 if w>d else 90,code,zone,A,round(max(w,d)*.02864,2)]
   boxes.append(box0);types[code]+=1
 print('T2 source markers',len(boxes),types)
 return boxes
def t1():
 # 2026-04 CTU car-hire attachment 4, T1, layer 7. Its drawing scale differs
 # from T2. Control the transformation by the N/S road axes and the main plaza.
 if (folder/'drawingsT1.txt').exists():data=(folder/'drawingsT1.txt').read_bytes()
 else:
  import pymupdf as pdf
  with pdf.open(folder/'hire1.pdf') as doc:data=doc[0].read_contents()
 layers=re.split(rb'/OC /oc(\d+)\s+BDC\s+',data)
 slots=b''.join(layers[j+1]for j in range(1,len(layers),2) if int(layers[j])==7)
 out=[]
 for c,(u,v,w,d)in elements(slots):
  if min(w,d)<120 or max(w,d)>850:continue
  x=round(417.83-.016702*u,3);y=round(1670.118-.0167*v,3)
  cat={'1 0 1':'coach','1 0 0':'wide','0 0.722 0':'charge'}.get(c,'auto')
  zone='Bus' if cat=='coach' else 'D' if y<1311 else 'C' if y<1421 else 'B' if y<1503 else 'A'
  pairs=2 if 310<d<325 and 349<w<369 else 1
  for j in range(pairs):
   yy=round(y+(j-(pairs-1)*.5)*.0167*d/pairs,3)
   out.append([x,yy,0 if w>=d else 90,cat,zone,round(min(w,d)*.0167/pairs,2),round(max(w,d)*.0167,2)])
 return out
if __name__=='__main__':
 slots={'T1':t1(),'T2':t2()}
 for a,b in slots.items():print(a,collections.Counter(r[4]for r in b))
 Path('data/park-stalls.json').write_text(json.dumps(slots,separators=(',',':')))
