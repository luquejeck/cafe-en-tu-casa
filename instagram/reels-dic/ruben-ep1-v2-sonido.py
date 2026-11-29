"""Banda de sonido de "La cuenta de Rubén" ep. 1, VERSIÓN 2 (marca/direccion-de-arte-reels.md, punto 6):
ambiente de mañana muy bajo (cuarto de cocina + pájaros lejos) debajo de todo, lo-fi de musica.py
(tema "manana", bajo), la caja registradora en el dato, el café que cae en la escena de la foto,
y efectos suaves sincronizados con window.EVENTOS de ruben-ep1-v2.html. Mezcla a -14 LUFS.

Uso:  python3 instagram/reels-dic/ruben-ep1-v2-sonido.py eventos.json video.mp4 [voz.mp3 segundo_inicio]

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


def toc(_=.5):
    """La calculadora que se apoya en la mesa de madera: un 'toc' blando, sin golpe."""
    n = int(.25 * SR); t = np.arange(n) / SR
    f = 180 * np.exp(-t * 20) + 95
    grave = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .05)
    madera = banda_pasante(rng.standard_normal(n), 400, 2400) * env(n, .0005, .012)
    return grave * .3 + madera * .2


def aire(_=.5):
    """Transición: un soplo muy suave (no un whoosh de dibujito)."""
    n = int(.6 * SR); t = np.arange(n) / SR
    x = banda_pasante(rng.standard_normal(n), 300, 1800) * np.sin(np.pi * t / t[-1]) ** 3
    return x / np.abs(x).max() * .06


def cafe(_=.5):
    """El espresso que cae en el pocillo: chorro fino + burbujitas + el 'tic' de la cerámica."""
    dur = 2.4; n = int(dur * SR); t = np.arange(n) / SR
    forma = np.minimum(1, t / .25) * np.minimum(1, (dur - t) / .7).clip(0)
    chorro = banda_pasante(rng.standard_normal(n), 700, 3800) * (.6 + .4 * M.pasabajos(rng.standard_normal(n), 6) * 8)
    out = chorro * forma * .18
    for _k in range(46):   # burbujas: senos cortos que suben de tono
        t0 = rng.uniform(.15, dur - .5); m = int(rng.uniform(.012, .03) * SR); tt = np.arange(m) / SR
        f0 = rng.uniform(500, 1100)
        b = np.sin(2 * np.pi * np.cumsum(f0 * (1 + tt * 30)) / SR) * env(m, .001, .008) * rng.uniform(.02, .05)
        i = int(t0 * SR); out[i:i + m] += b[: n - i]
    m = int(.6 * SR); tt = np.arange(m) / SR   # la cerámica, al final
    tic = sum(a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * d) for f, a, d in ((3150, 1, 18), (5420, .5, 26), (7900, .25, 34)))
    i = int(1.95 * SR); out[i:i + m] += (tic * .08)[: n - i]
    return out


def lentes(_=.5):
    """Las patitas de los lentes que se cierran: dos clics finos."""
    out = np.zeros(int(.2 * SR))
    for ret in (0, .08):
        n = int(.03 * SR); k = banda_pasante(rng.standard_normal(n), 3000, 9000) * env(n, .0003, .004) * .12
        i = int(ret * SR); out[i:i + n] += k
    return out


def ambiente(segundos):
    """Mañana en la cocina: tono de cuarto grave y pájaros lejos. Muy bajo."""
    n = int(segundos * SR); r = np.random.default_rng(5)
    cuarto = M.pasabajos(M.pasaaltos(np.cumsum(r.standard_normal(n)) * .02, 40), 450)
    cuarto /= max(1e-9, np.abs(cuarto).max())
    aire_ = M.pasabajos(r.standard_normal(n), 1200) * .15
    pajaros = np.zeros(n)
    t0 = .4
    while t0 < segundos - .5:
        for rep in range(r.integers(2, 5)):
            m = int(r.uniform(.05, .09) * SR); tt = np.arange(m) / SR
            fa, fb = r.uniform(3200, 4200), r.uniform(4300, 5600)
            ch = np.sin(2 * np.pi * np.cumsum(fa + (fb - fa) * tt / tt[-1]) / SR) * np.sin(np.pi * tt / tt[-1]) ** 2
            i = int((t0 + rep * .12) * SR); pajaros[i:i + m] += ch[: n - i] * r.uniform(.5, 1)
        t0 += r.uniform(1.1, 2.4)
    pajaros = M.pasabajos(pajaros, 5000)
    x = cuarto * .5 + aire_ + pajaros * .35
    return x / max(1e-9, np.abs(x).max())


SONIDOS = {"golpe": golpe, "clac": clac, "papel": papel, "caja": caja, "whoosh": whoosh, "pop": pop, "acorde": acorde,
           "toc": toc, "aire": aire, "cafe": cafe, "lentes": lentes}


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
    # lo-fi bajo; ambiente de mañana muy bajo debajo de todo
    mezcla = musica * (1 - .3 * nivel) * .32 + ambiente(segundos) * .05 + efectos * .9 + pista_voz
    t = np.arange(n) / SR
    mezcla *= np.minimum(1, (segundos - t) / .3).clip(0)
    return mezcla / np.abs(mezcla).max() * .9


# compresión suave para que el pico de la caja registradora no frene la normalización
COMP = "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=2,alimiter=limit=0.6:level=false"


def main(ruta_eventos, video, voz=None, voz_t=0.0):
    eventos = json.load(open(ruta_eventos))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout)
    with tempfile.TemporaryDirectory() as tmp:
        wav, mp4 = os.path.join(tmp, "banda.wav"), os.path.join(tmp, "salida.mp4")
        M.guardar(banda(eventos, dur, leer_voz(voz) if voz else None, voz_t), wav)
        # loudnorm en dos pasadas (en una sola, con 12 s, queda en -15,5): medir y después aplicar lineal
        med = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", wav, "-af", COMP + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
        ln = COMP + (",loudnorm=I=-14:TP=-1.5:LRA=11:linear=true:measured_I={input_i}:measured_TP={input_tp}:measured_LRA={input_lra}:"
              "measured_thresh={input_thresh}:offset={target_offset}").format(**m)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", ln, "-ar", "44100", "-c:a", "aac", "-b:a", "192k",
                        "-shortest", "-movflags", "+faststart", mp4], check=True)
        os.replace(mp4, video)
    print(f"{os.path.basename(video)}: ambiente + música «manana» + {len(eventos)} efectos{' + voz' if voz else ''}, {dur:.2f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None, float(sys.argv[4]) if len(sys.argv) > 4 else 0.0)
