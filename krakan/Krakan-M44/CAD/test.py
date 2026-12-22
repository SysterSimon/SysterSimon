from shape import *
exec(open(outpath:=(__import__('pathlib').Path(__file__).parent/'check.py')).read().split('rows=[]')[0])
orig=dict(data)
wings=[merge([n for n in data if 'Vinge '+t+' •' in n and not n.endswith('.f')]) for t in 'VH']
poses=np.loadtxt(out/'Data/Bildrutor.csv',delimiter=';')
for g in [.12,.2,.24,.28,.32]:
 for f in [12,16,20,24]:
  keys=[k for k in data if 'stjärt' in k.lower() and not k.endswith('.f') and 'Stjärtsko' not in k]
  for k in keys:data[k]=taper(orig[k],f,g)
  tail=merge(keys);v=np.vstack([data[k] for k in keys]);v=v[ConvexHull(v).vertices]
  floor=min((50+(v-point(d))@[-sin(radians(t)),0,cos(radians(t))]).min() for d,t in poses[:,4:6])
  print(g,f,[round(gap(tail,v,None),2) for v in wings],round(floor,2),flush=True)
