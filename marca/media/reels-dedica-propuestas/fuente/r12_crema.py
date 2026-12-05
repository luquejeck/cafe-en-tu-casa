"""12 · Leer la crema del espresso."""
from c5 import *
import random
shots = [
    Shot('g_crema', 3.4, src=0.2),
    Shot('g_espre', 3.2, src=1.2),
    Shot('orbita', 3.6, src=0.0, speed=0.0, blur=26, dark=0.45),
    Shot('frente', 3.6, src=0.0, blur=26, dark=0.45),
    Shot('g_crema', 2.2, src=3.0, punch=0.06),
    Shot('g_crema', 3.6, src=3.6, zoom=(1.0, 1.1)),
    Shot('g_cocina', 3.2, src=0.5),
]
def taza(img, cx, cy, r, col, spots, tl):
    p = ease(tl / 0.4); d = ImageDraw.Draw(img); A = int(255 * p)
    d.ellipse((cx - r - 36, cy - r - 36, cx + r + 36, cy + r + 36), fill=(250, 250, 248, A))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (A,))
    rnd = random.Random(3)
    for _ in range(spots[0]):
        a = rnd.random() * 6.28; rr = rnd.random() * r * 0.8; s = rnd.randint(8, 26)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        d.ellipse((x - s, y - s * 0.7, x + s, y + s * 0.7), fill=spots[1] + (int(A * 0.85),))
import math
def ov(img, t, k, tl):
    if k == 0:
        R(img, tl, [(0, 'T', 'Tu espresso te dice'), (0, 'T', 'si salió bien.'), (0.8, 'T', 'Mirá la crema.', True)], True)
    elif k == 1:
        R(img, tl, [(0, 'e', 'qué es la crema'), (0.2, 's', 'La espuma del espresso:'), (0.6, 's', 'aceites y gas del café', ), (0.8, 's', 'recién molido.', True)], False)
    elif k in (2, 3):
        top_grad(img, 150, 900)
        if k == 2:
            taza(img, 540, 1050, 230, (214, 178, 124), (30, (236, 214, 170)), tl)
            R(img, tl, [(0, 'e', 'clara y finita'), (0.2, 's', 'Se va enseguida:'), (0.6, 's', 'le faltó.', True), (1.4, 'S', 'Molienda más fina'), (1.6, 'S', 'o café más fresco.')], False, grad=False)
        else:
            taza(img, 540, 1050, 230, (92, 54, 30), (40, (40, 22, 12)), tl)
            R(img, tl, [(0, 'e', 'oscura y con manchas'), (0.2, 's', 'Se pasó:'), (0.6, 's', 'sabe amarga.', True), (1.4, 'S', 'Molienda más gruesa'), (1.6, 'S', 'o menos tiempo.')], False, grad=False)
    elif k == 4:
        R(img, tl, [(0, 'T', 'Y así se ve'), (0.3, 'T', 'cuando sale bien:', True)], True)
    elif k == 5:
        R(img, tl, [(0, 'e', 'la crema justa'), (0.2, 's', 'Color avellana,'), (0.5, 's', 'espesa, con vetas.'), (1.3, 's', 'Y dura un par de minutos.', True)], True)
    elif k == 6:
        R(img, tl, [(0.1, 't', 'Mandáselo al que dice'), (0.4, 't', 'que el café es todo igual.', True)], True)
        epi2(img, tl, 1.2, "De'Longhi Magnifica S", 560)
    if k in (2, 3): note(img, 'Guía orientativa: el color también cambia según el café y el tueste.', False)
run('r12_crema', shots, ov, 'm100.wav', [(2, 0, sfx_ding(0.12)), (3, 0, sfx_ding(0.12)), (4, 0, sfx_boom(0.3)), (1, 0, clip_audio('bbd4c82b', 1.0, 3.2) * 0.3)])
