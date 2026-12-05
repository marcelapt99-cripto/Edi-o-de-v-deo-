#!/bin/bash
# uso: render_corte.sh trechos.json saida.mp4  (roda dentro da pasta do vídeo)
set -e
rm -rf seg && mkdir seg
python3 - "$1" > seg/lista.txt <<'PY'
import json,sys
for k,(a,b) in enumerate(json.load(open(sys.argv[1]))):
    a=round(a*30)/30; b=round(b*30)/30
    if b-a>=0.1: print(k,f"{a:.4f}",f"{b-a:.4f}")
PY
: > seg/v.txt; : > seg/a.txt
while read k a d; do
  ffmpeg -nostdin -v error -y -ss $a -i original.mov -t $d -an -vf scale=1080:1920:flags=lanczos,fps=30 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -threads 2 seg/v$k.mp4
  vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 seg/v$k.mp4)
  ffmpeg -nostdin -v error -y -ss $a -t $d -i original.mov -vn -af "afade=t=in:d=0.01,afade=t=out:st=$(python3 -c "print($d-0.01)"):d=0.01,apad,atrim=0:$vd" -ar 48000 -ac 2 seg/a$k.wav
  echo "file 'v$k.mp4'" >> seg/v.txt; echo "file 'a$k.wav'" >> seg/a.txt
done < seg/lista.txt
ffmpeg -nostdin -v error -y -f concat -i seg/v.txt -c copy seg/v_all.mp4
ffmpeg -nostdin -v error -y -f concat -i seg/a.txt -c copy seg/a_all.wav
ffmpeg -nostdin -v error -y -i seg/v_all.mp4 -i seg/a_all.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$2"
