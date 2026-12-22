from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import numpy as np,csv,subprocess,sys
from functools import lru_cache
out=Path(__file__).resolve().parents[1]
a=np.loadtxt(out/'Data'/'Rorelse.csv',delimiter=';',skiprows=1)
dark='#102636';gray='#455F70';teal='#007569';mint='#6AE3CB';bg='#F1F4F4';orange='#BF592C';gold='#F7BC75'
@lru_cache(None)
def font(size,b):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',size)
def fmt(x,n=1):
 return (('%.'+str(n)+'f')%(0 if abs(x)<.5*10**-n else x)).replace('.',',').replace('-','−')
def frame(j):
 t=a[j-1,0];row=a[j-1]
 img=Image.new('RGB',(1280,720),bg)
 pic=Image.open('clean/%04d.png'%j)
 img.paste(pic,(0,0));d=ImageDraw.Draw(img)
 def line(x,y,x1,y1,col,w=1):d.line([(x,y),(x1,y1)],fill=col,width=w)
 def txt(x,y,s,size=18,b=False,col=dark,align='lm'):
  d.text((x,y),s,font=font(size,b),anchor=align,fill=col)
 def dot(x,y,col,r=5):d.ellipse((x-r,y-r,x+r,y+r),fill=col)
 txt(23,30,'KRÅKAN    /    M42',17,True,'#D6E4EE')
 txt(692,30,fmt(t,2)+' s',18,True,'#D6E4EE','rm')
 d.rectangle((0,635,719,719),fill=dark)
 txt(25,677,'Höjdskillnad mellan hjulnaven',20,True,'white')
 txt(690,677,fmt(abs(row[14]-row[15]))+' mm',27,True,mint,'rm')
 txt(754,42,'SIDOLUTNING    /    BERÄKNADE LÄGEN',16,True,teal)
 txt(751,95,'Vänster sida högre' if row[1]>.05 else 'Höger sida högre' if row[1]<-.05 else 'Plant underlag',32,True)
 line(753,137,1245,137,'#BECFD2')
 txt(753,178,'Bordets lutning',19);txt(1245,178,fmt(abs(row[1]))+'°',25,True,teal,'rm')
 txt(753,225,'Höfthöjd över mitten',19);txt(1245,225,'170 mm',23,True,dark,'rm')
 txt(753,272,'Kroppens sidolutning',19);txt(1245,272,'0°',23,True,dark,'rm')
 line(753,312,1245,312,'#BECFD2')
 txt(753,351,'Kråkans ben',17,True)
 for sign,ix in enumerate([1,0]):
  col=[orange,teal][sign];x=[1092,1245][sign]
  txt(x,351,['Höger','Vänster'][sign],17,True,col,'rm')
  for k,(unit,num,prec) in enumerate([('°',row[6+ix],1),(' %',row[9] if ix==0 else 100-row[9],1),(' Nm',row[22+6*ix],3)]):
   txt(x,393+39*k,fmt(num,prec)+unit,19,True,col,'rm')
 for k,lab in enumerate(['Höftvinkel','Andel av vikten','Servomoment']):txt(753,393+39*k,lab,18)
 line(753,507,1245,507,'#BECFD2')
 txt(753,542,'Höftvinkel under rörelsen',17,True)
 def xy(t,deg):return 805+t*436/8.5,647-(deg-40)*4
 for deg in [40,50,60]:
  x,y=xy(0,deg);line(805,y,1241,y,'#BECFD2');txt(789,y,str(deg)+'°',14,False,gray,'rm')
 line(*xy(t,60),*xy(t,40),'#698793',2)
 for col,num in [(teal,6),(orange,7)]:
  d.line([xy(r[0],r[num]) for r in a],col,width=3)
  dot(*xy(t,row[num]),col,5)
 txt(753,687,'Modellen visar jämviktslägen utan fysisk provning.',16,False,gray)
 return img
if __name__=='__main__':
 frame(30).save(out/'Bilder'/'Sidolutning.png')
 if len(sys.argv)>1:sys.exit()
 frame(72).save(out/'Bilder'/'Omvant.png')
 cmd=['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','12','-i','-','-an','-vcodec','libx264','-threads','3','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'Sidolutning-M42.mp4')]
 job=subprocess.Popen(cmd,stdin=subprocess.PIPE)
 for j in [1]*3+list(range(1,104))+[103]*2:
  job.stdin.write(frame(j).tobytes())
 job.stdin.close();assert job.wait()==0
