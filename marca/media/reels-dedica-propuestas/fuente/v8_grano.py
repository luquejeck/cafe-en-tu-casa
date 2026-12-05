"""Reel 8 'Cápsula vs. grano' con tomas nuevas de Flow (Magnifica S). Texto tinta sobre fondos claros."""
from engine import *
INK2 = (29, 29, 31); OLV = (91, 110, 50)
shots = [
    Shot('g_ganch', 2.6, speed=0, zoom=(1.0, 1.04), center=(0.5, 0.68)),   # 0
    Shot('g_capsu', 2.0, speed=0, zoom=(1.03, 1.09)),                     # 2.6
    Shot('g_tolva', 2.0, speed=0, zoom=(1.0, 1.06), center=(0.6, 0.6)),   # 4.6
    Shot('g_espre', 2.6, src=1.6),                                        # 6.6
    Shot('g_crema', 1.6, src=2.2),                                        # 9.2
    Shot('g_cocina', 2.8, src=0.6),                                       # 10.8
]
TOTAL = sum(s.dur for s in shots)

_wg = {}
def white_grad(img, strength=200, h=820):
    if (strength, h) not in _wg:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for y in range(h): d.line([(0, y), (W, y)], fill=(250, 250, 248, int(strength * (1 - y / h) ** 1.5)))
        _wg[(strength, h)] = g
    img.alpha_composite(_wg[(strength, h)])

def I(img, t, t0, txt, size, y, **k):  # texto tinta, sin sombra
    k.setdefault('color', INK2); k.setdefault('shadow', False); T(img, t, t0, txt, size, y, **k)
def epi2(img, t, t0, txt, y, **k):
    T(img, t, t0, txt.upper(), 38, y, weight='Bold', color=OLV, track=0.08, display=False, rise=20, shadow=False, **k)

def ov(img, t, k, tl):
    if k == 0:
        white_grad(img, 150)
        I(img, tl, 0.0, 'Cápsula vs. grano', 104, 300, weight='Bold', rise=0, dur_in=0.01)
        epi2(img, tl, 0.0, 'café en cada espresso', 432, dur_in=0.01)
        I(img, tl, 0.0, '~5 g', 120, 1040, x=245, weight='Bold', rise=0, dur_in=0.01)
        n = 5 + 4 * ease(min(1, max(0, tl - 0.35) / 0.6))
        txt = f'{int(n)} g' if n < 7 else f'7–{int(round(n))} g'
        I(img, tl, 0.35, txt, 120, 1070, x=820, weight='Bold', rise=0, dur_in=0.1, underline=tl > 1.0)
        I(img, 1, 0, 'Valores aproximados: varían según la marca y la receta.', 26, 1530, weight='Medium', display=False, track=0, alpha=0.7)
    elif k == 1:
        epi2(img, tl, 0.0, 'la cápsula', 300, dur_in=0.15)
        I(img, tl, 0.1, 'Molida y sellada', 96, 350, weight='Bold')
        I(img, tl, 0.45, 'meses antes.', 96, 460, weight='Bold', underline=True)
    elif k == 2:
        white_grad(img, 245, 1000)
        epi2(img, tl, 0.0, 'el grano', 300, dur_in=0.15)
        I(img, tl, 0.1, 'Se muele', 96, 350, weight='Bold')
        I(img, tl, 0.4, 'en el momento.', 96, 460, weight='Bold', underline=True)
    elif k == 3:
        top_grad(img, 170, 1000)
        epi(img, tl, 0.1, 'recién molido', 300)
        T(img, tl, 0.3, 'El aroma,', 100, 350, weight='Bold')
        T(img, tl, 0.7, 'entero.', 100, 465, weight='Bold', underline=True)
    elif k == 4:
        white_grad(img, 170, 700)
        I(img, tl, 0.05, 'Y el café', 96, 330, weight='Bold')
        I(img, tl, 0.35, 'lo elegís vos.', 96, 440, weight='Bold', underline=True)
    elif k == 5:
        white_grad(img, 230, 900)
        epi2(img, tl, 0.1, "De'Longhi Magnifica S", 290)
        I(img, tl, 0.25, 'Muele el grano', 88, 340, weight='SemiBold')
        I(img, tl, 0.55, 'en cada taza.', 88, 445, weight='Bold', underline=True)
        I(img, tl, 1.1, '¿Cápsula o grano? Comentá.', 50, 590, weight='SemiBold', display=False, track=0)
        pill(img, tl, 1.4, 'Escribinos por WhatsApp', 690)

if __name__ == '__main__':
    import sys
    st = [0]; [st.append(st[-1] + s.dur) for s in shots]
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m117.wav')
        ev = [(0.0, sfx_ding(0.2)), (0.0, sfx_boom(0.35)), (0.4, sfx_tick(0.2)), (0.95, sfx_tick(0.25)),
              (st[3], clip_audio('bbd4c82b', 1.0, 2.6) * 0.4), (st[4], clip_audio('bbd4c82b', 3.6, 1.6) * 0.15)]
        for c in st[1:-1]: ev.append((c - 0.15, sfx_whoosh(0.12)))
        x = mix(TOTAL, m, ev); write_wav('a8_raw.wav', x); master('a8_raw.wav', 'a8.wav')
    else:
        render(shots, ov, f'{D}/v8_grano.mp4', TOTAL, audio=f'{D}/a8.wav')
        print(TOTAL, st)
