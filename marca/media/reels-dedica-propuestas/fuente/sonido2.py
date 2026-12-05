"""Diseño sonoro v2: curva de energía (gancho filtrado, caída + riser antes del re-gancho, sello final),
SFX orgánicos sincronizados a cada texto, foley real y room tone. Todo sintetizado o de nuestras tomas."""
import sys, importlib, numpy as np
from scipy.signal import butter, sosfilt
import c5
from engine import SR, load_wav, clip_audio, write_wav, master
RNG = np.random.RandomState(7)
def st(y, pan=0.0):
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    return np.stack([y * l * 1.41, y * r * 1.41], 1).astype(np.float32)
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'bandpass', fs=SR, output='sos'), x)
def lp(x, f): return sosfilt(butter(2, f, 'lowpass', fs=SR, output='sos'), x, axis=0)
def hp(x, f): return sosfilt(butter(2, f, 'highpass', fs=SR, output='sos'), x, axis=0)
def env(n, a, d):
    t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t * d)

def pop(g=0.10, f0=950, f1=520):
    n = int(SR * 0.09); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t * 60)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 45) + bp(RNG.randn(n), 1500, 5000) * env(n, 0.0005, 300) * 0.15
    return st(y * g)
def tickwood(g=0.12):
    n = int(SR * 0.06); y = bp(RNG.randn(n), 1800, 3200) * env(n, 0.0005, 120) + np.sin(2 * np.pi * 1200 * np.arange(n) / SR) * env(n, 0.001, 90) * 0.4
    return st(y * g)
def whoosh(g=0.16, dur=0.5, pan=(-0.6, 0.6)):
    n = int(SR * dur); seg = 14; out = np.zeros(n); noise = RNG.randn(n + 2000)
    for i in range(seg):
        c = 300 * (12 ** (i / (seg - 1))); a, b = i * n // seg, (i + 1) * n // seg
        f = bp(noise[max(0, a - 1000):b + 1000], c * 0.7, min(c * 1.4, 18000))
        off = a - max(0, a - 1000); out[a:b] = f[off:off + (b - a)]
    e = np.sin(np.pi * np.arange(n) / n) ** 2
    y = out * e * g * 2.2; p = np.linspace(pan[0], pan[1], n)
    return np.stack([y * np.cos((p + 1) * np.pi / 4) * 1.41, y * np.sin((p + 1) * np.pi / 4) * 1.41], 1).astype(np.float32)
def riser(g=0.18, dur=1.4):
    n = int(SR * dur); t = np.arange(n) / SR; out = np.zeros(n); noise = RNG.randn(n + 2000); seg = 16
    for i in range(seg):
        c = 400 * (10 ** (i / (seg - 1))); a, b = i * n // seg, (i + 1) * n // seg
        f = bp(noise[a:b + 2000], c * 0.8, min(c * 1.3, 18000)); out[a:b] = f[1000:1000 + (b - a)]
    tone = np.sin(2 * np.pi * np.cumsum(180 + 520 * (t / dur) ** 2) / SR) * 0.25
    e = (t / dur) ** 2.5
    return st((out + tone) * e * g)
def sub(g=0.45):
    n = int(SR * 0.9); t = np.arange(n) / SR; f = 48 + 40 * np.exp(-t * 25)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 4.5) + bp(RNG.randn(n), 80, 400) * env(n, 0.001, 40) * 0.3
    return st(y * g)
def clink(g=0.07):
    n = int(SR * 1.2); t = np.arange(n) / SR
    y = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((2380, 1, 6), (5870, .5, 9), (8120, .3, 14)))
    return st(y * env(n, 0.001, 0) * g, 0.2)
def stinger(g=0.10):  # sello de marca: dos notas tipo marimba (sol y re)
    n = int(SR * 1.6); out = np.zeros(n)
    for i, f in enumerate((784, 1175)):
        a = int(i * 0.16 * SR); t = np.arange(n - a) / SR
        out[a:] += (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 20)) * np.exp(-t * 3.5)
    return st(out * g)
def amb(prefix, start, dur, g):
    x = clip_audio(prefix, start, dur); x = hp(lp(x, 4500), 120)
    f = int(0.08 * SR); x[:f] *= np.linspace(0, 1, f)[:, None]; x[-f:] *= np.linspace(1, 0, f)[:, None]
    return (x * g * 0.75).astype(np.float32)

def scan(mod, shots):
    """Corre el overlay sin dibujar y anota cuándo entra cada texto."""
    ev = {}; S = [0]; [S.append(S[-1] + s.dur) for s in shots]; cur = [0]
    def rec(kind):
        def f(*a, **k):
            if len(a) >= 4 and isinstance(a[2], (int, float)) and isinstance(a[3], str):
                t, t0, txt = a[1], a[2], a[3]
                if t >= t0 and t0 < shots[cur[0]].dur and (cur[0], t0) not in ev and t < 5:
                    ev[(cur[0], t0)] = (S[cur[0]] + max(0, t0), kind)
        return f
    noop = lambda *a, **k: None
    for m in (mod, c5):
        for nm, fn in (('T', rec('t')), ('I', rec('t')), ('epi', rec('e')), ('epi2', rec('e')), ('top_grad', noop), ('white_grad', noop),
                       ('note', noop), ('glass', noop), ('taza', noop), ('pill', noop)):
            if hasattr(m, nm): setattr(m, nm, fn)
    import engine; mod.ImageDraw = type('D', (), {'Draw': staticmethod(lambda *a: type('X', (), {'__getattr__': lambda s, n: noop})())})
    for i in range(int(S[-1] * 30)):
        t = i / 30
        while cur[0] + 1 < len(shots) and t >= S[cur[0] + 1]: cur[0] += 1
        try: mod.ov(None, t, cur[0], t - S[cur[0]])
        except Exception as e: pass
    return S, sorted(ev.values())

def build(name, music, rehook, foley, extra=()):
    cap = {}
    c5.run = lambda n, shots, ov, mu, ex=(): cap.update(shots=shots)
    mod = importlib.import_module(name)
    shots = cap['shots']; S, texts = scan(mod, shots); total = S[-1]; n = int(total * SR)
    m = load_wav(music)[:n].copy()
    if len(m) < n: m = np.concatenate([m, np.zeros((n - len(m), 2), np.float32)])
    m = hp(m, 70) * 0.85
    # gancho: música filtrada que se abre en el primer corte
    c = int(S[1] * SR); x = int(0.35 * SR); lpm = lp(m, 650) * 1.25
    w = np.ones(n); w[:c] = 0; w[c:c + x] = np.linspace(0, 1, x); m = lpm * (1 - w[:, None]) + m * w[:, None]
    # caída + riser antes del re-gancho
    r = int(S[rehook] * SR); a = r - int(1.3 * SR); g = np.ones(n)
    g[a:r] = np.linspace(1, 0.25, r - a); g[r:r + int(0.08 * SR)] = 0.25
    g[r + int(0.08 * SR):r + int(0.5 * SR)] = np.linspace(0.25, 1, int(0.42 * SR))
    m = m * g[:, None]
    out = m.astype(np.float32)
    def add(t0, s):
        i = int(t0 * SR); j = min(n, i + len(s))
        if j > i: out[i:j] += s[:j - i]
    add(0, sub(0.38)); add(0, whoosh(0.07, 0.6))
    for t0 in S[1:-1]:
        if abs(t0 - S[rehook]) > 0.01: add(t0 - 0.25, whoosh(0.085, 0.45, (-0.5, 0.5) if int(t0 * 10) % 2 else (0.5, -0.5)))
    add(S[rehook] - 1.4, riser(0.2, 1.4)); add(S[rehook], sub(0.42))
    for t0, kind in texts:
        if t0 < 0.05 or any(abs(t0 - s) < 0.06 for s in S): continue
        add(t0, pop(0.05, 1500, 900) if kind == 'e' else pop(0.085))
    for t0, s in foley: add(t0, s)
    for t0, s in extra: add(t0, s)
    add(S[-1] - 2.6, stinger(0.11))
    rt = amb('f9121a55', 0.5, 7.5, 0.18); rt = lp(rt, 3000)
    for k in range(0, n, len(rt) - SR):
        j = min(n, k + len(rt)); seg = rt[:j - k].copy(); f = min(len(seg), SR // 2)
        seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]; out[k:j] += seg
    fo = int(0.9 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    out /= max(1.0, np.abs(out).max() / 0.95)
    write_wav(f's2_{name}_raw.wav', out); master(f's2_{name}_raw.wav', f's2_{name}.wav')
    print(name, round(total, 1), 'textos:', len(texts), 'S:', [round(s, 1) for s in S])
    return S

if __name__ == '__main__':
    name = sys.argv[1]
    cfg = {
        'r11_receta': ('m100.wav', 4, lambda S: [(S[0], amb('bbd4c82b', 1.0, 3.6, 0.5)), (S[2], amb('bbd4c82b', 2.4, 3.4, 0.45)), (S[3], amb('bbd4c82b', 4.0, 3.6, 0.45))]
                       + [(S[3] + i * 0.11, tickwood(0.10)) for i in range(28)] + [(S[0] + 0.9, sub(0.4))]),
        'r12_crema': ('mus48_sobremesa.wav', 4, lambda S: [(S[0] + 0.3, clink(0.07)), (S[1], amb('bbd4c82b', 1.0, 3.2, 0.45)), (S[5], clink(0.06))]),
        'r13_cortos': ('m95.wav', 4, lambda S: [(S[4], amb('bbd4c82b', 1.0, 2.4, 0.45)), (S[5], amb('bbd4c82b', 3.4, 3.8, 0.4))]),
        'r14_heladera': ('mus48_manana.wav', 4, lambda S: [(S[0] + 0.7, sub(0.35)), (S[6] + 0.2, clink(0.06))]),
        'r15_amargo': ('mus48_tarde.wav', 3, lambda S: [(S[0], amb('bbd4c82b', 1.0, 3.4, 0.45)), (S[2], amb('bbd4c82b', 1.6, 3.6, 0.45)), (S[5], clink(0.05))]),
    }[name]
    cap = {}
    c5.run = lambda n, shots, ov, mu, ex=(): cap.update(shots=shots)
    m0 = importlib.import_module(name); S = [0]; [S.append(S[-1] + s.dur) for s in cap['shots']]
    del sys.modules[name]
    build(name, cfg[0], cfg[1], cfg[2](S))
