from pathlib import Path
import cadquery as c,ezdxf
from retro import guide
out=Path(__file__).resolve().parents[1]
v=guide().faces('>Z').wires()
assert v.size()==3
f=out/'Detaljer'/'54-Stag-1till1.dxf'
c.exporters.exportDXF(v,str(f))
d=ezdxf.readfile(f)
print(d.units,[(x.dxftype(),round(x.dxf.radius,2)) for x in d.modelspace() if x.dxftype()=='CIRCLE'])
assert d.units==4
