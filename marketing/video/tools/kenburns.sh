#!/bin/bash
# Slow, smooth camera move over a REAL product photo (no AI, no drift).
# usage: kenburns.sh in.jpg out.mp4 W H [zoom_end=1.12] [secs=6] [pan: c|l|r|u|d]
in=$1; out=$2; W=$3; H=$4; Z=${5:-1.12}; T=${6:-6}; P=${7:-c}; FPS=30; N=$((T*FPS))
# upscale 4x first so zoompan's integer crop doesn't jitter
case $P in
 c) X="iw/2-(iw/zoom/2)"; Y="ih/2-(ih/zoom/2)";;
 l) X="(iw-iw/zoom)*(1-on/$N)"; Y="ih/2-(ih/zoom/2)";;
 r) X="(iw-iw/zoom)*(on/$N)"; Y="ih/2-(ih/zoom/2)";;
 u) X="iw/2-(iw/zoom/2)"; Y="(ih-ih/zoom)*(1-on/$N)";;
 d) X="iw/2-(iw/zoom/2)"; Y="(ih-ih/zoom)*(on/$N)";;
esac
ffmpeg -loglevel error -y -loop 1 -i "$in" -vf "scale=${W}*4:${H}*4:force_original_aspect_ratio=increase,crop=${W}*4:${H}*4,zoompan=z='1+($Z-1)*(1-cos(PI*on/$N))/2':x='$X':y='$Y':d=$N:s=${W}x${H}:fps=$FPS,format=yuv420p" -frames:v $N -c:v libx264 -crf 20 -preset medium -movflags +faststart "$out"
