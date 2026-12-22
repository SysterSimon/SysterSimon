from pathlib import Path
import numpy as np,zipfile,csv
out=Path(__file__).resolve().parents[1]
def data(n):return list(csv.reader(open(out/'Data'/(n+'.csv')),delimiter=';'))[1:]
assert all(int(a[1])==415 and float(a[5])<1e-6 for a in data('Aterimport'))
assert all(float(a[3] or 0)<1e-5 for a in data('Spel'))
for n in [34,47]:
 a=np.loadtxt(out/f'Data/Bana{n}.csv',delimiter=';',skiprows=1)
 assert a.shape==(2801,39) and np.isfinite(a).all() and abs(a[1400,22]-1.03)<.002
assert len(data('Lyft-fram'))==161 and min(float(v) for row in data('Lyft-fram') for v in row[1:])>3
assert len(data('Skivning'))==3
for fn in ['Nackfaste-M49.3mf','Nackfaste-M49.step','Mekanik-M49.step','Vilolage-M49.step','Lyft-M49.mp4','Krakan-M49.blend','Nackfaste-M49.blend','Las-mig.md']:
 assert (out/fn).stat().st_size>10000
for small in [True,False]:
 p=out.parent/('Krakan-M49-Nackfaste.zip' if small else 'Krakan-M49.zip')
 with zipfile.ZipFile(p,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for f in sorted(out.rglob('*')):
   rel=f.relative_to(out)
   if not f.is_file() or '__pycache__' in str(f) or f.suffix=='.blend1':continue
   if small and (rel.parts[0] in ('CAD','Data') or f.suffix=='.blend' or f.name.startswith(('Mekanik','Vilolage'))):continue
   z.write(f,'Krakan-M49/'+str(rel))
 with zipfile.ZipFile(p) as z:
  assert z.testzip() is None
  print(p.name,len(z.namelist()),p.stat().st_size)
