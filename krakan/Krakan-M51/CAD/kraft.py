"""Equivalent pin joint forces. Ideal leverage only, conservative single rod load."""
from stag import *
def calc():
 a=np.linspace(0,17.5,351)
 curve=np.array([joints(165,q)[3:] for q in a])
 print('angle length leverage',curve[0],curve[-1])
 for n in [34,47]:
  t,c,b,f,v,g,M=np.loadtxt(D/('Last%d.csv'%n),delimiter=';',skiprows=1).T
  beta,L,u,l=[np.interp(b,a,col) for col in curve.T]
  F=abs(M)*1000/u
  tau=F*l/1000
  # Ideal pinned solid round steel link with E = 200 GPa
  P=math.pi**2*200000*(math.pi/64)/L**2
  print(n,'max rod',max(F),'full tau',max(tau),'pin critical 1mm',min(P),'beta rate',max(abs(np.gradient(beta,t))))
  save(f'Horn{n}.csv','Tid s;Nick;Vinkel horn;Moment vid nackled Nm;Last en länk N;Per länk jämn last N;Moment ett horn Nm;Idealt per horn jämn last Nm;Euler 1 mm N',zip(t,b,beta,M,F,F/2,tau,tau/2,P))
if __name__=='__main__':calc()
