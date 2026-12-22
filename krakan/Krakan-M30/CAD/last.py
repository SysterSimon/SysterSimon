from k17 import *
from pathlib import Path
import math,csv
out=Path(__file__).resolve().parents[1]
G=62/22
def pos(a):return move(degrees(a))[-1]*.001
def run(tau=1.2,ratio=.6,mass=2.4,acc=1.5,eff=.80):
 rows=[]
 for t in np.linspace(0,1,1001):
  a=radians(30+35*t**3*(10-15*t+6*t*t));h=.0001
  rate=radians(35)*30*t*t*(1-t)**2/tau
  angacc=radians(35)*60*t*(1-t)*(1-2*t)/tau**2
  j=(pos(a+h)-pos(a-h))/(2*h)
  jj=(pos(a+h)-2*pos(a)+pos(a-h))/h**2
  ax,az=-(jj*rate**2+j*angacc)
  # Wheel contact X can translate freely. Prescribed acceleration of body in X.
  mz=ratio*mass*(9.81+az)
  mx=ratio*mass*acc
  hip=mz*abs(j[1])+mx*abs(j[0])
  s=hip/G/eff
  omega=G*rate
  tang=s/.011
  normal=tang/cos(radians(20))
  # simple bound for two screw lines symmetric in X, ignoring out-of-plane pry
  reaction=normal/2+(s+normal*.013)/.031
  rows.append([tau,ratio,t*tau,degrees(a),(-pos(a)[1]+.05)*1000,az,mz,hip,s,omega*30/pi,s*omega,tang,normal,reaction])
 return np.array(rows)
if __name__=='__main__':
 with (out/'Lastfall.csv').open('w') as stream:
  wr=csv.writer(stream,delimiter=';');wr.writerow(['Tid för höjning s','Lastandel','Tid s','Höft grader','Höjd mm','Vertikal acceleration m/s2','Vertikalkraft N','Höft Nm','Servo Nm','Servo rpm','Servo W','Tangent N','Kuggnormal N','Skruvkraft i plan N'])
  for r in (.5,.6,.75):
   for t in (.8,1.2,1.6):
    v=run(t,r);print(t,r,v.max(0)[5:].round(4),'at peak torque rpm',v[np.argmax(v[:,8]),9].round(2))
    wr.writerows(v.round(6))
 v=run();print('steady rise point',v[v.shape[0]//2].round(4))
 print('static worst',run(acc=0,tau=1e6).max(0).round(5))
 print('nominal involute contact ratio',sum(sqrt((r+1)**2-(r*cos(radians(20)))**2)-r*sin(radians(20)) for r in (11,31))/(pi*cos(radians(20))))
