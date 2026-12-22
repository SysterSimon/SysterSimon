from loop import *
data={}
for side in 'VH':
 p=np.load('neutral.npz')[side+'-new'];v=[]
 for angle in np.linspace(30,65,36):
  off=brentq(lambda z:length(bend(p,angle,z))-304,0,85)
  h=bend(p,angle,off);v.append(np.vstack([h[::4],h[-1]]))
 data[side]=np.stack(v)*.001
np.savez('poses.npz',**data)
