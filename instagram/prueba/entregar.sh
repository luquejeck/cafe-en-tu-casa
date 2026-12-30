#!/bin/bash
# TRABAJO=<carpeta temporal> instagram/prueba/entregar.sh   → assets/img/ig/prueba/<idea>/<idea>-<arranque><estilo>.mp4 (50 videos)
# JOBS="dedica-cual-1a tres-2b …" para generar solo esos: la carpeta es dedica, krups o tres
cd "$(dirname "$0")/../.." || exit 1
mkdir -p "$TRABAJO"; todos=(); [ -z "$JOBS" ] && for i in ${IDEAS:-cual caps grano antes frena}; do mkdir -p assets/img/ig/prueba/$i; for h in 1 2 3 4 5; do for l in a b; do todos+=("$i-$h$l"); done; done; done
[ -n "$JOBS" ] && todos=($JOBS); for j in "${todos[@]}"; do mkdir -p assets/img/ig/prueba/${j%%-*}; done
for n in 0 1 2 3; do g=(); for ((k=n;k<${#todos[@]};k+=4)); do g+=("${todos[k]}"); done
 [ ${#g[@]} -gt 0 ] && ( node instagram/prueba/cuadros.cjs "$TRABAJO/mudo" "$(IFS=,; echo "${g[*]}")" ) & done; wait
export TRABAJO; printf '%s\n' "${todos[@]}" | xargs -P4 -I{} bash -c 'j={}; i=${j%%-*}; python3 instagram/prueba/sonido.py $j $TRABAJO/$j.wav && ffmpeg -v error -y -i $TRABAJO/mudo/$j.mp4 -i $TRABAJO/$j.wav -c:v copy -af loudnorm=I=-14:TP=-2:LRA=9,aresample=48000,alimiter=limit=0.75:level=disabled -c:a aac -b:a 160k -shortest -movflags +faststart assets/img/ig/prueba/$i/$j.mp4'
