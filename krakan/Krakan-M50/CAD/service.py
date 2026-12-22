"""Access envelope in the local rear neighbourhood. Conservative diameter for M3 screw and driver."""
from ledning import *
m0=env();m0['Q-HoftV']=coil(path(points)[0])
rows=[['Skruv','X mm','Y mm','Granskad del','Spel mm','Demontering']]
for j,(x,y) in enumerate(posts,1):
 tool=obj(cyl(x,y,T+.01,8.,80))
 gl=[]
 for k,v in m0.items():
  g=gap(tool,v);gl.append((g,k))
  name='Batterimodul' if k.startswith(('E-Badd','E-List','E-Band','E-Cell')) else ('Lyft undan' if g<.1 else 'Fri')
  rows.append([j,x,y,k,g,name])
 print(j,sorted(gl)[:10])
save('Verktyg',rows)
