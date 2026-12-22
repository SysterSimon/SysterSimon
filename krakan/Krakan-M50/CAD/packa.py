from pathlib import Path
import zipfile
base=Path(__file__).resolve().parents[1]
for full,name in [(False,'Krakan-M50-Stjart.zip'),(True,'Krakan-M50.zip')]:
 path=base.parent/name
 with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for p in sorted(base.rglob('*')):
   if p.is_dir() or p.suffix in ('.pyc','.blend1') or p.name.endswith('-ny.mp4'):continue
   rel=p.relative_to(base)
   if not full and (rel.parts[0] in ('Data','CAD') or p.name.startswith(('Mekanik-','Vilolage-','Krakan-'))):continue
   z.write(p,base.name+'/'+str(rel),compress_type=zipfile.ZIP_STORED if p.suffix in ('.blend','.mp4') else zipfile.ZIP_DEFLATED)
 with zipfile.ZipFile(path) as z:
  assert not z.testzip()
  print(name,len(z.namelist()),path.stat().st_size/1e6)
