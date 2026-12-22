from clearance import *
d=dict(np.load(geo/'Bojd.npz'))
names=sorted(n for n in d if '.' not in n)
for side,sign in [('V',1),('H',-1)]:
 vv=[];ff=[];sz=0
 for n in names:
  vv.append(d[n]*[1,sign,1]);ff.append(d[n+'.f'][:,::sign]+sz);sz+=len(d[n])
 data[side+'PETG']=np.vstack(vv).astype('f');data[side+'PETG.f']=np.vstack(ff)
 print(side,sz,'max width/2',abs(data[side+'PETG'][:,1]).max(), 'span',np.linalg.norm(data[side+'PETG']-[85,82*sign,322],axis=1).max(),flush=True)
def test():
 data['16 Slöja']=np.load(geo/'Kragkant.npy')
 fixed=['Skal','Stjärt']+[n for n in data if n.startswith(('15 ','16 ')) and not n.endswith('.f')]
 targets={n:merge([n]) for n in fixed}
 squat=np.loadtxt(geo/'Bildrutor.csv',delimiter=';')
 tilt=np.loadtxt(geo/'Tvarfall.csv',delimiter=';',skiprows=1)
 motion=np.loadtxt(geo/'Vinglyft.csv',delimiter=';',skiprows=1)
 scan=[];rides=[];free=[];angles=np.arange(0,5.21,.2)
 for tag,s in [('V',1),('H',-1)]:
  for k in ['Lår','Stag','Skena','Hjul']:targets[k]=merge([tag+k])
  for key in ['PETG']:
   v=data[tag+key];hull=v[ConvexHull(v).vertices].astype(float)
   moving=merge([tag+key])
   for a in angles:
    R,p=wing(a,s)
    scan.append([tag,key,round(a,2),*[round(gap(targets[n],moving,tf(R,p)),4) for n in fixed]])
   print(tag,key,'fixed',np.min(np.array([q[3:] for q in scan[-len(angles):]]),0),flush=True)
   for label,rows in [('Huk',squat),('Tvär',tilt)]:
    for j,d in enumerate(rows):
     if label=='Huk':
      a=motion[j,4];b,th=d[4:6];c=0;z=50;center=pts(b)[4]
     else:
      a=0;b=d[6 if s==1 else 7];th=d[8];c=d[1];z=d[2];center=O
     R,p=wing(a,s)
     normal=Rotation.from_euler('y',-th,degrees=True).apply([0,-sin(radians(c)),cos(radians(c))])
     height=z+np.min((hull@R.T+p-center)@normal)
     ds=[]
     for k in ['Lår','Stag','Skena','Hjul']:
      L,t=leg(b,k);ds.append(gap(targets[k],moving,tf(L.T@R,L.T@(p-t))))
     rides.append([tag,key,label,j+1,*np.round([a,b,height,*ds],5)])
    print(tag,key,label,np.min(np.array([q[6:] for q in rides[-len(rows):]]),0),flush=True)
 save('Skal-PETG.csv','Sida;Vingdel;Vinkel;'+';'.join(fixed),scan)
 save('Ben-PETG.csv','Sida;Vingdel;Rörelse;Läge;Vinge grader;Höft grader;Mark;Lår;Stag;Skena;Hjul',rides)
if __name__=='__main__':test()
