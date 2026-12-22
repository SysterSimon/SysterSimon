from shaft31 import *
a=c.Assembly.load(str(out/'Krakan-M31.step'))
allparts={id.split('/')[-1]:v.obj.moved(v.loc) for id,v in a.objects.items() if v.obj is not None}
box_cache={}
def close(q,f,gap=.3):
 if f not in box_cache:box_cache[f]=f.BoundingBox()
 l,r=q.BoundingBox(),box_cache[f]
 return all(min(getattr(l,z+'max'),getattr(r,z+'max'))-max(getattr(l,z+'min'),getattr(r,z+'min'))>=-gap for z in 'xyz')
rows=[]
for side,sign in [('V',1),('H',-1)]:
 for j,y,s,length in [(0,36.45,-1,68),(1,74.5,1,80)]:
  for purpose,r,w in [('Nyckel',1.25,length),('Uttag',5.50,9)]:
   cyl=roll(*sorted([sign*y,sign*(y+s*w)]),r).val()
   for n,q in allparts.items():
    if n=='K-'+side+'-15-Axelskruv'+str(j) or not close(cyl,q,2):continue
    vol=cyl.intersect(q).Volume()
    rows.append([side,j,purpose,n,round(vol,5),round(cyl.distance(q),4)])
    if vol>.0001:print(rows[-1],flush=True)
write('Atkomst','Sida;0 inre 1 yttre;Prov;Del;Överlapp mm3;Avstånd mm',rows)
subset={k:v for k,v in allparts.items() if k.startswith(('K-V-','V-25','V-27','V-28','E-V-03'))}
grp={k for k in subset if k[4:6] in ('07','08','09','14','15') and k.startswith('K-V-')}
rows=[]
for dy in [-.05,.10]:
 for n in sorted(grp):
  q=subset[n].translate((0,dy,0))
  for k,o in subset.items():
   if k in grp or not close(q,o,.2):continue
   v=q.intersect(o).Volume()
   rows.append([dy,n,k,round(v,5),round(q.distance(o),5)])
   if v>.0001:print(rows[-1],flush=True)
write('Andlagen','Flytt mm;Del;Motpart;Överlapp mm3;Avstånd mm',rows)
print('antal',len(rows))
