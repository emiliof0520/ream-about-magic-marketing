# v2: kinetic lyrics (words pop in as sung: small lowercase + one huge bold word + glowing pink italic), over body.mp4 from build.py
import json, subprocess
S='/tmp/claude-0/-home-user/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/scratchpad'; SONG=S+'/fwt/song.wav'
W='/home/user/marketing/media-inbox/fireworks-lyric/'; HERE='/home/user/marketing/content/reels/2026-W52_fireworks-go-the-distance/'
END=30.75; M=json.load(open(W+'kin/meta.json'))
inp=['-i',W+'body.mp4','-i',SONG,'-loop','1','-t',str(END),'-i','/home/user/brand/logo/logo-transparent.png']
fc=[f"[0:v]ass={HERE}cta.ass:fontsdir=/home/user/marketing/media-inbox/paris-show/fonts[v0]"]; last='[v0]'
for k,m in enumerate(M):
    i=k+3; t=max(0,m['t']-0.05); e=m['end']
    inp+=['-loop','1','-t',str(END),'-i',m['f']]
    fc.append(f"[{i}:v]format=rgba,fade=in:st={t}:d=0.14:alpha=1,fade=out:st={e-0.12}:d=0.12:alpha=1[w{k}]")
    fc.append(f"{last}[w{k}]overlay=0:'if(lt(t,{t}+0.16),18*(1-(t-{t})/0.16),0)':enable='between(t,{t},{e})'[o{k}]"); last=f'[o{k}]'
fc.append(f"[2:v]scale=300:-1,format=rgba,fade=in:st=27.2:d=0.5:alpha=1[lg]")
fc.append(f"{last}[lg]overlay=(W-w)/2:H-h-150:enable='gte(t,27.2)',fade=out:st={END-0.35}:d=0.35[vo]")
fc.append(f"[1:a]atrim=0:{END},afade=out:st={END-0.45}:d=0.45[a]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y',*inp,'-filter_complex',';'.join(fc),'-map','[vo]','-map','[a]','-c:v','libx264','-crf','20','-maxrate','9M','-bufsize','18M','-preset','medium',
  '-c:a','aac','-b:a','192k','-t',str(END),'-movflags','+faststart',W+'fireworks-go-the-distance-v2.mp4'],check=True)
print('ok')
