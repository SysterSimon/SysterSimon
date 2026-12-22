from avstand import *
def xf(z):return m.AffineXf3f.translation(m.Vector3f(0,0,z))
d=components();rails=m.Mesh()
for k,v in d.items():
 if k.startswith(('N49-01','N49-02','N49-06','N49-05')):rails.addMesh(obj(v))
orig=load(out.parent/'Krakan-M48'/'Data/Bas.step')
groups={k:obj(o) for k,o in orig.items() if k.startswith(('W-','R-Del-0'))}
ne=dict(np.load(D/'Omgivning.npz'))
for k in ['Q-Hals','Q-HoftH','Q-VingeH','Q-VingeV','42-Brost']:
 groups[k]=mn.meshFromFacesVerts(ne[k+'.f'],ne[k])
names=list(groups)
data=[]
for z in np.arange(0,80.01,.5):
 data.append([z,*[round(sqrt(m.findDistance(q,rails,xf(z)).distSq),5) for q in groups.values()]])
save('Lyft',[['Höjd över sitt läge mm']+names]+data)
r=np.array(data);f=r[:,1:].min(1)
print('Critical',[(row[0],round(min(row[1:]),2),names[np.argmin(row[1:])]) for row in r[::10]])
for k,col in zip(names,r[:,1:].T):
 if min(col)<6:print(k,min(col),r[col.argmin(),0])
