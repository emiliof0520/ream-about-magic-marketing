set -e
N=/tmp/claude-0/-home-user/87c828e5-1dd6-51e3-a29e-e2f82c0fb8ed/scratchpad/nbc
G="eq=saturation=1.18:contrast=1.04:gamma=1.03,unsharp=5:5:0.5"
i=0
for seg in "DV004 0.3 1.6" "DV014 0.2 1.6" "DV012 0.8 1.6" "DV003 1.2 2.6" "DV009 0.2 1.6" "DV006 0.4 1.0" "DV007 1.4 1.8" "DV008 4.6 1.8" "DV013 0.2 1.2" "DV051 0.4 2.0"; do
 set -- $seg
 ffmpeg -v error -y -ss $2 -t $3 -i $N/$1.mp4 -vf "scale=1080:1920:flags=lanczos,$G,fps=30,format=yuv420p" -an -c:v libx264 -preset fast -crf 16 $N/s$i.mp4
 i=$((i+1))
done
ffmpeg -v error -y -loop 1 -t 1.8 -i $N/endcard.png -vf "scale=1080:1920,fps=30,format=yuv420p" -c:v libx264 -preset fast -crf 16 $N/s10.mp4
printf "file 's%d.mp4'\n" 0 1 2 3 4 5 6 7 8 9 10 > $N/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $N/list.txt -c copy $N/body.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $N/body.mp4)
ffmpeg -v error -y -i $N/body.mp4 -i $N/ov_a.png -i $N/ov_b.png -i $N/ov_d.png -i $N/ov_c.png -f lavfi -t $DUR -i anullsrc=r=48000:cl=stereo  -filter_complex "[0][1]overlay=enable='between(t,0,3.1)'[x];[x][2]overlay=enable='between(t,3.3,7.3)'[y];[y][3]overlay=enable='between(t,7.45,8.95)'[z];[z][4]overlay=enable='between(t,14.9,16.75)'[v]"  -map "[v]" -map 5:a -c:v libx264 -preset medium -crf 18 -c:a aac -shortest -movflags +faststart /home/user/marketing/content/reels/newport-bay-club-room-tour-v1.mp4
echo "DONE $DUR"
