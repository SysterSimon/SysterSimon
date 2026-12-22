from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image
root=Path(__file__).resolve().parents[1]
for name,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
C=Canvas(str(root/'Nav-M32.pdf'),pagesize=(595,842));C.setTitle('Kråkan M32 • Hjulnav');C.setAuthor('Kråkan')
navy='#192D3E';mint='#047368';ash='#486175';ice='#E7F1F4';rust='#983D1A'
def box(x,y,w,h,c):C.setFillColor(HexColor(c));C.rect(x,842-y-h,w,h,fill=1,stroke=0)
def txt(x,y,t,z=10,b=False,c=navy):
 C.setFillColor(HexColor(c));C.setFont('B' if b else 'R',z);C.drawString(x,842-y,t)
def par(x,y,w,t,z=10,c=navy):
 for line in simpleSplit(t,'R',z,w):txt(x,y,line,z,False,c);y+=z*1.48
 return y
def pic(n,x,y,w,h):
 path=str(root/'Bilder'/(n+'.png'));a,b=Image.open(path).size;f=min(w/a,h/b)
 C.drawImage(path,x+(w-f*a)/2,842-y-(h+f*b)/2,f*a,f*b)
def page(i,topic,title):
 box(0,0,595,6,mint);txt(35,34,'K R Å K A N    /    M 3 2',10,1,mint);txt(359,34,topic.upper(),9,1,ash)
 txt(35,77,title,24,1);box(35,798,525,1,ice);txt(35,818,'Konstruktion för granskning   •   Mått i mm   •   Ej fysiskt provad',8,False,ash);txt(523,818,f'0{i} / 04',8,1,mint)
def table(y,widths,rows):
 for j,row in enumerate(rows):
  box(35,y,525,25,navy if not j else ice if j%2 else '#F4F7F9')
  x=35
  for t,w in zip(row,widths):
   assert fm.stringWidth(t,'B' if j==0 else 'R',9)<w-8,(w,t)
   txt(x+6,y+16,t,9,j==0,'#ffffff' if not j else navy);x+=w
  y+=25
def note(y,h,t):
 box(35,y,525,h,'#FCF0E7');box(35,y,3,h,rust);z=par(49,y+19,495,t,9.5,rust);assert z<y+h+8
page(1,'01    Hjulmodul','Hjul med separat lagring')
par(35,104,525,'Hjulet bärs av två kullager på en fast tapp runt motoraxeln. Motoraxeln driver hjulet via en sexkant. De två hjulmodulerna är spegelvända och fungerar oberoende av varandra.')
pic('Sprangvy',35,142,525,288)
txt(35,457,'Från benet mot hjulets utsida',11,1,mint)
par(35,476,525,'Lagerhus, fälg, turkos lagerhylsa, två 6806-lager, inre justerbricka, låsring, yttre justerbricka och medbringare. Motor, däck, skruvar och navkåpa är dolda i sprängskissen.',9.5)
table(516,[151,56,128,190],[['Del','Antal¹','Utförande','Mått eller uppgift'],['36   Lagerhus','2','Aluminium','Tapp Ø29,985 nominellt'],['48   Fälg','2','Utskriven, bearbetas','Ø86 × 19 före däck'],['55   Lagerhylsa','2','Aluminium','Säte Ø42 i monterat skick'],['08   Kullager','4','6806, tätat','Ø30 / Ø42 × 7'],['56   Inre bricka','2','Stål','Ø30,20 / Ø33,10'],['05   Låsring','2','Aluminium','Tre försänkta M2'],['57   Yttre bricka','2','Stål','Ø38,30 / Ø41,60'],['39   Medbringare','2','Aluminium','Invändig sexkant NV12,25']])
txt(35,766,'¹ Antal för båda hjulen. Bricktjocklekarna väljs separat. I CAD visas 0,15 mm.',9,False,ash)
C.showPage()
page(2,'02    Passningar','Så hålls lagren på plats')
pic('Detalj',35,95,525,266)
par(35,384,525,'Lagerhusets fasta tapp visas i mörkgrått. Den turkosa hylsan följer fälgen runt. Låsringen håller kvar innerringarna. Den blå medbringaren begränsar ytterringarnas rörelse. Den lilla guldfärgade sexkanten överför drivmomentet.',9.5)
txt(35,449,'Välj två brickor per hjul',12,1,mint)
par(35,469,525,'Mät avståndet mellan respektive anslag och summan av de två aktuella ringbredderna. Beräkna brickan som avståndet minus ringbredderna minus 0,05 mm. Välj närmaste tjocklek i steg om 0,02 mm och kontrollera restspelet. Vid exakt nominella mått kan en 0,15 mm bricka användas.',9.5)
table(532,[117,95,123,95,95],[['Exempel','Säte','Ringpar','Bricka','Restspel'],['Nominellt','14,20','14,00','0,15','0,05'],['Fall A','14,17','13,96','0,16','0,05'],['Fall B','14,23','13,90','0,28','0,05']])
par(35,656,525,'Avsikten är 0,04–0,06 mm mellan ringpaket och axialstopp i vardera kedjan. Detta anger inte lagrets interna spel eller hjulens totala sidospel. Båda lagren ligger intill varandra med centrumavstånd 7 mm. Matcha ringbredderna så att lagren inte förspänns mot varandra.',9.5)
note(714,64,'Hylsans säte visas vid monterad diameter. Välj slutlig passning för de verkliga lagrens toleransklass, interna spel och temperatur. Kontrollera tillverkarens anslagsdiametrar och tätningsytor. Tätningsspåren i modellen är illustrativa.')
C.showPage()
page(3,'03    Montering','Montera i rätt ordning')
pic('Genomskarning',35,95,525,252)
def step(n,y,label,body):
 box(35,y-13,22,22,mint);txt(42,y+2,str(n),10,1,'#FFFFFF')
 txt(69,y,label,10.5,1)
 h=par(69,y+17,483,body,9.25,ash);return h+13
y=step(1,370,'Förbered fälgen och hylsan','Bearbeta fälgens steg till Ø43,30 och Ø44,40. Utgå från Ø42,30 och Ø43,40 på råämnet. Prova in hylsans Ø43,10 och Ø44,20. Rikta hylsan i fixtur och limma med 0,10 mm radiell fog. Låt härda. Slutbearbeta lagersätet och montera lagren med verktyg mot ytterringen.')
y=step(2,y,'Montera motorn och lås sexkanten','Sätt motorn i lagerhuset. Montera motorfästets två skruvar. Rikta sexkantens stoppskruv mot axelplanet och vrid hela axeln tills nyckeln når skruven genom Ø3,90-porten. Säkra skruven innan hjulet skjuts på. För på innerskyddet före fälgen.')
y=step(3,y,'Skjut på hjul och lager tillsammans','För de två innerringarna över tappen. Belastningen vid montering får inte gå genom kulorna. Lägg in bricka 56 och montera låsring 05 med tre försänkta skruvar. Kontrollera att skruvhuvudena ligger i plan med ringen.')
y=step(4,y,'Montera drivsidan sist','Lägg i bricka 57. Rikta in sexkanten och sätt på medbringare 39. Montera de fyra hjulskruvarna och muttrarna. Kontrollera frigång, kast och axialspelet före navkåpan. Vid service av motoraxelns låsskruv måste hela hjulpaketet tas av.')
print('end',y)
note(710,65,'CAD-provet gav 0,95 mm radiell marginal för ett Ø2 mm verktyg i porten. När första lagret är monterat blockerar det porten. Medbringaren täcker alla tre låsringsskruvarna. Ingen skruv ska behöva nås genom ett lager.')
C.showPage()
page(4,'04    Drivning','Glappet vid riktningsbyte')
par(35,105,525,'Vid balansreglering byter motorn ofta riktning. En lös sexkant kan då vrida sig en bit innan den får kontakt igen. Tabellen visar två tätare provnav och det nuvarande navet i samma medbringare.',10)
table(158,[113,97,96,98,121],[['Navmått','D-hål¹','Spel/sida','Vridning²','Båge vid däck'],['NV12,00','Ø4,08','0,125 mm','4,27°','3,73 mm'],['NV12,15','Ø4,02','0,050 mm','1,65°','1,44 mm'],['NV12,20','Ø4,02','0,025 mm','0,82°','0,71 mm']])
par(35,279,525,'¹ Nominell rund del före planet. ² Full vändning mellan två anliggningar med perfekt centrerade, skarpa och styva sexkanter. Båglängden avser en hjulradie på 50 mm. Växellådans eget glapp och elasticitet tillkommer.',9,ash)
txt(35,345,'Vilket nav är rimligt?',12,1,mint)
par(35,366,525,'NV12,15 är mitt förstahandsval för vidare konstruktionsarbete. Med 0,010 mm radiellt spel i D-hålet och 0,010 mm antaget tillverkningsfel återstår 0,030 mm för centreringsfel. NV12,20 lämnar bara 0,005 mm. Vid större fel kan motoraxeln tvingas bära sidolast.',9.5)
par(35,428,525,'Referensmotorns Ø7-styrning i Ø7,4-hålet ger hela 0,20 mm radiell rörelsemån före låsning. Styrningen ensam garanterar alltså inget av navalternativen. Behåll NV12,00 i huvudmodellen tills motorflänsen är bekräftad. En centrerad infästning eller en koppling som tillåter förskjutning behövs.',9.5)
txt(35,513,'Last och vikt',12,1,mint)
par(35,535,525,'Med 75 % av vikten på ena hjulet, en acceleration på 1,5 m/s² och ogynnsamma sidokrafter blir största beräknade radiella reaktionen 47 N i ett lager. Vid dubblerad last blir den 94 N. Detta är ett lastfall för urval av lager. Livslängd, stötar, passning och tätningsfriktion behöver bedömas separat.',9.5)
par(35,614,525,'Totalmassan är uppskattad till 2 393 g med 22 g per lager och 210 g avsatt för bland annat el och förband. Om varje lager i stället väger 25 g blir totalen cirka 2 405 g. Med allt annat oförändrat går gränsen vid 23,69 g per lager.',9.5)
note(697,77,'Hjulväxelns utväxling är fortfarande öppen. För låg fart föreslås Pololu 25D HP 12 V med 48 CPR och 47:1. Verifiera aktuell måttritning, skruvdjup, axelplan, tillåten last och verklig ström innan tillverkning. Ingen balansprovning eller motorbeställning har gjorts.')
C.save()
