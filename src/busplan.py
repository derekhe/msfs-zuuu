"""T1 commercial guide, 25 Feb 2025, L1 S1/S4/S6/S7; C remote CR-F-1E letting sheet.
The landmark sides and door ordering follow the map, coordinates and clearances are model estimates."""
from math import pi,cos,sin
from shapely.geometry import box
from shapely.ops import unary_union
from buspaths import UPPER,BAYS,aisle
B=box(-70.615,1397.101,-38.34,1432.459)
C=box(5.374,1102.20,50.903,1126.616).union(box(8.432,1126.5,14.199,1136.989))
# Replace opaque base cladding only where passengers need daylight. A transom closes the head.
GLASS=[(-70.615,-38.34,1397.101),(-70.615,-38.34,1432.459),(5.374,35.0,1102.20),(8.432,14.199,1136.989)]
CUT=unary_union([box(a,v-.829,b,v+.83) for a,b,v in GLASS])

# Independent glass cuts for E/F/G. Intersections with the 3D plinth only.
from t2buspaths import UPPER2,BAYS2,aisle2
CUT2=unary_union([box(3.26,356.96,53.63,359.16),box(3.26,397.8,53.63,400.25),
                  box(-6.711,-20.76,50.06,-19.33),box(-6.711,21.11,50.06,22.974),
                  box(201.273,-21.155,382.65,-18.462),box(377.984,-20.864,390.863,22.873)])

