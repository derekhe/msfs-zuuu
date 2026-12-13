"""T2 L1 commercial guide. Door sequence is documented. Dimensions are scenery design values."""
from math import pi
UPPER2={'E':(73.316,373.089,pi,True),'F':(73.316,-5.55,pi,True),'G':(174.316,-4.51,0.,True),'G2':(331.644,-4.51,0.,True)}
# Axis designation for an apron-facing service gate: +1 north, -1 south, +2 east.
BAYS2={32:(34.482,398.74,1),33:(7.472,398.74,1),34:(10.117,358.30,-1),35:(34.51,358.30,-1),
       36:(34.624,22.06,1),37:(20.418,-19.99,-1),38:(45.921,-19.99,-1),
       39:(213.826,-20.13,-1),40:(265.472,-20.13,-1),41:(311.713,-20.13,-1),
       42:(382.03,-15.389,2),43:(382.03,-2.819,2),44:(382.03,5.265,2),45:(382.03,17.594,2)}
def aisle2(n):
 x,y,d=BAYS2[n]
 return [(x-u*(d==2),y-u*(0 if d==2 else d),.056)for u in [6.614,5.63,4.274,3.277,1.265,.18,-1.884,-3.229]]
def routes2():
 r={}
 for n,(x,y,d) in BAYS2.items():
  g='E' if n<36 else 'F' if n<39 else 'G' if n<42 else 'G2'
  a,v,rot,_=UPPER2[g]
  z=8.4;u=1 if rot==0 else -1
  for k in (-1,1):
   p=v+k*1.09
   h=[(a-u*1.91,v+5.97,z),(a-u*1.91,p,z),(a,p,z),(a+u*15.456,p,.044)]
   if u<0:
    main=378 if g=='E' else .15
    way=[(56.118,p,.054),(56.118,main,.054),(x,main,.054)]
   elif g=='G':
    way=[(197.814,p,.054),(197.814,1.18,.054),(x,1.18,.054)]
   else:
    way=[(349.563,p,.054),(349.563,1.18,.054),(371.332,1.18,.054),(371.332,y,.054)]
   r['T2 remote %s %s'%(n,'L' if k<0 else 'R')]=h+way+aisle2(n)
 # Meet at G's central aisle for connections, including the older 170 gates.
 r['G lower link']=[(197.814,1.18,.05),(371.332,1.18,.05)]
 return r

