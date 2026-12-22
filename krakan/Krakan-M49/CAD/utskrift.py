from faste import *
from pack3 import pack
import trimesh
t=tray();r=rail()
pr={'49A-Platta':rev(t),'49B-Skena-V':r.rotate((0,0,0),(1,0,0),90),'49C-Skena-H':r.mirror('XZ').rotate((0,0,0),(1,0,0),-90)}
info=[['Del','X mm','Y mm','Z mm','STEP mm3','STL mm3','PETG g','Sluten','STEP giltig']]
ps=[]
for n,v in pr.items():
 b=v.BoundingBox()
 p=v.translate((-b.center.x,-b.center.y,-b.zmin))
 p.exportStep(str(F/(n+'.step')))
 ps.append(F/(n+'.stl'))
 p.exportStl(str(ps[-1]),.005,.06)
 m=trimesh.load(ps[-1]);m.update_faces(m.nondegenerate_faces() & m.unique_faces());m.remove_unreferenced_vertices();m.export(ps[-1])
 m=trimesh.load(ps[-1])
 w=c.importers.importStep(str(F/(n+'.step'))).val()
 info.append([n,*np.round(m.extents,4),p.Volume(),m.volume,.00127*p.Volume(),int(m.is_volume),int(w.isValid())])
 print(n,info[-1])
 assert w.isValid() and len(w.Solids())==1 and abs(w.Volume()-p.Volume())<.01 and m.is_volume and len(m.split())==1 and abs(m.volume-p.Volume())<2
save('Utskrift',info)
pack(out/'Nackfaste-M49.3mf',ps,[(55,48),(117,48),(117,82)])
