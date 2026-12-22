from rib import *
g=.00980665
old=list(csv.reader((root/'Data/Grundmassor.csv').open(),delimiter=';'))[1:]
base=sum(float(a[4]) for a in old if a[1]!='Tygvinge')
parts=list(csv.reader((root/'Data/Delar.csv').open(),delimiter=';'))[1:]
def mass(side):
 sgn=1 if side=='V' else -1
 w=[];h=[]
 for a in old:
  name=a[0]
  if a[1]=='Tygvinge' and name.startswith(side+' ') and 'kolfiber' not in name:
   w.append([name,float(a[4]),np.array(a[5:8],float)*[1,sgn,1]])
  if name.startswith((side+'-02-',side+'-03-',side+'-04-','W-'+side+'-Stagpinne')) and a[1] in ['Stöd och led','Vingdrift']:
   h.append([name,float(a[4]),np.array(a[5:8],float)*[1,sgn,1]])
 w.append([side+' Öglor och lim',.50,np.array([-25.,100.,265.])])
 for n,vol,*cg in parts[:2]:w.append([n,float(vol)*(.0027 if '64' in n else .00127),np.array(cg,float)])
 return w,h
def beam(w,d=3.,di=2.4,E=69000,pr=.33):
 q=curve()[2:]
 ds=np.linalg.norm(np.diff(q,axis=0),axis=1)
 u=unit(np.diff(q,axis=0));c=(q[1:]+q[:-1])/2
 G=E/(2*(1+pr));I=np.pi*(d**4-di**4)/64
 loads=np.zeros_like(u)
 for name,m,r in w:
  if '63-' in name:continue
  if '64-' in name:
   f=np.array([0,0,-g*np.pi/4*(d**2-di**2)*.0027])*ds[:,None]
   def rev(a):return a[::-1].cumsum(axis=0)[::-1]
   loads+=rev(np.cross(c,f))-np.cross(c,rev(f))
  else:
   idx=np.argmin(np.linalg.norm(q-r,axis=1))
   loads[:idx]+=np.cross(r-c[:idx],[0,0,-g*m])
 tors=np.sum(u*loads,axis=1)[:,None]*u
 bend=loads-tors
 phi=(tors/(G*2*I)+bend/(E*I))*ds[:,None]
 disp=np.sum(np.cross(phi,q[-1]-c),axis=0)
 vm=np.sqrt((np.linalg.norm(bend,axis=1)*d/2/I)**2+3*(np.linalg.norm(tors,axis=1)*d/4/I)**2)
 return [*disp,max(vm)]
def fields(w):
 m=sum(c for _,c,r in w);return m,sum(r*c for _,c,r in w)/m
