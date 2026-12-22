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
from feathers import feathers,prof,layers,srf
srf.update(dict(np.load(out/'Data/Valv.npz')))
import ezdxf,csv
outdir=out/'Monster'
info=json.loads((out/'CAD'/'Konturer.json').read_text())
segs=[('S',1,8),('P',1,10),('P',11,22),('M',1,13),('T',1,13),('T',14,25),('T',26,35),('T',36,42),('K',1,14)]
title={v:k.capitalize() for v,k,_ in layers}
table=[]
for side,word in [('V','Vänster'),('H','Höger')]:
 fs=list(feathers(side))
 c=Canvas(str(outdir/f'Placering-{side}-A3.pdf'),pagesize=(420*mm,297*mm))
 c.setTitle('Kråkan • '+word+' vinge • Placering')
 o=np.array([68,163]);edge=np.array(info[side]['outline']['Vinge'][0])
 nums={}
 for i,(tag,lo,hi) in enumerate(segs,1):
  c.scale(mm,mm)
  text(16,282,'KRÅKAN    /    M45     •     '+word.upper()+' VINGE     /     PLACERING     •     '+str(i)+' AV 9',11,True,green)
  text(16,269,f'{title[tag]}    /    {tag}{lo:02d}–{tag}{hi:02d}',22,True)
  text(292,282,'A3     /     100 %     /     mm',10,True,grey)
  scale(352,271)
  line(16,264,404,264,green,.42)
  text(16,255,'Samma vy på alla blad. Skulderled vid krysset. Vingspets åt höger på båda sidor.',11,False,grey)
  path(edge+o,muted,.25,True,'#F1F5F7')
  path(prof['b']+o,'#9CCBC2',.2,True,'#E2F2EE')
  line(68,163,362.18,163,muted)
  marked=[]
  group=[r for r in fs if r[0][0]==tag and lo<=int(r[0][1:])<=hi]
  for n,z,m,t,p,b,q,w in group:
   nums[n]=i
   path(b+o,'#648396',.25,True)
  c.setDash(2,1);path(prof['b']+o,green,.44,True);c.setDash()
  for n,z,m,t,p,b,q,w in group:
   a=q+o
   path(a,ink,.5)
   dot(*a[0],1.28,rust);dot(*a[-1],.8,ink)
   def score(j):
    x,y=a[j]
    return min([max(abs(x-u)/11,abs(y-v)/5.5) for u,v,_ in marked]+[1.6])-.3*abs(j/len(a)-.61)
   x,y=a[max(range(len(a)//3,int(.86*len(a))),key=score)]
   marked.append((x,y,n))
  for x,y,n in marked:
   c.setFillColor(ink);c.roundRect(x-5,y-2.5,10,5,1,fill=1,stroke=0)
   text(x,y-1.05,n,8.4,True,'#FFFFFF',True)
  reg(*o);mark(362.18,163)
  line(16,40,404,40,green,.42)
  text(16,31,'Orange punkt',11,True,rust);text(52,31,'Skaftets början i sidovy. Inga hål är markerade.',11)
  text(16,22,'Grön kontur',11,True,green);text(52,22,'Tygstomme med 294,2 mm från led till tygspets.',11)
  text(16,13,'Grå kontur',11,True,grey);text(52,13,'Hela fjäderdräkten. Längsta avstånd från leden i 3D är '+nr(info[side]['span'])+' mm.',11)
  text(245,31,'Montering',11,True,green)
  text(245,22,'Följ skaftens riktning längs den välvda stommen.',11)
  text(245,13,'Hämta fästpunkter på mallen för band. Grå silhuett från M44.',11)
  c.showPage()
 c.save()
 assert len(nums)==99
 pages=[];todo=sorted(fs,key=lambda r:-np.ptp(r[4][:,0]))
 while todo:
  row=[];x=12
  for r in todo[:]:
   p=r[4];l,h=np.ptp(p,axis=0)
   if x+l<=285:
    row.append((r,x,h));x+=l+3
    todo.pop(next(j for j,k in enumerate(todo) if k[0]==r[0]))
  assert row
  height=max(h for r,x,h in row)
  if not pages or y-height<19:pages.append([]);y=180
  for r,x,h in row:
   pos=np.array([x,y-(height+h)/2])-r[4].min(0)
   pages[-1].append((r,pos))
  y-=height+3
 d=ezdxf.new('R2010',units=4);ms=d.modelspace()
 for name,col in [('CUT',7),('SKAFT',4),('ID',1)]:d.layers.add(name,color=col)
 c=Canvas(str(outdir/f'Fjadrar-{side}-A4.pdf'),pagesize=(297*mm,210*mm));c.setTitle('Kråkan • '+word+' vinge • Fjädermallar')
 area=0
 for i,page in enumerate(pages,1):
  c.scale(mm,mm);off=np.array([310*(i-1),0])
  text(12,196,'KRÅKAN    /    M45     •     '+word.upper()+f' VINGE      /      {i} AV {len(pages)}',10,True,green)
  text(12,187,'Fjädermallar',17,True);text(73,187,'A4    /    100 %    /    mm     •     Kontur utan fästflik',10,False,grey)
  scale(234,191);line(12,184,285,184,green,.34)
  for r,pos in page:
   n,z,m,t,p,b,q,w=r;x,y=pos;L=t[-1]
   end=np.array([x+L,y])
   path(p+pos,ink,.29,True)
   c.setDash(2,1);path([pos,end],grey,.23);c.setDash()
   dot(*pos,.7,rust)
   text(x+L*.42,y+1,n+('    '+nr(L)+' mm' if L>64 else ''),8,True,green,True)
   ms.add_lwpolyline(p+pos+off,close=True,dxfattribs={'layer':'CUT'})
   ms.add_line(pos+off,end+off,dxfattribs={'layer':'SKAFT'})
   ms.add_text(side+'-'+n,height=2.2,dxfattribs={'layer':'ID'}).set_placement(pos+off+[L*.36,1])
   area+=.5*abs(np.dot(p[:,0],np.roll(p[:,1],1))-np.dot(p[:,1],np.roll(p[:,0],1)))
   table.append([side,n,i,nums[n],*np.round([L,w.max(),*q[0],*q[-1]],2)])
  line(12,16,285,16,green,.34)
  text(12,10,'Orange punkt vid roten. Streckad linje och mått följer skaftet. Sy fast ett separat band enligt bandlistan.',9,False,grey)
  c.showPage()
 c.save();file=outdir/f'Fjadrar-{side}-mm.dxf';d.saveas(file)
 copy=ezdxf.readfile(file);assert not copy.audit().has_errors
 assert len(copy.modelspace().query('LWPOLYLINE'))==99
 print(word,len(pages),area/1e6)
with open(outdir/'Matt.csv','w',encoding='utf-8-sig') as file:
 w=csv.writer(file,delimiter=';');w.writerow('Sida;ID;Mall A4 blad;Placering A3 blad;Skaft mm;Maxbredd mm;Rot X mm;Rot Y mm;Spets X mm;Spets Y mm'.split(';'))
 for a in sorted(table,key=lambda a:(a[0],'SPMTK'.index(a[1][0]),a[1])):w.writerow([str(v).replace('.',',') for v in a])
