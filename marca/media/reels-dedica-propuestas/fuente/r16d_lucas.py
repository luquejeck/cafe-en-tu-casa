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
SAT = np.load('l2_sat.npy'); BAD = SAT < 40
BAD = np.convolve(BAD.astype(int), np.ones(9, int), 'same') > 0      # margen de 4 cuadros a cada lado
GOOD = np.nonzero(~BAD)[0]
def clean_src(t):
    i = int(round(t * 24))
    if 0 <= i < len(BAD) and not BAD[i]: return t
    return GOOD[np.argmin(np.abs(GOOD - i))] / 24
def face(k, a, b, **kw):  # tramo de cara sincronizado con la voz, salteando cuadros grises
    s = dict((x[0], x) for x in tl)[k]; s0 = s[1] + a
    fr = kw.pop('freeze', None)
    add('lucas2', b - a, srcfn=lambda t, s0=s0, fr=fr: clean_src(s0 + (min(t, fr) if fr is not None else t)), **kw)
def gap_to(k):
    g = starts[k] - cur
    if g > 0.001: shots[-1].dur += g; globals()['cur'] = starts[k]
L = lambda k: dict((x[0], x) for x in tl)[k][2] - dict((x[0], x) for x in tl)[k][1]
face('H', 0, L('H'))
add('g_espre', L('H2'), src=3.2, zoom=(1.0, 1.05))
gap_to('1'); face('1', 0, 2.9)
add('q_bean', 1.8, zoom=(1.0, 1.08)); add('g_tolva', L('1') - 4.7, zoom=(1.0, 1.06))
gap_to('2'); face('2', 0, 2.3); add('g_cocina', L('2') - 2.3, zoom=(1.0, 1.05))
gap_to('3'); face('3', 0, 1.4); add('g_crema', 2.6, src=0.5, zoom=(1.0, 1.05)); face('3', 4.0, L('3'))
gap_to('4'); face('4', 0, L('4'))
gap_to('5'); face('5', 0, L('5') + 0.9, freeze=L('5') - 0.05)
# ---------- carteles chicos (estilos 1, 2 y 3), una línea de título ----------
import sys
from PIL import ImageFilter
STYLE = int(sys.argv[1]) if len(sys.argv) > 1 else 1
CARD = [
 (0.0, starts['1'], 'Antes de comprar una cafetera', 'Las 5 preguntas de siempre'),
 (starts['1'], starts['2'], '1 · ¿Qué café usa?', 'Grano molido en el momento'),
 (starts['2'], starts['3'], '2 · ¿Hace café con leche?', 'Sí: todas espuman leche'),
 (starts['3'], starts['3'] + 4.3, '3 · ¿Es fácil de usar?', 'Un botón y listo'),
 (starts['3'] + 4.3, starts['4'], '3 · ¿Es fácil de usar?', 'Elegís intensidad y tamaño'),
 (starts['4'], starts['5'], '4 · ¿Da trabajo mantenerla?', 'Muy poco: vaciás el cajón'),
 (starts['5'], starts['5'] + 3.9, '5 · ¿Sirve para un negocio?', 'Sí, con pocos cafés por día'),
 (starts['5'] + 3.9, starts['5'] + 6.6, '¿Cuál te conviene?', 'Escribime y elegimos juntos'),
 (starts['5'] + 6.6, TOTAL + 1, 'Compartilo', 'Mandáselo al que quiere una cafetera'),
]
INK = (29, 29, 31); OLV = (91, 110, 50); CREMA = (250, 250, 248)
B0, B1 = 1448, 1584
def frosted(img, a):
    reg = img.crop((0, B0, W, B1)).filter(ImageFilter.GaussianBlur(28)).filter(ImageFilter.GaussianBlur(28))
    reg = Image.alpha_composite(reg.convert('RGBA'), Image.new('RGBA', reg.size, CREMA + (a,)))
    m = Image.new('L', reg.size, 255); d = ImageDraw.Draw(m)
    for k in range(18):
        d.line([(0, k), (W, k)], fill=int(255 * k / 18)); d.line([(0, reg.size[1] - 1 - k), (W, reg.size[1] - 1 - k)], fill=int(255 * k / 18))
    img.paste(reg, (0, B0), m)
def fitf(txt, size, maxw):
    f = font('InterDisplay-Bold.otf', size)
    while f.getlength(txt) > maxw and size > 34: size -= 2; f = font('InterDisplay-Bold.otf', size)
    return f
_lay = {}
def content(idx):
    if idx in _lay: return _lay[idx]
    _, _, epi_, title = CARD[idx]
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    fe = font('Inter-Bold.otf', 24 if STYLE == 1 else 22)
    if STYLE == 1:
        f = fitf(title, 50, 900)
        d.text((540, B0 + 38), epi_.upper(), font=fe, fill=OLV, anchor='mm')
        d.text((540, B0 + 88), title, font=f, fill=INK, anchor='mm')
    elif STYLE == 2:
        f = fitf(title, 46, 860)
        w = max(f.getlength(title), fe.getlength(epi_.upper())) + 80; x0 = 540 - w / 2
        d.rounded_rectangle([x0, B0 + 8, x0 + w, B1 - 8], 28, fill=CREMA + (250,))
        d.text((540, B0 + 40), epi_.upper(), font=fe, fill=OLV, anchor='mm')
        d.text((540, B0 + 86), title, font=f, fill=INK, anchor='mm')
    else:
        f = fitf(title, 44, 840)
        ew = fe.getlength(epi_.upper()) + 40
        d.rounded_rectangle([540 - ew / 2, B0 + 6, 540 + ew / 2, B0 + 42], 18, fill=CREMA + (240,))
        d.text((540, B0 + 24), epi_.upper(), font=fe, fill=OLV, anchor='mm')
        w = f.getlength(title) + 90; x0 = 540 - w / 2
        d.rounded_rectangle([x0, B0 + 52, x0 + w, B1 - 6], 38, fill=OLV + (245,))
        d.text((540, B0 + 92), title, font=f, fill=(255, 255, 255), anchor='mm')
    _lay[idx] = lay; return lay
def overlay(img, tg, k, tl_):
    if STYLE == 1:
        d = ImageDraw.Draw(img); d.rectangle([0, B0, W, B1], fill=CREMA + (246,)); d.rectangle([0, B0, W, B0 + 5], fill=OLV + (255,))
    else:
        frosted(img, 120 if STYLE == 2 else 90)
    for idx, (a, b, *_ ) in enumerate(CARD):
        if a <= tg < b:
            p = ease((tg - a) / 0.28); lay = content(idx)
            if p < 1:
                lay = lay.copy(); lay.putalpha(lay.split()[3].point(lambda v: int(v * p)))
            img.alpha_composite(lay, (0, int(12 * (1 - p))))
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
render(shots, overlay, f'{D}/r16_estilo{STYLE}.mp4', TOTAL, audio=f'{D}/l16.wav')
print('ok', round(sum(s.dur for s in shots), 2), round(TOTAL, 2))
