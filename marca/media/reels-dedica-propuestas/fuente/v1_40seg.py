from engine import *
import sys
TOTAL = 26.5
shots = [
    Shot('botones', 1.5, src=0.2, zoom=(1.08, 1.0), punch=0.10, flash=True),          # 0
    Shot('frente', 1.5, src=0.6, speed=1.4, zoom=(1.12, 1.0), punch=0.10),             # 1.5
    Shot('orbita', 1.5, src=0.2, speed=1.5, punch=0.10),                                # 3
    Shot('vapor', 1.5, src=2.4, zoom=(1.15, 1.05), punch=0.12, center=(0.6, 0.45)),     # 4.5
    Shot('espresso', 4.0, src=1.2, speed=0.55, zoom=(1.22, 1.30), center=(0.5, 0.5), flash=True),  # 6
    Shot('orbita', 3.0, src=1.3, speed=1.0),                                            # 10
    Shot('orbita', 2.0, src=0.0, speed=0.0, zoom=(1.0, 1.03)),                          # 13 (frente congelado: 15 cm)
    Shot('botones', 3.0, src=0.3, speed=1.0, zoom=(1.0, 1.06)),                         # 15
    Shot('vapor', 3.0, src=4.3, speed=1.0, zoom=(1.0, 1.08), center=(0.6, 0.45), flash=True),  # 18
    Shot('general', 5.5, src=0.6, speed=0.9),                                           # 21
]

def ov(img, t, k, tl):
    top_grad(img)
    if k <= 3:
        n = ['40', '30', '20', '10'][k]
        sub = ['lo que tardás en encontrar las llaves', '…y el celular', '…y los anteojos', '…que los tenías puestos'][k]
        T(img, tl, 0.0, n, 380, 250, weight='Bold', rise=60, dur_in=0.18)
        T(img, tl, 0.12, sub, 52, 710, rise=20)
        if k == 0: epi(img, tl, 0.3, 'segundos', 640, size=30)
    elif k == 4:
        T(img, tl, 0.0, '0.', 380, 250, weight='Bold', rise=70, dur_in=0.22, until=1.7)
        T(img, tl, 1.7, 'Lista.', 150, 330, weight='Bold', rise=40, underline=True)
        epi(img, tl, 2.2, 'y el espresso de cafetería, en tu casa', 540, size=30)
    elif k == 5:
        epi(img, tl, 0.1, "De'Longhi", 300)
        T(img, tl, 0.2, 'Dedica', 150, 350, weight='Bold')
        T(img, tl, 1.0, '15 bares de presión', 64, 545, underline=True)
    elif k == 6:
        # cota de ancho sobre el cuerpo frontal (x 264..730), debajo de la base
        y = 1530; x1, x2 = 268, 728
        p = ease(tl / 0.45); cx = (x1 + x2) / 2; d = ImageDraw.Draw(img)
        a, b = cx - (cx - x1) * p, cx + (x2 - cx) * p
        for col, wd in (((255, 255, 255, 255), 11), (INK + (255,), 5)):
            d.line([(a, y), (b, y)], fill=col, width=wd)
            for xx in (a, b): d.line([(xx, y - 26), (xx, y + 26)], fill=col, width=wd)
        v = int(round(15 * ease(min(1, tl / 0.6))))
        T(img, tl, 0.0, f'{v} cm', 220, 260, weight='Bold', rise=30, dur_in=0.2)
        epi(img, tl, 0.3, 'de ancho · entra en cualquier mesada', 520, size=30)
    elif k == 7:
        epi(img, tl, 0.1, 'tres botones', 300)
        for j, w in enumerate(['Simple.', 'Doble.', 'Vapor.']):
            T(img, tl, 0.5 + j * 0.5, w, 110, 360 + j * 130, weight='Bold', underline=(j == 2))
    elif k == 8:
        epi(img, tl, 0.15, 'cappuccino system', 300)
        T(img, tl, 0.3, 'Leche caliente', 96, 360)
        T(img, tl, 0.8, 'o espuma de verdad', 96, 480, underline=True)
    elif k == 9:
        T(img, tl, 0.2, 'Café de cafetería,', 88, 300)
        T(img, tl, 0.7, 'en tu casa.', 88, 410, underline=True)
        T(img, tl, 2.2, "De'Longhi Dedica EC685", 50, 1330, weight='SemiBold')
        pill(img, tl, 2.7, 'Escribinos por WhatsApp', 1420)

if __name__ == '__main__':
    starts = render(shots, ov, f'{D}/v1_40seg.mp4', TOTAL, audio=f'{D}/a1.wav') if len(sys.argv) < 2 else None
