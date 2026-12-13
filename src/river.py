"""A gallery of original ink landscapes and a stylised Anshun bridge panorama."""
import math,random
def murals(make,label,tx):
 R=random.Random(732)
 def scape(d,w,h,seed,bridge):
  def pt(x,y):return (int(x*w),int(y*h))
  def line(points,c,b=1):d.line([pt(*p) for p in points],fill=c,width=b,joint='curve')
  def rect(x,y,X,Y,c):d.rectangle([pt(x,y),pt(X,Y)],c)
  def dot(x,y,r,c):
   a,b=pt(x,y);d.ellipse((a-r,b-r,a+r,b+r),fill=c)
  def poly(seq,c):d.polygon([pt(*p) for p in seq],fill=c)
  def ripples(y,palette):
   for i in range(335):
    v=R.uniform(y,1);x=R.random()
    line([(x,v),(x+R.uniform(.013,.073),v)],R.choice(palette),R.choice([1,1,2,4]))
  c1=[(237,235,216),(222,231,224),(247,228,203),(245,235,211)][seed]
  c2=[(138,195,188),(162,208,233),(131,172,196),(204,181,156)][seed]
  for j in range(h):
   c=tuple(int(a+(b-a)*(1-j/h)**3) for a,b in zip(c1,c2));d.line((0,j,w,j),c)
  dot(.75,.21,int(min(w,h)*.092),'#eb8a59')
  for layer,c in enumerate((['#b5d2bf','#84aaa3','#6a9c8b','#286e72'],['#a2c5d9','#5885a1','#48758a','#315266'],['#e0b091','#c5957e','#837676','#39494c'],['#d0b086','#a77656','#806752','#3f5553'])[seed]):
   pts=[]
   for j in range(w//3+1):
    u=j*3/w;z=.599+layer*.105
    y=z-abs(.155*math.cos(u*6+layer*.883)+.062*math.cos(u*12+layer*2.215)+.058*math.cos(u*31+layer*2.792)+R.uniform(-.018,.018))
    pts.append((u,y-(0 if bridge else .121)))
   poly([(0,.95),*pts,(1,.95)],c)
   for j,(u,v) in enumerate(pts):
    if j%3==0:line([(u,v),(u+.025,v+.086*R.random())],R.choice(['#e8dfca',c,c]),1)
  rect(0,.7,1,1,'#377a88' if bridge else '#97b8b6')
  ripples(.715,[*(['#b1d4c9','#f4d09c','#609297'] if bridge else ['#d4ded5','#c7d7cf','#7b9994']),'#498089'])
  if bridge:
   for i in range(34):
    u=R.random();x=R.uniform(.023,.063);y=R.uniform(.278,.551)
    rect(u,y,u+x,.68,R.choice(['#526a82','#9f9a8f','#71758b','#567484']))
    for j in range(16):
     a=u+R.uniform(.001,x-.003);b=R.uniform(y,.59)
     rect(a,b,a+.003,b+.009,R.choice(['#aaccce','#fffac2','#f6bd6e']))
   for j in range(6):
    x=.118+j*.153
    poly([(x-.082,.67),*[(x+.078*math.cos(ang/18*math.pi),.756-.069*math.sin(ang/18*math.pi)) for ang in range(18,-1,-1)],(x+.081,.574),(x-.081,.574)],'#eed4a1')
    line([(x+.064*math.cos(k/17*math.pi),.754-.061*math.sin(k/17*math.pi)) for k in range(18)],'#845442',4)
   for j in range(37):
    x=.041+j*.0253;rect(x,.514,x+.004,.648,'#ce482b')
    dot(x+.006,.553,3,'#fcb535')
   for i,(x,y,k) in enumerate([(.5,.539,.48),(.274,.487,.129),(.729,.487,.129),(.503,.468,.112),(.503,.354,.069)]):
    if i>0:
     rect(x-k*.75,y-.137,x+k*.75,y+.043,'#883d26')
     for j in range(9):rect(x-k*.67+j*k*.152,y-.098,x-k*.613+j*k*.152,y+.016,'#ffce65')
    poly([(x-k,y-.065),(x-.69*k,y-.023),(x-k*.45,y-.124),(x+k*.45,y-.124),(x+k*.69,y-.023),(x+k,y-.065),(x+.82*k,y+.017),(x-.81*k,y+.017)],'#1c3044')
    line([(x-k,y-.065),(x-.81*k,y+.017),(x+.82*k,y+.017),(x+k,y-.065)],'#ffb238',3)
   rect(.025,.604,.977,.624,'#ffe4ac')
   rect(.023,.629,.978,.646,'#84281e')
   for i in range(9):
    x=i*.107+.08
    for j in range(24):
     y=R.uniform(.756,.997);a=x+R.uniform(-.026,.023)
     line([(a,y),(a+R.uniform(.003,.027),y)],R.choice(['#ffb335','#f77735','#f2bc6b']),2)
  else:
   for i in range(3):
    x=.08+i*.102;y=.84-i*.21
    line([(x-.02,.999),(x+.011,.723),(x-.035,.55),(x+.031,y-.17)],'#414740',3)
    for k in range(92):
     a=x+R.gauss(0,.077);b=y-.135+R.gauss(0,.052)
     dot(a,b,R.randint(1,5),R.choice((['#f9b09a','#fff2e2','#d86050'],['#b9bab0','#5f7a74','#354f47'],['#dc7539','#faad49','#992d23'],['#e6e0d1','#faf9ec','#6d655b'])[seed]))
   line([(.413,.842),(.5,.866),(.611,.836)],'#573021',4);line([(.55,.828),(.594,.751)],'#422e22',2)
   rect(.88,.79,.933,.878,'#bb3833')
  for i in range(300):
   x=R.randrange(w);y=R.randrange(h);d.point((x,y),fill='#d8d3b7')
 make('jinRiver',796,368,'#ffffee',lambda d,w,h:scape(d,w,h,1,True))
 for i in range(4):make('poem'+str(i),184,267,'#f1e0d4',lambda d,w,h:scape(d,w,h,i,False))
 def icon(d,w,h):
  d.ellipse((2,2,117,117),'#146849')
  tx(d,60,55,'↑',78,'#fffffb','zh')
 make('goUp',120,120,'#163327',icon)
 label('arttitle','川   蜀   画   廊','S I C H U A N     A R T','#342923','#fbe0b4',332,88)

