"""17 · Mi top 3 de regalos para Navidad (chiste: los tres son la Magnifica S)."""
import sys, numpy as np
from c5 import *
import sonido2 as S2
from PIL import Image
# voz: cortes con pausas extra para el remate
CUTS = [(0, 23.55, 0.0), (23.55, 27.7, 0.8), (27.7, 99, 1.5)]   # (desde, hasta, corrimiento extra)
LEAD = 0.3
shots = [
    Shot('g_crema', 5.3, src=0.0, zoom=(1.0, 1.08)),
    Shot('g_tolva', 6.5, src=0.0, zoom=(1.0, 1.12)),
    Shot('g_espre', 6.55, src=0.0, speed=0.9, zoom=(1.02, 1.08)),
    Shot('g_cocina', 6.35, src=0.0, speed=0.75, zoom=(1.0, 1.1)),
    Shot('g_crema', 4.8, src=1.0, zoom=(1.12, 1.18)),
    Shot('g_espre', 4.3, src=2.0, zoom=(1.08, 1.14), blur=18, dark=0.25),
]
def flash(img, tl, t0, d=0.22):
    if t0 <= tl < t0 + d:
        a = int(200 * (1 - (tl - t0) / d)); img.alpha_composite(Image.new('RGBA', img.size, (255, 255, 255, a)))
def puesto(img, tl, n, tm, tp, l1, l2):
    top_grad(img, 225, 1250)
    R(img, tl, [(0, 'e', f'Puesto {n}'), (0, 'B', f'#{n}'), (tm, 'T', 'Magnifica S', True), (tp, 's', l1), (tp + 0.15, 's', l2)], False, grad=False)
def ov(img, t, k, tl):
    if k == 0:
        top_grad(img, 120, 1100)
        R(img, tl, [(0, 'e', 'Navidad 2026'), (0.1, 'T', 'Mi top 3'), (0.25, 'T', 'de regalos para'), (0.4, 'T', 'esta Navidad.', True), (3.75, 's', 'Totalmente objetivo.')], False)
    elif k == 1: puesto(img, tl, 3, 1.32, 3.32, 'Para tu viejo, que sigue', 'tomando café de frasco.')
    elif k == 2: puesto(img, tl, 2, 1.22, 3.14, 'Para tu suegra, así deja', 'de opinar del café de tu casa.')
    elif k == 3:
        puesto(img, tl, 1, 1.94, 3.63, 'Para vos,', 'que te la merecés.'); flash(img, tl, 1.94)
    elif k == 4:
        top_grad(img, 225, 1200)
        R(img, tl, [(0.4, 'T', 'Sí, son las tres'), (0.55, 'T', 'iguales.', True), (2.1, 's', 'Es la que vendo.'), (2.35, 's', '¿Qué esperabas?')], False, grad=False); top_grad(img, 225, 1200) if False else None
    elif k == 5:
        R(img, tl, [(0, 'e', 'Magnifica S · Café en tu Casa'), (0.2, 't', 'Mandáselo a quien'), (0.35, 't', 'te tiene que hacer'), (0.5, 't', 'un regalo.', True)], False)
if __name__ == '__main__':
    ST = [0]; [ST.append(ST[-1] + s.dur) for s in shots]; total = ST[-1]; n = int(total * SR)
    v = load_wav('voz/r17_t.wav'); vt = np.zeros((n, 2), np.float32); spans = []
    for a, b, sh in CUTS:
        seg = v[int(a * SR):int(min(b, len(v) / SR) * SR)].copy(); f = int(0.02 * SR)
        seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]
        i = int((a + LEAD + sh) * SR); vt[i:i + len(seg)] += seg[:n - i]; spans.append((a + LEAD + sh, b + LEAD + sh))
    m = load_wav('mus48_tarde.wav'); m = np.concatenate([m] * int(np.ceil(n / len(m))))[:n].copy(); m = S2.hp(m, 70) * 0.8
    env_v = np.abs(vt).max(1); win = int(0.25 * SR); act = np.convolve(env_v > 0.02, np.ones(win), 'same') > 0
    g = np.where(act, 0.30, 1.0); g = np.convolve(g, np.ones(int(0.15 * SR)) / int(0.15 * SR), 'same')
    rv = ST[3] + 1.94  # revelación del puesto 1
    a0 = int(ST[3] * SR); g[a0:int(rv * SR)] *= np.linspace(1, 0.35, int(rv * SR) - a0)
    out = (m * g[:, None]).astype(np.float32)
    def add(t0, s):
        i = int(t0 * SR); j = min(n, i + len(s))
        if j > i: out[i:j] += s[:j - i]
    rng = np.random.default_rng(3)
    def snare(gn, d=0.12):
        k = int(d * SR); x = rng.standard_normal(k) * np.exp(-np.arange(k) / (0.035 * SR)); x = S2.bp(x, 1200, 7000) * gn
        return np.stack([x, x], 1).astype(np.float32)
    def cym(gn, d=1.6):
        k = int(d * SR); x = rng.standard_normal(k) * np.exp(-np.arange(k) / (0.45 * SR)); x = S2.hp(np.stack([x, x * 0.9], 1), 5000) * gn
        return x.astype(np.float32)
    add(0, S2.sub(0.3)); add(0, S2.whoosh(0.06, 0.6))
    for c in ST[1:-1]: add(c - 0.25, S2.whoosh(0.07, 0.45))
    for j, c in enumerate(ST[1:4]):  # golpe en cada número
        add(c + 0.02, S2.sub(0.22))
    t = ST[3] + 0.3; dt = 0.11  # redoblante que acelera hasta la revelación
    while t < rv - 0.02: add(t, snare(0.05 + 0.10 * (t - ST[3]) / 1.94)); t += dt; dt = max(0.04, dt * 0.93)
    add(rv, S2.sub(0.4)); add(rv, cym(0.10)); add(rv, S2.stinger(0.07))
    for k2, tms in [(1, [1.32, 3.32]), (2, [1.22, 3.14]), (3, [3.63]), (4, [0.4, 2.1]), (5, [0.2])]:
        for x in tms: add(ST[k2] + x, S2.pop(0.04))
    bad = 27.52 + LEAD + 0.8 + 0.08  # ba-dum-tss
    add(bad, snare(0.14)); add(bad + 0.14, S2.sub(0.25)); add(bad + 0.14, snare(0.12)); add(bad + 0.30, cym(0.09, 1.2))
    add(total - 1.8, S2.stinger(0.09))
    out += vt
    fo = int(0.9 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]; out /= max(1.0, np.abs(out).max() / 0.95)
    write_wav('a_r17_raw.wav', out); master('a_r17_raw.wav', 'a_r17.wav')
    print('spans', [(round(a, 2), round(b, 2)) for a, b in spans], 'ST', [round(x, 2) for x in ST])
    render(shots, ov, f'{D}/r17_top3.mp4', total, audio=f'{D}/a_r17.wav')
