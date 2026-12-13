"""Original illustrative catering setup. Labels are scenery props, not a published menu."""
from core import *
def service(q):
 P=q.P;B=q.B
 layer('A • Lounge | dining and service details',0)
 # Warm light under a fluted brass pass shelf.
 B('dfPewter',3.164,9.526,2.486,7.948,.093,2.273)
 for k in range(61):B('dfBrass',-.673+.127*k,9.467,2.566,.02,.04,1.885)
 for k in [-1,1]:
  B('dfMilk',3.224,9.416,2.603+k*.747,7.676,.046,.023)
 B('dfCherry',3.261,8.961,2.354,7.781,1.149,.127)
 B('dfBrass',3.261,8.376,2.343,7.786,.042,.133)
 B('dfMilk',3.349,8.493,2.274,7.698,.046,.031)
 B('dfBrass',3.344,8.387,.238,7.929,.027,.092)
 B('dfMilk',3.345,8.376,.183,7.93,.034,.031)
 B('dfCherry',3.391,8.382,.622,7.806,.066,.639)
 for j in range(54):B('dfCherry',-.386+j*.142,8.341,.565,.051,.073,.665)
 for j in (0,1):
  x=1.487+j*3.411
  B('dfBlack',x,9.371,2.97,2.563,.096,.467)
  sign('viplounge'+str(j),P(x,9.314,2.97),2.422,.412,pi,0,'localLit')
 for j in range(6):
  x=.21+1.172*j
  sign('vipdish'+str(j),P(x,8.306,1.172),.247,.139,q.r,0,'localID')
  B('dfMilk',x,8.835,2.271,.698,.255,.033)
  B('dfBlack',x,8.381,.949,.39,.068,.041)
  for a in (-1,1):
   B('dfBrass',x+.408*a,8.782,1.294,.036,.554,.046)
   cyl('dfBrass',*P(x+.364*a,8.528,1.226),.037,.024,9)
  for k in range(3):cyl('dfMilk'if k==1 else 'dfPewter',*P(x-.184+k*.042,8.396,1.089),.012,.017,9)
  if j in (0,2,3,4):
   # Four small textured, non-planar food surfaces set into stainless steam pans.
   tray=(0,2,3,4).index(j)
   B('chrome',x,8.724,1.342,.808,.62,.043)
   for side in [-1,1]:
    B('steel',x+.382*side,8.724,1.376,.018,.595,.055)
    B('steel',x,8.724+.29*side,1.376,.751,.023,.055)
   def node(i,k):
    u,v=i/17,k/13
    high=(sin(u*pi)*sin(v*pi))**.427
    surface=1.373+high*(.044+.010*sin(16*u+7*v)+.006*cos(v*20+5*u)+.005*sin(i*327.+k*82.))
    col=tray%2;row=1-tray//2
    return P(x+.757*(u-.5),8.724+.579*(v-.5),surface),(.5*col+.01+.48*u,.5*row+.01+.48*v)
   for i in range(17):
    for k in range(13):
     pts,uv=zip(node(i,k),node(i+1,k),node(i+1,k+1),node(i,k+1))
     quad('fresh',*pts,uv,0)
   B('brushed',x,9.116,1.632,.85,.081,.575)
   B('trim',x,9.067,1.628,.78,.019,.531)
   B('steel',x,9.055,1.635,.719,.022,.478)
   B('dfBlack',x,9.044,1.849,.176,.041,.061)
  # Tongs on individual rests alongside each chafer.
  B('porcelain',x+.498,8.607,1.101,.107,.35,.031)
  for s in [-1,1]:beam('chrome',P(x+.496,8.49,1.137),P(x+.496+s*.031,8.728,1.132),.013,.026,0)
 for j in (0,1):
  x=3.833+4.135*j;y=5.124
  # Porcelain, tea service and cutlery at the four places.
  cyl('dfBrass',*P(x,y,.819),.020,.113,14)
  cyl('dfBottle',*P(x,y,.839),.206,.058,13,.037)
  for k in range(7):
   a=k*tau/7
   p=P(x+.105*cos(a),y+.105*sin(a),1.217+.044*sin(k*2))
   beam('leaf',P(x,y,.991),p,.013,.013,0)
   for ring in range(5):
    a0=ring*1.2566+.84*k
    ctr=add(p,(.02*cos(a0),.02*sin(a0),.009*sin(3*a0)))
    ell('dfWhite' if k%2 else 'wine',ctr,.026,.019,.034,7,4,a0,0)
   ell('dfHoney',add(p,(0,0,.019)),.016,.016,.016,6,3,0,0)
   beam('leaf',add(p,(-.052,.008,-.047)),add(p,(.021,.003,-.074)),.029,.009,0)
  for k in range(4):
   a=k*pi/2;u,v=cos(a),sin(a)
   def seat(s,t,z):return P(x+s*u-t*v,y+s*v+t*u,z)
   cyl('ivory',*seat(.671,0,.832),.019,.142,26,.149)
   cyl('dfBrass',*seat(.671,0,.849),.003,.148,26)
   cyl('ivory',*seat(.671,0,.85),.003,.145,26)
   cyl('porcelain',*seat(.438,.181,.815),.017,.079,14)
   cyl('porcelain',*seat(.438,.181,.832),.078,.043,11,.055)
   cyl('oiledOak',*seat(.438,.181,.91),.002,.046,17)
   for h in range(7):
    def rim(i):return seat(.438,.228+.029*sin(pi*i/7),.868+.031*cos(pi*i/7))
    beam('porcelain',rim(h),rim(h+1),.009,.01,0)
   for w in [-.205,-.219]:
    beam('dfBlack',seat(.536,w,.823),seat(.775,w,.823),.007,.007,0)
   beam('porcelain',seat(.741,.212,.828),seat(.563,.212,.841),.037,.028,0)
  for w in [-1,1]:
   cyl('dfBrass',*P(x+.183*w,y,3.079),.728,.012,8)
   cyl('dfCherry',*P(x+.183*w,y,2.883),.236,.205,18,.112)
   cyl('dfMilk',*P(x+.183*w,y,2.872),.025,.179,16)

