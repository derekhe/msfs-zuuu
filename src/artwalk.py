"""First-floor C to B arrival walkway, from the February 2025 press tour."""
from core import *
def gallery():
 asset('T1-Base')
 layer('C • lower art walk',0)
 x=59;ym=1193.22;lo=1137.43;hi=1252.93;length=hi-lo;ym=.5*(lo+hi)
 def B(m,a,y,z,w,d,h,l=0):box(m,(x+a,y,z),w,d,h,l=l)
 B('soffit',0,ym,3.975,8.76,length,.128,1)
 for k in range(-25,26):
  B('pearl',k*.164,ym,3.853,.082,length,.163)
 for i in range(24):
  y=lo+2.4+i*4.8
  if i%5==0:
   for a in (-1,1):B('frame',a*2.74,y,3.751,.688,.087,.066)
  for a in (-1,1):
   B('cool',a*3.37,y,3.757,.071,3.11,.073)
   B('vent',a*1.58,y,3.794,.148,3.85,.111)
 for side in (-1,1):
  B('concrete',side*4.264,ym,1.878,.137,length,3.8,1)
  for v,c,w,h in [(.177,'brushed',.189,.301),(1.016,'gold',.117,.026),(3.634,'lamp',.416,.133),(3.75,'bronze',.448,.057)]:
   B(c,side*4.174,ym,v,w,length,h)
  B('brushed',side*1.543,ym,.032,.074,length,.017)
  for y in np.arange(lo,hi,2.14):
   B('grey',side*4.188,y,1.833,.054,.019,3.61)
   B('brushed',side*1.983,y,.038,3.914,.022,.011)
  for i in range(5):
   y=1146.86+i*22.79
   r=pi/2 if side<0 else -pi/2
   B('ink',side*4.104,y,2.224,.181,14.44,2.37)
   B('lightwall',side*3.997,y,2.224,.065,14.27,2.21)
   def art(k,d,w,h):
    Y=y-side*d
    B('frame',side*3.927,Y,2.236,.096,w+.109,h+.089)
    sign(k,(x+3.872*side,Y,2.236),w,h,r,l=0)
    B('chrome',side*3.881,Y,3.372,.079,.085,.235)
   art('jinRiver' if (i+int(side>0))%2 else 'Peaks',-4.043,5.12,1.716)
   for j in range(4):art('poem'+str((j+i)%4),.027+1.91*j,1.203,1.695)
   if i<4:
    panel('arttitle',(x+side*4.094,y+11.3,2.49),2.83,.747,r,.22,0)
    for j in range(6):B('bronze',side*4.121,y+10.24+j*.409,1.826,.095,.051,2.23)
  for begin,end in [(1141.15,1190.25),(1196.41,1245.51)]:
   a=side*2.513;mid=(begin+end)*.5;d=end-begin
   B('trim',a,mid,.092,1.73,d,.124);B('rubber',a,mid,.171,1.502,d,.059)
   for k in range(-24,25):B('frame',a+k*.028,mid,.202,.011,d,.004)
   for j in (-1,1):
    b=a+j*.82
    for m,z,w,h in [('brushed',.222,.155,.346),('cool',.333,.159,.037),('bal',.747,.059,.752),('rubber',1.136,.121,.097)]:
     B(m,b,mid,z,w,d,h)
    for k in range(14):B('alum',b,begin+.71+k*3.68,.747,.069,.053,.743)
    for q in (-1,1):
     y=mid+q*d/2
     points=[(x+b,y+q*.363*sin(k*pi/9),.78+.358*cos(k*pi/9)) for k in range(10)]
     arc('rubber',points,.111,l=0)
     for u,v in zip(points,points[1:]):face('bal',[u,v,(x+b,y,.78)],l=0)
     B('brushed',b,y,.273,.225,.291,.451)
     panel('goUp',(x+b,y-.379,.676),.269,.269,0,.204,0)
   for c in (begin-.46,end+.46):B('alum',a,c,.108,1.79,.974,.095)
 for y in (1142.13,1195,1245.81):
  panel('claim',(x,y,3.043),3.336,.661,0,.173,0)
  for j in (-1,1):B('steel',j*1.251,y,3.57,.058,.058,.461)
 # Motion is authored separately in peoplemover. Only the sloping tops are walkable.
 layer('C • travelator decks',2)
 for mid in (1165.7,1220.96):
  for j in (-1,1):
   a=x+j*2.513
   for y,z,t,h in ((mid-25.61,.031,mid-24.55,.211),(mid-24.55,.211,mid+24.55,.211),(mid+24.55,.211,mid+25.61,.031)):
    quad('walkdeck',(a-.76,y,z),(a+.76,y,z),(a+.76,t,h),(a-.76,t,h),l=2)

