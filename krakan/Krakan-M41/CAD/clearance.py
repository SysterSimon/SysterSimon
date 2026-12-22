from study import *
from scipy.optimize import brentq
def gap(h,a):
 M,L,B,J,base,x,z=geometry(h)
 return 1000*(r-.007+z*cos(base+radians(a))-x*sin(base+radians(a)))
with open(out/'Data/Stjart.csv','w') as f:
 w=csv.writer(f,delimiter=';');w.writerow('Höft grader;Sänkning höftcentrum mm;Markfrigång stöd mm;Kontakt bakåt grader;34 bakåt 10 grader;Min frigång 34 mm;47 bakåt 10 grader;Min frigång 47 mm'.split(';'))
 def height(h):
  x,z=q(radians(h))[0]-q(radians(h))[4];b=geometry(h)[4];return z*cos(b)-x*sin(b)+50
 for h in range(25,66):
  row=[h,height(65)-height(h),gap(h,0),brentq(lambda a:gap(h,-a),0,45)]
  for n in motors:
   d=run(n,-10,hip=h,dt=.0005);s=stats(d);row.extend([s[0],1000*d[:,13].min()])
  w.writerow([round(i,3) if type(i)!=str else i for i in row])
  if h%5==0 or h in [31,32,33,34]:print(row)
