from map34 import *
holes=np.array([[x,y] for y in [-3.6,3.6] for x in [5,11]])
pad=np.array([patch(pt) for pt in holes])
# least squares rigid transform from local plate plane to unfolded panel
cc=holes.mean(axis=0);m=pad[:,3:].mean(axis=0)
U,D,V=np.linalg.svd((holes-cc).T@(pad[:,3:]-m))
T=U@V
def toflat(p):return (np.array(p)-cc)@T+m
if __name__=='__main__':
 print(pad,toflat(holes),np.linalg.norm(pad[:,3:]-toflat(holes),axis=1))
 print('pivot',toflat([0,0]),'angle',degrees(atan2(T[0,1],T[0,0])))
 print('projected',q.shape)
