#!/bin/bash
# versão HDR (mantém cor original do iPhone, HLG bt2020) — uso: juntar_hdr.sh trechos.txt saida.mp4   (linhas: arquivo inicio fim) - roda dentro da pasta do vídeo
set -e
rm -rf seg && mkdir seg; : > seg/v.txt; : > seg/a.txt; k=0
while read src a b; do
  [ -z "$src" ] && continue
  d=$(python3 -c "print(round($b-$a,3))")
  ffmpeg -nostdin -v error -y -ss $a -t $d -i $src -an -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx265 -crf ${CRF:-18} -preset fast -pix_fmt yuv420p10le -color_primaries bt2020 -color_trc arib-std-b67 -colorspace bt2020nc -color_range tv -x265-params "colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error" -tag:v hvc1 -threads 4 seg/v$k.mp4
  vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 seg/v$k.mp4)
  ffmpeg -nostdin -v error -y -ss $a -t $d -i $src -vn -af "afade=t=in:d=0.015,afade=t=out:st=$(python3 -c "print($d-0.015)"):d=0.015,apad,atrim=0:$vd" -ar 48000 -ac 2 seg/a$k.wav
  echo "file 'v$k.mp4'" >> seg/v.txt; echo "file 'a$k.wav'" >> seg/a.txt; echo "$k $src $a $b $vd" >> seg/lista.txt; k=$((k+1))
done < "$1"
ffmpeg -nostdin -v error -y -f concat -i seg/v.txt -c copy seg/v_all.mp4
ffmpeg -nostdin -v error -y -f concat -i seg/a.txt -c copy seg/a_all.wav
ffmpeg -nostdin -v error -y -i seg/v_all.mp4 -i seg/a_all.wav -map 0:v -map 1:a -c:v copy -tag:v hvc1 -c:a aac -b:a 192k -movflags +faststart "$2"
