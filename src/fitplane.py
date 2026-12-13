"""Original, unbranded narrow-body reference mesh, for the Blender stand survey only.
Local +x is port, +y aft. Geometry is dimensioned to the reference door, not to fly.
Overall envelope based on Airbus A320 Airport & Maintenance Planning, June 2024.
"""
from core import *
from scipy.interpolate import PchipInterpolator
from terminal import letters
from aircraft_fit import point,FRONT_DOOR,NOSE_GEAR
class FitPlane:
 def __init__(self,n):
  data=json.loads(Path('data/airfield.json').read_bytes())
  b=next(t for t in data['bridges'] if t['id']==n)
  stand=next(t for t in data['stands']if t['number']==n)
  self.n=n
  self.r=pi-radians(stand['heading']);self.o=point(stand,0,0,0)
  assert abs(self.o[2])<.01
  asset('Display-Stand-'+str(n),0)
  self.shell()
  self.cabin()
  self.lifting_surfaces()
  self.gear()
  self.engines()
 def P(self,*p):return pos(self.o,self.r,*p)
 def B(self,m,x,y,z,w,d,h,theta=0):box(m,self.P(x,y,z),w,d,h,self.r+theta,0)
 def T(self,m,a,b,r,n=10,r2=None,caps=True):tube(m,self.P(*a),self.P(*b),r,n,r2,0,caps)
 def L(self,m,pts,w,h=None):arc(m,[self.P(*v)for v in pts],w,h,0)
 def Q(self,m,*pts):quad(m,*[self.P(*v)for v in pts],l=0)
 def shell(self):
  layer('01 • Fuselage loft',0)
  # Stations: longitudinal position, transverse radius, underside, crown.
  v=np.array([(0,.011,3.347,3.385),(.052,.337,3.082,3.583),(.153,.6,2.883,3.741),(.472,.972,2.609,4.039),(.927,1.263,2.375,4.27),(1.493,1.554,2.186,4.517),(2.209,1.801,1.991,5.25),(2.836,1.956,1.894,5.672),(3.47,2.016,1.817,5.922),(4.91,1.989,1.777,6.021),(23.75,1.989,1.777,6.021),(27.491,1.974,1.908,6.006),(29.825,1.86,2.221,5.932),(31.794,1.636,2.792,5.79),(34.441,1.017,3.477,5.348),(36.594,.47,4.138,4.994),(37.44,.236,4.417,4.877)])
  self.fn=PchipInterpolator(v[:,0],v[:,1:],axis=0)
  self.S=lambda y:tuple(float(a) for a in self.fn(y))
  def p(y,u):
   r,b,t=self.S(y)
   return (r*cos(u),y,(b+t)*.5+(t-b)*.5*sin(u))
  stations=np.r_[np.linspace(0,.472,10,endpoint=False), np.linspace(.472,4.91,22,endpoint=False),np.linspace(4.91,23.75,13,endpoint=False),np.linspace(23.75,37.44,40)]
  for a,b in zip(stations,stations[1:]):
   for j in range(64):
    u=tau*j/64;v=u+tau/64
    m='porcelain'
    if sin(u+.031)<-.766 and a>.16:m='alum'
    if a>26.11 and sin(u)<min(.833,(a-30)*.32) and sin(u)>min(.721,(a-30)*.32)-.127:m='lacquer'
    self.Q(m,p(a,u),p(b,u),p(b,v),p(a,v))
  self.T('steel',(0,37.39,4.646),(0,37.564,4.676),.232,24,.203)
  self.T('rubber',(0,37.56,4.676),(0,37.569,4.676),.166,24)
  for y in [.866,1.668,4.802,26.881,32.57]:
   self.L('silver',[p(y,tau*j/64)for j in range(65)],.014)
  # Crown aerials and small fairings.
  for y in (6.66,22.84,27.583):
   z=self.S(y)[2]
   self.T('white',(0,y,z-.035),(0,y+.099,z+.234),.052,6,.026)
  for y in [6.937,19.352]:
   z=self.S(y)[2]
   self.T('chrome',(0,y,z-.02),(0,y,z+.043),.095,14)
   self.T('red',(0,y,z+.041),(0,y,z+.128),.06,14,.038)
  for a,b,c,d in [(0,16.43,1.953,(2.416,5.524,.629)),(0,13.245,2.051,(2.33,2.666,.659)),(0,21.119,2.009,(2.001,3.215,.45))]:
   ell('silver',self.P(a,b,c),*d,29,14,self.r,0)
 def side(self,s,y,z,bias):
  w,b,t=self.S(y)
  return s*(w*sqrt(max(.01,1-((2*z-b-t)/(t-b))**2))+bias),y,z
 def cabin(self):
  layer('02 • Cockpit and cabin',0)
  for s in [-1,1]:
   # Windshield with four raked panes, projected directly onto the compound nose.
   for pts in [
    [(.058,1.407),(.946,1.783),(1.096,2.44),(.059,2.187)],
    [(.984,1.809),(1.394,2.254),(1.456,2.754),(1.131,2.472)],
    [(1.421,2.297),(1.597,2.828),(1.575,3.097),(1.475,2.807)]]:
    def windshield(x,y,off=.039):
     R,l,h=self.S(y)
     return x*s,y,(h+l)*.5+sqrt(1-(x/R)**2)*(h-l)*.5+off
    row=[]
    for t in range(9):
     i=t/8
     a=mix(pts[0],pts[1],i);b=mix(pts[3],pts[2],i)
     prev=None
     for j in range(9):
      p=windshield(*mix(a,b,j/8))
      if t and j:self.Q('ink',row[j-1],prev,p,row[j])
      prev=p
      if j==0:v=[]
      v.append(p)
     row=v
    for a,b in zip(pts,pts[1:]+pts[:1]):self.L('trim',[windshield(*mix(a,b,j/7),.053) for j in range(8)],.027)
   def rounded(y,z,w,h,r,thick):
    pts=[]
    for i,(u,v)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
     for j in range(5):
      a=j*pi/8+i*pi/2
      pts.append(self.side(s,y+u*(w/2-r)+r*cos(a),z+v*(h/2-r)+r*sin(a),thick))
    return pts+[pts[0]]
   def window(y,z,w=.281,h=.383):
    for m,k,offset in [('alum',1.22,.011),('trim',1.108,.017),('blackglass',1.,.023)]:
     p=rounded(y,z,w*k,h*k,w*.443*k,offset)
     for a,b in zip(p,p[1:]):face(m,[self.P(*a),self.P(*b),self.P(*self.side(s,y,z,offset+.006))],l=0)
    self.L('steel',[self.side(s,y+u,z+.084,.035)for u in [-w*.432,0,w*.432]],.008)
   for i in range(44):
    y=5.014+i*.534
    if y<FRONT_DOOR+.73 or abs(y-14.855)<1.159 or i in (1,20,34):continue
    window(y,4.611)
   for y,h,z in [(FRONT_DOOR,1.866,3.449),(14.43,1.215,3.776),(15.28,1.215,3.776),(29.53,1.906,3.454)]:
    w=.81 if h>1.5 else .653
    for m,a,v in [('greyblue',.026,.052),('white',.038,0)]:
     self.L(m,rounded(y,z+h/2,w+v,h+v,.116,a),.028 if m=='greyblue' else .019)
    window(y,z+1.071 if h>1.5 else z+.801,.187,.232)
    t=y-.197
    self.L('steel',[self.side(s,t,z+.738,.049),self.side(s,t+.216,z+.738,.049)],.047)
    self.L('lacquer',[self.side(s,t,z+.831,.054),self.side(s,t+.217,z+.832,.054)],.016)
    self.L('gold',[self.side(s,y-w*.498,z,.042),self.side(s,y+w*.499,z,.042)],.032)
   # Thin red and gold sweep climbing the aft body.
   for j,m in enumerate(['lacquer','gold']):
    for i in range(79):
     def band(k,z):
      y=3.976+.39*k
      h=2.834+.032*sin(k*.169)+2.039*max(0,(y-21.436)/13.74)**2+j*.139
      return self.side(s,y,h+z,.025)
     d=.113 if j==0 else .037
     self.Q(m,band(i,0),band(i+1,0),band(i+1,d),band(i,d))
   for y,t,w,h,m,f in [(8.849,'锦 江 航 空',4.915,.564,'lacquer','simhei'),(15.31,'JINJIANG AIR',7.698,.459,'lacquer','arialbd'),(26.797,'B-CT01',2.113,.329,'ink','arialbd')]:
    # Make lettering follow the fuselage instead of floating a flat sign over the rounded skin.
    o=self.P(0,y,5.218 if y<20 else 3.714)
    z=5.218 if y<20 else 3.714
    tag='Aircraft face '+str(s)+' '+t;layer(tag,0)
    letters(t,o,w,h,m,self.r+s*pi/2,0,f=f,dep=.008)
    for (group,part,m1,l,n),arr in V.items():
     if group!='Display-Stand-'+str(self.n) or part!=tag:continue
     vs=np.frombuffer(arr,dtype='f').reshape(-1,5)
     u,v=axis(self.r);XYZ=vs[:,:3]-np.array(self.o)
     Y=XYZ@np.array(v)
     radius,B,T=self.fn(Y).T
     X=radius*np.sqrt(np.maximum(.001,1-((XYZ[:,2]*2-B-T)/(T-B))**2))
     vs[:,:3]+=s*(X+.027)[:,None]*np.array(u)
    layer('02 • Cockpit and cabin',0)
 def lifting_surfaces(self):
  layer('03 • Swept wing and winglets',0)
  # Upper surface, lower skin and sharp trailing edge share the same stations.
  for s in (-1,1):
   def wing(stations,vertical=False):
    rows=[]
    for x,lead,L,z,H in stations:
     def A(t,k):
      a=t*L
      b=5*H*(.2969*sqrt(t)-.126*t-.3516*t*t+.2843*t**3-.1036*t**4)
      return (s*(x+k*b if vertical else x),lead+a,z if vertical else z+k*b-.034*a)
     rows.append([[A((1-cos(pi*j/18))*.5,k)for j in range(19)]for k in [-1,1]])
    for j,(P,Q) in enumerate(zip(rows,rows[1:])):
     for k in range(2):
      for i in range(18):
       self.Q(('lacquer' if vertical or (j>=4 and stations[0][2]>7) else 'steel' if i<=2 else 'alum' if i<14 else 'white'),P[k][i],P[k][i+1],Q[k][i+1],Q[k][i])
     for i in ([3,11,14,16] if not vertical else [12]):
      self.L('greyblue',[P[1][i],Q[1][i]],.018)
     for k in range(2):
      self.L('silver',P[k],.012)
    return rows
   wing([(1.589,11.409,8.821,2.974,.994),(5.775,13.533,6.427,3.236,.683),(8.251,14.698,4.944,3.495,.554),(14.988,17.826,2.076,4.21,.249),(16.985,18.813,1.621,4.614,.172),(17.63,19.444,1.29,5.431,.116),(17.91,20.29,.514,6.812,.073)])
   wing([(1.014,30.117,5.215,4.569,.459),(3.534,31.77,3.918,4.9,.374),(6.221,33.452,2.283,5.274,.221)])
   for x,y,z,h in [(4.535,18.699,2.564,2.239),(8.591,18.676,3.004,1.735),(12.716,18.926,3.634,1.289)]:
    ell('pearl',self.P(s*x,y,z),.157,h,.193,13,10,self.r,l=0)
   self.T('red' if s>0 else 'green',(s*16.875,18.809,4.53),(s*17.132,18.967,4.711),.081,8)
  wing([(0,28.98,7.05,5.342,.921),(0,30.589,5.782,6.29,.794),(0,33.419,3.39,10.981,.36),(0,34.361,2.534,11.813,.182)],True)
  for s in (-1,1):
   # Original white crane mark on the vertical tail.
   for j in range(3):
    pts=[]
    for k in range(22):
     v=k/21
     pts.append((s*(.31-.138*v),32.405+3.079*v+.252*j,8.57+1.343*v+.519*sin(v*4.813)-.391*j))
    self.L('white',pts,.131,.179)
 def gear(self):
  layer('04 • Struts, brakes, steering and tyres',0)
  for x,y,r,d in [(0,NOSE_GEAR,.373,.263),(-3.798,17.71,.568,.421),(3.798,17.71,.568,.421)]:
   s=-1 if x<0 else 1
   top=2.934 if x else 1.896
   self.T('brushed',(x,y,r),(x,y,top),.112,13)
   self.T('alum',(x,y,1.128),(x,y,top),.142,13)
   self.T('chrome',(x-.535,y,r),(x+.535,y,r),.122,10)
   self.T('grey',(x,y,.714),(x-.244*s,y+.178,1.271),.061,8)
   self.T('grey',(x-.244*s,y+.178,1.271),(x,y,1.806),.061,8)
   for k in (-1,1):
    X=x+k*d*.838
    for j in range(7):
     def p(v):return (X+d*(v/7-.5),y,r),r*(.882+.118*sin(v/7*pi)**.511)
     u,w=p(j);v,t=p(j+1)
     self.T('wheel' if j%2==0 else 'rubber',u,v,w,28,t,caps=j in (0,6))
    for m,a,b,scale in [('steel',.456,.544,.544),('greyblue',.55,.57,.418),('alum',.559,.589,.314),('silver',.579,.643,.157)]:
     self.T(m,(X+k*d*a,y,r),(X+k*d*b,y,r),scale*r,19)
    for j in range(10):
     h=tau*j/10
     self.T('dark',(X+k*d*.574,y+r*.38*cos(h),r+r*.38*sin(h)),(X+k*d*.586,y+r*.38*cos(h),r+r*.38*sin(h)),.039,6)
   if x:
    self.T('alum',(x,y,1.191),(x-1.142*s,y,2.798),.099,8)
    self.B('silver',x+.626*s,y,1.892,.149,1.067,1.433)
   else:
    for j in (-1,1):self.B('white',.304*j,y-.151,1.607,.059,.774,.688)
    self.T('chrome',(x,y-.111,1.189),(x,y-.189,1.189),.148,11)
    self.T('ivory',(x,y-.19,1.189),(x,y-.203,1.189),.12,11)
 def engines(self):
  layer('05 • Turbofan inlets and pylons',0)
  for s in (-1,1):
   x=s*5.758;y=11.376;z=1.828
   def p(k,r,h):return (x+r*cos(h),y+k,z+r*sin(h))
   self.B('silver',x,14.643,2.756,.757,3.114,1.161)
   for col,a,b,r1,r2 in [('rubber',.057,.591,.905,.887),('trim',.579,.694,.887,.883),('chrome',.06,-.064,.916,.999),('steel',-.064,.077,.999,1.101),('alum',.077,.394,1.101,1.14),('white',.394,.536,1.14,1.153),('lacquer',.536,2.43,1.153,1.144),('red',2.43,2.511,1.144,1.141),('lacquer',2.511,2.797,1.141,1.117),('steel',2.797,3.037,1.117,.998),('ink',3.033,3.042,.997,.638),('greyblue',3.043,3.521,.661,.581),('chrome',3.522,3.631,.581,.508),('dark',3.628,4.242,.508,.071)]:
    for j in range(44):
     a0=tau*j/44;a1=tau*(j+1)/44
     self.Q(col,p(a,r1,a0),p(a,r1,a1),p(b,r2,a1),p(b,r2,a0))
   self.T('rubber',(x,y+.742,z),(x,y+.83,z),.919,39)
   for j in range(24):
    u=tau*j/24
    self.Q('greyblue',p(.43,.207,u),p(.482,.872,u+.293),p(.687,.87,u+.569),p(.581,.199,u+.343))
    self.L('steel',[p(.43,.207,u),p(.482,.872,u+.293)],.009)
   self.T('rubber',(x,y+.128,z),(x,y+.417,z),.021,26,.236)
   self.T('dark',(x,y+.417,z),(x,y+.66,z),.236,26,.264)
   self.L('ivory',[p(.13+j*.006,.021+j*.0043,.149*j) for j in range(48)],.022)
if __name__=='__main__':
 FitPlane(109)
 dump('work/fitplane.pkl')

