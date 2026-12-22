from formexp import * 
src=out.parent/'Krakan-M33'
for tag,s in [('V',1),('H',-1)]:
 t=np.load(src/'CAD'/('Tyg'+tag+'.npy'))
 v=smoothcloth(t*[1,s,1])*[1,s,1]
 np.save(out/'CAD'/('Tyg'+tag+'.npy'),v)
