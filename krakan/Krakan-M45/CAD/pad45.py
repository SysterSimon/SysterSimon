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
from anchors import panels,loops,holder,rline,holes,pin
import csv,ezdxf
plan=list(csv.reader((out/'Data/Band.csv').open(),delimiter=';'))[1:]
clr=dict(S='#264674',P='#156783',M='#00685C',T='#924019',K='#6C397D')
c=Canvas(str(out/'Monster/Bandmall-A3.pdf'),pagesize=(420*mm,297*mm));c.setTitle('Fästband • Kråkan M45')
for side,word in [('V','Vänster'),('H','Höger')]:
 c.scale(mm,mm)
 text(18,281,'KRÅKAN    /    M45      •      TYGVINGE     /     '+word.upper(),12,True,green)
 text(18,268,'Fästband på de plana tygdelarna',22,True)
 text(277,281,'A3    /    100 %    /    mm',10,True,grey);scale(350,271)
 line(18,263,402,263,green,.42)
 text(18,255,'Utsidan uppåt. Skuldra till vänster.' if side=='V' else 'Insidan uppåt. För över märken till utsidan och vänd tyget före sömnad.',11,True,ink)
 text(250,255,'Båda delarna visas utan 5 mm sömsmån.',10,False,grey)
 doc=ezdxf.new('R2010',units=4);ms=doc.modelspace()
 for key,color in [('KANT',7),('SOM',3),('ROR',1),('BAND',6),('ID',5)]:doc.layers.add(key,color=color)
 for k,o in [(1,np.array([40,148])),(0,np.array([40,63]))]:
  pan=panels[k];seam=pan.grid[:,0 if k else -1]
  path(pan.h+o,ink,.38,True,'#F1F6F7');path(seam+o,green,.62)
  ms.add_lwpolyline(pan.h+o,close=True,dxfattribs={'layer':'KANT'})
  ms.add_lwpolyline(seam+o,dxfattribs={'layer':'SOM'})
  text(18,o[1]+35,'AB'[k],20,True,green)
  for n,j in enumerate([8,15,22,29,36,43,50,56],1):
   x,y=seam[j]+o;dot(x,y,.75,green);text(x,y+(-4.6 if k else 2),str(n),8,True,green,True)
  if k:
   path(holder+o,grey,.38,True,'#CDDBE2');path(rline+o,grey,1.)
   ms.add_lwpolyline(rline+o,dxfattribs={'layer':'ROR'})
   for x,y in loops+o:line(x-1,y-4,x+1,y+4,rust,.8)
   for x,y in holes+o:dot(x,y,.8,rust)
   mark(*(pin+o))
  for r in plan:
   if side!=r[0] or r[2]!='AB'[k]:continue
   n=r[1];x,y=o+np.array(r[3:5],float);s=1 if r[5]=='+' else -1
   rect=np.array([[-3,-1.5],[3,-1.5],[3,1.5],[-3,1.5]])+[x,y]
   path(rect,clr[n[0]],.12,True,clr[n[0]])
   text(x-.22*s,y-.67,n,5.25,True,'#FFFFFF',True);line(x+2.52*s,y-1.1,x+2.52*s,y+1.1,'#FFFFFF',.42)
   ms.add_lwpolyline(rect,close=True,dxfattribs={'layer':'BAND'})
   ms.add_line((x+s*2.52,y-1.1),(x+s*2.52,y+1.1),dxfattribs={'layer':'BAND'})
   ms.add_text(n,height=1.35,dxfattribs={'layer':'ID'}).set_placement((x-2.0,y-.62))
 line(18,51,402,51,green,.38)
 for i,(tag,n) in enumerate(zip('SPMTK',['Slagpennor','Pennor','Mellanlager','Täckfjädrar','Skulderfjädrar'])):
  x=18+78*i;text(x,42,tag+'    '+n,11,True,clr[tag])
 text(18,32,'Varje ruta är 6 × 3 mm. Det vita strecket visar var bandet lämnar tyget. Sy två tvärsömmar med 3,6 mm mellanrum centrerade i rutan.',11)
 text(18,23,'Lägg andra änden 8 mm längs skaftet från angivet startmått. Råmåttet i listan inkluderar 4 mm för justering. Trimma efter passning.',11)
 text(18,14,'Gröna kanter sys samman vid samma nummer. Grått visar hållare och rör. Lämna det röda axelkorset helt. Orange streck visar öglorna.',10,False,grey)
 c.showPage()
 file=out/f'Monster/Bandmall-{side}.dxf';doc.saveas(file)
 assert not ezdxf.readfile(file).audit().has_errors
for side,word in [('V','Vänster'),('H','Höger')]:
 c.scale(mm,mm);text(16,279,'KRÅKAN    /    M45     •     '+word.upper(),12,True,green)
 text(16,266,'Kaplista för 3 mm breda band',22,True)
 text(252,268,'Alla mått i mm. Start räknas från fjäderroten.',11,False,grey)
 for i,r in enumerate(row for row in plan if row[0]==side):
  x=16+(i//33)*132;y=245-(i%33)*6.8
  if i%33==0:
   for j,label in enumerate(['ID','Del','Utgång','Råmått','Start','Slut']):text(x+j*20,y+8,label,9,True,grey)
   line(x,y+5,x+119,y+5,green,.3)
  for j,label in enumerate([r[1],r[2],('höger' if r[5]=='+' else 'vänster'),r[6],r[23],str(int(r[23])+8)]):text(x+j*20,y,label,10,j==0,clr[r[1][0]] if j==0 else ink)
  line(x,y-1.8,x+119,y-1.8,fog,.2)
 text(16,14,'Utgång avser riktningen på pappersmallen. Start och slut markerar överlappningen längs skaftet. Banden fästs under fjädrarna.',10,False,grey)
 c.showPage()
c.save()
