#!/bin/bash
# Bay Lake Tower villa reel v2 — new house style (Inter Tight/Gaegu overlays, bright grade, paper end card). Silent; re-timed to Emilio's VO later.
set -e
R=$(cd "$(dirname "$0")" && pwd); D=/home/user/marketing/media-inbox/bay-lake-tower; S=$R/seg2; mkdir -p $S; cd $S
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
G="eq=brightness=0.03:saturation=1.22:gamma=1.06,unsharp=5:5:0.4"
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,$G,fps=30,setsar=1,format=yuv420p"
seg(){ pre=""; [ "$6" = hdr ] && pre="$TM"
 ffmpeg -nostdin -y -loglevel error -ss $3 -t $4 -i $2 -loop 1 -t $4 -i $R/ov$5.png -filter_complex "[0]$pre$V[v];[1]format=rgba,fade=in:st=0:d=0.18:alpha=1[o];[v][o]overlay=shortest=1,format=yuv420p" -an -c:v libx264 -crf 17 -r 30 s$1.mp4; }
seg 1 "$(ls $D/blt-03*.mp4)" 6.5 3.6 1
seg 2 "$(ls $D/blt-02*.mp4)" 0.5 3.6 2 hdr
seg 3 "$(ls $D/blt-01*.mp4)" 1.2 3.0 3 hdr
seg 4 "$(ls $D/blt-07*.mp4)" 3.0 2.5 4
seg 5 "$(ls $D/blt-05*.mp4)" 0.0 2.8 5 hdr
seg 6 "$(ls $D/blt-07*.mp4)" 11.0 2.8 6
f=105; ffmpeg -nostdin -y -loglevel error -loop 1 -i /home/user/marketing/photos/blt-balcony-view-mk-castle-monorail.jpg -loop 1 -i $R/ov7.png -filter_complex "[0]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1.25-0.2*on/$f':x='iw*0.56-(iw/zoom/2)':y='ih*0.30-(ih/zoom/2)':d=$f:s=1080x1920:fps=30,$G,format=yuv420p[v];[1]format=rgba,fade=in:st=0:d=0.2:alpha=1[a];[v][a]overlay=shortest=1,format=yuv420p" -frames:v $f -c:v libx264 -crf 17 s7.mp4
ffmpeg -nostdin -y -loglevel error -loop 1 -t 2.8 -i $R/ov8.png -vf "scale=1080:1920,fps=30,format=yuv420p,fade=t=in:st=0:d=0.2" -c:v libx264 -crf 17 s8.mp4
for i in 1 2 3 4 5 6 7 8; do echo "file s$i.mp4"; done > l.txt
ffmpeg -nostdin -y -loglevel error -f concat -i l.txt -f lavfi -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a -shortest -c:v libx264 -preset slow -b:v 4500k -maxrate 5200k -bufsize 9000k -pix_fmt yuv420p -c:a aac -movflags +faststart $R/blt-villa-tour-v2.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/blt-villa-tour-v2.mp4
