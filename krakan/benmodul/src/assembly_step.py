"""Write a complete STEP design reference with lightweight faceted crow feet.
Generate mechanism.py and foot.py outputs before running this script.
"""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from foot import build as build_feet
import cadquery as cq
import vtk
from vtkmodules.util.numpy_support import vtk_to_numpy
from mechanism import parts,placement,placed

def faceted_foot(path):
    reader=vtk.vtkSTLReader();reader.SetFileName(str(path));reader.Update()
    n=reader.GetOutput().GetNumberOfCells()
    simplify=vtk.vtkDecimatePro();simplify.SetInputConnection(reader.GetOutputPort())
    simplify.SetTargetReduction(1-3000/n);simplify.PreserveTopologyOn()
    simplify.SplittingOff();simplify.BoundaryVertexDeletionOff();simplify.Update()
    poly=simplify.GetOutput()
    pts=vtk_to_numpy(poly.GetPoints().GetData())
    cells=vtk_to_numpy(poly.GetPolys().GetData()).reshape(-1,4)[:,1:]
    faces=[cq.Face.makeFromWires(cq.Wire.makePolygon([cq.Vector(*pts[v].astype(float)) for v in triangle],close=True)) for triangle in cells]
    shell=cq.Shell.makeShell(faces)
    shells=shell.Shells()
    print('Sewn shells',[(len(s.Faces()),s.Closed()) for s in shells],flush=True)
    shell=max(shells,key=lambda s:len(s.Faces()))
    if not shell.Closed():raise ValueError('Open skin on the reference foot')
    solid=cq.Solid.makeSolid(shell)
    if not solid.isValid(): raise ValueError('Invalid reference foot')
    return solid
def build(root):
    root=Path(root)
    a=cq.Assembly(name='Krakan')
    for n,s in parts().items():
        a.add(placed(s,placement(n,28)),name=n,color=cq.Color(.34,.37,.38))
    with TemporaryDirectory() as tmp:
        build_feet(tmp,spacing=.80)
        right=faceted_foot(Path(tmp)/'fot_H.stl').translate((50,0,0))
    for n,s in [('fot_H_ref',right),('fot_V_ref',right.mirror('YZ'))]:
        a.add(s,name=n,color=cq.Color(.13,.14,.15))
    a.export(str(root/'build/Krakan_komplett.step'))
if __name__=='__main__':build(sys.argv[1])
