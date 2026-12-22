from study import *
def write(n=34,angle=10):
 d=run(n,angle,dt=.0005)
 with (out/'Data'/('Forsok'+str(n)+'.csv')).open('w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow('Tid s;Läge m;Lutning rad;Fart m/s;Vinkelhastighet rad/s;Accel m/s2;Vinkelaccel rad/s2;Ström A;Spänning V;Moment Nm;Varvtal rpm;Friktionsbehov;Normalkraft N;Stjärt m;Energi J;Arbete J;Begärt moment Nm;Skattad fart m/s'.split(';'));w.writerows(d[::2].round(9))
 frames=np.arange(97)/24
 x,a=[np.interp(frames,d[:,0],d[:,j]) for j in [1,2]]
 if n==34:
  np.savetxt(out/'Data/Bildrutor.csv',np.column_stack([frames,x,a*0,a*0,a*0+65,np.degrees(a+geometry(65)[4])]),delimiter=';',fmt='%.10f')
 print(n,stats(d),x.argmax(),np.degrees(a.min()),np.min(d[:,2])*180/pi)
for n in motors:write(n)
