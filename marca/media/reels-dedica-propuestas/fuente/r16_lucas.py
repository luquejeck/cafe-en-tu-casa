"""Reel 16: '5 preguntas antes de comprar' reeditado (voz y cara reales de Lucas)."""
import numpy as np, subprocess
from PIL import ImageDraw
from engine import *
from v9_quiz import I
import sonido2 as S2
# ---------- cortes de la voz (tiempos del original) ----------
RAW = [('H', 53.20, 56.70), ('H2', 0.00, 0.76), ('1', 3.02, 9.55), ('2', 12.30, 17.35), ('3', 19.72, 28.70),
       ('4', 31.55, 38.25), ('5', 44.32, 52.75)]
v = load_wav('voz/lucas.wav'); mono = np.abs(v.mean(1))
def snap(t, w=0.12):
    a, b = int((t - w) * SR), int((t + w) * SR); a = max(a, 0); b = min(b, len(mono))
    win = int(0.02 * SR); e = np.convolve(mono[a:b], np.ones(win) / win, 'same')
    return (a + int(np.argmin(e))) / SR
SEGS = [(k, snap(a) if a > 0 else 0, snap(b) if b < 56.6 else 56.70) for k, a, b in RAW]
GAP = {'H2': 0.0}  # el gancho es una sola frase
starts, t = {}, 0.0; tl = []
for k, a, b in SEGS:
    t += GAP.get(k, 0.12) if tl else 0.0
    starts[k] = t; tl.append((k, a, b, t)); t += b - a
TOTAL = t + 0.9
print({k: round(s, 2) for k, s in starts.items()}, round(TOTAL, 1))
# ---------- tomas ----------
shots = []; cur = 0.0
def add(clip, dur, src=0.0, **kw):
    global cur; shots.append(Shot(clip, dur, src=src, **kw)); cur += dur
def face(k, a, b, **kw):  # tramo de cara sincronizado con la voz
    s = dict((x[0], x) for x in tl)[k]; add('lucas', b - a, src=s[1] + a, **kw)
def gap_to(k):
    g = starts[k] - cur
    if g > 0.001: shots[-1].dur += g; globals()['cur'] = starts[k]
L = lambda k: dict((x[0], x) for x in tl)[k][2] - dict((x[0], x) for x in tl)[k][1]
face('H', 0, L('H'), zoom=(1.08, 1.0), center=(0.5, 0.4))
face('H2', 0, L('H2'), zoom=(1.12, 1.12), center=(0.5, 0.4), punch=0.04)
gap_to('1'); face('1', 0, 2.9)
add('q_bean', 1.8, zoom=(1.0, 1.08)); add('g_tolva', L('1') - 4.7, zoom=(1.0, 1.06))
gap_to('2'); face('2', 0, 2.3); add('g_cocina', L('2') - 2.3, zoom=(1.0, 1.05))
gap_to('3'); face('3', 0, 1.4); add('g_espre', 2.6, src=1.0); face('3', 4.0, L('3'))
gap_to('4'); face('4', 0, L('4'), zoom=(1.1, 1.0), center=(0.5, 0.4), punch=0.05)
gap_to('5'); face('5', 0, L('5') + 0.9)
# ---------- textos (tarjeta blanca sobre el pecho, zona segura) ----------
CARD = [  # (inicio, fin, [(t0 relativo, tipo, texto)])
 (starts['H'] + 0.05, starts['1'], [(0.0, 'e', 'Antes de comprar una cafetera'), (0.2, 't', 'Las 5 preguntas'), (0.35, 'tu', 'que siempre me hacen')]),
 (starts['1'], starts['2'], [(0, 'e', '1 · ¿Qué café usa?'), (0.15, 't', 'Café en grano'), (1.3, 'm', 'Se muele en el momento:'), (1.3, 'm', 'más fresco, más aroma.')]),
 (starts['2'], starts['3'], [(0, 'e', '2 · ¿Hace café con leche?'), (0.15, 't', 'Todas espuman leche'), (1.2, 'm', 'Cappuccino, latte,'), (1.2, 'm', 'lo que quieras.')]),
 (starts['3'], starts['3'] + 4.3, [(0, 'e', '3 · ¿Es fácil de usar?'), (0.15, 't', 'Un botón y listo'), (1.4, 'm', 'Tu café en menos de un minuto.')]),
 (starts['3'] + 4.3, starts['4'], [(0, 'e', '3 · ¿Es fácil de usar?'), (0.0, 't', 'A tu gusto'), (0.4, 'm', 'Elegís intensidad'), (0.4, 'm', 'y tamaño de la taza.')]),
 (starts['4'], starts['5'], [(0, 'e', '4 · ¿Da trabajo mantenerla?'), (0.15, 't', 'Muy poco'), (1.2, 'm', 'Vaciás el cajón de residuos'), (1.2, 'm', 'y la bandeja. Nada más.')]),
 (starts['5'], starts['5'] + 3.9, [(0, 'e', '5 · ¿Sirve para un negocio?'), (0.15, 't', 'Con pocos cafés'), (0.15, 't', 'por día, sí'), (1.0, 'm', 'Peluquerías, consultorios, oficinas.')]),
 (starts['5'] + 3.9, TOTAL, [(0, 'e', '¿Cuál te conviene?'), (0.15, 't', 'Escribime y'), (0.15, 'tu', 'elegimos juntos'), (2.2, 'm', 'Mandáselo al que se quiere'), (2.2, 'm', 'comprar una cafetera.')]),
]
SZK = {'e': 34, 't': 70, 'tu': 70, 'm': 44}
STEP = {'e': 58, 't': 80, 'tu': 80, 'm': 56}
X0, X1 = 140, 940
def card_h(items): return 56 + sum(STEP[k] for _, k, _ in items) + 10
def overlay(img, tg, k, tl_):
    for a, b, items in CARD:
        if not (a <= tg < b): continue
        t = tg - a; h = card_h(items); y1 = 1550; y0 = y1 - h
        p = ease(t / 0.3); al = int(238 * p)
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([X0, y0 + int(24 * (1 - p)), X1, y1], 34, fill=(250, 250, 248, al))
        img.alpha_composite(lay)
        y = y0 + 34
        for t0, kk, txt in items:
            if kk == 'e':
                I(img, t, t0, txt.upper(), SZK[kk], y, weight='Bold', color=(91, 110, 50), track=0.07, display=False, rise=16)
            elif kk in ('t', 'tu'):
                I(img, t, t0, txt, SZK[kk], y, weight='Bold', display=True, track=-0.03, underline=(kk == 'tu'))
            else:
                I(img, t, t0, txt, SZK[kk], y, weight='Medium', display=False, track=0)
            y += STEP[kk]
# ---------- audio ----------
def build_audio():
    n = int(TOTAL * SR); out = np.zeros((n, 2), np.float32)
    def addsig(t0, sig):
        i = int(t0 * SR); j = min(n, i + len(sig))
        if j > i: out[i:j] += sig[:j - i]
    voice = np.zeros((n, 2), np.float32)
    for k, a, b, t0 in tl:
        s = v[int(a * SR):int(b * SR)].copy(); f = int(0.012 * SR)
        s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
        i = int(t0 * SR); voice[i:i + len(s)] += s[:n - i]
    write_wav('l16_voice_raw.wav', voice)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'l16_voice_raw.wav', '-af',
                    'highpass=f=85,afftdn=nf=-30,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=120,loudnorm=I=-16:TP=-2',
                    '-ar', str(SR), 'l16_voice.wav'], check=True)
    vc = load_wav('l16_voice.wav')[:n]; out[:len(vc)] += vc
    m = load_wav('mus48_manana.wav'); m = np.concatenate([m] * int(np.ceil(n / len(m))))[:n]
    m = S2.hp(m, 70) * 0.16
    r4 = starts['4']; a0 = int((r4 - 1.2) * SR); b0 = int(r4 * SR)
    g = np.ones(n); g[a0:b0] = np.linspace(1, 0.3, b0 - a0)
    fo = int(1.0 * SR); g[-fo:] *= np.linspace(1, 0, fo)
    out += m * g[:, None]
    addsig(0, S2.sub(0.25))
    for kk in ['1', '2', '3', '5']: addsig(starts[kk] - 0.2, S2.whoosh(0.05, 0.4))
    addsig(starts['4'] - 1.2, S2.riser(0.1, 1.2)); addsig(starts['4'], S2.sub(0.3))
    for a, b, items in CARD:
        seen = set()
        for t0, kk, _ in items:
            if t0 in seen: continue
            seen.add(t0); addsig(a + t0, S2.pop(0.025, 1500, 900) if kk == 'e' else S2.pop(0.04))
    addsig(starts['5'] + 3.9 + 2.2, S2.stinger(0.08))
    out /= max(1.0, np.abs(out).max() / 0.95)
    write_wav('l16_raw.wav', out); master('l16_raw.wav', 'l16.wav')
build_audio()
render(shots, overlay, f'{D}/r16_lucas.mp4', TOTAL, audio=f'{D}/l16.wav')
print('ok', round(sum(s.dur for s in shots), 2), round(TOTAL, 2))
