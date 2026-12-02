import subprocess, glob, os
os.makedirs('seg',exist_ok=True)
def clip(c): return glob.glob(f'DJI_*_{c}_D.mp4')[0]
G="curves=master='0/0 0.25/0.20 0.5/0.55 0.75/0.85 1/1',eq=brightness=0.04:saturation=1.6:gamma=1.1,unsharp=5:5:0.6"
# (clip, start, dur, xshift fraction for crop center, extra)
S=[('0685',248.0,2.5,0.5,''),('0688',1.0,1.4,0.5,''),('0670',0.5,1.2,0.45,''),('0675',2.0,1.3,0.45,''),('0680',32.0,1.4,0.3,''),
   ('0685',12.0,1.4,0.5,''),('0685',24.0,1.6,0.5,''),('0685',47.0,1.6,0.5,''),('0685',86.0,1.6,0.5,''),('0685',130.0,1.6,0.45,''),
   ('0685',167.0,1.6,0.5,',eq=brightness=0.06:gamma=1.15'),('0685',209.0,1.6,0.5,''),('0685',250.5,2.4,0.5,'')]
starts=[];t=0
for i,(c,ss,d,xc,extra) in enumerate(S):
    starts.append(round(t,3)); t+=d
    out=f'seg/s{i:02d}.mp4'
    vf=(f"crop=1215:2160:(iw-1215)*{xc}:0,scale=1080:1920:flags=lanczos,{G}{extra},fps=30,"
        f"zoompan=z='1+0.06*on/({d}*30)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuv420p")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',clip(c),'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','16',out],check=True)
body=round(t,3); END=2.3; VT=round(body+END,3)
open('seg/list.txt','w').write(''.join(f"file 's{i:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/list.txt','-c','copy','seg/body.mp4'],check=True)
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60;return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: T1,Poppins,170,&H00F4F5F9,&H00FFFFFF,&H00523A17,&H64000000,-1,0,0,0,100,100,-2,0,1,5,10,7,84,84,360,1
Style: T2,Fraunces SemiBold,132,&H00AD95F4,&H00FFFFFF,&H00523A17,&H64000000,0,-1,0,0,100,100,-1,0,1,5,10,7,84,84,560,1
Style: Tag,JetBrains Mono SemiBold,34,&H00523A17,&H00FFFFFF,&H00A8E9FF,&H00A8E9FF,0,0,0,0,100,100,3,0,3,10,0,7,84,84,280,1
Style: Cap,Poppins,96,&H00F4F5F9,&H00FFFFFF,&H00000000,&H96000000,-1,0,0,0,100,100,-1,0,1,0,6,2,80,80,600,1
Style: CapI,Fraunces SemiBold,110,&H00A8E9FF,&H00FFFFFF,&H00000000,&H96000000,0,-1,0,0,100,100,-1,0,1,0,6,2,80,80,600,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
pop=r"{\fad(80,80)\fscx80\fscy80\t(0,150,\fscx100\fscy100)}"
ev=[f"Dialogue: 2,{ts(0.1)},{ts(starts[1])},T1,,0,0,0,,{pop}POV:",
    f"Dialogue: 2,{ts(0.35)},{ts(starts[1])},T2,,0,0,0,,{pop}you're riding\\NFlight of Passage",
    f"Dialogue: 2,{ts(starts[1])},{ts(starts[5])},Tag,,0,0,0,,"+r"{\fad(100,100)} PANDORA · DISNEY'S ANIMAL KINGDOM ",
    f"Dialogue: 1,{ts(starts[3])},{ts(starts[4])},Cap,,0,0,0,,{pop}grab your goggles",
    f"Dialogue: 1,{ts(starts[4])},{ts(starts[5])},Cap,,0,0,0,,{pop}hop on your "+r"{\fnFraunces SemiBold\i1\b0\c&HA8E9FF&\fs110}banshee",
    f"Dialogue: 1,{ts(starts[5])},{ts(starts[6])},CapI,,0,0,0,,{pop}and… fly.",
    f"Dialogue: 1,{ts(starts[12]+0.2)},{ts(body)},Cap,,0,0,0,,{pop}worth "+r"{\fnFraunces SemiBold\i1\b0\c&HA8E9FF&\fs110}every"+r"{\fnPoppins\i0\b1\c&HF4F5F9&\fs96} minute in line"]
open('fop.ass','w').write(hdr+'\n'.join(ev)+'\n')
fc=(f"[0:v]tpad=stop_mode=clone:stop_duration={END+0.2}[b];"
    f"[1:v]fps=30,scale=1080:1920,format=yuva420p,fade=t=in:st=0:d=0.3:alpha=1,setpts=PTS-STARTPTS+{body}/TB[ec];"
    f"[b][ec]overlay=0:0:eof_action=pass:enable='gte(t,{body})',ass=fop.ass:fontsdir=fonts,trim=0:{VT},setpts=PTS-STARTPTS,format=yuv420p[v]")
subprocess.run(['ffmpeg','-v','error','-y','-i','seg/body.mp4','-loop','1','-t',str(END+0.3),'-i','endcard.png',
  '-f','lavfi','-t',str(VT),'-i','anullsrc=r=48000:cl=stereo',
  '-filter_complex',fc,'-map','[v]','-map','2:a','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-shortest','-movflags','+faststart','reel-flight-of-passage-v2.mp4'],check=True)
print(starts, body, VT)
