from pathlib import Path
import math,os,re,csv
out=Path(__file__).resolve().parents[1]
s=Path(os.environ['S'])
rows=[['Del','Lager','Extruderad längd mm','Volym mm3','PETG 1,27 g/cm3 g','Sista lager mm','Volymandel mot solid']]
source=list(csv.reader(open(out/'Data/Utskrift.csv'),delimiter=';'))[1:]
for r in source:
 path=s/(r[0]+'.gcode');e=0;z=0;layer=-1;d={};n=0
 for line in path.read_text().splitlines():
  if line.startswith(';LAYER:'):layer=int(line[7:])
  if not line.startswith(('G0 ','G1 ','G92 ')):continue
  info={k:float(v) for k,v in re.findall(r'([XYZEF])(-?[0-9.]+)',line)}
  z=info.get('Z',z)
  if line.startswith('G1 ') and layer>=0 and 'E' in info and ('X' in info or 'Y' in info):
   de=info['E']-e
   if de>0:d[layer]=z;n+=de
  e=info.get('E',e)
 vol=n*math.pi*(1.75/2)**2
 rows.append([r[0],len(d),round(n,3),round(vol,2),round(vol*.00127,3),max(d.values()),round(vol/float(r[4]),4)])
 assert layer+1==len(d) and abs(max(d.values())-float(r[3]))<.12
print(rows)
with (out/'Data/Skivning.csv').open('w') as f:csv.writer(f,delimiter=';').writerows(rows)
