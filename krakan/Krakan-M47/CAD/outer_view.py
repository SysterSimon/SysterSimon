import os,ctypes as ct, numpy as np
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import binary_fill_holes,maximum_filter,minimum_filter,gaussian_filter
src=Path(os.environ['S'])
out=Path(__file__).resolve().parents[1]
draw=ct.CDLL(str(src/'surface.so')).draw
arr=np.ctypeslib.ndpointer(np.float32,flags='C_CONTIGUOUS')
draw.argtypes=[arr,ct.c_int,ct.c_int,ct.c_int,ct.c_float,ct.c_float,ct.c_float,arr,arr];draw.restype=None
bot=np.load(src/'bot.npy')*1000
rv=np.load(src/'common.npy')*1000@np.array([[.673,.74,0],[-.74,.673,0],[0,0,1]],'f')
def dim(p):return p.max((0,1))-p.min((0,1))
rv*=dim(bot)[0]/dim(rv)[0]
for p in (rv,bot):
 p-=p.min((0,1));p[:,:,:2]-=dim(p)[:2]*.5
 print(dim(p),flush=True)
def beak(p):
 a=p.reshape(-1,3)
 return np.median(a[a[:,0]>a[:,0].max()-1.5,2])
dz=beak(bot)-beak(rv)
rv[:,:,2]+=dz
print('aligned at beak shift',dz)
colors=['#162b40','#007970','#bf562b','#466278'];ink,teal,amber,grey=colors
canvas=Image.new('RGB',(1740,1190),'#f4f7f8');dr=ImageDraw.Draw(canvas)
def text(x,y,t,k,c=ink,b=True,anchor='lm'):
 dr.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',k),fill=c,anchor=anchor)
text(41,49,'KRÅKAN    /    M47      •      FORMKONTROLL',21,teal)
text(40,102,'Samma längd från näbb till stjärt',43)
text(1700,48,'Kråkan M47    /    588 × 250 × 504 mm',23,ink,True,'rm')
text(1700,94,'Orange kontur    /    Common Raven, skalad till 588 mm',22,amber,True,'rm')
rows=[]
def render(m,axis,w,h,cx,cy):
 xy=np.ascontiguousarray(m@np.asarray(axis,'f').T)
 Z=np.full((2*h,2*w),-1e4,'f');G=np.zeros_like(Z)
 draw(xy,len(m),2*w,2*h,2.38,cx*2,cy*2,Z,G)
 mask=Z>-9999
 shade=.35*G+.65*gaussian_filter(G,2.)
 edges=gaussian_filter(np.minimum(maximum_filter(Z,5)-Z,10),2.)/10
 rgb=np.clip(22+np.minimum(shade**2,1)*107-edges*52,11,220)
 rgb=np.dstack((rgb*.78,rgb*.94+6,rgb+16))
 rgb[~mask]=[244,247,248]
 return rgb,binary_fill_holes(mask)
for lab,axis,x,y,w,h in [('Sida',[[-1,0,0],[0,0,1],[0,1,0]],28,155,760,690),('Framifrån',[[0,1,0],[0,0,1],[1,0,0]],881,155,370,690),('Bakifrån',[[0,-1,0],[0,0,1],[-1,0,0]],1307,155,370,690),('Ovanifrån',[[-1,0,0],[0,-1,0],[0,0,1]],28,859,760,307)]:
 cx=w/2;cy=h-14 if lab!='Ovanifrån' else h/2
 im,m=render(bot,axis,w,h,cx,cy)
 _,r=render(rv,axis,w,h,cx,cy)
 outline=maximum_filter(r,5)^minimum_filter(r,5)
 if lab!='Ovanifrån':outline[int(2*cy):]=False
 im[outline]=[210,94,31]
 canv=Image.fromarray(np.uint8(im)).resize((w,h),Image.Resampling.LANCZOS)
 canvas.paste(canv,(x,y))
 rows.append([lab,round(m.sum()/2.38**2),round(r.sum()/2.38**2),round((m&r).sum()/(m|r).sum(),5)])
 text(x+10,y+18,lab,22,teal)
 if lab!='Ovanifrån':dr.line((x,y+cy,x+w,y+cy),fill='#849ca5',width=2)
dr.line((883,869,1685,869),fill=teal,width=2)
text(890,916,'Vad skiljer formen?',27)
for i,t in enumerate(['Kråkan är 47 mm bredare över vingarna.','Näbbarna ligger på samma höjd. Stjärten går upp','jämfört med originalets hängande stjärtfjädrar.']):text(890,966+i*32,t,21,grey,False)
text(890,1090,'Referens och metod',19,teal)
for j,t in enumerate(['Den orange linjen visar Kruk.obj med grenen som korpen sitter på.','Fåglarna har olika hållning. Grenen är avklippt vid robotens golv.']):text(890,1126+j*26,t,18,grey,False)
canvas.save(out/'Bilder'/'Kontur.png')
import csv
with open(out/'Data'/'Kontur.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Vy','Kråkan yta mm2','Kruk.obj skalad mm2','Snitt genom union']);w.writerows(rows)
