from system17 import *
from pathlib import Path
src=out.parent/'Krakan-M31'
def read(p):return list(csv.reader(open(p),delimiter=';'))
def save(n,h,r):
 with (out/'Data'/(n+'.csv')).open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(h.split(';'));w.writerows(r)
d=read(src/'Data'/'Massor.csv')
old=sum(float(r[4]) for r in d[1:])
lookup={r[0]:r for r in d[1:]}
for r in d[1:]:
 if r[0][:2] in ('L_','R_') and r[0][2:4] in ['13','14','16','18']:
  r[5]=float(r[5])-34.236598+F[4,0];r[7]=float(r[7])-31.74651+F[4,1]
nrep=0
for name,m,x,y,z,I,rho in read(out/'Data'/'Delmassor.csv')[1:]:
 h=1 if name[0]=='V' else -1
 num=name[2:4];label=('L_' if h==1 else 'R_')+name[2:] if num in ('05','08') else name
 group='H' if num in ('03','04','55','57') else 'S'
 a,u,w=turn(group,radians(40),h);x,z=u+rot(-a)@([float(x),float(z)]-w)
 entry=[label,'Hjulmodul',h,group,float(m),x,float(y),z,float(I),'M32' if num!='08' else 'M32 schablon 22 g']
 if label in lookup:
  lookup[label][:]=entry;nrep+=1
 else:
  assert num in ('55','56','57')
  d.append(entry)
 if num=='08':
  # bearing equivalent 45% rotating mass, 55% rotating inertia
  outer=entry[:];outer[0]+='-rot';outer[3]='H'
  for j,frac in [(4,.45),(8,.55)]:
   outer[j]*=frac;lookup[label][j]*=1-frac
  d.append(outer)
assert nrep==12
save('Massor',';'.join(d[0]),d[1:])
mass=sum(float(r[4]) for r in d[1:])
print('massa g',old,mass,mass-old)
# sensitivity to total measured ring pair widths. Units mm, select individually in steps of .02
rows=[]
for seat in [14.17,14.20,14.23]:
 for pair in np.arange(13.76,14.021,.01):
  need=seat-pair-.05
  opt=round(need/.02)*.02
  clearance=seat-pair-opt
  rows.append([seat,round(pair,3),round(opt,3),round(clearance,3)])
save('Shimval','Säte;Uppmätt ringpar;Bricka;Restspel',rows)
print('shim',np.min(rows,axis=0),np.max(rows,axis=0))
# One-wheel axial and radial load from floor, local coordinates R along floor normal, A along axle.
# separation of races 7 mm. For static cross slope gravity acts along body Z. Also screen worst sign combination.
r=[]
for share in [.5,.6,.75]:
 for acc in [0,1.5]:
  for dy in [-5.01,0,5.01]:
   for fy in [-1,0,1]:
    W=mass*.001*9.81*share
    A=fy*W*tan(radians(8))
    R=mass*.001*share*(acc+9.81*.03)
    u=90+dy-83.5
    R1=(W*u+50*A)/7;R0=W-R1
    r.append([share,acc,dy,W,A,R,hypot(R0,R*(7-u)/7),hypot(R1,R*u/7),R0,R1])
save('Lagerkrafter','Andel;Ax m/s2;Y avvikelse mm;Fz N;Fy N;Fx N;Inre radial N;Yttre radial N;Inre Z N;Yttre Z N',np.round(r,5))
print('peak',np.max(np.abs(r),axis=0))
print('pair max allowable',22+(2400-mass)/4)
