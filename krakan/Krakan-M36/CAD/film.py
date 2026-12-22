from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,csv,subprocess,sys
from functools import lru_cache
out=Path(__file__).resolve().parents[1]
a=np.loadtxt(out/'Data'/'Resning.csv',delimiter=';',skiprows=1)
with (out/'Data'/'Ledlast.csv').open() as f:r=list(csv.reader(f,delimiter=';'))[1:]
def series(frac):
 def load(tr):return np.array([[float(x[2]),float(x[10])] for x in r if x[0]==tr and float(x[1])==frac])
 lo,hi,rest=load('Ned'),load('Upp'),load('Vila')[0,1]
 t=a[:,0]
 return np.where(t<=3,np.interp(t,*lo.T),np.where(t>=4,np.interp(t-4,*hi.T),rest))
servo=series(.5);skew=series(.75)
dark='#102636';gray='#455F70';teal='#007569';mint='#6AE3CB';bg='#F1F4F4';orange='#BF592C';gold='#F7BC75'
@lru_cache(None)
def font(size,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
def fmt(x,n=1):
 return (('%.'+str(n)+'f')%(0 if abs(x)<.5*10**-n else x)).replace('.',',').replace('-','−')
def frame(t):
 t=round(t*24)/24
 j=round(t*24)+1
 img=Image.new('RGB',(1280,720),bg)
 pic=Image.open('clean/%04d.png'%(73 if 73<=j<=97 else j))
 img.paste(pic,(0,0));d=ImageDraw.Draw(img)
 def line(x,y,x1,y1,col,w=1):d.line([(x,y),(x1,y1)],fill=col,width=w)
 def txt(x,y,s,size=18,b=False,col=dark,align='lm'):
  d.text((x,y),s,font=font(size,b),anchor=align,fill=col)
 def dot(x,y,col,r=5):d.ellipse((x-r,y-r,x+r,y+r),fill=col)
 def val(v):return np.interp(t,a[:,0],v)
 def graph(x,y,w,h,low,high,fields,grid,col):
  def xy(tt,v):return x+(tt/7)*w,y+h-(v-low)/(high-low)*h
  for v in grid:
   _,yy=xy(0,v);line(x,yy,x+w,yy,col)
  for tt in (3,4):
   xx,_=xy(tt,0);line(xx,y,xx,y+h,col)
  for v,co in fields:
   pts=[(int(u),int(z)) for u,z in zip(*xy(a[:,0],v))]
   d.line(pts,co,width=3)
  xx,_=xy(t,0)
  line(xx,y,xx,y+h,col,2)
  for v,co in fields:
   xx,yy=xy(t,val(v));dot(xx,yy,co,6)
 txt(23,26,'KRÅKAN    /    M36',17,True,'#D6E4EE')
 txt(693,26,fmt(t,2)+' s',18,True,'#D6E4EE','rm')
 d.rectangle((0,566,719,719),fill=dark)
 txt(24,594,'Hjulens läge längs golvet',19,True,'white')
 txt(692,594,fmt(val(a[:,1])*1000)+' mm',22,True,mint,'rm')
 graph(77,618,610,82,-30,40,[(1000*a[:,1],mint)],[-20,0,32],'#486372')
 for n in [-20,0,32]:txt(58,700-82*(n+30)/70,('+' if n>0 else '')+str(n).replace('-','−'),14,False,'#D9E5E8','rm')
 txt(753,41,'MEKANIK    /    BERÄKNAD RÖRELSE',16,True,teal)
 tag='Sänker kroppen' if t<2.66 else 'Sätter ned stjärten' if t<3 else 'Vilar på stjärten' if t<=4 else 'Lyfter stjärten' if t<4.4 else 'Reser sig' if t<7 else 'Står upprätt'
 txt(751,88,tag,34,True)
 line(753,125,1245,125,'#BECFD2')
 for k,(lab,raw,u,col,prec) in enumerate([('Höftvinkel',a[:,4],'°',dark,1),('Stjärtstöd över golv',a[:,20]*1000,' mm',dark,1),('Belastning på stjärtstöd',a[:,22],' N',dark,2),('Moment per hjul',abs(a[:,10]),' Nm',dark,3)]):
  z=160+k*47
  txt(753,z,lab,20,False,gray);txt(1245,z,fmt(val(raw),prec)+u,22,True,col,'rm')
 line(753,337,1245,337,'#BECFD2')
 txt(753,374,'Moment per benservo',23,True)
 for k,(lab,v,co) in enumerate([('Jämn last',servo,teal),('75 % på ena sidan',skew,orange)]):
  z=419+40*k;dot(762,z,co,6);txt(780,z,lab,19,False,gray)
  txt(1245,z,fmt(val(v),2)+' Nm',23,True,co,'rm')
 graph(808,504,435,122,.2,.8,[(servo,teal),(skew,orange)],[.2,.5,.8],'#BCCDD0')
 for n in [.2,.5,.8]:txt(792,626-(n-.2)/.6*122,fmt(n),15,False,gray,'rm')
 for sec in [0,3,4,7]:txt(808+435*sec/7,649,str(sec)+' s',14,False,gray,'mm')
 txt(753,689,'Modell på plant golv  •  2,40 kg  •  Utan fysisk provning',16,False,gray)
 return img
if __name__=='__main__':
 if len(sys.argv)>1:
  frame(float(sys.argv[1])).save('demo.png');sys.exit()
 for k,n in [(0,'Start'),(2.75,'Bromsning'),(3.5,'Vila'),(4.17,'Lyft')]:frame(k).save(out/'Bilder'/(n+'.png'))
 for plain,name in [(False,'Resning-M36'),(True,'Helbild-M36')]:
  cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x566' if plain else '1280x720','-r','24','-i','-','-an','-vcodec','libx264','-threads','3','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(out/(name+'.mp4'))]
  job=subprocess.Popen(cmd,stdin=subprocess.PIPE)
  for j in [1]*12+list(range(1,170))+[169]*11:
   im=Image.open('clean/%04d.png'%(73 if 73<=j<=97 else j)).convert('RGB') if plain else frame((j-1)/24)
   job.stdin.write(im.tobytes())
  job.stdin.close();assert job.wait()==0
