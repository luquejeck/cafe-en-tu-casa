"""Música (120 bpm) y efectos propios, sincronizados con src/producto. python sonido_producto.py boton|entra|cafe salida.wav"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../blender'))
from sonido3d import *
F = 1/30
DUR = {'boton': 360, 'entra': 420, 'cafe': 450}
AC = [((60, 64, 67, 71), 36), ((57, 60, 64, 67), 33), ((62, 65, 69, 72), 38), ((55, 59, 62, 65), 31)]
def pum(): t = t_(.34); return np.sin(2*np.pi*(48*t+13*(1-np.exp(-t*30))))*np.exp(-t*11)*.95
def palma(): t = t_(.16); return filt(ruido(.16), [900, 4200], 'band')*(np.exp(-t*38)+.7*np.exp(-np.abs(t-.012)*400))*.55
def hat(g=1.): t = t_(.05); return filt(ruido(.05), 7500, 'high')*np.exp(-t*110)*.22*g
def golpe(): t = t_(.6); return (np.sin(2*np.pi*(38*t+16*(1-np.exp(-t*22))))*np.exp(-t*6)*1.2+filt(ruido(.6), 900, 'low')*np.exp(-t*20)*.7)
def sube(d, a=300, b=5000): t = t_(d); n = ruido(d); return (filt(n, [a, a*4], 'band')*(1-t/d)+filt(n, [b/3, b], 'band')*t/d)*(t/d)**2*.6
def rebobina(d): t = t_(d); return np.sin(2*np.pi*(500*t+1500*t*t/d))*(.5+.5*np.sign(np.sin(2*np.pi*22*t)))*np.minimum(1, (d-t)*30)*.13+sube(d)*.9
def pop(f=520): t = t_(.12); return np.sin(2*np.pi*(f*t+900*t*t*4))*np.exp(-t*34)*.5
def tic(f=2100): t = t_(.04); return np.sin(2*np.pi*f*t)*np.exp(-t*130)*.35
def ding(P, t, n=84, g=1.):
    for i, k in enumerate((0, 4, 7)): P.pon(metal(hz(n+k), 1.0, .7), t+i*.05, .5*g, 0, .5)
def base(P, a, b, mudo=()):
    """bombo en cada pulso, palma en 2 y 4, contrabajo y rhodes sincopado; mudo = tramos (en cuadros) sin base"""
    libre = lambda t: all(not (x*F-.01 <= t < y*F-.01) for x, y in mudo)
    n = int(round((b-a)*F/.5))
    for i in range(n):
        t = a*F+i*.5; ac, bj = AC[(i//4) % 4]
        if not libre(t): continue
        P.pon(pum(), t, .5); P.pon(hat(.6), t+.25, .8, .25); P.pon(hat(.3), t+.375, .7, -.25)
        if i % 2: P.pon(escobilla(.12, 2.2), t, .8, 0, .2)
        for q, k in ((0, 0), (.25, 12), (.375, 7)): P.pon(contra(bj+k, .22), t+q, .95)
        for q in ((0, .375) if i % 2 == 0 else (.25,)):
            for j, m in enumerate(ac): P.pon(rodhes(m+12*(j == 0), .2, 1.), t+q, .72, (j-1.5)*.25, .45)
def lluvia(P, a, b, n, g=.7):
    for t in np.sort(rng.uniform(a*F, b*F, n)): P.pon(madera(rng.uniform(450, 1300), rng.uniform(.3, .7)), t, g, rng.uniform(-.7, .7), .2)
def aire(P, a, d=26, g=.5): P.pon(viento(d*F, 250, 1700), a*F, g, 0, .3)          # acompaña a la cámara
def campana(P, a, n=84, g=.55): ding(P, a*F, n, g)
def boton(P):
    base(P, 0, 360, mudo=((44, 92), (222, 284)))
    aire(P, 28, 30, .7); aire(P, 48, 28, .7); lluvia(P, 40, 56, 8, .3)
    P.pon(madera(1300, 1.1, .06), 92*F, 1.); campana(P, 93); aire(P, 98, 26, .5)
    P.pon(molino(44*F), 112*F, .75, 0, .1); lluvia(P, 118, 156, 26, .45)
    P.pon(chorro(44*F), 170*F, 1.2, 0, .15); aire(P, 204, 30, .9); campana(P, 232, 72); campana(P, 245, 79)
    aire(P, 278, 28, .6); campana(P, 294); aire(P, 338, 22, .5)
def entra(P):
    base(P, 0, 420, mudo=((14, 46),))
    aire(P, 14, 36, .9); P.pon(madera(240, 1.0, .25), 47*F, .9, 0, .3); campana(P, 48); aire(P, 74, 26, .6)
    for i in range(5): aire(P, 96+44*i, 18, .45)
    lluvia(P, 104, 136, 46, .5)
    for i in range(13): P.pon(madera(420+45*i, .8), (148+2*i)*F, .7, (i-6)/9, .2)
    P.pon(chorro(38*F), 190*F, 1.); P.pon(chorro(40*F), 236*F, .8); campana(P, 298, 72, .7)
    campana(P, 330); aire(P, 386, 34, .7)
def cafe(P):
    base(P, 0, 450)
    for i in range(5):
        a = 66*i; P.pon(chorro(30*F), (a+2)*F, .95, 0, .15); campana(P, a+40, (84, 79, 81, 86, 88)[i], .7)
        if i: aire(P, a-8, 18, .4)
    campana(P, 334, 76, .6); aire(P, 360, 30, .8); campana(P, 378)
if __name__ == '__main__':
    k, sal = sys.argv[1:3]; d = DUR[k]*F; P = Pista(d); globals()[k](P); n = int(d*SR)
    x = (P.x+cola(P.r)*.5)[:n]; f = int(.02*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]     # corte seco: el loop engancha en el pulso
    x = np.tanh(x/np.percentile(np.abs(x), 99.5)*.95)*.9
    with wave.open(sal, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
