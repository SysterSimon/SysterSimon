from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import json,numpy as np,math
from pathlib import Path
out=Path(__file__).resolve().parents[1]
for n,ext in [('D',''),('B','-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/DejaVuSans'+ext+'.ttf'))
ink='#162C3C';green='#00695F';ice='#CDE9E4';rust='#AA411A';grey='#526B80';fog='#E6EEF2';muted='#859DAE'
def text(x,y,t,z=11,b=False,col=ink,mid=False):
 c.setFont('B' if b else 'D',z/mm);c.setFillColor(col)
 (c.drawCentredString if mid else c.drawString)(x,y,t)
def path(a,col=ink,w=.28,close=False,fill=None):
 c.setStrokeColor(col);c.setLineWidth(w);p=c.beginPath();p.moveTo(*a[0])
 for q in a[1:]:p.lineTo(*q)
 if close:p.close()
 if fill:c.setFillColor(fill)
 c.drawPath(p,stroke=1,fill=bool(fill))
def line(x,y,u,v,col=ink,w=.25):path([(x,y),(u,v)],col,w)
def mark(x,y):
 for d in [1,-1]:line(x-2,y-d*2,x+2,y+d*2,rust,.36)
def dot(x,y,r,col):
 c.setFillColor(col);c.circle(x,y,r,stroke=0,fill=1)
c=Canvas(str(out/'Stjartstod-M47.pdf'),pagesize=(210*mm,297*mm))
c.setTitle('Kråkan M47 • Stjärtstöd, viloläge och resning');c.setAuthor('Kråkan • Mekanik')
def head(k,title,sub):
 c.scale(mm,mm)
 text(13,282,'KRÅKAN    /    M47        •        DRIVNING OCH MEKANIK',9.4,True,green)
 text(176,282,'0'+str(k)+'   /   03',9,True,green)
 text(13,268,title,20,True)
 text(13,259,sub,9.3,False,grey)
def footer(t):
 line(13,18,197,18,muted)
 text(13,12,t,8.2,False,grey)
 c.showPage()
def sect(y,h,ls):
 text(13,y,h,12.4,True,green)
 for j,s in enumerate(ls):
  assert fm.stringWidth(s,'D',9.6)/mm<184,(s,fm.stringWidth(s,'D',9.6)/mm)
  text(13,y-7-j*5.2,s,9.6)
def metric(x,y,n,label):
 text(x,y,n,16,True)
 text(x,y-6,label,8.3,False,grey)
def chart(x,y,dx,dy,a,col,lo,hi):
 for v in [0,3,4,7]:line(x+v*dx/7,y,x+v*dx/7,y+dy,muted,.16)
 for v in [0,.5,1.]:line(x,y+dy*v,x+dx,y+dy*v,muted,.14)
 for v in [0,3,4,7]:text(x+v*dx/7,y-5.3,str(v)+' s',7.4,False,grey,True)
 path(np.c_[np.linspace(x,x+dx,len(a)),y+dy*(a-lo)/(hi-lo)],col,.57)
head(1,'Vila på tre punkter','Beräknad sänkning och resning med två oberoende hjul, PETG-vingar och befintligt huvud med hals.')
c.drawImage(str(out/'Bilder/Vila.png'),13,149,184,103.5)
metric(13,136,'129 mm','Höfthöjd i vila')
metric(59,136,'32 mm','Hjul framåt från start')
metric(110,136,'1,07 N','Last på stjärtskon')
metric(157,136,'12,9 mm','Tyngdpunkt bakåt')
sect(115,'Så tar hjulen över lasten',[
'Benen sänker höften från 192,6 till 129,1 mm. Kroppen lutar 15° bakåt i vila. Skon ligger',
'282,5 mm bakom hjulens kontaktlinje. Under de sista 80 ms går skons belastning från noll',
'till 1,07 N. Vid resning rullar hjulen först cirka 0,5 mm bakåt medan stödet avlastas.',
'De fortsätter till 25 mm bakom startläget och återgår sedan till utgångspunkten.'])
sect(80,'När kan stödet tappa kontakten?',[
'På plant golv räcker det att flytta hela tyngdpunkten 12,9 mm framåt. Flyttas endast skallens',
'antagna 75 g framåt 30 mm, ändras hela tyngdpunkten med 0,94 mm. Ditt huvud ryms i kalkylen.',
'Med fritt rullande hjul och antaget friktionstal 0,25 vid skon kan Kråkan börja rulla redan vid',
'cirka 0,6° nedför. Vilostoppen avlastar benen. De låser inte hjulen. Välj ett plant viloläge.'])
sect(44,'Två kontroller efter export',[
'I vilolägets STEP når båda däcken och skon golvet. Båda benstoppen träffar sektorerna.',
'I Blender är minsta markfrigång cirka 4,5 mm för stjärtfjädrarna och 46,4 mm för vingarna.'])
footer('Simulerad rörelse  •  34:1 som räknefall  •  Plant underlag  •  Inga fysiska prov')
head(2,'Stjärtsko 59B med längre fäste','Utskriftsalternativ för det befintliga kolfiberröret Ø8/6. Måtten är nominella och anges i mm.')
c.drawImage(str(out/'Bilder/Sko.png'),13,162,184,89.84)
text(13,156,'Utskriftsriktning med röret inritat. Till höger syns ett snitt genom TPU och rör. Monterad lutar delen med stjärten.',8.1,False,grey)
metric(13,143,'Ø14 × 19,2','Yttermått')
metric(58,143,'Ø8,2','Hål för röret')
metric(105,143,'10,4 mm','Rörets instick')
metric(156,143,'1,96 g','TPU vid 1,20 g/cm³')
sect(122,'01   Skriv ut en sko',[
'Öppna 59B-Stjartsko.3mf eller motsvarande STL. Välj svart TPU, preliminärt 95A. Placera',
'den plana änden på bädden med öppningen uppåt. Provskivningen gav 120 lager à 0,16 mm',
'med 0,4 mm munstycke, tre väggar, 100 % fyllning och inga stöd. Filen innehåller geometrin.',
'Använd materialets inställningar för temperatur och matning.'])
sect(87,'02   Montera på röret',[
'Rör 58 har längden 254,6 mm. Markera 10,4 mm från den fria änden. Skjut in röret till märket.',
'Då återstår nominellt 0,2 mm i botten och 0,1 mm radiellt spel. Skons trycksida är rundad.',
'Fäst med ett limsystem avsett för TPU och kolfiberkomposit. Limfogens styrka är okänd.',
'Använd Stjart-M47B.step som referens för 59B tillsammans med rör 58 och sadel 60.'])
sect(52,'03   Välj en av de två versionerna',[
'Helmodellerna visar den återställda breda skon 59. 59B ersätter den med längre hylsa och',
'smalare kontaktyta. Båda når samma golvplan i CAD. Det räcker att använda en av dem.',
'Äldre 59-Sko.step från M33 gav fel volym vid återimport. Använd M47 för stjärtstödet.'])
footer('Fästet är ett konstruktionsförslag  •  Fjädring, slitage och fäste mot röret återstår att verifiera')
head(3,'Kraftbehov och motorval','Jämförelsen gäller samma kropp och Ø100-hjul. De två 12 V-motorerna är fortfarande kandidater.')
for i,t in enumerate(['Kraft på stjärtskon, N','Moment per benservo, Nm']):
 text(13+i*96,244,t,10,True,green)
a=np.loadtxt(out/'Data/Bana34.csv',delimiter=';',skiprows=1)
chart(23,197,74,40,a[:,22],green,0,1.2)
chart(120,197,74,40,a[:,26],green,.2,.8)
path(np.c_[np.linspace(120,194,len(a)),197+40*(a[:,33]-.2)/.6],rust,.54)
for j,(n,p) in enumerate([('0','0,2'),('0,6','0,5'),('1,2','0,8')]):
 text(16,196+j*20,n,7.8,False,grey,True);text(113,196+j*20,p,7.8,False,grey,True)
text(13,183,'Grönt visar jämn last. Orange visar ett separat fall där ett ben tar 75 % av hjulreaktionen.',8.9,False,grey)
for j,row in enumerate([['Lastfall per hjulmotor','34:1','47:1'],['Största moment vid sänkning','0,215 Nm','0,298 Nm'],['Största moment vid resning','0,169 Nm','0,226 Nm'],['Högsta ström vid resning','1,00 A','0,97 A'],['Spänning vid 10° tippning, högsta läget','8,29 V','9,21 V'],['Spänningsmarginal av 9,40 V','1,11 V','0,19 V']]):
 y=170-8*j
 for x,t in zip([13,130,168],row):text(x,y,t,9.6,j in (0,5),green if j==0 else ink)
 line(13,y-2.8,197,y-2.8,muted,.14)
sect(116,'Balans och sidolutning',[
'Båda föreslagna växlarna klarade 10° framåt och bakåt i det höga simulerade läget. Båda',
'nådde 2,1 A per motor. Vid antaget grepp 0,30 räckte friktionen inte. 34:1 har störst marginal',
'vid låg batterispänning i grundfallet. Vid ±8° tvärfall föreslås 167 mm höfthöjd i rörelse.',
'Vid 30° höftvinkel kan stödet ta i golvet vid tippning. Behåll 36° som preliminär körgräns.'])
sect(81,'Belastning på benen',[
'Med 62/22-utväxling och jämn last är det största beräknade behovet 0,46 Nm per benservo.',
'Med 75 % last på ena sidan blir det 0,78 Nm. MG996R behöver röra sig cirka 113°. Verklig',
'slaglängd, glapp, temperatur och hållmoment är okända. Vid helt nedsänkta ben kan vardera',
'vilostoppet bära cirka 33 N om båda tar an jämnt och servona är avlastade.'])
sect(46,'Vad beräkningen förutsätter',[
'Motorvärdena är preliminära. Modellen antar 9,6 V under last, 0,2 V ledningsfall, 0,4 Ω i',
'bryggan och en styv konstruktion. Beräknade 2,40 kg inkluderar 210 g för kablage och montage.',
'Det finns ingen säker viktmarginal. Verklig balans och drift är fortfarande oprövade.'])
footer('Underlag och antaganden finns i Las-mig.md  •  Tabellens maxima kan infalla vid olika tidpunkter')
c.save()
