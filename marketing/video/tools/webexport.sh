#!/bin/bash
# usage: webexport.sh in.mp4 out_basename start duration [width=960]
in=$1; out=$2; ss=$3; t=$4; w=${5:-1280}
ffmpeg -loglevel error -y -ss "$ss" -t "$t" -i "$in" -an -vf "scale=${w}:-2:flags=lanczos,fps=24" \
  -c:v libx264 -profile:v high -level 4.0 -crf 22 -preset slow -pix_fmt yuv420p -movflags +faststart "$out.mp4"
ffmpeg -loglevel error -y -ss 0.2 -i "$out.mp4" -frames:v 1 -q:v 3 "$out.jpg"
ls -la "$out.mp4" "$out.jpg" | awk '{print $5, $9}'
