"""Reel 4 'Cápsula vs. casa': gancho de plata en el primer cuadro. Mismo estilo que los anteriores."""
from engine import *
TOTAL = 25.0
shots = [
    Shot('espresso', 3.0, src=0.9, speed=0.7, zoom=(1.12, 1.2)),                # 0  gancho
    Shot('frente', 2.5, src=0.0, blur=22, dark=0.35),                           # 3  la cuenta
    Shot('botones', 2.5, src=0.6, speed=1.0, punch=0.08, flash=True),           # 5.5 giro
    Shot('espresso', 3.0, src=1.6, speed=0.6, zoom=(1.0, 1.08)),                # 8  15 bares
    Shot('vapor', 3.0, src=2.0, zoom=(1.0, 1.1), center=(0.6, 0.45)),           # 11 cortado
    Shot('orbita', 3.0, src=0.0, speed=1.3, freeze=2.6),                        # 14 40 s / 15 cm
    Shot('general', 4.5, src=0.4),                                              # 17 se paga
    Shot('general', 3.5, src=7.8, speed=0.0, dark=0.5),                         # 21.5 cierre
]

def footer(img, t):
    if t < 0.3 or t > 21.5: return
    T(img, 1, 0, 'Valores aproximados: cápsula original ~$2.500; café molido $60.000/kg, 7 g por taza;', 25, 1500, weight='Medium', display=False, track=0, alpha=0.85)
    T(img, 1, 0, '2 tazas por día. Precio de la cafetera por transferencia al 02/12/2026.', 25, 1534, weight='Medium', display=False, track=0, alpha=0.85)

def ov(img, t, k, tl):
    if k != 7: top_grad(img, 200 if k == 1 else 185)
    if k == 0:
        epi(img, tl, 0.0, 'lo que te sale cada café', 300, dur_in=0.01)
        T(img, tl, 0.0, 'Cápsula: $2.500', 104, 360, weight='SemiBold', rise=0, dur_in=0.01)
        T(img, tl, 0.6, 'En casa: $420', 130, 500, weight='Bold', underline=True)
    elif k == 1:
        epi(img, tl, 0.0, 'con cápsulas', 420)
        T(img, tl, 0.1, '2 cafés por día', 64, 480)
        T(img, tl, 0.6, '$2.500 × 2 × 30 días × 12', 62, 575, weight='SemiBold')
        T(img, tl, 1.2, '= $1.800.000 al año', 100, 690, weight='Bold', underline=True)
    elif k == 2:
        epi(img, tl, 0.0, 'con café molido, en casa', 300)
        T(img, tl, 0.2, '$302.400', 170, 350, weight='Bold', rise=0, dur_in=0.15)
        T(img, tl, 0.8, 'al año. Lo mismo, 6 veces menos.', 54, 570, underline=True)
    elif k == 3:
        n = int(round(15 * ease(min(1, max(0, tl - 0.1) / 0.7))))
        T(img, tl, 0.0, str(n), 300, 250, weight='Bold', rise=0, dur_in=0.12)
        epi(img, tl, 0.5, 'bares de presión', 580)
        T(img, tl, 1.0, 'Espresso de verdad, con crema.', 58, 650)
    elif k == 4:
        epi(img, tl, 0.1, 'con el vapor', 300)
        for j, w in enumerate(['Cortado.', 'Cappuccino.', 'Latte.']):
            T(img, tl, 0.4 + j * 0.5, w, 100, 350 + j * 115, weight='Bold', underline=(j == 2))
    elif k == 5:
        T(img, tl, 0.1, 'Lista en ~40 s', 100, 330, weight='Bold')
        T(img, tl, 1.2, 'y mide solo 15 cm.', 76, 460, underline=True)
    elif k == 6:
        epi(img, tl, 0.1, "De'Longhi Dedica", 280)
        T(img, tl, 0.3, 'Se paga en', 84, 330)
        T(img, tl, 0.8, 'unos 5 meses.', 110, 430, weight='Bold', underline=True)
        T(img, tl, 2.0, '$632.000 por transferencia (20% OFF)', 46, 600, weight='SemiBold', display=False, track=-0.01)
        T(img, tl, 2.4, 'o 9 cuotas sin interés en Mercado Libre ($790.000)', 36, 665, weight='Medium', display=False, track=0)
    elif k == 7:
        T(img, tl, 0.1, 'Café de cafetería,', 92, 600, weight='SemiBold')
        T(img, tl, 0.4, 'en tu casa.', 92, 710, weight='Bold', underline=True)
        pill(img, tl, 1.0, 'Escribinos por WhatsApp', 880)
    footer(img, t)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m117.wav')
        ev = [(0.0, sfx_ding(0.25)), (0.0, sfx_boom(0.45)), (0.0, clip_audio('bbd4c82b', 0.9, 3.0) * 0.35)]
        for c in (3.1, 3.7, 4.4): ev.append((c, sfx_tick(0.35)))
        ev += [(4.4, sfx_boom(0.3)), (5.5, sfx_boom(0.35)), (8.0, clip_audio('bbd4c82b', 1.6, 3.0) * 0.35),
               (11.0, clip_audio('d54c509a', 2.0, 3.0) * 0.35), (17.0, sfx_ding(0.15))]
        for c in (2.85, 5.35, 7.85, 10.85, 13.85, 16.85, 21.35): ev.append((c, sfx_whoosh(0.15)))
        x = mix(TOTAL, m, ev); write_wav('a5_raw.wav', x); master('a5_raw.wav', 'a5.wav')
    else:
        render(shots, ov, f'{D}/v5_capsulas.mp4', TOTAL, audio=f'{D}/a5.wav')
