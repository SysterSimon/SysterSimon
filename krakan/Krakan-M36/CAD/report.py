from film import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
for n,e in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+e+'.ttf'))
c=Canvas(str(out/'Resning.pdf'),pagesize=A4);c.setTitle('Kråkan M36 • Hjul, ben och stjärtstöd')
def text(x,y,s,size=10,b=False,col=dark,align=0):
 c.setFont('B' if b else 'D',size);c.setFillColor(col)
 [c.drawString,c.drawRightString,c.drawCentredString][align](x,842-y,s)
def path(points,co=teal,w=1):
 c.setLineWidth(w);c.setStrokeColor(co);p=c.beginPath()
 for i,(x,y) in enumerate(points):(p.lineTo if i else p.moveTo)(x,842-y)
 c.drawPath(p)
def line(y,col='#c1cdd3'):path([(39,y),(556,y)],col,.75)
def header(n,title):
 text(39,44,'KRÅKAN    /    M36     •     MEKANIK',11,True,teal);text(555,44,str(n)+'  /  2',10,True,gray,1)
 text(38,85,title,24,True);line(101,teal)
 text(39,811,'Beräkningsunderlag     •     Plan modell     •     Ingen fysisk provning',9,False,gray)
def body(y,lines):
 for j,l in enumerate(lines):text(39,y+15*j,l,10,False,gray)
def table(y,xs,rows):
 for j,row in enumerate(rows):
  y1=y+24*j
  for i,s in enumerate(row):text(xs[i],y1,s,9.5,j==0,teal if j==0 else dark,int(i>0))
  line(y1+7)
header(1,'Från vila till balans på två hjul')
for i,(idx,lab) in enumerate([(73,'Vila'),(101,'Efter 0,17 s'),(1,'Efter 3,00 s')]):
 x=39+i*175
 c.drawImage('clean/%04d.png'%idx,x,842-248,167,131.3);text(x,265,lab,10,True)
body(292,['Hjulen står 32 mm framför utgångsläget när Kråkan vilar. För att lyfta stjärten rullar de bakåt',
          'cirka 48 mm på 0,36 sekunder. Sedan rullar de fram cirka 16 mm medan benen sträcks.',
          'Kroppen följer en beräknad bana. Vid sänkning behövs en annan hjulrörelse för att bromsa.'])
text(39,362,'Beräknat moment per benservo',15,True)
for y in [.2,.4,.6,.8]:
 z=525-(y-.2)*215;path([(86,z),(555,z)],'#dce5e7');text(76,z+3,fmt(y),9,False,gray,1)
for sec in [0,1,2,3,4,5,6,7]:text(86+67*sec,544,str(sec)+' s',9,False,gray,2)
for t in [3,4]:path([(86+t*67,396),(86+t*67,525)],'#8599a5')
for values,col in [(servo,teal),(skew,orange)]:
 path(list(zip(86+a[:,0]*67,525-(values-.2)*215)),col,1.9)
text(39,385,'Nm',9,True,gray);text(93,385,'Jämn last',10,True,teal);text(210,385,'75 % av hjullasten på ena sidan',10,True,orange)
table(575,[39,268,413,553],[['Fas','Jämn last','60 % på ett ben','75 % på ett ben'],['Sänkning, topp','0,43 Nm','0,56 Nm','0,75 Nm'],['Vila, dimensionerande','0,36 Nm','0,48 Nm','0,65 Nm'],['Resning, topp','0,42 Nm','0,54 Nm','0,72 Nm']])
text(39,694,'Stjärten stabiliserar kroppen. Benen bär huvuddelen av vikten.',12,True,teal)
body(719,['Stödlasten i vila är cirka 1,0 N av 23,5 N. Under buken återstår 72 mm. Hållbehovet i ett',
          'ben är cirka 0,26 Nm i idealfallet. Tabellen räknar även med förluster och friktion. Det finns',
          'ingen mekanisk spärr i viloläget. Att stänga av benservona kan därför få kroppen att sjunka.'])
c.showPage()
header(2,'Drivning och rörelsegränser')
text(39,133,'Benservo och transmission',15,True)
body(157,['En höftvinkel från 25° till 65° med kuggtalen 62 och 22 kräver 112,7° tillgängligt servoutslag.',
          'Med 120° användbart utslag återstår bara 3,6° per ändläge vid perfekt centrering. Den högsta',
          'beräknade servohastigheten är 70,5°/s. Största kraften i staget är cirka 46 N vid jämn last.',
          'Vid 75 % last på ena sidan blir den cirka 79 N. Då når kuggtangenten cirka 70 N.'])
body(234,['MG996R är en möjlig prototypdel. Antagandet 1,08 Nm vid stillastående blockerad axel och',
          '0,14 s per 60° utan last säger lite om termisk uthållighet. För längre vila behövs verifierat',
          'hållmoment eller mekanisk avlastning. Faktisk splineskoppling återstår att specificera.'])
text(39,311,'Två alternativa hjulmotorer',15,True)
body(334,['Beräknad topp vid hjulet är 0,099 Nm och 77 varv/min relativt motorhuset. Tabellen visar',
          'högsta uppskattade behov över hela förloppet för två antagna rotortrögheter. Spänning och',
          'ström är separata toppvärden per motor. Båda förslagen är 25D HP, 12 V med enkoder.'])
table(400,[39,232,323,435,551],[['Växel','Tröghet i g·cm²','Moment','Spänning','Ström'],['34:1','10','0,19 Nm','5,23 V','1,09 A'],['47:1','10','0,27 Nm','6,31 V','1,11 A'],['34:1','20','0,28 Nm','6,40 V','1,50 A'],['47:1','20','0,44 Nm','7,89 V','1,66 A']])
body(529,['I denna beräkning ger 34:1 större spänningsmarginal vid 9,6 V. 47:1 ger större kraft vid låg',
          'fart för samma motorström. Verklig rotortröghet, glapp och motorvärden är okända. Valet är',
          'öppet. Modellen antar 75 % verkningsgrad för tröghetstillägget och 0,40 Ω i drivbryggan.'])
text(39,609,'Sidolutning och höjd',15,True)
table(638,[39,245,404,553],[['Tvärfall','Lägsta höft','Högsta höft','Höjdskillnad'],['0°','130,4 mm','192,5 mm','62,0 mm'],['4°','136,9 mm','186,0 mm','49,1 mm'],['8°','143,6 mm','179,7 mm','36,1 mm']])
body(743,['Vid 8° tvärfall och rak kropp återstår 36 mm höjdrörelse. Tabellen avser statisk balans på',
          'två hjul. Viloläget med stjärtstöd gäller plant golv. Sidolutning under körning och störningar',
          'under uppresningen ingår inte i beräkningen.'])
c.showPage();c.save()
