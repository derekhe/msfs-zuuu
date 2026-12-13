from core import *
from terminal import central_roof,wave_roof
from airside import airport
central_roof();wave_roof()
gates=airport()
json.dump(gates,open('data/gates.json','w'))
from transfer import passengers
passengers()
from field import build_field
build_field(gates)
from weather_field import draw as show_weather
show_weather()
from interior import terminals
terminals()
from shuttle import link154
link154()
from busroom import remote_rooms
remote_rooms()
from regional import t2_rooms
t2_rooms()
from campus import create
create()
from plazas import make as plazas
plazas()
from landside import city
city()
from detail import finish
finish()
from landmarks import banner_arch,arrivals
banner_arch();arrivals()
from apron import exterior,roof_trims,tower_skin
exterior(gates);roof_trims();tower_skin()
from curbtaxis import parked
parked()
from drive_geo import traffic
traffic()
from artwalk import gallery
from silk_gallery import silk
gallery();silk()
from peoplemover import build as walkways
walkways()
from satellite import build_satellite
build_satellite()
from walkmesh import walk_surfaces
walk_surfaces()
from retail import stores
Path('data/storefronts.json').write_text(json.dumps(stores,ensure_ascii=False,indent=1),encoding='utf8')
dump()



