from vent import *
a=hull().trim_by_plane((0,0,-1),-378.2)
a=(a-cuts()).simplify(.025)
# Hatch clears the complete upper tray. Additional clearance at edges
def rect(x,z):return M.cube([x+120,260,170]).translate([-120,-130,z])
cap=a^rect(57.15,279.15)
fixed=a-rect(57.65,278.65)
head,dome=fixed.split_by_plane((0,0,1),343.05)
fore,back=dome.split_by_plane((1,0,0),37.53)
parts=[(cap,'40-Rygglucka'),(head,'41-Krage'),(fore,'42-Brost'),(back,'43-Bak')]
for v,n in parts:
 print(n,v.status(),[(round(q.volume()),q.num_tri()) for q in v.decompose()][:5],flush=True)
 g=max(v.decompose(),key=lambda q:q.volume())
 emit(g,n)
