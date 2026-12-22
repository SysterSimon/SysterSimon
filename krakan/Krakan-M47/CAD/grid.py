from study import *
cases={'Bas':{},'Lägre grepp':{'grip':.3},'Mellangrepp':{'grip':.4},'24 ms':{'delay':24},'40 ms':{'delay':40},'52 ms':{'delay':52},'Lätt rotor':{'j':.5},'Tung rotor':{'j':2},'Högre spänning':{'V':11.1},'Mindre ström':{'lim':1.5},'Mellanläge':{'hip':45},'Lågt läge':{'hip':30},'Kombination':{'j':2,'delay':24,'lim':1.5,'grip':.4}}
def main():
 with open(out/'Data/Svep.csv','w') as f,open(out/'Data/Intervall.csv','w') as p:
  w=csv.writer(f,delimiter=';');s=csv.writer(p,delimiter=';')
  w.writerow('Fall;Växel;Start grader;Orsak;Åter s;Utslag m;Maxfart m/s;Ström A;Spänning V;Moment Nm;Varvtal rpm;Friktionsbehov;Min stjärt m;Max vinkel grader;Energifel J;Sista 250ms m;Sista 250ms grader'.split(';'))
  s.writerow('Fall;Växel;Riktning;Gräns grad;Orsak nästa;Gräns 150mm grad;Orsak nästa;10 grader;Maxutslag 10 grader mm'.split(';'))
  for label,opt in cases.items():
   for n in motors:
    for side in [1,-1]:
     limits=['','','',''];kw=opt.copy();grip=kw.pop('grip',.5)
     for b in range(1,51):
      angle=side*b/2
      d=run(n,angle,**kw);q=stats(d,grip)
      w.writerow([label,n,angle,q[0],*np.round(q[1:],8)])
      if q[0]!='OK' and not limits[1]:limits[:2]=[(b-1)/2,q[0]]
      if (q[0]!='OK' or q[2]>.15) and not limits[3]:limits[2:]=[(b-1)/2,q[0] if q[0]!='OK' else '150 mm']
      if b==20:ten=[q[0],round(q[2]*1e3,1)]
     s.writerow([label,n,side,*limits,*ten])
 with open(out/'Data/Tidssteg.csv','w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(['Växel','Start grader','dt ms','Åter s','Utslag mm','Friktionsbehov','Energifel J'])
  for n in motors:
   for b in [10,-10]:
    for dt in [.001,.0005,.00025,.000125]:
     q=stats(run(n,b,dt=dt));w.writerow([n,b,1000*dt,q[1],q[2]*1000,q[8],q[11]])
if __name__=='__main__':main()
