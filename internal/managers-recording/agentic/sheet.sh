#!/usr/bin/env bash
# sheet.sh VIDEO t1 t2 ... -> videos/sheet-VIDEO.png (4 columns, timestamps burned in)
v=$1; shift; d=/c/Users/Welcome/Documents/taskflow-agentic/videos; tmp=$(mktemp -d); i=0
for t in "$@"; do
  ffmpeg -hide_banner -loglevel error -y -ss $t -i $d/$v.mkv -frames:v 1 -vf "scale=480:-1,drawtext=fontfile='C\:/Windows/Fonts/segoeui.ttf':text='$t':fontcolor=yellow:fontsize=28:box=1:boxcolor=black:x=6:y=6" $tmp/$(printf %03d $i).png; i=$((i+1))
done
while [ $((i%4)) -ne 0 ]; do ffmpeg -hide_banner -loglevel error -y -f lavfi -i color=black:s=480x270 -frames:v 1 $tmp/$(printf %03d $i).png; i=$((i+1)); done
ffmpeg -hide_banner -loglevel error -y -framerate 1 -i $tmp/%03d.png -vf tile=4x$((i/4)) -frames:v 1 $d/sheet-$v.png; rm -rf $tmp; echo $d/sheet-$v.png
