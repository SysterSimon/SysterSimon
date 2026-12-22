from paper34 import *
import ezdxf
doc=ezdxf.new('R2010',units=ezdxf.units.MM)
s=doc.modelspace()
for l,col in [('PANEL_A',7),('PANEL_B',7),('SEAM',3),('MATCH',6),('PATCH',4),('EYELET',1),('PIVOT',5),('CLOTH_PROFILE',3),('FEATHER_PROFILE',7),('AXIS',6)]:
 doc.layers.add(l,color=col)
def poly(a,l,c=True):
 s.add_lwpolyline(a,close=c,dxfattribs={'layer':l})
for k,y in enumerate([0,82]):
 a=np.load(out/'CAD'/('stycke%d.npz'%k))
 poly(a['hull']+[0,y],['PANEL_A','PANEL_B'][k])
 seam=a['q'][:,0 if k else -1]+[0,y]
 poly(seam,'SEAM',False)
 for j in [8,15,22,29,36,43,50,56]:
  s.add_circle(seam[j],.45,dxfattribs={'layer':'MATCH'})
poly(toflat(around())+[0,82],'PATCH')
for h in toflat(holes)+[0,82]:s.add_circle(h,.8,dxfattribs={'layer':'EYELET'})
for p in [[0,1],[1,0]]:
 poly(toflat(np.array([p,-np.array(p)]))+[0,82],'PIVOT',False)
def output(name):
 file=out/(name+'.dxf')
 doc.saveas(file)
 d=ezdxf.readfile(file)
 assert not d.audit().has_errors and d.units==4
 print(name,len(d.modelspace()))
output('Tygmonster-mm')
s.delete_all_entities()
poly(cloth,'CLOTH_PROFILE')
poly(feather,'FEATHER_PROFILE')
poly([[0,0],[294.181,0]],'AXIS',False)
s.add_circle((0,0),3,dxfattribs={'layer':'PIVOT'})
output('Vingkontur-mm')
