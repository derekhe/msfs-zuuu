"""Generate the independent Community terrain correction for the installed 0.20.0."""
from pathlib import Path
import json
from xml.etree import ElementTree as ET
import grade
from exclusions import guid
from facility import coords,xml
def ll(x,y):
    q=coords((x,y))
    return float(q['lon']),float(q['lat'])
if __name__=='__main__':
    r=ET.Element('FSData',version='9.0')
    grade.emit(r,ll)
    node=r.find('Polygon')
    node.find("Attribute[@name='UniqueGUID']").set('value',guid('CTU_ZUUU_grade_0201'))
    print(grade.validate(r,json.loads(Path('data/export.json').read_bytes()),ll))
    xml(Path('work/Grade/PackageSources/scene/grade.xml'),r)

