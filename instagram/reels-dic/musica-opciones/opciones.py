"""Tres músicas alegres para el reel del aguinaldo (pedido de Lucas 10/12: la cumbia no gustó y quedó alta).
   python3 opciones.py <ukelele|funk|swing> <segundos> salida.wav
Todo sintetizado con numpy (sin derechos)."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))
from musica import SR, nota, pasabajos, pasaaltos, bombo, escobilla, reverb, poner, rhodes, guardar


def pluck(f, dur, brillo=.5, decae=.996):
    """Cuerda pulsada (Karplus-Strong por bloques)."""
    N = max(2, int(SR / f)); n = int(dur * SR)
    rng = np.random.default_rng(int(f * 10))
    y = np.zeros(n + N)
    y[:N] = pasabajos(rng.uniform(-1, 1, N * 4), 2000 + 6000 * brillo)[:N]
    k = N
    while k < n + N:
        a = y[k - N:k]; b = np.roll(a, 1); b[0] = y[k - N - 1] if k - N - 1 >= 0 else 0
        m = min(N, n + N - k)
        y[k:k + m] = (decae * .5 * (a + b))[:m]
        k += N
    y = y[:n]
    return y * np.minimum(1, (dur - np.arange(n) / SR) / .03).clip(0)


def glock(f, dur):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)) * np.exp(-t * 3.5) * np.minimum(1, t / .002)


def bajo_suave(f, dur):
    t = np.arange(int(dur * SR)) / SR
    y = np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)
    return y * np.exp(-t * 2.5) * np.minimum(1, t / .01) * np.minimum(1, (dur - t) / .04).clip(0)


def palma(rng):
    n = int(.15 * SR); t = np.arange(n) / SR
    return pasabajos(pasaaltos(rng.standard_normal(n), 1000), 6000) * np.exp(-t * 35)


def chasquido(rng):
    n = int(.08 * SR); t = np.arange(n) / SR
    return pasaaltos(rng.standard_normal(n), 2500) * np.exp(-t * 70)


def hihat(rng, abierto=False):
    n = int((.25 if abierto else .05) * SR); t = np.arange(n) / SR
    return pasaaltos(rng.standard_normal(n), 7000) * np.exp(-t * (12 if abierto else 80))


def norm(x): return x / max(1e-9, np.abs(x).max())


def ukelele(seg, rng):
    bpm = 116; q = 60 / bpm; bar = 4 * q
    acordes = [["C4", "E4", "G4", "C5"], ["A3", "E4", "A4", "C5"], ["F3", "C4", "F4", "A4"], ["G3", "D4", "G4", "B4"]]
    mel = [[(0, "G5"), (1, "E5"), (1.5, "G5"), (2.5, "C6")], [(0, "A5"), (1, "E5"), (2, "C5")],
           [(0, "A5"), (.5, "C6"), (1.5, "A5"), (2.5, "F5")], [(0, "G5"), (1, "B5"), (2, "D6"), (3, "B5")]]
    n = int((seg + 2) * SR); uke, low, per, gl = (np.zeros(n) for _ in range(4))
    c = 0
    while c * bar < seg + 1:
        t0 = c * bar; ac = acordes[c % 4]
        for p, abajo in ((0, 1), (1, 1), (1.5, 0), (2.5, 0), (3, 1), (3.5, 0)):  # rasguido abajo-abajo-arriba...
            notas = ac if abajo else ac[::-1]
            for k, nt in enumerate(notas):
                poner(uke, pluck(nota(nt), q * 1.2, .55) * (.9 if abajo else .6), t0 + p * q + k * .011)
        poner(low, bajo_suave(nota(ac[0]) / 2, q * 1.8), t0)
        poner(low, bajo_suave(nota(ac[0]) * .75, q * 1.5), t0 + 2 * q)
        for b in (1, 3): poner(per, palma(rng) * .8, t0 + b * q)
        for b in (0, 2): poner(per, bombo(rng) * .6, t0 + b * q)
        for b in range(8): poner(per, chasquido(rng) * .18, t0 + b * q / 2)
        if c >= 1:
            for p, nt in mel[c % 4]: poner(gl, glock(nota(nt), 1.2), t0 + p * q)
        c += 1
    return .7 * norm(uke) + .45 * norm(low) + .5 * norm(per) + .28 * norm(gl)


def funk(seg, rng):
    bpm = 112; q = 60 / bpm; bar = 4 * q
    acordes = [["D3", "F4", "A4", "C5"], ["G2", "F4", "B4", "D5"]]  # Dm7 - G7
    n = int((seg + 2) * SR); gtr, low, per, keys = (np.zeros(n) for _ in range(4))
    c = 0
    while c * bar < seg + 1:
        t0 = c * bar; ac = acordes[(c // 1) % 2]; r = nota(ac[0])
        for b in range(4):
            poner(per, bombo(rng), t0 + b * q)
            poner(per, hihat(rng, True) * .35, t0 + (b + .5) * q)
            poner(per, hihat(rng) * .2, t0 + (b + .25) * q); poner(per, hihat(rng) * .2, t0 + (b + .75) * q)
        for b in (1, 3): poner(per, palma(rng) * .9, t0 + b * q)
        for p in (0, .75, 1.5, 2.25, 2.5, 3.25, 3.75):  # guitarra muteada
            for k, nt in enumerate(ac[1:]): poner(gtr, pluck(nota(nt), q * .18, .8, .985), t0 + p * q + k * .006)
        for p, m, d in ((0, 1, .4), (.5, 2, .2), (1.5, 1, .3), (2, 1.5, .3), (2.75, 2, .2), (3.5, 1.335, .4)):
            poner(low, bajo_suave(r * m, q * d * 1.6), t0 + p * q)
        for nt in ac[1:]: poner(keys, rhodes(nota(nt), bar * .9, .5), t0)
        c += 1
    return .55 * norm(gtr) + .65 * norm(low) + .6 * norm(per) + .35 * norm(keys)


def swing(seg, rng):
    bpm = 132; q = 60 / bpm; bar = 4 * q; sw = q * .64
    acordes = [["C3", "E4", "G4", "B4", "D5"], ["A2", "E4", "G4", "C5"], ["D3", "F4", "A4", "C5"], ["G2", "F4", "B4", "D5"]]
    walk = [["C3", "E3", "G3", "A3"], ["A2", "C3", "E3", "G3"], ["D3", "F3", "A3", "C4"], ["G2", "B2", "D3", "F3"]]
    n = int((seg + 2) * SR); pno, low, per = (np.zeros(n) for _ in range(3))
    c = 0
    while c * bar < seg + 1:
        t0 = c * bar; ac = acordes[c % 4]
        for b, nt in enumerate(walk[c % 4]): poner(low, bajo_suave(nota(nt) / 2, q * .95), t0 + b * q)
        for p in (0, 1 + sw / q, 2.0, 3 + sw / q):  # comping con swing
            for nt in ac[1:]: poner(pno, rhodes(nota(nt), q * .7, .5), t0 + p * q)
        for b in range(4):  # ride: tin, tin-ti-tin
            poner(per, escobilla(rng, .2, 9000) * .35, t0 + b * q)
            if b in (1, 3): poner(per, escobilla(rng, .1, 9000) * .25, t0 + b * q + sw)
        for b in (1, 3): poner(per, chasquido(rng) * .5, t0 + b * q)
        c += 1
    return .6 * norm(pno) + .6 * norm(low) + .45 * norm(per)


def componer(nombre, seg, semilla=11):
    rng = np.random.default_rng(semilla)
    x = {'ukelele': ukelele, 'funk': funk, 'swing': swing}[nombre](seg, rng)
    x = reverb(x, rng, 1.1, .15)[: int(seg * SR)]
    t = np.arange(len(x)) / SR
    x *= np.minimum(1, t / .05) * np.minimum(1, (seg - t) / 1.2).clip(0)
    return x / np.abs(x).max() * .8


if __name__ == '__main__':
    guardar(componer(sys.argv[1], float(sys.argv[2])), sys.argv[3])
