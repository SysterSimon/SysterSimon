"""M09 print layout."""
from pathlib import Path
import numpy as np,zipfile,lib3mf
out=Path(__file__).resolve().parents[1]
def triangles(file):
 t=np.fromfile(file,offset=84,dtype='3f4,(3,3)f4,u2')['f1'].astype('d')
 v,ix=np.unique(t.reshape(-1,3),axis=0,return_inverse=True)
 f=ix.reshape(-1,3)
 e=np.r_[f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]
 pairs,counts=np.unique(np.sort(e,axis=1),axis=0,return_counts=True)
 print(file.name,'vertices',len(v),'edge errors',sum(counts!=2),'degenerate',np.sum(e[:,0]==e[:,1]))
 assert (counts==2).all() and (e[:,0]!=e[:,1]).all() and len(np.unique(e,axis=0))==len(e)
 assert np.einsum('ij,ij->',t[:,0],np.cross(t[:,1],t[:,2]))>0
 return v,f
def pack(file,paths,grid):
 model=['<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="sv-SE" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>']
 boxes=[]
 for j,path in enumerate(paths):
  v,f=triangles(path)
  v-=v.min(0);v[:,:2]+=grid[j]
  assert v.max()<215
  l,r=v[:,:2].min(0),v[:,:2].max(0)
  for a,b in boxes:assert (np.minimum(r,b)-np.maximum(l,a)).min()<-4
  boxes.append((l,r))
  model.append(f'<object id="{j+1}" name="{path.stem}" type="model"><mesh><vertices>')
  model.extend('<vertex x="%.8f" y="%.8f" z="%.8f"/>'%tuple(k) for k in v)
  model.append('</vertices><triangles>')
  model.extend('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(k) for k in f)
  model.append('</triangles></mesh></object>')
 model.append('</resources><build>'+''.join('<item objectid="%d"/>'%j for j in range(1,len(boxes)+1))+'</build></model>')
 with zipfile.ZipFile(file,'w',compression=zipfile.ZIP_DEFLATED) as z:
  z.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
  z.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
  z.writestr('3D/3dmodel.model',''.join(model))
 w=lib3mf.get_wrapper();m=w.CreateModel();reader=m.QueryReader('3mf');reader.ReadFromFile(str(file))
 print('Build items',m.GetBuildItems().Count(),'warnings',reader.GetWarningCount())
 assert m.GetBuildItems().Count()==len(boxes)

