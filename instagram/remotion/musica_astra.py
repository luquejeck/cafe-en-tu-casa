"""Música del reel de prueba editorial (src/Astra.tsx). Más calma que los reels "lista":
pad y campanas, bombo a medio tiempo y efectos en los mismos cuadros que la imagen.
Uso: python3 instagram/remotion/musica_astra.py video_mudo.mp4 salida.mp4   (todo sintetizado, sin derechos)"""
import os, sys, subprocess, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from musica2 import Mezcla, poner, FX, FXG, guardar, barrido_lp, impacto

F = lambda c: c / 30
PROG = [(['D4', 'F#4', 'A4', 'C#5'], 'D2'), (['B3', 'D4', 'F#4', 'A4'], 'B1'), (['G3', 'B3', 'D4', 'F#4'], 'G1'), (['A3', 'C#4', 'E4', 'G4'], 'A1')]
GANCHO = [[(0, 'F#5', 4), (6, 'A5', 2), (8, 'C#6', 6)], [(0, 'B5', 4), (6, 'A5', 2), (8, 'F#5', 6)],
          [(0, 'D5', 4), (6, 'F#5', 2), (8, 'B5', 6)], [(0, 'A5', 4), (6, 'G5', 2), (8, 'E5', 6)]]

def tema(dur):
    m = Mezcla(dur)
    m.armonia(0, dur, PROG, modo='pad', bajo_on=False, g=.9)
    m.melodia(0, dur, GANCHO, inst='campana', g=.75)
    m.armonia(F(90), F(470), PROG, patron=(0, 6, 10), g=.45, bajo_patron=(0, 10))
    m.bateria(F(90), F(470), medio=True, clap_on=True, abierto=False)
    m.armonia(F(470), dur, PROG, patron=(0, 6, 10), g=.4, bajo_patron=(0,))
    m.bateria(F(470), dur, medio=True, clap_on=False, abierto=False)
    fx = [(F(86), 'whoosh'), (F(206), 'whoosh'), (F(298), 'whoosh'), (F(436), 'brillo'), (F(464), 'whoosh'), (F(482), 'brillo')]
    fx += [(F(330 + k * 15), 'pop') for k in range(7)]
    for t, n in fx: poner(m.fx, FX[n](), t, FXG.get(n, 1) * (.45 if n == 'pop' else .7))
    poner(m.fx, impacto(), F(436), .35)
    # entra filtrado y se abre en el cuadro 90 (aparece el mosaico)
    return m.render(lambda x: barrido_lp(x, lambda s: 1200 + 16000 * min(1, max(0, (s - 1.5) / 1.5)) ** 2))

def main(entrada, salida):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', entrada], capture_output=True, text=True).stdout)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); guardar(tema(dur), wav)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', entrada, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'slow',
                        '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
    print('listo', salida)

if __name__ == '__main__':
    main(*sys.argv[1:3])
