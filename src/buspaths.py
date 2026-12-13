"""T1 commercial guide, 25 Feb 2025, L1 S1/S4/S6/S7; C remote CR-F-1E letting sheet.
The landmark sides and door ordering follow the map, coordinates and clearances are model estimates."""
from math import pi,cos,sin
UPPER={'B':(-52.02,1410.25,0.,True),'C':(45.866,1114.88,pi,True)}
# Side is the sign of the outward-facing Y axis. No join between arrivals and departures downstairs.
BAYS={22:(-44.581,1432.463,1),23:(-59.003,1432.455,1),24:(-51.288,1397.099,-1),
      25:(11.384,1136.989,1),26:(19.275,1102.20,-1)}
def aisle(n):
 x,y,d=BAYS[n]
 return [(x,y-d*u,.054) for u in (5.88,3.867,1.053,.18,-1.755,-2.827)]
def routes():
 R={}
 for n,(x,y,s) in BAYS.items():
  b=n<25
  a,v,r,_=UPPER['B' if b else 'C']
  j=1 if b else -1
  for i in (-1,1):
   u=v+i*1.09
   if b:pre=[(-52.95,1414.5,6.3),(-53.794,1414.5,6.3)]
   else:pre=[(47.67,1120,6.3)]
   pts=pre+[(a-1.774*j,u,6.3),(a,u,6.3),(a+11.592*j,u,.032)]
   if b:
    pts+=[(-39.12,u,.045),(-39.12,1404.64 if n==24 else 1416.82,.045)]
    if n==24:pts+=[(x,1404.64,.045)]
    else:pts+=[(x,1416.82,.045)]
   else:
    pts += [(32.518,u,.046),(32.518,1109.107 if n==26 else 1112.135,.045)]
    if n==26:pts += [(x,1109.107,.046)]
    else:pts += [(11.384,1112.135,.046)]
   R['T1 remote %s %s'%(n,'L' if i<0 else 'R')]=pts+aisle(n)
 return R

