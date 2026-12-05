"""15 · Por qué tu espresso sale amargo: 3 causas."""
from c5 import *
shots = [
    Shot('g_espre', 3.4, src=0.6, zoom=(1.0, 1.05)),
    Shot('g_tolva', 3.8, speed=0, zoom=(1.0, 1.06), center=(0.35, 0.45)),
    Shot('espresso', 3.6, src=1.6, speed=0.7, zoom=(1.0, 1.08)),
    Shot('q_bean', 2.2, speed=0, zoom=(1.1, 1.16), punch=0.06),
    Shot('frente', 3.8, src=0.6, speed=0.6, zoom=(1.05, 1.12), center=(0.45, 0.55)),
    Shot('g_ganch', 3.0, speed=0, zoom=(1.5, 1.6), center=(0.8, 0.72)),
    Shot('g_cocina', 3.2, src=0.5),
]
def ov(img, t, k, tl):
    if k == 0:
        R(img, tl, [(0, 'T', 'Si tu espresso'), (0, 'T', 'sale amargo,'), (0.6, 't', 'es por una de'), (0.6, 't', 'estas 3 cosas.', True)], False)
    elif k == 1:
        R(img, tl, [(0, 'e', '1 · la molienda'), (0.2, 's', 'Muy fina: el agua pasa'), (0.5, 's', 'lento y saca lo amargo.'), (1.5, 's', 'Probá un punto más gruesa.', True)], True)
    elif k == 2:
        R(img, tl, [(0, 'e', '2 · el tiempo'), (0.2, 's', 'Si tarda más de'), (0.4, 's', '30 a 35 segundos,'), (0.9, 's', 'se pasa.', True)], False)
    elif k == 3:
        R(img, tl, [(0, 'T', 'La 3 es la que'), (0.3, 'T', 'nadie revisa.', True)], True)
    elif k == 4:
        R(img, tl, [(0, 'e', '3 · la máquina sucia'), (0.2, 's', 'Los aceites del café'), (0.5, 's', 'se ponen rancios'), (0.8, 's', 'y amargan cada taza.', True), (1.8, 'S', 'Limpiá el filtro después de usarla.')], False)
    elif k == 5:
        R(img, tl, [(0, 'e', 'y un extra'), (0.2, 's', 'El tostado muy oscuro'), (0.5, 's', 'también suma amargor.', True)], True)
    elif k == 6:
        R(img, tl, [(0, 'e', "Magnifica S · 13 niveles de molienda"), (0.2, 't', 'Mandáselo al que dice'), (0.5, 't', 'que su café sale amargo.', True)], True)
run('r15_amargo', shots, ov, 'm100.wav', [(0, 0, clip_audio('bbd4c82b', 1.0, 3.4) * 0.3), (1, 0, sfx_tick(0.2)), (2, 0, sfx_tick(0.2)), (3, 0, sfx_boom(0.3)), (4, 0, sfx_tick(0.2)), (5, 0, sfx_ding(0.12))])
