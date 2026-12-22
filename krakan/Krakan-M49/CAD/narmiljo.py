from avstand import *
def checkroom():
 d=components()|straps()
 ne=dict(np.load(D/'Omgivning.npz'))
 a={n:mn.meshFromFacesVerts(ne[n+'.f'],v) for n,v in ne.items() if not n.endswith('.f')}
 z={k:obj(o) for k,o in d.items()}
 for x in lower:
  for y in [-12,12]:
   z['Verktyg-'+str(x)+'-'+str(y)]=obj(cyl(x,y,T-104.1,8,100))
 rows=[['Del','Mot','Avstånd ytor mm']]
 for k,v in a.items():
  g=sorted((gap(v,u),n) for n,u in z.items())
  print(k,[(round(d,3),j) for d,j in g if d<5][:8])
  rows.extend([[k,j,round(d,4)] for d,j in g if d<20])
 save('Omgivning',rows)
if __name__=='__main__':checkroom()
