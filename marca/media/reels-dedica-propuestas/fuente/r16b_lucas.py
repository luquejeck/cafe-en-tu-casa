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
    s = dict((x[0], x) for x in tl)[k]; add('lucas2', b - a, src=s[1] + a, **kw)
def gap_to(k):
    g = starts[k] - cur
    if g > 0.001: shots[-1].dur += g; globals()['cur'] = starts[k]
L = lambda k: dict((x[0], x) for x in tl)[k][2] - dict((x[0], x) for x in tl)[k][1]
face('H', 0, L('H'))
face('H2', 0, L('H2'))
gap_to('1'); face('1', 0, 2.9)
add('q_bean', 1.8, zoom=(1.0, 1.08)); add('g_tolva', L('1') - 4.7, zoom=(1.0, 1.06))
gap_to('2'); face('2', 0, 2.3); add('g_cocina', L('2') - 2.3, zoom=(1.0, 1.05))
gap_to('3'); face('3', 0, 1.4); add('g_espre', 2.6, src=1.0); face('3', 4.0, L('3'))
gap_to('4'); face('4', 0, L('4'))
gap_to('5'); face('5', 0, L('5') + 0.9, freeze=L('5') - 0.05)
# ---------- carteles: barra blanca abajo, tapa la franja de subtítulos viejos (y 1470-1560), lejos de la cara ----------
CARD = [  # (inicio, fin, epígrafe, [líneas de título], subrayar última)
 (0.0, starts['1'], 'Antes de comprar una cafetera', ['Las 5 preguntas', 'que siempre me hacen'], True),
 (starts['1'], starts['2'], '1 · ¿Qué café usa?', ['Café en grano,', 'molido en el momento'], False),
 (starts['2'], starts['3'], '2 · ¿Hace café con leche?', ['Sí: todas', 'espuman leche'], False),
 (starts['3'], starts['3'] + 4.3, '3 · ¿Es fácil de usar?', ['Un botón y listo'], True),
 (starts['3'] + 4.3, starts['4'], '3 · ¿Es fácil de usar?', ['Elegís intensidad', 'y tamaño de la taza'], False),
 (starts['4'], starts['5'], '4 · ¿Da trabajo mantenerla?', ['Muy poco: vaciás el', 'cajón y la bandeja'], False),
 (starts['5'], starts['5'] + 3.9, '5 · ¿Sirve para un negocio?', ['Si son pocos cafés', 'por día, sí'], True),
 (starts['5'] + 3.9, starts['5'] + 6.6, '¿Cuál te conviene?', ['Escribime y', 'elegimos juntos'], True),
 (starts['5'] + 6.6, TOTAL + 1, 'Compartilo', ['Mandáselo al que se', 'quiere comprar', 'una cafetera'], False),
]
TS, TSTEP, ES = 66, 78, 34
Y1, CX0, CX1, PAD_T, PAD_B = 1618, 14, 1066, 34, 52
def card_h(n): return PAD_T + 54 + n * TSTEP + PAD_B
_bg = {}
def bg(h):
    h = int(h)
    if h not in _bg:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([CX0 + 3, Y1 - h + 8, CX1 + 3, Y1 + 8], 36, fill=(0, 0, 0, 40))  # sombra suave
        d.rounded_rectangle([CX0, Y1 - h, CX1, Y1], 36, fill=(250, 250, 248, 250))
        _bg[h] = lay
        if len(_bg) > 200: _bg.clear()
    return _bg[h]
def fit(txt, size):
    f = font('InterDisplay-Bold.otf', size)
    while text_w(txt, f, -0.03) > 820 and size > 44: size -= 2; f = font('InterDisplay-Bold.otf', size)
    return size
def overlay(img, tg, k, tl_):
    for idx, (a, b, epi_, lines, ul) in enumerate(CARD):
        if not (a <= tg < b): continue
        t = tg - a; h = card_h(len(lines))
        if idx > 0:  # la barra cambia de alto suave, nunca desaparece
            ph = card_h(len(CARD[idx - 1][3])); h = ph + (h - ph) * ease(t / 0.25)
        img.alpha_composite(bg(h))
        y = Y1 - card_h(len(lines)) + PAD_T
        I(img, t, 0.05, epi_.upper(), ES, y, weight='Bold', color=(91, 110, 50), track=0.07, display=False, rise=14)
        y += 54
        size = min(fit(x, TS) for x in lines)
        for n, ln in enumerate(lines):
            I(img, t, 0.12 + 0.08 * n, ln, size, y, weight='Bold', display=True, track=-0.03, rise=22,
              underline=(ul and n == len(lines) - 1))
            y += TSTEP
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
    for a, b, *_ in CARD[1:]: addsig(a + 0.05, S2.pop(0.04))
    addsig(starts['5'] + 6.6, S2.stinger(0.08))
    out /= max(1.0, np.abs(out).max() / 0.95)
    write_wav('l16_raw.wav', out); master('l16_raw.wav', 'l16.wav')
build_audio()
render(shots, overlay, f'{D}/r16b_lucas.mp4', TOTAL, audio=f'{D}/l16.wav')
print('ok', round(sum(s.dur for s in shots), 2), round(TOTAL, 2))
