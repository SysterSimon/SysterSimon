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
from rib import *
p=curve()
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
samples=np.r_[0,13.5,20:278:10,arc[-1]]
pts=np.column_stack([np.interp(samples,arc,z) for z in p.T])
with (root/'Data/Rorlinje.csv').open('w') as f:
 s=csv.writer(f,delimiter=';');s.writerow(['Båge mm','X bakåt','Y utåt','Z uppåt','X kropp','Y kropp vänster','Z kropp']);s.writerows(np.c_[samples,(pts-pts[0])*[-1,1,1],pts].round(3))
st=np.array([80,130,180,230,280,300]);u=flat(st)
c=Canvas(str(root/'Rorstomme-A3.pdf'),pagesize=(420*mm,297*mm));c.setTitle('Kråkan M35 • Vingstomme och rörmall')
def start(title,tag):
 c.scale(mm,mm)
 text(16,282,'KRÅKAN    /    M35      •      '+tag,12,True,green)
 text(16,269,title,24,True)
 text(331,282,'A3    /    100 %    /    mm',11,True,grey);scale(352,267)
 line(16,263,404,263,green,.48)
start('Rörets placering på överdel B','VÄNSTER VINGE      1 / 2')
shift=[42,148]
path(v['hull']+shift,green,.45,True,ice)
path(v['q'][:,0]+shift,green,.8)
for i,j in enumerate([8,15,22,29,36,43,50,56],1):
 x,y=v['q'][j,0]+shift;dot(x,y,.76,green);text(x,y-5,str(i),9,True,green,True)
path(np.array([[0,-6.5],[15,-6.5],[15,6.5],[0,6.5]])@M+pin+shift,ink,.38,True,fog)
for x,y in holes+shift:dot(x,y,.8,rust)
path(np.vstack([np.array([[1.5,0],[15,0]])@M+pin,q])+shift,ink,.74)
for i,(x,y) in enumerate(u+shift,1):
 line(x-1,y-4,x+1,y+4,rust,1.3);text(x,y+6,str(i),10,True,rust,True)
text(186,249,'Sex tygöglor över röret',12,True,rust)
text(41,237,'Hållare 63',12,True,ink)
line(67,235,84,219,ink)
text(43,135,'Grön kant med siffror 1–8 följer sömmen mellan A och B. Orange streck visar föreslagna lägen för öglorna.',11,False,grey)
line(16,127,404,127,green,.4)
c.drawImage(str(root/'Bilder/Nara.png'),16,34,121,79.5)
c.drawImage(str(root/'Bilder/Stomme.png'),144,34,121,79.5)
text(16,25,'Rörhållare med två snören',12,True)
text(144,25,'Röret ligger under fjädrarna',12,True)
text(276,109,'Monteringsordning',15,True)
for j,t in enumerate(['1   Lägg lapp 61 bakom tyg B.','2   Sätt hållare 63 utanpå tyget.','3   Trä linorna genom alla fyra skikten.','4   Lås röret i hållarens 13,5 mm djupa hål.','5   Sy sex mjuka öglor på överdelen.','6   Täck änden och lägg på fjädrarna.']):text(276,97-j*10,t,11)
text(276,30,'Bilderna visar konstruktionen utan öglor.',10,False,grey)
text(276,23,'Vänd mallen för den högra vingen.',10,False,grey)
text(16,11,'Placering på det plana tyget. Använd M34 för klippning och sömsmån. Fäst öglorna så att tyget håller sin välvning utan veck.',10,False,grey)
c.showPage()
start('Formmall för aluminiumrör 64','TVÅ PROJEKTIONER      2 / 2')
for j,(z,y,lab) in enumerate([(2,233,'Från sidan'),(1,63,'Ovanifrån')]):
 text(24,y+17,lab,14,True)
 a=(p-p[0])*[-1,1,1];xy=a[:,[0,z]]+[24,y]
 line(20,y,267,y,muted,.25)
 path(xy,green,3)
 path(xy,ice,.28)
 for t in (0,50,100,150,200,250,arc[-1]):
  x1,y1=[np.interp(t,arc,c1) for c1 in xy.T]
  dot(x1,y1,1,ink);text(x1,y1-6,nr(t) if t==arc[-1] else str(t),9,True,ink,True)
line(279,40,279,250,muted,.3)
text(290,242,'Rörmått',17,True)
for j,(lab,val) in enumerate([('Båglängd','278,3 mm'),('Ytterdiameter','3,0 mm'),('Godstjocklek','0,30 mm'),('Instick','13,5 mm'),('Minsta radie','≈ 23,5 mm'),('Massa per rör','1,91 g')]):
 text(290,226-11*j,lab,11,False,grey);text(357,226-11*j,val,11,True)
text(290,147,'Forma i två plan',15,True)
for j,t in enumerate(['Nollan sitter vid rörets instuckna ände.', 'Låt första delen vara rak. Fortsätt med', 'en mjuk böj och följ båda vyerna.', '', 'Använd ett böjbart, mjukglödgat rör.', 'Undvik veck och tillplattning. Avgrada', 'båda ändar och täck den fria änden.', '', 'Höger rör speglas i robotens mittplan.', 'Siffrorna anger längd längs röret.', 'För exakta punkter, se Rorlinje.csv.']):
 text(290,133-j*8,t,10.5)
text(16,17,'Båda vyerna visar det monterade rörets centrumlinje i skala 1:1. Formen är nominell. Fjädring efter bockning beror på legering, härdning och verktyg.',10,False,grey)
c.showPage();c.save()
import ezdxf
doc=ezdxf.new('R2010',units=ezdxf.units.MM)
d=doc.modelspace()
for n,k in [('TUBE',3),('PANEL_B',7),('LOOPS',1),('MOUNT',5)]:doc.layers.add(n,color=k)
d.add_lwpolyline(v['hull'],close=True,dxfattribs={'layer':'PANEL_B'})
d.add_lwpolyline(np.vstack([np.array([[1.5,0],[15,0]])@M+pin,q]),dxfattribs={'layer':'TUBE'})
for pt in holes:d.add_circle(pt,.8,dxfattribs={'layer':'MOUNT'})
for pt in u:d.add_line(pt-[1,4],pt+[1,4],dxfattribs={'layer':'LOOPS'})
file=root/'Placering-B.dxf';doc.saveas(file)
assert not ezdxf.readfile(file).audit().has_errors
