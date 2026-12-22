from pulse import *
import motion as m
model=init(clusters())
def sample(sign,h,rr=.03,mod=model,n=6001):
 m.trajectory=custom(h)
 sol,fn=m.solve(mod,T=3,direction=sign,tol=1.e-7,rr=rr)
 t=np.linspace(0,3,n);a=fn(t)
 return sol,a
t=np.zeros(1)
def still(mod=model):
 p=trajectory(t,[0,0]);a=calc(mod,t,t-radians(15),t,p);N=a['dx']/a['px']*mod[0].sum()*g
 return N[0],calc(mod,t,t-radians(15),t,p,nshoe=N)
def graph(sign,h):
 s,a=sample(sign,h)
 dt=a['t'][1]
 print('power check',np.max(abs((np.gradient(a['energy'],dt)*sign-a['power'])[1:-1])))
 print('dynamic error',np.max(abs(a['error'])),np.min(a['gap']))
 print('maxima',[(n,round(np.max(abs(a[n])),6)) for n in ('drive','mu','servo','rpm','srpm','v','acc')])
 print('xmin',min(a['x']))
 assert min(a['gap'])>-1.e-7 and max(abs(a['error']))<1e-8
 assert np.max(abs((np.gradient(a['energy'],dt)*sign-a['power'])[1:-1]))<.002
 return a
if __name__=='__main__':
 force,low=still()
 print('rest',force,low['servo'])
 down,up=graph(-1,.34),graph(1,.36)
 dt=.0005
 keys=list(down.keys())
 def mat(v):return np.array([v[n] for n in keys]).T
 A=mat(down)[::-1];B=mat(up);H=mat(low)
 real=np.vstack([A,np.repeat(H,1999,axis=0),B])
 ts=np.arange(len(real))*dt
 real[:,0]=ts
 n=np.where((ts>3)&(ts<4),force,0.)
 vals=np.column_stack([real,n])
 with open(out/'Data'/'Resning.csv','w') as stream:
  wr=csv.writer(stream,delimiter=';');wr.writerow('Tid s;Axel X m;Fart m/s;Acceleration m/s2;Höft grader;Näbb ned grader;Tippacc rad/s2;Tipphastighet rad/s;Tyngdpunkt före axeln m;Tyngdpunktshöjd m;Drivmoment Nm per hjul;Höftmoment Nm per sida;Servo Nm per sida;Hjul relativt motorhus rpm;Servo rpm;Friktionsbehov;Normalkraft hjul N;Energi J;Effekt W;Momentrest Nm;Sko höjd m;Sko bakom hjul m;Sko kraft N'.split(';'));wr.writerows(vals[::5].round(9))
 frames=np.arange(169)/24
 pose=np.array([np.interp(frames,ts,v) for v in vals.T]).T
 np.savetxt(out/'Data/Bildrutor.csv',pose,delimiter=';',fmt='%.10f')
