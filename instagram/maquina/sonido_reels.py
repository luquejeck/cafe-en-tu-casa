"""Música y efectos propios (sintetizados) de los reels de producto. python sonido_reels.py boton salida.wav"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../blender'))
from sonido3d import *

DUR = {'boton': 11, 'recorrido': 13.6, 'cinco': 12.8}

def boton(P):
    musica(P, BOSSA, 0, 11, 104, .8)
    P.pon(viento(.7, 400, 2600), 2.1, .6)
    P.pon(madera(1500, 1.2, .06), 3.85, 1.); P.pon(madera(700, .6, .08), 3.94, .8)   # el botón
    P.pon(molino(1.2), 4.95, .8, 0, .1); P.pon(chorro(1.6), 6.2, 1.1, 0, .15)
    P.pon(metal(1568, 1.2, .7), 7.95, .6, 0, .6)

def recorrido(P):
    musica(P, LOFI, 0, 13.6, 92, .9)
    for t in (2.2, 4.4, 6.6, 8.8, 11): P.pon(viento(.9, 300, 1900), t, .7)
    for t in np.sort(rng.uniform(2.9, 3.9, 14)): P.pon(madera(rng.uniform(420, 980), .4), t, .6, rng.uniform(-.5, .5), .2)
    P.pon(madera(1500, 1.1, .06), 5.5, .9); P.pon(chorro(1.2), 7.3, .9, 0, .15)
    P.pon(viento(1.2, 2500, 8000), 9.5, .5); P.pon(metal(1568, 1.2, .7), 11.8, .6, 0, .6)

def cinco(P):
    musica(P, BOSSA, 0, 12.8, 108, .8)
    for i in range(5):
        t = 1.9 + i*1.65
        P.pon(chorro(.8), t, .9, 0, .15); P.pon(metal(hz((72, 74, 76, 79, 81)[i]+12), .7, .5), t+.05, .45, 0, .5)
    P.pon(metal(1568, 1.2, .7), 10.2, .6, 0, .6)

if __name__ == '__main__':
    k, sal = sys.argv[1:3]
    P = Pista(DUR[k]); globals()[k](P)
    x = (P.x + cola(P.r)*.55)[:int(DUR[k]*SR)]
    f = int(.4*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]**.7
    x = np.tanh(x/np.percentile(np.abs(x), 99.7)*.8)*.9
    with wave.open(sal, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
