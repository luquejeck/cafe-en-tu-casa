"""Música y efectos para los reels de Remotion (todo sintetizado: sin derechos, Instagram no lo silencia).

120 BPM: 1 tiempo = 0,5 s = 15 cuadros; 1 compás = 2 s = 60 cuadros. Los cortes de los videos caen en tiempos.

Uso: python3 instagram/remotion/musica2.py <tema> video_mudo.mp4 salida.mp4
Temas: cafeteros (house afro-pop), cajon (house navideño con Jingle Bells, dominio público), mananas (lo-fi apagado → drop).
"""
import os, sys, subprocess, tempfile, wave
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
BPM = 120
BEAT = 60 / BPM
S16 = BEAT / 4
rng = np.random.default_rng(11)

NOTAS = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def hz(n):
    p = NOTAS[n[0]] + n.count('#') - n[1:].count('b')
    return 440 * 2 ** ((p - 9) / 12 + int(n[-1]) - 4)

def T(d): return np.arange(int(d * SR)) / SR
def lp(x, fc, o=2): return sosfilt(butter(o, min(fc, SR / 2 - 100), 'low', fs=SR, output='sos'), x)
def hp(x, fc, o=2): return sosfilt(butter(o, fc, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def ruido(d): return rng.standard_normal(int(d * SR))

def barrido_lp(x, cortes):
    """lowpass que cambia en el tiempo: cortes = función de t (s) -> Hz. Por bloques."""
    y = np.zeros_like(x); B = 1024; zi = None; prev = None
    for i in range(0, len(x), B):
        fc = float(np.clip(cortes(i / SR), 60, SR / 2 - 200))
        sos = butter(2, fc, 'low', fs=SR, output='sos')
        if zi is None: zi = np.zeros((sos.shape[0], 2))
        y[i:i + B], zi = sosfilt(sos, x[i:i + B], zi=zi)
    return y

def reverb(x, seg=1.6, mezcla=.25, brillo=5000):
    ir = lp(ruido(seg) * np.exp(-T(seg) * 4 / seg), brillo)
    w = fftconvolve(x, ir)[:len(x)]
    w /= (np.abs(w).max() + 1e-9); w *= np.abs(x).max()
    return x * (1 - mezcla) + w * mezcla

def poner(pista, s, t, g=1.0):
    i = int(t * SR)
    if i >= len(pista) or i + len(s) <= 0: return
    if i < 0: s = s[-i:]; i = 0
    s = s[:len(pista) - i]; pista[i:i + len(s)] += s * g

# ---------------- instrumentos ----------------
def bombo(golpe=1.0):
    t = T(.42); f = 44 + 120 * np.exp(-t * 32)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6.5)
    y += hp(ruido(.42), 3000) * np.exp(-t * 400) * .35
    return np.tanh(y * 1.6 * golpe) * .95

def clap():
    t = T(.35); n = bp(ruido(.35), 900, 3200)
    env = sum(np.exp(-np.clip(t - d, 0, None) * 180) * (t >= d) for d in (0, .011, .022)) * .5 + np.exp(-t * 16) * .55
    return reverb(n * env, .5, .2) * .55

def hat(abierto=False):
    t = T(.3 if abierto else .06)
    return hp(ruido(len(t) / SR), 7500) * np.exp(-t * (11 if abierto else 70)) * (.22 if abierto else .18)

def shaker():
    t = T(.09); return hp(ruido(.09), 5000) * np.sin(np.pi * np.clip(t / .09, 0, 1)) ** 2 * .14

def cascabeles():
    t = T(.35); s = sum(np.sin(2 * np.pi * f * t + rng.random() * 6) for f in (5200, 6300, 7400, 8800))
    return (hp(ruido(.35), 6000) * .5 + s * .2) * np.exp(-t * 14) * .2

def saw(f, t, fase=0.0): return 2 * ((t * f + fase) % 1) - 1

def supersaw(f, d, voces=5, det=.011):
    t = T(d); return sum(saw(f * (1 + det * (k - (voces - 1) / 2) / ((voces - 1) / 2)), t, rng.random()) for k in range(voces)) / voces

def pluck(notas, d, brillo=5000, dec=4.5):
    t = T(d); x = sum(supersaw(hz(n), d) for n in notas) / len(notas)
    # filtro con envolvente: brillante al ataque, se cierra
    y = barrido_lp(x, lambda s: 500 + brillo * np.exp(-s * 9))
    return y * np.exp(-t * dec) * np.minimum(1, t * 300)

def pad(notas, d, fc=2200):
    t = T(d); x = sum(supersaw(hz(n), d, 7, .014) for n in notas) / len(notas)
    return lp(x, fc) * np.minimum(1, t / .25) * np.minimum(1, (d - t) / .2 + .0) .clip(0, 1) * .8

def bajo(n, d):
    t = T(d); f = hz(n)
    y = np.sin(2 * np.pi * f * t) * .8 + lp(saw(f, t), 600) * .45
    return np.tanh(y * 1.3) * np.exp(-t * 2.2) * np.minimum(1, t * 200) * np.minimum(1, (d - t) * 60).clip(0, 1)

def campana(n, d=1.2):
    t = T(d); f = hz(n)
    return np.sin(2 * np.pi * f * t + 2.2 * np.exp(-t * 5) * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t * 3.2) * np.minimum(1, t * 500)

def lead(n, d):
    t = T(d + .15); f = hz(n)
    x = np.sign(np.sin(2 * np.pi * f * t)) * .6 + saw(f * 1.005, t) * .4
    vib = 1
    return lp(x, 3500) * np.exp(-t * 3) * np.minimum(1, t * 250) * np.minimum(1, (d + .15 - t) * 30).clip(0, 1) * .55

# ---------------- efectos ----------------
def subida(d):
    t = T(d); x = ruido(d)
    y = barrido_lp(x, lambda s: 300 + 9000 * (s / d) ** 2) * (t / d) ** 1.5 * .5
    y += np.sin(2 * np.pi * np.cumsum(200 + 1000 * (t / d) ** 2) / SR) * (t / d) ** 2 * .12
    return y

def impacto():
    t = T(2.2); y = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t * 6)) / SR) * np.exp(-t * 2.2)
    y += lp(ruido(2.2), 1800) * np.exp(-t * 5) * .6
    return reverb(np.tanh(y * 1.5), 2.2, .3) * .9

def whoosh(d=.5):
    t = T(d); x = ruido(d)
    return barrido_lp(x, lambda s: 400 + 6000 * np.sin(np.pi * s / d)) * np.sin(np.pi * t / d) ** 2 * .45

def pop():
    t = T(.12); return np.sin(2 * np.pi * np.cumsum(1300 - 900 * t / .12) / SR) * np.exp(-t * 35) * .45

def golpe_seco():  # cajón que se cierra / sello
    t = T(.4); return np.tanh((np.sin(2 * np.pi * 65 * t) * np.exp(-t * 12) + lp(ruido(.4), 1500) * np.exp(-t * 30) * .8) * 1.5) * .9

def caja_registradora():
    t = T(1.1); y = lp(ruido(1.1), 3500) * np.exp(-t * 60) * .8
    j = int(.07 * SR); tb = t[:len(t) - j]
    y[j:] += sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * dd) for f, a, dd in ((2093, 1, 4), (3140, .6, 6), (4186, .35, 8))) * .7
    return y

def alarma(d=1.5):  # despertador
    t = T(d); tono = np.sign(np.sin(2 * np.pi * 2400 * t)) * .5 + np.sin(2 * np.pi * 2400 * t) * .5
    gate = ((t * 8) % 1 < .5) * ((t * 2) % 1 < .6)
    return lp(tono * gate, 5000) * .22

def rebobinar(d=1.6):  # cinta rebobinando: chirrido que sube y baja + ruido
    t = T(d); f = 300 + 2500 * np.abs(np.sin(np.pi * t / d * 3))
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * .25 + bp(ruido(d), 1500, 6000) * .25
    return y * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 10).clip(0, 1)

def scratch():
    t = T(.35); f = 200 + 900 * np.abs(np.sin(t * 40))
    return bp(np.sin(2 * np.pi * np.cumsum(f) / SR) + ruido(.35) * .6, 300, 4000) * np.exp(-t * 6) * .5

def brillo_fx():
    t = T(1.4); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * 3) * a for f, a in ((1568, .22), (2093, .2), (2637, .16), (3136, .12), (4186, .08))) * np.minimum(1, t * 40)

def chasquido_cinta(d=.6):  # tape stop
    t = T(d); f = 220 * (1 - t / d) ** 2 + 20
    return lp(saw(1, t) * 0 + np.sin(2 * np.pi * np.cumsum(f) / SR), 1200) * (1 - t / d) * .5

# ---------------- arreglo ----------------
class Mezcla:
    def __init__(s, dur):
        n = int(dur * SR); s.dur = dur
        s.bat, s.baj, s.mus, s.fx = (np.zeros(n) for _ in range(4)); s.bombos = []

    def compases(s, desde, hasta):
        b = int(round(desde / (4 * BEAT)))
        while b * 4 * BEAT < hasta - 1e-6:
            yield b, b * 4 * BEAT; b += 1

    def bateria(s, desde, hasta, bombo_on=True, clap_on=True, hats=True, abierto=True, medio=False, shak=False, casc=False):
        for b, t0 in s.compases(desde, hasta):
            for k in range(16):
                t = t0 + k * S16
                if t < desde - 1e-6 or t >= hasta: continue
                if bombo_on and (k % 8 == 0 if medio else k % 4 == 0): poner(s.bat, bombo(), t); s.bombos.append(t)
                if clap_on and (k == 8 if medio else k in (4, 12)): poner(s.bat, clap(), t)
                if hats and k % 2 == 0 and k % 4 != 0 and abierto: poner(s.bat, hat(True), t, .7)
                if hats and k % 2 == 1: poner(s.bat, hat(), t, .8)
                if shak: poner(s.bat, shaker(), t, 1 if k % 2 else .6)
                if casc and k % 4 == 2: poner(s.bat, cascabeles(), t)

    def armonia(s, desde, hasta, prog, modo='pluck', patron=(0, 3, 6, 10, 12), g=1.0, bajo_on=True, bajo_patron=(2, 6, 10, 14)):
        for b, t0 in s.compases(desde, hasta):
            acorde, raiz = prog[b % len(prog)]
            if modo == 'pad': poner(s.mus, pad(acorde, 4 * BEAT), t0, .5 * g)
            else:
                for k in patron:
                    if desde <= t0 + k * S16 < hasta: poner(s.mus, pluck(acorde, .5), t0 + k * S16, .55 * g)
            if bajo_on:
                for k in bajo_patron:
                    if desde <= t0 + k * S16 < hasta: poner(s.baj, bajo(raiz, S16 * 1.7), t0 + k * S16, .9)

    def melodia(s, desde, hasta, frases, inst='lead', g=1.0, beat_unidad=False):
        """frases: lista por compás de (paso16, nota, largo16)."""
        for b, t0 in s.compases(desde, hasta):
            for paso, n, l in frases[b % len(frases)]:
                t = t0 + paso * S16
                if desde <= t < hasta:
                    snd = campana(n, max(.6, l * S16 * 2)) * .35 if inst == 'campana' else lead(n, l * S16)
                    poner(s.mus, snd, t, g)

    def cancion_libre(s, notas, desde, inst='campana', g=1.0):
        """notas: (nota, beats) en secuencia."""
        t = desde
        for n, bts in notas:
            if n: poner(s.mus, campana(n, max(.7, bts * BEAT * 1.6)) * .4 if inst == 'campana' else lead(n, bts * BEAT * .9), t, g)
            t += bts * BEAT

    def render(s, apagado=None):
        n = len(s.bat); t = np.arange(n) / SR
        sc = np.ones(n)
        for kt in s.bombos:
            i = int(kt * SR); m = min(n - i, int(.3 * SR))
            sc[i:i + m] = np.minimum(sc[i:i + m], 1 - .75 * np.exp(-np.arange(m) / SR * 14))
        mus = reverb(s.mus, 1.8, .22) * sc
        baj = s.baj * sc
        cuerpo = s.bat * .9 + baj * .85 + mus * .8
        if apagado: cuerpo = apagado(cuerpo)
        mix = cuerpo + s.fx
        mix = np.tanh(mix * 1.15) * .92
        mix /= np.abs(mix).max() + 1e-9
        # estéreo: la música más ancha
        d = int(.014 * SR)
        mus_r = np.concatenate([np.zeros(d), mus[:-d]]) * sc
        L = mix
        R = mix + (mus_r - mus) * .25 * .8
        st = np.stack([L, R], 1); st /= np.abs(st).max() + 1e-9
        return st * .95

# ---------------- temas ----------------
AM = [(['A3', 'C4', 'E4', 'G4'], 'A1'), (['F3', 'A3', 'C4', 'E4'], 'F1'), (['C4', 'E4', 'G4', 'B4'], 'C2'), (['G3', 'B3', 'D4', 'F#4'], 'G1')]
HOOK_AM = [
    [(0, 'E5', 2), (3, 'E5', 1), (4, 'D5', 2), (6, 'C5', 2), (8, 'A4', 3), (12, 'C5', 2), (14, 'D5', 2)],
    [(0, 'C5', 2), (3, 'C5', 1), (4, 'A4', 2), (6, 'C5', 2), (8, 'F5', 3), (12, 'E5', 2), (14, 'C5', 2)],
    [(0, 'E5', 2), (3, 'G5', 1), (4, 'E5', 2), (6, 'D5', 2), (8, 'C5', 3), (12, 'D5', 2), (14, 'E5', 2)],
    [(0, 'D5', 2), (3, 'B4', 1), (4, 'G4', 2), (6, 'B4', 2), (8, 'D5', 4), (12, 'E5', 4)]]

def tema_cafeteros(dur, cues):
    m = Mezcla(dur); drop = 2.0; fin = cues.get('fin', 17.0)
    m.bateria(0, drop, clap_on=False, abierto=False)
    m.armonia(0, drop, AM, g=.7, bajo_on=False)
    poner(m.fx, subida(drop), 0, .8)
    m.bateria(drop, fin)
    m.armonia(drop, fin, AM)
    m.melodia(drop + 8, fin, HOOK_AM, g=.7)
    m.melodia(drop, drop + 8, HOOK_AM, inst='campana', g=.8)
    m.armonia(fin, dur, AM, modo='pad', bajo_on=True, bajo_patron=(0, 8))
    m.bateria(fin, dur, bombo_on=True, hats=True, abierto=False, medio=True)
    m.melodia(fin, dur, HOOK_AM, inst='campana', g=.7)
    poner(m.fx, impacto(), drop, .7)
    for t, nombre in cues.get('fx', []): poner(m.fx, FX[nombre](), t, FXG.get(nombre, 1))
    def ap(x): return barrido_lp(x, lambda s: 900 + 15000 * min(1, max(0, (s - .2) / 1.8)) ** 2 if s < drop else 18000)
    return m.render(ap)

C_MAY = [(['C4', 'E4', 'G4', 'B4'], 'C2'), (['A3', 'C4', 'E4', 'G4'], 'A1'), (['F3', 'A3', 'C4', 'E4'], 'F1'), (['G3', 'B3', 'D4', 'F4'], 'G1')]
JB_ACORDES = [(['C4', 'E4', 'G4'], 'C2')] * 4 + [(['F3', 'A3', 'C4'], 'F1'), (['C4', 'E4', 'G4'], 'C2'), (['D4', 'F#4', 'A4', 'C5'], 'D2'), (['G3', 'B3', 'D4', 'F4'], 'G1')]
JINGLE = [('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('E5', 1), ('E5', 2), ('E5', 1), ('G5', 1), ('C5', 1.5), ('D5', .5), ('E5', 4),
          ('F5', 1), ('F5', 1), ('F5', 1.5), ('F5', .5), ('F5', 1), ('E5', 1), ('E5', 1), ('E5', .5), ('E5', .5), ('E5', 1), ('D5', 1), ('D5', 1), ('E5', 1), ('D5', 2), ('G5', 2)]

def tema_cajon(dur, cues):
    m = Mezcla(dur); build, drop, fin = cues['build'], cues['drop'], cues['fin']
    m.bateria(0, build, shak=True, casc=True)
    m.armonia(0, build, C_MAY, patron=(0, 3, 6, 10, 12), g=.8)
    m.melodia(2, build, [[(0, 'G5', 2), (4, 'E5', 2), (8, 'C5', 2), (12, 'E5', 2)], [(0, 'A5', 2), (4, 'E5', 2), (8, 'C5', 4)],
                         [(0, 'F5', 2), (4, 'A5', 2), (8, 'C6', 2), (12, 'A5', 2)], [(0, 'G5', 2), (4, 'B5', 2), (8, 'D6', 4)]], inst='campana', g=.5)
    # build: redoble que se acelera + subida
    for k in range(16):
        poner(m.bat, clap(), build + k * (drop - build) / 16, .4 + .5 * k / 16)
    m.armonia(build, drop, C_MAY, modo='pad', bajo_on=False, g=.8)
    poner(m.fx, subida(drop - build), build, .9)
    poner(m.fx, impacto(), drop, .9)
    m.bateria(drop, fin, shak=True, casc=True)
    m.armonia(drop, fin, JB_ACORDES, patron=(2, 6, 10, 14), g=.8)
    m.cancion_libre(JINGLE, drop, 'campana', 1.0)
    m.cancion_libre(JINGLE, drop + 16, 'lead', .7)
    m.armonia(fin, dur, C_MAY, modo='pad', bajo_patron=(0, 8))
    m.bateria(fin, dur, medio=True, casc=True)
    for t, nombre in cues.get('fx', []): poner(m.fx, FX[nombre](), t, FXG.get(nombre, 1))
    return m.render(lambda x: barrido_lp(x, lambda s: 18000 if s < build or s >= drop else 18000 - 15000 * ((s - build) / (drop - build)) ** .5 * 0 + 18000))

DMAY = [(['D4', 'F#4', 'A4', 'C#5'], 'D2'), (['A3', 'C#4', 'E4', 'G#4'], 'A1'), (['B3', 'D4', 'F#4', 'A4'], 'B1'), (['G3', 'B3', 'D4', 'F#4'], 'G1')]
HOOK_D = [
    [(0, 'F#5', 2), (2, 'A5', 2), (4, 'F#5', 2), (6, 'E5', 2), (8, 'D5', 4), (12, 'E5', 2), (14, 'F#5', 2)],
    [(0, 'E5', 2), (2, 'C#5', 2), (4, 'E5', 2), (6, 'A5', 2), (8, 'G#5', 4), (12, 'E5', 4)],
    [(0, 'D5', 2), (2, 'F#5', 2), (4, 'B5', 2), (6, 'A5', 2), (8, 'F#5', 4), (12, 'D5', 2), (14, 'E5', 2)],
    [(0, 'D5', 2), (2, 'B4', 2), (4, 'D5', 2), (6, 'G5', 2), (8, 'F#5', 4), (12, 'A5', 4)]]

def tema_mananas(dur, cues):
    m = Mezcla(dur); sin0, rew, drop, fin = cues['sin'], cues['rew'], cues['drop'], cues['fin']
    m.bateria(0, rew, medio=True, abierto=False)
    m.armonia(0, rew, DMAY, modo='pad', bajo_patron=(0, 10), g=.9)
    m.melodia(sin0, rew, HOOK_D, inst='campana', g=.45)
    poner(m.fx, rebobinar(drop - rew), rew, 1.0)
    poner(m.fx, impacto(), drop, .9)
    m.bateria(drop, fin, shak=True)
    m.armonia(drop, fin, DMAY)
    m.melodia(drop, fin, HOOK_D, g=.75)
    m.melodia(drop + 4, fin, HOOK_D, inst='campana', g=.4)
    m.armonia(fin, dur, DMAY, modo='pad', bajo_patron=(0, 8))
    m.bateria(fin, dur, medio=True)
    m.melodia(fin, dur, HOOK_D, inst='campana', g=.6)
    for t, nombre in cues.get('fx', []): poner(m.fx, FX[nombre](), t, FXG.get(nombre, 1))
    # parte "sin café": apagada (lowpass) y un poco desafinada; al rebobinar se corta; en el drop, todo abierto
    def ap(x):
        y = barrido_lp(x, lambda s: 650 if s < rew else (300 if s < drop else 18000))
        t = np.arange(len(y)) / SR
        y = y * np.where((t >= rew) & (t < drop), 0.15, 1.0)
        return y * np.where(t < rew, 1.25, 1.0)
    return m.render(ap)

FX = {'whoosh': whoosh, 'pop': pop, 'golpe': golpe_seco, 'caja': caja_registradora, 'alarma': alarma, 'scratch': scratch, 'brillo': brillo_fx,
      'impacto': impacto, 'cinta': chasquido_cinta}
FXG = {'whoosh': .8, 'pop': .8, 'golpe': 1.0, 'caja': .8, 'alarma': .9, 'scratch': .9, 'brillo': .8, 'impacto': .7, 'cinta': .8}

# momentos (s) de cada video; deben coincidir con src/*.tsx (cuadro / 30)
F = lambda c: c / 30
CUES = {
    'cafeteros': {'fin': F(510), 'fx': [(F(c) - .25, 'whoosh') for c in (150, 240, 330, 420, 510)] + [(F(c + 8), 'pop') for c in (60, 150, 240, 330, 420)]
                  + [(F(c + 36), 'golpe') for c in (60, 150, 240, 330, 420)] + [(F(560), 'brillo')]},
    'cajon': {'build': F(300), 'drop': F(360), 'fin': F(540),
              'fx': [(F(60 + 60 * k + 52), 'golpe') for k in range(4)] + [(F(60 + 60 * k + 10), 'pop') for k in range(4)]
                    + [(F(375), 'brillo'), (F(420), 'caja'), (F(540) - .25, 'whoosh')]},
    'mananas': {'sin': F(60), 'rew': F(300), 'drop': F(360), 'fin': F(600),
                'fx': [(F(62), 'alarma'), (F(135) - .2, 'scratch'), (F(210) - .2, 'scratch'), (F(300), 'cinta'), (F(362), 'brillo'),
                       (F(435) - .25, 'whoosh'), (F(510) - .25, 'whoosh'), (F(600) - .25, 'whoosh')]},
}
TEMAS = {'cafeteros': tema_cafeteros, 'cajon': tema_cajon, 'mananas': tema_mananas}

def guardar(st, ruta):
    datos = (np.clip(st, -1, 1) * 32767).astype('<i2')
    with wave.open(ruta, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(datos.tobytes())

def main(tema, entrada, salida):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', entrada], capture_output=True, text=True).stdout)
    st = TEMAS[tema](dur, CUES[tema])
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); guardar(st, wav)
        if entrada.endswith('.wav') or salida.endswith('.wav'):
            os.replace(wav, salida); return
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', entrada, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '21', '-preset', 'slow',
                        '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
    print('listo', salida)

if __name__ == '__main__':
    main(*sys.argv[1:4])
