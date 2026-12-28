#!/bin/bash
# frames2.sh clip.mp4 outdir -> d 1280x720, m 768x960 (4:5, Marvin 04.12.: am Handy mehr von der Wohnung zeigen), 7 Bilder/s (4. Wert: andere Bildrate)
v=$1; o=$2; cx=${3:-0.5}; fps=${4:-7}   # cx: Lage des Hochkant-Ausschnitts (0 links, 0.5 Mitte, 1 rechts)
mkdir -p $o/d $o/m; rm -f $o/d/*.webp $o/m/*.webp
ffmpeg -v error -i "$v" -vf "fps=$fps,scale=1280:-2:flags=lanczos" -c:v libwebp -quality 54 -compression_level 6 $o/d/%04d.webp
ffmpeg -v error -i "$v" -vf "fps=$fps,crop=ih*4/5:ih:(iw-ih*4/5)*$cx:0,scale=768:960:flags=lanczos" -c:v libwebp -quality 52 -compression_level 6 $o/m/%04d.webp
