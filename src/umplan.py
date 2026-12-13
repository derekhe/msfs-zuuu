"""Local fit to CTU publications of 25 Apr 2023 p.6 and 19 Jul 2024 slide 2.
The two concession areas are known. Pier alignment and fit-out depths are estimates.
"""

X0,X1=145.32,181.56
Y0,Y1=411.75,625.93
H0,H1=8.442,14.697
RUN=11.58
CX=178.946
# y at lower sill, direction in local y
FLIGHTS=[(454.2,-1),(470.776,1),(571.795,-1),(588.291,1)]
# Shop shell width x depth. A side corridor separates the two ranks.
BANK=(172.31,460.428,49.94,354/49.94)
PODS=[(168.127,498.17,15.13,157/15.13),
      (168.127,513.52,15.37,10.38),
      (168.127,528.906,15.24,10.38),
      (168.127,544.135,15.10,10.38)]
def well(y,s):
 from shapely import box
 a,b=sorted([y+s*4.07,y+s*(RUN+.027)])
 return box(CX-2.137,a,CX+2.137,b)
def surface():
 from shapely import box,union_all
 return box(X0,Y0,X1,Y1).difference(union_all([well(*f)for f in FLIGHTS]))
def routes():
 r={}
 for i,(y,s) in enumerate(FLIGHTS):
  end=y+s*RUN
  r['T2 4F travel '+str(i+1)]=[(182.736,y-s*2.59,H0),(CX-.987*s,y-s*2.59,H0),
     (CX-.987*s,y,H0),(CX-.987*s,end,H1),(CX-.987*s,end+s*2.486,H1),(174.35,end+s*2.486,H1)]
 r['4F KFC']=[(174.35,440.1,H1),(174.35,460.428,H1),(169.02,460.428,H1)]
 r['4F arcade']=[(174.35,484.85,H1),(174.35,487.949,H1),(165.97,487.949,H1),(165.97,554.24,H1),(174.35,554.24,H1)]
 for i,(x,y,w,d)in enumerate(PODS):r[('4F kiosk ' if i<2 else '4F rest ')+str(i+1)]=[(165.97,y,H1),(x+2.739,y,H1)]
 return r

