from nav32 import *
a=c.Assembly.load(str(out/'Hjul-M32.step'))
q={n.split('/')[-1][2:]:v.obj.moved(v.loc) for n,v in a.objects.items() if v.obj is not None}
port=next(f._geomAdaptor().Cylinder() for f in q['02-Lagerhus'].Faces() if f.geomType()=='CYLINDER' and abs(f._geomAdaptor().Cylinder().Radius()-1.95)<.0001)
def test(k,tool,n):
 b=q[n]
 vol=tool.intersect(b).Volume()
 gap=tool.distance(b)
 r.append([k,n,round(vol,5),round(gap,5)])
r=[]
d=port.Axis().Direction().Coord()
p=port.Location().Coord()
tool=c.Solid.makeCylinder(1,51,[p[i]+d[i]*2 for i in range(3)],[-i for i in d])
for n in ['02-Lagerhus','11-Motorhuvud0','11-Motorhuvud1','08-Lager0','03-Falg','55-Hylsa','04-Medbringare']:test('Radiell nyckel',tool,n)
for i in range(3):
 n='12-Lasskruv'+str(i);p=q[n].BoundingBox().center
 tool=c.Solid.makeCylinder(1.5,35,(p.x,96,p.z),(0,1,0))
 for other in ['05-Lasring','57-Yttershims','55-Hylsa','04-Medbringare']:test('Låsskruv '+str(i),tool,other)
# Envelope swept as the smaller inner ring goes over hex, motor screws and spindle.
tool=ring(21,80,121,15)
for n in ['02-Lagerhus','20-Sexkant','22-M3x4','11-Motorhuvud0','11-Motorhuvud1','05-Lasring']:test('Lager på plats',tool,n)
print(*r,sep='\n');csvsave('Service','Verktyg eller svep;Motpart;Överlapp mm3;Fri mm',r)
rows=[]
for w in [12,12.10,12.15,12.2,12.22]:
 x=math.pi/6-math.acos(12.25/w*math.cos(math.pi/6))
 rows.append([w,round((12.25-w)/2,4),round(2*math.degrees(x),5),round(2*50*x,4)])
print(rows);csvsave('Sexkant','NV nav mm;Enkelsidigt spel;Grader vid vändning;Båge vid däck mm',rows)
