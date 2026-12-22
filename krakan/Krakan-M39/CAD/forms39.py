import cadquery as c,ezdxf
from pack3 import *
for k in ['01-Mellanfot','09-Lar']:
 a=c.importers.importStep(str(out/'STEP'/(k+'.step'))).val()
 b=a.mirror('XZ')
 b.exportStep(str(out/'STEP'/(k+'-H.step')))
 b.exportStl(str(out/'STEP'/(k+'-H-formprov.stl')),.006,.064)
 assert b.isValid()
pack(out/'Mellanfot.3mf',[out/'STEP'/('01-Mellanfot'+t+'-formprov.stl') for t in ['', '-H']],[(42,40),(42,122)])
p=c.importers.importStep(str(out/'STEP/25-Stag.step')).faces('>Z').val()
w=c.Workplane('XY').add(p.translate((0,0,-4)))
c.exporters.exportDXF(w,str(out/'Stag-mm.dxf'))
doc=ezdxf.readfile(out/'Stag-mm.dxf');print(doc.units)
r=[]
for e in doc.modelspace():
 print(e.dxftype())
 if e.dxftype()=='CIRCLE':r.append(e.dxf.radius)
assert np.allclose(sorted(r),[2.04,8.2]) and doc.units==4
