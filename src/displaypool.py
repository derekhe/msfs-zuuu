"""Temporary Blender-only alignment proxies. Actual operations use simulator-managed vehicles."""
from core import *
from field import paint
from coach import shuttle
from groundservices import STOPS,stop
from shapely import LineString
from ramp import lines
def pool():
 data=json.loads(Path('data/services.json').read_bytes())
 asset('Display-Service',-1)
 layer('ASB1 | candidate vehicles at the actual service positions',-1)
 # The simulated buses use the aircraft-dependent service. Do not export these stationary meshes.
 for n in STOPS:
  key,q,h,_,_=stop(n)
  if n>=50 and n==53:continue
  shuttle((*q,.053),radians(90-h),True,route=n)
 asset('Field-Services',-1)
 layer('Edge of vehicle lane',-1)
 for kind,name,p in data['paint']:
  if kind=='EDGE_SERVICE_DASHED':
   for a,b in zip(p,p[1:]):dashes('paint',(*a,.067),(*b,.067),.153,1.676,1.719)
  else:paint('paint',p,.067,.153)
if __name__=='__main__':
 pool();dump('work/showpool.pkl')

