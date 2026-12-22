from plant import *
import ctypes as ct,os
lib=ct.CDLL(os.path.abspath('sim.so'))
arr=np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
lib.experiment.argtypes=[arr,arr,ct.c_int];lib.experiment.restype=ct.c_int
motors={34:(150*.00706155,300),47:(210*.00706155,220)}
def run(n,angle,hip=65,j=1,V=9.6,lim=2.1,rr=.03,dt=.001,duration=4,omega=0,delay=12,sample=4,span=16,quant=1,bias=0,feed=0,offset=0,eff=1,poles=(-2.,-3.,-9.,-12.),tune=None):
 k=gains(hip,n,poles) if tune is None else tune
 params=np.array([*model(hip,n,j),*k,n,*motors[n],V,lim,rr,dt,radians(angle),radians(omega),sample/1000,delay/1000,span/1000,quant,radians(bias),feed,offset,eff])
 data=np.empty((round(duration/dt)+1,18))
 return data[:lib.experiment(params,data,len(data))]
def stats(d,grip=.5,duration=4):
 t,x,a,v,w,acc,alpha,i,V,tau,rpm,mu,N,tail,E,W,target,vv=d.T
 passed=((np.abs(np.degrees(a))<=1)&(np.abs(v)<=.05)&(np.abs(x)<=.02)&(np.abs(np.degrees(w))<=4))
 last=np.flatnonzero(~passed);t0=min(duration,t[last[-1]]+(t[1] if len(t)>1 else 0)) if len(last) else 0
 why='OK'
 if t[-1]<duration-.0001:why='Stjärt' if tail[-1]<0 else ('Normalkraft' if N[-1]<=0 else 'Ström' if abs(a[-1])<=.52 else 'Fall')
 elif t0>duration-.5:why='Ej åter'
 if mu.max()>grip:why='Grepp'
 if t[-1]<duration-.0001:return [why,t0,*([np.nan]*12)]
 return [why,t0,np.max(abs(x)),np.max(abs(v)),np.max(abs(i)),np.max(abs(V)),np.max(abs(tau)),np.max(abs(rpm)),np.max(mu),np.min(tail),np.max(abs(np.degrees(a))),np.max(abs(E-E[0]-W)),np.max(abs(x[t>=duration-.25])),np.max(abs(np.degrees(a[t>=duration-.25])))]
if __name__=='__main__':
 for n in motors:
  for a in [1,3,5,6,7,8,9,10]:
   d=run(n,a);s=stats(d);print(n,a,s[0],np.round(s[1:],5),np.round(d[-1,:5],4))
