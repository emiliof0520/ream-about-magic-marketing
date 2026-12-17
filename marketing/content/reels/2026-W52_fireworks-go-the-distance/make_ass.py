words=[(0.00,'I'),(0.38,'WILL'),(0.72,'BEAT'),(1.26,'/THE'),(2.04,'ODDS'),'|',
(3.50,'I'),(3.98,'CAN'),(4.22,'GO'),(4.82,'/THE'),(5.06,'DISTANCE'),'|',
(6.08,'I'),(6.34,'WILL'),(6.52,'FACE'),(7.00,'/THE'),(7.46,'WORLD'),'|',
(9.10,'FEARLESS,'),(10.00,'/PROUD'),(10.32,'AND'),(10.66,'/STRONG'),'|',
(11.62,'I'),(11.86,'WILL'),(12.04,'PLEASE'),(12.56,'/THE'),(13.02,'GODS'),'|',
(14.70,'I'),(15.16,'CAN'),(15.52,'GO'),(15.92,'/THE'),(16.18,'DISTANCE'),'|',
(17.22,'TILL'),(17.38,'I'),(18.06,'FIND'),(18.48,'/MY'),(18.94,'HERO\'S'),(19.84,'/WELCOME'),'|',
(20.50,'RIGHT'),(21.50,'WHERE'),(23.00,'/I'),(25.00,'BELONG')]
ends=[3.30,5.95,8.90,11.45,14.55,17.10,20.40,30.75]  # when each line leaves; word fill of last word ends
fillend=[3.06,5.58,8.16,11.08,13.90,16.74,20.06,26.6]
lines=[[]];
for w in words:
    if w=='|': lines.append([])
    else: lines[-1].append(w)
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h}:{m:02d}:{s:05.2f}"
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Lyric,Poppins,178,&H00B07BF0,&H00FFFFFF,&H00221A2A,&H96000000,1,0,0,0,100,100,2,0,1,11,8,5,50,50,0,1
Style: CTA,Poppins,60,&H00FFFFFF,&H00FFFFFF,&H00221A2A,&H96000000,1,0,0,0,100,100,4,0,1,5,3,2,50,50,470,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out=[]
prev_end=0.0
for li,ln in enumerate(lines):
    start=max(prev_end, ln[0][0]-0.18) if li else 0.0
    txt="{\\pos(540,860)\\fad(120,120)\\fscx90\\fscy90\\t(0,160,\\fscx100\\fscy100)}"
    lead=round((ln[0][0]-start)*100)
    if lead>0: txt+=f"{{\\k{lead}}}"
    for j,(t,w) in enumerate(ln):
        nxt=ln[j+1][0] if j+1<len(ln) else fillend[li]
        dur=max(1,round((nxt-t)*100))
        brk=w.startswith('/'); w=w.lstrip('/')
        txt+=("\\N" if brk else (" " if j else ""))+f"{{\\kf{dur}}}{w}"
    out.append(f"Dialogue: 0,{ts(start)},{ts(ends[li])},Lyric,,0,0,0,,{txt}")
    prev_end=ends[li]
out.append("Dialogue: 1,0:00:27.40,0:00:30.75,CTA,,0,0,0,,{\\fad(400,0)}COMMENT \"QUOTE\" FOR A FREE TRIP QUOTE")
open('lyrics.ass','w').write(hdr+"\n".join(out)+"\n")
print("\n".join(out))
