"""Sonido de la serie 3D (S1…S10): música propia a 120 bpm y efectos en los cortes. python sonido_serie.py S1 salida.wav [voz.wav] [cuadro donde entra la voz]
Con voz, la música baja sola mientras se habla."""
import sys, wave, subprocess
import numpy as np
from sonido_producto import *
import sonido_producto as sp
PROG = {   # acordes (rhodes) y bajo
 'a': [((60, 64, 67, 71), 36), ((57, 60, 64, 67), 33), ((62, 65, 69, 72), 38), ((55, 59, 62, 65), 31)],
 'b': [((65, 69, 72, 76), 41), ((64, 67, 71, 74), 40), ((62, 65, 69, 72), 38), ((60, 64, 67, 71), 36)],
 'c': [((58, 62, 65, 69), 34), ((60, 63, 67, 70), 36), ((63, 67, 70, 74), 39), ((65, 69, 72, 75), 41)],
 'd': [((67, 71, 74, 78), 43), ((64, 67, 71, 74), 40), ((60, 64, 67, 71), 36), ((62, 66, 69, 72), 38)]}
def tono(k, t=0): sp.AC[:] = [(tuple(m+t for m in c), b+t) for c, b in PROG[k]]
def arpegio(P, a, b, g=.3):
    """campanitas suaves que recorren el acorde, cada medio pulso"""
    for i in range(int((b-a)/7.5)):
        t = a*F+i*.25; ac = sp.AC[int(i//8) % 4][0]; P.pon(rodhes(ac[(i*2+i//4) % 4]+12, .12, .8), t, g, .35*(-1)**i, .5)
def suelo(P, a, b, g=.55):
    """cama tranquila para los que llevan voz: acorde largo, bajo y escobilla"""
    for i in range(int(np.ceil((b-a)/30))):
        t = a*F+i; ac, bj = sp.AC[(i//2) % 4]
        for j, m in enumerate(ac): P.pon(rodhes(m, .8, 1.), t+(j*.02), g, (j-1.5)*.3, .6)
        P.pon(contra(bj, .4), t, g*1.3); P.pon(contra(bj+7, .2), t+.75, g*.9); P.pon(escobilla(.12, 1.6), t+.5, g, 0, .3); P.pon(hat(.4), t+.25, g, .2); P.pon(hat(.4), t+.75, g, -.2)
vaso = lambda P, a, d, g=.9: P.pon(chorro(d*F), a*F, g, 0, .15)
def S1(P):
    tono('b'); base(P, 0, 390, mudo=((216, 240),)); arpegio(P, 0, 210, .28)
    for i in range(44): P.pon(madera(900+60*(i % 5), .5), i*4*F, .45, .3*(-1)**i, .1)
    campana(P, 216, 77); aire(P, 292, 28, .7); campana(P, 306)
def S2(P):
    tono('a', 2); base(P, 0, 435); vaso(P, 0, 40, .7)
    for i in range(4): a = 54+72*i; aire(P, a-8, 18, .4); vaso(P, a, 40); campana(P, a+42, (79, 81, 84, 86)[i], .6)
    aire(P, 334, 28, .7); campana(P, 348)
def S3(P):
    tono('c'); base(P, 0, 390, mudo=((70, 84),)); vaso(P, 0, 60); arpegio(P, 156, 300, .25)
    for i in range(4): P.pon(madera(1500, .7), (24+15*i)*F, .5)
    campana(P, 86, 82, .8); aire(P, 78, 26, .6); lluvia(P, 158, 176, 6); aire(P, 222, 24, .6); aire(P, 292, 28, .7); campana(P, 306)
def S8(P):
    tono('d', -2); base(P, 0, 390, mudo=((46, 60),)); P.pon(molino(1.4), 50*F, .6, 0, .1)
    for i in range(13): P.pon(madera(420+55*i, .9), (60+i*90/13)*F, .8, (i-6)/9, .2)
    campana(P, 152, 79, .5); aire(P, 154, 24, .6); aire(P, 226, 24, .6); campana(P, 162, 84, .5); campana(P, 234, 76, .5); aire(P, 298, 28, .7); campana(P, 312)
def S10(P):
    tono('b', 1); base(P, 0, 330, mudo=((60, 72),)); aire(P, 56, 22, .7); campana(P, 72, 84, .8); aire(P, 142, 30, .7); campana(P, 166, 79); arpegio(P, 72, 300, .22); aire(P, 304, 26, .6)
# ---- con voz: los tiempos salen de src/producto/voces.ts
import re, os
_v = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'src/producto/voces.ts')).read()
V = {m[1]: eval(m[2]) for m in re.finditer(r'V(\d+) = (\[.*?\])', _v)}
def S4(P):
    _, B, C, D, E, Z = V['4']; tono('a', -1); suelo(P, 0, Z); aire(P, B-10, 20, .3); P.pon(madera(1300, 1., .06), (C+30)*F, .9); P.pon(molino(1.7), (C+34)*F, .6, 0, .1); lluvia(P, C+60, C+100, 30, .35); aire(P, D-10, 24, .5); vaso(P, D, 46); campana(P, D+46, 84, .5); aire(P, E-8, 28, .6); campana(P, E+8, 79)
def S5(P):
    _, B, C, D, Z = V['5']; tono('d', -3); suelo(P, 0, Z); aire(P, B-10, 24, .5); aire(P, C-26, 22, .8); P.pon(metal(900, .5), (C-8)*F, .3, .2, .3); campana(P, C+4, 81, .5); aire(P, C+56, 20, .3); aire(P, D-8, 28, .6); campana(P, D+8, 84)
def S6(P):
    _, B, C, D, E, Z = V['6']; tono('c', 2); suelo(P, 0, Z)
    for n in range(60):
        q = (((n+1)*2.1+5)/30)**.5
        for t in ((q*24-7)/.45, D+(q*24-7)/.42):
            if t < 0 or (t > D and n > 60) or t > E+4: continue
            P.pon(madera(rng.uniform(1700, 3000), rng.uniform(.5, .9), .06), t*F, .5, rng.uniform(-.4, .4), .25)
    campana(P, B+14, 84, .5); aire(P, D-8, 20, .3); aire(P, E-8, 28, .6); campana(P, E+8, 81)
def S7(P):
    _, B, C, D, E, G, Z = V['7']; tono('b', -2); suelo(P, 0, Z); aire(P, B-8, 20, .4); P.pon(viento((E-C-10)*F, 1800, 6500), (C+6)*F, .8, 0, .2); campana(P, D, 81, .4); vaso(P, E, 42); aire(P, G-8, 28, .6); campana(P, G+8, 84)
def S9(P):
    _, B, C, D, E, G, Z = V['9']; tono('a', 3); suelo(P, 0, Z)
    for a in (B, C, D, E): aire(P, a-12, 22, .6)
    P.pon(madera(1300, 1., .06), (E+14)*F, .9); aire(P, G-8, 28, .6); vaso(P, G+6, 50, .6); campana(P, G+8, 81)
def S11(P):
    tono('a', 1); base(P, 0, 312, mudo=((122, 142),)); aire(P, 0, 30, .4); P.pon(madera(1300, 1., .06), 126*F, .9); vaso(P, 143, 78); campana(P, 222, 79, .5); aire(P, 224, 28, .5); campana(P, 236, 84)
def S12(P):
    tono('b', 2); base(P, 0, 405, mudo=((112, 126),)); vaso(P, 0, 46, .7); aire(P, 56, 20, .4); vaso(P, 66, 40)
    for i in range(18): P.pon(madera(700+45*i, .6), (126+i*5)*F, .5, .3*(-1)**i, .1)
    campana(P, 216, 84); aire(P, 236, 22, .5); campana(P, 250, 79, .5); aire(P, 304, 28, .7); campana(P, 318, 86); arpegio(P, 318, 390, .22)
DUR.update(S12=405, S11=312, S1=390, S2=435, S3=390, S8=390, S10=330, **{'S'+k: v[-1] for k, v in V.items()})
def leer(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout; return np.frombuffer(r, '<f4').astype(float)
if __name__ == '__main__':
    k, sal = sys.argv[1:3]; d = DUR[k]*F; P = Pista(d); globals()[k](P); n = int(d*SR)
    x = (P.x+cola(P.r)*.5)[:n]; f = int(.02*SR); x[-f:] *= np.linspace(1, 0, f)[:, None]; x = np.tanh(x/np.percentile(np.abs(x), 99.5)*.95)*.9
    if len(sys.argv) > 3:
        v = leer(sys.argv[3]); a = int(float(sys.argv[4])*F*SR); v = v/np.percentile(np.abs(v), 99.7)*.85; V = np.zeros(n); v = v[:n-a]; V[a:a+len(v)] = v
        w = int(.12*SR); e = np.convolve(np.abs(V), np.ones(w)/w, 'same'); h = np.convolve((e > .02).astype(float), np.ones(w*3)/(w*3), 'same'); x = x*(.52-.30*h)[:, None]+V[:, None]*.95
        x = np.clip(x, -.98, .98)
    with wave.open(sal, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
