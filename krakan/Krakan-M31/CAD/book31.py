from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from PIL import Image
root=Path(__file__).resolve().parents[1]
for name,s in [('R',''),('B','-Bold')]:fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+s+'.ttf'))
C=Canvas(str(root/'Axel-M31.pdf'),pagesize=(595,842));C.setTitle('Kråkan M31 • Höftaxel');C.setAuthor('Kråkan')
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
 box(0,0,595,6,mint);txt(35,34,'K R Å K A N    /    M 3 1',10,1,mint);txt(359,34,topic.upper(),9,1,ash)
 txt(35,77,title,24,1);box(35,798,525,1,ice);txt(35,818,'Konstruktion för granskning   •   Mått i mm   •   Ej fysiskt provad',8,False,ash);txt(523,818,f'0{i} / 03',8,1,mint)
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
page(1,'01    Benmekanik','Två separata höftaxlar')
par(35,104,525,'Varje ben har en kort axel mellan kuggsektorn och lårarmen. Axeln går genom två glidbussningar i sidostycket. Skruvarna håller ihop delarna och de frästa planen överför vridmomentet.')
pic('Delar',35,138,525,315)
txt(53,470,'Inifrån och ut   /   Vänster ben, sidostycket dolt',10,1,mint)
par(53,488,493,'Skruv, kuggsektor, tryckbricka, bussning, axel, bussning, tryckbricka, lårarm och skruv. Färgerna särskiljer delarna i bilden. Monteringen döljs under fjäderdräkten.',9,ash)
table(529,[160,50,146,169],[['Del','Antal','Materialförslag','Viktigt mått'],['07   Kuggsektor','2','Al 7075-T6','6,00 tjock'],['08   Kortaxel','2','Ti-6Al-4V','33,65 lång'],['09   Lårarm','2','Al 7075-T6','7,00 vid axeln'],['13   Glidbussning','4','Lagerpolymer','Ø10,05 monterad × 8'],['14   Tryckbricka','4','POM','Ø12 / Ø8,20 × 0,95'],['15   Flänsskruv','4','Stål, specialdel','M3 × 8, skalle Ø10,8 × 2']])
note(722,56,'De båda axlarna väger tillsammans cirka 13,1 g. Uppskattad totalmassa är 2 391 g inklusive 210 g reserv. Återstående 9 g är mindre än osäkerheten i komponentvikterna.')
C.showPage()
page(2,'02    Detalj 08','Axelns mått och passning')
txt(35,105,'Längdsnitt genom båda planen   /   Mått i mm   /   Ej i skala',10,1,mint)
def line(a,b,x,y,c=navy,w=.7):
 C.setStrokeColor(HexColor(c));C.setLineWidth(w);C.line(a,842-b,x,842-y)
X=69;Y=238;f=13.5
def p(x,y):return X+x*f,Y-y*f
def draw(seq,fill):
 path=C.beginPath()
 for i,(x,y) in enumerate(seq):
  a,b=p(x,y)
  (path.lineTo if i else path.moveTo)(a,842-b)
 path.close();C.setStrokeColor(HexColor(navy));C.setFillColor(HexColor(fill));C.setLineWidth(.9);C.drawPath(path,stroke=1,fill=1)
edge=[(0,3.255),(5.8,3.255),(5.8,3.9975),(26.85,3.9975),(26.85,3.255),(33.65,3.255)]
draw(edge+[(x,-y) for x,y in edge[::-1]],ice)
cone=[(0,1.78),(.28,1.5),(9,1.5),(9,1.25),(11,1.25),(11.751,0)]
for j in [0,1]:
 draw([((33.65-x if j else x),y) for x,y in cone+[(x,-y) for x,y in cone[-2::-1]]],'#FFFFFF')
C.setDash([6,3,1,3]);line(49,Y,544,Y,mint,.55);C.setDash()
def dim(u,v,base,y,n):
 a,b=p(u,0)[0],p(v,0)[0]
 for x in (a,b):
  line(x,base,x,y+(-4 if y<base else 4),ash,.45);line(x-2.5,y+3,x+2.5,y-3,mint,1.2)
 line(a,y,b,y,mint)
 txt((a+b-fm.stringWidth(n,'B',9))/2,y-5,n,9,1)
for u,v,t in [(0,5.8,'5,80'),(5.8,26.85,'21,05'),(26.85,33.65,'6,80')]:dim(u,v,183,148,t)
dim(0,33.65,286,322,'33,65  ref.')
txt(238,207,'Ø7,995 ±0,005',9,1)
txt(93,232,'M3 × 0,5',8,1,mint);txt(443,232,'M3 × 0,5',8,1,mint)
import math
a=110;b=408;r=53;h=r*3.255/3.9975
C.setLineWidth(1);C.setStrokeColor(HexColor(navy));C.setFillColor(HexColor(ice))
C.saveState();cp=C.beginPath();cp.rect(a-r-2,842-b-h,2*r+4,2*h);C.clipPath(cp,stroke=0)
C.circle(a,842-b,r,fill=1,stroke=1);C.restoreState()
for j in (-1,1):
 d=math.sqrt(r*r-h*h);line(a-d,b+j*h,a+d,b+j*h);line(a+d,b+j*h,195,b+j*h,ash,.5)
line(187,b-h,187,b+h,mint);line(184,b-h+3,190,b-h-3);line(184,b+h+3,190,b+h-3)
C.setFillColor(HexColor('#FFFFFF'));C.circle(a,842-b,r*1.78/3.9975,fill=1);C.circle(a,842-b,r*1.5/3.9975)
txt(202,411,'6,510 ±0,003',9,1,mint)
txt(316,369,'Båda ändar',10,1,mint)
par(316,389,235,'9,0 användbart gängdjup. Förborra Ø2,50 till 11,0 exklusive borrspets. Ingång Ø3,56 med 45° fas. Gängorna visas som förenklade cylindrar. Planen på båda ändarna ska vara parallella.',9)
table(481,[205,142,178],[['Kontrollmått','Förslag','Funktion'],['Avstånd mellan ansatser','21,05 ±0,02','Bestämmer axialspelet'],['Längd på respektive ände','5,80 / 6,80 ±0,03','0,20 indrag nominellt'],['Navtjocklek 07 / 09','6,00 / 7,00 ±0,03','0,14–0,26 indrag'],['Planavstånd i båda naven','6,520 ±0,003','0,004–0,016 skillnad'],['Bussning, invändigt monterad','Ø8,045 ±0,010','0,035–0,065 diameterspel'],['Sidostycke / tryckbricka','19 ±0,02 / 0,95 ±0,01','0,09–0,21 axialspel']])
note(681,83,'Måtten gäller färdiga ytor vid 20 °C. Den snäva planpassningen kräver precisionsbearbetning och parvis kontroll. Modellens ansatser har skarpa hörn. Fräsradie, frigång i navets kant, ytbehandling, formtoleranser och bussningens pressmått återstår före tillverkning.')
C.showPage()
page(3,'03    Montering och last','Montering och kontroll')
pic('Monterad',35,95,206,149)
txt(262,117,'Förmontera varje höft separat',11,1,mint)
par(262,139,292,'Montera bussningarna från var sin sida av sidostycke 02, i plan med dess ytterytor. Rikta hålen gemensamt. För in axel 08 med den kortare änden mot kuggsektor 07. Trä en tryckbricka på varje ände. Rikta sedan in sektorn och lårarmen på planen enligt STEP-modellen.',9.5)
par(35,264,524,'De två M3-skruvarna tar stöd mot naven. Ändarna på axeln ligger 0,20 mm innanför navytorna, vilket ger 7,80 mm nominellt ingrepp före avdrag för fas och gängstart. Håll emot på motsatt sida. Skruvarnas förspänning och låsning återstår att dimensionera. Dra aldrig ihop bussningarna med skruvarna.',9.5)
txt(35,331,'Åtkomst med båda benen monterade',11,1,mint)
par(35,351,525,'Det är 72,9 mm mellan de inre skruvhuvudena. Använd en kort 2 mm insexnyckel. En rak Ø2,5 mm verktygsvolym på 68 mm inåt respektive 80 mm utåt går fri, liksom en Ø11 mm volym för 9 mm utdrag. Provet omfattar mekanik och kabelvolymer i grundläget. Handtagets svep, händer och ytterdräkt ingår inte.',9.5)
txt(35,427,'Beräknad last i en höftaxel',11,1,mint)
table(441,[110,90,112,111,102],[['Lastandel','Moment','Spänning¹','Lagertryck²','Kvot³'],['50 %','1,64 Nm','120 MPa','2,64 MPa','3,32'],['60 %','1,97 Nm','144 MPa','3,17 MPa','2,76'],['75 %','2,46 Nm','180 MPa','3,96 MPa','2,21']])
par(35,562,525,'¹ von Mises för kombinerad böjning och vridning med antagen lokal faktor 2. ² Största beräknade medeltryck på projicerad bussningsyta. ³ Antagen sträckgräns 795 MPa delad med spänningen vid dubblerad last. Kvoten gäller bara axeln. Lastfallen är uppskattningar från benmodellen.',9,ash)
txt(35,630,'Hur mycket kan hjulet röra sig i glappet?',11,1,mint)
par(35,651,525,'Med stillastående excenter och full riktningsväxling ger axelns båda planpassningar tillsammans upp till 1,83 mm i höjdled. Det tidigare toleransförslaget gav 3,44 mm. Maxvärdet inträffar i det låga läget. Modellen förutsätter styva delar och centrerade nav. Kuggar, servo, böjning och övriga leder tillkommer.',9.5)
note(717,61,'Varken servots uthållighet eller balans under körning är verifierad. Kontrollera särskilt kanttryck i planen, skruvförband, lagerslitage och värme i hålläge innan konstruktionen frisläpps.')
C.save()
