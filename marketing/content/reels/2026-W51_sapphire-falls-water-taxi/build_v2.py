import subprocess, os
D=os.path.dirname(os.path.abspath(__file__)); M='/home/user/marketing/media-inbox/sapphire-falls/'
VO='/root/.claude/uploads/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/eb1db93e-3206_Revere_St_3.m4a'
os.chdir(D); os.makedirs('seg2',exist_ok=True)
G="eq=brightness=0.02:saturation=1.25:gamma=1.04,unsharp=5:5:0.4"
# chosen takes (start,end) in the raw recording
L=[(6.20,8.48),(27.04,29.72),(39.36,42.95),(58.68,61.92),(85.66,89.22),(98.58,101.42),(140.98,143.18),(167.14,170.62)]
SPLIT3=40.90  # "...gorgeous pool | and even a little sand beach" -> pool shot / beach shot
LEAD,GAP,TAIL=0.25,0.30,1.3
# audio placement
place=[];t=LEAD
for a,b in L: place.append(t); t+=b-a+GAP
total=place[-1]+(L[-1][1]-L[-1][0])+TAIL
# video cut points (seconds on the timeline)
cuts=[0,place[1]-0.12,place[2]-0.12,place[2]+(SPLIT3-L[2][0]),place[3]-0.12,place[4]-0.12,place[5]-0.12,place[6]-0.12,place[7]-0.12,total]
dur=[round(cuts[i+1]-cuts[i],3) for i in range(9)]
S=[('M042_IMG_0603.MOV',0.5),('M044_IMG_0605.MOV',0.4),('SF0409_DJI_20260909141355_0409_D.MP4',0.3),('SF0421_DJI_20260909142159_0421_D.MP4',0.5),
   ('M039_IMG_0600.MOV',0.5),('M043_IMG_0604.MOV',0.05),('M047_IMG_0610.MOV',3.0),('M048_IMG_0614.MOV',0.4)]
print('durations',dur,'total',round(total,2))
segs=[]
for i,(f,ss) in enumerate(S):
    d=dur[i]; out=f'seg2/s{i}.mp4'
    fc=(f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G},fps=30,format=yuv420p[b];"
        f"[1:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1[o];[b][o]overlay=0:0,format=yuv420p[v]")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',M+f,'-loop','1','-t',str(d),'-i',f'ov{i+1}.png',
        '-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-preset','fast','-crf','16','-r','30',out],check=True)
    segs.append(out)
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(dur[8]),'-i','ov9.png','-vf','scale=1080:1920,fps=30,format=yuv420p,fade=t=in:st=0:d=0.25',
    '-c:v','libx264','-preset','fast','-crf','16','seg2/s8.mp4'],check=True); segs.append('seg2/s8.mp4')
open('seg2/list.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
# voice: cut takes, tiny fades, place on timeline, clean + level
parts=[];labels=[]
for i,((a,b),p) in enumerate(zip(L,place)):
    d=b-a; ms=int(p*1000)
    parts.append(f"[0:a]atrim={a}:{b},asetpts=N/SR/TB,afade=t=in:d=0.03,afade=t=out:st={d-0.06:.3f}:d=0.06,adelay={ms}|{ms}[a{i}]"); labels.append(f'[a{i}]')
fc=';'.join(parts)+';'+''.join(labels)+f"amix=inputs={len(L)}:normalize=0,highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=10:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7,apad,atrim=0:{total:.3f}[vo]"
subprocess.run(['ffmpeg','-v','error','-y','-i',VO,'-filter_complex',fc,'-map','[vo]','-ar','48000','-ac','2','seg2/vo.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg2/list.txt','-i','seg2/vo.wav',
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','sapphire-falls-water-taxi-v2.mp4'],check=True)
