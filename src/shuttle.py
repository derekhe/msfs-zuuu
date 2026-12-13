"""Lower transfer room by 154 and the apron shuttle stop.
The transfer to 50–56 is referenced in the January 2020 CTU opening coverage.
The footprint and fixtures here are a model interpretation.
"""
from core import *
from terminal import wall
from precinct import glows
def link154():
 asset('T2-Base',2)
 layer('154 | Satellite shuttle landing',1)
 x0,x1=120.593,133.478;y0,y1=282.707,306.987
 z=4.488
 openings=[(290.36,293.76,2.778),(299.973,303.373,2.778)]
 def B(m,x,y,z,w,d,h,l=0):box(m,(x,y,z),w,d,h,l=l)
 def L(m,a,b,w,h=None,l=0):beam(m,a,b,w,h,l)
 # Shallow glass lobby projecting beyond the ground floor, with an airside weather canopy.
 left=rect(x0,y0,x1,y1);stub=rect(127.42,270.43,132.86,285.374)
 floor=left.union(stub)
 flat('jade',floor,.042,1)
 flat('walkdeck',floor.union(rect(116.41,289.07,x0+.297,304.465)),.052,1)
 B('concrete',123.178,294.824,-.264,5.173,24.28,.55,1)
 B('porcelain',130.186,270.301,3.72,5.352,.294,8.45,1)
 for a in [127.405,132.859]:
  B('porcelain',a,276.49,3.71,.148,12.41,8.59,1)
  for m,h in [('brushed',.153),('bronze',1.056),('lamp',4.707),('alum',7.725)]:
   B(m,a,276.545,h,.231,12.32,.134,0)
  for j in range(7):B('brushed',a,270.66+1.973*j,3.94,.184,.069,7.958)
  panel('Peaks' if a<130 else 'wings',(a+(.142 if a<130 else -.142),279.43,2.241),5.34,1.894,pi/2 if a<130 else -pi/2,.089,0)
 wall((x0,y0),(x0,y1),.045,z,1.694,'faGlass',openings=openings)
 wall((x0,y0),(127.45,y0),.035,z,1.652,'faGlass')
 wall((x0,y1),(x1,y1),.035,z,1.653,'faGlass')
 B('porcelain',130.27,y1,2.276,6.725,.225,4.547,1)
 # At the lobby end, soffit remains clear of both escalators.
 ceiling=left.difference(stub)
 flat('soffit',ceiling,z,1)
 B('frame',123.328,294.85,4.822,6.015,24.73,.669,1)
 B('zinc',123.328,294.85,5.19,6.12,24.795,.118,1)
 B('workshop',125.912,294.85,6.357,.163,24.44,2.938,1)
 for yy in [282.92,287.61,296.833,305.814]:
  B('brushed',120.816,yy,2.284,.261,.253,4.57,1)
  B('trim',120.816,yy,.365,.32,.31,.73)
 for a in [122.81,125.19,127.45,130.03,132.21]:
  end=285.624 if 127.39<a<132.874 else y0+.271
  area=(306.62+end)*.5;d=306.62-end
  B('trim',a,area,4.366,.177,d,.133)
  for j in range(5):B('cool',a,end+d*(j+.5)/5,4.297,.13,d/5-.189,.066)
  for b in (-1,1):B('silver',a+.142*b,area,4.417,.043,d,.086)
 for yy in (288.52,297.52,303.41):
  glows((126.719,yy,4.138),18)
  B('bronze',127.13,yy,.052,12.52,.037,.007)
  B('brushed',127.13,yy,4.426,12.5,.054,.071)
 # Upper and lower wayfinding signs are through-mounted and visible approaching either side.
 panel('satdoor',(130.14,269.194,12.574),4.193,.767,0,.153,0,two=True)
 panel('satdoor',(130.14,288.113,3.286),3.72,.827,0,.14,0,two=True)
 for x in (128.617,131.574):B('steel',x,288.11,4.007,.052,.053,.699)
 panel('satbus',(130.272,y1-.171,3.151),4.61,.941,0,.113,0)
 panel('Lake',(133.387,298.06,2.25),6.365,2.43,-pi/2,.094,0)
 # Soft seating for passengers waiting for the transfer.
 from gallery import seat
 for yy in (290.,296.619,303.43):
  seat((132.457,yy,.048),-pi/2,3,'leather')
 for yy in [285.,296.71,305.187]:
  B('ink',121.872,yy,.693,.602,.864,1.319)
  B('alum',121.872,yy,1.36,.722,.908,.063)
  B('frame',121.754,yy,1.891,.163,.664,1.037)
  panel('out2',(121.851,yy,1.91),.608,.831,pi/2,.045,0)
 for yy in (292.06,301.671):
  for side in [-1,1]:
   u=yy+side*1.664
   B('steel',x0+.029,u,1.492,.289,.165,2.904)
   B('shop',x0+.192,yy+2.301*side,1.35,.033,1.385,2.601,1)
   B('honey',x0+.251,yy+2.301*side,1.06,.069,1.391,.106)
   B('chrome',x0+.271,yy+1.72*side,1.19,.074,.078,.62)
   v=yy+side*1.208
   for j in range(4):
    X=121.64+j*1.738
    cyl('chrome',X,v,.052,.949,.043,7,l=0)
    cyl('frame',X,v,.041,.061,.208,9,l=0)
    if j:B('gateblue',X-.87,v,.896,1.752,.066,.116)
  B('brushed',x0+.026,yy,2.888,.36,3.593,.319,1)
  B('mint',x0+.228,yy,2.903,.07,.647,.178)
  B('carpet',120.914,yy,.052,1.178,3.164,.018)
  panel('satbus' if yy<296 else 'satdoor',(120.86,yy,3.643),3.851,.816,pi/2,.148,0,two=True)
  # Coloured glass and stainless rail at each boarding bay.
  for side in [-1,1]:
   for j in (0,1,2):cyl('alum',117.663+j*1.218,yy+side*2.933,.056,.97,.056,7,l=0)
   B('chrome',118.897,yy+side*2.933,1.011,2.53,.083,.081)
   B('bal',118.897,yy+side*2.933,.541,2.447,.066,.821)
  for k in range(9):B('yellow',117.35,yy-1.58+.399*k,.077,.386,.083,.011)
 layer('154 | Shuttle canopy',1)
 B('slab',118.88,294.873,-.114,4.416,24.645,.366,1)
 B('brushed',117.42,294.78,4.979,6.866,25.224,.514,1)
 B('zinc',117.429,294.78,5.269,6.949,25.342,.134,1)
 for j in range(15):
  yy=282.418+j*1.762
  B('alum',117.381,yy,4.615,6.824,.118,.266,1)
  B('light',117.814,yy,4.449,4.344,.163,.058)
 for yy in [283.02,287.469,296.932,306.536]:
  cyl('pearl',117.63,yy,-.613,5.223,.192,12,l=1)
  for j in range(4):cyl('yellow' if j%2 else 'rubber',117.63,yy,.173+j*.211,.21,.212,12,l=0)
  for k in [-1,1]:L('brushed',(117.63,yy,3.084),(117.63+2.471*k,yy,4.565),.201,l=1)
 for yy in [292.06,301.671]:
  panel('satbus',(113.874,yy,4.773),4.176,.898,-pi/2,.156,0)
  glows((117.69,yy,4.147),13)
 # The curb is on the apron side of the jetway. Passenger vehicles use the outside lane.
 from coach import shuttle as bus
 layer('154 | Shuttle at kerb',0)
 bus((114.32,291.878,.071),pi/2)
 layer('154 | Shaded aisle',0)
 for j in range(15):
  y=283.54+j*1.513
  B('brushed',126.123,y,6.412,.244,.171,2.81)
 B('metalblue',119.76,294.817,5.349,1.167,24.63,.138)
 glows((130.162,280.218,7.59),19)
