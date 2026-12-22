from check import *
for u in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:M[u]=read(u)
extra=[n for n in M if not n.startswith('E-')]
group=merged(extra);rows=[]
for n,k,g,r,*_ in list(csv.reader(open(out/'Delar.csv'),delimiter=';'))[1:]:
 if r=='1':
  v=read(n);gap=d(group,v)
  z=min((d(M[p],v),p) for p in extra) if gap<15 else (15,'-')
  rows.append([n,*z])
  if gap<.6:print(n,z,flush=True)
write('Fritt','M25 zon;Ytavstånd mot övrig mekanik mm;Närmaste',rows)
shells=['40-Rygglucka','41-Krage','42-Brost','43-Bak']
for n in shells:
 print(n,sorted((d(M[n],v),p) for p,v in M.items() if p!=n)[:8],flush=True)
