#!/bin/bash
# TRABAJO=<carpeta temporal> PY=<python con numpy y scipy> bash entregar-producto.sh boton|entra|cafe
# → assets/img/ig/producto/reel-<nombre>.mp4 y su portada
cd "$(dirname "$0")" || exit 1
case $1 in boton) C=ProductoBoton N=un-boton P=0.1;; entra) C=ProductoEntra N=entra-24 P=0;; cafe) C=ProductoQueCafe N=que-cafe-es P=0.6;; *) exit 1;; esac
SAL=../../assets/img/ig/producto
npx remotion render src/index.ts $C "$TRABAJO/$1-mudo.mp4" --crf=16 --concurrency=${HILOS:-2} --log=error >/dev/null || exit 1
"$PY" sonido_producto.py "$1" "$TRABAJO/$1.wav" || exit 1
ffmpeg -v error -y -i "$TRABAJO/$1-mudo.mp4" -i "$TRABAJO/$1.wav" -map 0:v -map 1:a -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$SAL/reel-$N.mp4"
ffmpeg -v error -y -ss $P -i "$SAL/reel-$N.mp4" -frames:v 1 -q:v 2 "$SAL/reel-$N-portada.jpg"
