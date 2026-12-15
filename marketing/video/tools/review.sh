#!/bin/bash
# contact sheet: one frame per second
in=$1; out=$2
ffmpeg -loglevel error -y -i "$in" -vf "fps=1,scale=480:-2,tile=5x2" -frames:v 1 "$out"
