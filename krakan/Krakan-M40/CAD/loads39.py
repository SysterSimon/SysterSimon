from system17 import *
from scipy.integrate import quad
def tab(n,head,rows):
 with open(out/'Data'/(n+'.csv'),'w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'));w.writerows(rows)
def jaco(a):
 A,P,B,C,W=move(a)
 v=C-B;u=(C-P)/114.25;t=np.array([-v[1],v[0]])
 # u dot (dB+t*dtheta) = dL, W=B-5v
 s=-5*t[1]/(u@t)
 return np.linalg.norm(np.array([0,1])-s*u),abs(s)
r=[]
for a in np.linspace(25,65,161):
 b,l=jaco(a)
 for tag,x,y,z in [('M38',.25,.50,.18),('M39',.10,.13,.10)]:
  r.append([tag,a,b,l,b*x,l*y,l*z,b*x+l*(y+z)])
for tag in ['M38','M39']:
 arr=[i for i in r if i[0]==tag];print(min(arr,key=lambda i:i[-1]),max(arr,key=lambda i:i[-1]))
tab('Glapp','Fall;Höft grader;Faktor B;Faktor stag;Has mm;Stagtapp mm;Excenter mm;Summa mm',r)
def width(x):
 if x<2.541846148:h=sqrt(25-x*x)
 elif x<89.25:h=4.305696014+(x-2.541846148)*(.194303986/(89.25-2.541846148))
 elif x<107.052511496:h=4.5+(x-89.25)*(4.976611168/(107.052511496-89.25))
 else:h=sqrt(11.9**2-(114.25-x)**2)
 return 2*(h-sqrt(max(0,2.04**2-x*x,8.2**2-(114.25-x)**2)))
J=quad(lambda x:1/(4*width(x)),0,114.25,points=[2.04,2.541846148,89.25,106.05,107.052511496])[0]/2300
print('compliance',J)
v=np.loadtxt(out/'Data/Ledlast.csv',skiprows=1,usecols=(1,3,5,10,18,19),delimiter=';')
rows=[]
for share in [.5,.6,.75]:
 a,B,S,T,C=v[v[:,0]==share,1:].T
 dx=np.array([jaco(i)[1] for i in a])*T*J
 d=[share,T.min(),T.max(),C.max(),B.max(),S.max(),C.max()/16,C.max()/(4*(10-4.08)),B.max()/(6*6.95),C.max()*5.6*32/(pi*4**3),B.max()*8*32/(pi*6**3),T.max()*J,dx.max()]
 rows.append(d);print(np.round(d,4))
tab('Tapplast','Lastandel;Min drag N;Max drag N;Tapp C N;Tapp B N;Servomoment Nm;Håltryck C MPa;Netto C MPa;Bussning B MPa;Böjning C MPa;Böjning B MPa;Stagets töjning mm;Hjulhöjd från töjning mm',rows)
