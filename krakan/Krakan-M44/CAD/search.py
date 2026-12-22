from shape import *
exec(open(outpath:=(__import__('pathlib').Path(__file__).parent/'check.py')).read().split('rows=[]')[0])
orig=dict(data)
wings=[merge([n for n in data if 'Vinge '+t+' •' in n and not n.endswith('.f')]) for t in 'VH']
for f in np.arange(6,27,2):
 for k in data:
  if 'stjärt' in k.lower() and not k.endswith('.f') and 'Stjärtsko' not in k:data[k]=taper(orig[k],f)
 tail=merge([k for k in data if 'stjärt' in k.lower() and not k.endswith('.f')])
 print(round(f,2),[round(gap(tail,v,None),2) for v in wings],flush=True)
