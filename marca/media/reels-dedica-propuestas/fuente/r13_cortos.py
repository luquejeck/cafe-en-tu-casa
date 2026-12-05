"""13 · Ristretto, espresso y lungo: el mismo café."""
from c5 import *
from v6_cual import glass, CAFE
CREMA = (196, 140, 84)
def lay(fr): return [(fr, CAFE), (0.06, CREMA)]
shots = [
    Shot('espresso', 3.6, src=0.6, blur=26, dark=0.45),
    Shot('frente', 3.4, src=0.0, blur=26, dark=0.45),
    Shot('orbita', 3.4, src=0.0, speed=0.0, blur=26, dark=0.45),
    Shot('general', 3.4, src=0.0, speed=0.0, blur=26, dark=0.45),
    Shot('g_espre', 2.4, src=0.6),
    Shot('g_espre', 3.8, src=3.0, zoom=(1.0, 1.06)),
    Shot('g_cocina', 3.2, src=0.5),
]
G = [('Ristretto', 0.28), ('Espresso', 0.45), ('Lungo', 0.9)]
def ov(img, t, k, tl):
    if k == 0:
        R(img, tl, [(0, 'T', 'Ristretto, espresso'), (0, 'T', 'y lungo son'), (0, 'T', 'el mismo café.', True), (1.2, 'S', 'Cambia una sola cosa.')], False)
        for j, (n, h) in enumerate(G):
            glass(img, 230 + j * 310, 1330, 170, 300, [(h, CAFE), (0.05, CREMA)] + [(1 - h - 0.05, (0, 0, 0, 0)[:3])] if False else lay(h), ease(min(1, (tl + 0.3) / 1.4)) * (h + 0.06) / 1.0)
    elif k in (1, 2, 3):
        n, h = G[k - 1]
        info = [('~15–20 ml', 'Corto y concentrado:', 'más intenso y dulce.'),
                ('~25–30 ml', 'El punto medio:', 'el clásico de bar.'),
                ('~50 ml o más', 'Pasa más agua:', 'más suave y más amargo.')][k - 1]
        R(img, tl, [(0, 'e', 'la cantidad de agua'), (0.1, 'T', n, True), (0.5, 's', info[0]), (1.0, 'S', info[1]), (1.2, 'S', info[2])], False)
        glass(img, 540, 1400, 260, 420, lay(h), ease(min(1, max(0, tl - 0.3) / 1.4)) * (h + 0.06))
    elif k == 4:
        R(img, tl, [(0, 'T', 'Ojo: un lungo'), (0.3, 'T', 'no es un americano.', True)], False)
    elif k == 5:
        R(img, tl, [(0, 'e', 'la diferencia'), (0.2, 's', 'Lungo: el agua pasa'), (0.4, 's', 'toda por el café.'), (1.4, 's', 'Americano: espresso'), (1.6, 's', '+ agua caliente después.', True)], False)
    elif k == 6:
        R(img, tl, [(0.1, 't', 'Mandáselo al que'), (0.4, 't', 'pide "un café largo".', True)], True)
        epi2(img, tl, 1.1, "Magnifica S · la cantidad, con un dial", 560)
    if k in (1, 2, 3): note(img, 'Medidas aproximadas: cada bar tiene su receta.', False)
run('r13_cortos', shots, ov, 'm100.wav', [(1, 0, sfx_tick(0.2)), (2, 0, sfx_tick(0.2)), (3, 0, sfx_tick(0.2)), (4, 0, sfx_boom(0.3)), (4, 0, clip_audio('bbd4c82b', 1.0, 2.4) * 0.3)])
