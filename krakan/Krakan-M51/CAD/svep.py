"""Check the head against the fixed hard shell. Angles in degrees, neck frame as in M48."""
from krage import *
def verify():
 head=headparts()
 q=trimesh.load_mesh(D/'41B-Krage.stl')
 new,other=bodies(q)
 old=sect(contour(0.))
 for k in ('40-Rygglucka','42-Brost','43-Bak','Q-Hals'):
  print(k,gap(merge([k]),new))
 frames=[merge_objs([e,other]) for e in [old,new]]
 # validate heads in specific pitch and yaw combinations
 r=[];known=[]
 for h,a,y in product([160,165,170],np.arange(0.,17.51,1.25),[-20,-10,0,10,20]):
  sc=[gap(body,head[0],ht(h,a,y,0)[0]) for body in frames]
  for j in [0,5,10,15,20]:
   jaw=[gap(body,head[1],ht(h,a,y,j)[1]) for body in frames]
   r.append([h,a,y,j,*sc,*jaw,min(sc[0],jaw[0]),min(sc[1],jaw[1])])
 for h in range(160,171):
  for a in np.arange(0,17.51,.25):
   known.append([h,a,*[min(check(h,a,0,0,b,head)) for b in frames]])
 save('Svep.csv','Längd mm;Nick ned;Vridning;Antagen käköppning;Skalle 41;Skalle 41B;Underkäke 41;Underkäke 41B;Min 41;Min 41B',r)
 save('Stangd.csv','Längd mm;Nick;Min 41;Min 41B',known)
 for h in [160,165,170]:
  print('closed',h,min((x for x in known if x[0]==h),key=lambda x:x[-1]))
  print('min',min((x for x in r if x[0]==h),key=lambda x:x[-1]))
 print('cases',len(r),len(known))
 assert min(x[-1] for x in r)>8.
 err=[]
 for h in (160,165,170):
  for y in [-20.,0.,20.]:
   for x,z in product([6,12,18],[4,10,16]):
    for j in (10,15,20):
     err.append([h,y,j,x,z,check(h,17.5,y,j,frames[1],head,np.array([x,0.,z]))[1]])
 print('axis uncertainty',min(err,key=lambda x:x[-1]))
 save('Kakled.csv','Längd mm;Vridning;Antagen käköppning;Led X mm;Led Z mm;Underkäke 41B',err)
if __name__=='__main__':verify()
