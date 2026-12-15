"""Música y efectos para los 10 reels de nicho estilo Astra (src/astra/A01..A10).
Cada video tiene su propio género, tempo e instrumentos, y efectos propios que caen en el mismo cuadro que la imagen.
Uso: python3 instagram/remotion/musica_astra10.py <Comp> mudo.mp4 salida.mp4   (Comp = A01Verdades, A02Tres, ...)
Todo es sintetizado con numpy: sin derechos de autor."""
import os, sys, subprocess, tempfile
import numpy as np
from scipy.signal import lfilter
sys.path.insert(0, os.path.dirname(__file__))
from musica2 import (SR, T, lp, hp, bp, ruido, reverb, poner, hz, saw, supersaw, pad, pluck, bajo, campana, bombo, clap, hat, shaker,
                     whoosh, pop, impacto, subida, brillo_fx, golpe_seco, barrido_lp, guardar)

rng = np.random.default_rng(7)
F = lambda c: c / 30

# ---------------- instrumentos nuevos ----------------
def env(t, a=.005, dec=3.0): return np.minimum(1, t / a) * np.exp(-t * dec)
def rhodes(n, d=1.6):
    t = T(d); f = hz(n)
    y = np.sin(2 * np.pi * f * t + 1.2 * np.exp(-t * 6) * np.sin(2 * np.pi * f * t)) + .25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 4)
    return y * env(t, .004, 2.2) * (1 + .15 * np.sin(2 * np.pi * 4.5 * t)) * .5
def piano(n, d=2.4):
    t = T(d); f = hz(n)
    y = sum(np.sin(2 * np.pi * f * k * (1 + .0007 * k * k) * t) / k ** 1.3 * np.exp(-t * (1.6 + k * .7)) for k in range(1, 7))
    return y * np.minimum(1, t / .003) * .45
def marimba(n, d=.7):
    t = T(d); f = hz(n)
    return (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 3.9 * f * t) * np.exp(-t * 25)) * env(t, .002, 7) * .6
def kalimba(n, d=1.0):
    t = T(d); f = hz(n)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 12)) * env(t, .002, 4.5) * .5
def ks(n, d=1.2, g=.996, brillo=6000):
    f = hz(n); N = max(2, int(SR / f)); L = int(d * SR)
    x = np.zeros(L); x[:N] = lp(rng.uniform(-1, 1, N), brillo)
    a = np.zeros(N + 2); a[0] = 1; a[N] = -g / 2; a[N + 1] = -g / 2
    return lfilter([1], a, x) * .6
def pizz(n): return ks(n, .35, .97, 3500) * 1.2
def nylon(n, d=1.4): return ks(n, d, .995, 4000)
def cuerdas(notas, d, fc=1800):
    t = T(d); x = sum(supersaw(hz(n), d, 5, .009) for n in notas) / len(notas)
    return lp(x, fc) * np.minimum(1, t / .7) * np.minimum(1, (d - t) / .6).clip(0, 1) * .7
def sub(n, d):
    t = T(d); return np.sin(2 * np.pi * hz(n) * t) * np.minimum(1, t * 300) * np.minimum(1, (d - t) * 40).clip(0, 1) * .8
def bombo_suave(): t = T(.35); return np.sin(2 * np.pi * np.cumsum(50 + 70 * np.exp(-t * 30)) / SR) * np.exp(-t * 9) * .9
def caja_lofi(): t = T(.25); return (bp(ruido(.25), 300, 4000) * np.exp(-t * 22) + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * .4) * .5
def escobilla(): t = T(.3); return bp(ruido(.3), 1500, 7000) * np.sin(np.pi * np.clip(t / .3, 0, 1)) ** 1.5 * .22
def ride(): t = T(.5); return (hp(ruido(.5), 6000) * .5 + sum(np.sin(2 * np.pi * f * t) for f in (3150, 4430, 5870)) * .05) * np.exp(-t * 7) * .22
def aro(): t = T(.06); return bp(ruido(.06), 1500, 3500) * np.exp(-t * 90) * .7 + np.sin(2 * np.pi * 1700 * t) * np.exp(-t * 120) * .3
def tom(f0=110): t = T(.4); return np.sin(2 * np.pi * np.cumsum(f0 + 40 * np.exp(-t * 20)) / SR) * np.exp(-t * 8) * .7
def crujido(d):
    x = np.zeros(int(d * SR)); idx = rng.integers(0, len(x), int(d * 40)); x[idx] = rng.uniform(-1, 1, len(idx))
    return lp(x, 5000) * .5 + lp(ruido(d), 1200) * .012

# ---------------- efectos nuevos ----------------
def tecla(): t = T(.05); return (bp(ruido(.05), 1800, 6000) * np.exp(-t * 160) + np.sin(2 * np.pi * 220 * t) * np.exp(-t * 90) * .5) * rng.uniform(.6, 1)
def campanita(): return campana('A6', .9) * .35
def hoja(): t = T(.35); return barrido_lp(ruido(.35), lambda s: 800 + 5000 * s / .35) * np.sin(np.pi * t / .35) ** 2 * .35
def deslizar(): t = T(.28); return barrido_lp(ruido(.28), lambda s: 2500 - 2000 * s / .28) * np.sin(np.pi * t / .28) * .35
def tick(): t = T(.03); return hp(ruido(.03), 3000) * np.exp(-t * 300) * .6 + np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 200) * .25
def tock(): t = T(.05); return np.sin(2 * np.pi * 1300 * t) * np.exp(-t * 120) * .35
def ding(): t = T(1.6); return reverb((np.sin(2 * np.pi * 1318 * t) + .6 * np.sin(2 * np.pi * 1976 * t)) * np.exp(-t * 3) * .4, 1.2, .3)
def check(): t = T(.14); return np.sin(2 * np.pi * np.cumsum(900 + 900 * t / .14) / SR) * np.exp(-t * 18) * .4
def thunk(): t = T(.18); return np.sin(2 * np.pi * np.cumsum(160 - 80 * t / .18) / SR) * np.exp(-t * 22) * .6
def marcador(d=.4): t = T(d); return bp(ruido(d), 1500, 5000) * (.6 + .4 * np.sin(2 * np.pi * 14 * t)) * np.sin(np.pi * t / d) * .35
def pluma(d=.6): t = T(d); return bp(ruido(d), 2500, 8000) * (.5 + .5 * np.abs(np.sin(2 * np.pi * 9 * t))) * np.sin(np.pi * t / d) * .12
def ping(): t = T(1.2); return reverb(np.sin(2 * np.pi * 1760 * t) * np.exp(-t * 5) * .3, 1.0, .35)
def zip_(d=.5): t = T(d); return bp(ruido(d), 800, 6000) * np.sin(np.pi * t / d) ** 2 * .3 + np.sin(2 * np.pi * np.cumsum(400 + 900 * t / d) / SR) * np.sin(np.pi * t / d) * .05
def proyector(): t = T(.12); return (hp(ruido(.12), 2000) * np.exp(-t * 60) + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 40)) * .5
def molinillo(d=2.0):
    t = T(d); x = bp(ruido(d), 300, 3500) * (.7 + .3 * np.sin(2 * np.pi * 47 * t)) + np.sin(2 * np.pi * 95 * t) * .3
    return x * np.minimum(1, t / .15) * np.minimum(1, (d - t) / .3).clip(0, 1) * .28
def chorro(d=2.6):
    t = T(d); x = bp(ruido(d), 500, 2200) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 6 * t + 3 * np.sin(2 * np.pi * .7 * t))))
    return x * np.minimum(1, t / .4) * np.minimum(1, (d - t) / .5).clip(0, 1) * .2
def boom(): t = T(1.8); return reverb(np.sin(2 * np.pi * np.cumsum(46 + 30 * np.exp(-t * 4)) / SR) * np.exp(-t * 2.5), 1.6, .3) * .8
def swell(d=1.5): t = T(d); return lp(ruido(d), 3000) * (t / d) ** 2 * .3 + np.sin(2 * np.pi * np.cumsum(120 + 200 * (t / d) ** 2) / SR) * (t / d) ** 2 * .1

FXS = dict(whoosh=whoosh, pop=pop, impacto=impacto, brillo=brillo_fx, golpe=golpe_seco, tecla=tecla, campanita=campanita, hoja=hoja, deslizar=deslizar,
           tick=tick, tock=tock, ding=ding, check=check, thunk=thunk, marcador=marcador, pluma=pluma, ping=ping, zip=zip_, proyector=proyector,
           molinillo=molinillo, chorro=chorro, boom=boom, swell=swell, riser=lambda: subida(1.0))

# ---------------- secuenciador ----------------
class Tema:
    def __init__(s, dur, bpm):
        n = int(dur * SR); s.dur, s.bpm, s.b = dur, bpm, 60 / bpm
        s.bat, s.mus, s.baj, s.fx, s.lecho = (np.zeros(n) for _ in range(5))
    def compases(s, a, b):
        k = int(np.ceil(a / (4 * s.b) - 1e-9))
        while k * 4 * s.b < b - 1e-6: yield k, k * 4 * s.b; k += 1
    def patron(s, pista, a, b, pasos, snd, g=1.0, sub=16, swing=0.0):
        """pasos: índices (0..sub-1) dentro del compás; snd: función o arreglo."""
        u = 4 * s.b / sub
        for _, t0 in s.compases(a, b):
            for p in pasos:
                t = t0 + p * u + (swing * u if p % 2 else 0)
                if a <= t < b: poner(pista, snd() if callable(snd) else snd, t, g)
    def acordes(s, a, b, prog, inst, g=1.0, golpes=(0,), sub=16, dur=None, pista=None):
        u = 4 * s.b / sub
        for k, t0 in s.compases(a, b):
            ac = prog[k % len(prog)]
            for p in golpes:
                t = t0 + p * u
                if a <= t < b:
                    for n in ac: poner(pista if pista is not None else s.mus, inst(n, dur or 4 * s.b) if dur is not False else inst(n), t, g / len(ac) ** .5)
    def notas(s, a, seq, inst, g=1.0, pista=None, hasta=None):
        """seq: lista de (nota|None, tiempos). Se repite hasta 'hasta'."""
        t = a; hasta = hasta or s.dur
        while t < hasta:
            for n, bts in seq:
                if t >= hasta: break
                if n: poner(pista if pista is not None else s.mus, inst(n), t, g)
                t += bts * s.b
    def fx_(s, lista):
        for c, nombre, g in lista: poner(s.fx, FXS[nombre](), F(c), g)
    def mezcla(s, rev=.25, apagar=None):
        # golpes en los cortes: desactivados (versión Astra sin sacudón de cámara); poner GOLPES=True para volver
        for c in (CORTES.get(ACTUAL[0], []) if GOLPES else []):
            if F(c) < s.dur - .2: poner(s.fx, FXS['impacto'](), F(c), .55); poner(s.fx, FXS['whoosh'](), max(0, F(c - 7)), .35)
        n = len(s.mus); mus = reverb(s.mus, 2.0, rev) if s.mus.any() else s.mus
        cuerpo = s.bat * .9 + s.baj * .8 + mus * .85
        if apagar:
            for a, b, nivel in apagar:
                i, j = int(F(a) * SR), int(F(b) * SR); r = int(.25 * SR)
                m = np.ones(n); m[i:j] = nivel
                m = np.convolve(m, np.ones(r) / r, 'same'); cuerpo *= m
        mix = np.tanh((cuerpo + s.fx + s.lecho) * 1.1)
        mix /= np.abs(mix).max() + 1e-9
        d = int(.012 * SR); der = np.concatenate([np.zeros(d), mus[:-d]])
        st = np.stack([mix, mix + (der - mus) * .2], 1)
        return st / (np.abs(st).max() + 1e-9) * .95

def acorde(*ns): return list(ns)

# ---------------- los 10 temas ----------------
def a01(dur):  # lo-fi hip hop 84
    m = Tema(dur, 84); P = [acorde('D3', 'F3', 'A3', 'C4', 'E4'), acorde('G2', 'F3', 'B3', 'E4'), acorde('C3', 'E3', 'G3', 'B3', 'D4'), acorde('A2', 'G3', 'C4', 'E4')]
    m.lecho += crujido(dur) * .5
    m.acordes(0, dur, P, rhodes, .8, golpes=(0, 10), dur=False)
    m.acordes(F(75), F(600), [[p[0]] for p in P], lambda n, d: sub(n, d) * .9, 1, golpes=(0, 7, 10), sub=16, dur=4 * m.b / 4, pista=m.baj)
    m.patron(m.bat, F(75), F(600), (0, 7, 10), bombo_suave, .9); m.patron(m.bat, F(75), F(600), (4, 12), caja_lofi, .8)
    m.patron(m.bat, F(75), F(600), range(0, 16, 2), lambda: hat() * .8, .6, swing=.3)
    m.patron(m.bat, F(600), dur, (0, 10), bombo_suave, .6)
    fx = [(8 + i * 5, 'deslizar', .5) for i in range(5)] + [(75 + i * 105 - 2, 'deslizar', 1) for i in range(5)] + [(75 + i * 105 + 12, 'thunk', .5) for i in range(5)]
    fx += [(600, 'whoosh', .7), (640, 'brillo', .6)]
    m.fx_(fx); return m.mezcla(.2)

def a02(dur):  # minimal techno 124
    m = Tema(dur, 124); P = [acorde('A3', 'C4', 'E4'), acorde('F3', 'A3', 'C4'), acorde('G3', 'B3', 'D4'), acorde('E3', 'G3', 'B3')]
    m.acordes(0, dur, P, lambda n, d: pad([n], d, 1400) * .5, .7)
    m.patron(m.bat, F(90), F(520), (0, 4, 8, 12), bombo, .9)
    m.patron(m.bat, F(30), F(520), (2, 6, 10, 14), hat, .9); m.patron(m.bat, F(90), F(520), (3, 11), lambda: aro() * .6, .6)
    m.acordes(F(90), F(520), [[p[0][:-1] + '2'] for p in P], lambda n: pluck([n], .25, 1800, 9), .9, golpes=(0, 3, 6, 8, 11, 14), dur=False, pista=m.baj)
    m.patron(m.bat, F(520), dur, (0, 8), bombo_suave, .6)
    fx = [(14, 'pop', .6), (21, 'pop', .6), (28, 'pop', .6)]
    marcas = [[1, 0, 0], [1, 1, 0], [1, 1, 0]]
    for k in range(3):
        fx.append((90 + k * 110, 'whoosh', .4))
        for i in range(3): fx.append((90 + k * 110 + 25 + i * 6, 'check' if marcas[k][i] else 'thunk', .9))
    fx += [(395, 'riser', .6), (420, 'impacto', .5), (440, 'brillo', .6), (520, 'whoosh', .7)]
    m.fx_(fx); return m.mezcla(.18)

def a03(dur):  # ambiente cinematográfico 70, sin batería
    m = Tema(dur, 70); P = [acorde('C2', 'G2', 'D3', 'E3'), acorde('A1', 'E2', 'B2', 'C3'), acorde('F1', 'C2', 'G2', 'A2'), acorde('G1', 'D2', 'A2', 'B2')]
    m.acordes(0, dur, P, lambda n, d: cuerdas([n], d, 900), 1.2)
    m.notas(F(100), [('E5', 2), ('G5', 2), ('D5', 4), (None, 4)], lambda n: piano(n, 3) * .7, .6, hasta=F(500))
    fx = [(70, 'swell', .7), (100, 'boom', .8)]
    for i in range(5): fx += [(100 + i * 78, 'ping', .7), (100 + i * 78 + 6, 'pluma', 1), (100 + i * 78 + 20, 'boom', .35)]
    fx += [(490, 'swell', .6), (505, 'boom', .7), (530, 'brillo', .5)]
    m.fx_(fx); return m.mezcla(.35)

def a04(dur):  # reloj + marimba 120
    m = Tema(dur, 120); P = [acorde('G3', 'B3', 'D4'), acorde('E3', 'G3', 'B3'), acorde('C3', 'E3', 'G3'), acorde('D3', 'F#3', 'A3')]
    arp = [(0, 0), (2, 1), (4, 2), (6, 1), (8, 0), (10, 2), (12, 1), (14, 2)]
    for k, t0 in m.compases(0, dur):
        ac = P[k % 4]
        for p, i in arp:
            t = t0 + p * m.b / 4
            if F(20) <= t < F(592): poner(m.mus, marimba(ac[i][:-1] + str(int(ac[i][-1]) + 1)), t, .6)
    m.acordes(F(75), F(592), [[p[0][:-1] + '2'] for p in P], lambda n, d: sub(n, d), .8, golpes=(0, 8), dur=m.b * 2, pista=m.baj)
    m.patron(m.bat, F(75), F(525), (0, 8), bombo_suave, .8)
    fx = [(75 + k * 7.5, 'tick' if k % 2 == 0 else 'tock', .8) for k in range(60)]
    for s in (0, 8, 22, 44): fx.append((75 + s * 7.5, 'whoosh', .35))
    fx += [(525, 'ding', 1), (525, 'impacto', .5), (604, 'whoosh', .6)]
    m.acordes(F(592), dur, P, lambda n, d: pad([n], d, 1600) * .5, .8)
    m.fx_(fx); return m.mezcla(.2)

def a05(dur):  # jazz swing 132
    m = Tema(dur, 132); P = [acorde('D3', 'F3', 'A3', 'C4'), acorde('G2', 'F3', 'B3', 'E4'), acorde('C3', 'E3', 'G3', 'B3'), acorde('A2', 'G3', 'C#4', 'E4')]
    paseo = [['D2', 'F2', 'A2', 'C3'], ['G2', 'B2', 'D3', 'F3'], ['C2', 'E2', 'G2', 'B2'], ['A1', 'C#2', 'E2', 'G2']]
    for k, t0 in m.compases(0, dur):
        for j, n in enumerate(paseo[k % 4]):
            poner(m.baj, bajo(n, m.b * .95), t0 + j * m.b, .8)
    m.patron(m.bat, 0, dur, (0, 3, 5, 6, 9, 11), ride, .7, sub=12)   # ride con swing (tresillos)
    m.patron(m.bat, 0, dur, (3, 9), escobilla, 1, sub=12)
    m.acordes(0, dur, P, lambda n: piano(n, 1.2), .7, golpes=(3, 11), dur=False)
    fx = []
    ent = [('Espresso corto y concentrado: la misma dosis de café, con menos agua.'), ('Espresso largo: pasa más agua por el café. Más suave, más taza.'),
           ('Espresso con un chorrito de leche. Patrimonio nacional.'), ('La capa dorada arriba del espresso. Señal de café fresco y bien hecho.'),
           ('Mezcla de granos de distintos orígenes para lograr un sabor parejo.')]
    for i, d in enumerate(ent):
        s = 60 + i * 108; fx.append((s, 'hoja', 1))
        fin = s + 16 + len(d) / 3
        c = s + 16
        while c < fin: fx.append((c, 'tecla', .55)); c += rng.uniform(1.0, 2.0)
        fx += [(fin + 2, 'campanita', .7), (s + 42, 'pluma', 1)]
    fx += [(600, 'hoja', .8), (620, 'brillo', .5)]
    m.fx_(fx); return m.mezcla(.2)

def a06(dur):  # concurso, pizzicato 132
    m = Tema(dur, 132); P = [acorde('C4', 'E4', 'G4'), acorde('A3', 'C4', 'E4'), acorde('F3', 'A3', 'C4'), acorde('G3', 'B3', 'D4')]
    mel = [('E5', .5), ('G5', .5), ('C6', .5), ('G5', .5), ('A5', .5), ('F5', .5), ('D5', 1), ('E5', .5), ('C5', .5), ('D5', .5), ('B4', .5), ('C5', 2)]
    m.notas(0, mel, pizz, .9, hasta=F(580))
    m.acordes(0, F(580), P, pizz, .9, golpes=(0, 4, 8, 12), dur=False)
    m.acordes(0, F(580), [[p[0][:-1] + '2'] for p in P], lambda n, d: bajo(n, d), .8, golpes=(0, 6, 8, 14), dur=m.b * .5, pista=m.baj)
    m.patron(m.bat, F(70), F(580), (4, 12), clap, .6); m.patron(m.bat, F(70), F(580), (0, 8), bombo_suave, .8)
    fx = [(6, 'pop', .7), (10, 'pop', .7)]
    for i in range(3):
        s = 70 + i * 110
        fx += [(s, 'whoosh', .5), (s + 16, 'pop', .8), (s + 22, 'pop', .8)]
        fx += [(s + 30, 'tick', 1), (s + 53, 'tick', 1), (s + 77, 'tick', 1), (s + 100, 'ding', .7)]
    fx += [(400, 'brillo', .7), (488, 'whoosh', .5), (580, 'whoosh', .6)]
    m.acordes(F(580), dur, P, lambda n, d: pad([n], d, 1500) * .5, .7)
    m.fx_(fx); return m.mezcla(.18, apagar=[(70 + i * 110 + 30, 70 + i * 110 + 100, .55) for i in range(3)])

def a07(dur):  # bossa nova 128
    m = Tema(dur, 128); P = [acorde('D3', 'F#3', 'A3', 'C#4'), acorde('E3', 'G3', 'B3', 'D4'), acorde('A2', 'C#3', 'G3', 'B3'), acorde('D3', 'F#3', 'A3', 'C#4')]
    m.acordes(0, dur, P, lambda n: nylon(n, 1.1), 1.0, golpes=(0, 3, 6, 10, 12), dur=False)
    m.acordes(0, dur, [['D2'], ['E2'], ['A1'], ['D2']], lambda n, d: bajo(n, d), .8, golpes=(0, 6, 8, 14), dur=m.b * 1.2, pista=m.baj)
    m.patron(m.bat, 0, dur, (0, 3, 6, 10, 12), aro, .5); m.patron(m.bat, 0, dur, range(16), shaker, .7)
    m.patron(m.bat, F(60), F(540), (0, 8), bombo_suave, .6)
    m.notas(F(60), [('F#5', 1.5), ('E5', .5), ('D5', 1), ('C#5', 1), ('B4', 2), (None, 2)], lambda n: rhodes(n, 1.2), .5, hasta=F(540))
    fx = []
    for i in range(4):
        s = 60 + i * 120
        fx += [(s, 'whoosh', .5), (s + 26, 'zip', .8), (s + 30, 'pop', .5), (s + 58, 'zip', .9)]
    fx += [(540, 'whoosh', .6), (570, 'brillo', .5)]
    m.fx_(fx); return m.mezcla(.22)

def a08(dur):  # suspenso que se resuelve 100
    m = Tema(dur, 100)
    oscuro = [acorde('A2', 'C3', 'E3'), acorde('F2', 'A2', 'C3'), acorde('D2', 'F2', 'A2'), acorde('E2', 'G#2', 'B2')]
    m.acordes(0, dur, oscuro, lambda n, d: cuerdas([n], d, 1100) * .8, .9)
    m.patron(m.baj, 0, F(540), (0, 3, 6, 8, 11, 14), lambda: pluck(['A1'], .2, 900, 12), .7)
    m.patron(m.bat, F(60), F(540), (0, 8), bombo_suave, .8); m.patron(m.bat, F(60), F(540), (4, 12), lambda: aro() * .5, .6)
    fx = []
    for i, txt in enumerate(['Guardar el café en la heladera.', 'Comprar molido para todo el mes.', 'Recalentarlo en el microondas.']):
        s = 60 + i * 160; c = s + 6
        while c < s + 28: fx.append((c, 'tecla', .6)); c += rng.uniform(1.0, 1.8)
        fx += [(s + 34, 'marcador', 1.1), (s + 40, 'golpe', .8), (s + 48, 'swell', .5), (s + 50, 'brillo', .7)]
        for k, n in enumerate(['C5', 'E5', 'G5', 'C6']): poner(m.mus, campana(n, 1.4) * .35, F(s + 50) + k * .09, .7)
    fx += [(540, 'whoosh', .7)]
    m.acordes(F(540), dur, [acorde('C3', 'E3', 'G3', 'B3'), acorde('F3', 'A3', 'C4', 'E4')], lambda n, d: pad([n], d, 2000) * .5, .8)
    m.fx_(fx); return m.mezcla(.25)

def a09(dur):  # marimba, kalimba y tambores 110
    m = Tema(dur, 110); P = [acorde('E3', 'G#3', 'B3'), acorde('C#3', 'E3', 'G#3'), acorde('A2', 'C#3', 'E3'), acorde('B2', 'D#3', 'F#3')]
    ost = [(0, 0), (3, 1), (6, 2), (8, 1), (11, 0), (14, 2)]
    for k, t0 in m.compases(0, dur):
        ac = P[k % 4]
        for p, i in ost: poner(m.mus, marimba(ac[i][:-1] + str(int(ac[i][-1]) + 1)), t0 + p * m.b / 4, .55)
    m.notas(F(70), [('B5', 1), ('G#5', .5), ('E5', 1.5), ('F#5', 1), (None, 1), ('C#6', 1), ('B5', 2), (None, 2)], kalimba, .6, hasta=F(570))
    m.patron(m.bat, F(70), F(570), (0, 6, 10), lambda: tom(100), .7); m.patron(m.bat, F(70), F(570), (4, 12), lambda: tom(170), .5)
    m.patron(m.bat, 0, F(570), range(0, 16, 2), shaker, .8)
    m.acordes(0, dur, [[p[0][:-1] + '2'] for p in P], lambda n, d: sub(n, d), .7, golpes=(0, 10), dur=m.b * 1.5, pista=m.baj)
    fx = [(20, 'swell', .4)]
    for i in range(4): fx += [(70 + i * 100 - 4, 'whoosh', .5), (70 + i * 100 + 6, 'ping', .9)]
    fx += [(470, 'whoosh', .6)] + [(470 + i * 6 + 10, 'riser', .25) for i in range(4)] + [(500, 'ping', 1), (510, 'brillo', .6), (570, 'whoosh', .5)]
    m.fx_(fx); return m.mezcla(.22)

def a10(dur):  # piano y cuerdas 72
    m = Tema(dur, 72); P = [acorde('A2', 'E3', 'A3', 'C4'), acorde('F2', 'C3', 'A3', 'C4'), acorde('C3', 'G3', 'C4', 'E4'), acorde('G2', 'D3', 'G3', 'B3')]
    m.acordes(0, dur, P, lambda n, d: cuerdas([n], d, 1500), .9)
    m.notas(0, [('E5', 1), ('A4', 1), ('C5', 1), ('E5', 1), ('D5', 2), ('C5', 1), ('B4', 1)], lambda n: piano(n, 2.4), .6)
    fx = []
    for i in range(4):
        s = 75 + i * 125; fx.append((s, 'proyector', 1))
    fx += [(200 + 30, 'molinillo', 1), (325 + 30, 'chorro', 1.1), (575, 'swell', .5), (645, 'boom', .5), (660, 'brillo', .5)]
    m.fx_(fx)
    return m.mezcla(.35, apagar=[(450 + 34, 450 + 78, .15)])   # "Silencio."

ACTUAL = ['']
GOLPES = False
CORTES = dict(A01Verdades=[75, 180, 285, 390, 495, 600], A02Tres=[90, 200, 310, 420, 520], A03Anatomia=[100, 178, 256, 334, 412, 490],
              A04Minuto=[135, 240, 405, 525, 604], A05Diccionario=[60, 168, 276, 384, 492, 600], A06Test=[70, 180, 290, 400, 580],
              A07Antes=[60, 180, 300, 420, 540], A08Errores=[60, 220, 380, 540], A09Origen=[70, 170, 270, 370, 470, 570], A10Primero=[75, 200, 325, 450, 575])
TEMAS = dict(A01Verdades=a01, A02Tres=a02, A03Anatomia=a03, A04Minuto=a04, A05Diccionario=a05, A06Test=a06, A07Antes=a07, A08Errores=a08, A09Origen=a09, A10Primero=a10)

def main(comp, entrada, salida):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', entrada], capture_output=True, text=True).stdout)
    ACTUAL[0] = comp
    st = TEMAS[comp](dur)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); guardar(st, wav)
        if salida.endswith('.wav'): os.replace(wav, salida); return
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', entrada, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'slow',
                        '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
    print('listo', salida)

if __name__ == '__main__':
    main(*sys.argv[1:4])
