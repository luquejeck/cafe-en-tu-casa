"""Banda de sonido de "Los del PH", ep. 1: lo-fi de musica.py (tema "manana", bajo) + efectos.

Uso (lo llama ph-ep1-filmar.js):  python3 instagram/reels-dic/ph-ep1-sonido.py eventos.json video.mp4

Los eventos (segundo exacto y tipo) salen de window.EVENTOS de ph-ep1.html. Todo se sintetiza
acá, sin samples ni derechos de autor: el molinillo de la cafetera, el café que cae, el aroma,
el olfateo de Héctor, el toc-toc en la puerta, los globos y el acorde del cierre.
Sin voz: ElevenLabs no tenía créditos el 29/11; los diálogos van en globos.
"""
import json, os, subprocess, sys, tempfile
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import musica as M  # noqa: E402

SR = M.SR
rng = np.random.default_rng(11)


def env(n, ataque, caida):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(ataque, 1e-4)) * np.exp(-t / caida)


def molinillo(dur=3.4):
    """Molinillo de muelas: zumbido del motor + granos que se rompen (crujidos) + ruido de molienda."""
    n = int(dur * SR); t = np.arange(n) / SR
    f = 118 + 6 * np.sin(2 * np.pi * 3.1 * t) - 10 * np.exp(-t * 4)          # el motor arranca y se asienta
    fase = 2 * np.pi * np.cumsum(f) / SR
    motor = np.tanh(2.2 * sum(np.sin(fase * k) / k for k in range(1, 9)))
    motor = M.pasabajos(motor, 1800) * .55
    ruido = M.pasaaltos(M.pasabajos(rng.standard_normal(n), 6500), 900)
    ruido *= .55 + .45 * np.abs(np.sin(2 * np.pi * 59 * t))                     # rugosidad
    crujidos = np.zeros(n)
    for _ in range(int(dur * 260)):
        i = rng.integers(0, n - 400); L = rng.integers(60, 300)
        crujidos[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(.3, 1)
    crujidos = M.pasaaltos(crujidos, 1500)
    x = motor + .35 * ruido / np.abs(ruido).max() + .5 * crujidos / np.abs(crujidos).max()
    forma = np.minimum(1, t / .06) * np.minimum(1, (dur - t) / .25).clip(0) * (1 - .25 * t / dur)
    return x * forma / np.abs(x).max() * .5


def chorro(dur=2.9):
    """El café que cae en las tazas: un hilo suave con gotitas."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = M.pasaaltos(M.pasabajos(rng.standard_normal(n), 2200), 350) * .25
    for _ in range(int(dur * 14)):
        i = rng.integers(0, n - 4000); m = 3000; tt = np.arange(m) / SR
        f = rng.uniform(700, 1300) * (1 + 2 * tt)
        x[i:i + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 60) * .35
    x *= np.minimum(1, t / .3) * np.minimum(1, (dur - t) / .5).clip(0)
    return x / np.abs(x).max() * .16


def aire(dur=1.4):
    n = int(dur * SR); t = np.arange(n) / SR
    x = M.pasabajos(M.pasaaltos(rng.standard_normal(n), 300), 1800) * np.sin(np.pi * t / dur) ** 2
    return x / np.abs(x).max() * .12


def olfato():
    """Dos olfateos cortos."""
    out = np.zeros(int(.7 * SR))
    for k, ret in enumerate((0, .26)):
        n = int(.18 * SR); t = np.arange(n) / SR
        s = M.pasabajos(M.pasaaltos(rng.standard_normal(n), 1800), 6000) * np.sin(np.pi * t / t[-1]) ** 1.5
        i = int(ret * SR); out[i:i + n] += s
    return out / np.abs(out).max() * .22


def toc():
    """Toc-toc en la puerta de madera."""
    out = np.zeros(int(.6 * SR))
    for ret in (0, .17):
        n = int(.16 * SR); t = np.arange(n) / SR
        s = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((190, 1), (420, .5), (870, .2))) * env(n, .001, .03)
        s += M.pasabajos(rng.standard_normal(n), 3000) * env(n, .0005, .006) * .6
        i = int(ret * SR); out[i:i + n] += s
    return out / np.abs(out).max() * .4


def pop():
    n = int(.14 * SR); t = np.arange(n) / SR
    f = 700 * np.exp(-t * 30) + 260
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .035) * .2


def whoosh(dur=.45):
    n = int(dur * SR); t = np.arange(n) / SR
    x = M.pasabajos(M.pasaaltos(rng.standard_normal(n), 400), 4500) * np.sin(np.pi * t / dur) ** 3
    return x / np.abs(x).max() * .2


def golpe():
    n = int(.5 * SR); t = np.arange(n) / SR
    f = 90 * np.exp(-t * 6) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .002, .14) * .35


def acorde():
    x = sum(M.rhodes(M.nota(nt), 1.4, .6) for nt in ("D4", "F#4", "A4", "C#5", "E5"))
    return x / np.abs(x).max() * .26


SON = {"molinillo": molinillo, "chorro": chorro, "aire": aire, "olfato": olfato, "toc": toc,
       "pop": pop, "whoosh": whoosh, "golpe": golpe, "acorde": acorde}


def banda(eventos, segundos):
    n = int(segundos * SR)
    musica = M.componer("manana", segundos)[:n]
    musica = np.pad(musica, (0, n - len(musica)))
    fx = np.zeros(n + 4 * SR)
    for e in eventos:
        s = SON[e["tipo"]](e["dur"]) if "dur" in e else SON[e["tipo"]]()
        i = int(e["t"] * SR); fx[i:i + len(s)] += s[: len(fx) - i]
    fx = fx[:n]
    # música de fondo, baja; cede un poco mientras suena el molinillo
    nivel = M.pasabajos(np.abs(fx), 6); nivel /= max(1e-9, nivel.max())
    mezcla = musica * .55 * (1 - .35 * nivel) + fx
    t = np.arange(n) / SR
    mezcla *= np.minimum(1, (segundos - t) / .3).clip(0)
    return mezcla / np.abs(mezcla).max() * .9


def main(ruta_eventos, video):
    eventos = json.load(open(ruta_eventos))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout)
    with tempfile.TemporaryDirectory() as tmp:
        wav, mp4 = os.path.join(tmp, "banda.wav"), os.path.join(tmp, "salida.mp4")
        M.guardar(banda(eventos, dur), wav)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", mp4], check=True)
        os.replace(mp4, video)
    print(f"{os.path.basename(video)}: música «manana» + {len(eventos)} efectos, {dur:.2f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
