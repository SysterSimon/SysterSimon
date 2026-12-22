from avstand import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'path'})
navy='#10232f';grey='#a3bfce';ink='#eff7fb';aqua='#62e7d3';gold='#ffc076';steel='#bdd1dd';paper='#e9f2f4'
f=plt.figure(figsize=(16.6,10),facecolor=navy)
def txt(x,y,t,k=16,col=ink,w='normal',ha='left'):f.text(x/1660,1-y/1000,t,va='center',ha=ha,fontsize=k,color=col,weight=w)
def line(a,b,c='#476778',w=1):
 f.lines.append(plt.Line2D([a[0]/1660,b[0]/1660],[1-a[1]/1000,1-b[1]/1000],color=c,lw=w,transform=f.transFigure))
txt(48,47,'KRÅKAN    /    M49      •      MONTERING',14,aqua,'bold')
txt(48,103,'Nackfästet i genomskärning',29,ink,'bold')
txt(1608,102,'Vänster skena    /    Mått i mm',15,grey,ha='right')
line((48,150),(1610,150))
ax=f.add_axes([.018,.085,.625,.735]);ax.set_aspect('equal');ax.axis('off');ax.set_xlim(144,70);ax.set_ylim(220,272)
def ln(a,b,col=grey,ls='-',w=1):ax.plot(*np.array([a,b]).T,c=col,lw=w,ls=ls)
def lab(x,y,t,c=ink,k=13,align='center',**kw):ax.text(x,y,t,color=c,fontsize=k,va='center',ha=align,**kw)
def dim(a,b,z,z1,z2,name):
 for x,t in [(a,z1),(b,z2)]:ln((x,t),(x,z-.6),grey,':')
 ax.annotate('',(a,z),(b,z),arrowprops={'color':grey,'arrowstyle':'<->','shrinkA':0,'shrinkB':0,'lw':1.2})
 lab((a+b)/2,z+1.6,name,ink,13,weight='bold',bbox=dict(facecolor=navy,edgecolor='none',pad=.4))
def section(q,col):
 a=c.Workplane('XZ',origin=(0,12.01,0)).add(q).section().val()
 for w in a.Wires():
  vv,ff=c.Face.makeFromWires(w).tessellate(.012,.065)
  arr=np.array([v.toTuple() for v in vv])[:,[0,2]]
  ax.tripcolor(arr[:,0],arr[:,1],np.asarray(ff),facecolors=np.ones(len(ff)),cmap=mpl.colors.ListedColormap([col]),edgecolors='face',lw=.35,antialiased=False)
  for e in w.Edges():
   pts=np.array([p.toTuple() for p in e.positions([i/15 for i in range(16)])])
   ax.plot(pts[:,0],pts[:,2],c=navy,lw=.6)
pal={'01':'#19a49e','02':'#f09649','03':steel,'04':'#69899d','05':'#ffe2a6','06':steel,'Ba':aqua}
for n,v in (components()|straps()).items():
 if v.Center().y>-1:section(v,pal[n[4:6]])
for x,x2 in [(72,93.5),(126.5,140)]:ax.add_patch(Rectangle((x,T-4),x2-x,4,facecolor='#4d7084'))
for z in [T-4,T]:ln((93.5,z),(126.5,z),grey,'--')
lab(81.5,234.75,'Bärplatta',ink,12)
dim(123,140,225.9,237,232.8,'17')
dim(99,113,225.9,229.3,229.3,'14')
ln((84,262.5),(84,268.1));ln((84,268.1),(74,268.1))
lab(79,269.8,'Bakåt',grey,13)
ax.annotate('Mot näbben',(142,257),(136,257),color=gold,fontsize=14,va='center',ha='left',weight='bold',arrowprops=dict(arrowstyle='->',color=gold,lw=1.6))
ln((132.7,244.3),(138.1,248.4),aqua)
lab(138,250.4,'Stopp',aqua,13,weight='bold')
for x in bands:
 a=profile(x,-3.9);b=profile(x,5)
 ln(a,b,aqua,'--')
lab(110,265.5,'Bandkanaler',aqua,14,weight='bold')
for x in bands:ln(profile(x,5),(110,263.8),aqua)
ln((84,262.53),(106.4,262.53),grey,':')
a=np.radians(np.linspace(0,29,60))
ax.plot(84+17*np.cos(a),262.53-17*np.sin(a),c=grey,lw=1.4)
lab(104,259,'29°',ink,14,weight='bold')
lab(106,222,'M3 × 10 underifrån',steel,13)
line((1070,190),(1070,892))
for y,n,t,info,color in [(218,'01','Två sidoskenor',['Mutterfickorna ska vända utåt.','För in fyra M3-muttrar per skena.'],gold),(396,'02','Överplattan',['Lägg stoppet mot näbben.','Använd fyra försänkta M3 × 10.'],aqua),(574,'03','Bärplattan',['Sätt brickorna under plattan.','Fäst i de två längsgående spåren.'],steel),(752,'04','Halsbasen',['Band får bara ligga över en fast del.','Håll servohorn och stag fria.'],aqua)]:
 txt(1120,y,n,16,color,'bold');txt(1180,y,t,19,ink,'bold')
 for i,it in enumerate(info):txt(1120,y+48+i*35,it,14,grey)
 if y<750:line((1120,y+129),(1608,y+129))
line((48,924),(1610,924))
txt(48,961,'Snittet går längs spåret vid Y = 12. Streckade linjer i bärplattan visar materialet bakom spåret. Bandens övre väg är öppen.',13,grey)
for suf in ['png','svg']:f.savefig(out/('Bilder/Snitt.'+suf),dpi=110)
