from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,csv,subprocess,sys
from functools import lru_cache
out=Path(__file__).resolve().parents[1]
a,b=[np.loadtxt(out/'Data'/('Forsok%d.csv'%i),delimiter=';',skiprows=1) for i in [34,47]]
dark='#102636';gray='#455F70';teal='#007569';mint='#6AE3CB';bg='#F1F4F4';orange='#BF592C';gold='#F7BC75'
@lru_cache(None)
def font(size,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
def fmt(x,n=1):
 return (('%.'+str(n)+'f')%(0 if abs(x)<.5*10**-n else x)).replace('.',',').replace('-','−')
def frame(t):
 t=round(t*24)/24
 j=round(t*24)+1
 img=Image.new('RGB',(1280,720),bg)
 pic=Image.open('clean/%04d.png'%j)
 img.paste(pic,(0,0));d=ImageDraw.Draw(img)
 def line(x,y,x1,y1,col,w=1):d.line([(x,y),(x1,y1)],fill=col,width=w)
 def txt(x,y,s,size=18,b=False,col=dark,align='lm'):
  d.text((x,y),s,font=font(size,b),anchor=align,fill=col)
 def dot(x,y,col,r=5):d.ellipse((x-r,y-r,x+r,y+r),fill=col)
 def val(v):return np.interp(t,a[:,0],v)
 def graph(x,y,w,h,low,high,fields,grid,col):
  def xy(tt,v):return x+(tt/4)*w,y+h-(v-low)/(high-low)*h
  for v in grid:
   _,yy=xy(0,v);line(x,yy,x+w,yy,col)
  for tt in (1,2,3,4):
   xx,_=xy(tt,0);line(xx,y,xx,y+h,col)
  for v,co in fields:
   pts=[(int(u),int(z)) for u,z in zip(*xy(a[:,0],v))]
   d.line(pts,co,width=3)
  xx,_=xy(t,0)
  line(xx,y,xx,y+h,col,2)
  for v,co in fields:
   xx,yy=xy(t,val(v));dot(xx,yy,co,6)
 txt(23,26,'KRÅKAN    /    M41',17,True,'#D6E4EE')
 txt(693,26,fmt(t,2)+' s',18,True,'#D6E4EE','rm')
 d.rectangle((0,566,719,719),fill=dark)
 txt(24,594,'Hjulens läge längs golvet',19,True,'white')
 txt(692,594,fmt(val(a[:,1])*1000)+' mm',22,True,mint,'rm')
 graph(77,618,610,82,-10,100,[(1000*a[:,1],mint)],[0,45,90],'#486372')
 for n in [0,45,90]:txt(58,700-82*(n+10)/110,str(n),14,False,'#D9E5E8','rm')
 txt(753,41,'SIMULERAD BALANS    /    34:1',16,True,teal)
 txt(751,88,'10° framåtlutning',34,True)
 line(753,125,1245,125,'#BECFD2')
 for k,(lab,raw,u,col,prec) in enumerate([('Avvikelse från jämvikt',np.degrees(a[:,2]),'°',teal,1),('Hjulens fart',a[:,3],' m/s',dark,2),('Ström per motor',a[:,7],' A',dark,2),('Stjärtstöd över golv',a[:,13]*1000,' mm',dark,1)]):
  z=160+k*42
  txt(753,z,lab,19);txt(1245,z,fmt(val(raw),prec)+u,22,True,col,'rm')
 line(753,318,1245,318,'#BECFD2')
 txt(753,351,'Vinkel mot jämvikt',18,True)
 graph(806,376,435,92,-5,11,[(np.degrees(a[:,2]),teal)],[-4,0,10],'#BCCDD0')
 for n in [-4,0,10]:txt(792,468-(n+5)/16*92,fmt(n,0)+'°',14,False,gray,'rm')
 txt(753,505,'Spänningsbehov',18,True)
 txt(1099,505,'34:1',17,True,teal);txt(1182,505,'47:1',17,True,orange)
 graph(806,533,435,95,0,10,[(abs(b[:,8]),orange),(abs(a[:,8]),teal)],[0,5,9.4],'#BCCDD0')
 for n in [0,5,9.4]:txt(792,628-n/10*95,fmt(n,int(n==9.4))+' V',14,False,gray,'rm')
 for sec in range(5):txt(806+435*sec/4,650,str(sec)+' s',14,False,gray,'mm')
 txt(753,690,'Plant golv   •   2,35 kg   •   Halv hastighet',16,False,gray)
 return img
if __name__=='__main__':
 frame(.375).save(out/'Bilder'/'Balans.png')
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-','-an','-vcodec','libx264','-threads','3','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Balans-M41.mp4')]
 job=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for j in [1]*6+list(range(1,98))+[97]*5:
  job.stdin.write(frame((j-1)/24).tobytes())
 job.stdin.close();assert job.wait()==0
