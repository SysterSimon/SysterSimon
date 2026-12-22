import os,numpy as np,ctypes as ct
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path(__file__).resolve().parents[1]
draw=ct.CDLL('./raster.so').draw
draw.argtypes=[ct.c_void_p,ct.c_int,ct.c_void_p,ct.c_void_p,ct.c_int]
N=800;navy='#182f41';green='#00726B'
im=Image.new('RGB',(1740,1110),'#F3F7F9');canvas=ImageDraw.Draw(im)
def text(x,y,t,z,c=navy,bold=False,anchor='lt'):
 f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if bold else '')+'.ttf',z)
 canvas.text((x,y),t,c,font=f,anchor=anchor)
text(48,35,'Kråkan   /   Silhuettstudie',42,navy,True)
text(48,100,'Ortografisk projektion  •  Samma bildlängd från näbb till stjärt i sidovy',23)
for j,t in enumerate(['Sida','Framifrån','Bakifrån','Ovanifrån']):text(250+j*415,160,t,24,navy,True,'mt')
for i,name in enumerate(['reference','robot']):
 data=np.load(name+'.npz');v=data['v'];f=np.ascontiguousarray(data['f'],dtype='i')
 if i==0:
  axis=-np.linalg.eigh(np.cov(v[:,:2].T))[1][:,1]
  v[:,:2]=v[:,:2]@np.array([axis,[-axis[1],axis[0]]]).T
 print(name,np.ptp(v,axis=0),flush=True)
 v-=.5*(v.max(0)+v.min(0));v*=.935*N/np.ptp(v[:,0])
 y=192+434*i
 text(42,y+6,('COMMON RAVEN  /  KRUK','KRÅKAN  /  M30')[i],18,green,True)
 for j,(a,b,sign) in enumerate([(0,2,-1),(1,2,1),(1,2,-1),(0,1,-1)]):
  z=np.ascontiguousarray(v[:,[a,b]]*[sign,-1]+N/2,dtype='f')
  p=np.zeros((N,N),'uint8');draw(p.ctypes.data,N,z.ctypes.data,f.ctypes.data,len(f))
  mask=Image.fromarray(p).resize((405,405),Image.Resampling.LANCZOS)
  im.paste([navy,green][i],(48+j*415,y+24,453+j*415,y+429),mask)
text(45,1065,'Referensen är den uppladdade 3D-modellen. Proportionerna påverkas av pose och fjäderdräkt.',21)
im.save(out/'Bilder'/'Silhuett.png')
im.resize((950,606),Image.Resampling.LANCZOS).save('sil.jpg',quality=92)
