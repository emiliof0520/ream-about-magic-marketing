import sys,numpy as np
from PIL import Image
from scipy import ndimage as nd
src=np.array(Image.open(sys.argv[1]).convert('RGB')).astype(int); out=sys.argv[2]
B={'santa':(30,10,285,255),'nutcracker':(278,8,425,362),'joy':(430,5,720,166),'radio':(440,168,715,375),
'snowman':(15,222,200,428),'candycane':(195,332,425,575),'cocoa':(430,362,668,578),'stocking':(10,425,215,684),
'globe':(150,575,320,805),'gift':(335,575,525,755),'gingerbread':(520,575,725,795),'redcup':(15,795,215,1037),
'sweater':(230,792,528,1037),'coffee':(530,815,715,1037)}
def disk(r):
    y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
for k,(x0,y0,x1,y1) in B.items():
    c=src[y0:y1,x0:x1]; mn=c.min(2)
    R,G,Bc=c[...,0],c[...,1],c[...,2]
    art=(mn<190)|((mn<236)&~(((R-G)>8)&(Bc>=G-4)))
    art=nd.binary_opening(art,disk(2))
    lab,n=nd.label(nd.binary_dilation(art,disk(6)))
    sz=nd.sum(np.ones_like(lab),lab,range(1,n+1)); keep=lab==(np.argmax(sz)+1)
    art=art&keep
    inner=nd.binary_fill_holes(nd.binary_dilation(art,disk(3)))
    R,G,Bc=c[...,0],c[...,1],c[...,2]
    latt=(mn>=190)&((R-G)>12)&(Bc>G)
    rgb=c.copy(); rgb[~inner|latt]=255
    rgb[inner & ~nd.binary_dilation(art,disk(3)) ]=255  # filled gaps -> white
    outer=nd.binary_fill_holes(nd.binary_dilation(art,disk(11)))
    outer=nd.binary_closing(outer,disk(4))
    a=nd.gaussian_filter(outer.astype(float),0.8)
    rgba=np.dstack([rgb,(np.clip(a,0,1)*255)]).astype('uint8')
    im=Image.fromarray(rgba); im=im.crop(im.getbbox()); im.save(f'{out}/{k}.png'); print(k,im.size)
