"""Concourse vaults, glazed end screens, external catwalks and public gallery trusses."""
from core import *
from terminal import wall
from gateplan import gaps,clear
def shell(name,x0,x1,y,T,ext=False):
 w=21 if T==2 else 17.5;h=8.4 if T==2 else 6.3
 north=T==1
 edge=11.85 if north else 13.66
 if not north and not ext:x0=-65.8
 if name=='T2-E':x1=145.
 if name=='T2-D':x1=167.5
 length=x1-x0;n=round(length/(13.45 if not north else 10.95))
 step=length/n
 def flare(x):
  if north:return 0.
  return (1-min(1,max(0,(x-x0 if not ext else x1-x)/61)))**1.38
 def width(x):return w+flare(x)*(2.65 if ext else 8.8)
 def height(x,u):
  u=max(-1.,min(1.,u))
  shape=(sqrt(1-.885*u*u)-sqrt(.115))/(1-sqrt(.115))
  return edge+flare(x)*.48+shape*((5.9 if north else 8.9)+flare(x)*3.19)
 def cy(x):return y+(1.5*max(0,(x-x1+step)/step) if name=='T2-F' else 0.)
 def p(x,u,d=0):return (x,cy(x)+u*(width(x)+1.12),height(x,u)+d)
 layer('Segmental shell',2)
 m=9 if not north else 8
 for i in range(n):
  a=x0+step*i;b=a+step
  # Standing seams, light slots, nested edge caps and a recessed underside
  for j in range(-m,m):
   u=j/m;v=(j+1)/m
   A,B,C,D=p(a,u),p(b,u),p(b,v),p(a,v)
   if north and j in [-1,0]:
    r=p((a+b)*.5,0);o=p((a+b)*.5,v if j>=0 else u)
    face('roof',(A,B,r) if j<0 else (C,D,r))
    if j<0:
     face('diffuser',(A,r,D));face('diffuser',(B,C,r))
    else:
     face('diffuser',(A,r,D));face('diffuser',(r,B,C))
    for f in (A,B,C,D):beam('alum',r,f,.126,l=0)
   else:
    if north:
     quad('bronzeroof',A,B,C,D)
    else:
     y0=a+.5*(1+cos(pi*(u+v)*.5))+.35
     inset=mix(A,B,(y0-a)/step);inset2=mix(D,C,(y0-a)/step)
     quad('zinc',inset,B,C,inset2)
     quad('sky',A,inset,inset2,D)
     beam('pearl',inset,inset2,.19,.32,1)
     for k in (0,.5):beam('alum',mix(A,D,k),mix(inset,inset2,k),.086,l=0)
     if j%2==0:
      for k in (.3,.72):
       o=mix(mix(A,D,k),mix(inset,inset2,k),.31)
       box('pearl',add(o,(0,0,.21)),.79,.55,.33,l=0)
    a1,b1,c1,d1=[add(x,(0,0,-.51)) for x in (A,B,C,D)]
    start1,start2=(a1,d1) if north else (add(inset,(0,0,-.51)),add(inset2,(0,0,-.51)))
    quad('soffit',start2,c1,b1,start1,l=0)
   # Triangular truss network under the vault
   beam('alum',A,D,.31,.39,1)
   e,f=add(A,(0,0,-.86)),add(D,(0,0,-.86))
   beam('white',e,f,.136,l=0)
   F=mix(add(B,(0,0,-.86)),add(C,(0,0,-.86)),.5)
   if north:
    # Compact diamond webs under four strips of skylights, spanning between the
    # deep transverse ribs. The two tangents of each diamond meet at its lower chord.
    dz=.684
    N=4
    for t in range(N):
     u0=t/N;u1=(t+1)/N
     a0=add(e,(u0*step,0,0));a1=add(e,(u1*step,0,0))
     b0=add(f,(u0*step,0,0));b1=add(f,(u1*step,0,0))
     c=add(mix(a0,b1,.5),(0,0,-dz))
     for h0 in (a0,b0,a1,b1):beam('white' if j in [-1,0] else 'alum',h0,c,.105 if j in [-1,0] else .076,l=0)
     if j<7:beam('silver',c,add(mix(b0,b1,.5),(0,(w+1.12)*.5/m,.5*(height(a,v+1/m)-height(a,v))-dz)),.073,l=0)
     if t and j%3==0:beam('silver',a0,b0,.068,l=0)
    beam('silver',e,add(e,(step,0,0)),.085,l=0)
    beam('alum',add(mix(e,f,.5),(0,0,-dz)),add(mix(e,f,.5),(step,0,-dz)),.092,l=0)
   else:
    beam('alum',e,F,.108,l=0);beam('alum',f,F,.108,l=0)
    beam('steel',e,add(B,(0,0,-.86)),.091,l=-1)
   if j in (-6,5,-3,2):
    for k in range(4):
     x=a+(k+.36)*step/4
     beam('lamp',p(x,u,-.995),p(x+1.66,u,-.995),.117,l=0)
   if not north and j%2==0:
    t=add(mix(e,f,.5),(0,0,-.74))
    for k in [e,f,F]:beam('silver',t,k,.085,l=-1)
  for s in [-1,1]:
   a=x0+step*i;b=a+step
   # Clip only the side facing a cross-passage. The outside wall stays continuous.
   if north and b>54.11:continue
   if not north:
    if ext and s>0:a=max(a,167.5)
    if not ext and (name=='T2-E' or (name=='T2-F' and s>0) or (name=='T2-D' and s<0)):b=min(b,126.5)
    if b-a<.001:continue
   ya=cy(a)+s*width(a);yb=cy(b)+s*width(b)
   ta=height(a,s)+.32;tb=height(b,s)+.32
   frame=(a,ya,h);finish=(b,yb,h)
   g=gaps((a,ya),(b,yb))+([(62,91,4.23)] if name=='T2-D' and s==1 else [])
   wall((a,ya),(b,yb),h,lambda x,y:height(x,s)+.32,2.48,'faGlass',openings=g)
   for mt,j,k,dep in [('brushed',h-.36,h-.36,.61),('trim',h-.168,h-.168,.26),('pearl',ta-.13,tb-.13,.65),('steel',ta-.58,tb-.58,.22)]:
    beam(mt,(a,ya,j),(b,yb,k),1.02,dep,1)
   for j in range(5):
    o=mix(frame,finish,j/5);x=o[0]
    if clear(x,g):beam('silver',o,(*o[:2],height(x,s)),.113,l=0)
   if clear(a,g,.62):
    c=(a,ya-s*.44,h)
    cyl('alum',*c,ta-h,.264,10,l=1)
    for k in (-1,1):
     beam('silver',add(c,(0,0,.31)),(a+k*1.63,ya-s*.44,ta-.41),.108,l=0)
    head=1.7
    if name=='T1-A' and ((s>0 and (-132<a<-84 or -25<a<-3)) or (s<0 and -113<a<-86)):head=4.247
    beam('silver',(a,ya-s*.44,h+head),p(a,s*.6,-1),.162,l=0)
   beam('pearl',p(a,s,-.2),p(b,s,-.2),.69,.85,1)
   # Clerestory shadow line and rainwater downpipes
   beam('frame',p(a,s,-.69),p(b,s,-.69),.31,.132,0)
   if i%2==0:beam('alum',(a,ya+s*.22,.31),(a,ya+s*.22,h-.6),.22,l=0)
 if name in ('T2-E','T2-D'):
  # Terminate the arch against the hall or the flat-topped side glazing.
  for j in range(-m,m):
   a,b=p(x1,j/m),p(x1,(j+1)/m)
   low=13.1 if name=='T2-E' else 13.32
   quad('faGlass',(*a[:2],low),(*b[:2],low),b,a,l=2)
   beam('alum',a,b,.24,.27,1)
   beam('frame',(*a[:2],low),a,.095,l=1)
 # Glazed end with a recessed arch and fins facing aircraft
 xe=x1 if ext else x0;sg=1 if ext else -1
 layer('End window and reveal',1)
 def P(u,dx=0,d=0):
  return xe+sg*dx,y+(width(xe)+1.12)*u,height(xe,u)+d
 dep=3.69 if not north else 1.7
 W=width(xe)+1.12
 for j in range(-m,m):
  u=j/m;v=(j+1)/m
  a,b=P(u),P(v);A,B=P(u,dep),P(v,dep)
  z0=h-.42
  c,d=P(u,dep,-1.13),P(v,dep,-1.13)
  quad('zinc',a,b,B,A,l=2);quad('brushed',A,B,d,c,l=2)
  quad('soffit',c,d,P(v,0,-1.13),P(u,0,-1.13),l=0)
  beam('alum',A,B,.31,.24,1);beam('steel',c,d,.24,.18,1)
  aa=(xe,a[1],z0);bb=(xe,b[1],z0)
  g=gaps(aa,bb)
  if g:wall(aa[:2],bb[:2],z0,lambda X,Y:height(xe,(Y-y)/W),3,'faGlass',False,[(m,k,l+.42) for m,k,l in g])
  else:quad('faGlass',aa,bb,b,a,l=2)
  if clear(a[1],g):beam('alum',aa,a,.24,.37,1)
  for z in np.arange(h+(4.12 if g else 2.),min(a[2],b[2])-.29,2.12):
   beam('frame',(xe,a[1],z),(xe,b[1],z),.102,.132,0)
  if j%3==0 and clear(a[1],g,.53):beam('pearl',(xe-sg*.62,a[1],h),(xe-sg*.62,a[1],a[2]-.57),.51,.57,1)
  if not g:beam('alum',aa,bb,1.83,.93,1)
  if not north:
   beam('silver',P(u,1.19,.22),P(v,1.19,.22),.17,l=0)
   box('white',P(u,1.23,.36),.88,.61,.31,l=0)
 for s in [-1,1]:
  beam('silver',P(s),P(s,dep),.62,1.2,1)
  beam('pearl',(xe,y+s*(W-.47),h-.44),P(s),.85,l=1)
 # Close the additional fan-shaped floor beyond the regular bays.
 for a,b in [(x0+step*i,x0+step*(i+1)) for i in range(n)]:
  for s in [-1,1]:
   if max(width(a),width(b))>w+.03:
    quad('marble',(a,y+s*w,h),(a,y+s*width(a),h),(b,y+s*width(b),h),(b,y+s*w,h),l=1)
 return x0
