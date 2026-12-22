from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Hjul.pdf'),pagesize=A4);c.setTitle('Kråkan M40 • Hjul och viktbudget')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M40     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  3',10,True,gray,1)
 text(38,85,title,24,True);line(101,teal)
 text(39,811,'Beräkningsunderlag     •     Mått i mm     •     Ingen fysisk provning',9,False,gray)
def body(y,lines):
 for j,l in enumerate(lines):text(39,y+15*j,l,10,False,gray)
def table(y,xs,rows):
 for j,row in enumerate(rows):
  y1=y+24*j
  for i,s in enumerate(row):text(xs[i],y1,s,9.5,j==0,teal if j==0 else dark,int(i>0))
  line(y1+7)
def photo(x,y,w,n):
 h=w*(635/1504 if n=='Hjul' else 706/1080)
 c.drawImage(str(out/'Bilder'/(n+'.png')),x,842-y-h,width=w,height=h)
def title(y,t):text(39,y,t,14,True)
def num(x,caption,t):
 text(x,395,t,20,True,teal);text(x,414,caption,9,False,gray)
header(1,'Lättare hjul med samma ytterform')
photo(39,118,517,'Hjul')
for x,t in [(148,'15   Motorhatt'),(259,'02   Lagerhus'),(395,'03   Fälg'),(497,'04   Medbringare')]:text(x,352,t,9,True,teal,2)
num(39,'Beräknad totalmassa','2 352 g')
num(216,'Sparat på två sidor','44,8 g')
num(397,'Kvar till viktmålet','48,0 g')
line(435)
title(467,'Vad ändrades på varje sida?')
table(497,[39,251,352,453,555],[
('Del','Material','M39','M40','Sparat'),
('15   Motorhatt','PETG','18,52 g','13,06 g','5,47 g'),
('02   Lagerhus','Aluminium','47,89 g','40,72 g','7,17 g'),
('03   Fälg','PETG','46,58 g','42,15 g','4,42 g'),
('04   Medbringare','Aluminium','36,32 g','30,96 g','5,36 g')])
body(631,['Däcket är fortfarande Ø100 mm. Spårvidden är 180 mm och hjulen drivs oberoende.',
'Bilden visar de fyra ändrade delarna från vänster hjul. Färgerna används i ritningen.',
'',
'De båda hjulmodulerna med hjul väger tillsammans cirka 725 g i modellen. Tröghetsmomentet',
'för den roterande delen av ett hjul minskar med 5,7 %. Motorns rotor ingår inte i det talet.',
'',
'Helmodellen innehåller 369 solider. I vänster hjulmodul kontrollerades 64 par av delar med',
'överlappande omslutande lådor. Inget av dessa par hade en gemensam positiv volym.'])
c.showPage()
header(2,'Ändringar bakom hjulskydden')
for x,y,k,n,t in [(39,124,'Lagerhus','02    Lagerhus','Fyra öppningar på 18 × 10 med R4.'),(303,124,'Motorhatt','15    Motorhatt','Vägg 1,45 mm och urtag på flänsen.'),(39,376,'Falg','03    Fälg','Livet bakom ekrarna är nu 2,20 mm.'),(303,376,'Medbringare','04    Medbringare','Urtag runt fästena, 2,20 mm kvar.')]:
 text(x,y,n,11,True,teal)
 photo(x,y+13,253,k)
 text(x+62,y+193,'M39',9,True,gray,2);text(x+190,y+193,'M40',9,True,teal,2)
 text(x,y+214,t,9.5,False,gray)
line(614)
title(644,'Välj ett av de två utskriftsunderlagen')
body(671,['Hjuldelar.3mf innehåller två fälgar i färdigt nominellt mått och två motorhattar.',
'Hjuldelar-Raamne.3mf innehåller i stället fälgar med material kvar för efterbearbetning.',
'Båda filerna ryms på 220 × 220 mm före stöd och kant. Suffixet -H anger höger sida.',
'',
'Medbringare och lagerhus ska bearbetas i metall. Kontrollera tillverkningsmått, lagerspel,',
'limfog och gängdjup mot verkliga komponenter. Hjulens montering och shims följer M32.',
'Två 6806-lager per sida bär hjulet. Hjulen saknar gemensam axel.'])
c.showPage()
header(3,'Viktmarginal och styvhet')
title(134,'Vad bygger de 2 352 grammen på?')
table(165,[39,555],[
('Underlag','Vikt'),
('Geometri och materialdensitet','987,4 g'),
('Schabloner för köpdelar','678,4 g'),
('Kablage, förband och monteringsreserv','210,0 g'),
('Dräkt, buk och andra uppskattningar','201,7 g'),
('Befintligt huvud och hals enligt uppgift','140,0 g'),
('Övriga modellvärden från tidigare revisioner','134,5 g')])
body(342,['Viktmålet är 2 400 g. Med 104 g per hjulmotor och 180 g för 3S-paketet återstår cirka 48 g.',
'Med 115 g per motor och ett paket på 200 g blir totalen 2 394 g. Ytterligare 10 g skulle då',
'ge en totalmassa på 2 404 g. Dessa räknefall låser inget komponentval.'])
line(395)
title(425,'Beräknad fjädring vid 30 N radiell last')
import csv
rows=list(csv.reader((out/'Data/FalgFin.csv').open(),delimiter=';'))[1:]
assert len(rows)==50
def value(n,col):return max(float(x[col]) for x in rows if x[0]==n)
def fmt(x,m=3):return str(format(x,'.%df'%m)).replace('.',',')
table(457,[39,318,434,555],[
('Del','Lastfall','M39','M40'),
('Lagerhus','12 riktningar','0,54 µm','0,93 µm'),
('Fälg','25 riktningar',fmt(value('old',4))+' mm',fmt(value('new',4))+' mm')])
body(544,['Tabellen visar de största lastviktade förskjutningarna. Lagerhuset är fixerat vid skruvsätena.',
'För fälgen antas en styv infästning vid lagerhylsan. Beräkningarna gäller varje del för sig.',
'En utskriven fälg kan ha annan styvhet längs och tvärs lagren.',
'',
'De lokala spänningstopparna varierar med nätets täthet. Modellens resultat räcker inte för',
'att avgöra hur delarna tål upprepade stötar. Medbringare, motorhatt, förband, däck och',
'hela den monterade enheten behöver bedömas separat innan konstruktionen kan godkännas.'])
line(661)
title(691,'Hukning och stjärtstöd')
body(718,['I den uppdaterade rörelsemodellen tar skon cirka 1,01 N i vila. Under sänkning och resning',
'krävs som mest cirka 0,097 Nm per hjul och 0,43 Nm per benservo vid jämnt fördelad last.',
'Balansering vid en störning kan kräva större moment. Motorval och strömmarginal är öppna.'])
c.showPage();c.save()
