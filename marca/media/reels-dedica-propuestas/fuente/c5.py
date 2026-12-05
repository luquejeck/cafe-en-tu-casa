"""Base común para los 5 reels educativos."""
from engine import *
from v9_quiz import white_grad, I, epi2
SZ = {'e': 38, 'T': 100, 't': 84, 's': 70, 'm': 48, 'B': 190, 'S': 60}
def R(img, tl, items, light, y0=290, grad=True):
    """items: (t0, kind, text[, ul]) apilados desde y0. light=True -> texto tinta sobre fondo claro."""
    if grad: (white_grad(img, 230, 1000) if light else top_grad(img, 185, 1100))
    y = y0
    for it in items:
        t0, k, txt = it[:3]; ul = len(it) > 3 and it[3]
        sz = SZ[k]
        if k == 'e':
            if light: epi2(img, tl, t0, txt, y)
            else: epi(img, tl, t0, txt, y)
            y += 58; continue
        w = {'T': 'Bold', 't': 'Bold', 'B': 'Bold', 's': 'SemiBold', 'm': 'Medium', 'S': 'SemiBold'}[k]
        disp = k not in ('m', 'S')
        kw = dict(weight=w, underline=ul, display=disp, track=-0.035 if disp else 0)
        if light: I(img, tl, t0, txt, sz, y, **kw)
        else: T(img, tl, t0, txt, sz, y, **kw)
        y += int(sz * (1.16 if disp else 1.35))
def note(img, txt, light=True, y=1530):
    (I if light else T)(img, 1, 0, txt, 26, y, weight='Medium', display=False, track=0, alpha=0.8)
def run(name, shots, ov, music, extra_ev=()):
    import sys
    total = sum(s.dur for s in shots); st = [0]; [st.append(st[-1] + s.dur) for s in shots]
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav(music); ev = [(0.0, sfx_boom(0.3)), (0.0, sfx_ding(0.16))] + [(st[i] + d, f) for i, d, f in extra_ev]
        for c in st[1:-1]: ev.append((c - 0.12, sfx_whoosh(0.1)))
        x = mix(total, m, ev); write_wav(f'a_{name}_raw.wav', x); master(f'a_{name}_raw.wav', f'a_{name}.wav')
    else:
        render(shots, ov, f'{D}/{name}.mp4', total, audio=f'{D}/a_{name}.wav'); print(name, round(total, 1), [round(s, 1) for s in st])
