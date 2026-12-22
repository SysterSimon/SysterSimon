from shoe import *
import trimesh
from pack3 import pack
F=out/'Delar'
D=out/'Data'
# z=4.8 is sphere centre. z=8.8 is the tube end. Lower edge trimmed to give a stable, circular print surface.
base=4.8
rho=5.6
z0=math.sqrt(49-rho**2)
# R7 sphere with a tangentially smooth contact arc. Socket Ø8.2, mouth chamfer to Ø8.8.
p=c.Workplane('XZ').moveTo(0,-base).lineTo(math.sqrt(49-base**2),-base).threePointArc((7,0),(rho,z0)).lineTo(rho,14.4).lineTo(4.4,14.4).lineTo(4.1,14.1).lineTo(4.1,3.8).lineTo(0,3.8).close().revolve(360,(0,0),(0,1)).val().translate((0,0,base))
assert p.isValid()
f=F/'59B-Stjartsko'
p.exportStep(str(f)+'.step')
p.exportStl(str(f)+'.stl',.004,.04)
z=trimesh.load(str(f)+'.stl')
z.update_faces(z.nondegenerate_faces() & z.unique_faces());z.remove_unreferenced_vertices()
z.export(str(f)+'.stl')
assert trimesh.load(str(f)+'.stl').is_volume
pack(f.with_suffix('.3mf'),[f.with_suffix('.stl')],[(220-z.extents[:2])/2])
re=c.importers.importStep(str(f)+'.step').val()
print('V',p.Volume(),z.volume,re.Volume(),z.extents,flush=True)
assert abs(p.Volume()-re.Volume())<.01 and abs(z.volume-p.Volume())<2
a=math.degrees(math.atan2(239,222-T.z))
def installed(p):return p.translate((0,0,-base)).rotate((0,0,0),(0,1,0),a).translate(T)
support=installed(re)
members={'58-Ror':c.importers.importStep(str(F/'58-Ror.step')).val(),'59B-Sko':support,'60-Sadel':c.importers.importStep(str(F/'60-Sadel.step')).val()}
ass=c.Assembly(name='Stjart-M47B')
for key,v in members.items():ass.add(v,name=key)
ass.export(str(F/'Stjart-M47B.step'))
ass=c.Assembly.load(str(F/'Stjart-M47B.step'))
u={key.split('/')[-1]:v.obj.moved(v.loc) for key,v in ass.objects.items() if v.obj is not None}
v=u['59B-Sko'];rod=u['58-Ror'];gap=v.distance(rod)
print('tube gap',gap,'intersection',v.intersect(rod).Volume())
assert abs(gap-.1)<.0001 and v.intersect(rod).Volume()<1.e-6
def pose(p):
 from system17 import q,rot
 w=q(math.radians(25))[4]
 return p.translate((-w[0],0,-w[1])).rotate((0,0,0),(0,1,0),-15).translate((32,0,50))
s=pose(v);ground=c.Workplane().box(990,610,10).translate((0,0,-5)).val()
print('floor',s.distance(ground),s.BoundingBox().zmin)
assert abs(s.BoundingBox().zmin)<.0001 and s.distance(ground)<1e-5
half=c.Workplane().box(40,40,60).translate((0,20,5)).val()
stalk=c.Solid.makeCylinder(4,28,(0,0,8.8)).cut(c.Solid.makeCylinder(3,30,(0,0,8)))
for k,v in [('snitt',re.intersect(half)),('hel',re),('ror',stalk.intersect(half)),('rund',stalk)]:
 v.exportStl(str(Path(__import__('os').environ['S'])/(k+'.stl')),.006,.04)
with open(D/'SkoB.csv','w') as stream:
 w=csv.writer(stream,delimiter=';');w.writerow(['STEP mm3','STL mm3','massa vid 1,20 g/cm3','Radialt spel mm','Kontaktfel mm','Instick mm','Spel i botten mm','Minsta vägg längs rör mm'])
 w.writerow([re.Volume(),z.volume,p.Volume()*.0012,gap,s.distance(ground),10.4,.2,1.5])
