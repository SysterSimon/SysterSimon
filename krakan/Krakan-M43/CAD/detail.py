from clear import *
w,p=spread(route(1,40),1)
for i,(a,r) in enumerate(w):m.saveMesh(tub(a,r),'viz/77-Ledare'+str(i)+'.stl')
m.saveMesh(tub(p[:20],2.85),'viz/78-Knippe.stl')
