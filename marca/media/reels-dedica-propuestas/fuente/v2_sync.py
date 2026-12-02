"""Reel 2 'Ficha técnica' con voz: textos sincronizados a la voz (voz continua, desfase -1,0 s)."""
from engine import *
OFF = 1.0                      # la voz arranca en el segundo 1,0 del archivo
TOTAL = 26.8
v = lambda tv: tv - OFF        # tiempo de la voz -> tiempo del video

shots = [
    Shot('espresso', 3.4, src=0.6, speed=0.8, zoom=(1.0, 1.08)),                                  # 0
    Shot('botones', 4.1, srcfn=lambda t: 1.4 + 0.5 * min(t, 2.4)),                                # 3.4
    Shot('orbita', 3.7, src=0.0, speed=0.0),                                                      # 7.5
    Shot('frente', 3.2, src=0.0, speed=1.0),                                                      # 11.2
    Shot('vapor', 3.6, src=2.0, zoom=(1.0, 1.1), center=(0.6, 0.45)),                             # 14.4
    Shot('orbita', 2.3, src=1.2, speed=1.0),                                                      # 18.0
    Shot('general', 3.6, src=0.5),                                                                # 20.3
    Shot('general', 2.9, src=7.8, speed=0.0, dark=0.5),                                           # 23.9
]
STARTS = [0, 3.4, 7.5, 11.2, 14.4, 18.0, 20.3, 23.9]

def cota(img, tl, y, x1, x2):
    p = ease(tl / 0.45); cx = (x1 + x2) / 2; d = ImageDraw.Draw(img)
    a, b = cx - (cx - x1) * p, cx + (x2 - cx) * p
    for col, wd in (((255, 255, 255, 255), 11), (INK + (255,), 5)):
        d.line([(a, y), (b, y)], fill=col, width=wd)
        for xx in (a, b): d.line([(xx, y - 26), (xx, y + 26)], fill=col, width=wd)

def ov(img, t, k, tl):
    if k != 7: top_grad(img)
    s0 = STARTS[k]; L = lambda tv: v(tv) - s0   # momento de la voz en tiempo local de la toma
    if k == 0:   # "Quince bares de presión, un espresso de verdad, con crema"
        n = int(round(15 * ease(min(1, max(0, tl - L(1.14)) / 0.7))))
        T(img, tl, L(1.14), str(n), 300, 250, weight='Bold', rise=0, dur_in=0.12)
        epi(img, tl, L(1.5), 'bares de presión', 580)
        T(img, tl, L(2.40), 'Un espresso de verdad,', 62, 650)
        T(img, tl, L(3.50), 'con crema.', 62, 730, underline=True)
    elif k == 1:  # "Con solo tres botones elegís simple, doble o vapor"
        epi(img, tl, L(4.77), 'con solo', 300)
        T(img, tl, L(4.77) + 0.15, 'Tres botones', 100, 345, weight='Bold')
        for j, (lab, x, bx, by, tv) in enumerate([('Simple', 286, 286, 770, 6.80), ('Doble', 600, 636, 770, 7.24), ('Vapor', 880, 920, 712, 7.80)]):
            T(img, tl, L(tv), lab, 64, 520, x=x, weight='SemiBold', rise=16)
            line(img, tl, L(tv) + 0.05, ((x, 610), (bx, by)), dur=0.25, width=4)
    elif k == 2:  # "y mide quince centímetros, así que entra en cualquier mesada"
        epi(img, tl, L(8.85), 'y mide', 300)
        if tl >= L(9.53): cota(img, tl - L(9.53), 1530, 262, 732)
        n = int(round(15 * ease(min(1, max(0, tl - L(9.53)) / 0.6))))
        T(img, tl, L(9.53), f'{n} cm', 220, 345, weight='Bold', rise=0, dur_in=0.12)
        T(img, tl, L(10.72), 'Entra en cualquier mesada.', 56, 610)
    elif k == 3:  # "En unos cuarenta segundos ya está lista"
        epi(img, tl, L(12.49), 'en unos 40 segundos', 300)
        lista = L(14.80)
        if tl < lista:
            s = max(0, 40 - int(40 * max(0, tl - L(12.49)) / max(0.1, lista - L(12.49))))
            T(img, tl, L(12.49), f'0:{s:02d}', 240, 345, weight='Bold', rise=0, dur_in=0.12)
        else:
            T(img, tl, lista, 'Lista.', 200, 345, weight='Bold', rise=30, dur_in=0.2, underline=True)
    elif k in (4, 5):  # "y con el vapor te hacés un cortado, un cappuccino o un latte, como a vos te gusta"
        tg = t
        epi(img, tg - 14.4, v(15.55) - 14.4, 'con el vapor', 300)
        for j, (w, tv) in enumerate([('Cortado.', 17.10), ('Cappuccino.', 17.86), ('Latte.', 19.40)]):
            T(img, tg, v(tv), w, 100, 350 + j * 115, weight='Bold', underline=(j == 2))
        T(img, tg, v(20.24), 'Como a vos te gusta.', 56, 720)
    elif k == 6:  # "Tu café de cafetería, todos los días, en tu casa"
        T(img, tl, L(21.54), 'Tu café de cafetería,', 84, 300)
        T(img, tl, L(23.37), 'todos los días,', 84, 405)
        T(img, tl, L(24.30), 'en tu casa.', 84, 510, weight='Bold', underline=True)
    elif k == 7:  # "De'Longhi Dedica. Escribinos por WhatsApp."
        epi(img, tl, max(0, L(24.97)), "De'Longhi", 560)
        T(img, tl, max(0, L(24.97)) + 0.1, 'Dedica EC685', 120, 610, weight='Bold')
        epi(img, tl, max(0, L(24.97)) + 0.4, '15 bares · 15 cm · lista en ~40 s', 780, size=34)
        pill(img, tl, L(25.85), 'Escribinos por WhatsApp', 900)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        vz = load_wav('voz_proc.wav')[int(OFF * SR):int(27.15 * SR)].copy()
        r = int(0.03 * SR); vz[:r] *= np.linspace(0, 1, r)[:, None]; vz[-r:] *= np.linspace(1, 0, r)[:, None]
        m = load_wav('m117.wav')
        speech = [(1.14, 2.05), (2.40, 4.23), (4.77, 8.25), (8.85, 12.11), (12.49, 13.76), (14.16, 15.29), (15.55, 16.25),
                  (16.52, 19.85), (20.24, 21.26), (21.54, 22.91), (23.37, 27.03)]
        ducks = [(max(0.05, v(a) - 0.15), v(b) + 0.25, 0.32) for a, b in speech]
        ev = [(0.0, vz), (0.0, clip_audio('bbd4c82b', 0.6, 3.4) * 0.18)]
        for tv in (6.80, 7.24, 7.80): ev.append((v(tv), sfx_tick(0.12)))
        for c in STARTS[1:]: ev.append((c - 0.15, sfx_whoosh(0.08)))
        x = mix(TOTAL, m, ev, ducks=ducks, music_gain=0.8); write_wav('a2s_raw.wav', x); master('a2s_raw.wav', 'a2s.wav')
    else:
        render(shots, ov, f'{D}/v2_sync.mp4', TOTAL, audio=f'{D}/a2s.wav')
