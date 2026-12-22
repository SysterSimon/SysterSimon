import os,bpy as b,csv,numpy as np,sys
from pathlib import Path
out=Path(__file__).resolve().parents[1]
s=b.context.scene;root=b.data.objects['00 • Kropp'];s.frame_set(1)
dg=b.context.evaluated_depsgraph_get()
parts={};d={}
def put(key,o,parent):
 ob=o.evaluated_get(dg);mesh=ob.to_mesh()
 raw=np.empty(3*len(mesh.vertices),dtype='f');mesh.vertices.foreach_get('co',raw)
 h=np.array(parent.matrix_world.inverted()@o.matrix_world)
 v=(raw.reshape(-1,3)@h[:3,:3].T+h[:3,3])*1000
 mesh.calc_loop_triangles();f=np.empty(len(mesh.loop_triangles)*3,dtype='i');mesh.loop_triangles.foreach_get('vertices',f)
 parts.setdefault(key,[]).append((o.name,v.astype('f'),f.reshape(-1,3)));ob.to_mesh_clear()
for o in s.objects:
 if o.type not in ('MESH','CURVE') or o.hide_render:continue
 n=o.name
 if n.startswith(('40-Rygg','41-Krage','42-Brost','43-Bak')):put('Skal',o,root)
 if n.startswith(('58 •','59 •','60 •')) or 'stjärt' in n.lower():put('Stjärt',o,root)
 if n.startswith(('15 Bröst','15 Lår','16 • Buk','16 Bröstkrage','16 Hals','16 Kragspets','16 Slöja','16 Strupe')):put(n,o,root)
 for side,p in [('V','L_'),('H','R_')]:
  if o.parent==b.data.objects['15 • Skuldra '+side]:
   if 'tyg' in n:k='Tyg'
   elif n.startswith('45 '):k='Band'
   elif n.startswith(('15 ','29 ')):k='Fjädrar'
   elif n.startswith(('34 ','35 ')):k='Rörfäste'
   else:continue
   put(side+k,o,root)
  for key,tag in [('thigh','Lår'),('shin','Skena'),('wheel','Hjul'),('guide','Stag')]:
   base=b.data.objects[p+key+' • rörelse']
   if o.parent==base or (key=='thigh' and n=='13-Lar-'+side):
    put(side+tag,o,base)
for key,ls in parts.items():
 p=[];idx=[];names=[];total=0
 for n,v,f in ls:
  p.append(v);idx.append(f+total);names.append((n,total,len(v)));total+=len(v)
 v=np.vstack(p);d[key]=v;d[key+'.f']=np.vstack(idx)
 print(key,len(v),v.min(0).round(2),v.max(0).round(2))
 with open(out/'Data'/('Objekt.csv'),'a' if key!=next(iter(parts)) else 'w') as stream:
  w=csv.writer(stream,delimiter=';')
  for n,start,count in names:w.writerow([key,n,start,count])
np.savez_compressed(out/'Data/Modell.npz',**d)
