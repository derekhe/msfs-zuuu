"""Air hotel opposite T1. Facade study cdairport.com/EN/guide8_detail.aspx?cid=9&t=139.
OSM building 631910326 sets the long axis of the tower. Base depth, plant,
landscaping, window variants and sign lettering are scenery interpretations.
"""
from precinct import Site,glows,frame,register
from core import *
from terminal import letters
def tower(q):
 B=q.B;P=q.P;w=q.w;d=q.d;a=q.a;b=q.b
 H=35.896;Z0=9.718;dz=3.49;N=28;W=w-3.066;step=W/N
 q.place(H,'sand','chalk','hotel')
 layer('Air hotel • limestone shell',2)
 B('chalk',0,0,(H+Z0)/2,w,d,H-Z0+.098,2)
 B('greyblue',0,0,H-.522,w+.604,d+.612,.287,2)
 B('chalk',0,0,H-.229,w+.977,d+.881,.291,1)
 B('sand',0,0,H,w+1.536,d+1.199,.235,2)
 q.plank('concrete',0,0,H+.122,w-.396,d-.377,2)
 for s in (-1,1):
  B('ivory',0,s*(b+.214),30.883,w+.792,.672,.232,1)
  B('sand',0,s*(b+.179),30.592,w+.621,.492,.182,1)
  B('chalk',0,s*(b+.18),H+.248,w+.541,.301,.447,1)
  B('grey',0,s*(b+.056),H-.974,w+.548,.363,.137,1)
  # Recessed glazing in six shallow stories below a taller attic storey.
  layer('Air hotel • stone grid',1)
  for j in range(7):
   top=j==6;h=3.201 if top else 2.087
   z=Z0+dz*(j+.51)+(1.192 if top else 0)
   # A recessed continuous band obscured by projecting piers is cheap at 300+ metres.
   B('blackglass',0,s*(b+.034),z,W+.029,.111,h,2)
   for v in [-1,1]:B('sand',0,s*(b+.133),z+v*(h/2+.052),W,.35,.108,1)
   for i in range(N):
    u=-W/2+step*(i+.5)
    col=['blackglass','dark','frame','blackglass','blackglass','metalblue','shadow'][(i+3*j+(i*j)%13)%7]
    if (j*67+i*29+s*5)%19 in (0,3,4):col='milktea' if j%3 else 'hotgold'
    ww=step-(1.207 if top else .841)
    B(col,u,s*(b+.107),z,ww,.048,h-.096,0)
    B('sand',u,s*(b+.19),z-h/2-.081,ww+.174,.335,.112,0)
    if top:B('espressobrown',u,s*(b+.154),z+h/2-.054,ww+.117,.23,.14,0)
    for t in (-1,1):
     B('greyblue',u+t*ww*.294,s*(b+.149),z,.052,.083,h-.048,0)
    B('trim',u,s*(b+.143),z+h*.194,ww,.061,.049,0)
    if s<0 and (i+j*3)%7 in (1,2):
     for t in (-1,1):B('sand',u+t*(ww*.5-.218),s*(b+.135),z,.412,.029,h-.083,0)
   if j<6:
    for k in range(2):B('sand',0,s*(b+.052),z+h*.5+.494+k*.529,W,.071,.02,0)
  for i in range(N+1):
   u=step*(i-N/2)
   B('chalk',u,s*(b+.161),20.092,.849,.328,20.799,1)
   B('chalk',u,s*(b+.249),32.957,1.221,.498,4.285,1)
   B('milktea',u,s*(b+.182),20.178,.907,.291,20.741,0)
   B('sand',u,s*(b+.363),32.962,.944,.315,3.758,0)
   B('hotgold',u,s*(b+.479),31.158,.732,.141,.089,0)
   if i%2==0:
    B('brushed',u,s*(b+.397),10.562,.667,.489,.158,0)
    B('lamp',u,s*(b+.48),10.672,.521,.241,.091,0)
    if s<0 and i%4==0:q.lamp(u,-b-1.201,11.183,17)
   if s<0 and i%2==0:q.lamp(u,-b-.987,31.121,9)
  # Projecting corner bay on each return and the vertical hotel sign.
  layer('Air hotel • corner lantern',1)
  B('ivory',s*a,0,30.865,.856,d+.82,.246,1)
  B('chalk',s*a,.16,H+.257,.421,d+.694,.573,1)
  B('sand',s*a,2.025,22.303,.851,8.031,25.04,1)
  for i in range(7):
   h=3.241 if i==6 else 2.864;z=Z0+dz*(i+.526)+(1.209 if i==6 else 0)
   B('blackglass',s*(a+.494),2.03,z,.273,7.916,h,1)
   B('trim',s*(a+.622),2.021,z+h*.176,.08,7.921,.074,0)
   for j in range(6):B('greyblue',s*(a+.638),-1.93+1.584*j,z,.127,.089,h,0)
   B('blackglass',s*(a-2.816),b+.011,z,4.729,.143,h,1)
  for i in range(23):
   B('sand',s*(a+.039),-6.032,Z0+.972+i*1.085,.094,8.087,.028,0)
  # Use fitted letters on each end wall, preserving vertical reading order.
  rot=q.r+s*pi*.5
  for i,t in enumerate('成都空港大酒店'):
   letters(t,P(s*(a+.126),-6.632,30.269-i*2.585),2.526,2.184,'light',rot,1,f='simhei',dep=.172)
  p=P(s*(a+.156),-4.226,22.461)
  # Narrow engraved wordmark set vertically in individually spaced characters.
  for i,t in enumerate('CHENGDU AIRPORT HOTEL'):
   if t==' ':continue
   letters(t,add(p,(0,0,7.379-i*.737)),.666,.57,'bronze',rot,0,f='timesbd',dep=.087)
  for j,m in enumerate(('blue','green')):
   pts=[P(s*(a+.175),-5.58+s*(k-4)*.608,32.607+sin(k*.723+j*.83)*.487-.453*j)for k in range(9)]
   arc(m,pts,.216,.298,l=1)
 layer('Air hotel • shaded rooftop',1)
 for side in (-1,1):
  u=side*38.513
  B('sand',u,1.333,H+1.486,14.994,7.848,2.668,1)
  B('clad',u,1.333,H+2.855,15.346,8.185,.269,1)
  for i in range(3):B('vent',u-4.758+i*4.571,-2.612,H+1.268,3.513,.207,1.858,0)
  for i in range(8):
   x=side*(4.38+i*3.132)
   B('alum',x,4.481,H+.938,2.52,2.311,1.491,1)
   cyl('trim',*P(x,4.481,H+1.654),.128,.966,13,l=0)
   for k in range(6):B('greyblue',x+(.252*k-.632),4.481,H+1.793,.04,1.413,.037,0)
  B('brushed',side*21.811,1.634,H+.369,46.396,.79,.412,0)
def podium(q):
 # Separate volume below the guest rooms. Main portico straddles the oval drive facing the airport.
 w=121.1;d=45.74;b=22.87
 p=Site(q.name,0,*q.P(.058,-3.596,0)[:2],w,d,q.bearing)
 p.place(9.704,'greyblue','trim','podium')
 layer('Hotel • stone podium',2)
 B=p.B;P=p.P
 B('trim',0,0,4.071,w,d,11.02,2)
 B('slab',0,0,9.634,w+.374,d+.534,.291,2)
 for s in [-1,1]:
  B('espressobrown',0,b*s,9.246,w+.92,.907,.39,1)
  B('gold',0,b*s,9.449,w+.94,.931,.064,0)
  B('dark',w*.5*s,0,9.319,.992,d+.479,.413,1)
  for z in [2.79,6.998]:
   B('blackglass',0,(b+.095)*s,z,w-1.658,.217,3.731,2)
   B('blackglass',(w*.5+.091)*s,0,z,.228,d-1.951,3.733,1)
   for i in range(18):B('brushed',(w*.5+.253)*s,(i-8.5)*2.459,z,.153,.091,3.698,0)
  for j in range(16):
   u=7.937*(j-7.5)
   B('greyblue',u,(b+.211)*s,4.822,1.269,.955,8.993,1)
   B('sand',u,(b+.694)*s,4.971,.439,.118,8.267,0)
   B('trim',u,(b+.684)*s,1.064,1.417,.335,1.515,0)
   for k in range(3):
    if j==15:break
    B('bronze',u+1.979*(k+1),s*(b+.268),4.804,.093,.143,8.777,0)
  for i in range(7):B('trim',w*.5*s,(i-3)*7.386,4.806,.981,1.117,9.204,1)
  for z in (4.86,8.941):B('bronze',0,s*(b+.305),z,w,.261,.151,0)
 # Lobby drop-off, backlit roof and its bronze pylons.
 layer('Hotel • canopy and entrance',1)
 c=Site(q.name,0,*p.P(-.751,-b-6.517)[:2],29.41,13.757,p.bearing)
 c.place(6.049,'sand','trim','canopy',5.068)
 c.B('greyblue',0,0,5.658,c.w,c.d,.912,2)
 c.B('bronze',0,0,6.091,c.w+.313,c.d+.221,.153,1)
 c.B('lamp',0,0,5.163,c.w-.651,c.d-.491,.081,0)
 c.B('espressobrown',0,-c.b-.075,5.672,c.w-.009,.223,.719,1)
 c.word('CHENGDU AIRPORT HOTEL',0,-c.b-.224,5.683,15.136,.54,'light',-1,0,'timesbd')
 for k in (-1,1):
  c.B('trim',k*12.886,-3.996,2.591,1.389,1.285,5.361,1)
  c.B('bronze',k*12.884,-4.646,2.955,.834,.127,4.119,0)
  c.B('brushed',k*12.874,-4.021,.491,1.55,1.5,1.204,0)
  c.B('greyblue',k*8.381,4.73,2.623,1.081,.809,5.209,1)
  c.B('gold',k*4.479,5.89,2.361,.292,.479,4.851,0)
  c.lamp(k*7.693,-.428,5.032,14)
 for i in range(21):c.B('espressobrown',(i-10)*1.418,0,5.093,.123,c.d-.107,.121,0)
 for j in range(6):c.B('bronze',0,(j-2.5)*2.566,5.122,c.w-.533,.165,.219,0)
 c.B('blackglass',0,5.976,2.655,14.44,1.726,5.102,1)
 for j in range(9):c.B('gold',(j-4)*1.807,5.071,2.549,.104,.187,4.891,0)
 for s in [-1,1]:
  cyl('blackglass',*c.P(s*2.571,4.074,.156),3.646,1.854,21,l=0)
  cyl('bronze',*c.P(s*2.571,4.074,3.783),.396,1.963,21,l=0)
  if s==1:c.B('concrete',0,3.177,.15,29.32,5.379,.29,1)
  for j in range(9):c.B('brushed',s*(-11.071+1.231*j),.761,.217,.691,.027,.063,0)
 for j in range(4):c.B('brushed',0,.529+j*.298,.075+j*.052,28.992,.303,.093,0)
 return p
def grounds(q):
 from camphor import tree,bush
 from curbtaxis import sedan
 state=rng.getstate()
 rng.seed(9071)
 layer('Hotel • arrival court',0)
 B=q.B;P=q.P
 q.plank('slab',0,-48.917,.032,139.71,45.014,1)
 q.plank('asphalt',0,-49.44,.055,138.26,14.562,1)
 # Set the driveway on the existing kerb line. Open centre between visitor cars.
 for s in [-1,1]:
  B('concrete',42.286*s,-32.66,.127,46.475,7.911,.319,1)
  for j in range(13):
   u=s*(23.567+j*3.281)
   if j%4==1:continue
   sedan(P(u,-40.152,.042),q.r+pi*.5,False,j%3==0,rng.choice(['chalk','dark','white','silver','indigo','car']))
  for j in range(14):B('paint',s*(21.935+j*3.281),-40.108,.068,.106,5.525,.02)
  for i in range(8):
   u=s*(18.926+i*6.489)
   tree(P(u,-34.122,.264),rng.uniform(.83,1.128),0)
   B('pine',u,-34.178,.653,6.072,2.113,.769)
   for j in range(6):bush(P(u-2.585+j*1.017,-34.684,.613),u+j,.931)
   cyl('brushed',*P(u,-35.709,.277),.834,.096,8,l=0)
   cyl('lamp',*P(u,-35.709,1.116),.368,.086,8,l=0)
  for j in range(8):
   u=s*(21.341+j*5.441)
   B('concrete',u,-64.997,.147,5.446,12.671,.312)
   B('pine',u,-64.997,.592,5.431,12.478,.721)
   tree(P(u,-66.26,.789),rng.uniform(.87,1.219),0)
   for j in range(5):bush(P(u-2.426+j*1.189,-70.552,.719),u+j,1.226)
  q.lamp(23.75*s,-32.072,4.449,14)
 cyl('slab',*P(-.584,-39.11,.047),.198,4.422,42,l=1)
 cyl('pine',*P(-.584,-39.11,.247),.564,4.202,42,l=1)
 for k in range(21):
  a=k*tau/21
  bush(P(-.584+3.731*cos(a),-39.11+3.731*sin(a),.603),a,.815)
 # Stone arrival marker on the side of the drive.
 B('greyblue',14.483,-61.851,.478,13.491,1.864,1.023,1)
 B('milktea',14.483,-62.029,1.934,12.894,1.314,2.414,1)
 q.word('成都空港大酒店',14.491,-62.737,2.246,10.094,1.023,'bronze',font='simhei')
 q.word('CHENGDU AIRPORT HOTEL',14.491,-62.737,1.312,9.929,.419,'espressobrown',font='timesbd')
 rng.setstate(state)
def create():
 q=Site('Airport-Hotel',631910326,*frame(631910326,-90))
 tower(q);p=podium(q);grounds(q)

