#!/bin/bash
# entregar.sh v1 nombre portada_seg : sonido + composición + unión
B=${TRABAJO:?carpeta de trabajo}; P=$B/bl/bin/python; S=../../assets/img/ig/reels-3d; mkdir -p $S
$P sonido3d.py $1 $B/$1.wav & $P componer.py $1 $B/r/$1 $B/$1_mudo.mp4 || exit 1; wait
ffmpeg -nostdin -v error -y -i $B/$1_mudo.mp4 -i $B/$1.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart $S/$2.mp4
ffmpeg -nostdin -v error -y -ss $3 -i $S/$2.mp4 -frames:v 1 -q:v 2 $S/$2-portada.jpg; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $S/$2.mp4; ls -la $S/$2.mp4
