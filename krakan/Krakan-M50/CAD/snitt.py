"""Section of actual M50 mounted geometry, units mm."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch
import trimesh as tr, os
import numpy as np
from pathlib import Path
src=Path(os.environ['S'])
out=Path(__file__).resolve().parents[1]
mpl.rcParams.update({'font.family':'DejaVu Sans','svg.fonttype':'path'})
navy='#10232f';grey='#a3bfce';ink='#eff7fb';aqua='#62e7d3';gold='#ffc076';steel='#bdd1dd';paper='#e9f2f4'
f=plt.figure(figsize=(16,9.5),facecolor=navy)
def txt(x,y,t,k=16,col=ink,w='normal',ha='left'):f.text(x/1600,1-y/950,t,va='center',ha=ha,fontsize=k,color=col,weight=w)
def line(a,b,c='#476778',w=1):
 f.lines.append(plt.Line2D([a[0]/1600,b[0]/1600],[1-a[1]/950,1-b[1]/950],color=c,lw=w,transform=f.transFigure))
txt(48,46,'KRÅKAN    /    M50      •      MONTERING',14,aqua,'bold')
txt(48,104,'Så sitter stjärten under batteriet',29,ink,'bold')
txt(1550,100,'Längdsnitt    /    Mått i mm',15,grey,ha='right')
line((48,146),(1552,146))
meshes={p.stem:tr.load_mesh(p) for p in src.glob('*.stl') if p.stem.startswith(('60B','E-10','58-','E-Badd'))}
def diagram(pos,cx,cy,dx,dy,y):
 ax=f.add_axes(pos,facecolor=paper)
 ax.set(xlim=(cx,cx+dx),ylim=(cy,cy+dy));ax.set_aspect('equal');ax.set_xticks([]);ax.set_yticks([])
 for sp in ax.spines.values():sp.set_visible(False)
 for n,t in meshes.items():
  s=t.section([0,1,0],[0,y,0])
  if s is None:continue
  color=next(v for k,v in [('E-10','#355476'),('E-Badd','#9bb6c3'),('60B-Sad','#13968e'),('60B-Skr','#ccdae3'),('60B-Mut','#eda74e'),('58-','#273545')] if n.startswith(k))
  paths=[]
  for p in s.discrete:
   p=p[:,[0,2]]
   if len(p)<3:continue
   paths.append(MPath(p,closed=True))
  if paths:ax.add_patch(PathPatch(MPath.make_compound_path(*paths),lw=.85,ec='#193749',fc=color))
 return ax
def dim(ax,a,b,label,off=(0,.7),ha='center'):
 ax.annotate('',b,a,arrowprops=dict(arrowstyle='<->',color=navy,lw=1.15,shrinkA=0,shrinkB=0))
 ax.text((a[0]+b[0])/2+off[0],(a[1]+b[1])/2+off[1],label,color=navy,size=13,weight='bold',ha=ha,va='center',bbox=dict(facecolor=paper,edgecolor='none',pad=1.5))
def note(ax,t,a,b,ha='left'):
 ax.annotate(t,a,b,ha=ha,va='center',size=13,weight='bold',color=navy,bbox=dict(facecolor=paper,edgecolor='none',pad=2),arrowprops=dict(arrowstyle='->',lw=1.1,color=navy))
txt(48,189,'01   Rör och sadel',18,aqua,'bold')
txt(849,189,'02   Infästning med M3',18,aqua,'bold')
ax=diagram([.03,.333,.462,.439],-77,199,52,29.3,.001)
ax.set_ylim(200,242.6);ax.set_xlim(-89,-20)
note(ax,'Bärplatta 4,0',(-48,235),(-84,236.5))
note(ax,'Rör 8 / 6',(-70,211.5),(-85,220))
note(ax,'Sadel 60B',(-48,225),(-31.8,228))
note(ax,'Limspalt 0,10',(-49,212.25),(-44,204),'center')
ax=diagram([.52,.333,.45,.439],-56.2,220.8,34.8,20.15,-13.351)
for x in [-44.6,-33]:
 ax.plot([x,x],[221.6,238.3],color='#4e6574',lw=.8,ls='-.')
dim(ax,(-44.6,222.5),(-33,222.5),'11,60',(0,0))
note(ax,'Batteribädd',(-40.5,238.4),(-52,239.2))
note(ax,'0,29',(-33.6,236.71),(-28.5,238.8))
note(ax,'M3',(-30.8,226.6),(-26.5,226))
line((48,670),(1552,670))
for x,h,a1,a2,a3 in [(48,'Röret limmas i båda ändarna','För in kolfiberröret 24,0 mm i sadeln och','10,4 mm i stjärtskon. Rörlängden är 254,58 mm.','Rörsätets diameter är 8,2 mm i båda delarna.'),(840,'Sätt i skruvarna ovanifrån','Tre försänkta M3 × 12 med Ø6,72 mm huvud.','Muttrarna sätts i underifrån. Montera batteriet','sist. Huvudena måste ligga under plattans yta.')]:
 txt(x,717,h,17,ink,'bold')
 for j,l in enumerate([a1,a2,a3]):txt(x,765+34*j,l,15,grey)
line((48,878),(1552,878))
txt(48,910,'Båda snitten visar den monterade CAD-modellen. Snitten har olika skala.',13,aqua)
txt(1552,910,'Kråkan    /    60B',13,grey,ha='right')
for ext in ('svg','png'):f.savefig(out/'Bilder'/('Snitt.'+ext),dpi=140)
