"""Cut chosen voiceover takes tightly: no lead-in breath/silence, word tails kept,
long pauses inside a line squeezed. Usage: tight_vo.py raw_audio takes.json out.wav
takes.json = [[approx_start, approx_end], ...] (seconds, from whisper word timestamps)."""
import sys, json, subprocess, numpy as np
SR=48000; H=480  # 10 ms frames
src,takes,out=sys.argv[1],json.load(open(sys.argv[2])),sys.argv[3]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,dtype=np.float32)
db=20*np.log10(np.sqrt(np.convolve(a**2,np.ones(H)/H,'same')[::H])+1e-9)
# high-frequency (>3 kHz) energy per 10 ms frame: catches consonant bursts/hiss (j, t, k, s, ch) that are quiet overall
_b=subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','1','-ar',str(SR),'-af','highpass=f=3000,highpass=f=3000','-f','f32le','-'],capture_output=True,check=True).stdout
hp=np.frombuffer(_b,dtype=np.float32)
hf=20*np.log10(np.sqrt(np.convolve(hp**2,np.ones(H)/H,'same')[::H])+1e-9)
GAP=0.05; ON=25; OFF=32; TOL=15; SQUEEZE=25; KEEP=12  # dB below peak / frames
pieces=[]; report=[]
for tk in takes:
    s,e=tk[0],tk[1]; hard=tk[2] if len(tk)>2 else None; hstart=tk[3] if len(tk)>3 else None  # hard start: drop a leading filler word ("And...")  # optional hard end (stop before the next word in a run-on take)
    w0,w1=int((s-0.5)*100),int((e+0.5)*100); pk=db[w0:w1].max()
    # onset: first frame loud enough and sustained (3 of next 5) -> skips breaths/clicks
    i=w0
    while i<w1 and not (db[i]>pk-ON and (db[i:i+5]>pk-ON).sum()>=3): i+=1
    on=i
    hfl=np.percentile(hf[w0:w1],20)
    for b in range(i-15,i):  # consonant burst up to 150 ms before the voiced onset ("J"ust, "T"his)
        if hf[b]>hfl+20: on=b; break
    on=max(on-2,0)
    if hstart: on=int(round(hstart*100))
    # offset: from last loud frame near the end, walk forward allowing short closures (plosive t/k)
    j=int((e-0.3)*100)
    while j<w1 and db[j]>pk-OFF*1.5: j+=1  # make sure we start inside speech region
    j=int((e-0.3)*100); last=j; k=j
    while k<w1 and k-last<=TOL:
        if db[k]>pk-OFF: last=k
        k+=1
    # keep fricative/plosive tails: hiss or release bursts up to 200 ms after voicing ("quote", "parks")
    m=last; k=last
    while k<w1 and k-last<=20:  # no chaining: at most 200 ms past the last voiced frame
        if hf[k]>hfl+13: m=k
        k+=1
    off=max(last,m)+4  # +40 ms tail
    if hard: off=min(off,int(hard*100))
    # squeeze internal silences longer than SQUEEZE frames down to KEEP frames
    keep=[]; run=0; start=on
    quiet=db[on:off]<pk-30
    segs=[]; cur=on; q0=None
    for idx in range(on,off):
        if db[idx]<pk-30:
            if q0 is None: q0=idx
        else:
            if q0 is not None and idx-q0>SQUEEZE:
                segs.append((cur,q0+KEEP//2)); cur=idx-KEEP//2
            q0=None
    segs.append((cur,off))
    chunk=np.concatenate([a[x*H:y*H] for x,y in segs])
    f=int(0.008*SR); chunk=chunk.copy(); chunk[:f]*=np.linspace(0,1,f); chunk[-3*f:]*=np.linspace(1,0,3*f)
    pieces.append(chunk); report.append((on/100,off/100,len(segs)-1,len(chunk)/SR))
gap=np.zeros(int(GAP*SR),np.float32)
outa=np.concatenate(sum([[p,gap] for p in pieces],[])[:-1])
t=0; starts=[]
for p in pieces: starts.append(round(t,3)); t+=len(p)/SR+GAP
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',
  'highpass=f=80,acompressor=threshold=-24dB:ratio=3:attack=10:release=120:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=7',
  '-ar',str(SR),'-ac','2',out],input=outa.tobytes(),check=True)
json.dump({'starts':starts,'durs':[round(len(p)/SR,3) for p in pieces],'cuts':report},open(out+'.json','w'),indent=1)
for r,st in zip(report,starts): print(f"take {r[0]:.2f}-{r[1]:.2f} squeezed {r[2]} pauses -> {r[3]:.2f}s at {st:.2f}")
print('total',round(len(outa)/SR,2))
