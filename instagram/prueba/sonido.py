"""Música y efectos propios de los reels de prueba. python sonido.py cual-1a salida.wav"""
import sys, os, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../blender'))
from sonido3d import *
M, i, v = ([''] + sys.argv[1].split('-'))[-3:]; h, a = int(v[0]), v[1] == 'a'
DUR = {'cual': 10, 'caps': 7.4, 'grano': 8.7, 'antes': 7.4, 'frena': 9.4, 'tres': 9.35}[i]
P = Pista(DUR)
# cada versión tiene su música: estilo A bossa, estilo B lo-fi; cambian tono y velocidad con el arranque
tr = (0, 2, -2, 3, -3)[h-1]+{'dedica': 5, 'krups': -5}.get(M, 0)
prog = [(tuple(n+tr for n in ac), b+tr) for ac, b in (BOSSA if a else LOFI)]
musica(P, prog, 0, DUR, (104 if a else 90)+(0, 4, -4, 6, 2)[h-1], .8)
ding = lambda t, g=.55: P.pon(metal(1568, 1.2, .7), t, g, 0, .6)
if i == 'cual':
    P.pon(chorro(1.3), .05, .8, 0, .15)
    for k in range(5):
        t = 1.9+k*1.15; P.pon(madera(700+k*90, 1., .08), t, .8); P.pon(chorro(.75), t+.05, .8, 0, .15); P.pon(metal(hz((72, 74, 76, 79, 81)[k]+12+tr), .7, .5), t, .4, 0, .5)
    ding(7.7)
if i == 'caps':
    for t in np.sort(.2+3.6*rng.random(130)**.85): P.pon(metal(rng.uniform(2600, 5200), .12, .5), t, rng.uniform(.12, .32), rng.uniform(-.7, .7), .1)
    P.pon(viento(1.0, 300, 2600), 4.2, 1.); P.pon(madera(420, 1.2, .1), 4.95, 1.); ding(5.1)
if i == 'grano' and M == 'dedica':   # no muele: se prensa a mano
    P.pon(viento(.6, 300, 1500), 1.6, .6); P.pon(madera(260, .8, .12), 2.15, 1.); P.pon(metal(900, .5, .5), 2.17, .3)
    P.pon(viento(.5, 300, 1800), 3.15, .5); P.pon(chorro(1.8), 4.05, 1.1, 0, .15); ding(6.25)
if i == 'tres':
    for k in range(3): P.pon(viento(.4, 300, 2200), 1.75+k*1.75, .5); P.pon(madera(520+k*160, 1.1, .1), 1.95+k*1.75, 1.); P.pon(metal(hz((72, 76, 79)[k]+12+tr), .8, .5), 1.95+k*1.75, .4, 0, .5)
    ding(7.3)
if i == 'grano' and M != 'dedica':
    P.pon(viento(.7, 300, 1800), 1.35, .6); P.pon(molino(1.5), 1.75, .9, 0, .1)
    for t in np.sort(rng.uniform(2.6, 3.7, 40)): P.pon(madera(rng.uniform(900, 2200), .3, .04), t, .35, rng.uniform(-.5, .5), .1)
    P.pon(chorro(1.8), 4.05, 1.1, 0, .15); ding(6.25)
if i == 'antes':
    P.pon(viento(.9, 200, 1500), 2.0, .8); P.pon(zambullida(.7), 2.15, .8); P.pon(chorro(1.), 2.2, .9, 0, .15)
    P.pon(madera(1500, 1.2, .06), 4.05, 1.); P.pon(madera(700, .6, .08), 4.13, .8); ding(4.8)
if i == 'frena':
    t = np.arange(0, 7.2, .01); x = np.where(t < .6, t*.35/.6, .35+(t-.6)*.62+(t-.6)**2*.075)
    for k in range(1, 14):   # un golpecito en cada vuelta
        if x.max() > k*.5: u = float(t[np.argmax(x >= k*.5)]); P.pon(madera(1100 if k % 2 else 620, .9, .06), u, .75)
    ding(7.25)
x = (P.x+cola(P.r)*.55)[:int(DUR*SR)]
f = int(.35*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]**.7
x = np.tanh(x/np.percentile(np.abs(x), 99.7)*.8)*.9
with wave.open(sys.argv[2], 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
