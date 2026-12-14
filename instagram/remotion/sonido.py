"""Banda sonora del reel de Remotion: música funk (instagram/musica.py) + efectos sintetizados.
Uso: python3 instagram/remotion/sonido.py video_mudo.mp4 salida.mp4
Los momentos de cada efecto están en EFECTOS (segundos), sacados de src/LaCuenta.tsx."""
import os, sys, subprocess, tempfile
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reels-dic', 'musica-opciones'))
import musica, opciones
SR = musica.SR
rng = np.random.default_rng(7)

def whoosh(d=.45, sube=True):
    n = int(d * SR); t = np.arange(n) / SR
    ruido = rng.standard_normal(n)
    env = np.sin(np.pi * t / d) ** 2
    # barrido de filtro: mezcla de pasabajos con corte que se mueve
    bajo, alto = musica.pasabajos(ruido, 900), musica.pasabajos(ruido, 6000)
    m = t / d if sube else 1 - t / d
    return (bajo * (1 - m) + alto * m) * env * .5

def pop():
    n = int(.12 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 35) * .5

def golpe():  # sello que cae: golpe grave + chasquido
    n = int(.35 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 70 * t) * np.exp(-t * 14) * .9 + musica.pasabajos(rng.standard_normal(n), 2500) * np.exp(-t * 50) * .5)

def tic():
    n = int(.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 180) * .18

def brillo():  # destello al aparecer la Magnifica
    n = int(1.2 * SR); t = np.arange(n) / SR
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3.5) * a for f, a in ((1568, .25), (2093, .2), (2637, .16), (3136, .12))) * np.minimum(1, t * 40)

EFECTOS = (
    [(c, whoosh()) for c in (2.68, 5.22, 7.88, 12.35, 15.82)]
    + [(t, golpe()) for t in (1.47, 7.0, 10.07, 18.27)]
    + [(t, pop()) for t in (.2, 3.4, 4.27, 6.27, 11.6, 14.4, 14.8, 17.07, 17.2, 17.33, 17.47, 17.8)]
    + [(10.0, musica.caja_registradora(rng) * .8), (12.8, brillo()), (18.5, whoosh(.9))]
    + [(8.6 + k * .035, tic()) for k in range(40)]  # el contador sube
)

def main(entrada, salida):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', entrada], capture_output=True, text=True).stdout)
    n = int(dur * SR)
    m = opciones.componer('funk', dur)[:n]
    m = np.pad(m, (0, max(0, n - len(m))))
    m = m / (np.abs(m).max() + 1e-9) * .55
    fx = np.zeros(n)
    for t, s in EFECTOS:
        i = int(t * SR); s = s[: max(0, n - i)]; fx[i:i + len(s)] += s
    mezcla = m + fx * .9
    mezcla = np.tanh(mezcla * 1.1) * .9
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); musica.guardar(mezcla, wav)
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', entrada, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                        '-af', 'loudnorm=I=-15:TP=-2:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', salida], check=True)
    print('listo', salida)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
