"""Parked cars at departures. Mobile vehicles are in drive_geo."""
from core import *
from vehicle import sedan
def parked():
 from flow import ENTRY
 for T in [1,2]:
  x,z=(142,6.314) if T==1 else (256,8.414)
  asset('T%d-Forecourt'%T,1)
  layer('Stopped taxis and pickups',0)
  for idx,(_,y) in enumerate(ENTRY[T]):
   for j,dy in enumerate([-15.47,-7.7,9.3,16.35]):
    if j==3 and T==2 and idx in [0,2,4]:continue
    cab=(idx+j)%3!=1
    sedan((x,y+dy,z),-pi/2,cab,j==1,'taxi' if cab else ('car' if j%2==1 else 'dark'))
  # Upright planted seam along T1 curb, similar to the February reopening exterior.
  if T==1:
   for y in range(1258,1572,7):
    box('concrete',(151.25,y,6.67),.75,6.94,.58)
    for j in range(4):
     ell(['pine','leaf','grass2'][(y+j)%3],(151.22,y-2.43+1.61*j,7.23),.546,.97,.49+.12*sin(j+y),7,4)
     if j%2==0:ell('wine',(151.31,y-2.43+1.61*j,7.63),.36,.57,.214,6,4)
  for _,y in ENTRY[T]:
   for k in (0,1):
    for i in range(3):
     X=(131 if T==1 else 245)+4.24+i*.074
     box('gold',(X,y+(5.93 if k else -5.93),z+.166),.043,1.578,.024)

