# BLT v3: body3.mp4 + VO + kinetic captions (fireworks v2 style) + logo at the end
import json, subprocess
H='/home/user/marketing/content/reels/2026-W51_bay-lake-tower-villa/'
END=25.16; M=json.load(open(H+'kin3/meta.json'))
inp=['-i',H+'body3.mp4','-i',H+'vo_tight.wav','-loop','1','-t',str(END),'-i','/home/user/brand/logo/logo-transparent.png','-loop','1','-t',str(END),'-i',H+'shade.png']
fc=["[0:v][3:v]overlay=0:0[v0]"]; last='[v0]'
for k,m in enumerate(M):
    i=k+4; t=max(0,m['t']-0.05); e=min(m['end'],END)
    inp+=['-loop','1','-t',str(END),'-i',m['f']]
    fc.append(f"[{i}:v]format=rgba,fade=in:st={t}:d=0.14:alpha=1,fade=out:st={e-0.12}:d=0.12:alpha=1[w{k}]")
    fc.append(f"{last}[w{k}]overlay=0:'if(lt(t,{t}+0.16),18*(1-(t-{t})/0.16),0)':enable='between(t,{t},{e})'[o{k}]"); last=f'[o{k}]'
fc.append("[2:v]scale=300:-1,format=rgba,fade=in:st=23.4:d=0.4:alpha=1[lg]")
fc.append(f"{last}[lg]overlay=(W-w)/2:H-h-170:enable='gte(t,23.4)',fade=out:st={END-0.3}:d=0.3[vo]")
fc.append(f"[1:a]apad,atrim=0:{END},aresample=48000[a]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[vo]','-map','[a]','-c:v','libx264','-crf','19','-maxrate','9M','-bufsize','18M','-preset','medium',
  '-c:a','aac','-b:a','192k','-ac','2','-t',str(END),'-movflags','+faststart',H+'blt-villa-tour-v3.mp4'],check=True)
print('ok')
