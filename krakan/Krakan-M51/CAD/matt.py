from krage import *
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Circle,Arc
from scipy.spatial import ConvexHull
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'path'})
bg='#10222f';ink='#eff7fb';mute='#a8c0ce';aqua='#5ce3d3';gold='#ffc06b';slate='#597684'
fig=plt.figure(figsize=(16,9.3),facecolor=bg)
def txt(x,y,t,k=16,col=ink,w='normal',ha='left'):
 fig.text(x/1600,1-y/930,t,va='center',ha=ha,fontsize=k,color=col,weight=w)
def line(a,b,c=slate,w=1):
 fig.lines.append(plt.Line2D([a[0]/1600,b[0]/1600],[1-a[1]/930,1-b[1]/930],color=c,lw=w,transform=fig.transFigure))
txt(48,45,'KRÅKAN    /    M51      •      NACKMEKANISM',14,aqua,'bold')
txt(48,99,'Mer plats under näbben',30,ink,'bold')
txt(1545,92,'160 mm hals    /    17,5° nick    /    stängd näbb',15,mute,ha='right')
line((48,146),(1550,146))
def draw(v,x0,label,col):
 txt(x0+10,197,label,17,col,'bold')
 ax=fig.add_axes([x0/1600,1-610/930,.45,372/930]);ax.set_facecolor('#183242')
 ax.set_xlim(264,163);ax.set_ylim(340,392);ax.set_aspect('equal')
 ax.set_xticks([]);ax.set_yticks([])
 for sp in ax.spines.values():sp.set_visible(False)
 t=trimesh.load_mesh(D/(v+'.stl'))
 s=t.section([0,1,0],[0,0,0])
 for a in s.discrete:ax.add_patch(Polygon(a[:,[0,2]],closed=True,facecolor=col,edgecolor=col,lw=1.5))
 for n in ('16 Undernäbb','16 Övernäbb'):
  b=data[n].reshape(97,64,3)
  a=np.concatenate([b[np.arange(97),b[:,:,2].argmax(1)],b[np.arange(97),b[:,:,2].argmin(1)][::-1]])
  a=(a-p)@ry(17.5).T +O+160*u
  ax.add_patch(Polygon(a[:,[0,2]],closed=True,fc='#405866',ec='#adc3ce',lw=1.3))
 h=ht(160,17.5,0,0)[1]
 q=m.findDistance(sect(t),headparts()[1],h)
 A,B=[np.array([pt.x,pt.z]) for pt in [q.a.proj.point,h(q.b.proj.point)]]
 C=(A+B)*.5
 ax.plot([A[0],B[0]],[A[1],B[1]],color=ink,marker='o',ms=5,lw=2.2)
 ax.plot([C[0],C[0]-6,C[0]-9],[C[1],C[1]-3,C[1]-3],color=ink,lw=1.15)
 ax.text(C[0]-11,C[1]-3,('%.1f mm'%math.sqrt(q.distSq)).replace('.',','),color=ink,fontsize=19,weight='bold',va='center')
 ax.text(260,344,'Kragens framkant',color=col,fontsize=13,va='bottom')
 ax.annotate('',[206,353],[229,345.6],arrowprops=dict(arrowstyle='->',lw=1.3,color=col))
draw('41-Krage',44,'41    /    Tidigare krage',gold)
draw('41B-Krage',832,'41B    /    Sänkt framkant',aqua)
for x,t in [(50,'Halslängd'),(480,'160 mm'),(865,'165 mm'),(1250,'170 mm')]:
 txt(x,666,t,15,mute,'bold')
for i,c in enumerate([gold,aqua]):
 y=732+i*61
 line((48,y-32),(1550,y-32),'#3b5565')
 txt(50,y,['Tidigare spel','Nytt spel'][i],17,c,'bold')
 for x,h in zip([480,865,1250],[160,165,170]):
  a=np.loadtxt(D/'Stangd.csv',delimiter=';',skiprows=1)
  t=a[(a[:,0]==h)&(a[:,1]==17.5),i+2][0]
  txt(x,y,('%.1f mm'%t).replace('.',','),18,c,'bold')
line((48,841),(1550,841))
txt(50,884,'Längdsnitt nära mittlinjen. Måtten är minsta 3D-avstånd till det hårda skalet, före tyg och fjädrar.',14,mute)
for ext in ['png','svg']:fig.savefig(out/'Bilder'/('Spel.'+ext),dpi=140)
