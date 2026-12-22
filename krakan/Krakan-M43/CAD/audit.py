from paths import *
def write(n,h,rows):
 with open(out/'Data'/(n+'.csv'),'w') as stream:
  w=csv.writer(stream,delimiter=';');w.writerow(h.split(';'));w.writerows(rows)
d=np.array([inspect(s,a) for s in [1,-1] for a in range(25,66)])
write('Vagar','Sida +1 V -1 H;Höft grader;Ledargap mm;Min radie ledare mm;Min radie stam mm;Stam mm;Bana 1 mm;Bana 2 mm;Bana 3 mm;Bana 4 mm;Bana 5 mm;Bana 6 mm',d.round(5))
x=list(csv.reader(open(out/'Data/Spel.csv'),delimiter=';'))[1:];assert len(x)==82
for s,tag in [(1,'V'),(-1,'H')]:
 a=d[d[:,0]==s];print(tag,np.round(a.min(0),3),np.round(a.max(0),3),np.round(np.ptp(a[:,6:],axis=0),2))
 print('min',min((float(row[2]),row[3],row[1]) for row in x if row[0]==tag))
if __name__=="__main__":
 print(min((float(q[-1]),q[1],q[2]) for q in list(csv.reader(open(out/'Data/Referens.csv'),delimiter=';'))[1:] if q[2][:2] not in ('73','74')))
