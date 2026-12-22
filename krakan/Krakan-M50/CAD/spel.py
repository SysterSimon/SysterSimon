from ledning import *
def verify():
 d=items()
 old=c.importers.importStep(str(D/'60-Sadel.step')).val()
 rod=c.importers.importStep(str(D/'58-Ror.step')).val()
 for sa,deck in [(old,c.Shape.importBrep(str(D/'E-10-Platta.brep'))),(d['60B-Sadel'],d['E-10-Platta'])]:
  sl=sa.intersect(deck.translate((0,0,-.01))).Volume()/.01
  print('Approx seat',sl)
 assert abs(rod.distance(d['60B-Sadel'])-.1)<1e-4
 for k,j in combinations(d,2):
  assert d[k].intersect(d[j]).Volume()<1.e-5,(k,j)
 sv={k:obj(o) for k,o in d.items()};body=merge([v for k,v in sv.items() if k!='E-10-Platta'])
 cable,r=path(points)
 v=coil(cable)
 np.savetxt(D/'Hoft-M50.csv',cable,delimiter=';',header='X;Y;Z',comments='')
 print('bend',min(r),'length',np.linalg.norm(np.diff(cable,axis=0),axis=1).sum())
 print('Old vs new body',gap(body,coil(np.load(D/'HoftV.npy'))),'New vs new',gap(body,v))
 rows=[['Omgivning','Nya delar utan bärplatta mm','Kabelväg mm']]
 for k,p in env().items():
  z,g=gap(body,p),gap(v,p)
  rows.append([k,z,g])
  if min(z,g)<3:print(rows[-1])
  assert z>.08 and (g>.01 or k=='19 V-22-Kabel'),k
 for k,p in sv.items():rows.append([k,'',gap(v,p)])
 save('Spel',rows)
if __name__=='__main__':verify()
