#!/bin/bash
# uso: rebobinar.sh corte.mp4 rebobinar.wav saida.mp4  (roda na pasta do vídeo; usa seg/v_all.mp4 e seg/a_all.wav)
set -e
N=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1")
K=$(python3 -c "print(max(1,round($N/45)))")
ffmpeg -nostdin -v error -y -i "$1" -an -vf "select='not(mod(n\,$K))',reverse,setpts=N/30/TB,fps=30" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -r 30 -threads 2 seg_intro_v.mp4
vd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 seg_intro_v.mp4)
ffmpeg -nostdin -v error -y -i "$2" -af "apad,atrim=0:$vd,aresample=48000" -ac 2 intro_a.wav
ffmpeg -nostdin -v error -y -i seg/a_all.wav -af "highpass=f=70,acompressor=threshold=-30dB:ratio=3:attack=5:release=120:makeup=4,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -ac 2 main_a.wav
printf "file 'seg_intro_v.mp4'\nfile 'seg/v_all.mp4'\n" > vlist.txt; printf "file 'intro_a.wav'\nfile 'main_a.wav'\n" > alist.txt
ffmpeg -nostdin -v error -y -f concat -i vlist.txt -c copy v_final.mp4
ffmpeg -nostdin -v error -y -f concat -i alist.txt -c pcm_s16le a_final.wav
ffmpeg -nostdin -v error -y -i v_final.mp4 -i a_final.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
echo "intro $vd s (1 quadro a cada $K)"
