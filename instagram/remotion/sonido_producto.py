"""Música (120 bpm) y efectos propios, sincronizados con src/producto. python sonido_producto.py boton|entra|cafe salida.wav"""
import os, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../blender'))
from sonido3d import *
F = 1/30
DUR = {'boton': 330, 'entra': 384, 'cafe': 420}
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
        P.pon(pum(), t, .85); P.pon(hat(), t+.25, .9, .25); P.pon(hat(.5), t+.375, .8, -.25); P.pon(hat(.5), t+.125, .7, .2)
        if i % 2: P.pon(palma(), t, .75, 0, .12)
        for q, k in ((0, 0), (.25, 12), (.375, 7)): P.pon(contra(bj+k, .22), t+q, .95)
        for q in ((0, .375) if i % 2 == 0 else (.25,)):
            for j, m in enumerate(ac): P.pon(rodhes(m+12*(j == 0), .2, 1.), t+q, .62, (j-1.5)*.25, .3)
def lluvia(P, a, b, n, g=.7):
    for t in np.sort(rng.uniform(a*F, b*F, n)): P.pon(madera(rng.uniform(450, 1300), rng.uniform(.3, .7)), t, g, rng.uniform(-.7, .7), .2)
def boton(P):
    base(P, 0, 330, mudo=((30, 82), (210, 262)))
    P.pon(golpe(), 0, 1.); lluvia(P, 0, 22, 24); P.pon(rebobina(18*F), 34*F, 1.1); P.pon(viento(.5, 500, 4000), 50*F, 1.)
    for t in (62, 67, 72, 77): P.pon(tic(), t*F, .8)
    P.pon(madera(1500, 1.6, .06), 82*F, 1.2); P.pon(golpe(), 82*F, 1.); ding(P, 83*F)
    P.pon(molino(50*F), 94*F, 1.25); lluvia(P, 94, 145, 46); P.pon(viento(.5, 500, 4000), 145*F, 1.)
    P.pon(golpe(), 151*F, .6); P.pon(chorro(48*F), 158*F, 1.5, 0, .1); P.pon(sube(.6, 200, 2500), 198*F, 1.1); P.pon(zambullida(1.2), 213*F, .9, 0, .2)
    P.pon(golpe(), 217*F, .9); P.pon(golpe(), 230*F, .9); ding(P, 231*F, 79)
    P.pon(viento(.7, 300, 2600), 256*F, 1.1); P.pon(golpe(), 262*F, .8); ding(P, 272*F, 84); P.pon(sube(.4), 318*F, .8)
def entra(P):
    base(P, 0, 384, mudo=((10, 24), (40, 54)))
    P.pon(timbre(.01), 0, 0); P.pon(sube(12*F, 400, 5000), 12*F, 1.); P.pon(golpe(), 24*F, 1.5); P.pon(madera(180, 1.8, .3), 24*F, 1.); ding(P, 26*F)
    P.pon(viento(.7, 300, 3000), 58*F, 1.2)
    for i in range(5): P.pon(viento(.35, 600, 5200), (79+42*i)*F, 1.1, -.3 if i % 2 else .3); P.pon(golpe(), (84+42*i)*F, .45)
    lluvia(P, 84, 118, 70, .8)
    for i in range(13): P.pon(pop(330+38*i), (126+1.6*i)*F, .8, (i-6)/9, .1)
    P.pon(chorro(30*F), 168*F, 1.4); P.pon(zambullida(.8), 186*F, .7); P.pon(chorro(34*F), 212*F, 1.1); ding(P, 212*F, 79, .7)
    lluvia(P, 252, 264, 14, .5); P.pon(golpe(), 266*F, 1.4); P.pon(metal(900, .9, .9), 266*F, .8, 0, .3)
    P.pon(golpe(), 302*F, 1.4); ding(P, 304*F, 84)
    for i in range(5): P.pon(pop(480+70*i), (310+5*i)*F, .9, (i-2)/3, .15)
    P.pon(viento(.5, 300, 3000), 370*F, .9)
def cafe(P):
    base(P, 0, 420, mudo=((315+34, 315+46),))
    for i in range(5):
        a = 63*i; P.pon(chorro(24*F), (a+2)*F, 1.15, 0, .1)
        for k, t in enumerate((10, 18, 26, 32)): P.pon(tic(1700+260*k), (a+t)*F, .7)
        P.pon(golpe(), (a+38)*F, .8); ding(P, (a+38)*F, (84, 79, 81, 86, 88)[i], .9); lluvia(P, a+38, a+48, 12, .5)
        if i: P.pon(viento(.35, 600, 5200), (a-5)*F, 1.)
    for i in range(5): P.pon(pop(420+70*i), (315+3*i)*F, .9, (i-2)/3, .15)
    P.pon(sube(.4), 349*F, 1.); P.pon(golpe(), 361*F, 1.5); ding(P, 363*F, 84)
    for i in range(5): P.pon(metal(1900+260*i, .4, .5), (366+i)*F, .5, (i-2)/3, .3)
if __name__ == '__main__':
    k, sal = sys.argv[1:3]; d = DUR[k]*F; P = Pista(d); globals()[k](P); n = int(d*SR)
    x = (P.x+cola(P.r)*.5)[:n]; f = int(.02*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]     # corte seco: el loop engancha en el pulso
    x = np.tanh(x/np.percentile(np.abs(x), 99.5)*.95)*.9
    with wave.open(sal, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
