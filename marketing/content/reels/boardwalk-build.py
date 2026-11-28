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
    ('1079',11.4,19.3),('1080',0.4,20.35),('1071',6.4,31.9),('1070',0.0,35.3),('1077',8.6,39.5),('1083',0.3,41.9),('1084',0.0,44.2)]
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
                 f"zoompan=z='1+{z}*on/({d}*30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[v{i}]")
n=len(sc)
inputs+=['-loop','1','-t',str(VT-ec_start+0.2),'-i','endcard.png','-loop','1','-t',str(VT),'-i','logo-badge.png','-i','audio/vo-clean.wav']
ecI=n; lgI=n+1; auI=n+2
parts.append(''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[body]")
parts.append(f"[{ecI}:v]fps=30,scale=1080:1920,format=yuva420p,fade=t=in:st=0:d=0.35:alpha=1,setpts=PTS-STARTPTS+{ec_start}/TB[ec]")
parts.append(f"[body]tpad=stop_mode=clone:stop_duration=3[bodyp];[bodyp][ec]overlay=0:0:eof_action=pass:enable='gte(t,{ec_start})'[b2]")
parts.append(f"[{lgI}:v]format=rgba,colorchannelmixer=aa=0.92[lg];[b2][lg]overlay=48:120:enable='lt(t,{ec_start})'[b3]")
parts.append(f"[b3]ass=captions.ass:fontsdir=fonts,trim=0:{VT},setpts=PTS-STARTPTS,format=yuv420p[vout]")
parts.append(f"[{auI}:a]apad,atrim=0:{VT}[aout]")
json.dump({'ec_start':ec_start,'VT':VT,'starts':starts},open('timing.json','w'))
# ---- captions
def ts(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f"{h}:{m:02d}:{s:05.2f}"
PINK='&HAD95F4&';BUT='&HA8E9FF&'
chunks=[("Come with me",0.0,1.2),("to Disney's {BoardWalk}",1.2,2.74),("at Walt Disney World",2.74,3.92),
("Picture this:",4.58,5.16),("a {seaside} boardwalk",5.4,6.54),("right by EPCOT",6.54,7.4),("The lobby?",7.94,8.6),("{Gorgeous.}",8.6,9.2),
("This is a 3-bedroom",9.86,10.88),("{Grand Villa}",10.88,11.68),("It sleeps up to {12} people",11.94,13.32),("and it's basically",13.32,14.02),("a {whole house}",14.02,15.06),
("{Full kitchen},",15.6,16.16),("so breakfast is on you,",16.34,17.68),("not on your budget",17.76,18.6),("3 bedrooms,",19.5,20.2),("3 bathrooms",20.45,21.2),
("and a {whirlpool tub}",32.1,33.26),("with a little {Disney surprise}",33.26,34.95),("Even a {washer and dryer}",35.68,37.3),("Parents, you're welcome",37.7,38.9),
("And then...",40.0,40.56),("this balcony {view},",41.72,42.8),("{oh my gosh!}",42.9,43.8),("Perfect for a big family",44.45,45.66),("or a {group trip}",45.66,46.7),
("Want to stay here?",47.24,47.84),("Let's plan it {together}",48.0,48.9)]
labels=[("Disney's BoardWalk",0.0,4.2),("3-Bedroom Grand Villa",9.6,15.2),("sleeps up to 12",11.9,15.2),("the view",39.6,44.0)]
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Poppins,100,&H00FFFFFF,&H00FFFFFF,&H00523A17,&H64000000,-1,0,0,0,100,100,0,0,1,9,4,2,70,70,600,1
Style: Lbl,Sacramento,170,&H00FFFFFF,&H00FFFFFF,&H008D631C,&H64000000,-1,0,0,0,100,100,0,0,1,7,4,8,60,60,300,1
Style: Lbl2,Poppins,54,&H00FFFFFF,&H00FFFFFF,&H009F9600,&H009F9600,-1,0,0,0,100,100,1,0,3,14,0,8,60,60,500,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev=[]
for ci,(txt,a,b) in enumerate(chunks):
    s=M(a); e=M(b)+0.08
    if ci+1<len(chunks): e=min(e,M(chunks[ci+1][1])-0.02)
    if s>=ec_start-0.05: continue
    e=min(e,ec_start)
    t=txt.replace('{',r'{\c'+BUT+'}').replace('}','{\\c&HFFFFFF&}') if '{' in txt else txt
    # fix: replace function above mangles; build manually
    out='';i=0
    while i<len(txt):
        if txt[i]=='{':
            j=txt.index('}',i); out+=r'{\c'+BUT+'}'+txt[i+1:j]+r'{\c&HFFFFFF&}'; i=j+1
        else: out+=txt[i]; i+=1
    ev.append(f"Dialogue: 1,{ts(s)},{ts(e)},Cap,,0,0,0,,"+r"{\fad(40,0)\fscx70\fscy70\t(0,140,\fscx104\fscy104)\t(140,220,\fscx100\fscy100)}"+out)
for k,(txt,a,b) in enumerate(labels):
    s=M(a);e=M(b)
    st='Lbl2' if k==2 else 'Lbl'
    if txt=='sleeps up to 12': ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Lbl2,,0,0,0,,"+r"{\fad(150,150)}"+txt.upper())
    elif txt=='3-Bedroom Grand Villa': ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Lbl,,0,0,0,,"+r"{\fad(200,150)\fs130}"+txt)
    else: ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Lbl,,0,0,0,,"+r"{\fad(200,150)}"+txt)
open('captions.ass','w').write(hdr+'\n'.join(ev)+'\n')
cmd=['ffmpeg','-v','error','-y']+inputs+['-filter_complex',';'.join(parts),'-map','[vout]','-map','[aout]','-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-r','30','reel-boardwalk-v2.mp4']
r=subprocess.run(cmd,capture_output=True,text=True); print(r.stderr[-2000:]); print(starts, ec_start, VT)
