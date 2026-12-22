#!/bin/bash
# TRABAJO=<carpeta temporal> PY=<python con numpy y scipy> bash entregar-serie.sh S4 del-grano-a-la-taza [voz.mp3 cuadro]
# → assets/img/ig/serie-3d/NN-nombre.mp4 y su portada; después revisa medidas y volumen
cd "$(dirname "$0")" || exit 1
SAL=../../assets/img/ig/serie-3d; mkdir -p $SAL; O=$SAL/$(printf %02d ${1#S})-$2
npx remotion render src/index.ts $1 "$TRABAJO/$1-mudo.mp4" --crf=16 --concurrency=${HILOS:-2} --log=error >/dev/null || exit 1
"$PY" sonido_serie.py $1 "$TRABAJO/$1.wav" $3 $4 || exit 1
ffmpeg -v error -y -i "$TRABAJO/$1-mudo.mp4" -i "$TRABAJO/$1.wav" -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart $O.mp4
ffmpeg -v error -y -ss ${PORTADA:-0} -i $O.mp4 -frames:v 1 -q:v 2 $O-portada.jpg
echo "$O $(ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $O.mp4 | tr '\n' ' ') $(ffmpeg -hide_banner -i $O.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' | tail -2 | tr -s ' \n' ' ')"
