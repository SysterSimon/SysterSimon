from sadel import *
d=load(out/'Stjartfaste-M50.step')
arr=list(csv.reader(open(D/'Bas-M49.csv'),delimiter=';'))
m0=sum(float(row[4]) for row in arr[1:])
arr=[row for row in arr if row[0] not in ('Stjärtstomme','E-10-Platta')]
print('initial',m0)
sliced={r[0]:float(r[4]) for r in list(csv.reader(open(D/'Skivning.csv'),delimiter=';'))[1:]}
for k,v in d.items():
 if k.startswith('Q-'):continue
 z=v.Volume()
 if k in sliced:m=sliced[k];text='PETG 1,27 från skivning'
 else:
  rho,name=(1.55,'Kolfiberrör') if k.startswith('58') else ((1.2,'TPU') if k.startswith('59') else (7.85,'Förenklat stål'))
  text=name+' '+str(rho)+' g/cm3';m=rho*z*.001
 I=c.Shape.matrixOfInertia(v)[1][1]*m/z
 print(k,m,v.Center().toTuple())
 arr.append([k,'Installation' if k.startswith('E-10') else 'Stjärtfäste',0,'K',m,*v.Center().toTuple(),I,text])
for j,m,u in [(1,.35,12),(2,.25,L-6)]:
 arr.append(['Lim '+str(j),'Stjärtfäste',0,'K',m,*(R+U*u).toTuple(),8,'Antagande'])
save('Massor',arr)
print('new',sum(float(row[4]) for row in arr[1:]))
