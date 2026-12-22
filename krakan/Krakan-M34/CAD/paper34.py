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
def reg(x,y):
 c.setStrokeColor(rust);c.setLineWidth(.38);c.circle(x,y,3)
 line(x-5,y,x+5,y,rust,.34);line(x,y-5,x,y+5,rust,.34)
def nr(x):return str(round(float(x),1)).replace('.',',')
def width(x,bd):
 nxt=np.roll(bd,-1,axis=0);m=(bd[:,0]>x)!=(nxt[:,0]>x)
 if not np.any(m):return [0,0]
 z=bd[m,1]+(nxt[m,1]-bd[m,1])*(x-bd[m,0])/(nxt[m,0]-bd[m,0])
 return z.min(),z.max()
def measure(x,y,u,lab):
 line(x,y,u,y,ink,.38)
 for h,d in [(x,1),(u,-1)]:
  line(h,y-2.8,h,y+2.8,ink)
  path([(h,y),(h+d*3,y+.95),(h+d*3,y-.95)],ink,.2,True,ink)
 text((x+u)/2,y+2.4,lab,11,True,ink,True)
def scale(x,y):
 path([(x,y+1.6),(x,y),(x+50,y),(x+50,y+1.6)],ink,.4)
 text(x+25,y+2.5,'Kontroll 50 mm',8,False,ink,True)
prof=np.load(out/'CAD'/'Vingprofil.npz')
cloth=prof['b'];tp=prof['pt'];x0,y0=68,163
feather=np.array(json.loads((out/'CAD'/'Konturer.json').read_text())['V']['outline']['Vinge'][0])
o=np.array([x0,y0])
# full-scale contour in the plane containing the exact shoulder to textile tip line
c=Canvas(str(out/'Vingkontur-A3.pdf'),pagesize=(420*mm,297*mm));c.setTitle('Kråkan M34 • Tygstommens profil 1:1');c.scale(mm,mm)
text(16,282,'KRÅKAN    /    M34      •      HOPFÄLLD VINGE',12,True,green)
text(16,269,'Från skulderled till vingspets',24,True)
text(331,282,'A3    /    100 %    /    mm',11,True,grey)
scale(352,267)
line(16,263,404,263,green,.48)
path(feather+o,grey,.38,True,fog)
path(cloth+o,green,.65,True,ice)
for t,label in [(0,'0'),(25,'25'),(50,'50'),(75,'75'),(100,'100'),(125,'125'),(150,'150'),(175,'175'),(200,'200'),(225,'225'),(250,'250'),(275,'275')]:
 low,high=width(t,cloth)
 c.setDash(1.4,1.3);line(x0+t,y0+low,x0+t,y0+high,green,.24);c.setDash()
 for val in [low,high]:dot(x0+t,y0+val,.65,green)
 text(x0+t,y0+high+3,label,10,True,green,True)
line(x0,y0,x0+294.181,y0,ink,.36)
reg(x0,y0)
text(x0+5,y0+5,'Skulderled',11,True,rust)
text(x0+115,y0-13,'Tygstomme',15,True,green)
text(x0+114,y0-20,'Bredd mätt vinkelrätt mot linjen',10,False,green)
dot(x0+294.181,y0,1.6,green)
text(x0+289,y0-9,'294,2',11,True,green,True)
line(289,220,289,207,grey,.34);text(291,218,'Fjäderdräkt',12,True,grey)
measure(x0,249,x0+294.181,'294,2 mm till tygspetsen')
measure(x0+294.181,249,x0+332.56,'≈ 38 mm')
for h in [x0,x0+294.181,x0+332.56]:line(h,245,h,240,grey,.28)
x=x0+tp[0];y=y0+tp[2];z=y0+tp[1]
line(x,y,x,z,rust,.49);dot(x,y,1.1,rust);dot(x,z,1.1,rust)
c.saveState();c.translate(x-1.6,y0-39);c.rotate(90);text(0,0,'127,7 mm',11,True,rust,True);c.restoreState()
line(x0-34.56,82,x0-34.56,71,grey);line(x0,81,x0,71,grey)
measure(x0-34.56,74,x0,'34,6')
line(16,60,404,60,green,.4)
text(16,51,'Avstånd från leden',11,True,grey);text(16,42,'Profilbredd',11,True,green);text(16,33,'Över välvningen',11,True,rust)
import csv
curved={float(v[0]):float(v[4]) for v in list(csv.reader(open(out/'Data'/'Vingbredd.csv'),delimiter=';'))[1:] if len(v)>4}
for t in range(0,276,25):
 x=89+26*t/25
 u,v=width(t,cloth)
 text(x,51,str(t),11,True,grey,True);text(x,42,nr(v-u),12,True,green,True)
 if t in curved:text(x,33,nr(curved[t]),11,True,rust,True)
text(16,23,'Längst ut når tyget 294,2 mm från leden. Hela tygprofilen är 328,7 mm lång inklusive delen framför leden. De längsta fjädrarna når cirka 333 mm från leden.',11)
text(16,16,'Profilen visar tyget i sin välvda form. Använd det separata tvådelade mönstret för klippning. Vänster vinge visas. Spegelvänd för höger sida.',11)
text(16,9,'Måtten följer den raka linjen från skulderleden till tygets yttersta hörn. Fjäderkonturen är projicerad i samma plan.',9,False,grey)
c.showPage();c.save()
# two curved fabric panels. Mark the shoulder projection by barycentric interpolation.
from holes34 import toflat,holes
def around():
 a=[]
 for x,y,t in [(12.1,3.85,0),(.9,3.85,90),(.9,-3.85,180),(12.1,-3.85,270)]:
  for h in np.linspace(t,t+90,16):
   r=math.radians(h);a.append([x+2.4*math.cos(r),y+2.4*math.sin(r)])
 return np.array(a)
def pad(shift,factor=1,angled=True):
 project=lambda q:(toflat(q) if angled else np.array(q))*factor+shift
 path(project(around()),green,.32,True,ice)
 c.setLineWidth(.3)
 for h in holes:
  x,y=project(h);c.setStrokeColor(rust);c.setFillColor('#FFFFFF');c.circle(x,y,.8*factor,fill=1)
  dot(x,y,.2*factor,rust)
 x,y=project([0,0]);line(x-factor,y,x+factor,y,grey,.25);line(x,y-factor,x,y+factor,grey,.25)
c=Canvas(str(out/'Tygmonster-A4.pdf'),pagesize=(297*mm,210*mm));c.setTitle('Kråkan M34 • Tygstomme • Tvådelat provmönster')
for page in range(2):
 c.scale(mm,mm)
 text(11,199,'KRÅKAN    /    M34      •      '+['SKULDRA     1 / 3','SPETS     2 / 3'][page],11,True,green)
 text(121,199,'A4 liggande    •    Verklig storlek 100 %',9,True,grey);scale(233,196)
 off=19 if not page else -66
 c.saveState();rect=c.beginPath();rect.rect(10,16,277,177);c.clipPath(rect,stroke=0)
 for k,y in [(0,18),(1,99)]:
  a=np.load(out/'CAD'/('stycke%d.npz'%k));q=a['q']+[off,y]
  path(a['hull']+[off,y],ink,.32,True)
  seam=q[:,0 if k else -1];path(seam,green,.65)
  for n,j in enumerate([8,15,22,29,36,43,50,56],1):
   u,v=seam[j];dot(u,v,.83,green)
   text(u,v+(2 if k else -4.7),str(n),8,True,green,True)
  if page==0 and k:
   pad([off,y]);text(off+56,y+61,'61   Förstärkning',8,True,green)
  xx,yy=q[24 if page==0 else 40,5]
  text(xx,yy,'B   Överdel' if k else 'A   Underdel',13,True,ink,True)
 for x,y in [(100,99),(240,87),(190,185)]:mark(off+x,y)
 c.restoreState()
 text(10,10,'Passa ihop orange kryss. Sy grönt mot grönt vid lika nummer. Lägg till 5 mm sömsmån. Spegelvänd för andra vingen. Markera bara de fyra små cirklarna på B.',8.8,False,grey)
 c.showPage()
c.scale(mm,mm)
text(11,199,'KRÅKAN    /    M34      •      KOPPLING     3 / 3',11,True,green)
text(122,199,'A4 liggande    •    Verklig storlek 100 %',9,True,grey);scale(233,196)
text(11,184,'Förstärkning vid skuldran',19,True)
text(166,184,'Två löstagbara öglor',15,True)
line(11,179,286,179,green,.48)
pad([30,132],6,False)
measure(60,162,96,'6,0')
for u in [60,96]:line(u,159,u,158.5,ink,.25)
c.saveState();c.translate(108,110.4);c.rotate(90);measure(0,0,43.2,'7,2');c.restoreState()
for v in [110.4,153.6]:line(101,v,105,v,grey,.25)
measure(21,87,117,'16,0 mm')
c.saveState();c.translate(16,94.5);c.rotate(90);measure(0,0,75,'12,5 mm');c.restoreState()
text(69,130,'6 : 1',12,True,green,True)
text(139,160,'Mall 1 : 1',10,True,green,True);pad([132.5,146],1,False)
text(139,128,'Hål i lapp',9,False,grey,True);text(139,122,'Ø 1,6 mm',10,True,rust,True)
text(139,109,'Hål i platta',9,False,grey,True);text(139,103,'Ø 2,2 mm',10,True,ink,True)
c.drawImage(str(out/'Bilder'/'Fast.png'),166,98,119,78)
text(166,92,'Färgerna visar lappen och linan. Yttertyget är dolt.',9,False,grey)
text(166,86,'Bilden visar principen utan knutar.',9,False,grey)
line(11,79,286,79,green,.4)
text(11,69,'Så fäster du överdelen',14,True)
for j,(lab,descr) in enumerate([
 ('1    Passa in','Lägg lappen på insidan av B, mellan tyget och fästplattan. Följ den vinklade markeringen på sida 1.'),
 ('2    Märk ut','Passa in alla fyra hålen mot plattan innan du tar hål. Det grå korset visar bara axelns centrum.'),
 ('3    Snöra','Trä en lina genom tyg, lapp och platta. Gå tillbaka genom andra hålet i samma rad. Upprepa på nästa rad.'),
 ('4    Knyt','Knyt på utsidan under täckfjädrarna. Håll knutar och ändar borta från leden. Kontrollera att vingen rör sig fritt.')]):
 y=58-11*j;text(11,y,lab,11,True,green);text(54,y,descr,10)
text(11,11,'Materialförslag för provmönstret    •    Svart förstärkningslapp 0,65 mm    •    Flätad lina Ø 0,6 mm    •    Alla mått i mm',9,True,grey)
c.showPage();c.save()
