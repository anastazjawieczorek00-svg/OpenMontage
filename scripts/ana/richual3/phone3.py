from PIL import Image
import numpy as np
from scipy import ndimage as ndi
im=Image.open('/mnt/user-data/uploads/f9b3c806-image.png').convert('RGBA');a=np.array(im)
rgb=a[...,:3].astype(int);white=a[...,3]<30
lab,n=ndi.label(white)
outer=lab==lab[0,0]
inner=lab==lab[a.shape[0]//2,a.shape[1]//2]
print(n,outer.sum(),inner.sum())
al=a[...,3].copy()
a[...,3]=al
ys,xs=np.where(al>0);bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
iy,ix=np.where(inner);hb=(ix.min(),iy.min(),ix.max()+1,iy.max()+1)
print(bb,hb)
out=Image.fromarray(a).crop(bb)
H=930;sc=H/out.height;W=round(out.width*sc)
out=out.resize((W,H),Image.LANCZOS)
hole=[round((hb[0]-bb[0])*sc),round((hb[1]-bb[1])*sc),round((hb[2]-bb[0])*sc),round((hb[3]-bb[1])*sc)]
out.save('pk3/phone.png');print(W,H,hole)
open('pk3/phone.txt','w').write(f"{W} {H} {hole[0]} {hole[1]} {hole[2]-hole[0]} {hole[3]-hole[1]}")
