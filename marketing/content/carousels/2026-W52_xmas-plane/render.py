import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
W,H=3240,1350; FPS=30; DUR=7.5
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
# path: one smooth Catmull-Rom spline (no corners) through hand-placed waypoints
WP=[(640,950),(700,935),(880,915),(1060,850),(1200,720),(1300,610),(1440,560),(1520,430),(1440,285),(1290,260),(1190,370),(1210,520),(1320,600),
    (1520,620),(1730,540),(1900,380),(2070,260),(2260,235),(2460,250),  # trail ends here (slide 3 edge)
    (2700,150),(2950,40),(3250,-100),(3600,-260),(3700,-320)]
TRAIL_WP=17
def cr(p0,p1,p2,p3,t):
    t2,t3=t*t,t*t*t
    return tuple(0.5*((2*p1[i])+(-p0[i]+p2[i])*t+(2*p0[i]-5*p1[i]+4*p2[i]-p3[i])*t2+(-p0[i]+3*p1[i]-3*p2[i]+p3[i])*t3) for i in (0,1))
def path_points():
    pts=[]; global CEND
    for k in range(1,len(WP)-2):
        for j in range(200):
            pts.append(cr(WP[k-1],WP[k],WP[k+1],WP[k+2],j/200))
        if k+1==TRAIL_WP: CEND=len(pts)
    return pts
P=path_points()
L=[0]
for i in range(1,len(P)): L.append(L[-1]+math.dist(P[i-1],P[i]))
TRAIL_END=L[CEND]; TOTAL=L[-1]
import bisect
def pos(s):
    s=min(max(s,0),TOTAL); i=min(max(bisect.bisect_left(L,s),1),len(L)-1)
    a,b=P[i-1],P[i]; f=(s-L[i-1])/max(L[i]-L[i-1],1e-6)
    return a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f
def at(s,h=12):
    x,y=pos(s); x0,y0=pos(s-h); x1,y1=pos(s+h)
    return x,y,math.degrees(math.atan2(-(y1-y0),x1-x0))
SS=2  # supersample the moving layer
FS2=ImageFont.truetype('Fraunces_ital_wght_1_600.ttf',58*SS)
gbase=Image.new('RGBA',(80*SS,80*SS),(0,0,0,0)); ImageDraw.Draw(gbase).text((40*SS,40*SS),'s',font=FS2,fill=(255,255,255,255),anchor='mm')
gcache={}
def glyph(ang):
    k=round(ang)
    if k not in gcache: gcache[k]=gbase.rotate(k,resample=Image.BICUBIC)
    return gcache[k]
plane=Image.new('RGBA',(140,140),(0,0,0,0)); ImageDraw.Draw(plane).text((70,70),'✈️',font=EMO,embedded_color=True,anchor='mm')
plane=plane.resize((165*SS,165*SS),Image.LANCZOS)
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
T0,T1=0.4,5.0
# speed: ease in over 0.6 s, then steady; slows down in curves (cost = distance + 4 x degrees turned)
_hd=[math.degrees(math.atan2(-(P[i][1]-P[i-1][1]),P[i][0]-P[i-1][0])) for i in range(1,len(P))]
COST=[0]
for i in range(1,len(P)):
    dth=abs((_hd[i-1]-_hd[i-2]+180)%360-180) if i>1 else 0
    COST.append(COST[-1]+(L[i]-L[i-1])+4*dth)
def s_of(c):
    j=min(max(bisect.bisect_left(COST,c),1),len(COST)-1); f=(c-COST[j-1])/max(COST[j]-COST[j-1],1e-9); return L[j-1]+(L[j]-L[j-1])*f
def prog(t,acc=0.6):
    D=T1-T0; u=t-T0
    if u<=0: return 0
    if u>=D: return 1
    v=1/(D-acc/2)
    return v*u*u/(2*acc) if u<acc else v*(acc/2+(u-acc))
os.makedirs('frames',exist_ok=True)
for f in range(int(DUR*FPS)):
    t=f/FPS; img=bg.copy()
    shadow_text(img,(110,740),'All I want for',FR); shadow_text(img,(110,860),'Christmas is',FR)
    pr=prog(t); s_now=s_of(pr*COST[-1])
    # trail + plane on a 2x layer (only the strip they use), then scaled down for smooth edges
    lay=Image.new('RGBA',(W*SS,1100*SS),(0,0,0,0))
    sp=30; n=0
    while n*sp<min(s_now,TRAIL_END):
        sk=n*sp; x,y,a=at(sk); g=glyph(a)
        al=min(1,(s_now-sk)/sp)
        if al<1: g=g.copy(); g.putalpha(g.split()[3].point(lambda v:int(v*al)))
        lay.alpha_composite(g,(int(x*SS-40*SS),int(y*SS-40*SS))) if y*SS-40*SS>=0 else None
        n+=1
    if 0<pr<1:
        x,y,a=at(s_now,40); pl=plane.rotate(a-45,resample=Image.BICUBIC,expand=True)
        px,py=int(x*SS-pl.width/2),int(y*SS-pl.height/2)
        if py>-pl.height: lay.alpha_composite(pl,(px,py)) if px>=0 and py>=0 else lay.paste(pl,(px,py),pl)
    img.alpha_composite(lay.resize((W,1100),Image.LANCZOS))
    # reveal on slide 3
    rv=min(max((t-4.7)/0.8,0),1)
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
