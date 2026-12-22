from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Balans.pdf'),pagesize=A4);c.setTitle('Kråkan M41 • Balans med två utväxlingar')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M41     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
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
header(1,'När Kråkan lutar 10° framåt')
c.drawImage(str(out/'Bilder'/'Balans.png'),39,842-117-291,width=517,height=291)
body(429,['Efter 0,38 s står hjulen nästan stilla i sitt främsta läge. Kroppen har redan vänt','bakåt. Därefter rullar Kråkan tillbaka och närmar sig sitt utgångsläge.'])
title(487,'Två utväxlingar för samma hjulmotor')
table(517,[39,412,551],[
['Pololu 25D HP 12 V med enkoder','34:1','47:1'],
['Största förflyttning framåt','89,2 mm','88,8 mm'],
['Tid tills hela rörelsen är inom gränserna','2,22 s','2,49 s'],
['Högsta ström per motor','2,10 A','2,10 A'],
['Största spänningsbehov inklusive brygga','8,21 V','9,23 V'],
['Marginal vid 9,40 V tillgängligt','1,19 V','0,17 V'],
['Högsta beräknade moment per benservo','0,435 Nm','0,433 Nm']])
title(706,'Preliminärt motorval för balans')
body(731,['34:1 ger större spänningsmarginal i detta fall. 47:1 ger mer moment per ampere vid','låg fart. Båda når den antagna strömgränsen. Marginalerna gäller modellens motor-','och batterivärden. Exakta motorvarianter och drivkort återstår att verifiera.'])
c.showPage()
header(2,'Hur lågt kan Kråkan köra?')
body(130,['Vid en bakåtlutning på 10° är det stjärtstödet som begränsar den djupa hukningen.','Tabellen visar lägsta frigång under korrigeringen med 34:1. Varje försök börjar med','en fast höftvinkel och stillastående hjul på ett plant golv.'])
table(196,[39,183,300,425,551],[
['Höft','Sänkning','Stöd i balans','Vid 10° bakåt','Kontakt vid'],
['65°','0 mm','133,4 mm','78,3 mm','24,1°'],
['45°','29,6 mm','86,4 mm','33,7 mm','16,5°'],
['36°','43,4 mm','62,4 mm','11,0 mm','12,2°'],
['32°','49,8 mm','51,5 mm','0,8 mm','10,2°'],
['30°','53,2 mm','46,0 mm','Kontakt','9,2°']])
body(349,['Med en föreslagen reserv på 10 mm blir 36° det lägsta körläget i steg om en grad.','Höftcentrum kan då sänkas 43 mm. Vid planerad vila går benen djupare och stödet','sätts i golvet kontrollerat. Kontakt avbryter den här balansberäkningen.'])
title(422,'Vad händer om förutsättningarna ändras?')
body(447,['Största sammanhängande startvinkel som klarar båda riktningarna när hjulet får','rulla högst 150 mm från start. Vinklarna provades i steg om 0,5°.'])
table(492,[39,431,550],[
['Ändring från grundfallet','34:1','47:1'],
['Grundfall vid 65° höftvinkel','14°','14°'],
['Svagare grepp, friktionstal 0,30','6°','6°'],
['40 ms fördröjning i stället för 12 ms','12,5°','12°'],
['Dubblerad rotortröghet','12,5°','12°'],
['Dubbel tröghet, 24 ms, 1,5 A och friktionstal 0,40','10°','10°']])
title(658,'Så bedöms en återhämtning')
body(683,['Under minst de sista 0,5 s av 4 s ska avvikelsen vara högst 1° och hjulen inom','20 mm från start. Farten ska vara högst 50 mm/s och vinkelhastigheten högst 4°/s.','Gränsen på 150 mm används bara i jämförelsen ovan. Alla gränser är arbetsantaganden.','','Massan är 2,352 kg. Modellen gäller rak körning med lika last på båda hjulen.','Glapp, givarfel, temperatur och ojämnt golv kan minska marginalerna betydligt.','Underlaget omfattar varken sväng, sidolutning eller fysisk provning.'])
c.showPage();c.save()
