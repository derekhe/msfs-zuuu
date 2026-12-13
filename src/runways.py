"""Native MSFS pavement, visual lighting and runway references for ZUUU.
The package leaves radio navigation and instrument procedures to the simulator."""
from math import *
import xml.etree.ElementTree as ET
from standdata import shift,direction
def add_runways(a,lines,coords,heading,material):
 for name,(v,w) in sorted(lines.items()):
  west=name.startswith('02L')
  number='02';suffix='LEFT' if west else 'RIGHT'
  center=tuple((u+t)*.5 for u,t in zip(v[0],v[-1]));h=direction(v[0],v[-1])
  s=material[0 if west else 1]
  n=ET.SubElement(a,'Runway',**coords(center),alt='512.4',heading=heading(h),length='3600.000',width=f'{w:.3f}',patternAltitude='304.8',surface=s,transparent='FALSE',number=number,designator=suffix,primaryLanding='TRUE',secondaryLanding='TRUE',primaryTakeoff='TRUE',secondaryTakeoff='TRUE',primaryPattern='LEFT',secondaryPattern='RIGHT',groundMerging='FALSE',excludeVegetationAround='TRUE')
  ET.SubElement(n,'Markings',edges='TRUE',threshold='TRUE',fixedDistance='TRUE',touchdown='TRUE',dashes='TRUE',ident='TRUE',leadingZeroIdent='TRUE',precision='TRUE',edgePavement='TRUE',alternateThreshold='FALSE',alternateTouchdown='TRUE',alternateFixedDistance='FALSE',alternatePrecision='FALSE')
  ET.SubElement(n,'Lights',center='HIGH',edge='HIGH',centerRed='TRUE')
  for i,end in enumerate(('PRIMARY','SECONDARY')):
   pos=shift(center,h,(-1 if not i else 1)*1738)
   ET.SubElement(n,'RunwayStart',end=end,**coords(pos),alt='512.4',heading=heading(h+i*180))
   ET.SubElement(n,'BlastPad',end=end,surface=s,width=f'{w+15:.1f}',length='60.0' if west else '120.0')
   ET.SubElement(n,'ApproachLights',end=end,system='ALSF2' if not i else 'ALSF1',strobes='15',endLights='TRUE',touchdown='FALSE' if i else 'TRUE',snapToGround='TRUE',reil='FALSE',offset='30.0',spacing='30.0',slope='0.0')
   dx=((426,440) if west else (432,359))[i]
   ET.SubElement(n,'Vasi',end=end,side='LEFT',type='PAPI4',biasX=str(w*.5+15),biasZ=str(1800-dx),spacing='9.0',pitch='3.0')
  order=['Markings','Lights','BlastPad','ApproachLights','Vasi','RunwayStart']
  n[:]=sorted(n,key=lambda e:order.index(e.tag))
