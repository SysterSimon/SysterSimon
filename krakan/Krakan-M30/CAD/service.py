from check import *
for u in ['40-Rygglucka','41-Krage','42-Brost','43-Bak']:M[u]=read(u)
cover=[n for n in M if n.startswith('40-') or names.get(n)=='L']
top=[n for n in names if names[n] in ('E3','E5','E6') or n.startswith(('E-Buck','E-BEC'))]
battery=[n for n in names if n.startswith(('E-Cell','E-Paket','E-Skydd','E-BMS'))]
points=[n for n in names if n.startswith('E-M3x60')]
def shift(i):return m.AffineXf3f.translation(m.Vector3f(0,0,i))
def test(label,mob,ignore,stop):
 fixed=[n for n in M if n not in mob+ignore]
 a=merged(fixed);b=merged(mob)
 vals=[[i,d(a,b,shift(i),60)] for i in range(stop+1)]
 write(label,'Lyft mm;Minsta spel mm',vals)
 print(label,min(vals,key=lambda q:q[1]),vals[-1],flush=True)
 for i in [0,next((i for i,z in vals if i>1 and z==0),5)]:
  print(i,sorted((d(M[n],b,shift(i)),n) for n in fixed)[:4],flush=True)
test('Lucka',cover,[],108)
test('Skruvar',points,cover,78)
test('Hylla',top,cover+points+[n for n in M if n.startswith('E-Stolpe')],108)
test('Batteri',battery,cover+points+top+[n for n in M if n.startswith(('E-Band','E-List'))],145)
