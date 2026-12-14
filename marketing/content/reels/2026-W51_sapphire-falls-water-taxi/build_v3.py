# Water taxi reel v3: tight VO (tools/tight_vo.py), shots cut to the voice, burned-in captions
import subprocess, os, json
D=os.path.dirname(os.path.abspath(__file__)); M='/home/user/marketing/media-inbox/sapphire-falls/'
os.chdir(D); os.makedirs('seg3',exist_ok=True)
G="eq=brightness=0.02:saturation=1.25:gamma=1.04,unsharp=5:5:0.4"
info=json.load(open('vo_tight.wav.json')); W=json.load(open('vo_tight_words.json')); C=json.load(open('captions.json'))
st=info['starts']; vo_end=st[-1]+info['durs'][-1]; HOLD=0.8; total=round(vo_end+HOLD,3)
split3=next(w for i,w in enumerate(W) if w[0].lower()=='and' and W[i-1][0].lower().startswith('pool'))[1]-0.03  # pool shot -> beach shot on "and even a little sand beach"
cuts=[0,st[1]-0.025,st[2]-0.025,split3,st[3]-0.025,st[4]-0.025,st[5]-0.025,st[6]-0.025,st[7]-0.025,total]
dur=[round(cuts[i+1]-cuts[i],3) for i in range(9)]
S=[('M042_IMG_0603.MOV',0.5),('M044_IMG_0605.MOV',0.4),('SF0409_DJI_20260909141355_0409_D.MP4',0.3),('SF0421_DJI_20260909142159_0421_D.MP4',0.5),
   ('M039_IMG_0600.MOV',0.5),('M043_IMG_0604.MOV',0.1),('M047_IMG_0610.MOV',3.0),('M048_IMG_0614.MOV',0.4)]
print('shots',dur,'total',total)
segs=[]
for i,(f,ss) in enumerate(S):
    d=dur[i]; out=f'seg3/s{i}.mp4'
    fc=(f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G},fps=30,format=yuv420p[b];"
        f"[1:v]format=rgba,fade=t=in:st=0:d=0.15:alpha=1[o];[b][o]overlay=0:0,format=yuv420p[v]")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',M+f,'-loop','1','-t',str(d),'-i',f'ov{i+1}.png',
        '-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-preset','fast','-crf','16','-r','30',out],check=True); segs.append(out)
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(dur[8]),'-i','ov9.png','-vf','scale=1080:1920,fps=30,format=yuv420p,fade=t=in:st=0:d=0.2',
    '-c:v','libx264','-preset','fast','-crf','16','seg3/s8.mp4'],check=True); segs.append('seg3/s8.mp4')
open('seg3/list.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg3/list.txt','-c','copy','seg3/joined.mp4'],check=True)
# captions: on screen from first word until the next chunk starts; placed clear of each shot's title
def ypos(t):
    if cuts[4]<=t<cuts[5]: return 1010   # "follow the water taxi signs" title sits low on this shot
    if t>=cuts[8]: return 640           # end card: above the "want to stay here?" block
    return 1330
caps=[]
for k,(text,a,b) in enumerate(C):
    t0=max(W[a][1]-0.04,0); t1=(W[C[k+1][1]][1]-0.04) if k+1<len(C) else vo_end+0.25
    caps.append({'text':text,'t0':round(t0,3),'t1':round(t1,3),'y':ypos((t0+t1)/2)})
json.dump(caps,open('seg3/caps.json','w'),indent=0)
subprocess.run(['node','render-captions.js','seg3/caps.json','seg3/caps'],check=True)
inp=['-i','seg3/joined.mp4','-i','vo_tight.wav']; fc=[]; last='[0:v]'
for k,c in enumerate(caps):
    inp+=['-i',f'seg3/caps/cap{k:02d}.png']; nxt=f'[v{k}]'
    fc.append(f"{last}[{k+2}:v]overlay=0:0:enable='between(t,{c['t0']},{c['t1']-0.001})'{nxt}"); last=nxt
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map',last,'-map','1:a','-c:v','libx264','-preset','slow',
    '-b:v','4500k','-maxrate','5200k','-bufsize','9000k','-c:a','aac','-b:a','160k','-af','apad','-t',str(total),'-movflags','+faststart','water-taxi-reel.mp4'],check=True)
