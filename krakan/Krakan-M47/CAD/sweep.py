from crossfall import *
cases=[(0,0,34)]+[(ac,.35,n) for ac in [-1.5,-1.,0,1.,1.5] for n in [34,47]]
rows=[solve(b,H,*p) for H in [167,170] for b in np.linspace(-10,10,81) for p in cases]
table('Lastfall',names,rows)
for b in (0,8,10):
 D=np.array([v for v in rows if abs(v[0])==b and v[1]==167])
 print('angle',b,'hip',D[:,5:7].min(),D[:,5:7].max(),'servo',D[:,[21,27]].max(),'mu',D[:,16].max(),'tail',D[:,15].min(),'motor',abs(D[:,[25,31]]).max(),'err',D[:,[26,32]].max(),flush=True)
def margin(H,b,case,upper):
 x=solve(b,H,*case)
 return 63-max(x[5:7]) if upper else min(x[5:7])-36
lines=[]
for b in (0,2,4,6,8,9,10):
 bounds=[]
 for side in (-1,1):
  for case in cases:
   low=brentq(margin,141+b,171,args=(side*b,case,False),xtol=.00005)
   hi=brentq(margin,160,192-1.42*b-(5 if case[0]<-1 else 0),args=(side*b,case,True),xtol=.00005)
   bounds.append([low,hi])
 a=np.array(bounds);d=a[::len(cases)]
 row=[b,d[:,0].max(),d[:,1].min(),a[:,0].max(),a[:,1].min(),max(0,a[:,1].min()-a[:,0].max())]
 print('span',np.round(row,3),flush=True);lines.append(row)
table('Hojd','Tvärfall ± grader;Stilla nedre mm;Stilla övre mm;Alla nedre mm;Alla övre mm;Gemensamt spann mm',lines)
