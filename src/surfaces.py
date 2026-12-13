"""Construction finishes and graphic panels created for the Shuangliu terminals."""
def finishes(mat,surf,make,label,tx,M,X,Y,a,b,c,d,e,np,rg):
 mat('faGlass','7795a6',.105,.25,alpha=.46)
 mat('sky','d6edf3',.18,.17,alpha=.19)
 mat('glass','94b4bd',.124,.19,alpha=.285)
 mat('bal','b9d9dc',.166,.23,alpha=.24)
 mat('brushed','cdd0ce',.32,.61)
 mat('shadow','1e2c36',.48,.38)
 mat('concrete','9a9e9c',.81)
 mat('porcelain','f6f4eb',.24,.13)
 mat('mulberry','89452b',.36,.24)
 mat('teagreen','83b543',.32,.23)
 mat('weave','c28f49',.43,.3)
 mat('outline','cfac75',.46,.1)
 mat('pew','b1753e',.36,.06)
 mat('lacquer','c61d30',.22,.2)
 mat('greyblue','626f7f',.5,0)
 mat('honey','dfa444',.35,.36)
 mat('textile','5d676c',.71)
 mat('diffuser','c7deed',.3,0,1.75,alpha=.44)
 mat('ceillight','edf2ed',.21,.07,.45)
 mat('eggshell','eeeade',.5,.21,.11)
 mat('metalblue','486681',.27,.47)
 mat('sunred','bd2117',.34,.29,.32)
 mat('waygold','ffd470',.4,.16,1.1)
 mat('frosted','9aa5a4',.37,.18)
 mat('aurora','34b5dd',.29,.1,.33)
 mat('shoplight','ffca88',.31,0,1.9)
 mat('downlight','ffefcd',.3,0,12)
 mat('luminous','f8ffff',.31,.01,3.5)
 mat('tarmaclight','f9c887',.31,.2,2.3)
 mat('leather','455363',.37,.09)
 mat('queue','191e2b',.41,.2)
 # Seamed aluminium panels in the main roof direction, flow streaks and weathered fascias.
 surf('zinc',[169,168,162],a*2.1+d*3+e*4-40*(X%32<3)+19*(X%32==3)-21*(Y%512<2)-6*np.cos(X*.095),14,.44,.56)
 surf('bronzeroof',[175,166,149],a*2+d*3+e*4-49*(Y%32<3)+19*(Y%32==3)-19*(X%512<2),12.2,.5,.48)
 surf('mill',[164,170,170],a*3+e*3-39*((X%256<2)|(Y%128<2))-6*(Y%128<14),6.3,.41,.54)
 surf('wood',[155,81,47],a*3+c*2+e*5+np.cos(Y*.19+.7*c)*5-26*(Y%128<2),4,.37,.17)
 surf('rattan',[199,161,106],a*3+b*4+e*4.5-39*(X%24<4)-6*(Y%256<3),2.75,.46,.16)
 surf('jade',[175,179,169],a*8+b*4+d*2+e*2-14*((X%128<1)|(Y%128<1)),8,.125,.13)
 surf('porphyry',[85,83,81],a*9+b*4+d*3+e*4-22*((X%128<2)|(Y%128<2)),8,.14,.18)
 surf('buoy',[191,184,166],a*3+b*2+e*6-18*(Y%256<2)-29*(X%512<2),8.4,.57,.41)
 surf('mesh',[172,179,181],a*1+e*2-79*((X%32<4)|(Y%32<4)),4,.53,.52)
 surf('baffle',[216,215,211],a*3+d*2-94*(Y%16<5)-16*(X%512<2),2.4,.51,.18)
 surf('curtain',[92,113,123],a*2+d*2+e*13-42*((X%256<5)|(Y%128<6))+38*(X%256==6),12.4,.24,.43)
 surf('vent',[67,78,82],a*2+e*7+32*(Y%16<3)-26*(Y%16>13)+41*(X%256<6),4.7,.39,.42)
 # Backlit panoramic artwork, an original view of the snow ridge at sunset.
 def mountains(dr,w,h):
  for j in range(h):
   t=j/h
   dr.line((0,j,w,j),tuple(round(x*(1-t)**2+y*(2*t-t*t)) for x,y in zip((75,119,171),(254,167,102))))
  dr.ellipse((w*.63-26,35,w*.63+26,87),'#fff6c7')
  for i in range(4):
   r=np.zeros(w)
   for k in [8,24,50,105,270,510]:
    r+=np.interp(np.arange(w),np.linspace(0,w-1,k),rg.normal(0,1,k))*18*(8/k)**.54
   u=r+53+i*27+12*np.sin(np.arange(w)*.012)
   for x in range(w):
    y=u[x]
    snow=np.clip((79-y)/35,.0,1) if i<2 else .0
    col=np.array([(182,118,99),(115,92,99),(58,73,94),(27,45,64)])[i]
    lite=max(-28,min(32,(u[max(x-4,0)]-y)*4))
    dr.line((x,y,x,h),tuple(np.clip(col+lite,0,255).astype(int)))
    if snow>0:dr.line((x,y,x,y+snow*18),tuple(np.clip(np.array([247,217,189])+lite,0,255).astype(int)))
 make('snow',1536,190,'#7f9fbe',mountains)
 def retail(dr,w,h):
  dr.rectangle((0,0,w,h),'#492f24')
  for i in range(4):
   y=19+68*i
   for j in range(52):
    x=j*19+18
    color=tuple(map(int,rg.choice([[163,61,36],[183,127,69],[238,180,104],[234,218,170],[55,80,65],[63,50,57]])))
    H=rg.integers(28,53)
    dr.rounded_rectangle((x,y+51-H,x+16,y+53),radius=3,fill=color)
    dr.rectangle((x+3,y+32,x+12,y+42),'#eed59c');dr.line((x+5,y+35,x+11,y+35),'#803b24',1)
   dr.rectangle((0,y+54,w,y+58),'#ffe09e')
   dr.rectangle((0,y+59,w,y+62),'#89623b')
  for i in range(4):dr.rectangle((255*i,0,255*i+11,h),'#301f17')
 make('display',1024,303,'#341f16',retail)
 def kiosk(dr,w,h):
  dr.rectangle((0,0,w,55),'#193a68')
  tx(dr,20,26,'自助值机   SELF CHECK-IN',26,'white','zh','lm')
  for j,l in enumerate(('身份证','护照','电子客票')):
   x=14+j*130;dr.rounded_rectangle((x,80,x+112,h-29),radius=7,fill='#43769a')
   dr.rounded_rectangle((x+21,105,x+91,151),radius=7,fill='#e2f2ff')
   dr.rectangle((x+26,115,x+54,138),'#4887b8');tx(dr,x+55,h-58,l,21,'white','zh')
 make('kiosk',412,248,'#ebf4fc',kiosk)
 for k,zh,en in [('T1A','↑  登机口  101 – 108','Boarding Gates'),('T1B','↑  登机口  109 – 117','Boarding Gates  /  B'),('T1C','↑  登机口  118 – 125','Boarding Gates  /  C'),('T2D','↑  登机口  129 – 138','Boarding Gates'),('T2E','↑  登机口  143 – 153','Boarding Gates'),('T2F','↑  登机口  158 – 169','Boarding Gates'),('T2F-East','↑  登机口  170 – 177','Boarding Gates  /  G'),('west','←  149 – 153      144 – 148  →','Boarding Gates'),('info1','问讯   Information',''),('desk','服务中心','Passenger Services'),('priority','优先登机','Priority Boarding'),('land','旅客到达','Domestic Arrivals'),('way','↑  国内出发     Departures','T2   |   09 – 13 号门'),('parking','P   停车场   →','Parking'),('halls','国内值机   Check-in','人工办理  /  人工托运'),('small','欢迎来到成都','Welcome to Chengdu'),('train','地铁   ·   高铁   →','Metro   /   Railway'),('office','地面服务','Ground Handling'),('wash','卫生间   →','Restrooms'),('wings','成都双流国际机场','CHENGDU   SHUANGLIU   INTERNATIONAL   AIRPORT')]:
  label(k,zh,en,'#101e2b','white',512,129)
 for key in ('A','B','C'):
  label('screen'+key,'国内安检    '+key,'Security Check','#7e3923','#ffdb66',448,149)
 for key in 'HJKLMNPQRSTU':
  for i in range(10):
   def monitor(dr,w,h):
    dr.ellipse((11,21,43,51),'#ed1840')
    dr.polygon([(13,33),(37,27),(25,40)],'white')
    tx(dr,54,23,'人工值机',17,'white','zh','lm')
    tx(dr,54,47,'CHECK-IN',12,'white','en','lm')
    tx(dr,w-12,h*.49,key+str(i+1).zfill(2),29,'white','en','rm')
   make(key+str(i+1),197,70,'#101f56',monitor)
 for i in range(1,17):
  def claim(dr,w,h):
   dr.rectangle((0,0,88,h),'#071726')
   tx(dr,44,46,str(i).zfill(2),56,'#ffd859','en')
   dr.line((91,13,91,h-13),'#61717d',2)
   tx(dr,112,32,'行李提取',30,'white','zh','lm')
   tx(dr,111,65,'Baggage Claim',21,'#f3f4fa','en','lm')
  make('reclaim'+str(i),302,86,'#101f31',claim)
 for key,cn,en in [('claim','↑  行李提取','Baggage Claim'),('town','↑  出口    地铁    出租车','Exit    Metro    Taxi'),('meet','国内到达   ·   接机区','Domestic Arrivals'),('t2desk','问讯    国内出发','Information   |   Departures'),('DE','国内安检    D','Domestic Security Check'),('FG','国内安检    F','Domestic Security Check'),('transfer2','中转休息室   →','Transfer Passenger Lounge'),('branches','←   118 – 125      101 – 108   →','Gates    C                               A'),('ef','←  154 – 177      129 – 142  →','F                                                D')]:
  label(key,cn,en,'#101c27','#ffda63' if key in ['DE','FG','branches','ef'] else 'white',372,92)
 for a in ['B','D','E','F']:
  def tall(dr,w,h):
   dr.rectangle((0,0,w,66),'#ffda48')
   tx(dr,w/2,32,'↑',41,'#131e22','zh')
   for i,s in enumerate('国内安检' if a=='B' else '登机口'):
    tx(dr,w/2,93+i*35,s,30,'white','zh')
   tx(dr,w/2,243,a,51,'white','en')
  make('tall'+a,84,282,'#101622',tall)
 for i in (109,113,114,117):
  def vert(dr,w,h):
   dr.rectangle((8,10,28,33),'#ffda50')
   tx(dr,57,63,str(i),49,'#ffda50','en')
   tx(dr,57,97,'GATES',19,'white','en')
  make('vt'+str(i),114,121,'#0b151e',vert)
 mat('shuRed','aa382e',.33,.16)
 mat('oxblood','803631',.49,.09)
 mat('pale','fcf5df',.43,.04)

