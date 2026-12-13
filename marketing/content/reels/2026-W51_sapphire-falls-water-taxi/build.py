import subprocess, os
D=os.path.dirname(os.path.abspath(__file__)); M='/home/user/marketing/media-inbox/sapphire-falls/'
os.chdir(D); os.makedirs('seg',exist_ok=True)
G="eq=brightness=0.02:saturation=1.25:gamma=1.04,unsharp=5:5:0.4"
S=[('M042_IMG_0603.MOV',0.5,3.0),('M044_IMG_0605.MOV',0.5,2.4),('SF0409_lrf.mp4',0.3,2.0),('SF0421_lrf.mp4',0.5,2.0),
   ('M039_IMG_0600.MOV',0.5,2.2),('M043_IMG_0604.MOV',0.3,2.2),('M047_IMG_0610.MOV',3.0,2.6),('M048_IMG_0614.MOV',0.4,3.0)]
END=2.6; t=0; segs=[]
for i,(f,ss,d) in enumerate(S):
    out=f'seg/s{i}.mp4'
    fc=(f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,{G},fps=30,format=yuv420p[b];"
        f"[1:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1[o];[b][o]overlay=0:0,format=yuv420p[v]")
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',M+f,'-loop','1','-t',str(d),'-i',f'ov{i+1}.png',
        '-filter_complex',fc,'-map','[v]','-an','-c:v','libx264','-preset','fast','-crf','16','-r','30',out],check=True)
    segs.append(out); t+=d
subprocess.run(['ffmpeg','-v','error','-y','-loop','1','-t',str(END),'-i','ov9.png','-vf','scale=1080:1920,fps=30,format=yuv420p,fade=t=in:st=0:d=0.25',
    '-c:v','libx264','-preset','fast','-crf','16','seg/s8.mp4'],check=True); segs.append('seg/s8.mp4'); t+=END
open('seg/list.txt','w').write(''.join(f"file '{os.path.basename(s)}'\n" for s in segs))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','seg/list.txt','-f','lavfi','-t',str(t),'-i','anullsrc=r=48000:cl=stereo',
    '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','19','-c:a','aac','-shortest','-movflags','+faststart','sapphire-falls-water-taxi-v1.mp4'],check=True)
print('total',t)
