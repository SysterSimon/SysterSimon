from krage import *
rows=list(csv.reader(open(D/'Bas-M50.csv'),delimiter=';'))
t=trimesh.load_mesh(D/'41B-Krage.stl')
for i,row in enumerate(rows):
 if row[0]=='41-Krage':
  rows[i]=['41B-Krage',*row[1:4],t.volume*.00127,*t.center_mass,t.moment_inertia[1,1]*.00127,'Solid × 1.27']
print('Total g',sum(float(r[4]) for r in rows[1:]))
save('Massor.csv',';'.join(rows[0]),rows[1:])
