from spel import *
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
txt(48,45,'KRÅKAN    /    M48      •      NACKMEKANISM',14,aqua,'bold')
txt(48,99,'Frigång när Kråkan hukar',30,ink,'bold')
txt(1545,92,'Sidovy i chassits koordinater    /    mm',15,mute,ha='right')
line((48,146),(1550,146))
ax=fig.add_axes([.018,.059,.565,.766])
ax.set_xlim(337,20);ax.set_ylim(218,468);ax.set_aspect('equal');ax.axis('off')
def poly(a,fc,ec,w=1,**kw):
 ax.add_patch(Polygon(a,closed=True,facecolor=fc,edgecolor=ec,lw=w,joinstyle='round',**kw))
def l(pts,c,w=1,**kw):ax.plot(*np.array(pts).T,color=c,lw=w,**kw)
def label(x,z,t,c=mute,k=13,**kw):ax.text(x,z,t,color=c,fontsize=k,va='center',**kw)
def pt(x,h):return (O+T@[x,0,h])[[0,2]]
for n in ['41-Krage','42-Brost']:
 a=trimesh.Trimesh(data[n],data[n+'.f'],process=False)
 cuts=trimesh.intersections.mesh_plane(a,[0,1,0],[0,.1,0])
 for q in cuts:
  if q[:,0].mean()>129:l(q[:,[0,2]],slate,1.9,zorder=1)
poly([[140,232.83],[140,236.83],[28,236.83],[28,232.83]],'#334e60','#7995a3')
v=data['17 12-Kil'][:,[0,2]]
poly(v[ConvexHull(v).vertices],'#a06530',gold,1.5)
poly([pt(x,h) for x,h in [(-28,10),(-28,170),(28,170),(28,10)]],'#203d49','#488484',1,ls=(0,(4,4)))
poly([pt(x,h) for x,h in [(-25,0),(-25,165),(25,165),(25,0)]],'#19525b',aqua,1.35)
l([pt(0,0),pt(0,165)],aqua,1,ls=(0,(5,4)))
l([[106,254],[106,356]],mute,.9,ls=(0,(4,4)))
arc=np.linspace(0,math.radians(29),20);l(np.c_[106+46*np.sin(arc),254+46*np.cos(arc)],gold,1.4)
label(114,287,'29°',gold,14,ha='center',weight='bold')
for h in (160,170):l([pt(-25,h),pt(25,h)],'#67bfb9',.9,ls=':')
for n in ['16 Övernäbb','16 Undernäbb','16 Käkbas','16 Skallmodell']:
 a=data[n][:,[0,2]]
 if n.endswith('näbb'):
  b=a.reshape(97,64,2);v=np.concatenate([np.c_[b[:,0,0],b[:,:,1].max(1)],np.c_[b[:,0,0],b[:,:,1].min(1)][::-1]])
 else:v=a[ConvexHull(a).vertices]
 globals().setdefault('pieces',[]).append(v)
p2=p[[0,2]]
def turn(a,v):return (v-p2)@ry(a)[::2,::2].T+p2
for i,v in enumerate(pieces):poly(turn(17.5,v),'#683f28' if i<2 else '#805337',gold,1.25,zorder=3)
for i,v in enumerate(pieces):poly(v,'#243b4c' if i<2 else '#385163',ink,1.3,zorder=4)
ax.add_patch(Circle(p2,4,color=bg,ec=aqua,lw=2,zorder=6))
ax.add_patch(Circle(p2,1.4,color=aqua,zorder=7))
l([p2,[126,398.31],[114,411]],aqua,1,zorder=5)
label(111,411,'Nackled',aqua,14,weight='bold')
label(111,399,'165 mm från basen',mute,12)
label(324,451,'Stående',ink,14,weight='bold')
l([[288,451],[263,451],[244,434]],ink,1,zorder=5)
label(325,338,'Hukad',gold,14,weight='bold')
l([[296,344],[285,360]],gold,1.3,zorder=5)
g=np.loadtxt(out/'Data/Kragkant.csv',skiprows=1,delimiter=';')[5,2:].reshape(2,3)[:,[0,2]]
l(g,aqua,2.1,zorder=6)
for a in g:ax.add_patch(Circle(a,1.3,fc=aqua,zorder=7))
l([g.mean(0),[246,369],[246,325],[241,320]],aqua,1,zorder=5)
label(239,316,'10,2 mm',aqua,15,weight='bold')
label(239,304,'till kragen',mute,12)
label(68,334,'60 × 50 mm',aqua,14,weight='bold',ha='center')
label(68,322,'bredd × djup',mute,12,ha='center')
l([pt(-20,104),[102,338],[96,338]],aqua,1)
l([[102,245],[84,260],[72,260]],gold,1.2)
label(69,260,'Kil',gold,14,weight='bold')
label(69,224,'Bärplatta',mute,12,ha='center')
line((931,182),(931,852))
txt(995,201,'Huvudet vrids 17,5°',22,gold,'bold')
txt(995,250,'Vinkeln gäller nacken relativt kroppen.',14,mute)
txt(995,283,'Servoutslaget beror på stagens geometri.',14,mute)
line((995,330),(1540,330))
txt(995,379,'Ledhöjd längs halsen',15,ink,'bold')
txt(1540,379,'Minsta spel',15,ink,'bold','right')
vals=np.loadtxt(out/'Data/Kragkant.csv',skiprows=1,delimiter=';')
for j,i in enumerate((0,5,10)):
 y=443+j*67;c=aqua if i==5 else ink
 txt(995,y,str(int(vals[i,0]))+' mm',17,c,'bold')
 line((1140,y),(1140+vals[i,1]*14,y),aqua if i==5 else slate,8)
 txt(1540,y,('%.1f mm'%vals[i,1]).replace('.',','),17,c,'bold','right')
line((995,630),(1540,630))
txt(995,685,'Kabelutrymme',19,ink,'bold')
txt(995,734,'3 mm extra per sida från 10 mm över basen.',14,mute)
txt(995,774,'Vid främre stoppet återstår bara 0,9 mm.',14,mute)
txt(995,814,'Föreslagen kabelväg bakåt.',14,aqua,'bold')
txt(48,893,'CAD-kontroll med förenklad skalle och stängd näbb. Fästhål, stag och mjuk fjäderdräkt återstår att kontrollera.',13,mute)
for suffix in ['png','svg']:fig.savefig(out/('Bilder/Profil.'+suffix),dpi=110)
