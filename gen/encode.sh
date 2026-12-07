#!/bin/bash
# Assemble video.mp4 from gen/render_frames.py output + original ambient audio.
# Video: 720x1280 vertical, 24 fps, 45 s, H.264 (libx264 crf 20, yuv420p).
# Audio: original slow pad chord synthesized with ffmpeg aevalsrc
# (layered sines at 110 / 164.81 / 220 / 277.18 / 329.63 Hz, slow tremolo;
# no borrowed music).
set -euo pipefail
cd "$(dirname "$0")/.."

ffmpeg -v error -y -framerate 24 -i frames/frame_%04d.png \
  -f lavfi -i "aevalsrc='0.22*sin(2*PI*110*t)*(0.75+0.25*sin(2*PI*0.07*t))+0.16*sin(2*PI*164.81*t)*(0.75+0.25*sin(2*PI*0.09*t+1))+0.14*sin(2*PI*220*t)*(0.75+0.25*sin(2*PI*0.05*t+2))+0.10*sin(2*PI*277.18*t)*(0.75+0.25*sin(2*PI*0.11*t+3))+0.08*sin(2*PI*329.63*t)*(0.75+0.25*sin(2*PI*0.06*t+4))':d=45" \
  -map 0:v -map 1:a -c:v libx264 -crf 20 -pix_fmt yuv420p -r 24 \
  -c:a aac -b:a 128k -shortest -movflags +faststart video.mp4

ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=codec_type,codec_name,width,height \
  -of default=noprint_wrappers=1 video.mp4
ls -la video.mp4
