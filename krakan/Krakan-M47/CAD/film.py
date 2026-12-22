from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,subprocess,sys,os
from functools import lru_cache
out=Path(__file__).resolve().parents[1]
src=Path(os.environ['S'])/'clean'
arr=np.loadtxt(out/'Data'/'Bana34.csv',delimiter=';',skiprows=1)
dark='#112432';slate='#203444';light='#e8f3fa';muted='#a3bfce';warm='#ffc483';teal='#67e4d3';grid='#3f5b69'
@lru_cache(None)
def font(n,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',n)
def num(x,n=1):
 return (('%.'+str(n)+'f')%(0 if abs(x)<.5*10**-n else x)).replace('.',',').replace('-','−')
def pic(i):return Image.open(src/('%04d.png'%(73 if 73<=i<=97 else i))).convert('RGB')
def frame(j):
 t=(j-1)/24;a=np.array([np.interp(t,arr[:,0],v) for v in arr.T])
 im=Image.new('RGB',(1280,720),dark);im.paste(pic(j),(0,0));d=ImageDraw.Draw(im)
 def text(x,y,s,n=18,col=light,b=False,align='lm'):d.text((x,y),s,font=font(n,b),anchor=align,fill=col)
 def ln(x,y,X,Y,col=grid,w=1):d.line([(x,y),(X,Y)],fill=col,width=w)
 def point(x,y,col,s=5):d.ellipse((x-s,y-s,x+s,y+s),fill=col)
 text(32,34,'KRÅKAN    /    M47',17,teal,True)
 text(800,34,num(t,2)+'  s',19,light,True,'rm')
 # Orthographic camera at [.22,1.35,.49] with vertical world axis Z.
 w=np.array([.22,1.35,.49])-[-.022,0,.225];w/=np.linalg.norm(w)
 u=np.cross([0,0,1.],w);u/=np.linalg.norm(u);v=np.cross(w,u)
 def pos(x,z):
  proj=(np.array([u,-v])@np.array([x+.022,0,z-.225]))*(832/.84)+[416,301];return tuple(proj)
 x,y=pos(a[1]+a[8],a[9]);U,V=pos(a[1]+a[8],0)
 for f in np.arange(y,V,10):ln(x,f,x,min(f+5,V),teal,2)
 point(x,y,dark,10);point(x,y,teal,8);point(x,y,dark,3)
 if a[22]>.01:
  i,k=pos(a[1]+a[21],0);point(i,k,warm,6);ln(i,k+9,i,k+29,warm,2)
 text(866,44,'BERÄKNAD RÖRELSE     /     34:1',15,teal,True)
 phase='Upprätt' if j in [1,169] else 'Sänker kroppen' if t<2.9 else 'Tar stöd' if t<3 else 'Vilar på stjärten' if t<=4 else 'Avlastar stjärten' if t<4.2 else 'Reser sig'
 text(866,90,phase,31,light,True)
 ln(866,130,1246,130)
 for k,(label,s,co) in enumerate([('Höfthöjd',num(a[36],1)+' mm',light),('Vinglyft',num(a[37])+'°',light),('Hjulens läge',num(1000*a[1])+' mm',light),('Stöd över golv',num(a[20]*1000)+' mm',warm),('Last på stjärten',num(a[22],2)+' N',warm)]):
  y0=164+k*40;text(866,y0,label,17,muted);text(1246,y0,s,19,co,True,'rm')
 ln(866,359,1246,359)
 text(866,396,'Moment per benservo',20,light,True)
 for k,(lab,h,co) in enumerate([('Jämn last',26,teal),('75 % på ena sidan',33,warm)]):
  y0=439+k*34;point(872,y0,co);text(888,y0,lab,17);text(1246,y0,num(a[h],2)+' Nm',18,co,True,'rm')
 for yy in [.2,.5,.8]:
  Y=660-(yy-.2)*240;ln(904,Y,1246,Y);text(892,Y,num(yy),14,muted,False,'rm')
 for t0 in [0,3,4,7]:
  U=904+342*t0/7;ln(U,507,U,660);text(U,681,str(t0)+' s',14,muted,False,'mm')
 for h,co in [(26,teal),(33,warm)]:
  path=[(904+342*p[0]/7,660-(p[h]-.2)*240) for p in arr[::4]]
  d.line(path,fill=co,width=2)
  point(904+342*t/7,660-(a[h]-.2)*240,co,5)
 ln(904+342*t/7,506,904+342*t/7,660,light,1)
 d.rectangle((0,602,831,719),fill=slate)
 point(37,639,teal,6);text(56,639,'Tyngdpunkt',18,light,True)
 point(240,639,warm,6);text(259,639,'Stjärtkontakt',18,light,True)
 text(798,639,'Hjulmoment   '+num(abs(a[10]),3)+' Nm',18,light,True,'rm')
 text(32,684,'Plant golv    /    2,40 kg    /    Lastfall med servo utan avlastning från vilostopp',16,muted)
 return im
for j,name in [(1,'Start'),(73,'Vila'),(55,'Sankning')]:frame(j).save(out/'Bilder'/(name+'.png'))
pic(73).save(out/'Bilder'/'Korp.png')
if len(sys.argv)>1:sys.exit()
for plain,name in [(False,'Resning'),(True,'Helbild')]:
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','832x602' if plain else '1280x720','-r','12','-i','-','-an','-vcodec','libx264','-threads','3','-preset','fast','-crf','15','-pix_fmt','yuv420p','-movflags','+faststart',str(out/(name+'-M47.mp4'))]
 job=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for j in [1]*6+list(range(1,170,2))+[169]*5:
  job.stdin.write((pic(j) if plain else frame(j)).tobytes())
 job.stdin.close();assert job.wait()==0
