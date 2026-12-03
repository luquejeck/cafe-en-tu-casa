"""Reel 6 '¿Cortado, lágrima o café con leche?': educativo, sin precios. Vasos animados + tomas reales."""
from engine import *
TOTAL = 25.0
CAFE = (74, 44, 26); LECHE = (236, 226, 208); ESPUMA = (250, 247, 240)
CORTADO = [(0.62, CAFE), (0.28, LECHE), (0.10, ESPUMA)]
LAGRIMA = [(0.18, CAFE), (0.70, LECHE), (0.12, ESPUMA)]
CCL = [(0.48, CAFE), (0.44, LECHE), (0.08, ESPUMA)]

shots = [
    Shot('espresso', 3.5, src=0.6, blur=24, dark=0.45),                  # 0  gancho: 3 vasos
    Shot('espresso', 3.0, src=0.9, speed=0.6, zoom=(1.05, 1.15)),        # 3.5 todo empieza con un espresso
    Shot('frente', 4.0, src=0.0, blur=24, dark=0.45),                    # 6.5 cortado
    Shot('orbita', 4.0, src=0.0, blur=24, dark=0.45, speed=0.0),         # 10.5 lágrima
    Shot('general', 4.0, src=0.0, blur=24, dark=0.45, speed=0.0),        # 14.5 café con leche
    Shot('vapor', 3.0, src=2.0, zoom=(1.0, 1.1), center=(0.6, 0.45)),    # 18.5 vapor
    Shot('general', 3.5, src=0.6),                                       # 21.5 cierre
]

def glass(img, cx, by, w, h, layers, prog, label=None, num=None):
    """Vaso trapezoidal que se llena por capas (prog 0..1)."""
    d = ImageDraw.Draw(img); tw = w * 1.18
    def xat(y):  # semiancho a la altura y (desde abajo)
        return (w + (tw - w) * (y / h)) / 2
    acc = 0.0; total = sum(f for f, _ in layers)
    filled = prog * 0.92 * h
    for frac, col in layers:
        lh = frac / total * 0.92 * h
        y0, y1 = acc, min(acc + lh, filled)
        if y1 > y0:
            d.polygon([(cx - xat(y0), by - y0), (cx + xat(y0), by - y0), (cx + xat(y1), by - y1), (cx - xat(y1), by - y1)], fill=col + (255,))
        acc += lh
    d.line([(cx - xat(h), by - h), (cx - xat(0), by), (cx + xat(0), by), (cx + xat(h), by - h)], fill=(255, 255, 255, 235), width=6, joint='curve')
    if num: T(img, 1, 0, num, 60, by + 30, x=cx, weight='Bold', rise=0)
    if label: T(img, 1, 0, label, 44, by + 30, x=cx, weight='SemiBold', rise=0)

def bar(img, t, t0, y, cafe_txt, leche_txt):
    T(img, t, t0, cafe_txt, 46, y, weight='SemiBold', display=False, track=0, color=(214, 178, 140))
    T(img, t, t0 + 0.2, leche_txt, 46, y + 62, weight='SemiBold', display=False, track=0)

def ov(img, t, k, tl):
    if k in (1, 5, 6): top_grad(img)
    if k == 0:
        T(img, tl, 0.0, '¿Cortado, lágrima', 92, 280, weight='Bold', rise=0, dur_in=0.01)
        T(img, tl, 0.0, 'o café con leche?', 92, 385, weight='Bold', rise=0, dur_in=0.01)
        T(img, tl, 0.6, '¿Sabés cuál es cuál?', 58, 520, underline=True)
        for j, (lay, cx) in enumerate([(CORTADO, 230), (LAGRIMA, 540), (CCL, 850)]):
            glass(img, cx, 1240, 180, 300, lay, ease(min(1, (tl + 0.4) / 1.6)), num=str(j + 1))
    elif k == 1:
        epi(img, tl, 0.1, 'los tres empiezan igual', 300)
        T(img, tl, 0.3, 'Con un espresso.', 100, 350, weight='Bold', underline=True)
    elif k in (2, 3, 4):
        name, lay, sub, c, l = [
            ('Cortado', CORTADO, 'Espresso con un chorrito de leche.', '☕ más café', 'un poco de leche'),
            ('Lágrima', LAGRIMA, 'Leche caliente con una lágrima de café.', 'apenas café', 'casi todo leche'),
            ('Café con leche', CCL, 'Mitad y mitad, en taza grande.', 'mitad café', 'mitad leche'),
        ][k - 2]
        epi(img, tl, 0.0, f'número {k - 1}', 280, dur_in=0.15)
        T(img, tl, 0.1, name, 130, 330, weight='Bold', underline=True)
        T(img, tl, 0.5, sub, 50, 520, weight='Medium', display=False, track=0)
        glass(img, 540, 1330, 300 if k != 4 else 360, 520 if k != 3 else 600, lay, ease(min(1, max(0, tl - 0.3) / 1.6)))
        bar(img, tl, 1.6, 1390, c.replace('☕ ', ''), l)
    elif k == 5:
        epi(img, tl, 0.1, 'y la leche', 300)
        T(img, tl, 0.3, 'Caliente o espumada,', 84, 350, weight='SemiBold')
        T(img, tl, 0.8, 'con el vapor.', 84, 455, weight='Bold', underline=True)
    elif k == 6:
        T(img, tl, 0.1, 'Los tres,', 96, 300, weight='SemiBold')
        T(img, tl, 0.4, 'en tu casa.', 96, 410, weight='Bold', underline=True)
        epi(img, tl, 0.9, "De'Longhi Dedica", 560)
        T(img, tl, 1.4, '¿Vos cuál pedís? Comentá 1, 2 o 3.', 50, 1330, weight='SemiBold', display=False, track=0)
        if tl > 1.4: pass
    # aclaración chica
    if 2 <= k <= 4:
        T(img, 1, 0, 'Proporciones aproximadas: cada bar lo hace a su manera.', 26, 1520, weight='Medium', display=False, track=0, alpha=0.85)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m117.wav')
        ev = [(0.0, sfx_ding(0.2)), (3.5, clip_audio('bbd4c82b', 0.9, 3.0) * 0.4), (18.5, clip_audio('d54c509a', 2.0, 3.0) * 0.4)]
        for c in (3.35, 6.35, 10.35, 14.35, 18.35, 21.35): ev.append((c, sfx_whoosh(0.15)))
        for c in (6.6, 10.6, 14.6): ev.append((c, sfx_boom(0.25)))
        x = mix(TOTAL, m, ev); write_wav('a6_raw.wav', x); master('a6_raw.wav', 'a6.wav')
    else:
        render(shots, ov, f'{D}/v6_cual.mp4', TOTAL, audio=f'{D}/a6.wav')
