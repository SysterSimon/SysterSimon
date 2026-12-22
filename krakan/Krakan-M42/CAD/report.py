from pathlib import Path
out=Path(__file__).resolve().parents[1]
dark='#102636';gray='#455F70';teal='#007569'
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Tvarfall.pdf'),pagesize=A4);c.setTitle('Kråkan M42 • Sidolutning och höftvinkel')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M42     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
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
header(1,'Två ben på lutande underlag')
c.drawImage(str(out/'Bilder'/'Sidolutning.png'),39,842-117-291,width=517,height=291)
body(429,['Vid 8° tvärfall ligger vänster hjul 25,3 mm högre än det högra. Vänster ben böjs och','höger sträcks ut. I bilden har jag satt höftcentrum 170 mm över bordets mitt.'])
title(487,'Vänster och höger är sedda från Kråkan')
table(517,[39,412,551],[
['Stillastående med vänster sida högre','Vänster','Höger'],
['Höftvinkel','40,9°','58,2°'],
['Navhöjd över bordets mitt','63,0 mm','37,7 mm'],
['Andel av tyngden','47,0 %','53,0 %'],
['Moment per benservo med antagna förluster','0,297 Nm','0,334 Nm'],
['Stagkraft vid excentern','29,6 N','32,8 N']])
title(685,'Två separata motorer')
body(710,['Närmast mitten av bilden syns motorernas kåpor. De har 10 mm mellanrum i sidled.','Benen har var sin motor och var sitt hjul. Ingen genomgående axel behövs. I den här','ställningen har den lägsta kåpan 17,2 mm kvar till bordet enligt STEP-modellen.','','Filmen visar beräknade jämviktslägen. Ingen aktiv sidoreglering har provats.'])
c.showPage()
header(2,'Körhöjd med plats för bromsning')
body(127,['Förslag för körning på upp till 8° tvärfall är 167 mm från underlagets mitt till höftcentrum.','Vid den höjden hamnar båda höfterna inom 38,9–61,2° i de 715 beräknade fallen upp till 8°.','Jag har valt 36–63° som arbetsområde. Vid 170 mm når ett ben 63,35° vid bromsning.'])
title(201,'Möjlig höjd för samma inställning i alla lastfall')
import numpy as np
data=np.loadtxt(out/'Data'/'Hojd.csv',delimiter=';',skiprows=1)
def xy(a,h):return 80+a*45,399-(h-145)*4.0
for h in [150,160,170,180,190]:
 x,y=xy(0,h);path([(x,y),xy(10,h)],'#d6e0e4',.6);text(70,y+3,str(h),9,False,gray,1)
for a,low,hi,s,t,w in data:
 path([xy(a,low),xy(a,hi)],'#c4d2d7',14)
 path([xy(a,s),xy(a,t)],teal,14)
 x,y=xy(a,145);text(x,y+9,str(int(a))+'°',9,False,gray,2)
path([xy(0,167),xy(10,167)],'#cb5b24',1.8)
text(32,236,'mm',9,True,gray)
text(39,432,'Grått visar stillastående',9,True,gray)
text(201,432,'Grönt visar samtliga lastfall',9,True,teal)
text(404,432,'Orange anger 167 mm',9,True,'#b34c16')
body(460,['Vid 8° återstår 162,4–169,5 mm. Vid 10° återstår bara 0,24 mm mellan gränserna. Det','ger knappast plats för glapp och tillverkningstoleranser. Jag föreslår 8° som arbetsmål.'])
title(515,'Grepp och belastning')
body(539,['På 8° krävs ett friktionstal på minst 0,141 i vila och 0,209 vid 1,5 m/s² acceleration eller','inbromsning. Vid 167 mm är högsta beräknade servomoment 0,388 Nm upp till 8°. Ingen','marginal för slag eller reglerfel är inräknad. Servots kontinuerliga kapacitet är okänd.'])
title(608,'Vad känner gyrot av?')
body(634,['Om vänster servo avviker +2° och höger −2° från sina börvärden på 8° tvärfall blir','kroppens lutningsfel cirka 0,65°. Om båda avviker +2° blir höjdfelet i stället 1,08 mm','och lutningen ändras bara 0,01°. Exemplen gäller 167 mm och den modellerade växeln.','','Gyrot mäter rotationshastigheten. IMU:n kan uppskatta lutningen med accelerometerns','hjälp. För att veta var varje ben faktiskt står behövs mätning av respektive led eller','likvärdig återkoppling. PCA9685 skickar bara styrsignaler.'])
body(762,['Lastfallen gäller rak rörelse längs en höjdkurva med fasta ledvinklar i varje beräkning.','Övergångarna, sväng och snabba balansstörningar behöver undersökas separat.'])
c.showPage();c.save()
