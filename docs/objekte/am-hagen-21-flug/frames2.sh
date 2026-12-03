#!/bin/bash
# frames2.sh clip.mp4 outdir -> d 1280x720, m 608x1080 (Mitte), 7 Bilder/s
v=$1; o=$2; cx=${3:-0.5}   # cx: Lage des Hochkant-Ausschnitts (0 links, 0.5 Mitte, 1 rechts)
mkdir -p $o/d $o/m; rm -f $o/d/*.webp $o/m/*.webp
ffmpeg -v error -i "$v" -vf "fps=7,scale=1280:-2:flags=lanczos" -c:v libwebp -quality 54 -compression_level 6 $o/d/%04d.webp
ffmpeg -v error -i "$v" -vf "fps=7,crop=ih*9/16:ih:(iw-ih*9/16)*$cx:0,scale=608:1080:flags=lanczos" -c:v libwebp -quality 52 -compression_level 6 $o/m/%04d.webp
