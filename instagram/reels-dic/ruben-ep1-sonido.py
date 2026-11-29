"""Banda de sonido de "La cuenta de Rubén" ep. 1: lo-fi de musica.py (tema "manana", bajo)
+ efectos sincronizados con window.EVENTOS de ruben-ep1.html + voz opcional.

Uso:  python3 instagram/reels-dic/ruben-ep1-sonido.py eventos.json video.mp4 [voz.mp3 segundo_inicio]

Todo se sintetiza acá (sin samples ni derechos). La "caja registradora" es: dos teclas
mecánicas, el cajón que se abre y la campanita metálica (parciales inarmónicos).
"""
import json, os, subprocess, sys, tempfile
import numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, ".."))
import musica as M  # noqa: E402

SR = M.SR
rng = np.random.default_rng(11)


def env(n, ataque, caida):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(ataque, 1e-4)) * np.exp(-t / caida)


def banda_pasante(x, bajo, alto):
    return M.pasabajos(M.pasaaltos(x, bajo), alto)


def golpe(_=.5):
    """Mano contra la mesa: un golpe grave de madera + un 'toc' corto."""
    n = int(.5 * SR)
    t = np.arange(n) / SR
    f = 110 * np.exp(-t * 9) + 52
    grave = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .12)
    toc = banda_pasante(rng.standard_normal(n), 300, 2200) * env(n, .0005, .02)
    return (grave * .55 + toc * .35)


def clac(_=.5):
    """La calculadora de plástico que rebota."""
    n = int(.08 * SR)
    return banda_pasante(rng.standard_normal(n), 1500, 6000) * env(n, .0005, .012) * .25


def papel(altura=.5):
    """Un ticket que cae en la pila: roce de papel corto, más agudo cuanto más alta la pila."""
    n = int(.07 * SR)
    x = banda_pasante(rng.standard_normal(n), 2500 + 2500 * altura, 9000) * env(n, .004, .018)
    return x * .22


def caja(_=.5):
    """Caja registradora: tecla, tecla, cajón y '¡chin!'."""
    out = np.zeros(int(1.8 * SR))
    for ret in (0, .07):   # teclas
        n = int(.05 * SR)
        k = banda_pasante(rng.standard_normal(n), 1200, 5000) * env(n, .0005, .01) * .35
        i = int(ret * SR); out[i:i + n] += k
    n = int(.28 * SR); t = np.arange(n) / SR   # cajón que corre
    cajon = M.pasabajos(rng.standard_normal(n), 1800) * np.sin(np.pi * t / t[-1]) * .22
    cajon += np.sin(2 * np.pi * 70 * t) * env(n, .002, .05) * .3
    i = int(.12 * SR); out[i:i + n] += cajon
    n = int(1.5 * SR); t = np.arange(n) / SR   # campanita
    f = 2637.0
    ch = sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d) for r, a, d in ((1, 1, 3.2), (2.32, .55, 5), (4.25, .3, 8), (6.63, .15, 12)))
    ch *= np.minimum(1, t / .001)
    for ret in (.1, .1 + .055):
        i = int(ret * SR); out[i:i + n] += ch * (.3 if ret == .1 else .18)
    return out


def whoosh(_=.5):
    n = int(.4 * SR); t = np.arange(n) / SR
    x = M.pasabajos(rng.standard_normal(n), 2600) * np.sin(np.pi * t / t[-1]) ** 2
    return x / np.abs(x).max() * .16


def pop(_=.5):
    n = int(.12 * SR); t = np.arange(n) / SR
    f = 600 * np.exp(-t * 30) + 180
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .03) * .22


def acorde(_=.5):
    x = sum(M.rhodes(M.nota(nt), 1.4, .6) for nt in ("D4", "F#4", "A4", "C#5", "E5"))
    return x / np.abs(x).max() * .26


SONIDOS = {"golpe": golpe, "clac": clac, "papel": papel, "caja": caja, "whoosh": whoosh, "pop": pop, "acorde": acorde}


def leer_voz(ruta):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", ruta, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                       capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype="<f4").astype(float)


def banda(eventos, segundos, voz=None, voz_t=0.0):
    n = int(segundos * SR)
    musica = M.componer("manana", segundos)[:n]
    musica = np.pad(musica, (0, n - len(musica)))
    efectos = np.zeros(n + 2 * SR)
    for e in eventos:
        s = SONIDOS[e["tipo"]](e.get("altura", .5))
        i = int(e["t"] * SR)
        efectos[i:i + len(s)] += s[: len(efectos) - i]
    efectos = efectos[:n]
    pista_voz = np.zeros(n)
    if voz is not None:
        i = int(voz_t * SR); v = voz[: max(0, n - i)]; pista_voz[i:i + len(v)] = v / max(1e-9, np.abs(v).max()) * .8
    # música baja: de fondo, y se agacha un poco con los efectos y la voz
    nivel = M.pasabajos(np.abs(efectos) + np.abs(pista_voz), 8)
    nivel /= max(1e-9, nivel.max())
    mezcla = musica * (1 - .3 * nivel) * .5 + efectos * .9 + pista_voz
    t = np.arange(n) / SR
    mezcla *= np.minimum(1, (segundos - t) / .3).clip(0)
    return mezcla / np.abs(mezcla).max() * .9


def main(ruta_eventos, video, voz=None, voz_t=0.0):
    eventos = json.load(open(ruta_eventos))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout)
    with tempfile.TemporaryDirectory() as tmp:
        wav, mp4 = os.path.join(tmp, "banda.wav"), os.path.join(tmp, "salida.mp4")
        M.guardar(banda(eventos, dur, leer_voz(voz) if voz else None, voz_t), wav)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", mp4], check=True)
        os.replace(mp4, video)
    print(f"{os.path.basename(video)}: música «manana» + {len(eventos)} efectos{' + voz' if voz else ''}, {dur:.2f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None, float(sys.argv[4]) if len(sys.argv) > 4 else 0.0)
