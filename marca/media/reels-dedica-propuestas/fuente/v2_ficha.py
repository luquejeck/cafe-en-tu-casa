from engine import *
TOTAL = 26.5
shots = [
    Shot('espresso', 3.0, src=0.6, speed=0.8, zoom=(1.0, 1.08)),                  # 0
    Shot('botones', 3.0, src=2.6, speed=0.0),                                     # 3  congelado, botones encendidos
    Shot('orbita', 3.0, src=0.0, speed=0.0),                                      # 6  frente congelado: cota
    Shot('orbita', 3.5, src=0.0, speed=1.6, freeze=3.0),                          # 9  gira al perfil: depósito
    Shot('frente', 3.0, src=0.0, speed=1.0),                                      # 12.5 reloj 0:40
    Shot('vapor', 3.5, src=2.0, zoom=(1.0, 1.1), center=(0.6, 0.45)),             # 15.5
    Shot('general', 4.5, src=0.5),                                                # 19
    Shot('general', 3.0, src=7.8, speed=0.0, dark=0.5),                           # 23.5 cierre
]

def cota(img, tl, y, x1, x2):
    p = ease(tl / 0.45); cx = (x1 + x2) / 2; d = ImageDraw.Draw(img)
    a, b = cx - (cx - x1) * p, cx + (x2 - cx) * p
    for col, wd in (((255, 255, 255, 255), 11), (INK + (255,), 5)):
        d.line([(a, y), (b, y)], fill=col, width=wd)
        for xx in (a, b): d.line([(xx, y - 26), (xx, y + 26)], fill=col, width=wd)

def ov(img, t, k, tl):
    if k != 7: top_grad(img)
    if k == 0:
        v = int(round(15 * ease(min(1, max(0, tl - 0.15) / 0.8))))
        T(img, tl, 0.0, str(v), 320, 250, weight='Bold', rise=0, dur_in=0.15)
        epi(img, tl, 0.6, 'bares de presión', 600)
        T(img, tl, 1.2, 'Espresso con crema, de verdad.', 54, 665)
    elif k == 1:
        epi(img, tl, 0.0, 'tres botones, nada más', 300)
        for j, (lab, x, bx, by) in enumerate([('Simple', 286, 286, 770), ('Doble', 600, 636, 770), ('Vapor', 880, 920, 712)]):
            t0 = 0.4 + j * 0.5
            T(img, tl, t0, lab, 64, 520, x=x, weight='SemiBold', rise=16)
            line(img, tl, t0 + 0.1, ((x, 610), (bx, by)), dur=0.3, width=4)
    elif k == 2:
        cota(img, tl, 1530, 262, 732)
        v = int(round(15 * ease(min(1, tl / 0.6))))
        T(img, tl, 0.0, f'{v} cm', 220, 260, weight='Bold', rise=0, dur_in=0.15)
        epi(img, tl, 0.4, 'de ancho', 520)
        T(img, tl, 0.9, 'Entra en cualquier mesada.', 54, 590)
    elif k == 3:
        if tl > 3.0:
            epi(img, tl, 3.0, 'depósito extraíble', 300)
            T(img, tl, 3.05, '1,1 litros', 110, 350, weight='Bold', rise=20, dur_in=0.25)
            line(img, tl, 3.2, ((780, 420), (1035, 760)), dur=0.3, width=4)
    elif k == 4:
        if tl < 2.1:
            s = max(0, 40 - int(40 * max(0, tl - 0.1) / 1.9))
            T(img, tl, 0.0, f'0:{s:02d}', 260, 250, weight='Bold', rise=0, dur_in=0.15)
        else:
            T(img, tl, 2.1, 'Lista.', 200, 260, weight='Bold', rise=30, dur_in=0.2, underline=True)
        epi(img, tl, 0.3, 'en unos 40 segundos', 560)
    elif k == 5:
        epi(img, tl, 0.1, 'cappuccino system', 300)
        for j, w in enumerate(['Cortado.', 'Cappuccino.', 'Latte.']):
            T(img, tl, 0.5 + j * 0.5, w, 100, 360 + j * 120, weight='Bold', underline=(j == 2))
    elif k == 6:
        T(img, tl, 0.2, 'Tu café de cafetería,', 84, 300)
        T(img, tl, 0.7, 'en casa.', 84, 405, underline=True)
    elif k == 7:
        epi(img, tl, 0.0, "De'Longhi", 560)
        T(img, tl, 0.1, 'Dedica EC685', 120, 610, weight='Bold')
        epi(img, tl, 0.5, '15 bares · 15 cm · lista en ~40 s', 780, size=34)
        pill(img, tl, 0.9, 'Escribinos por WhatsApp', 900)
        T(img, tl, 1.3, 'Mandáselo a quien vive pidiendo café afuera.', 40, 1060, weight='Medium', display=False, track=0)

if __name__ == '__main__':
    render(shots, ov, f'{D}/v2_ficha.mp4', TOTAL, audio=f'{D}/a2.wav')
