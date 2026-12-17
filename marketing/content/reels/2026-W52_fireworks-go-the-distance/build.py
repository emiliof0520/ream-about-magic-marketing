# Fireworks lyric TikTok ("Go the Distance" sound). Footage: Disneyland Paris, Disney Tales of Magic (Emilio's own clips).
import subprocess, os, sys
S='/tmp/claude-0/-home-user/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/scratchpad'
RAW=S+'/fw/raw/'; SONG=S+'/fwt/song.wav'
W='/home/user/marketing/media-inbox/fireworks-lyric/'
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
END=30.75
# cut points sit on sung word starts
cuts=[0.0,2.04,3.50,5.06,6.08,7.46,9.10,10.00,11.62,13.02,14.70,16.18,17.22,18.94,20.50,21.50,23.00,25.00,28.40,END]
shots=[('DV061',3.0),('DV059',105.0),('DV061',202.0),('DV061',206.0),('PV101',70.0),('DV062',241.0),
 ('PV058',138.0),('PV058',141.0),('DV062',244.0),('DV062',246.0),('DV062',251.0),('PV105',134.5),
 ('DV061',263.0),('DV061',266.0),('DV062',262.0),('PV105',157.5),('DV062',263.0),('DV062',265.0),('PV105',158.3)]
assert len(shots)==len(cuts)-1
os.makedirs(W+'seg',exist_ok=True)
only=[] if sys.argv[1:]==['final'] else ([int(x) for x in sys.argv[1:]] or range(len(shots)))
for i in only:
    c,s=shots[i]
    n=round(cuts[i+1]*30)-round(cuts[i]*30)
    grade="curves=master='0/0 0.12/0.08 0.5/0.52 0.85/0.9 1/1',eq=contrast=1.05:saturation=1.15"
    if c.startswith('PV'): grade="eq=gamma=1.15:brightness=0.02,"+grade
    vf=f"scale=1146:2038:flags=lanczos,crop=1080:1920,fps=30,{grade},vignette=PI/5,trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p"
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(s),'-t',str(n/30+0.3),'-i',RAW+c+'.mov','-an','-vf',vf,'-r','30','-c:v','libx264','-crf','16','-preset','fast',W+f'seg/{i:02d}.mp4'],check=True)
    print(i,c,s,n,flush=True)
open(W+'list.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(shots))))
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i',W+'list.txt','-c','copy',W+'body.mp4'],check=True,cwd=W)
logo='/home/user/brand/logo/logo-transparent.png'
fc=(f"[0:v]ass={HERE}lyrics.ass:fontsdir=/home/user/marketing/media-inbox/paris-show/fonts[v];"
    f"[2:v]scale=300:-1,format=rgba,fade=in:st=27.2:d=0.5:alpha=1[lg];[v][lg]overlay=(W-w)/2:H-h-150:enable='gte(t,27.2)',fade=out:st={END-0.35}:d=0.35[vo];"
    f"[1:a]atrim=0:{END},afade=out:st={END-0.45}:d=0.45[a]")
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',W+'body.mp4','-i',SONG,'-loop','1','-t',str(END),'-i',logo,'-filter_complex',fc,
  '-map','[vo]','-map','[a]','-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-t',str(END),'-movflags','+faststart',W+'fireworks-go-the-distance.mp4'],check=True)
print('done')
