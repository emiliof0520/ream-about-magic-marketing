import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W,H=3240,1350; FPS=30; DUR=7.0
FR=ImageFont.truetype('Fraunces_ital_wght_1_600.ttf',96)
FRb=ImageFont.truetype('Fraunces_ital_wght_1_600.ttf',112)
FS=ImageFont.truetype('Fraunces_ital_wght_1_600.ttf',58)
PO=ImageFont.truetype('Poppins_wght_700.ttf',34)
POs=ImageFont.truetype('Poppins_wght_600.ttf',26)
SAC=ImageFont.truetype('Sacramento.ttf',56)
EMO=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf',109)
# background: pink cutting mat (brand/backgrounds-fun.html), one continuous canvas across 3 slides
BASE=(226,112,143)
bg=Image.new('RGBA',(W,H),BASE+(255,))
ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
for k in range(-H, W+H, 120):  # diagonal guide lines
    d.line([(k,0),(k+H,H)],fill=(255,255,255,31),width=2)
for x in range(30%18, W, 18): d.line([(x,0),(x,H)],fill=(255,255,255,56),width=1)
for y in range(30%18, H, 18): d.line([(0,y),(W,y)],fill=(255,255,255,56),width=1)
for x in range(30, W, 90): d.line([(x,0),(x,H)],fill=(255,255,255,140),width=2)
for y in range(30, H, 90): d.line([(0,y),(W,y)],fill=(255,255,255,140),width=2)
bg=Image.alpha_composite(bg,ov)
# path
def path_points():
    pts=[]
    sx,sy=700,935
    ax,ay=1330,590
    for i in range(0,500):
        t=i/500; e=t*t*(3-2*t); pts.append((sx+t*(ax-sx), sy+(ay-sy)*e + 25*math.sin(t*2*math.pi)))
    cx,cy,r=1330,420,170
    for i in range(0,600):
        a=math.radians(90 - i/600*360); pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    p0,c,p1=(1330,590),(1700,-300),(2250,330)
    for i in range(1,500):
        t=i/500; pts.append(((1-t)**2*p0[0]+2*(1-t)*t*c[0]+t*t*p1[0], (1-t)**2*p0[1]+2*(1-t)*t*c[1]+t*t*p1[1]))
    global CEND; CEND=len(pts)-1
    x0,y0=pts[-1]
    for i in range(1,300):
        t=i/300; pts.append((x0+t*1100, y0-t*520))
    return pts
P=path_points()
# arc length
L=[0]
for i in range(1,len(P)): L.append(L[-1]+math.dist(P[i-1],P[i]))
TRAIL_END=L[CEND]
TOTAL=L[-1]
def at(s):
    import bisect
    i=min(max(bisect.bisect_left(L,s),1),len(L)-1)
    a,b=P[i-1],P[i]; f=(s-L[i-1])/max(L[i]-L[i-1],1e-6)
    return a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f, math.degrees(math.atan2(-(b[1]-a[1]),b[0]-a[0]))
# s glyph cache
gcache={}
def glyph(ang):
    k=int(round(ang/6))*6
    if k not in gcache:
        im=Image.new('RGBA',(80,80),(0,0,0,0)); dd=ImageDraw.Draw(im)
        dd.text((40,40),'s',font=FS,fill=(255,255,255,255),anchor='mm')
        gcache[k]=im.rotate(k,resample=Image.BICUBIC)
    return gcache[k]
plane=Image.new('RGBA',(140,140),(0,0,0,0)); ImageDraw.Draw(plane).text((70,70),'✈️',font=EMO,embedded_color=True,anchor='mm')
plane=plane.resize((165,165),Image.LANCZOS)
# polaroids
def polaroid(fn,box,cap,rot):
    im=Image.open(fn).convert('RGB'); w,h=im.size
    l,t,r,b=box; im=im.crop((int(l*w),int(t*h),int(r*w),int(b*h))).resize((300,300),Image.LANCZOS)
    card=Image.new('RGBA',(340,410),(250,248,244,255)); card.paste(im,(20,20))
    ImageDraw.Draw(card).text((170,362),cap,font=SAC,fill=(28,99,141,255),anchor='mm')
    sh=Image.new('RGBA',(400,470),(0,0,0,0)); sh.paste(Image.new('RGBA',(340,410),(0,0,0,120)),(30,34))
    sh=sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(card,(30,26))
    return sh.rotate(rot,resample=Image.BICUBIC,expand=True)
pols=[polaroid('p_paris.jpg',(0.30,0.05,0.30+0.5625*0.9,0.95),'Paris',7),
      polaroid('p_fop.jpg',(0,0.15,1,0.15+0.5625*1.0),'Pandora',-5),
      polaroid('p_cb.jpg',(0.0,0.18,1,0.18+0.5625),'Universal',6)]
logo=Image.open('logo.png').convert('RGBA'); logo=logo.resize((300,int(300*logo.height/logo.width)),Image.LANCZOS)
def shadow_text(img,xy,txt,font,anchor='la',fill=(255,255,255,255)):
    sh=Image.new('RGBA',img.size,(0,0,0,0)); ImageDraw.Draw(sh).text(xy,txt,font=font,fill=(120,30,60,110),anchor=anchor)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).text(xy,txt,font=font,fill=fill,anchor=anchor)
def ease(t): return t*t*(3-2*t)
T0,T1=0.5,4.6
os.makedirs('frames',exist_ok=True)
for f in range(int(DUR*FPS)):
    t=f/FPS; img=bg.copy()
    shadow_text(img,(110,740),'All I want for',FR); shadow_text(img,(110,860),'Christmas is',FR)
    pr=ease(min(max((t-T0)/(T1-T0),0),1)); s_now=pr*TOTAL
    # trail
    s=0
    while s<min(s_now,TRAIL_END):
        x,y,a=at(s); g=glyph(a); img.alpha_composite(g,(int(x-40),int(y-40))); s+=30
    if 0<pr<1:
        x,y,a=at(s_now); pl=plane.rotate(a-45,resample=Image.BICUBIC,expand=True)
        img.alpha_composite(pl,(int(x-pl.width/2),int(y-pl.height/2)))
    # reveal on slide 3
    rv=min(max((t-4.3)/0.8,0),1)
    if rv>0:
        layer=Image.new('RGBA',(W,H),(0,0,0,0))
        shadow_text(layer,(2700,300),'a magical',FRb,anchor='mm')
        shadow_text(layer,(2700,430),'Disney trip!',FRb,anchor='mm')
        xs=[2190,2465,2745]; ys=[590,640,585]
        for p,x0,y0 in zip(pols,xs,ys): layer.alpha_composite(p,(x0-30,y0))
        layer.alpha_composite(logo,(2700-150,1095))
        dd=ImageDraw.Draw(layer)
        a=layer.split()[3].point(lambda v:int(v*rv)); layer.putalpha(a)
        img.alpha_composite(layer)
    # handles
    for k in range(1):
        ImageDraw.Draw(img).text((k*1080+540,1300),'@dreamaboutmagic05',font=POs,fill=(255,255,255,200),anchor='mm')
    img.convert('RGB').save(f'frames/{f:04d}.jpg',quality=92)
    if 'one' in sys.argv and f>=int(float(sys.argv[2])*FPS): img.convert('RGB').resize((1620,675)).save('preview.jpg'); break
