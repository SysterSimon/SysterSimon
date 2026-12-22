from nav32 import *
w=c.importers.importStep(str(out/'Detaljer'/'48-Falg.step'))
# stock for truing both steps; top opening is the wheel's outside
b=w.union(c.Workplane('XY').circle(22.40).circle(21.15).extrude(19))
b=b.cut(c.Workplane('XY',origin=(0,0,2.4)).circle(21.7).extrude(19))
v=b.val()
print(v.Volume(),len(v.Solids()),v.isValid())
assert v.isValid() and len(v.Solids())==1
v.exportStep(str(out/'Detaljer'/'48-Falg-Raamne.step'))
v.exportStl(str(out/'STL'/'48-Falg-Raamne.stl'),.007,.06)
