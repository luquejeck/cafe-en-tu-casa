"""Banda de sonido de "Sonando ahora": el café como canción. No hay música: la canción ES la máquina.

Uso:  python3 sonido.py salida.wav envolvente.json
      (o) python3 sonido.py --real grabacion.m4a salida.wav envolvente.json   usa una grabación real

Sintetizado acá (sin samples ni derechos): botón, molinillo, el grupo que cierra, la bomba
vibratoria con la preinfusión, el chorro que va llenando la taza (la resonancia sube a medida
que se llena), las últimas gotas y la taza contra el plato. Es una MAQUETA: la versión para
publicar tiene que llevar el sonido real de la Magnifica, grabado con el celular.
También escribe la envolvente (volumen por cuadro, 30 fps) para que el ecualizador del video baile.
"""
import json, os, subprocess, sys, tempfile, wave
import numpy as np

SR = 44100
DUR = 20.0
rng = np.random.default_rng(7)


def fft_filtro(x, bajo=None, alto=None, orden=4):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    if alto: X = X / (1 + (f / alto) ** orden)
    if bajo: X = X / (1 + (bajo / np.maximum(f, 1)) ** orden)
    return np.fft.irfft(X, len(x))


def resonador(x, fc, q, sr=SR):
    """Filtro pasabanda de 2 polos con frecuencia que puede variar muestra a muestra (la taza que se llena)."""
    fc = np.broadcast_to(np.asarray(fc, float), x.shape)
    y = np.zeros_like(x); y1 = y2 = 0.0
    w = 2 * np.pi * fc / sr; r = np.exp(-w / (2 * q))
    a1 = -2 * r * np.cos(w); a2 = r * r; g = 1 - r
    for i in range(len(x)):
        yi = g[i] * x[i] - a1[i] * y1 - a2[i] * y2
        y[i] = yi; y2 = y1; y1 = yi
    return y


def env(n, ataque, caida):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(ataque, 1e-4)) * np.exp(-t / caida)


def poner(pista, s, t):
    i = int(t * SR); j = min(len(pista), i + len(s)); pista[i:j] += s[: j - i]


def tramo(a, b, sube=.05, baja=.08):
    """Ventana con entrada y salida suaves entre a y b segundos (de largo DUR)."""
    t = np.arange(int(DUR * SR)) / SR
    return np.clip((t - a) / sube, 0, 1) * np.clip((b - t) / baja, 0, 1)


def bip():
    n = int(.09 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2350 * t) * env(n, .002, .03) * .12


def molinillo(a, b):
    """Motor + muelas rompiendo grano: zumbido grave con armónicos y crujidos irregulares."""
    N = int(DUR * SR); t = np.arange(N) / SR
    u = np.clip((t - a) / (b - a), 0, 1)
    f0 = 118 + 14 * u ** 3  # el motor se acelera cuando queda poco grano
    fase = 2 * np.cumsum(np.pi * f0) / SR
    motor = sum(np.sin(k * fase) / k ** .9 for k in range(1, 14))
    motor = fft_filtro(motor, 60, 3500) * .1
    crujido = fft_filtro(rng.standard_normal(N), 900, 7000)
    granos = (rng.random(N) < 0.004).astype(float)
    granos = np.convolve(granos, env(int(.006 * SR), .0002, .0015), 'same')
    crujido = crujido * (.18 + 2.2 * granos) * (1 - .6 * u ** 2) * .22
    return (motor + crujido) * tramo(a, b, .12, .25)


def clac(grave=1.0):
    n = int(.35 * SR); t = np.arange(n) / SR
    golpe = np.sin(2 * np.pi * np.cumsum(90 * grave * np.exp(-t * 6) + 55) / SR) * env(n, .001, .07)
    plast = fft_filtro(rng.standard_normal(n), 700, 4500) * env(n, .0004, .018)
    return golpe * .35 + plast * .3


def bomba(a, b, vol=.1):
    """Bomba vibratoria de 50 Hz: zumbido con armónicos, un poco áspero."""
    N = int(DUR * SR); t = np.arange(N) / SR
    zumbido = np.tanh(3 * np.sin(2 * np.pi * 50 * t)) + .5 * np.sin(2 * np.pi * 100 * t + .3)
    zumbido = fft_filtro(zumbido + .15 * rng.standard_normal(N), 45, 2200)
    return zumbido * tramo(a, b, .06, .15) * vol


def chorro(a, b):
    """Líquido cayendo en la taza: ruido turbulento por un resonador que sube a medida que se llena."""
    N = int(DUR * SR); t = np.arange(N) / SR
    u = np.clip((t - a) / (b - a), 0, 1)
    base = rng.standard_normal(N)
    # gorgoteo: el caudal fluctúa
    flujo = .6 + .4 * np.convolve(rng.standard_normal(N), np.ones(900) / 900, 'same') * 12
    flujo = np.clip(flujo, .15, 1.4)
    x = base * flujo
    taza = resonador(x, 380 + 950 * u ** 1.3, 7) * .9
    sss = fft_filtro(x, 2500, 9000) * .22
    gotas = (rng.random(N) < .0009).astype(float)
    gotas = np.convolve(gotas, np.sin(2 * np.pi * 1500 * np.arange(300) / SR) * np.exp(-np.arange(300) / 60), 'same') * .4
    arranque = np.clip((t - a) / 1.2, 0, 1) ** 1.5   # primero hilos, después chorro
    return (taza + sss + gotas) * arranque * tramo(a, b, .3, .25) * .8


def plic(f=1300):
    n = int(.25 * SR); t = np.arange(n) / SR
    fr = f * (1 + .6 * np.exp(-t * 60))
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, .0005, .04) * .3


def clinc():
    n = int(1.4 * SR); t = np.arange(n) / SR
    parciales = [(2140, 1), (3310, .6), (5120, .35), (7480, .2)]
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * (3 + f / 1500)) for f, a in parciales)
    return (y * .14 + fft_filtro(rng.standard_normal(n), 2000, 8000) * env(n, .0003, .006) * .3)


def ambiente():
    N = int(DUR * SR)
    return fft_filtro(rng.standard_normal(N), 80, 1200) * .012  # tono de cocina


def sintetizar():
    p = ambiente()
    poner(p, bip(), .35)
    p += molinillo(.7, 4.0)
    poner(p, clac(1.0), 4.15); poner(p, clac(.8), 4.55)
    p += bomba(5.0, 5.7, .07)          # preinfusión
    p += bomba(6.4, 14.6, .06)
    p += chorro(6.9, 14.6)
    for tt, f in ((15.1, 1250), (15.9, 1350), (16.8, 1180)):
        poner(p, plic(f), tt)
    poner(p, clinc(), 17.6)
    return p


def guardar(x, ruta):
    x = x / np.abs(x).max() * .85
    d = int(.009 * SR)
    der = np.concatenate([x[d:], np.zeros(d)]) * .9 + x * .1
    datos = (np.stack([x, der], 1) * 32767).astype('<i2')
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(datos.tobytes())


def leer_real(ruta):
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'r.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ruta, '-ac', '1', '-ar', str(SR), '-t', str(DUR), wav], check=True)
        with wave.open(wav) as w:
            x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float) / 32768
    return np.pad(x, (0, max(0, int(DUR * SR) - len(x))))


def envolvente(x):
    paso = SR // 30
    rms = np.array([np.sqrt(np.mean(x[i:i + paso] ** 2)) for i in range(0, len(x) - paso + 1, paso)])
    return (rms / rms.max()).round(3).tolist()


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[0] == '--real':
        x = leer_real(args[1]); args = args[2:]
    else:
        x = sintetizar()
    guardar(x, args[0])
    json.dump(envolvente(x), open(args[1], 'w'))
    print('listo', args[0], f'{len(x) / SR:.1f} s')
