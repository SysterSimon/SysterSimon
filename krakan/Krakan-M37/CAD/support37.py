from pathlib import Path
import math,csv
out=Path(__file__).resolve().parents[1]/'Data'
def get(name):
 with (out/(name+'.csv')).open() as f:return list(csv.reader(f,delimiter=';'))[1:]
def save(name,head,rows):
 with (out/(name+'.csv')).open('w') as f:
  w=csv.writer(f,delimiter=';');w.writerow(head.split(';'))
  for r in rows:w.writerow([round(x,6) if isinstance(x,float) else x for x in r])
G=62/22
modes=[r for r in get('FEM') if r[0]=='0.76']
rows=[]
for r in get('Ledlast'):
 if r[0]!='Vila':continue
 M=float(r[8])*G
 assert abs(M-(float(r[7])*G-float(r[6])))<1e-6
 for q in modes:
  edge=q[1]=='Kant'
  a=2.7 if edge else 9.4
  force=M*1000/(17.8+a/2)
  rows.append([float(r[1]),q[1],M,force,force/(6*a),abs(float(r[7]))/.011,*[float(v)*M for v in q[7:11]]])
save('Stoppkraft','Lastandel;Anliggning;Moment Nm;Kraft N;Medeltryck MPa;Kuggtangent N;Förskjutning mm;Vinkelfel grader;Lokal p99 MPa;Lokal max MPa',rows)
save('Tolerans','Avvikelse mm;Radie mm;Höft grader;Servo grader;Skillnad två sidor grader',[[d,r,t,t*G,2*t] for d in [.05,.1,.15,.2] for r in [17.8,22.5,27.2] for t in [math.degrees(math.asin(d/r))]])
print(sum(float(r[4]) for r in get('Massor')))
for k in 'VH':
 s=[[float(a) for a in r[1:]] for r in get('Svep') if r[0]==k]
 assert len(s)==161 and s[0][1]==0 and min(a[1] for a in s[1:])>0
 print(k,list(map(min,zip(*s[1:]))))
