set -e
D=/tmp/claude-0/-home-user/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/scratchpad/fopcut
SRC=/home/user/marketing/media-inbox/flight-of-passage/DJI_20260913184306_0685_D.mp4
G="curves=master='0/0 0.25/0.20 0.5/0.55 0.75/0.85 1/1',eq=brightness=0.04:saturation=1.6:gamma=1.1,unsharp=5:5:0.6"
i=0
for seg in "130.6 1.5" "47.4 1.5" "91.4 1.5" "24.0 1.4" "172.0 1.4" "207.6 1.5" "248.0 2.6"; do
 set -- $seg
 ffmpeg -v error -y -ss $1 -t $2 -i $SRC -vf "crop=1215:2160:1312:0,scale=1080:1920:flags=lanczos,$G,fps=30,format=yuv420p" -an -c:v libx264 -preset fast -crf 16 $D/s$i.mp4
 echo "seg $i done"; i=$((i+1))
done
ffmpeg -v error -y -loop 1 -t 1.6 -i /home/user/marketing/media-inbox/flight-of-passage/endcard.png -vf "fps=30,format=yuv420p" -c:v libx264 -preset fast -crf 16 $D/s7.mp4
printf "file 's%d.mp4'\n" 0 1 2 3 4 5 6 7 > $D/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/list.txt -c copy $D/body.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/body.mp4)
# a: 0-2.9s, b: 3.0-6.0s, c: last clip (8.4-11.0)
ffmpeg -v error -y -i $D/body.mp4 -i $D/ov_a.png -i $D/ov_b.png -i $D/ov_c.png -f lavfi -t $DUR -i anullsrc=r=48000:cl=stereo \
 -filter_complex "[0][1]overlay=enable='between(t,0,2.9)'[x];[x][2]overlay=enable='between(t,3.0,6.2)'[y];[y][3]overlay=enable='between(t,8.6,11.2)'[v]" \
 -map "[v]" -map 4:a -c:v libx264 -preset medium -crf 18 -c:a aac -shortest -movflags +faststart /home/user/marketing/content/reels/flight-of-passage-v3-fullscreen-12s.mp4
echo "DONE $DUR"
