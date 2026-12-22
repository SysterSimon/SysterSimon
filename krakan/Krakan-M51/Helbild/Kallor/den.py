import os,sys,time
sys.path.insert(0,'/workspace/scratch/m04/mylibs')
import oidn as od,numpy as np
from PIL import Image,ImageFilter
d=od.NewDevice()
od.CommitDevice(d)
def denoise(path,target,strong=.9):
 a=np.array(Image.open(path).convert('RGB'),dtype=np.float32)/255
 h,w,c=a.shape
 b=np.zeros_like(a)
 f=od.NewFilter(d,'RT')
 od.SetSharedFilterImage(f,'color',a,od.FORMAT_FLOAT3,w,h)
 od.SetSharedFilterImage(f,'output',b,od.FORMAT_FLOAT3,w,h)
 od.CommitFilter(f);od.ExecuteFilter(f)
 od.ReleaseFilter(f)
 c=b+np.clip(a-b,-.16,.16)*(1-strong)
 Image.fromarray(np.uint8(np.clip(c*255+.5,0,255))).filter(ImageFilter.UnsharpMask(radius=1.5,percent=30,threshold=3)).save(target,compress_level=2)
if __name__=='__main__':
 for p in sys.argv[1:]:
  t=time.monotonic();denoise(p,p.replace('.png','-d.png'),.93);print(time.monotonic()-t)
