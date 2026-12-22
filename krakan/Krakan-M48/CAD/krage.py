from spel import *
shell=[n for n in data if n.startswith(('40-','41-','42-','43-')) and not n.endswith('.f')]
body=merge(shell)
envelope=pack(160,66,56)
print('extra',gap(body,envelope,tf(np.eye(3),10*u)))
rows=[]
for h in range(160,171):
 M=tf(ry(17.5),O+h*u-ry(17.5)@p)
 q=m.findDistance(body,merge(['16 Undernäbb']),M)
 def pt(v):return np.array([v.x,v.y,v.z])
 v=pt(q.a.proj.point);w=pt(q.b.proj.point)
 if abs(np.linalg.norm(v-w)-math.sqrt(q.distSq))>.0005:w=ry(17.5)@(w-p)+O+h*u
 assert abs(np.linalg.norm(v-w)-math.sqrt(q.distSq))<.0005
 print(h,math.sqrt(q.distSq),v,w)
 rows.append([h,round(math.sqrt(q.distSq),5),*v,*w])
save('Kragkant.csv','Längd mm;Spel till undernäbb 17,5 grader mm;Kragkant X;Y;Z;Underkäke X;Y;Z',rows)
