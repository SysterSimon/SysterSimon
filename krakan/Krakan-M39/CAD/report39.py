from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Hasled.pdf'),pagesize=A4);c.setTitle('Kråkan M39 • Hasled och stag')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M39     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  3',10,True,gray,1)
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
 h=w*824/1184;c.drawImage(str(out/'Bilder'/(n+'.png')),x,842-y-h,width=w,height=h)
header(1,'Två leder på varje ben')
for x,name,t in [(39,'Inifran','Från insidan   /   Låsringar'),(303,'Utsida','Från utsidan   /   Tapphuvuden')]:
 photo(x,121,253,name);text(x,317,t,11,True,teal)
body(343,['Den lilla leden C håller det klara staget. Den större leden B är hasen mellan lår och mellanfot.',
'Båda tapparna förs in från utsidan. Den andra sidan byggs spegelvänd. Skyddet är avtaget.'])
photo(39,384,305,'Isar')
text(363,405,'Övre raden • C',11,True,teal)
for j,t in enumerate(['69   Låsring','68   Glidbricka','25   Stag av klar PC','68   Glidbricka','01   Mellanfot','27   Tapp Ø4']):text(363,425+15*j,t,10,False,gray)
text(363,525,'Nedre raden • B',11,True,teal)
for j,t in enumerate(['67   Låsring med bricka 66','01   Mellanfot','65   Flänsbussning i lår 09','28   Tapp Ø6']):text(363,545+15*j,t,10,False,gray)
line(614)
text(39,642,'Montera från utsidan och lås från insidan',13,True)
body(670,['1.  För in 65 i lårarmen från insidan. Flänsen ska ligga mellan lårarm och mellanfot. Håll',
'     delarna i linje med en styrpinne. För in 28, lägg på 66 och montera 67 i spåret.',
'2.  För 27 genom mellanfoten. Trä på en bricka 68, stagets lilla öga och ännu en bricka 68.',
'     Tryck in 69 radiellt. Kontrollera att båda ringarna sitter i sina spår hela vägen.',
'3.  Montera det stora ögat över excentern enligt M38. Staget ska kunna röra sig utan att',
'     klämmas. Montera lårskyddet sist. Demontera i omvänd ordning med benen avlastade.',
'',
'Bildernas färger visar delarnas funktion. Båda benen förblir mekaniskt separata.'])
c.showPage()
header(2,'Mått, rörelse och belastning')
table(137,[39,268,404,555],[
('Egenskap','Has B','Stagled C','Material'),
('Tappdiameter','6,00','4,00','Stål'),
('Huvud Ø × höjd','8,60 × 0,90','6,80 × 1,00','Stål'),
('Spår Ø × bredd','5,00 × 0,80','3,00 × 0,70','Stål'),
('Håldiameter i mellanfot','6,05','4,05','PETG'),
('Bricka Ø in / ut × tjocklek','6,15 / 10 × 0,50','4,12 / 7,5 × 0,50','Stål / POM'),
('Antal brickor per ben','1','2',''),
('Nominellt axialspel','0,20–0,30','0,25–0,35','')])
body(343,['I B sitter en POM-bussning med 8,00 mm ytterdiameter, 6,05 mm färdig innerdiameter och',
'6,95 mm lång hals. Flänsen mäter Ø10,50 × 1,40. Hålet i lårarmen är nominellt Ø8. Välj',
'passning och bearbetningsmån efter bussningens faktiska krympning vid montering.',
'',
'Låsringarna är förenklade måttmodeller för inköpta E-ringar. Före tillverkning måste ringens',
'verkliga spårmått, kantavstånd, axialkapacitet och monteringsverktyg fastställas.'])
line(439)
text(39,468,'Frigång under hukningen',14,True)
body(494,['Båda sidor är kontrollerade i 161 lägen från 25° till 65°. Minsta avstånd är 1,31 mm mellan',
'hastapp och lårskydd, 3,94 mm mellan stagtapp och lår samt 5,71 mm mellan stag och',
'hastapp. Mellan stag och mellanfot finns 0,60 mm. Där sitter en 0,50 mm glidbricka.'])
text(39,570,'Beräknade toppvärden under rörelsen',14,True)
table(601,[39,218,318,427,555],[
('Andel hjullast','Kraft C','Kraft B','Håltryck C','Dragförlängning'),
('50 %','45,7 N','51,4 N','2,85 MPa','0,062 mm'),
('60 %','58,9 N','66,5 N','3,68 MPa','0,080 mm'),
('75 %','78,8 N','89,1 N','4,93 MPa','0,107 mm')])
body(708,['Vid maximal växling av kontaktsida i B, C och det stora ögat blir det uppskattade bidraget',
'till vertikalt spel vid hjulcentrum som mest 1,59 mm. Med tidigare hålmått var det 4,45 mm.',
'Värdena gäller en linjär modell med stela länkar. Glapp i servo och växlar, slitage, böjning',
'och stötar tillkommer. Dragförlängningen ovan har beräknats separat med E = 2 300 MPa.'])
c.showPage()
header(3,'Stag 25 i naturlig storlek')
from reportlab.lib.units import mm
import ezdxf
doc=ezdxf.readfile(out/'Stag-mm.dxf')
body(130,['Tillverka två likadana stag av 4,00 mm klar polykarbonat. Skriv ut i 100 % på A4 och mät',
'kontrollinjen. Använd DXF eller STEP för bearbetning. Borrkryssen anger hålens centrum.'])
x0=144;x1=x0+114.25*mm
for i,y in enumerate([266,442]):
 text(39,y-69,('VÄNSTER' if i==0 else 'HÖGER')+'    /    1:1',10,True,teal)
 text(x1,y-59,'Ø16,40',11,True,dark,2);text(x0,y-39,'Ø4,08',11,True,dark,2)
 for e in doc.modelspace():
  if e.dxftype()=='CIRCLE':
   cx,cy,_=e.dxf.center;c.setStrokeColor(dark);c.setLineWidth(.65);c.circle(x0+cx*mm,842-y+cy*mm,e.dxf.radius*mm)
  else:
   v=list(e.flattening(.002)) if e.dxftype()=='ARC' else [e.dxf.start,e.dxf.end]
   path([(x0+t.x*mm,y-t.y*mm) for t in v],dark,.65)
 for x in [x0,x1]:
  path([(x-9,y),(x+9,y)],teal,.5);path([(x,y-9),(x,y+9)],teal,.5)
  path([(x,y+38),(x,y+57)],teal,.5)
 path([(x0,y+52),(x1,y+52)],teal,.6)
 text((x0+x1)/2,y+46,'114,25 mm mellan centrum',10,True,teal,2)
line(540)
text(39,573,'Bearbetning',14,True)
body(600,['Fäst ämnet plant med stöd under båda hålen. Borra med marginal för slutbearbetning.',
'Bearbeta hålen till färdigt mått och fräs sedan ytterprofilen. Grada försiktigt på båda sidor.',
'Undvik sprickor, repor och skarpa hack i de tunna partierna runt hålen.',
'',
'Ritningen visar nominell geometri. Mät tappar och excenter före slutbearbetning. Vid',
'nominella mått är diameterspelet 0,08 mm i det lilla ögat och 0,10 mm i det stora.',
'Den större änden ska sitta uppe vid servot.'])
path([(39,742),(39,754),(39+50*mm,754),(39+50*mm,742)],teal,1)
text(39+25*mm,745,'Kontroll 50 mm',10,True,teal,2)
text(555,754,'PC    /    4,00 mm    /    2 st',11,True,gray,1)
c.showPage();c.save()
