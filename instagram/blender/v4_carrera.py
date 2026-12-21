"""Reel 4: ¿Cuál llega primero? Carrera de tres granos."""
from kit3d import *
import json
FIN = 312; S = escena(6, 67, FIN, mundo='#dbe6f2', fuerza=.55, exp=.12)
MA = m_madera('#cfa676', '#ad7e4b', .5); caja('mesa', (500, 500, 5), MA, (0, 0, -2.5), .5)
pa = caja('pared', (900, 2, 300), mat('pared', '#76834f', .95), (0, 95, 100)); pa.visible_shadow = False; pa = caja('pared', (2, 900, 300), pa.data.materials[0], (-130, 0, 100)); pa.visible_shadow = False
# ---- pista: curva 3D que baja en eses hasta el borde de la taza
KP = [(-34, 30, 47), (-26, 30, 43), (-14, 29, 37.5), (0, 27, 33), (12, 22, 30), (17, 12, 27.6), (11, 3, 25.4), (-2, 0, 23.4), (-14, -4, 21), (-19, -13, 18.6), (-13, -22, 16.4), (0, -25, 14.6), (9, -26, 13.6), (16, -27, 13.3)]
from scipy.interpolate import CubicSpline
KP = np.array(KP, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(KP, axis=0), axis=1))]; cs = CubicSpline(L, KP)
g = np.linspace(0, L[-1], 1200); PT = cs(g); LL = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PT, axis=0), axis=1))]; LT = LL[-1]
def marco(s):
    """posición, tangente, lado, normal en la distancia s"""
    q = np.interp(s, LL, g); p = cs(q); t = cs(q, 1); t = t/np.linalg.norm(t); k = cs(q, 2)
    peralte = np.clip((k[0]*-t[1]+k[1]*t[0])*2.2, -.24, .24)
    l = np.array([-t[1], t[0], 0]); l /= np.linalg.norm(l); n = np.cross(t, l); l2 = l*math.cos(peralte)+n*math.sin(peralte); return p, t, l2, np.cross(t, l2)
CAR = 2.05                                             # separación entre carriles
perf = [(-3.55, -.35), (-3.55, .95), (-3.42, 1.05), (-3.25, .95), (-3.1, .22)]
for k in (-1, 0, 1):
    c = k*CAR; perf += [(c-.86, .10), (c-.55, .0), (c, -.03), (c+.55, .0), (c+.86, .10)]
    if k < 1: perf += [(c+.97, .34), (c+1.03, .37), (c+1.08, .34)]
perf += [(3.1, .22), (3.25, .95), (3.42, 1.05), (3.55, .95), (3.55, -.35)]
MR = mat('marmol', '#f3efe7', .2, capa=.6, capa_rug=.08); n = ruido(MR, .28, 10, .62, 2.4); r = rampa(MR, n.outputs['Fac'], [(.42, '#f6f3ec'), (.5, '#d8d1c4'), (.55, '#f4f0e8')]); une(MR, r.outputs[0], bsdf(MR).inputs['Base Color'])
NS = 420; v = []; f = []; M = len(perf)
for i in range(NS+1):
    p, t, l, nn = marco(LT*i/NS)
    for a, b in perf: v.append(p+l*a+nn*b)
for i in range(NS):
    for j in range(M): f.append((i*M+j, i*M+(j+1) % M, (i+1)*M+(j+1) % M, (i+1)*M+j))
f += [tuple(range(M)), tuple(range(NS*M, NS*M+M))[::-1]]; obj('pista', malla('pista', v, f), MR)
OL = mat('oliva', OLIVA, .45, capa=.4); CO = m_metal('#d5d7da', .16); BL = mat('bl', '#f8f5ee', .6); NE = mat('ne', '#1a1a1c', .5)
for s in np.linspace(3, LT-13, 10):                    # patas
    p, t, l, nn = marco(s)
    for k in (-1, 1): a = p+l*2.9*k-nn*.3; tubo('pata', [(a[0], a[1], a[2]), (a[0], a[1], a[2]/2), (a[0], a[1], 0)], .22, CO); torno('pie', [(0, .25), (.8, .2), (.9, 0)], 24, CO).location = (a[0], a[1], 0)
def cruz(s, M_, ancho=.5, z=.03, dam=False):
    p, t, l, nn = marco(s); N = 12
    for i in range(N):
        for q in range(2 if dam else 1):
            a0, a1 = -3.1+6.2*i/N, -3.1+6.2*(i+1)/N; s0 = s+(q*ancho if dam else 0); w = []
            for ss, aa in ((s0, a0), (s0, a1), (s0+ancho, a1), (s0+ancho, a0)): P, T, L_, NN = marco(ss); w.append(P+L_*aa+NN*(altura(aa)+z))
            obj('cz', malla('cz', w, [(0, 1, 2, 3)]), ((NE, BL)[(i+q) % 2] if dam else M_), suave=False)
def altura(a): return float(np.interp(a, [x for x, _ in perf[4:-4]], [y for _, y in perf[4:-4]]))
S0, SF = 4.2, LT-5.0
cruz(S0+1.0, OL, .5, .07); cruz(SF, None, .55, .03, True)
# arco de llegada
p, t, l, nn = marco(SF+.5)
A = p+l*3.4; Bb = p-l*3.4
for q in (A, Bb): tubo('poste', [q+nn*.9, q+nn*3.4, q+nn*6.2], .16, CO)
v = []; 
for i in range(13):
    for j in range(5): v.append(A+(Bb-A)*i/12+nn*(4.6+1.5*j/4))
o = obj('bandera', malla('ban', v, [(i*5+j, (i+1)*5+j, (i+1)*5+j+1, i*5+j+1) for i in range(12) for j in range(4)]), NE, suave=False); o.data.materials.append(BL); o.data.polygons.foreach_set('material_index', [(i+j) % 2 for i in range(12) for j in range(4)])
# ---- taza de llegada
pe, te_, le, ne = marco(LT); TX = np.array([pe[0]+6.6, pe[1]-.6]); CE = m_ceramica('#f7f4ed', .22); R, H = 6.2, 8.2; ta, rin = taza(R, H, CE, e=.4); ta.location = (*TX, .36); ta.rotation_euler.z = math.radians(-50)
ZL = .36+6.6; CR = m_crema(.72); liq, pon = superficie(rin(6.6)+.1, CR, 50, 100, (*TX, ZL))
GO = mat('gota', '#7a4520', .08, capa=.6); gotas = []; rr = random.Random(9)
# ---- corredores: claro, medio y oscuro
def m_tueste(a, b): 
    m = m_grano(a, b); [setattr(n.inputs[4], 'default_value', 1.1) for n in m.node_tree.nodes if n.type == 'MAP_RANGE']; [setattr(n.inputs[3], 'default_value', 1.0) for n in m.node_tree.nodes if n.type == 'MAP_RANGE']; return m
TU_ = [('#d9a566', '#a87339'), ('#8a4f26', '#552b12'), ('#3b2015', '#160a06')]; COR = []
for i, (a, b) in enumerate(TU_):
    g_ = grano_malla(1.95, 1.45, 1.05, 80, 56, i*4); g_.materials.append(m_tueste(a, b)); g_.polygons.foreach_set('use_smooth', [True]*len(g_.polygons)); o = bpy.data.objects.new('cor%d' % i, g_); S.collection.objects.link(o); o.rotation_mode = 'QUATERNION'; COR.append(o)
# obstáculo: terrón de azúcar en el carril A y B
AZ = mat('azucar', '#fbf9f4', .85, sss=.3); n = ruido(AZ, 7, 3, .8); relieve(AZ, n.outputs['Fac'], .5, .06); SOB = LT*.845; p, t, l, nn = marco(SOB+1.2)
o = caja('terron', (1.6, 3.5, 1.55), AZ, p+l*CAR*.5+nn*.92, .14, 3); o.rotation_euler = (0, math.asin(-t[2])*1, math.atan2(t[1], t[0])); TER = o; ter0 = Vector(o.location)
# decorado
sembrar(granos(), 90, lambda q: (q.uniform(-40, 40), q.uniform(-50, 50)), 4, z=.22)
for a in ((-6, 14, 0, .3), (-4.2, 15.4, 0, 1.0), (-5, 14.6, 1.6, .7), (24, 4, 0, .4)): o = caja('t', (2, 2, 1.6), AZ, (a[0], a[1], a[2]+.8), .14, 2); o.rotation_euler.z = a[3]
CN = mat('canela', '#8a4a22', .7)
for i in range(3): tubo('can', [(-27+i*1.9, -6, .8), (-25+i*1.9, 0, .8), (-24+i*1.9, 7, .8)], .75, CN)
# ---- guion de la carrera: distancia de cada uno por segundo (gana el C, que viene último)
from scipy.interpolate import PchipInterpolator as PC
T0 = 1.25
D = SF-S0; HI = SOB-1.35-S0                            # contra el terrón
K = {0: [(T0, 0), (2.2, .085*D), (4, .30*D), (6, .56*D), (7.6, .80*D), (8.1, HI), (8.4, HI-1.0), (8.75, HI-.75), (9.4, HI-.75), (13, HI-.75)],
     1: [(T0, 0), (2.3, .070*D), (4, .275*D), (5.3, .475*D), (6, .585*D), (7.6, .775*D), (8.3, HI-.02), (8.55, HI-.8), (9.0, HI-.6), (13, HI-.6)],
     2: [(T0+.35, 0), (2.6, .062*D), (4, .245*D), (6, .525*D), (7.6, .735*D), (8.3, .805*D), (9.3, .925*D), (9.85, D), (10.2, D+5.0)]}
FN = {k: PC(*zip(*q)) for k, q in K.items()}
def dist(k, t): q = K[k]; return 0. if t <= q[0][0] else float(FN[k](min(t, q[-1][0])))
TS = K[2][-1][0]; vs_ = 11.0                          # sale volando de la pista
p_, t_, l_, n_ = marco(LT); p2 = p_-l_*CAR*1+n_*.62; ZC = ZL; 
KV = {0: 1, 1: 0, 2: -1}
Tv = .52; vz = ((ZC-p2[2])+.5*70*Tv**2)/Tv; TI = TS+Tv
for i in range(130):
    q = rr.choice([.05, .07, .1, .14, .2]); a = rr.uniform(0, 6.283); gotas.append((torno('go', [(q*math.sin(b), -q*math.cos(b)) for b in np.linspace(0, math.pi, 9)], 12, GO), a, rr.uniform(1.5, 8), rr.uniform(14, 34)))
from mathutils import Quaternion, Matrix
def corredor(k, t):
    s = dist(k, t); c = KV[k]*CAR; p, tt, l, nn = marco(min(S0+s, LT)); vel = (dist(k, t+.05)-dist(k, t-.05))/.1
    if k == 2 and t > TS:
        x = t-TS; q = p2+(np.array([*TX, ZC])-p2)*np.array([x/Tv, x/Tv, 0])+np.array([0, 0, vz*x-35*x*x]); zf = ZC-.1+.35*0; 
        if t > TI: y = t-TI; q = np.array([*TX, ZC+.25-2.6*math.exp(-y*2.6)*math.cos(y*6.5)*(1 if y > .01 else 0)])
        gi = s/.62+(min(t, TI)-TS)*13+0*(t-TI); return q, tt, l, nn, gi, 0
    b = abs(math.sin(s*1.15+k*1.7))*.42*cl(vel/14)+ (.10*abs(math.sin(t*9+k)) if t < T0 else 0)
    if t > 8.1 and k < 2: y = t-(8.15 if k == 0 else 8.35); b += max(0, 9*y-40*y*y*.9)*.5 if 0 < y < .25 else 0
    return p+l*(c+.12*math.sin(s*.5+k*2)*cl(vel/10))+nn*(.57+b), tt, l, nn, s/.66, vel
so = sol(-118, 48, 5.4, '#ffdca6', 1.2); VEN = ventana(so, (0, 0, 20), 170, 120, 130, 3, 3, 4)
luz((60, -60, 70), (0, 0, 15), 40000, 60, '#e8f0ff')
C = camara(44, 4.5); pos = {}
GR = []                                                # cámara suavizada
for i in range(FIN+30):
    t = i/FPS; d = [dist(k, t) for k in range(3)]; m = .5*max(d)+.2*sum(d)/3*1.0+.3*min(d) if t < 7.7 else d[2]*.6+.4*max(d[0], d[2]); GR.append(S0+m)
GR = np.array(GR); from scipy.ndimage import gaussian_filter1d as gf; GS = gf(GR, 9, mode='nearest')
PC_ = np.array([marco(min(s, LT))[0] for s in GS]); TG = np.array([marco(min(s+3, LT))[1] for s in GS]); TG = gf(TG, 16, axis=0, mode='nearest')
def cuadro(t):
    i = min(int(round(t*FPS)), len(GS)-1)
    for k, o in enumerate(COR):
        q, tt, l, nn, gi, vel = corredor(k, t); m = Matrix((tuple(l), tuple(tt), tuple(nn))).transposed(); o.location = q; o.rotation_quaternion = (m.to_quaternion() @ Quaternion((1, 0, 0), -gi+(k*.5+.4) if gi else .0+(.1*math.sin(t*14+k*2) if t < T0 else 0))); 
        if k == 2 and t > TI: o.rotation_quaternion = m.to_quaternion() @ Quaternion((1, .3, 0), .3+.12*math.sin(5*(t-TI))*math.exp(-(t-TI)*.8))
    x = t-TI
    def h(X, Y):
        z = .03*np.sin(1.3*X+2*t)+.03*np.sin(1.6*Y-1.6*t)
        if x > 0:
            d = np.hypot(X, Y); on = math.exp(-x*1.1); z = z+on*1.0*np.cos(1.9*(d-6*x))*np.exp(-((d-6*x)/2.6)**2)*min(1, x*8)-1.6*np.exp(-(d/1.3)**2)*math.exp(-x*5)*min(1, x*10)
        return z
    pon(h)
    for o, a, vv, z0 in gotas:
        z = ZL+.1+z0*x-45*x*x; o.hide_render = not (x > 0 and z > ZL-.2); o.location = (TX[0]+math.cos(a)*(.8+vv*x), TX[1]+math.sin(a)*(.8+vv*x), z)
    y = t-8.15; TER.location = ter0+Vector(marco(SOB)[1])*(.35*(1-math.exp(-max(0, y)*14))); 
    # cámara: de frente y un poco arriba, siguiendo al pelotón; al final, la taza
    b = PC_[i]; tg = TG[i]; az0 = math.atan2(tg[1], tg[0])
    di = camino(t, [(0, 25), (T0, 23), (2.6, 31), (7.2, 33), (8.2, 30), (9.0, 29), (9.8, 27), (10.4, 30), (11.6, 31), (99, 31)])
    el = math.radians(camino(t, [(0, 27), (T0, 26), (3, 33), (7.4, 33), (8.3, 30), (9.6, 34), (10.4, 30), (12, 33), (99, 33)]))
    az = az0+math.radians(camino(t, [(0, 16), (T0, 10), (3, -28), (5.2, 26), (7.2, 22), (8.3, -34), (9.7, -40), (10.6, -60), (12.5, -70), (99, -70)]))
    k3 = ease((t-9.75)/.85); ob = Vector(mez(tuple(b+np.array([0, 0, .6])), (TX[0]-.6, TX[1], 8.0), k3))
    if t > 9.75: az = mez(CAZ['a'], math.radians(-72), k3) if 'a' in CAZ else az
    elif t > 9.6: CAZ['a'] = az
    C.location = ob+Vector((math.cos(az)*math.cos(el), math.sin(az)*math.cos(el), math.sin(el)))*di; mirar(C, ob); C.data.dof.focus_distance = di
    VEN.location = Vector((ob.x, ob.y, ob.z))+Vector(so['dir'])*170
    bpy.context.view_layer.update(); pos[i+1] = [proyectar(o.location+Vector((0, 0, 1.9))) for o in COR]
CAZ = {}
for i in range(int(9.6*FPS), int(9.75*FPS)+1):         # deja fijo el ángulo desde el que arranca el giro final
    if i/FPS > 9.6:
        tg = TG[i]; CAZ['a'] = math.atan2(tg[1], tg[0])+math.radians(camino(i/FPS, [(8.3, -34), (9.7, -40)]))
if len(sys.argv) > 2 and sys.argv[2] == 'pos':
    for i in range(FIN): cuadro(i/FPS)
    json.dump(pos, open(sys.argv[1], 'w'))
elif __name__ == '__main__': correr(cuadro, 'carrera', FIN)
