"""Música de fondo para los reels: lo-fi tranquilo, generado con numpy.

Uso:  python3 instagram/musica.py <tema> <segundos> salida.wav [--golpes 2.9,6.2]   (tema "fiesta": cumbia-pop)
      python3 instagram/musica.py --video reel.mp4 [tema]   le pone la música al reel (reemplaza su audio)

Todo se sintetiza acá (piano eléctrico FM, contrabajo, batería con escobillas
y ruido de vinilo), así que no hay derechos de autor de por medio y Instagram
no silencia el video. Cada tema tiene su tonalidad, tempo y progresión para
que los reels de la semana no suenen todos iguales.
"""
import sys, wave
import numpy as np

SR = 44100

TEMAS = {
    # nombre: (bpm, acordes de un compás cada uno, como listas de notas)
    "manana": (84, [["D3", "F#3", "A3", "C#4", "E4"], ["B2", "D3", "F#3", "A3", "C#4"],
                    ["E3", "G3", "B3", "D4", "F#4"], ["A2", "C#3", "G3", "B3", "E4"]]),
    "tarde":  (78, [["F3", "A3", "C4", "E4", "G4"], ["D3", "F3", "A3", "C4", "E4"],
                    ["G3", "Bb3", "D4", "F4", "A4"], ["C3", "E3", "Bb3", "D4", "G4"]]),
    "sobremesa": (88, [["Eb3", "G3", "Bb3", "D4", "F4"], ["C3", "Eb3", "G3", "Bb3", "D4"],
                       ["F3", "Ab3", "C4", "Eb4", "G4"], ["Bb2", "D3", "Ab3", "C4", "F4"]]),
}


def nota(n):
    pos = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}[n[0]]
    pos += n.count("#") - n[1:].count("b")
    return 440 * 2 ** ((pos - 9) / 12 + int(n[-1]) - 4)


def pasabajos(x, corte):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (f / corte) ** 4), len(x))


def pasaaltos(x, corte):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / (1 + (corte / np.maximum(f, 1)) ** 4), len(x))


def rhodes(f, dur, vel=1.0):
    """Piano eléctrico: FM con el brillo que se apaga rápido y un trémolo suave."""
    t = np.arange(int(dur * SR)) / SR
    indice = 1.8 * np.exp(-t * 6) + .25
    y = np.sin(2 * np.pi * f * t + indice * np.sin(2 * np.pi * f * t))
    y += .25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3)
    env = np.exp(-t * 1.1) * np.minimum(1, t / .008)
    env *= np.minimum(1, (dur - t) / .08).clip(0)
    return y * env * (1 + .08 * np.sin(2 * np.pi * 4.5 * t)) * vel


def bajo(f, dur):
    t = np.arange(int(dur * SR)) / SR
    y = np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t)))
    return y * np.exp(-t * 2.2) * np.minimum(1, t / .01) * np.minimum(1, (dur - t) / .05).clip(0)


def bombo(rng):
    t = np.arange(int(.35 * SR)) / SR
    f = 50 + 70 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11)


def escobilla(rng, dur=.22, brillo=5000):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return pasabajos(pasaaltos(rng.standard_normal(n), 1200), brillo) * np.exp(-t * 14) * np.minimum(1, t / .01)


def reverb(x, rng, segundos=1.4, mezcla=.22):
    L = int(segundos * SR)
    ir = pasabajos(rng.standard_normal(L), 3000) * np.exp(-np.arange(L) / SR * 4)
    ir /= np.sqrt((ir ** 2).sum())
    n = len(x) + L
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x)]
    return x * (1 - mezcla) + y * mezcla * 2


def poner(pista, sonido, inicio):
    i = int(inicio * SR)
    if i >= len(pista):
        return
    j = min(len(pista), i + len(sonido))
    pista[i:j] += sonido[: j - i]


def componer(tema, segundos, semilla=3):
    rng = np.random.default_rng(semilla)
    bpm, acordes = TEMAS[tema]
    negra = 60 / bpm
    compas = 4 * negra
    swing = negra * .58  # la corchea de atrás, un poco tarde
    n = int((segundos + 2) * SR)
    piano, low, bat = np.zeros(n), np.zeros(n), np.zeros(n)

    c = 0
    while c * compas < segundos + 1:
        t0 = c * compas
        acorde = acordes[c % len(acordes)]
        # piano: el acorde en el 1 (un poco arpegiado) y un golpe más suave en el "y" del 2
        for k, nt in enumerate(acorde[1:]):
            poner(piano, rhodes(nota(nt), compas * .95, .55), t0 + k * .012)
        for nt in acorde[2:]:
            poner(piano, rhodes(nota(nt), negra * 1.6, .3), t0 + negra + swing)
        # bajo: raíz en el 1 y en el "y" del 3, quinta antes del cambio
        raiz = nota(acorde[0]) / 2
        poner(low, bajo(raiz, negra * 1.5), t0)
        poner(low, bajo(raiz, negra * .9), t0 + 2 * negra + swing)
        poner(low, bajo(raiz * 1.5, negra * .8), t0 + 3 * negra + swing)
        # batería: bombo en 1 y "y" del 2, escobilla en 2 y 4, shaker en corcheas
        poner(bat, bombo(rng), t0)
        poner(bat, bombo(rng) * .7, t0 + negra + swing)
        for b in (1, 3):
            poner(bat, escobilla(rng) * .55, t0 + b * negra)
        for b in range(4):
            for off, v in ((0, .16), (swing, .1)):
                poner(bat, escobilla(rng, .06, 7000) * v * (1 + .2 * rng.random()), t0 + b * negra + off)
        c += 1

    vinilo = pasabajos(rng.standard_normal(n), 4000) * .012
    chasquidos = (rng.random(n) > .99985) * rng.standard_normal(n) * .25
    mezcla = .9 * piano / max(1e-9, np.abs(piano).max()) + .55 * low / max(1e-9, np.abs(low).max()) \
        + .5 * bat / max(1e-9, np.abs(bat).max())
    mezcla = reverb(mezcla, rng) + vinilo + pasabajos(chasquidos, 3000)
    mezcla = pasabajos(mezcla, 7000)  # cálido, sin agudos filosos
    mezcla = mezcla[: int(segundos * SR)]
    # entrada y salida suaves
    t = np.arange(len(mezcla)) / SR
    mezcla *= np.minimum(1, t / .6) * np.minimum(1, (segundos - t) / 1.2).clip(0)
    mezcla /= np.abs(mezcla).max()
    return mezcla * .7


# ---------------------------------------------------------------------------------------------------------------
# "fiesta": cumbia-pop alegre y llamativa (pedido de Lucas 10/12 para el reel del aguinaldo). Güiro, bombo en 1 y 3,
# palmas en 2 y 4, bajo de cumbia, órgano a contratiempo y una melodía tipo acordeón/silbido que se pega.
# golpes: segundos donde suena una caja registradora ("¡ka-ching!"), p. ej. cuando baja la barra del aguinaldo.

FIESTA_BPM = 102
FIESTA_ACORDES = [["C3", "E4", "G4", "C5"], ["A2", "E4", "A4", "C5"], ["F2", "F4", "A4", "C5"], ["G2", "D4", "G4", "B4"]]
FIESTA_MELODIA = [  # (pulso de inicio, duración en pulsos, nota) por compás
    [(0, .5, "E5"), (.5, .5, "G5"), (1, .5, "A5"), (1.5, .5, "G5"), (2, 1, "E5"), (3, .5, "D5"), (3.5, .5, "C5")],
    [(0, .5, "C5"), (.5, .5, "E5"), (1, 1, "A5"), (2, .5, "G5"), (2.5, .5, "E5"), (3, 1, "C5")],
    [(0, .5, "A5"), (.5, .5, "C6"), (1, .5, "A5"), (1.5, .5, "F5"), (2, 1, "A5"), (3, .5, "G5"), (3.5, .5, "F5")],
    [(0, .5, "D5"), (.5, .5, "G5"), (1, .5, "B5"), (1.5, .5, "D6"), (2, 1.5, "B5"), (3.5, .5, "G5")],
]


def acordeon(f, dur, vel=1.0):
    t = np.arange(int(dur * SR)) / SR
    vib = 1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .15)
    fase = 2 * np.pi * f * np.cumsum(vib) / SR
    y = np.sign(np.sin(fase)) * .35 + np.sin(fase) * .6 + .3 * np.sin(2 * fase + .4) + .15 * np.sin(3 * fase)
    y += .5 * np.sin(fase * 1.004)  # dos lengüetas apenas desafinadas: suena a acordeón
    env = np.minimum(1, t / .015) * np.minimum(1, (dur - t) / .03).clip(0) * (.85 + .15 * np.exp(-t * 8))
    return y * env * vel


def organo(f, dur):
    t = np.arange(int(dur * SR)) / SR
    y = sum(a * np.sin(2 * np.pi * f * k * t) for k, a in ((1, 1), (2, .5), (3, .3), (4, .2)))
    return y * np.exp(-t * 9) * np.minimum(1, t / .004)


def guiro(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    raspa = (np.sin(2 * np.pi * 70 * t) > 0) * .7 + .3  # los dientes del güiro
    return pasabajos(pasaaltos(rng.standard_normal(n), 2500), 9000) * raspa * np.minimum(1, t / .01) * np.exp(-t * 9)


def palmas(rng):
    n = int(.18 * SR)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for d in (0, .008, .017):  # varias manos
        i = int(d * SR)
        y[i:] += pasabajos(pasaaltos(rng.standard_normal(n - i), 900), 5000) * np.exp(-t[: n - i] * 30)
    return y


def caja_registradora(rng):
    """"¡Ka-ching!": el cajón (ruido corto) y la campanita."""
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    clac = pasabajos(rng.standard_normal(n), 3500) * np.exp(-t * 60) * .9
    j = int(.07 * SR)
    tb = t[: n - j]
    campana = sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * d)
                  for f, a, d in ((2093, 1, 4), (3140, .6, 6), (4186, .35, 8), (5280, .2, 11)))
    y = clac
    y[j:] += campana * .8
    return y


def componer_fiesta(segundos, golpes=(), semilla=5):
    rng = np.random.default_rng(semilla)
    negra = 60 / FIESTA_BPM
    compas = 4 * negra
    n = int((segundos + 2) * SR)
    lead, keys, low, bat, sfx = (np.zeros(n) for _ in range(5))
    c = 0
    while c * compas < segundos + 1:
        t0 = c * compas
        ac = FIESTA_ACORDES[c % 4]
        raiz = nota(ac[0])
        # bajo de cumbia: 1, "y" del 2 (quinta), 3, 4 (quinta)
        for b, mult, d in ((0, 1, .9), (1.5, 1.5, .45), (2, 1, .9), (3, 1.5, .9)):
            poner(low, bajo(raiz * mult, negra * d), t0 + b * negra)
        # órgano a contratiempo
        for b in range(4):
            for nt in ac[1:]:
                poner(keys, organo(nota(nt), negra * .45), t0 + (b + .5) * negra)
        # batería
        for b in (0, 2):
            poner(bat, bombo(rng), t0 + b * negra)
        for b in (1, 3):
            poner(bat, palmas(rng) * .8, t0 + b * negra)
        for b in range(4):  # güiro: largo-corto-corto
            poner(bat, guiro(rng, negra * .45) * .5, t0 + b * negra)
            poner(bat, guiro(rng, negra * .2) * .35, t0 + (b + .5) * negra)
            poner(bat, guiro(rng, negra * .2) * .3, t0 + (b + .75) * negra)
        # melodía (entra desde el compás 1, la primera vez un poco más suave)
        for (p, d, nt) in FIESTA_MELODIA[c % 4]:
            poner(lead, acordeon(nota(nt), d * negra * .92, .8 if c else .6), t0 + p * negra)
        c += 1
    for g in golpes:
        poner(sfx, caja_registradora(rng), g)
    norm = lambda x: x / max(1e-9, np.abs(x).max())
    mezcla = .55 * norm(lead) + .35 * norm(keys) + .6 * norm(low) + .6 * norm(bat)
    mezcla = reverb(mezcla, rng, 1.0, .15)
    if golpes:
        mezcla += .75 * norm(sfx)
    mezcla = mezcla[: int(segundos * SR)]
    t = np.arange(len(mezcla)) / SR
    mezcla *= np.minimum(1, t / .05) * np.minimum(1, (segundos - t) / 1.0).clip(0)
    mezcla /= np.abs(mezcla).max()
    return mezcla * .8


def guardar(x, ruta):
    # estéreo con un leve corrimiento para que no suene plano
    d = int(.012 * SR)
    izq = x
    der = np.concatenate([x[d:], np.zeros(d)]) * .96 + x * .04
    datos = (np.stack([izq, der], 1) * 32767).astype("<i2")
    with wave.open(ruta, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(datos.tobytes())


def tema_para(nombre):
    """Si no se elige tema, sale siempre el mismo para cada reel, repartidos entre los tres."""
    return list(TEMAS)[sum(map(ord, nombre)) % len(TEMAS)]


def musicalizar(video, tema=None, golpes=()):
    import os, subprocess, tempfile
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout)
    tema = tema or tema_para(os.path.basename(video))
    with tempfile.TemporaryDirectory() as tmp:
        wav, mp4 = os.path.join(tmp, "m.wav"), os.path.join(tmp, "v.mp4")
        if tema in ("ukelele", "funk", "swing"):  # reels-dic/musica-opciones/opciones.py
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reels-dic", "musica-opciones"))
            import opciones
            guardar(opciones.componer(tema, dur), wav)
        else:
            guardar(componer_fiesta(dur, golpes) if tema == "fiesta" else componer(tema, dur), wav)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-2.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4], check=True)
        os.replace(mp4, video)
    print(f"{os.path.basename(video)}: música «{tema}», {dur:.1f} s")


if __name__ == "__main__":
    golpes = ()
    if "--golpes" in sys.argv:
        i = sys.argv.index("--golpes")
        golpes = [float(g) for g in sys.argv[i + 1].split(",")]
        del sys.argv[i:i + 2]
    if sys.argv[1] == "--video":
        musicalizar(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None, golpes)
    else:
        tema, segundos, salida = sys.argv[1], float(sys.argv[2]), sys.argv[3]
        guardar(componer_fiesta(segundos, golpes) if tema == "fiesta" else componer(tema, segundos), salida)
