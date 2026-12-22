from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image
root=Path(__file__).resolve().parents[1]
for name,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
C=Canvas(str(root/'Krakan.pdf'),pagesize=(595,842));C.setTitle('Kråkan M30 • Mekanisk konstruktion');C.setAuthor('Kråkan')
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
 box(0,0,595,6,mint);txt(35,34,'K R Å K A N    /    M 3 0',10,1,mint);txt(359,34,topic.upper(),9,1,ash)
 txt(35,77,title,24,1);box(35,798,525,1,ice);txt(35,818,'Konstruktion för granskning   •   Mått i mm   •   Ej fysiskt provad',8,False,ash);txt(523,818,f'0{i} / 08',8,1,mint)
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
page(1,'01    Form och mått','Kråkan med femlänksben')
pic('Helbild',35,95,525,441)
for x,a,t in [(35,'514 × 233 × 486','Längd, bredd och höjd'),(248,'2,385 kg','Beräknad totalmassa'),(420,'53,0 mm','Höftens höjdskillnad')]:
 txt(x,569,a,15,1,mint);txt(x,586,t,8.5,False,ash)
txt(35,625,'Din skalle på 140 mm fungerar i silhuetten',14,1)
par(35,648,524,'Halsen lutar 29° framåt. Kilen tar emot en 60 mm bred och 50 mm djup hals med 165 mm till nackleden. Den stora näbben får plats mot ett kraftigt bröst. Hätta och yviga strupfjädrar döljer övergången. Yttermåtten gäller filmens första läge. Huvud, hals och servon ingår med totalt 140 g före dräkt.')
note(724,54,'Nackleden behöver kunna kompensera för kilens lutning. Fästhål och rörelseomfång är fortfarande okända. Bilden visar en rekonstruerad huvudform utifrån fotona.')
C.showPage()
page(2,'02    Motorval','Drivning för lugn körning')
pic('Nav',35,97,245,233);pic('Ben',300,97,255,233)
txt(35,349,'Ett eget motorhus per hjul',10,1,mint);txt(300,349,'Ett eget höftservo per ben',10,1,mint)
par(35,377,520,'Förslaget är två Pololu 25D HP 12 V med 48 CPR-givare och var sitt DRV8874. Jag rekommenderar 47:1 för låg fart. Den drar mindre ström vid samma hjulmoment. 34:1 ger större fartreserv. Samma lagerhus passar båda måttmodellerna.')
table(443,[125,97,100,100,103],[['Växel','Tomgång','Ström','0,45 m/s','0,65 m/s'],['47:1','220 rpm','1,40 A','8,36 V','10,45 V'],['34:1','300 rpm','1,86 A','8,46 V','9,99 V']])
par(35,541,525,'Tabellen visar beräknad batterispänning som krävs vid 0,360 Nm per hjul. Antagen varm brygga 0,4 Ω och 0,2 V ledningsfall. Vid 9,6 V under last klarar båda målet i 0,45 m/s. Ingen av dem har hela momentreserven kvar i 0,65 m/s.',9.5,ash)
txt(35,624,'Vad hjulmodulen kräver',13,1)
par(35,647,525,'Två lager 30 × 42 × 7 per hjul håller uppe lasten. Motorn driver ett separat sexkantsnav på Ø4 D-axel. Spårvidden är 180 mm och däcken är Ø100. Mellan motorhattarna finns 10 mm luft i symmetriskt läge. Varje sida kan drivas och höjas för sig.')
note(722,56,'Motorvalet väntar på ditt besked. Motorvärdena är beräkningsantaganden. Slutligt nav, skruvlåsning, axelspel och värmeavledning återstår före tillverkning.')
C.showPage()
page(3,'03    Montering','Kort, kablar och service')
pic('Kablar',35,95,258,233);pic('Service',303,95,257,233)
txt(35,348,'Kabelvägar i grundläget',10,1,mint);txt(303,348,'Lucka och hylla lyfts uppåt',10,1,mint)
table(369,[123,194,208],[['Placering','Utrustning','Reserverat i modellen'],['Under hyllan','3S1P med BMS, två DRV8874','80 × 39,6 × 37 för batteripaketet'],['På bottenplattan','ICM-42688-P på styv fot','4 mm för lödning och 12 för kabel'],['På hyllan','ESP32-S3 och PCA9685','4 för lödning och 21 vid servostift'],['På hyllans sidor','6 V servomatning, 5 V logik','18 × 11 × 9 per kabelutgång']])
txt(35,534,'Så öppnas ryggen',13,1)
par(35,558,522,'Frigör dräktens överlapp och lyft magnetluckan. När strömmen är bruten och kablarna lossade kan de fyra M3 × 60 tas ur. Hyllan kan lyftas 108 mm med minst 3,15 mm nominellt spel när stolparna är undan. Lösgör sedan batteribanden. Paketet har 3,1 mm sidospel mot de bakre stolparna.')
par(35,644,522,'De 19 banorna beskriver kabelutrymme. En 304 mm fri båge på vardera sidan tar upp benets rörelse. Minsta beräknade böjradie är 14,9 mm för hjulkablarna. Kontaktdon och dragavlastning kräver ytterligare längd.')
note(723,57,'Orange komponenter har preliminära mått. Slutmodell för brytare, säkringshållare och servomatning, samt åtkomst till huvudbrytaren, återstår. Inga kort är elektriskt validerade.')
C.showPage()
page(4,'04    Kontroll','Rörelse och hållfasthet')
pic('Slag',35,95,525,176)
for x,n in [(44,'30°   Huk'),(222,'45°   Normalläge'),(400,'65°   Högsta läge')]:txt(x,291,n,10,1,mint)
par(35,317,525,'I 71 lägen per ben är det minsta uppmätta avståndet mellan det diskreta staget och stommen 1,75 mm. Vid 8° tvärfall hamnar höfterna på ungefär 36,3° och 53,4°. Då ligger det ena navet 12,9 mm framför det andra. Beräkningen gäller stillastående på ett plant tvärfall.')
table(389,[228,130,167],[['Lastfall','Servo per sida','Bedömning'],['Lugn rörelse, 10 s','0,32 Nm','Topp i rörelsemodellen'],['Resning på 1,2 s, 60 % last','0,69 Nm','Liten reserv'],['Resning på 1,2 s, 75 % last','0,87 Nm','Hög andel av stoppmoment']])
par(35,513,525,'MG996R har antagits ge 1,08 Nm vid stopp på 6 V. Det värdet gäller en blockerad axel. Tillåtet kontinuerligt moment är okänt. De två sista fallen lägger konservativt hela massan på benen och kombinerar resningen med 1,5 m/s² framåt.',9.5,ash)
txt(35,597,'Vingar och organiskt yttre',13,1)
par(35,622,525,'Vingens diskreta lyft på 5,2° kräver cirka 8,6° på servot med ett 40,37 mm långt stag mellan ledcentrumen. Lätt ripstop, överlappande tygfjädrar och en mjuk halskrage håller tyget följsamt. Lämna ledytor och däck fria. Fästena för kuländarna behöver detaljritas.')
note(718,61,'Modellen visar en möjlig rörelse. Verklig balans, grepp vid sväng, verkligt servospel, temperaturer och hållfasthet vid stöt ingår inte i verifieringen. Underlag och källor finns i Las-mig.md.')
C.showPage()
page(5,'05    Femlänk','En excenter per höft')
pic('Sprangvy',35,95,260,235);pic('Falg',305,95,255,235)
txt(35,349,'Excenter och genomskinligt stag',10,1,mint);txt(305,349,'Fälg 48 från utsidan',10,1,mint)
par(35,377,523,'Det 22-tandade servodrevet driver en sektor med delning för 62 tänder. På drevets utsida flyttar en excenter stagets övre ledcentrum. Drevet låser rörelsernas förhållande. Därför räcker ett servo per ben även med fem länkar.')
table(444,[175,133,217],[['Del','Mått','Montering'],['Drev 51 och lager 688ZZ','Ø7,98 / Ø8 mm','För tappen genom lagret'],['Excenter 52','3 mm förskjutning','Rikta enligt fasritningen i CAD'],['Stag 54, klar PC','114,25 mellan hål','Ø16,48 över Ø16,30'],['Bricka 53 och centrum 18','Ø25,2 och M3 × 20','Håll staget fritt från klämning']])
txt(35,605,'Vikt och passning',13,1)
par(35,629,522,'Den nya fälgen väger beräknat 50,9 g mot 74,6 g i M29. Tillsammans med urtagen i medbringaren ger det plats för excenterns extra massa. Vid ±1° fasfel, ±0,10 mm staglängd och ±0,03 mm excentermått avviker navets läge upp till 0,71 mm per riktning i beräkningen.')
note(721,57,'Viktmarginalen är cirka 15 g inklusive reserver. Ett annat material eller en annan motor kan överskrida 2,4 kg. Lagersätet, sexkanten och excentern är avsedda för bearbetning.')
C.showPage()
page(6,'06    Stabilitet','Kan hjulen fånga en lutning?')
import numpy as np
from math import degrees
def line(x,y,x2,y2,c=ice,w=1):
 C.setStrokeColor(HexColor(c));C.setLineWidth(w);C.line(x,842-y,x2,842-y2)
par(35,114,520,'Räknefallet börjar 5° från den framräknade jämvikten med benen låsta vid 45°. Hjulen står stilla vid start. I denna modell kan de fånga rörelsen vid kort fördröjning. Vid 40 ms fördröjning misslyckas samma återkoppling.')
txt(35,192,'Tippfel i grader vid 10 ms fördröjning',12,1)
data=np.loadtxt(root/'Data'/'Forlopp.csv',delimiter=';',skiprows=1)
d=data[(data[:,0]==45)&(data[:,1]==47)]
def point(t,a):return (69+474*t/2,224+145*(5.5-a)/8)
for y in [5,4,3,2,1,0,-1,-2]:
 x,z=point(0,y);line(x,z,543,z,ash if y==0 else ice);txt(49,z+3,str(y),8,False,ash)
for j in range(5):
 x,y=point(j*.5,-2.5);txt(x-6,y+12,str(j*.5).replace('.',',')+' s',8,False,ash)
for a,b in zip(d[:200],d[1:201]):line(*point(a[2],a[5]),*point(b[2],b[5]),mint,1.8)
table(419,[116,123,128,158],[['Fördröjning','Förflyttning¹','Moment per hjul¹','Tillbaka i vila²'],['10 ms','34 mm','0,20 Nm','1,42 s'],['20 ms','37 mm','0,22 Nm','1,39 s'],['40 ms','104 mm','0,41 Nm','Avbruten vid 22°']])
par(35,541,523,'¹ Högsta absoluta värden under simuleringen. ² Felet är sedan mindre än 0,3°, hastigheten under 15 mm/s och avståndet till utgångsläget under 10 mm i minst 0,5 s till simuleringens slut.',9,ash)
txt(35,615,'Vad beräkningen täcker',13,1)
par(35,639,525,'Förenklad tvåhjulspendel med beräknad tröghet, ideal mätning, motorrespons 12 ms och nominell strömgräns 2,1 A per hjul i modellen. Valet 47:1 och 9,6 V är ett räknefall. De båda motoralternativen jämförs i Balans.csv.')
note(723,57,'Vid 10 ms behövs ett friktionstal på cirka 0,28. Verkligt grepp, däckens deformation, glapp, sensorns mätfel och rörelse i halsen är okända. Ingen programvara är installerad.')
C.showPage()
page(7,'07    Elmontage','Matning och signalvägar')
def node(x,y,w,title,sub,clr=ice):
 box(x,y,w,42,clr);txt(x+7,y+16,title,9,1,navy);txt(x+7,y+32,sub,8,False,ash)
def link(*p,color=mint):
 for u,v in zip(p,p[1:]):line(*u,*v,color,1.6)
def dot(x,y,c=mint):
 C.setFillColor(HexColor(c));C.circle(x,842-y,2.4,stroke=0,fill=1)
txt(35,109,'Kraftfördelning  /  gemensam retur till paketets skyddade minus',10,1,mint)
node(35,130,116,'B1   3S1P + BMS','9,6–12,6 V i studien');node(183,130,110,'F1   Säkring','Nära B1');node(325,130,116,'S1   Huvudbrytare','För likström')
link((151,151),(183,151));link((293,151),(325,151));link((441,151),(553,151),(553,363))
for y,a1,b1,a2,b2,a3,b3 in [(198,'M1   Vänster','Motor ±','D1   DRV8874','OUT1 / OUT2','VM1','Motorbuss'),(249,'M2   Höger','Motor ±','D2   DRV8874','OUT1 / OUT2','VM2','Motorbuss'),(300,'Höger + vänster','MG996R','Servofördelning','Separata returer','U1   UBEC','6 V'),(351,'ESP32-S3','5 V-ingång','Givare, vingar¹','Egna grenar','U2   Buck','5 V')]:
 node(35,y,124,a1,b1);node(201,y,136,a2,b2);node(390,y,127,a3,b3)
 link((517,y+21),(553,y+21));dot(553,y+21)
 if y!=351:link((159,y+21),(201,y+21));link((337,y+21),(390,y+21))
 else:link((390,372),(365,372),(337,372));link((365,372),(365,409),(175,409),(175,372),(159,372));dot(365,372)
link((553,363),(553,372))
txt(35,439,'Signaler  /  logiknivå 3,3 V',10,1,mint)
table(456,[164,158,203],[['Utgång','Väg','Mottagare'],['ESP32-S3','SDA, SCL • I²C','PCA9685 och ICM-42688-P'],['ESP32-S3','PH, EN per sida','D1 och D2 i PH/EN-läge'],['Givare M1 och M2','A/B via nivåanpassning','ESP32-S3 • fyra ingångar'],['PCA9685','PWM 4–5 och 6–7','Höfter och vingar'],['PCA9685','PWM 8–11 reserverade','Befintlig hals och näbb¹']])
par(35,630,525,'¹ Kontrollera varje servos matning och logiknivå. Håll matningen för 5 V och 6 V åtskild. Endast styrsignal och gemensam jord från PCA till servona. Använd separata kablar för lastströmmen. Halsens matning väljs efter servotyp. Alla signaler behöver en gemensam jordreferens.',9.5)
note(715,63,'Principschema för mekanisk planering. Strömklass, skydd mot bromsenergi, avkoppling, styrning av viloläge, nivåomvandlare, kontaktdon och stiftordning återstår att fastställa före inkoppling.')
C.showPage()
page(8,'08    Proportioner','Silhuett och frirum')
pic('Silhuett',35,92,525,335)
par(35,455,522,'Referensen är den uppladdade modellen Common Raven, med gren och annan pose. Kråkan har kraftigare bröst, bredare hopfällda vingar och en högre hjässa. Vid samma längd är robotens största bredd cirka 31 procent större än referensens. Överlappande mjuka vingfjädrar döljer serviceluckans sidor.')
txt(35,543,'Lårskydd 13 följer leden',13,1)
par(35,567,523,'De utskrivbara lårskydden kontrollerades i 36 lägen per sida, från 30° till 65°. Minsta uppmätta spel till däcket var 10,2 mm och till hasaxeln 1,84 mm. Lämna det utrymmet fritt från tyg, kablar och utstickande skruvar.')
par(35,641,520,'Kroppens fyra skal och lårskyddens struktur finns som geometri i utskriftsfilerna. De individuella fjäderfanen på den färdiga fågeln är avsedda för tyg och lätt dekor. Vingmonster.pdf är en separat sömnadsmall.')
note(719,59,'Förebilder och licenser anges i Las-mig.md. Figuren bygger på en 3D-referens. Perspektiv, utbredning och artvariation hos levande korpar är inte uppmätta.')
C.showPage();C.save()
