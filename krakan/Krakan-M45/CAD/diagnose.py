from survey import *
old=srf.copy()
for side in 'VH':
 srf.update(old)
 ls=list(feathers(side))
 srf.update(dict(np.load(out/'Data/Valv.npz')))
 for a,b in zip(ls,feathers(side)):
  zm=np.linalg.norm(a[1]-b[1],axis=2)
  dv=b[3][-1]-a[3][-1];dw=b[7].max()-a[7].max()
  if zm.max()>8 or abs(dv)>2 or abs(dw)>3:
   print(side,b[0],round(zm.max(),2),a[1][np.unravel_index(np.argmax(zm),zm.shape)].round(1),'ds',round(dv,1),'dw',round(dw,1))
 print('span',max(np.linalg.norm((a[1]*[1,1 if side=='V' else -1,1]-prof['p']),axis=2).max() for a in feathers(side)))
