from system17 import *
src=out.parent/'Krakan-M35'/'Data'
rows=list(csv.reader((src/'Grundmassor.csv').open(),delimiter=';'))
parts=list(csv.reader((src/'Delar.csv').open(),delimiter=';'))[1:3]
rows=[a for a in rows if '1,5 mm kolfiber' not in a[0]]
for tag,s in [('V',1),('H',-1)]:
 for n,v,x,y,z in parts:
  m=float(v)*(.0027 if '64' in n else .00127)
  rows.append([tag+'-'+n,'Tygvinge',0,'K',m,x,float(y)*s,z,(6300 if '64' in n else 38)*m,'M35'])
 rows.append([tag+' Öglor och lim','Tygvinge',0,'K',.5,-25,100*s,265,2800,'M35'])
with (out/'Data/Massor.csv').open('w') as f:csv.writer(f,delimiter=';').writerows(rows)
grp=clusters()
print('mass',sum(v[0] for v in grp.values()),'q',F,'25',q(radians(25)))
for a in [25,28,30,35,40,45,50,55,60,65]:print(a,np.round(static(grp,radians(a),radians(a)),3))
print(grp.keys())
