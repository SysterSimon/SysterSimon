from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Koppling.pdf'),pagesize=A4);c.setTitle('Kråkan M38 • Servokoppling')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M38     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
 text(38,85,title,24,True);line(101,teal)
 text(39,811,'Beräkningsunderlag     •     Mått i mm     •     Ingen fysisk provning',9,False,gray)
def body(y,lines):
 for j,l in enumerate(lines):text(39,y+15*j,l,10,False,gray)
def table(y,xs,rows):
 for j,row in enumerate(rows):
  y1=y+24*j
  for i,s in enumerate(row):text(xs[i],y1,s,9.5,j==0,teal if j==0 else dark,int(i>0))
  line(y1+7)
def photo(x,y,w,n,ratio):
 h=w*ratio;c.drawImage(str(out/'Bilder'/(n+'.png')),x,842-y-h,width=w,height=h)
header(1,'Servots koppling till benet')
photo(39,118,517,'Isar',602/1440)
for x,t in zip([106,242,285,346,390,438,501],['04 + 16','05','06','17','52','53','18']):text(x,352,t,10,True,teal,2)
body(382,['Från vänster syns servot med utgående axel, det bearbetade navet, drevet, stödlagret,',
'excentern, brickan och centralskruven. Turkos visar de två ändrade aluminiumdelarna.',
'Sidostycket, kuggsektorn och det genomskinliga staget är utelämnade i sprängvyn.'])
text(39,452,'Montering per sida',14,True)
body(478,['1.  Använd ett metallhorn med fabriksprofil som passar det aktuella servot. Behåll tandningen.',
'     Bearbeta utsidan enligt sidan 2. Sätt nav 05 i drevets sexkant med halsen mot servot.',
'2.  För drevets tapp genom 688ZZ i sidostycket. Lagret ska linjera med servoaxeln.',
'     Rikta drevet mot kuggsektorn. Sätt excenter 52 på den utstickande sexkanten.',
'3.  Vid 40° höftvinkel ska excenterns centrum ligga 0,647 mm bakåt och 2,929 mm nedåt',
'     från servoaxeln i kroppens koordinater. Samma riktning gäller på båda sidor.',
'4.  För staget över excentern. Brickan ska ligga mot excentern och lämna staget rörligt.',
'     Skruven måste klämma ihop delarna utan att bottna i servoaxeln.'])
line(610)
text(39,639,'Centralskruven kräver rätt gängdjup',13,True)
body(664,['Den modellerade skruven har M3-gänga och längden 19,5 mm under huvudet. Avståndet',
'från skruvens anliggningsyta till axeländen är 16,05 mm. Då återstår 3,45 mm i axeln och',
'0,65 mm till servohuset. Detta är ett längdförslag. Gängans verkliga djup är okänt.',
'',
'Välj längd efter uppmätt avstånd plus erforderligt ingrepp. Lämna marginal för skruvspets',
'och ofullständiga gängor. Säkerställ rätt gängtyp, åtdragning och låsning före belastning.',
'Vid 40° är en rak verktygsväg Ø6 fri i det mekaniska montaget med ytterdräkten avtagen.'])
c.showPage()
header(2,'Navets mått och beräknat spel')
photo(39,119,252,'Nav',894/1440)
text(311,137,'05   /   Bearbetat servohorn',11,True,teal)
for j,t in enumerate(['Total längd 4,65 • hals Ø8,60 × 2,65','Sexkant 12,10 över plana sidor','Sexkantens längd 2,00 • hörn R0,25','Övergång mot hals R0,20','Axelände till bakre plan 1,00','Centralt frigångshål Ø3,30','Fabrikstandningens djup 3,65 i modellen']):
 text(311,161+17*j,t,9.5,False,gray)
body(306,['Utgångsämnet behöver en sammanhängande skiva minst Ø14,1 × 2,0 och en tillräckligt grov',
'hals. Hål, försänkningar och slitsar får inte skära in i den färdiga formen. Det släta hålet i',
'STEP är ett reserverat utrymme för fabrikens tandning. Borra aldrig bort tandningen.',
'Ingen specifik hornmodell har kunnat måttverifieras.'])
line(371)
text(39,400,'Passning mellan två sexkanter',14,True)
table(433,[39,254,349,451,555],[
('Par','Hane','Hona','Spel M37','Spel M38'),
('05 mot drev 06','12,100','12,120','2,016°','0,343°'),
('Drev 06 mot 52','6,600','6,620','2,451°','0,604°')])
body(512,['Måtten gäller över plana sidor. Vinkelspelen avser en hel riktningsväxling. Excentern behåller',
'sin förskjutning 3,00 mm. Välj passning parvis. Med ±0,005 mm per nyckelvidd blir skillnaden',
'0,010–0,030 mm per par. Så snäva passningar kräver precisionsbearbetning och mätning.',
'',
'I 161 höftlägen mellan 25° och 65° ger de båda fattningarna upp till 0,38 mm vertikalt spel',
'vid hjulcentrum i kroppens koordinater. M37 gav 1,96 mm. Med angivna toleranser blir',
'intervallet för största spel 0,19–0,57 mm. Servoväxel, övriga leder och böjning tillkommer.'])
line(629)
text(39,659,'Rörelse och belastning',14,True)
body(685,['Höftens 40° motsvarar 112,73° på servot. Vid 25 tänder kan närmaste tand ge upp till 7,2°',
'förskjutning av mittläget. För att täcka det krävs 127,13° symmetrisk slagvinkel före extra',
'marginal. Faktisk tandning och användbart servoslag är fortfarande öppna.',
'',
'Rörelsemodellen ger som mest 0,43 Nm vid jämn last och 0,75 Nm vid 75 % last på ett ben.',
'Det verkliga hornets hållfasthet och servots tillåtna kontinuerliga moment är okända.'])
c.showPage();c.save()
