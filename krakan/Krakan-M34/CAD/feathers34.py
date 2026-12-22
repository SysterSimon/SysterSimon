from reportlab.lib.colors import toColor
import paper34 as p
from paper34 import *
import ezdxf
layers=json.loads((out/'CAD'/'Konturer.json').read_text())['V']['outline']
items=[
 ('slagpennor','Slagpennor','SLAGPENNOR',5,'#4A6999','#CFDDF2','Lägg de längsta pennorna först. Låt dem löpa förbi tygspetsen och låt skaften få stöd längre in på stommen.'),
 ('pennor','Övriga pennor','OVRIGA_PENNOR',140,'#246B80','#90C8D9','Fyll ut den nedre delen av vingen. Fördela pennorna så att raden följer den rundade kanten och täcker tyget.'),
 ('mellanlager','Mellanlager','MELLANLAGER',4,'#007871','#BEDFDA','Lägg nästa rad över pennornas baser. Följ den rundade underkanten och låt spetsarna ligga fria.'),
 ('täckfjädrar','Täckfjädrar','TACKFJADRAR',30,'#A65726','#F9D7BB','Lägg täckfjädrarna över skarvarna. Vid 25 mm sammanfaller tygkant och fjäderkant nästan helt på undersidan.'),
 ('skulderfjädrar','Skulderfjädrar','SKULDERFJADRAR',6,'#74427F','#E4D1EB','Täck snörningen sist. Låt fjädrarna över fästet gå att lyfta för att lossa vingen och håll själva leden fri.')]
doc=ezdxf.readfile(out/'Vingkontur-mm.dxf')
for key,lab,n,ind,*_ in items:
 doc.layers.add(n,color=ind)
 for a in layers[key]:doc.modelspace().add_lwpolyline(a,close=True,dxfattribs={'layer':n})
file=out/'Fjaderlager-mm.dxf';doc.saveas(file)
assert not ezdxf.readfile(file).audit().has_errors
p.c=c=Canvas(str(out/'Fjaderlager-A3.pdf'),pagesize=(420*mm,297*mm));c.setTitle('Kråkan M34 • Fjäderlager')
for i in [None,0,1,2,3,4]:
 c.scale(mm,mm)
 text(16,282,'KRÅKAN    /    M34      •      FJÄDERDRÄKT     /     '+('ÖVERSIKT' if i is None else 'LAGER %d AV 5'%(i+1)),12,True,green)
 text(16,269,'Så överlappar fjädrarna' if i is None else items[i][1],24,True)
 text(331,282,'A3    /    100 %    /    mm',11,True,grey);scale(352,267)
 line(16,263,404,263,green,.48)
 path(feather+o,muted,.25,True,fog)
 path(cloth+o,grey,.25,True,'#FFFFFF')
 for j,(key,lab,n,ind,col,fill,hint) in enumerate(items):
  if i is not None and j!=i:continue
  for a in layers[key]:
   c.saveState();path(a+o,col,.49,True,toColor(fill).clone(alpha=.51 if i is None else .84));c.restoreState()
 if i is None:
  for key,lab,n,ind,col,fill,hint in items:path(np.array(layers[key][0])+o,col,.53,True)
 c.setDash(2.5,1.2);path(cloth+o,ink,.65,True);c.setDash()
 for t in (0,50,100,150,200,250,294.18):
  x=68+t;line(x,160,x,166,ink,.36);text(x,169,('294,2' if t>280 else str(t)),10,True,ink,True)
 line(68,163,362.18,163,ink,.36)
 reg(68,163);dot(362.18,163,1.5,ink)
 for j,(key,lab,n,ind,col,fill,hint) in enumerate(items):
  x=18+78*j
  if i in (None,j):path([(x,247),(x+7,247),(x+7,253),(x,253)],col,.48,True,fill)
  text(x+10,248.3,str(j+1)+'   '+lab,11,True,col if i in (None,j) else muted)
 line(16,60,404,60,green,.4)
 text(16,49,'Streckad linje visar tygstommen. Det orange korset markerar skulderleden.',14,True)
 text(16,37,items[i][-1] if i is not None else 'Börja med slagpennorna och arbeta mot skuldran. Använd samma nollpunkt och linje till tygspetsen när du lägger bladen på varandra.',12)
 text(16,25,'Varje färgyta visar den samlade konturen av en fjädergrupp i sidovy. Fjädrarnas inbördes överlapp och fästpunkter väljs vid monteringen.',11)
 text(16,14,'Vänster vinge    •    Spegelvänd för höger sida    •    Mått i mm    •    För klippning av tyget finns ett separat A4-mönster.',10,False,grey)
 c.showPage()
c.save()
