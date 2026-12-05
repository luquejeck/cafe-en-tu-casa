"""Reel 7 'Cápsula vs. grano': calidad, sin precios. 12 s."""
from engine import *
import math
TOTAL = 12.0
GRIS = (150, 150, 156); GRANO = (92, 58, 34); GRANO_L = (120, 80, 50)
shots = [
    Shot('espresso', 2.6, src=0.6, blur=26, dark=0.5),                     # 0   gancho: gramos
    Shot('frente', 2.4, src=0.0, blur=26, dark=0.5),                       # 2.6 cuándo se muele
    Shot('espresso', 2.4, src=1.0, speed=0.6, zoom=(1.05, 1.14)),          # 5.0 vos elegís el café
    Shot('vapor', 2.2, src=2.0, zoom=(1.0, 1.1), center=(0.6, 0.45)),      # 7.4 leche de verdad
    Shot('general', 2.4, src=0.6),                                         # 9.6 cierre
]
LX, RX = 330, 750

def capsula(img, cx, cy, s=1.0, a=1.0):
    d = ImageDraw.Draw(img); A = int(255 * a)
    top, bot, h = 150 * s, 80 * s, 120 * s
    d.ellipse((cx - top / 2 - 12 * s, cy - h / 2 - 16 * s, cx + top / 2 + 12 * s, cy - h / 2 + 16 * s), fill=(205, 205, 210, A))
    d.polygon([(cx - top / 2, cy - h / 2), (cx + top / 2, cy - h / 2), (cx + bot / 2, cy + h / 2), (cx - bot / 2, cy + h / 2)], fill=GRIS + (A,))
    d.ellipse((cx - bot / 2, cy + h / 2 - 14 * s, cx + bot / 2, cy + h / 2 + 14 * s), fill=(120, 120, 126, A))
    d.line([(cx - top / 2 + 8 * s, cy - h / 2 + 8 * s), (cx - bot / 2 + 6 * s, cy + h / 2 - 8 * s)], fill=(230, 230, 235, A), width=max(2, int(5 * s)))

def granos(img, cx, cy, s=1.0, a=1.0, n=7):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); A = int(255 * a)
    pos = [(-70, 30, 20), (0, 40, -15), (70, 28, 35), (-38, -20, -40), (36, -18, 10), (0, -70, 60), (-90, -40, 80), (95, -35, -60)][:n]
    for dx, dy, ang in pos:
        g = Image.new('RGBA', (int(110 * s), int(80 * s)), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.ellipse((2, 2, g.width - 2, g.height - 2), fill=GRANO + (A,), outline=GRANO_L + (A,), width=max(2, int(3 * s)))
        gd.arc((g.width * 0.2, g.height * 0.25, g.width * 0.8, g.height * 0.75), 200, 340, fill=(40, 22, 12, A), width=max(3, int(6 * s)))
        gd.arc((g.width * 0.2, g.height * 0.25, g.width * 0.8, g.height * 0.75), 20, 160, fill=(40, 22, 12, A), width=max(3, int(6 * s)))
        g = g.rotate(ang, expand=True, resample=Image.BICUBIC)
        lay.alpha_composite(g, (int(cx + dx * s - g.width / 2), int(cy + dy * s - g.height / 2)))
    img.alpha_composite(lay)

def pop(tl, t0, d=0.3):
    p = ease((tl - t0) / d); return p

def footer(img, t):
    if 0.4 < t < 9.6:
        T(img, 1, 0, 'Valores aproximados: varían según la marca y la receta.', 26, 1520, weight='Medium', display=False, track=0, alpha=0.85)

def ov(img, t, k, tl):
    if k in (2, 3, 4): top_grad(img)
    if k == 0:
        T(img, tl, 0.0, 'Cápsula vs. grano', 100, 300, weight='Bold', rise=0, dur_in=0.01)
        epi(img, tl, 0.0, 'café en cada espresso', 430, dur_in=0.01)
        capsula(img, LX, 680, 1.0, min(1, tl / 0.15 + 0.01))
        granos(img, RX, 680, 1.0, min(1, tl / 0.15 + 0.01))
        T(img, tl, 0.0, '~5 g', 150, 860, x=LX, weight='Bold', rise=0, dur_in=0.01)
        n = 5 + (9 - 5) * ease(min(1, max(0, tl - 0.3) / 0.6))
        T(img, tl, 0.3, f'{int(round(n)) - 2 if n > 7 else int(round(n))}–{int(round(n))} g' if n >= 7 else f'{int(round(n))} g', 150, 860, x=RX, weight='Bold', rise=0, dur_in=0.1, underline=tl > 1.0)
        T(img, tl, 0.0, 'Cápsula', 48, 1060, x=LX, weight='SemiBold', display=False, track=0, rise=0, dur_in=0.01)
        T(img, tl, 0.0, 'Portafiltro', 48, 1060, x=RX, weight='SemiBold', display=False, track=0, rise=0, dur_in=0.01)
    elif k == 1:
        epi(img, tl, 0.0, 'cuándo se muele', 300, dur_in=0.15)
        capsula(img, LX, 560, 0.75); granos(img, RX, 560, 0.75)
        T(img, tl, 0.2, 'Meses antes,', 64, 740, x=LX, weight='SemiBold')
        T(img, tl, 0.35, 'en fábrica.', 64, 820, x=LX, weight='SemiBold')
        T(img, tl, 0.9, 'En el', 64, 740, x=RX, weight='Bold')
        T(img, tl, 1.05, 'momento.', 64, 820, x=RX, weight='Bold', underline=True)
        T(img, tl, 1.4, 'Recién molido, el aroma está entero.', 46, 980, weight='Medium', display=False, track=0)
    elif k == 2:
        epi(img, tl, 0.1, 'y vos elegís el café', 300)
        T(img, tl, 0.3, 'El tostador,', 92, 350, weight='SemiBold')
        T(img, tl, 0.7, 'el origen', 92, 455, weight='SemiBold')
        T(img, tl, 1.1, 'y la fecha de tueste.', 92, 560, weight='Bold', underline=True)
    elif k == 3:
        epi(img, tl, 0.1, 'con el vapor', 300)
        T(img, tl, 0.25, 'Leche de verdad,', 92, 350, weight='Bold')
        T(img, tl, 0.7, 'espumada al momento.', 76, 465, underline=True)
    elif k == 4:
        T(img, tl, 0.1, 'Café de cafetería,', 88, 300, weight='SemiBold')
        T(img, tl, 0.4, 'en tu casa.', 88, 405, weight='Bold', underline=True)
        T(img, tl, 0.9, '¿Cápsula o grano? Comentá.', 54, 560, weight='SemiBold', display=False, track=0)
        pill(img, tl, 1.3, 'Escribinos por WhatsApp', 1330)
    footer(img, t)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m117.wav')
        ev = [(0.0, sfx_ding(0.22)), (0.0, sfx_boom(0.4)), (0.3, sfx_tick(0.25)), (0.9, sfx_tick(0.25)),
              (5.0, clip_audio('bbd4c82b', 1.0, 2.4) * 0.35), (7.4, clip_audio('d54c509a', 2.0, 2.2) * 0.35), (3.5, sfx_ding(0.12))]
        for c in (2.45, 4.85, 7.25, 9.45): ev.append((c, sfx_whoosh(0.15)))
        x = mix(TOTAL, m, ev); write_wav('a7_raw.wav', x); master('a7_raw.wav', 'a7.wav')
    else:
        render(shots, ov, f'{D}/v7_grano.mp4', TOTAL, audio=f'{D}/a7.wav')
