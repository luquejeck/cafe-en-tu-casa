"""Música y efectos sintetizados (sin derechos) para los reels 3D. python sonido3d.py v1 salida.wav"""
import sys, wave, math
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; rng = np.random.default_rng(7)
def t_(d): return np.arange(int(d*SR))/SR
def filt(x, f, tipo, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
def ruido(d): return rng.standard_normal(int(d*SR))
def hz(n): return 440*2**((n-69)/12)
class Pista:
    def __init__(s, d): s.d = d; s.x = np.zeros((int(d*SR)+SR*4, 2)); s.r = np.zeros_like(s.x)
    def pon(s, y, t, g=1., pan=0., rev=0.):
        i = int(max(0, t)*SR); y = y[:max(0, len(s.x)-i)]; st = np.c_[y*math.cos((pan+1)*math.pi/4), y*math.sin((pan+1)*math.pi/4)]*g*1.2; s.x[i:i+len(y)] += st; s.r[i:i+len(y)] += st*rev
def cola(x, seg=1.8):
    n = int(seg*SR); from scipy.signal import fftconvolve; o = []
    for c in (0, 1): ir = np.random.default_rng(c).standard_normal(n)*np.exp(-np.arange(n)/SR*4.2/seg); ir = filt(ir, [250, 5200], 'band'); ir /= np.sqrt((ir**2).sum()); o.append(fftconvolve(x[:, c], ir)[:len(x)])
    return np.c_[o[0], o[1]]
# ---- instrumentos
def rodhes(n, d, v=1.): t = t_(d+.8); f = hz(n); e = np.exp(-t*1.9)*np.minimum(1, t*250); e[int(d*SR):] *= np.exp(-np.arange(len(e)-int(d*SR))/SR*9); return v*e*(np.sin(2*np.pi*f*t+1.1*v*np.exp(-t*5)*np.sin(2*np.pi*f*t))+.12*np.exp(-t*14)*np.sin(2*np.pi*f*7*t))*(1+.10*np.sin(2*np.pi*4.6*t))*.16
def contra(n, d): t = t_(d); f = hz(n); return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t)*np.exp(-t*7)+.15*np.sin(6*np.pi*f*t)*np.exp(-t*12))*np.exp(-t*2.4)*np.minimum(1, t*180)*np.minimum(1, (d-t)*40)*.34
def escobilla(d=.16, g=1.): t = t_(d); return filt(ruido(d), [2600, 9500], 'band')*np.sin(np.pi*np.minimum(1, t/d))**1.5*.10*g
def bombo(): t = t_(.28); return np.sin(2*np.pi*(52*t+11*(1-np.exp(-t*28))/2))*np.exp(-t*15)*.42
def chasq(): t = t_(.09); return filt(ruido(.09), [1300, 5200], 'band')*np.exp(-t*60)*.30
# ---- efectos
def madera(f=900, g=1., d=.11): t = t_(d); return g*(np.sin(2*np.pi*f*t)*np.exp(-t*75)+.6*np.sin(2*np.pi*f*2.63*t)*np.exp(-t*120)+.4*filt(ruido(d), 3200, 'high')*np.exp(-t*260))*.5
def metal(f=2400, d=1.2, g=1.): t = t_(d); return g*sum(a*np.sin(2*np.pi*f*r*t+r)*np.exp(-t*k) for r, a, k in ((1, 1, 5), (2.76, .55, 8), (5.4, .3, 13), (1.51, .3, 6)))*.2
def timbre(d): t = t_(d); m = (np.sin(2*np.pi*17*t) > -.2)*1.; return filt(sum(np.sin(2*np.pi*f*t+f)*a for f, a in ((2050, 1), (2590, .8), (4310, .5), (5900, .3))), 900, 'high')*(.35+.65*m)*np.minimum(1, t*60)*np.minimum(1, (d-t)*18)*.16
def chorro(d):
    t = t_(d); e = np.minimum(1, t*9)*np.minimum(1, (d-t)*7); x = filt(ruido(d), [380, 2300], 'band')*.35*(.7+.3*np.sin(2*np.pi*(7*t+1.6*np.sin(5*t))))
    for _ in range(int(d*42)):
        i = rng.integers(0, max(1, len(t)-3000)); q = t_(.05); f = 380+650*(i/len(t))+rng.uniform(-120, 260); y = np.sin(2*np.pi*(f*q+f*6*q*q))*np.exp(-q*75)*rng.uniform(.1, .42); x[i:i+len(y)] += y
    return x*e*.5
def zambullida(g=1.):
    d = 1.5; t = t_(d); x = filt(ruido(d), [250, 3600], 'band')*np.exp(-t*5.5)*np.minimum(1, t*90)*.75; q = t_(.22); y = np.sin(2*np.pi*(170*q+900*q*q))*np.exp(-q*13)*.9; x[int(.05*SR):int(.05*SR)+len(y)] += y
    for _ in range(26): i = rng.integers(int(.2*SR), int(1.2*SR)); q = t_(.045); f = rng.uniform(600, 1900); y = np.sin(2*np.pi*(f*q+f*7*q*q))*np.exp(-q*90)*rng.uniform(.08, .3); x[i:i+len(y)] += y
    return x*g*.7
def viento(d, a=300, b=1800, g=1.): t = t_(d); x = ruido(d); return (filt(x, [a, b], 'band')*np.sin(np.pi*t/d)**2)*g*.35
def corte(): d = .42; t = t_(d); return (filt(ruido(d), 5200, 'high')*np.exp(-((t-.12)/.07)**2)*.35+np.sin(2*np.pi*3400*t)*np.exp(-np.maximum(0, t-.12)*15)*(t > .12)*.10)
def rodar(d, f=240): t = t_(d); x = filt(ruido(d), [f, f*5], 'band')*(.55+.45*np.sign(np.sin(2*np.pi*(8*t+.6*t*t)))*.6); return x*np.minimum(1, t*5)*np.minimum(1, (d-t)*6)*.22
def molino(d): t = t_(d); e = np.minimum(1, t*6)*np.minimum(1, (d-t)*9); x = .5*np.sign(np.sin(2*np.pi*118*t))*.2+filt(ruido(d), [700, 5200], 'band')*(.5+.5*np.sin(2*np.pi*31*t))*.6; return filt(x, 6500, 'low')*e*.42
def pajaros(d):
    x = np.zeros(int(d*SR))
    for k in range(int(d*1.3)):
        i = rng.integers(0, len(x)); f = rng.uniform(2900, 4600)
        for j in range(rng.integers(2, 5)): q = t_(.07); y = np.sin(2*np.pi*(f*q+1500*np.sin(np.pi*q/.07)*q*.35))*np.sin(np.pi*q/.07)*.05; a = i+int(j*.1*SR); b = y[:max(0, len(x)-a)]; x[a:a+len(b)] += b
    return x
def musica(P, prog, a, b, bpm=92, g=1., bat=True, desde=0., patron=((0, 1.4), (1.5, .4), (2.5, 1.2))):
    bt = 60/bpm; c = 0; t = a
    while t < b-.05:
        ac, bj = prog[c % len(prog)]
        for q, du in patron:
            if t+q*bt < b:
                for k, n in enumerate(ac): P.pon(rodhes(n, du*bt, .85-.1*(q > 0)), t+q*bt+k*.012, g*.95, (k-1.5)*.22, .35)
        for q, n in ((0, bj), (1.5, bj+7), (2, bj), (3, bj+7), (3.5, bj+12)):
            if t+q*bt < b: P.pon(contra(n, bt*.95), t+q*bt, g)
        if bat:
            for q in range(8):
                u = t+(q/2+(.08 if q % 2 else 0))*bt
                if u < b: P.pon(escobilla(.13 if q % 2 else .2, 1.2 if q % 4 == 2 else .8), u, g, .2)
            for q in (0, 2.5): 
                if t+q*bt < b: P.pon(bombo(), t+q*bt, g*.85)
            for q in (1, 3):
                if t+q*bt < b: P.pon(chasq(), t+q*bt, g*.8, -.1, .5)
        t += 4*bt; c += 1
BOSSA = [((62, 65, 69, 72), 38), ((59, 65, 67, 71), 43), ((60, 64, 67, 71), 36), ((61, 64, 67, 70), 45)]
LOFI = [((57, 60, 64, 67), 45), ((62, 65, 69, 72), 38), ((55, 59, 62, 65), 43), ((60, 64, 67, 71), 36)]
TENSO = [((57, 60, 64), 45), ((57, 60, 65), 41), ((57, 62, 65), 38), ((56, 59, 64), 40)]
def v1(P):
    musica(P, BOSSA, 0, 10.5, 108, .8, patron=((0, .9), (1.5, .4), (2.5, .4), (3.5, .4))); P.pon(pajaros(10.5), 0, .5, -.4, .3); P.pon(viento(1.0, 400, 2600), 3.6, .7); P.pon(zambullida(1.25), 4.55, 1., 0, .35); P.pon(viento(2.2, 200, 900), 6.2, .6); P.pon(metal(1568, 1.1, .5), 9.0, .5, .2, .5)
def v2(P):
    musica(P, LOFI, 0, 11.5, 88, .9)
    for a in (.15, 3.2, 6.0): P.pon(corte(), a+.05, 1., 0, .4); P.pon(viento(.9, 300, 1600), a+.2, .8)
    for a in (2.9, 5.7, 8.3, 10.5): P.pon(viento(1.0, 200, 1100), a, .6)
    for a, n in ((1.2, 76), (3.8, 79), (6.55, 83), (9.3, 76), (9.42, 79), (9.54, 83)): P.pon(metal(hz(n+12), .7, .5), a, .5, 0, .5)
    P.pon(madera(420, 1.), 11.42, .8)
def v3(P):
    T0, DT, n = .62, 1/17., 94; TU = 6.15; TC = TU+1.55
    P.pon(timbre(.66), 0, 1., -.1, .2); P.pon(madera(210, 1.5, .25), T0, 1.); P.pon(metal(2100, .5, .6), T0+.02, .6)
    for i in range(n):
        t = T0+(i+.75)*DT
        if t > TU+.05: break
        P.pon(madera(780+rng.uniform(-90, 90)+240*(i/n), .62+.10*(i % 4 == 0)), t, .9, .35*math.sin(i*.23), .15)
    for k in range(5): P.pon(madera(900, .3*math.exp(-k*.5)), TU+.1+k*.23, .8)
    musica(P, TENSO, 0.62, TU-.1, 102, .5, bat=False, patron=((0, .3), (1, .3), (2, .3), (3, .3)))
    P.pon(madera(300, 1.6, .3), TC+.29, 1.1, 0, .5); P.pon(madera(520, .8), TC+.35, .8)
    P.pon(chorro(1.75), TC+.5, 1.15, 0, .2); musica(P, LOFI, 9.25, 13., 88, 1.0); P.pon(pajaros(4), 9.2, .45, .4, .3)
def v4(P):
    for i, f in enumerate((660, 660, 990)): P.pon(metal(f, .35, .8), .35+i*.4, .55)
    musica(P, TENSO, 1.25, 10.2, 132, .72, patron=((0, .5), (1.5, .4), (2, .4), (3.5, .3))); P.pon(rodar(7.0, 260), 1.25, .8, -.2); P.pon(rodar(6.8, 330), 1.3, .7, .25); P.pon(rodar(8.4, 200), 1.6, .8)
    for t in np.arange(1.6, 8.1, .31): P.pon(madera(rng.uniform(500, 1100), .35), t+rng.uniform(-.08, .08), .8, rng.uniform(-.5, .5), .2)
    P.pon(madera(260, 1.6, .25), 8.13, 1.1, .1, .3); P.pon(madera(330, 1.2, .2), 8.33, 1., .2, .3); P.pon(viento(.7, 500, 3000), 10.05, .7); P.pon(zambullida(1.2), 10.72, 1., 0, .35)
    for i, k in enumerate((72, 76, 79, 84)): P.pon(metal(hz(k), 1.2, .8), 10.95+i*.09, .6, 0, .5)
    musica(P, LOFI, 11.0, 13., 100, .9)
def v5(P):
    d = 1.1; P.pon(madera(1500, 1.2, .06), .9, 1.); P.pon(madera(700, .6, .08), .99, .8); P.pon(viento(.9, 300, 2400), 1.05, 1.)
    for t in np.sort(rng.uniform(1.6, 3.9, 55)): P.pon(madera(rng.uniform(420, 980), rng.uniform(.25, .6)), t, .8, rng.uniform(-.7, .7), .25)
    P.pon(molino(2.65), 2.75+d, 1., 0, .1); P.pon(viento(.5), 2.6+d, .6); P.pon(viento(2.5, 90, 500), 5.4+d, 1.1)
    for t in np.arange(6.9, 7.9, .13): P.pon(metal(rng.uniform(900, 1500), .12, .5), t+d, .4, rng.uniform(-.4, .4), .4)
    P.pon(chorro(2.65), 7.9+d, 1.2, 0, .15); P.pon(viento(.6), 10.25+d, .7); musica(P, LOFI, 0, 14.6, 92, .8); P.pon(metal(1568, 1.4, .7), 10.6+d, .6, 0, .6)
DUR = {'v1': 10.5, 'v2': 11.5, 'v3': 13., 'v4': 13., 'v5': 14.6}
if __name__ == '__main__':
    k, sal = sys.argv[1:3]; P = Pista(DUR[k]); globals()[k](P); x = P.x+cola(P.r)*.55; n = int(DUR[k]*SR); x = x[:n]; f = int(.25*SR)
    if k not in ('v1', 'v2'): x[-f*2:] *= np.linspace(1, 0, f*2)[:, None]**.7
    else: x[-int(.03*SR):] *= np.linspace(1, 0, int(.03*SR))[:, None]
    x = np.tanh(x/np.percentile(np.abs(x), 99.7)*.8)*.9
    with wave.open(sal, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes())
