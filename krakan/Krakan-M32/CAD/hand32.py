from nav32 import *
a=c.Assembly.load(str(out/'Krakan-M32.step'))
q={n.split('/')[-1]:v.obj.moved(v.loc) for n,v in a.objects.items() if v.obj is not None}
for n in ['02-Lagerhus','04-Medbringare','05-Lasring','03-Falg']:
 k=q['H-'+n]
 g=k.translate((-X,-k.BoundingBox().ymax,-Z)).rotate((0,0,0),(1,0,0),-90)
 t={'02':'36-Lagerhus','03':'48-Falg','04':'39-Medbringare','05':'05-Lasring'}[n[:2]]
 v=c.importers.importStep(str(out/'Detaljer'/(t+'.step'))).val()
 print(t,g.Volume(),v.Volume(),g.intersect(v).Volume())
 if n[:2] in ['02','04','05']:g.exportStep(str(out/'Detaljer'/(t+'-H.step')))
