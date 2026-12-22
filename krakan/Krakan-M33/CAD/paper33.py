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
c=Canvas(str(out/'Vingkontur-A3.pdf'),pagesize=(420*mm,297*mm));c.setTitle('Kråkan M33 • Tygstommens profil 1:1');c.scale(mm,mm)
text(16,282,'KRÅKAN    /    M33      •      HOPFÄLLD VINGE',12,True,green)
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
line(x0-34.12,82,x0-34.12,71,grey);line(x0,81,x0,71,grey)
measure(x0-34.12,74,x0,'34,1')
line(16,60,404,60,green,.4)
text(16,51,'Avstånd från leden',11,True,grey);text(16,42,'Profilbredd',11,True,green);text(16,33,'Över välvningen',11,True,rust)
import csv
curved={float(v[0]):float(v[4]) for v in list(csv.reader(open(out/'Data'/'Vingbredd.csv'),delimiter=';'))[1:] if len(v)>4}
for t in range(0,276,25):
 x=89+26*t/25
 u,v=width(t,cloth)
 text(x,51,str(t),11,True,grey,True);text(x,42,nr(v-u),12,True,green,True)
 if t in curved:text(x,33,nr(curved[t]),11,True,rust,True)
text(16,23,'Längst ut når tyget 294,2 mm från leden. Hela tygprofilen är 328,3 mm lång inklusive delen framför leden. De längsta fjädrarna når cirka 333 mm från leden.',11)
text(16,16,'Profilen visar tyget i sin välvda form. Använd det separata tvådelade mönstret för klippning. Vänster vinge visas. Spegelvänd för höger sida.',11)
text(16,9,'Måtten följer den raka linjen från skulderleden till tygets yttersta hörn. Fjäderkonturen är projicerad i samma plan.',9,False,grey)
c.showPage();c.save()
# two curved fabric panels. Mark the shoulder projection by barycentric interpolation.
def pin(v,q):
 z=(v-prof['p'])@prof['proj']
 for i in range(len(v)-1):
  for j in range(v.shape[1]-1):
   for t in [[(i,j),(i+1,j),(i,j+1)],[(i+1,j+1),(i,j+1),(i+1,j)]]:
    mat=np.array([z[a] for a in t])
    w=np.linalg.solve(np.vstack([mat.T,np.ones(3)]),[0,0,1])
    if w.min()>=0:return w@np.array([q[a] for a in t])
c=Canvas(str(out/'Tygmonster-A4.pdf'),pagesize=(297*mm,210*mm));c.setTitle('Kråkan M33 • Tygstomme • Tvådelat provmönster')
for page in range(2):
 c.scale(mm,mm)
 text(11,199,'KRÅKAN    /    M33      •      '+['SKULDRA     1 / 2','SPETS     2 / 2'][page],11,True,green)
 text(121,199,'A4 liggande    •    Verklig storlek 100 %',9,True,grey);scale(233,196)
 off=19 if not page else -66
 c.saveState();rect=c.beginPath();rect.rect(10,16,277,177);c.clipPath(rect,stroke=0)
 for k,y in [(0,18),(1,102)]:
  a=np.load(out/'CAD'/('stycke%d.npz'%k));q=a['q']+[off,y]
  path(a['hull']+[off,y],ink,.32,True)
  seam=q[:,0 if k else -1];path(seam,green,.65)
  for n,j in enumerate([8,15,22,29,36,43,50,56],1):
   u,v=seam[j];dot(u,v,.83,green)
   text(u,v+(2 if k else -4.7),str(n),8,True,green,True)
  if page==0 and k:
   x,z=pin(a['v'],q);print('projected pivot',x-off,z-y)
   reg(x,z);text(x+6,z-.8,'Ledens projektion',8,True,rust)
  xx,yy=q[24 if page==0 else 40,5]
  text(xx,yy,'B   Överdel' if k else 'A   Underdel',13,True,ink,True)
 for y in [22,94,186]:mark(off+170,y)
 c.restoreState()
 text(10,10,'Passa ihop orange kryss. Sy grönt mot grönt vid lika nummer. Lägg till 5 mm sömsmån. Spegelvänd för andra vingen. Ringen markerar läge, inte ett klipphål.',8.8,False,grey)
 c.showPage()
c.save()
