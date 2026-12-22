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
import print46 as w, anchors as anc, csv,fitz
c=Canvas(str(out/'Vingguide-A3.pdf'),pagesize=(420*mm,297*mm))
c.setTitle('Kråkan M46 • Vingar i PETG • tryck i faktisk storlek')
c.setAuthor('Kråkan • Mekanik')
white='#ffffff'; accent='#ce5117'
def head(n,title,sub):
 c.scale(mm,mm)
 text(15,280,'KRÅKAN    /    M46       •       SVART PETG                                  VINGAR     /     0'+str(n)+'    AV    04',10,True,green)
 text(15,267,title,23,True)
 text(15,258,sub,11,False,grey)
 if n>1:scale(353,270)
 line(15,253,405,253,green,.45)
def end(note):
 line(15,20,405,20,muted)
 text(15,13,note,9,False,grey)
 text(356,13,'MÅTT I MILLIMETER',9,True,green)
 c.showPage()
def lines(x,y,title,rows):
 text(x,y,title,13.4,True,green)
 for j,t in enumerate(rows):text(x,y-7.5-5.7*j,t,10.8,False,ink)
def tag(x,y,n):
 dot(x,y,3.8,white);dot(x,y,3.4,rust);text(x,y-1.06,str(n),8.6,True,white,True)
def rect(x,y,l,h,col):
 c.setFillColor(col);c.rect(x,y,l,h,stroke=0,fill=1)
with open(out/'Data/Fasten.csv') as file:rows=list(csv.reader(file,delimiter=';'))[1:]
with open(out/'Data/Utskrift.csv') as file:parts=list(csv.reader(file,delimiter=';'))[1:]
zones=[w.make_zones(i,p) for i,p in enumerate(w.reduce(w.ref0))]
pal=['#364e67','#63819d','#406668','#638e8a','#9bb9a8','#705468','#a77c82','#cc9d77']
names=['Pennbas','Slagpennor','Mellanbas','Undre rad','Övre rad','Skuldra','Täckare','Kronfjädrar']
def paint(geo,shift,col,edge=ink,weight=.25,s=1.):
 for g in w.shapely.get_parts(geo):
  if g.geom_type!='Polygon':continue
  path(np.array(g.exterior.coords)*s+shift,edge,weight,True,col)
  for h in g.interiors:path(np.array(h.coords)*s+shift,edge,weight,True,white)
head(1,'Vingens åtta delar','Skriv ut platt med reliefen uppåt. Forma varje del för sig och snöra fast den i tyget. Följ ordningen från A närmast stommen till H ytterst.')
c.drawImage(str(out/'Bilder/Vinge.png'),15,122,232,125.55)
text(15,115,'Vänster vinge efter formning  /  CAD-rendering utan tråd och distanser',9.4,False,grey)
lines(257,241,'01   Utskrift per sida',[
'Välj V för vänster eller H för höger, sett från fågeln.',
'Använd antingen 3MF eller STL, skala 100 %. Höger',
'är redan spegelvänd. Skriv ut en av varje del A–H.',
'Största delen är 191,2 × 169,9 mm. Inga stöd.'])
lines(257,204,'02   Skivning',[
'Munstycke 0,40 mm. Linjebredd 0,40 mm.',
'Lagerhöjd 0,16 mm från och med första lagret.',
'100 % fyllning. Använd skrivarens PETG-profil.',
'Välj en bäddyta som tillverkaren godkänner för PETG.'])
lines(257,167,'03   Relief och vikt',[
'Fjäderfältet är 0,32 mm, sidogrenarna 0,48 mm.',
'Skaft och hålkanter når totalt 0,80 mm. Provbiten',
'00-PROV har samma tvärsnitt. Cirka 30,7 g PETG',
'per vinge enligt skivningen, exklusive stomme.'])
line(15,108,405,108,muted)
for i,(plate,_,cr,_) in enumerate(zones):
 x=15+i*49
 text(x,98,w.letters[i]+'   '+names[i],10.7,True)
 a,b,d,e=plate.bounds;s=min(42/(d-a),43/(e-b))
 sh=np.array([x+21-(a+d)*s/2,71-(b+e)*s/2])
 paint(plate,sh,pal[i],ink,.14,s);paint(cr,sh,white,white,.05,s)
 text(x,43,nr(parts[i][2])+' × '+nr(parts[i][3]),9.6,False,grey)
 text(x,36,parts[i][1]+' hålpar   /   '+nr(parts[i][6])+' g',9.4,True,green)
end('Delbilderna är för identifiering. Sidornas mått avser utskrift i 100 % på A3. Hål, passform och bärighet har bara kontrollerats digitalt.')
head(2,'Placering före böjning   /   1:1','Vänster vinge sedd utifrån. Vänd pappersmallen för höger sida. Vingroten är till vänster och de långa pennorna till höger på den här sidan.')
shift=np.array([70,152])
for i,(plate,_,crest,holes) in enumerate(zones):
 paint(plate,shift,pal[i]);paint(crest,shift,'#e7f2f4','#deeaec',.05)
for j,(k,x,y) in enumerate(w.fixes):
 u,v=shift+[w.flat(x),y]
 for dx in [-2.15,2.15]:dot(u+dx,v,1.22,white);dot(u+dx,v,.9,accent)
 tag(u,v+5.9,j+1)
for x in [-50,0,50,100,150,200,250,300,330]:
 u=70+w.flat(x)
 line(u,234,u,238,green,.35)
 text(u,241,nr(w.flat(x)),9,True,green,True)
line(70+w.flat(-50),236,70+w.flat(330),236,green,.28)
for i in range(8):
 x=15+49*i;rect(x,38,5,5,pal[i]);text(x+7.5,39,w.letters[i]+'   '+names[i],10,True)
text(15,27,'Orange punkter visar hål med Ø1,8 och centrumavstånd 4,3. Ringnumret står över hålparet även där ett yttre fjäderfält senare täcker fästet.',10.6)
end('Den övre skalan visar längsposition på den plana plasten. För över ett par skalstreck per del till en bit maskeringstejp inför formningen.')
head(3,'Böjprofil och distanser   /   1:1','Profil sedd från vingens nedre kant. Reliefen ska ligga på kurvans utsida, uppåt i ritningen. Anpassa bara den del av kurvan som motsvarar varje plattas läge på sida 2.')
xx=np.linspace(-50.711,330.736,1000);zz=192+w.sag(xx)
for x in [-50,0,50,100,150,200,250,300,330]:
 u=x+70;v=192+w.sag(x)
 line(u,184,u,v,muted,.2);text(u,179,nr(w.flat(x)),9,True,green,True);dot(u,v,.85,accent)
path(np.c_[xx+70,zz],ink,.54)
text(157,237,'Utsida   /   fjäderskaft',11,True,green)
text(138,200,'Insida   /   tygstomme',10,False,grey)
line(15,171,405,171,muted)
lines(15,161,'Forma från skuldra till spets',[
'Skär en mall längs den mörka linjen och lägg den släta undersidan mot kanten.',
'Siffrorna under kurvan motsvarar samma längdmärken som på sida 2. Följ dem',
'även när avståndet mellan märkena ändras. Alla delar får samma grundkurva.',
'Forma med jämn, kontrollerad värme enligt filamentets anvisningar. Låt delen',
'svalna på formen. Håll värmekällan borta från tyg, batterier och elektronik.'])
lines(215,161,'Lämna luft i överlappen',[
'Tabellen visar beräknat avstånd från tyg till innersta plastdel vid varje par.',
'Trä mjuka, lätta distanser på tråden. Förslagsvis små bitar av PE-skum.',
'Den sista kolumnen visar fritt utrymme mellan plastdelarna vid hålen.',
'Exempelvis ska par 17 gå genom F, G och H med 0,55 mm mellan F och G',
'och 0,50 mm mellan G och H. Måtten är riktvärden före sammanpressning.'])
for j,r in enumerate(rows):
 x=15+j//9*200;y=97-7.6*(j%9)
 cols=[x+3,x+27,x+57,x+88,x+133]
 if j%9==0:
  for xx,t in zip(cols,['Par','Plast','Tyg','Tyg till plast','Mellan plastdelar']):text(xx,106,t,10.5,True,green)
 if j%2==0:rect(x,y-2,190,7.3,fog)
 gaps=np.diff([w.offsets[w.letters.index(n)] for n in r[1]])-.8
 t='  /  '.join(f'{v:.2f}'.replace('.',',') for v in gaps) or '–'
 for u,l in zip(cols,[r[0],r[1],r[2],nr((float(r[8])+float(r[11]))/2),t]):text(u,y,l,10.2,True if u==cols[0] else False)
end('Avstånden till tyget är medelvärden för de två hålen. Data/Fasten.csv innehåller båda måtten. Formningsåtergång och distanser är ännu inte fysiskt utprovade.')
head(4,'Hålbild på tygstommen   /   1:1','Överför markeringarna till tygets utsida innan du syr ihop delarna. Höger vinge är spegelvänd. Tyg A och B är de två delarna i Tygmonster-A4.pdf.')
for i,p in enumerate(anc.panels):
 sh=np.array([40,59+92*i])
 path(sh+p.h,ink,.4,True,'#eff5f5')
 path(sh+p.grid[:,0 if i else -1],green,.75)
 text(16,sh[1]+29,'TYG '+('B' if i else 'A'),12,True,green)
 if i:
  path(sh+anc.holder,grey,.25,True,'#d7e3e5');path(sh+anc.rline,grey,.73)
  for a,b in sh+anc.holes:dot(a,b,.8,ink)
  for a,b in sh+anc.loops:mark(a,b)
 for r in rows:
  if r[2]!='AB'[i]:continue
  q=sh+np.array([[float(r[u]),float(r[u+1])] for u in [6,9]])
  for x,y in q:dot(x,y,1.,accent);dot(x,y,.23,white)
  x,y=q.mean(axis=0);tag(x,y+(-5.9 if r[0] in ('1','17','18') else 5.9),int(r[0]))
text(15,46,'Grönt visar sömmen. Grått visar hållare och rör. Kryssen anger de sex bandöglorna som håller röret. Lägg till 5 mm sömsmån enligt tygmönstret.',10.4,True,green)
text(15,37,'Förbered en lös ögla av svart flätad tråd, cirka Ø0,4–0,5 mm, vid varje numrerat par. Trä genom distanser och hål i ordningen på sida 3. Knyt på insidan.',10.6)
text(15,29,'Fäst par 1–3 före C och D, par 8 före F och par 12–13 före G. Dessa täcks av nästa del. Lämna spetsarna fria och undvik att dra ihop luftspalterna.',10.6)
end('Dessa markeringar gäller PETG-versionen. Använd dem tillsammans med tyg- och rörmallarna i mappen Monster. Klipp inte på hålbildens kontur.')
c.save()
# Tile the 1:1 pages for printers with A4 paper. Four landscape sheets overlap by 20 mm.
src=fitz.open(out/'Vingguide-A3.pdf')
pdf=fitz.open()
page=pdf.new_page(width=297*mm,height=210*mm)
page.show_pdf_page(fitz.Rect(10*mm,7*mm,287*mm,203*mm),src,0)
for k in range(1,4):
 for row in range(2):
  for col in range(2):
   page=pdf.new_page(width=297*mm,height=210*mm)
   x0,y0=200*col,138.5*row
   render=fitz.Rect(38.5*mm,20.75*mm,258.5*mm,179.25*mm)
   clip=fitz.Rect(x0*mm,y0*mm,(x0+220)*mm,(y0+158.5)*mm)
   page.show_pdf_page(render,src,k,clip=clip)
   label=['OVAN V','OVAN H','NEDAN V','NEDAN H'][2*row+col]
   page.insert_text((38.5*mm,14*mm),f'KRÅKAN    /    M46       •       MALL 0{k+1}     /     {label}      /      UTSKRIFT 100 %      /      20 mm ÖVERLAPP',fontsize=9,fontname='hebo')
   page.insert_text((38.5*mm,192*mm),'Skär längs passmärkena på ena arket. Rikta mot nästa ark. Mät kontrollstrecket i övre högra delen innan du använder mallen.',fontsize=9)
   X=(38.5+210-x0)*mm;Y=(20.75+148.5-y0)*mm
   for x,y in [(X,17*mm),(X,183*mm),(34.5*mm,Y),(262.5*mm,Y)]:
    page.draw_line((x-8,y),(x+8,y),width=.5);page.draw_line((x,y-8),(x,y+8),width=.5)
pdf.set_metadata({'title':'Kråkan M46 • Vingguide med delade A4-mallar'})
pdf.save(out/'Vingguide-A4.pdf',garbage=4,deflate=True)
