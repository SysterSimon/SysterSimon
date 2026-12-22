from nav import *
a=c.Assembly.load(str(src/'Krakan-M37.step'))
rows=[]
for side in 'VH':
 for tag,d,y in [('M3 ut',5.5,62.5),('Verktyg',6,62.5)]:
  tool=to_world(cyl(d,y,151),side)
  for k,o in a.objects.items():
   if o.obj is None:continue
   n=k.split('/')[-1]
   if n.endswith('18-Centrum'):continue
   p=o.obj.moved(o.loc)
   x,u,v,w,z,l=box(p)
   if x>X+10 or u<X-10 or l<Z-10 or z>Z+10 or (w<55 if side=='V' else v>-55):continue
   gap=tool.distance(p)
   if gap>10: continue
   vol=tool.intersect(p).Volume() if gap<1e-5 else 0
   rows.append([side,tag,n,gap,vol]);print(rows[-1],flush=True)
with open(out/'Data/Atkomst.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow(['Sida','Kontroll','Del','Avstånd mm','Överlapp mm3']);w.writerows(rows)
