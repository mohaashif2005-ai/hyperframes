#!/bin/bash
# Mux per-segment VO (loudnorm) over music beds, then concat to master.
set -e
cd /home/user/hyperframes/chola-machine/build
FF=/tmp/asfiled-tools/node_modules/@ffmpeg-installer/linux-x64/ffmpeg
FP=/tmp/asfiled-tools/node_modules/@ffprobe-installer/linux-x64/ffprobe
BED0=../../tamil-channel-styles/assets/audio/dark_pad.wav
BED1=../../tamil-channel-styles/assets/audio/water.wav
BED2=../../tamil-channel-styles/assets/audio/pulse.wav
declare -A BED=( [seg0_coldopen]=$BED0 [seg1_ch1]=$BED1 [seg2_ch2]=$BED2 [seg3_ch3]=$BED0 [seg4_ch4]=$BED0 )
for seg in seg0_coldopen seg1_ch1 seg2_ch2 seg3_ch3 seg4_ch4; do
  DUR=$($FP -v error -show_entries format=duration -of csv=p=0 renders/$seg.mp4)
  echo "=== MUX $seg (video ${DUR}s, bed ${BED[$seg]}) ==="
  $FF -y -v error -i renders/$seg.mp4 -i audio/${seg:0:4}_vo.mp3 -stream_loop -1 -i ${BED[$seg]} \
    -filter_complex "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,apad=whole_dur=$DUR[vo];[2:a]atrim=0:$DUR,volume=0.11,afade=t=in:st=0:d=1.2,afade=t=out:st=$(echo "$DUR-2" | bc):d=2[bed];[vo][bed]amix=inputs=2:duration=first:dropout_transition=0:normalize=0[aout]" \
    -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 160k -ar 48000 renders/${seg}_final.mp4
done
printf "file '%s'\n" renders/seg0_coldopen_final.mp4 renders/seg1_ch1_final.mp4 renders/seg2_ch2_final.mp4 renders/seg3_ch3_final.mp4 renders/seg4_ch4_final.mp4 > renders/concat_list.txt
$FF -y -v error -f concat -safe 0 -i renders/concat_list.txt -c copy renders/chola_machine_master.mp4
echo "=== MASTER ==="
$FP -v error -show_entries stream=codec_name,width,height -show_entries format=duration,size -of default=noprint_wrappers=1 renders/chola_machine_master.mp4
$FF -i renders/chola_machine_master.mp4 -af volumedetect -f null /dev/null 2>&1 | grep -E "mean_volume|max_volume"
