from system17 import *
import trimesh as tr
old=list(csv.reader(open(out/'CAD'/'base'/'Massor19.csv'),delimiter=';'))
rows=[old[0]]
for r in old[1:]:
 n,g=r[:2]
 if g=='Ben' or (n.startswith('19 ') and n[5:7] in ('06','18')):continue
 if g in ('Fäste','Överskal','El') or n in ('10-Platta','V-06-Bak','H-06-Bak','Vingdrift V','Vingdrift H') or '03-Faste' in n:continue
 if g in ('Underben','Hjul') and n[2:4] in ['02','03','04','06','11','15','20','21','22']: continue
 rows.append(r)
def add(n,g,d=1.27,m=None,group='K',side=0):
 v=tr.load('geo/'+n+'.stl')
 x,y,z=v.center_mass
 if group!='K':
  a,u,w=turn(group,radians(40),side)
  x,z=u+rot(-a)@([x,z]-w)
 info='Schablon' if m else 'Solid × '+str(d)
 if m is None:m=v.volume*d*.001
 rows.append([n,g,side,group,m,x,y,z,v.moment_inertia[1,1]*m/v.volume,info])
for n,g,col,_ in list(csv.reader(open(out/'Data'/'Register.csv'),delimiter=';'))[1:]:
 if n.startswith(('V-','H-')) and n[2:4] in ['25','27','28']:
  add(n,'Led',1.2 if n[2:4]=='25' else 7.85,group='G' if n[2:4]=='25' else 'S',side=1 if n[0]=='V' else -1)
 if n.startswith('K-') and n[4:6] in ('06','18','52','53'):
  add(n,'Excenter',7.85 if n[4:6]=='18' else 2.7,group='P',side=1 if n[2]=='V' else -1)
 if n.startswith('E-'):
  if n.startswith(('E-Cell','E-Skydd','E-BMS')):continue
  if n=='E-Paket':add(n,'3S',m=180);continue
  a={'E-ESP-32-S3':10,'E-PCA-9685':10,'E-BEC-6V':24,'E-Buck-FR4':5,'E-Sakring':9,'E-Brytare':8}
  add(n,'Installation',7.85 if col=='silver' and not n.startswith(('E-Buck','E-ESP','E-PCA-Kond')) else 1.85 if col in ('blue','green') else 1.27,m=a.get(n))
 if n.startswith('W-'):add(n,'Vingdrift',7.85 if col in ('silver','brass') else 1.27,m=9 if 'SG90' in n else None)
 if n.startswith(('R-Del-02','R-Del-03','R-Lock','R-Magnet')):add(n,'Luckstöd',7.5 if 'Magnet' in n else 1.27)
 if n.startswith(('V-','H-')) and n[2:4] in ['02','03','04','06','11','15','20','22']:
  add(n,'Hjulmodul',{'03':1.27,'02':2.7,'04':2.7,'11':7.85,'15':1.27,'20':2.7,'22':7.85}.get(n[2:4]),104 if n[2:4]=='06' else None,'H' if n[2:4] in ('03','04','20','22') else 'S',1 if n[0]=='V' else -1)
for n in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:add(n,'Skal')
with open(out/'Data'/'Massor.csv','w') as f:csv.writer(f,delimiter=';').writerows(rows)
print('g',sum(float(r[4]) for r in rows[1:]))
