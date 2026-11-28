import json, subprocess
E=json.load(open('audio/edit.json')); keep=E['keep']; total=E['total']; GAP=0.18
def M(t):
    for a,b,t0 in keep:
        if a-0.06<=t<=b+0.06: return t0+max(0,min(t,b)-a)
    for a,b,t0 in keep:
        if t<a: return max(0,t0-GAP/2)
    return keep[-1][2]+keep[-1][1]-keep[-1][0]
END=1.9
VT=round(total+END-0.4,2)  # video length
# scenes: (clip, src_in, raw_start)  raw_end = next start
sc=[('1057',0.3,0.0),('1058',0.3,4.3),('1061',2.8,7.7),('1068',0.2,9.5),('1069',2.8,12.0),('1074',0.2,15.3),
    ('1079',11.4,19.3),('1080',0.4,20.35),('1071',6.4,31.9),('1070',0.8,35.3),('1077',8.6,39.5),('1083',0.3,41.9),('1084',0.0,44.2)]
starts=[M(r) for _,_,r in sc]; starts[0]=0
vend=total-0.4  # voice end -> endcard starts here-ish
ec_start=round(M(49.1),2)
bounds=starts+[ec_start]
parts=[];inputs=[]
for i,(c,si,_) in enumerate(sc):
    d=round(bounds[i+1]-bounds[i],3)
    inputs+=['-ss',str(si),'-t',str(d+0.5),'-i',f'IMG_{c}.MOV']
    z=0.05
    parts.append(f"[{i}:v]fps=30,scale=1080:1920,setsar=1,tpad=stop_mode=clone:stop_duration=1,trim=0:{d},setpts=PTS-STARTPTS,"
                 f"zoompan=z='1+{z}*on/({d}*30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,eq=contrast=1.07:saturation=1.12:gamma=0.97,colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02,vignette=PI/5[v{i}]")
n=len(sc)
inputs+=['-loop','1','-t',str(VT-ec_start+0.2),'-i','endcard2.png','-i','audio/vo-clean.wav']
ecI=n; auI=n+1
parts.append(''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[body]")
parts.append(f"[{ecI}:v]fps=30,scale=1080:1920,format=yuva420p,fade=t=in:st=0:d=0.35:alpha=1,setpts=PTS-STARTPTS+{ec_start}/TB[ec]")
parts.append(f"[body]tpad=stop_mode=clone:stop_duration=3[bodyp];[bodyp][ec]overlay=0:0:eof_action=pass:enable='gte(t,{ec_start})'[b2]")
parts.append("[b2]null[b3]")
parts.append(f"[b3]ass=captions.ass:fontsdir=fonts,trim=0:{VT},setpts=PTS-STARTPTS,format=yuv420p[vout]")
parts.append(f"[{auI}:a]apad,atrim=0:{VT}[aout]")
json.dump({'ec_start':ec_start,'VT':VT,'starts':starts},open('timing.json','w'))
# ---- captions (editorial, word by word)
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
CREAM='&HF4F5F9&';BUT='&HA8E9FF&';PINK='&HAD95F4&'
chunks=[("Come with me",0.0,1.2),("to Disney's {BoardWalk}",1.2,2.74),("at Walt Disney World",2.74,3.92),
("Picture this:",4.58,5.16),("a {seaside} boardwalk",5.4,6.54),("right by EPCOT",6.54,7.4),("The lobby?",7.94,8.6),("{Gorgeous.}",8.6,9.2),
("This is a 3-bedroom",9.86,10.88),("{Grand Villa}",10.88,11.68),("It sleeps up to {12} people",11.94,13.32),("and it's basically",13.32,14.02),("a {whole house}",14.02,15.06),
("{Full kitchen},",15.6,16.16),("so breakfast is on you,",16.34,17.68),("not on your {budget}",17.76,18.6),("3 bedrooms,",19.5,20.2),("3 {bathrooms}",20.45,21.2),
("and a {whirlpool tub}",32.1,33.26),("with a little {Disney surprise}",33.26,34.95),("Even a {washer and dryer}",35.68,37.3),("Parents, you're {welcome}",37.7,38.9),
("And then...",40.0,40.56),("this balcony {view},",41.72,42.8),("{oh my gosh!}",42.9,43.8),("Perfect for a big family",44.45,45.66),("or a {group trip}",45.66,46.7),
("Want to stay here?",47.24,47.84),("Let's plan it {together}",48.0,48.9)]
tags=[("DISNEY'S BOARDWALK",0.0,7.6),("THE LOBBY",7.7,9.4),("DINING ROOM",9.5,11.9),("LIVING ROOM",12.0,15.2),("KITCHEN",15.3,18.8),("BEDROOM",19.3,20.3),("BATHROOM",20.35,21.3),
("WHIRLPOOL TUB",31.95,35.2),("LAUNDRY",35.3,39.4),("BALCONY VIEW",39.6,44.1),("GROUP TRIPS",44.3,47.1)]
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,92,&H00F4F5F9,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,-1,0,1,0,5,2,80,80,560,1
Style: Tag,JetBrains Mono SemiBold,34,&H00523A17,&H00FFFFFF,&H00A8E9FF,&H00A8E9FF,0,0,0,0,100,100,3,0,3,10,0,7,84,84,250,1
Style: T1,Poppins,124,&H00F4F5F9,&H00FFFFFF,&H00523A17,&H96000000,-1,0,0,0,100,100,-2,0,1,2,7,7,84,84,330,1
Style: T2,Fraunces SemiBold,132,&H00AD95F4,&H00FFFFFF,&H00523A17,&H96000000,0,-1,0,0,100,100,-1,0,1,2,7,7,84,84,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
EMPH=r'{\fnFraunces SemiBold\i1\b0\fs104\c'+BUT+'}'
NORM=r'{\fnPoppins\i0\b1\fs92\c'+CREAM+'}'
for ci,(txt,a,b) in enumerate(chunks):
    s=M(a); e=M(b)+0.1
    if ci+1<len(chunks): e=min(e,M(chunks[ci+1][1])-0.02)
    if s>=ec_start-0.05: continue
    e=min(e,ec_start)
    # tokens with emphasis flags
    toks=[];emph=False;cur=''
    for ch in txt:
        if ch=='{': 
            if cur: toks+= [(w,emph) for w in cur.split()]; cur=''
            emph=True
        elif ch=='}':
            if cur: toks+= [(w,emph) for w in cur.split()]; cur=''
            emph=False
        else: cur+=ch
    if cur: toks+=[(w,emph) for w in cur.split()]
    # word reveal times proportional to length within spoken span
    span=max(0.3,(M(b)-s)); L=sum(len(w)+1 for w,_ in toks); acc=0; times=[]
    for w,_ in toks: times.append(s+span*acc/L); acc+=len(w)+1
    for k in range(len(toks)):
        st=times[k]; en=times[k+1] if k+1<len(toks) else e
        if en-st<0.03: continue
        parts_txt=''
        for j,(w,em) in enumerate(toks):
            style=EMPH if em else NORM
            alpha=r'{\alpha&H00&}' if j<=k else r'{\alpha&HFF&}'
            pop=r'{\fscx85\fscy85\t(0,120,\fscx100\fscy100)}' if j==k else ''
            parts_txt+=style+alpha+pop+w+' '
        ev.append(f"Dialogue: 1,{ts(st)},{ts(en)},Cap,,0,0,0,,"+parts_txt.strip())
for txt,a,b in tags:
    s=M(a); e=min(M(b),ec_start)
    if txt=="DISNEY'S BOARDWALK": s=0.0
    ev.append(f"Dialogue: 2,{ts(s)},{ts(e)},Tag,,0,0,0,,"+r"{\fad(120,120)}"+f" {txt} ")
# opening editorial title
ev.append(f"Dialogue: 3,{ts(0.15)},{ts(3.9)},T1,,0,0,0,,"+r"{\fad(250,250)\move(84,345,84,330,0,400)}Inside a")
ev.append(f"Dialogue: 3,{ts(0.45)},{ts(3.9)},T2,,0,0,0,,"+r"{\fad(250,250)\move(84,485,84,470,0,400)}3-bedroom Grand Villa.")
open('captions.ass','w').write(hdr+'\n'.join(ev)+'\n')
cmd=['ffmpeg','-v','error','-y']+inputs+['-filter_complex',';'.join(parts),'-map','[vout]','-map','[aout]','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-r','30','reel-boardwalk-v3.mp4']
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-2000:]); print(starts, ec_start, VT)
