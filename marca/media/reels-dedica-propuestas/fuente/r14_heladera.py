"""14 · Cómo guardar el café en grano."""
from c5 import *
shots = [
    Shot('q_bean', 3.4, speed=0, zoom=(1.0, 1.08), punch=0.06),
    Shot('g_ganch', 3.4, speed=0, zoom=(1.0, 1.05), center=(0.5, 0.7)),
    Shot('frente', 3.8, src=0.0, blur=26, dark=0.45),
    Shot('g_cocina', 3.6, src=0.2, zoom=(1.0, 1.05)),
    Shot('q_bean', 2.2, speed=0, zoom=(1.1, 1.16)),
    Shot('g_tolva', 3.8, speed=0, zoom=(1.0, 1.06)),
    Shot('g_crema', 3.2, src=1.0),
]
def ov(img, t, k, tl):
    if k == 0:
        R(img, tl, [(0, 'T', 'Si guardás el café'), (0, 'T', 'en la heladera,'), (0.7, 'T', 'frená.', True)], True)
    elif k == 1:
        R(img, tl, [(0, 'e', 'por qué'), (0.2, 's', 'La humedad y los olores'), (0.5, 's', 'de la heladera'), (0.8, 's', 'se le pegan al café.', True)], True)
    elif k == 2:
        R(img, tl, [(0, 'e', 'lo que lo arruina'), (0.3, 'T', 'Aire.'), (0.8, 'T', 'Luz.'), (1.3, 'T', 'Calor.'), (1.8, 'T', 'Humedad.', True)], False)
    elif k == 3:
        R(img, tl, [(0, 'e', 'dónde sí'), (0.2, 's', 'Frasco hermético,'), (0.5, 's', 'en la alacena,'), (0.9, 's', 'lejos del sol y la hornalla.', True)], True)
    elif k == 4:
        R(img, tl, [(0, 'T', 'Y el dato que'), (0.3, 'T', 'casi nadie mira:', True)], True)
    elif k == 5:
        R(img, tl, [(0, 'e', 'en el paquete'), (0.2, 's', 'Buscá la fecha de tueste,'), (0.5, 's', 'no la de vencimiento.', True), (1.5, 'S', 'Rinde mejor en las semanas'), (1.7, 'S', 'después de tostado.')], True)
    elif k == 6:
        R(img, tl, [(0.1, 't', 'Mandáselo al que guarda'), (0.4, 't', 'el café en la heladera.', True)], True)
run('r14_heladera', shots, ov, 'm100.wav', [(0, 0.7, sfx_boom(0.35)), (2, 0.3, sfx_tick(0.2)), (2, 0.8, sfx_tick(0.2)), (2, 1.3, sfx_tick(0.2)), (2, 1.8, sfx_tick(0.25)), (4, 0, sfx_boom(0.3))])
