"""Satellite hall rotated reference frame. Approximate inner dimensions and fit-out."""
from math import pi,cos,sin
o=(481.4,-1802.9)
r=44.45*pi/180
def world(x,y,z=0):return (o[0]+cos(r)*x-sin(r)*y,o[1]+sin(r)*x+cos(r)*y,z)
gates=[(50+i,(i-3)*18.4) for i in range(7)]
plan=[(-67.88,-1),(-44.7,-24.613),(44.7,-24.613),(67.88,-1),(67.88,20.3),(-67.88,20.3)]
roof=[(-71.46,-1.5),(-45.03,-27.12),(44.34,-26.81),(71.04,-1.1),(71.35,27.21),(-71.46,27.21)]
def lights():
 for i in range(-5,6):
  for y in (-12,-2.3,7.4,16.44,24.12):
   if abs(i)>4 and y<0:continue
   yield (*world(i*12,y,4.23),17 if y<21 else 13)
def routes():
 for n,x in gates:
  yield 'Satellite '+str(n),[world(a,b,.18) for a,b in [(-69.42,8.88),(-64,8.88),(x,8.88),(x,12.15),(x,20.3),(x,24.75)]]
 yield 'Satellite shopping',[world(a,b,.18) for a,b in [(-63,8.88),(-9.2,8.88),(-9.2,-15.21),(0,-15.21),(0,-18.97)]]

