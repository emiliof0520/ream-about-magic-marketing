#!/bin/bash
# BLT villa reel v3: Emilio's VO (vo_tight.wav) + kinetic captions (compose_v3.py). Shots timed to VO lines.
set -e
R=$(cd "$(dirname "$0")" && pwd); D=/home/user/marketing/media-inbox/bay-lake-tower; S=$R/seg3; mkdir -p $S; cd $S
TM="zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,"
G="eq=brightness=0.03:saturation=1.22:gamma=1.06,unsharp=5:5:0.4"
V="scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,$G,fps=30,setsar=1,format=yuv420p"
# seg n file start dur [hdr] [speed]
seg(){ pre=""; [ "$5" = hdr ] && pre="$TM"; sp=${6:-1}; src=$(python3 -c "print(round($4*$sp,3))")
 ffmpeg -nostdin -y -loglevel error -ss $3 -t $src -i $2 -vf "${pre}setpts=PTS/$sp,$V" -an -c:v libx264 -crf 17 -r 30 -t $4 s$1.mp4; }
seg 1 "$(ls $D/blt-03*.mp4)" 6.5 2.72
seg 2 "$(ls $D/blt-02*.mp4)" 0.5 2.38 hdr
seg 3 "$(ls $D/blt-01*.mp4)" 1.2 1.83 hdr
seg 4 "$(ls $D/blt-05*.mp4)" 0.0 1.26 hdr
seg 5 "$(ls $D/blt-07*.mp4)" 11.0 1.98
seg 6 "$(ls $D/blt-06*.mp4)" 13.0 1.43
seg 7 "$(ls $D/blt-04*.mp4)" 0.0 2.78 sdr 0.5
f=80; ffmpeg -nostdin -y -loglevel error -loop 1 -i /home/user/marketing/photos/blt-balcony-view-mk-castle-monorail.jpg -vf "scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1.25-0.15*on/$f':x='iw*0.56-(iw/zoom/2)':y='ih*0.30-(ih/zoom/2)':d=$f:s=1080x1920:fps=30,$G,format=yuv420p" -frames:v $f -c:v libx264 -crf 17 s8.mp4
seg 9 "$(ls $D/blt-03*.mp4)" 0.5 3.56
seg 10 "$(ls $D/blt-02*.mp4)" 5.0 4.69 hdr
for i in 1 2 3 4 5 6 7 8 9 10; do echo "file s$i.mp4"; done > l.txt
ffmpeg -nostdin -y -loglevel error -f concat -i l.txt -c:v libx264 -crf 17 $R/body3.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 $R/body3.mp4
