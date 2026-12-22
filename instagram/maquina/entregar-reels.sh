#!/bin/bash
# TRABAJO=<carpeta temporal> PY=<python con numpy y scipy> instagram/maquina/entregar-reels.sh
# → assets/img/ig/producto/reel-<boton|recorrido|cinco>.mp4 y su portada
cd "$(dirname "$0")/../.." || exit 1
SAL=assets/img/ig/producto
uno() {
  local v=$1 seg=$2 d="$TRABAJO/cuadros-$1"
  node instagram/maquina/reels.cjs "$v" "$d" && "$PY" instagram/maquina/sonido_reels.py "$v" "$TRABAJO/$v.wav" || return 1
  ffmpeg -v error -y -framerate 30 -i "$d/%04d.jpg" -i "$TRABAJO/$v.wav" -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 \
    -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "$SAL/reel-$v.mp4"
  ffmpeg -v error -y -ss "$seg" -i "$SAL/reel-$v.mp4" -frames:v 1 -q:v 2 "$SAL/reel-$v-portada.jpg"
}
# sin argumentos hace los tres; con un nombre, solo ese
if [ -n "$1" ]; then uno "$1" 1.2; else uno boton 1.5 & uno recorrido 1.2 & uno cinco 1.2 & wait; fi
