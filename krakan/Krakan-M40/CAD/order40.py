import numpy as np
from scipy.sparse.linalg import splu
def solver(K):
 try:
  from ctypes import CDLL,byref,c_int,c_void_p
  lib=CDLL("libmetis.so.5")
 except OSError:
  return splu(K,permc_spec='MMD_AT_PLUS_A',diag_pivot_thresh=0).solve
 n=c_int(K.shape[0]//3)
 g=K[::3,::3].tocsr()
 g.data[:]=1;g.setdiag(0);g.eliminate_zeros();g.sort_indices()
 p=np.zeros(n.value,np.int32);ip=p.copy()
 a=np.ascontiguousarray(g.indptr,np.int32);b=np.ascontiguousarray(g.indices,np.int32)
 assert lib.METIS_NodeND(byref(n),c_void_p(a.ctypes.data),c_void_p(b.ctypes.data),None,None,c_void_p(p.ctypes.data),c_void_p(ip.ctypes.data))==1
 assert np.array_equal(p[ip],np.arange(n.value))
 order=(3*p[:,None]+np.arange(3)).ravel()
 factor=splu(K[order,:][:,order].tocsc(),permc_spec='NATURAL',diag_pivot_thresh=0)
 def solve(f):
  u=np.zeros_like(f);u[order]=factor.solve(f[order])
  assert np.linalg.norm(K@u-f)<1e-6
  return u
 return solve
