"""PBR for the Sichuan Airlines headquarters. The light curtain has separate day and night multipliers."""
def add(mat):
 for k,c,r,m in [('scPanel','bfc5cd',.31,.296),('scTile','b1b9c4',.34,.302),('scSea','246b68',.141,.327),('scPane','307d74',.116,.359),('scDark','15585c',.144,.326),('scSky','337978',.154,.421),('scFog','548e88',.173,.371),('scUmber','867564',.292,.327),('scCap','6e8787',.23,.437),('scAlloy','4e6067',.24,.618)]:
  mat(k,c,r,m)
 for k,base,led,night in [('scPearl','687879','e4f4ff',9.16),('scBlue','687879','247cff',6.216),('scDim','677576','2640aa',.597),('scHeat','af9f7b','ffbf60',5.97),('scRim','9d9d9b','ffe9b6',3.62),('scSign','bf202a','f8fbff',2.73),('scOffice','438477','f3cc89',.44)]:
  mat(k,base,.29,.22,1.,nightColor=led,dayPower=0.,nightPower=night)
def refresh():
 import json
 from pathlib import Path
 p=Path('data/materials.json');spec=json.loads(p.read_bytes())
 def mat(k,c,r,m,e=0,**kw):spec[k]=dict(color=c,rough=r,metal=m,emit=e,**kw)
 add(mat)
 p.write_text(json.dumps(spec,indent=1))
if __name__=='__main__':refresh()
