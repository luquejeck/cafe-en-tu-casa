"""11 · La receta 1:2:30 del espresso."""
from c5 import *
shots = [
    Shot('espresso', 3.6, src=1.0, speed=0.8, zoom=(1.0, 1.08)),
    Shot('frente', 3.4, src=0.0, blur=24, dark=0.4),
    Shot('espresso', 3.4, src=2.4, speed=0.7, zoom=(1.08, 1.15)),
    Shot('espresso', 3.6, src=4.0, speed=0.8, zoom=(1.0, 1.06)),
    Shot('orbita', 2.4, src=0.0, speed=0.0, blur=24, dark=0.4),
    Shot('g_tolva', 4.0, speed=0, zoom=(1.0, 1.06), center=(0.4, 0.5)),
    Shot('general', 3.4, src=0.6),
]
def ov(img, t, k, tl):
    if k == 0:
        R(img, tl, [(0, 't', 'La receta que usan'), (0, 't', 'los baristas para'), (0, 't', 'un buen espresso:')], False)
        T(img, tl, 0.9, '1 : 2 : 30', 170, 640, weight='Bold', rise=0, dur_in=0.2, underline=True)
    elif k == 1:
        R(img, tl, [(0, 'e', 'el 1'), (0.15, 'T', 'Tu dosis de café.', True), (0.9, 'S', 'Por ejemplo, 18 g molidos'), (1.1, 'S', 'en el filtro doble.')], False)
    elif k == 2:
        R(img, tl, [(0, 'e', 'el 2'), (0.15, 'T', 'El doble en la taza.', True), (0.9, 'S', '18 g de café →'), (1.1, 'S', 'unos 36 g de espresso.')], False)
    elif k == 3:
        top_grad(img, 185, 1100); epi(img, tl, 0, 'el 30', 290)
        s = int(min(28, 28 * tl / 3.0))
        T(img, tl, 0.0, f'0:{s:02d}', 200, 345, weight='Bold', rise=0, dur_in=0.1)
        T(img, tl, 0.6, 'Entre 25 y 30 segundos', 60, 600, weight='SemiBold', display=False, track=0)
        T(img, tl, 0.8, 'de extracción.', 60, 680, weight='SemiBold', display=False, track=0)
    elif k == 4:
        R(img, tl, [(0, 'T', 'Si no te da,'), (0.4, 'T', 'se arregla con', ), (0.7, 'T', 'una sola cosa.', True)], False)
    elif k == 5:
        R(img, tl, [(0, 'e', 'la molienda'), (0.2, 's', 'Sale rápido y aguado:'), (0.5, 's', 'más fina.', True), (1.6, 's', 'Sale lento y amargo:'), (1.9, 's', 'más gruesa.', True)], True)
    elif k == 6:
        R(img, tl, [(0.1, 't', 'Guardalo:'), (0.4, 't', 'es la receta.', True), (1.1, 'S', 'Y mandáselo al que se'), (1.3, 'S', 'compró una cafetera.')], False)
    if k in (1, 2, 3): note(img, 'Es un punto de partida: cada café se ajusta a gusto.', False)
run('r11_receta', shots, ov, 'm100.wav', [(0, 0.9, sfx_boom(0.3)), (3, 0.0, clip_audio('bbd4c82b', 4.0, 3.6) * 0.35), (4, 0, sfx_boom(0.3)), (5, 0.5, sfx_tick(0.2)), (5, 1.9, sfx_tick(0.2))])
