import subprocess, glob, os
os.makedirs('seg', exist_ok=True)
def clip(c): return glob.glob(f'DJI_*_{c}_D.MP4')[0]
G = "curves=master='0/0 0.25/0.20 0.5/0.55 0.75/0.85 1/1',eq=brightness=0.04:saturation=1.55:gamma=1.1,unsharp=5:5:0.5"
# (clip, start, dur, caption)
S = [('0465',18.3,2.8,'HOOK'),
     ('0465',0.4,2.6,'the living room'),
     ('0465',6.8,2.2,''),
     ('0466',0.8,2.5,'kitchenette'),
     ('0467',7.6,3.0,'the bedroom'),
     ('0469',0.8,2.2,'bathroom'),
     ('0475',0.6,2.4,'bowling IN the hotel'),
     ('0473',2.0,2.0,'arcade'),
     ('0462',0.5,2.6,'pool + fire pits'),
     ('0467',15.5,3.0,'save this for your Universal trip')]
starts=[]; t=0
for i,(c,ss,d,cap) in enumerate(S):
    starts.append(round(t,3)); t+=d
    out=f'seg/s{i:02d}.mp4'
    vf=f"scale=1080:1920:flags=lanczos,format=yuv420p10le,{G},fps=30,format=yuv420p"
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',clip(c),'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','15',out],check=True)
body=round(t,3); END=2.4; VT=round(body+END,3)
open('seg/list.txt','w').write(''.join(f"file 's{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/list.txt','-c','copy','seg/body.mp4'],check=True)
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: H1,Poppins,124,&H00F4F5F9,&H00FFFFFF,&H00523A17,&H64000000,-1,0,0,0,100,100,-2,0,1,5,9,8,60,60,215,1
Style: H2,Fraunces SemiBold,108,&H00AD95F4,&H00FFFFFF,&H00523A17,&H64000000,0,-1,0,0,100,100,-1,0,1,5,9,8,60,60,365,1
Style: Tag,JetBrains Mono SemiBold,34,&H00523A17,&H00FFFFFF,&H00A8E9FF,&H00A8E9FF,0,0,0,0,100,100,3,0,3,12,0,8,70,70,150,1
Style: Cap,Poppins,86,&H00F4F5F9,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,-1,0,1,0,7,2,70,70,380,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
pop=r"{\fad(80,80)\fscx80\fscy80\t(0,150,\fscx100\fscy100)}"
ev=[f"Dialogue: 2,{ts(0)},{ts(starts[1])},Tag,,0,0,0,,"+r"{\fad(0,100)} UNIVERSAL'S CABANA BAY BEACH RESORT ",
    f"Dialogue: 2,{ts(0.05)},{ts(starts[1])},H1,,0,0,0,,{pop}This Universal hotel room",
    f"Dialogue: 2,{ts(0.3)},{ts(starts[1])},H2,,0,0,0,,{pop}looks right at\\NVolcano Bay"]
for i,(c,ss,d,cap) in enumerate(S):
    if i==0 or not cap: continue
    e = starts[i+1] if i+1<len(S) else body
    if i==2: pass
    ev.append(f"Dialogue: 1,{ts(starts[i])},{ts(starts[i]+d if cap!='the living room' else starts[3])},Cap,,0,0,0,,{pop}{cap}")
open('cb.ass','w').write(hdr+'\n'.join(ev)+'\n')
fc=(f"[0:v]tpad=stop_mode=clone:stop_duration={END+0.2}[bd];"
    f"[1:v]fps=30,scale=1080:1920,format=yuva420p,fade=t=in:st=0:d=0.3:alpha=1,setpts=PTS-STARTPTS+{body}/TB[ec];"
    f"[bd][ec]overlay=0:0:eof_action=pass:enable='gte(t,{body})',ass=cb.ass:fontsdir=fonts,trim=0:{VT},setpts=PTS-STARTPTS,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','seg/body.mp4','-loop','1','-t',str(END+0.3),'-i','endcard.png','-f','lavfi','-t',str(VT),'-i','anullsrc=r=48000:cl=stereo',
    '-filter_complex',fc,'-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-shortest','-movflags','+faststart','reel-cabana-bay-suite-v2.mp4'],check=True)
print(body,VT)
