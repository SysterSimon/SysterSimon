from sadel import *
from pack3 import pack
import trimesh as tr
rows=[['Del','X mm','Y mm','Z mm','CAD mm3','STL mm3','Antal trianglar','Volymkroppar']]
paths=[]
for k,v in list(items().items())[:2]:
 if k.startswith('60'):v=v.rotate((0,0,0),(1,0,0),180)
 box=v.BoundingBox()
 p=v.translate((-box.xmin,-box.ymin,-box.zmin))
 path=F/(k+'.stl')
 p.exportStl(str(path),.008,.055)
 c.exporters.export(p,str(F/(k+'.step')))
 mesh=tr.load_mesh(path)
 print(k,mesh.extents,mesh.is_volume,mesh.body_count,len(mesh.faces))
 assert mesh.is_volume and mesh.body_count==1 and p.isValid()
 assert c.importers.importStep(str(F/(k+'.step'))).val().isValid()
 rows.append([k,*mesh.extents,p.Volume(),mesh.volume,len(mesh.faces),mesh.body_count])
 paths.append(path)
save('Utskrift',rows)
pack(out/'Stjartfaste-M50.3mf',paths,[(14,30),(95,153)])
