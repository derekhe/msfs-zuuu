"""Airport campus modelling in metric coordinates. See data/campus.json for footprint origins."""
from precinct import *
from hangars import hall
def office(q,floors,tan=False,sign=None):
 H=floors*3.707+.773
 q.place(H,'grey','chalk' if tan else 'greyblue','office')
 layer('Offices | ribbon windows and roof plant',2)
 m='sandwall' if tan else 'clad'
 q.B(m,0,0,(H-1.9)/2,q.w,q.d,H+1.9,2)
 q.B('concrete',0,0,.56,q.w+.23,q.d+.23,1.178,1)
 q.B('grey',0,0,H+.08,q.w-.433,q.d-.481,.147,1)
 for j in range(4):
  W,D=(q.w,q.d) if not j%2 else (q.d,q.w);r0=q.r+j*pi/2
  def B(m,x,y,z,w,d,h,l=0):box(m,pos(q.o,r0,x,y-D/2,z),w,d,h,r0,l)
  B(m,0,0,H+.372,W+.134,.24,.748,1)
  B('silver',0,-.021,H+.758,W+.31,.307,.117,0)
  n=max(2,int(W/4.326))
  for k in range(floors):
   z=2.471+k*3.707
   B('bronze' if tan else 'steel',0,-.04,z-1.146,W,.158,.092,1)
   for i in range(n):
    x=(i+.5-n/2)*(W-.994)/n
    if not (i==n//2 and j==0 and not k):
     B('blackglass' if (i+k)%3 else 'dockglass',x,-.053,z,W/n*.656,.149,1.9,1)
     B('alum',x,-.11,z-1.01,W/n*.718,.21,.144)
     B('trim',x,-.147,z+.36,W/n*.65,.058,.052)
     for s in [-1,1]:B('trim',x+s*W/n*.112,-.153,z,.056,.062,1.864)
    else:
     B('screen',x,-.151,1.791,4.318,.488,3.79,1)
     B('brushed',x,-1.09,3.84,5.967,2.927,.288,1)
     B('light',x,-1.113,3.675,4.44,.177,.067)
     for s in [-1,1]:
      B('silver',x+s*2.54,-2.35,1.873,.125,.125,3.748)
      B('glass',x+s*.59,-.421,1.548,1.145,.047,3.16)
      B('chrome',x+s*.211,-.482,1.458,.062,.114,.746)
  B('silver',W/2-.774,-.158,H/2,.134,.178,H,1)
  if sign and not j:
   for j0 in range(13):
    x=(j0-6)*W*.068
    B('trim',x,.472,H+1.82,.127,.126,3.742)
    q.beam('steel',(x,-D/2+.537,H+3.47),(x,-D/2+2.063,H+.124),.091)
   for h in [H+1.1,H+2.996]:B('trim',0,.444,h,W*.839,.088,.075)
   q.word(sign,0,-D/2+.186,H+2.194,W*.823,2.733,'bluedoor')
 for i in [-1,0,1]:
  q.B('workshop',q.w*.208*i,-q.d*.13,H+.862,q.w*.173,q.d*.229,1.56,1)
  q.B('vent',q.w*.208*i,-q.d*.13,H+1.7,q.w*.151,q.d*.217,.197)
def workshops():
 hall(Site('MRO-North',588616658,*frame(588616658,-90)),'sm',23.64,16.26,1,[.83],True)
 hall(Site('MRO-North',0,-38.94,2380.1,49.07,57.42,-90.5),'sm',21.63,15.26,1,[.18],True)
 office(Site('MRO-North',0,17.1,2481.28,38.48,21.53,-90.5),4,True,'四川飞机维修工程有限公司')
 office(Site('MRO-North',0,12.22,2381.4,54.2,24.7,-90),4,True,'SMECO')
 hall(Site('MRO-WestA',1463866520,*frame(1463866520,111)),'west',30.68,21.66,2,[.62,.093])
 hall(Site('MRO-WestB',1463866524,*frame(1463866524,90)),'west',32.84,22.32,2,[.11,.47])
 hall(Site('MRO-South',588616654,*frame(588616654,-90)),'silver',29.86,20.306,2,[.54,.17])
 hall(Site('MRO-SouthEnd',938483723,*frame(938483723,90)),'silver',24.46,17.119,1,[.29])
 hall(Site('MRO-East',693665724,*frame(693665724,-90)),'steel',34.451,23.717,3,[.26,.42,.127],True)
 hall(Site('MRO-East2',337931328,*frame(337931328,-90)),'steel',31.241,21.877,3,[.46,.18,.026])
def create():
 workshops()
 from freight import international,express
 international();express()
 from joyhub import create as hotel
 hotel()
 from airline import create as offices
 offices()
 save_precinct()
if __name__=='__main__':create();dump('work/campus.pkl')
