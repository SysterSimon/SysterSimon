from pathlib import Path
import cadquery as c,csv
out=Path(__file__).resolve().parents[1]
a=c.Assembly.load(str(out/'Krakan.step'))
s={k:o.obj.moved(o.loc) for k,o in a.objects.items() if o.obj is not None}
w=csv.writer(open(out/'Data'/'Kontakt.csv','w'),delimiter=';');w.writerow(['A','B','Överlapp mm3'])
for n,p,d in list(csv.reader(open(out/'Data'/'Spel.csv'),delimiter=';'))[1:]:
 if float(d)>.001:continue
 vol=s[n].intersect(s[p]).Volume();w.writerow([n,p,round(vol,6)])
 if vol>1e-4:print(n,p,vol,flush=True)
print('done')
