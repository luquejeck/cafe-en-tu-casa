"""Reel 10 'Por qué el café del bar sabe distinto al de tu cápsula': 2 razones, ~26 s, ritmo de lectura."""
from engine import *
from v9_quiz import white_grad, I, epi2
shots = [
    Shot('q_cap', 3.2, speed=0, zoom=(1.0, 1.10), punch=0.08),                 # 0 gancho
    Shot('q_capcut', 3.4, speed=0, zoom=(1.0, 1.06), flash=True),             # 1 razón 1: 5 g
    Shot('q_bean', 3.2, speed=0, zoom=(1.0, 1.07)),                           # 2 7 a 9 g
    Shot('g_ganch', 2.0, speed=0, zoom=(1.12, 1.18), center=(0.5, 0.7), punch=0.06),  # 3 re-gancho
    Shot('q_split', 3.6, speed=0, zoom=(1.0, 1.03)),                          # 4 razón 2
    Shot('g_ganch', 3.2, speed=0, zoom=(1.55, 1.65), center=(0.8, 0.72)),     # 5 aroma
    Shot('g_espre', 3.2, src=0.8),                                            # 6 en el bar
    Shot('g_crema', 1.8, src=2.2),                                            # 7
    Shot('g_cocina', 3.0, src=0.3),                                           # 8 cierre
]
TOTAL = sum(s.dur for s in shots)
ST = [0]; [ST.append(ST[-1] + s.dur) for s in shots]

def ov(img, t, k, tl):
    if k == 0:
        white_grad(img, 210, 900)
        I(img, tl, 0.0, 'Por qué el café del bar', 84, 290, weight='Bold', rise=0, dur_in=0.01)
        I(img, tl, 0.0, 'sabe distinto al de', 84, 385, weight='Bold', rise=0, dur_in=0.01)
        I(img, tl, 0.0, 'tu cápsula.', 84, 480, weight='Bold', rise=0, dur_in=0.01, underline=True)
        epi2(img, tl, 1.0, 'son dos razones', 630)
    elif k == 1:
        white_grad(img, 170, 800)
        epi2(img, tl, 0.0, 'razón 1 · la cantidad', 300, dur_in=0.15)
        I(img, tl, 0.2, 'Una cápsula trae', 80, 350, weight='SemiBold')
        I(img, tl, 0.6, 'unos 5 g de café.', 96, 450, weight='Bold', underline=True)
    elif k == 2:
        white_grad(img, 200, 800)
        I(img, tl, 0.0, 'Un espresso de bar lleva', 72, 300, weight='SemiBold')
        n = 5 + 4 * ease(min(1, max(0, tl - 0.3) / 0.8))
        I(img, tl, 0.3, f'{int(n)} g' if n < 7 else f'7 a {int(round(n))} g', 150, 390, weight='Bold', rise=0, dur_in=0.1, underline=tl > 1.2)
        I(img, tl, 1.6, 'Hasta casi el doble.', 60, 600, weight='SemiBold', display=False, track=0)
    elif k == 3:
        white_grad(img, 230, 1000)
        I(img, tl, 0.0, 'Pero la razón 2', 100, 330, weight='Bold', rise=0, dur_in=0.15)
        I(img, tl, 0.4, 'importa más.', 100, 445, weight='Bold', underline=True)
    elif k == 4:
        white_grad(img, 225, 950)
        if tl > 0.5:
            cd = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(cd); a = int(225 * ease((tl - 0.5) / 0.3))
            for x0 in (45, 585): dd.rounded_rectangle((x0, 405, x0 + 450, 540), 34, fill=(250, 250, 248, a))
            img.alpha_composite(cd)
        epi2(img, tl, 0.0, 'razón 2 · cuándo se muele', 270, dur_in=0.15)
        I(img, tl, 0.2, 'Cápsula', 64, 330, x=270, weight='Bold')
        I(img, tl, 0.2, 'Grano', 64, 330, x=810, weight='Bold')
        for j, w in enumerate(['molida y sellada', 'meses antes']):
            I(img, tl, 0.6, w, 48, 425 + j * 62, x=270, weight='SemiBold', display=False, track=0)
        for j, w in enumerate(['molido', 'en el momento']):
            I(img, tl, 1.4, w, 48, 425 + j * 62, x=810, weight='Bold', display=False, track=0, underline=(j == 1))
    elif k == 5:
        white_grad(img, 245, 1000)
        epi2(img, tl, 0.0, 'el dato', 300, dur_in=0.15)
        I(img, tl, 0.2, 'Una vez molido, el café', 72, 350, weight='SemiBold')
        I(img, tl, 0.7, 'pierde aroma en minutos.', 80, 445, weight='Bold', underline=True)
    elif k == 6:
        top_grad(img, 175, 1000)
        T(img, tl, 0.2, 'Por eso en el bar', 88, 320, weight='SemiBold')
        T(img, tl, 0.7, 'lo muelen en el momento.', 80, 425, weight='Bold', underline=True)
    elif k == 7:
        white_grad(img, 170, 700)
        I(img, tl, 0.1, 'Todo el aroma,', 92, 330, weight='Bold')
        I(img, tl, 0.4, 'en la taza.', 92, 440, weight='Bold', underline=True)
    elif k == 8:
        white_grad(img, 230, 900)
        epi2(img, tl, 0.0, "De'Longhi Magnifica S", 290)
        I(img, tl, 0.15, 'Muele el grano', 88, 340, weight='SemiBold')
        I(img, tl, 0.45, 'en cada taza.', 88, 445, weight='Bold', underline=True)
        I(img, tl, 1.2, 'Mandáselo al que toma cápsulas.', 48, 590, weight='SemiBold', display=False, track=0)
    if k in (1, 2):
        I(img, 1, 0, 'Valores aproximados: varían según la marca y la receta.', 26, 1530, weight='Medium', display=False, track=0, alpha=0.75)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        m = load_wav('m100.wav')
        ev = [(0.0, sfx_boom(0.3)), (0.0, sfx_ding(0.18)), (ST[1], sfx_ding(0.15)), (ST[2] + 0.3, sfx_tick(0.2)), (ST[2] + 1.1, sfx_tick(0.25)),
              (ST[3], sfx_boom(0.35)), (ST[4] + 1.4, sfx_tick(0.2)), (ST[6], clip_audio('bbd4c82b', 1.0, 3.2) * 0.4), (ST[8], sfx_ding(0.12))]
        for c in ST[1:-1]: ev.append((c - 0.12, sfx_whoosh(0.1)))
        x = mix(TOTAL, m, ev); write_wav('a10_raw.wav', x); master('a10_raw.wav', 'a10.wav')
    else:
        render(shots, ov, f'{D}/v10_razones.mp4', TOTAL, audio=f'{D}/a10.wav'); print(TOTAL, ST)
