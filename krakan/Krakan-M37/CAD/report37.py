from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Vilostopp.pdf'),pagesize=A4);c.setTitle('Kråkan M37 • Mekaniskt vilostopp')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M37     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
 text(38,85,title,24,True);line(101,teal)
 text(39,811,'Beräkningsunderlag     •     Statisk modell     •     Ingen fysisk provning',9,False,gray)
def body(y,lines):
 for j,l in enumerate(lines):text(39,y+15*j,l,10,False,gray)
def table(y,xs,rows):
 for j,row in enumerate(rows):
  y1=y+24*j
  for i,s in enumerate(row):text(xs[i],y1,s,9.5,j==0,teal if j==0 else dark,int(i>0))
  line(y1+7)
def photo(x,y,w,n):
 h=w*824/1184
 c.drawImage(str(out/'Bilder'/(n+'.png')),x,842-y-h,width=w,height=h)
header(1,'Två oberoende vilostopp')
body(127,['I djup huk kan den plana kanten på varje kuggsektor vila mot sitt eget sidostycke.',
'Tyngden håller delarna i kontakt. När höften höjs går sektorn fri igen.'])
for x,name,t in [(39,'Fri','65°    /    Stående'),(303,'Vila','25°    /    På stjärtstödet')]:
 photo(x,166,253,name);text(x,362,t,11,True,teal)
body(389,['Guld visar kuggsektorn. Det turkosa stoppet är en del av sidostycket. Servot och det lilla',
'kugghjulet är dolda i detaljvyn. Illustrationsfärgerna syns inte på den färdiga fågeln.'])
photo(39,431,243,'Ribba')
text(301,450,'Förstärkning på utsidan',12,True)
for j,s in enumerate(['Den korta ribban ansluter till lagerhuset.',
'Den minskar beräknad förskjutning vid',
'stoppet med 21 % jämfört med samma',
'stopp utan ribba vid 1 mm lokalt nät.',
'',
'Båda delarna ryms på 220 × 220 mm.',
'Vardera mäter 62 × 78 × 28,5 mm.']):text(301,473+j*17,s,10,False,gray)
line(621)
text(39,650,'Montering och begränsningar',14,True)
body(675,['Ersätt sidostycke 02 på respektive sida. Vänd stoppet mot sektorn och ribban mot låret.',
'Behåll bussningar, axel och brickor. Följ vänster detalj i Vilostopp.step och spegla åt höger.',
'Kontrollera passningen i lagerläget Ø10,05 mm och håll kontaktytan fri från stödmaterial.',
'',
'Undvik att pressa servot mot stoppet. Avlastning kräver att sektorn faktiskt ligger an och att',
'servot kan släppa momentet. Stoppet spärrar varken hjulen eller uppåtgående benrörelse.',
'En säker parkering med frånslagen ström är ännu inte visad.'])
c.showPage()
header(2,'Last och passning i vila')
body(128,['Beräkningen gäller en stilla fågel på plant golv med båda hjulen och stjärtens sko i kontakt.',
'Skon bär cirka 1,0 N. Lastandelen anger hur mycket av den samlade hjulkraften ett ben tar.'])
table(183,[39,179,268,364,458,555],[
('Benlast','Anliggning','Moment','Kraft','Medeltryck','Fjädring'),
('50 %','hel','0,73 Nm','32,4 N','0,57 MPa','0,042 mm'),
('50 %','kant','0,73 Nm','38,1 N','2,35 MPa','0,050 mm'),
('60 %','hel','0,96 Nm','42,6 N','0,76 MPa','0,055 mm'),
('75 %','hel','1,30 Nm','57,9 N','1,03 MPa','0,074 mm'),
('75 %','kant','1,30 Nm','68,0 N','4,20 MPa','0,089 mm')])
body(338,['Vid hel anliggning är kontaktytan 9,4 × 6 mm med 22,5 mm hävarm. Kantfallet belastar de',
'innersta 2,7 mm med 19,15 mm hävarm. Vid jämn last och helt avlastad servoaxel återstår',
'cirka 10,3 N tangentiellt i kuggparet eftersom excentern också belastar det lilla kugghjulet.'])
text(39,410,'När tar stoppen i?',14,True)
body(436,['Det nominella spelet mot sektorn är 0 vid 25°, 0,078 mm vid 25,25° och 0,311 mm vid 26°.',
'Båda sidor har kontrollerats från 25° till 65° med 0,25° steg. De nya ytorna går fria från',
'lår och axel med minst 3,89 mm i de beräknade lägena.',
'',
'Vid 22,5 mm radie motsvarar ett fel på 0,10 mm cirka 0,25° vid höften och 0,72° vid servot.',
'Med motsatta fel kan sidorna skilja 0,51°. Vid jämn last ger själva sidostyckets fjädring',
'ytterligare cirka 0,11° vid hel anliggning. Verkligt spel i växel och bussningar tillkommer.'])
line(552)
text(39,582,'Hur säkra är siffrorna?',14,True)
body(608,['FEM-modellen har 54 674 linjära tetraedrar. Sidostyckets överkant är fast inspänd.',
'Stoppet och de båda lagerlägena bildar ett kraftpar. Beräkningen avser enbart tillägget',
'från stoppmomentet. För PA12 antas E = 1 500 MPa och tvärkontraktionstal 0,36.',
'',
'Vid 75 % last på kanten blir lokal von Mises-spänning 3,66 MPa vid 99:e volympercentilen.',
'Toppen 10,3 MPa varierar med nätet. Ingen säkerhetsfaktor kan härledas för den utskrivna',
'delen utan uppgifter om tillverkning, fukt, långvarig last och slag vid nedsättning.',
'',
'Beräknad totalmassa med massiva PA12-sidor är 2 394 g. Med PETG blir den cirka 2 405 g.',
'Massbudgeten inkluderar 210 g för kablage och montering. Marginalen är liten.'])
c.showPage();c.save()
