"""Reel 9 'Cápsula vs. grano' en formato quiz: más rápido y participativo."""
from engine import *
INK2 = (29, 29, 31); OLV = (91, 110, 50)
shots = [
    Shot('q_cap', 1.2, speed=0, zoom=(1.0, 1.06), punch=0.10, flash=True),   # 0 pregunta
    Shot('q_cap', 1.5, speed=0, zoom=(1.06, 1.12)),                          # 1 opciones
    Shot('q_capcut', 1.3, speed=0, zoom=(1.0, 1.05), punch=0.12, flash=True),# 2 respuesta
    Shot('q_bean', 1.4, speed=0, zoom=(1.0, 1.06), punch=0.10),              # 3 grano 7-9
    Shot('q_split', 1.9, speed=0, zoom=(1.0, 1.03)),                          # 4 split
    Shot('g_espre', 2.0, src=1.8),                                           # 5 espresso
    Shot('g_crema', 0.9, src=2.6, punch=0.08),                               # 6 crema
    Shot('g_cocina', 2.5, src=1.0),                                          # 7 cierre
]
TOTAL = sum(s.dur for s in shots)
ST = [0]; [ST.append(ST[-1] + s.dur) for s in shots]
_wg = {}
def white_grad(img, strength=200, h=820):
    if (strength, h) not in _wg:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for y in range(h): d.line([(0, y), (W, y)], fill=(250, 250, 248, int(strength * (1 - y / h) ** 1.5)))
        _wg[(strength, h)] = g
    img.alpha_composite(_wg[(strength, h)])
def I(img, t, t0, txt, size, y, **k):
    k.setdefault('color', INK2); k.setdefault('shadow', False); T(img, t, t0, txt, size, y, **k)
def epi2(img, t, t0, txt, y, **k):
    T(img, t, t0, txt.upper(), k.pop('size', 38), y, weight='Bold', color=OLV, track=0.08, display=False, rise=20, shadow=False, **k)

OPTS = [('A', '15 g'), ('B', '5 g'), ('C', '10 g')]
def opcion(img, t, t0, j, y, win=None):
    if t < t0: return
    p = ease((t - t0) / 0.25); lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0, x1 = 250, 830; ok = win is not None and win
    bad = win is not None and not win
    fill = (163, 194, 106, int(250 * p)) if ok else (255, 255, 255, int((150 if bad else 235) * p))
    d.rounded_rectangle((x0, y, x1, y + 120), 60, fill=fill)
    f = font('InterDisplay-Bold.otf', 62); col = INK2 + (int((110 if bad else 255) * p),)
    d.text((x0 + 60, y + 60), OPTS[j][0], font=f, fill=col, anchor='lm')
    d.text((x1 - 60, y + 60), OPTS[j][1], font=f, fill=col, anchor='rm')
    img.alpha_composite(lay, (int(-60 * (1 - p)), 0))

def ov(img, t, k, tl):
    if k in (0, 1):
        white_grad(img, 200, 900)
        I(img, t, 0.0, '¿Cuánto café trae', 96, 290, weight='Bold', rise=0, dur_in=0.01)
        I(img, t, 0.0, 'una cápsula?', 96, 395, weight='Bold', rise=0, dur_in=0.01, underline=True)
        if k == 1:
            for j in range(3): opcion(img, tl, 0.1 + j * 0.3, j, 560 + j * 150)
            I(img, tl, 1.0, 'Adiviná antes de que aparezca.', 44, 1030, weight='Medium', display=False, track=0)
    elif k == 2:
        white_grad(img, 180, 800)
        for j in range(3): opcion(img, 1, 0, j, 560 + j * 150, win=(j == 1))
        epi2(img, tl, 0.0, 'la respuesta', 300, dur_in=0.1)
        I(img, tl, 0.0, 'Unos 5 g.', 110, 350, weight='Bold', rise=0, dur_in=0.12, underline=True)
    elif k == 3:
        white_grad(img, 200, 800)
        epi2(img, tl, 0.0, 'un espresso de bar', 300, dur_in=0.12)
        n = 5 + 4 * ease(min(1, max(0, tl - 0.15) / 0.6))
        I(img, tl, 0.0, f'{int(n)} g' if n < 7 else f'7 a {int(round(n))} g', 150, 345, weight='Bold', rise=0, dur_in=0.1, underline=tl > 0.8)
    elif k == 4:
        white_grad(img, 220, 900)
        I(img, tl, 0.0, 'Cápsula', 64, 300, x=270, weight='Bold', rise=0, dur_in=0.15)
        I(img, tl, 0.0, 'Grano', 64, 300, x=810, weight='Bold', rise=0, dur_in=0.15)
        I(img, tl, 0.3, 'molida', 54, 395, x=270, weight='SemiBold', display=False, track=0)
        I(img, tl, 0.3, 'meses antes', 54, 460, x=270, weight='SemiBold', display=False, track=0)
        I(img, tl, 0.8, 'molido', 54, 395, x=810, weight='Bold', display=False, track=0)
        I(img, tl, 0.8, 'ahora mismo', 54, 460, x=810, weight='Bold', display=False, track=0, underline=True)
    elif k == 5:
        top_grad(img, 170, 1000)
        T(img, tl, 0.1, 'Más café', 104, 320, weight='Bold')
        T(img, tl, 0.5, 'y recién molido.', 84, 440, weight='Bold', underline=True)
    elif k == 7:
        white_grad(img, 230, 900)
        I(img, tl, 0.05, '¿Acertaste?', 110, 300, weight='Bold')
        I(img, tl, 0.4, 'Comentá A, B o C.', 70, 430, weight='SemiBold', underline=True)
        epi2(img, tl, 0.9, "De'Longhi Magnifica S · muele el grano", 590, size=34)
    if k in (2, 3):
        I(img, 1, 0, 'Valores aproximados: varían según la marca y la receta.', 26, 1530, weight='Medium', display=False, track=0, alpha=0.75)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m120.wav')
        ev = [(0.0, sfx_ding(0.2)), (0.0, sfx_boom(0.3))]
        for j in range(3): ev.append((ST[1] + 0.1 + j * 0.3, sfx_tick(0.3)))
        ev += [(ST[2], sfx_boom(0.45)), (ST[2], sfx_ding(0.25)), (ST[3] + 0.15, sfx_tick(0.2)), (ST[3] + 0.75, sfx_tick(0.25)),
               (ST[4] + 0.8, sfx_tick(0.2)), (ST[5], clip_audio('bbd4c82b', 1.0, 2.0) * 0.4), (ST[7], sfx_ding(0.15))]
        for c in ST[1:-1]: ev.append((c - 0.12, sfx_whoosh(0.12)))
        x = mix(TOTAL, m, ev); write_wav('a9_raw.wav', x); master('a9_raw.wav', 'a9.wav')
    else:
        render(shots, ov, f'{D}/v9_quiz.mp4', TOTAL, audio=f'{D}/a9.wav'); print(TOTAL, ST)
