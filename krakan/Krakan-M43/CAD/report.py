from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Kabelfaste.pdf'),pagesize=A4);c.setTitle('Kråkan M43 • Kabelfäste vid hjulmotorn')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M43     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
 text(38,85,title,24,True);line(101,teal)
 text(39,811,'Beräkningsunderlag     •     Simulerade värden     •     Ingen fysisk provning',9,False,gray)
def body(y,lines):
 for j,l in enumerate(lines):text(39,y+15*j,l,10,False,gray)
def table(y,xs,rows):
 for j,row in enumerate(rows):
  y1=y+24*j
  for i,s in enumerate(row):text(xs[i],y1,s,9.5,j==0,teal if j==0 else dark,int(i>0))
  line(y1+7)
def title(y,t):text(39,y,t,14,True)
def photo(pic,x,y,w):c.drawImage(str(out/'Bilder'/(pic+'.png')),x,842-y-w*.6625,width=w,height=w*.6625)
header(1,'Kabelstöd vid hjulmotorn')
photo('Stod',39,117,517)
body(480,['De sex ledarna ligger bredvid varandra vid givarens utgång. Två mjuka mellanlägg och','en styv brygga fördelar trycket från buntbandet. Färgerna visar ledarnas storlek.','De anger varken elektrisk funktion eller polaritet. Färdiga delar avses vara svarta.'])
title(556,'Delar per hjul')
table(585,[39,350,553],[
['Detalj','Materialförslag','Mått i mm'],
['70 + 71    Två kåphalvor','PETG','Ø32 över höljet'],
['72    Tryckbrygga','PETG','13,4 × 5,4 × 1,6'],
['73    Undre remsa','Mjuk silikon','13,4 × 5,4 × 0,45'],
['74    Övre remsa','Silikonskum','0,6 i CAD vid klämning'],
['75    Buntband','PA','2,5 × 0,8'],
['76    Lindning','Svart tejp','5 bred, ca 0,35 totalt']])
body(766,['De två kåphalvorna möts med en spalt på 0,2 mm. Del 76 håller ihop den fria änden.','Flänsens ordinarie skruvar håller fast den andra. Hållfastheten är inte provad.'])
c.showPage()
header(2,'Montering och rörelse')
photo('Hel',39,117,251);photo('Delar',305,117,251)
text(39,302,'Vänster motor med kåpa och band',10,True,teal)
text(305,302,'Isärtagna lager i kabelstödet',10,True,teal)
title(340,'Så monteras provdelarna')
body(368,['1. Använd V på fågelns vänstra sida och H på den högra. För ledarna genom den delade','    kåpans öppning före kontaktering. Lägg del 70 och 71 runt motorn. Rikta skruvhålen','    och montera flänsen. Lägg lindningen runt den fria änden, 2 mm in från kanten.','','2. Lägg remsa 73 på sadeln. Placera alla sex ledarna i ett lager utan korsningar. Lägg','    del 74 över dem och sedan bryggan. Trä buntbandet i urtagen. Lås på bryggans sida.','    Välj eftergivligt skum som tar upp diameterskillnaden utan att skada isoleringen.','','3. Forma ledarna i mjuka bågar innan de samlas. Den längsta beräknade banan till','    området vid drivkortet är 329 mm till vänster och 338 mm till höger. Lämna extra','    längd för rörelse, förgrening och kontakt. Det är för tidigt att bestämma kapmåttet.'])
title(555,'Beräknade marginaler')
table(584,[39,436,553],[
['Höftvinklar 25–65° i steg om 1°','Vänster','Höger'],
['Minsta spel vid kabelstammen, Ø5,7 mm','2,50 mm','2,54 mm'],
['Minsta böjradie på enskild ledare','7,87 mm','7,17 mm'],
['Minsta böjradie på kabelstammens mittlinje','11,94 mm','13,26 mm'],
['Största ändring av en beräknad ledarväg','1,20 mm','1,12 mm']])
body(713,['Böjradierna beskriver geometrin. Tillåtna radier för upprepad böjning beror på kabeln.','Konstruktionen är ett provförslag. Drivkortets anslutningar och kabelns verkliga mått,','dragavlastning, utmattning och frigång under belastning återstår att verifiera.'])
c.showPage();c.save()
