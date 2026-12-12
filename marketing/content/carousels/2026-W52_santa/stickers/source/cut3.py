import numpy as np,sys
from PIL import Image
from scipy import ndimage as nd
I='/tmp/claude-0/-home-user/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/images/'; O=sys.argv[1]
def save(rgb,m,name):
    m=nd.binary_fill_holes(m); a=nd.gaussian_filter(m.astype(float),0.8)
    im=Image.fromarray(np.dstack([rgb,(np.clip(a,0,1)*255)]).astype('uint8')); im=im.crop(im.getbbox()); im.save(O+'/'+name+'.png'); print(name,im.size)
def disk(r):
    y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
# 38 merry
c=np.array(Image.open(I+'38.jpg').convert('RGB')).astype(int)
m=np.abs(c-238).max(2)>10; m=nd.binary_opening(m,disk(2)); lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1)); m=lab==np.argmax(sz)+1
m=nd.binary_erosion(nd.binary_fill_holes(m),disk(1))
save(c,m,'merry')
# 40 stamps
c=np.array(Image.open(I+'40.jpg').convert('RGB')).astype(int)
m=np.abs(c-np.array([243,223,198])).max(2)>14; m=nd.binary_opening(m,disk(1))
mc=nd.binary_closing(m,disk(4)); mc=nd.binary_fill_holes(mc)
lab,n=nd.label(mc); sz=nd.sum(mc,lab,range(1,n+1)); idx=np.argsort(sz)[::-1][:4]+1
names={}
for i in idx:
    ys,xs=np.where(lab==i); names[i]=(ys.mean(),xs.mean())
for i,(y,x) in names.items():
    nm='stamp_'+('top' if y<400 else 'bot')+('L' if x<368 else 'R')
    save(c,(lab==i)&nd.binary_dilation(m,disk(1)) | ((lab==i)&nd.binary_fill_holes(lab==i)),nm)
# 41 button
c=np.array(Image.open(I+'41.jpg').convert('RGB')).astype(int)
m=c.min(2)<235; m=nd.binary_opening(m,disk(2)); lab,n=nd.label(m); sz=nd.sum(m,lab,range(1,n+1)); m=lab==np.argmax(sz)+1
ys,xs=np.where(m); cy,cx=(ys.min()+ys.max())/2,(xs.min()+xs.max())/2; r=max(ys.max()-ys.min(),xs.max()-xs.min())/2+14
Y,X=np.ogrid[:c.shape[0],:c.shape[1]]; m=(Y-cy)**2+(X-cx)**2<=r*r
save(c,m,'firstvisit')
