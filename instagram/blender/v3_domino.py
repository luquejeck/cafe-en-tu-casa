"""Reel 3: No me hables hasta que caiga la última."""
from kit3d import *
FIN = 312; S = escena(6, 67, FIN, mundo='#dbe6f2', fuerza=.5, exp=.12)
MA = m_madera('#d2ab7c', '#b0824f', .5); caja('mesa', (260, 260, 5), MA, (0, 0, -2.5), .5)
pa = caja('pared', (700, 2, 260), mat('pared', '#e9e4d8', .9), (0, 150, 60)); pa.visible_shadow = False
# ---- fichas: w espesor, a ancho, h alto, d paso
w, an, h, d = .75, 2.3, 4.6, 1.95
NE = mat('ficha', '#17171a', .28, capa=.6, capa_rug=.08); OL = mat('oliva', OLIVA, .3, capa=.6, capa_rug=.08); PU = mat('punto', '#f3efe6', .5)
base = caja('fic', (w, an, h), NE, (0, 0, 0), .12, 3)
def cortar(nombre, M, dots):
    """Ficha con pivote en la arista inferior delantera (x=0); mira hacia +x."""
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(base.evaluated_get(dg)); me.materials.clear(); me.materials.append(M); me.materials.append(PU)
    vs = [tuple(v.co) for v in me.vertices]; fs = [tuple(p.vertices) for p in me.polygons]; mi = [0]*len(fs)
    vs = [(x-w/2, y, z+h/2) for x, y, z in vs]
    for lado in (-1, 1):
        X = -w-.012 if lado < 0 else .012
        for (py, pz) in dots:
            b = len(vs); vs += [(X, py+.21*math.cos(t), pz+.21*math.sin(t)) for t in np.linspace(0, 6.283, 16, endpoint=False)]; fs.append(tuple(range(b, b+16))[::lado]); mi.append(1)
        b = len(vs); vs += [(X, -an*.38, h/2-.03), (X, an*.38, h/2-.03), (X, an*.38, h/2+.03), (X, -an*.38, h/2+.03)]; fs.append((b, b+1, b+2, b+3)[::lado]); mi.append(1)
    m = malla(nombre, vs, fs); m.materials.append(M); m.materials.append(PU); m.polygons.foreach_set('material_index', mi); return m
def pts(n, c): u = .52; P = {1: [(0, 0)], 2: [(-u, u), (u, -u)], 3: [(-u, u), (0, 0), (u, -u)], 4: [(-u, u), (u, u), (-u, -u), (u, -u)], 5: [(-u, u), (u, u), (0, 0), (-u, -u), (u, -u)], 6: [(-u, u), (u, u), (-u, 0), (u, 0), (-u, -u), (u, -u)]}; return [(y, z+c) for y, z in P[n]]
MM = [cortar('f%d%d' % (i, j), NE, pts(i, h*.75)+pts(j, h*.25)) for i, j in ((1, 3), (5, 2), (4, 4), (6, 1), (2, 6), (3, 5))]; MO = cortar('fo', OL, pts(1, h*.75)+pts(1, h*.25)); base.hide_render = True
# ---- recorridos (dibujan una taza vista de arriba)
def muestrear(P, paso=d):
    P = np.array(P, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; n = int(L[-1]//paso); s = np.arange(n+1)*L[-1]/n
    q = np.c_[np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])]; e = .3; a = np.c_[np.interp(s+e, L, P[:, 0]), np.interp(s+e, L, P[:, 1])]-np.c_[np.interp(s-e, L, P[:, 0]), np.interp(s-e, L, P[:, 1])]
    return q, np.arctan2(a[:, 1], a[:, 0])
W2, HT = 15, 25
entrada = curva_suave([(-14, -74), (-13, -62), (-6, -50), (3, -41), (4, -30), (-3, -20), (-9, -10), (-8, -2), (0, 0)], 20)
der = curva_suave([(0, 0), (6, 0), (10.5, 2.2), (13.6, 8), (15, 16), (15.5, 25), (11, 27.4), (0, 28.5)], 20)
asa = curva_suave([(14.4, 8.5), (20, 6.2), (25.5, 8.5), (27.3, 14), (25, 19.6), (18.4, 21.2)], 20)
izq = curva_suave([(0, 28.5), (-11, 27.4), (-15.5, 25), (-15, 16), (-13.6, 8), (-10.5, 2.6), (-6.2, 1.2)], 20)
hum = curva_suave([(0, 28.5), (.2, 33), (4, 37), (4.2, 41.5), (-1.5, 45.5), (-3.8, 50), (0, 55), (3, 60), (2.6, 65)], 20)
q0, a0 = muestrear(entrada); q1, a1 = muestrear(der); qa, aa = muestrear(asa); qi, ai = muestrear(izq); qh, ah = muestrear(hum)
# ---- caída: la primera cae sola y cada una queda apoyada en la siguiente
tc = math.asin((d-w)/h); TB = np.linspace(0, math.radians(82), 300)
def tope(sig):
    """Mayor ángulo de una ficha sin atravesar a la siguiente, inclinada sig."""
    # cara trasera de la siguiente: pasa por (d-w cos, w sin) con dirección (sin, cos)
    x0, z0 = d-w*math.cos(sig), w*math.sin(sig); nx, nz = -math.cos(sig), math.sin(sig)
    ok = (h*np.sin(TB)-x0)*nx+(h*np.cos(TB)-z0)*nz >= -1e-6; k = np.argmin(ok) if not ok.all() else len(ok)
    return TB[max(0, k-1)]
TT = np.array([tope(s) for s in TB])
DT = 1/17.                                          # segundos entre fichas
tab = [np.linspace(0, 1, 13)**1.7*tc]
for _ in range(9): tab.append(np.interp(tab[-1], TB, TT))
tab = np.concatenate([t[:-1] for t in tab]); taun = np.arange(len(tab))/12
def ang(tau): return float(np.interp(tau, taun, tab)) if tau > 0 else 0.
T0 = .62                                            # golpe del despertador
fichas = []; rr = random.Random(3)
def poner(q, a, t0, sent=1, desde=0, salta=()):
    for i in range(desde, len(q)):
        if i in salta: continue
        o = bpy.data.objects.new('fi', rr.choice(MM)); S.collection.objects.link(o); o.location = (*q[i], 0); o.rotation_mode = 'ZYX'; o.rotation_euler = (0, 0, a[i]); fichas.append([o, t0+i*DT])
    return t0+(len(q)-1)*DT
t1 = poner(q0, a0, T0); t2 = poner(q1, a1, t1, desde=1)
k = int(np.argmin(np.hypot(*(q1-np.array([13.9, 8.6])).T))); poner(qa, aa, t1+k*DT, desde=1)
poner(qi, ai, t2, desde=1); t3 = poner(qh, ah, t2, desde=1)
ULT = fichas[-1][0]; ULT.data = MO; TU = fichas[-1][1]; DUDA = 1.55; TC = TU+DUDA
print('TIEMPOS', round(t1, 2), round(t2, 2), round(TU, 2), len(fichas), flush=True)
fin2 = np.array(qh[-1]); dirf = np.array([math.cos(ah[-1]), math.sin(ah[-1])])
# ---- taza real al final, cucharita
CE = m_ceramica('#f7f4ed', .25); te, rin = taza(4.2, 5.8, CE); CX, CY = 1.4, 78.5; te.location = (CX, CY, .36); te.rotation_euler.z = math.radians(-28)
CR = m_crema(.8); liq, pon = superficie(1.0, CR, 30, 80); liq.location = (CX, CY, 1)
CU = m_metal('#cfd1d4', .16)
CF = mat('chorro', '#4a2410', .1, capa=.7)
CHN = 40; ch = torno('cho', [(1, i/CHN) for i in range(CHN+1)], 20, CF); chb = np.array([v.co[:] for v in ch.data.vertices])
vap = vapor((CX, CY, 6), 7, 12, 3, .5)
# ---- despertador
DE = bpy.data.objects.new('desp', None); S.collection.objects.link(DE); CO = m_metal('#d4d6d9', .14)
def par(o): o.parent = DE; return o
q = par(torno('cuerpo', [(0, -1.6), (3.5, -1.6), (3.9, -1.3), (3.9, 1.3), (3.6, 1.62), (3.25, 1.62), (3.25, 1.3), (0, 1.3)], 72, NE)); q.rotation_euler.x = math.pi/2
q = par(torno('cara', [(0, 1.33), (3.25, 1.33)], 72, PU)); q.rotation_euler.x = math.pi/2
for i in range(12):
    a = i*math.pi/6; g = i % 3 == 0; q = par(caja('m', (.16 if g else .09, .06, .62 if g else .36), NE, (2.75*math.sin(a), -1.37, 2.75*math.cos(a)))); q.rotation_euler.y = a
for L, a, gr, M in ((1.55, -5.24+math.radians(0), .24, NE), (2.25, 0, .16, NE)):
    a = math.radians(210) if L < 2 else 0; q = par(caja('ag', (gr, .07, L), M, (L/2*math.sin(a), -1.42, L/2*math.cos(a)))); q.rotation_euler.y = a
q = par(caja('ag', (.09, .07, 2.4), OL, (1.2*math.sin(1.9), -1.48, 1.2*math.cos(1.9)))); q.rotation_euler.y = 1.9
for s in (-1, 1):
    q = par(torno('camp', curva_suave([(0, 1.35), (.9, 1.2), (1.45, .6), (1.6, 0)], 6), 40, CO)); q.location = (s*2.35, 0, 3.75); q.rotation_euler.y = s*.52
    q = par(tubo('pata', [(s*2.1, 0, -3.1), (s*2.9, 0, -4.55)], .28, CO))
par(tubo('manija', [(-1.5, 0, 5.6), (0, 0, 6.5), (1.5, 0, 5.6)], .17, CO)); q = par(caja('mart', (.5, .5, 1.1), CO, (0, 0, 4.7), .1))
p0 = np.array(q0[0]); u0 = np.array([math.cos(a0[0]), math.sin(a0[0])])
# ---- desayuno alrededor
ME = mat('masa', '#c47a35', .38, capa=.45, capa_rug=.2); n = ruido(ME, .7, 6, .6); r = rampa(ME, n.outputs['Fac'], [(.3, '#8f4a17'), (.6, '#d08a3e'), (.8, '#e6b064')]); une(ME, r.outputs[0], bsdf(ME).inputs['Base Color'])
def medialuna(loc, rz, e=1):
    v = []; f = []; N = 90; K = 24
    for i in range(N+1):
        s = i/N; a = math.radians(200)*(s-.5); g = 1.55*math.sin(math.pi*min(max(s, .015), .985))**.62; seg = (s*9) % 1; g *= .9+.16*math.sin(math.pi*seg)**.5
        for k in range(K): b = 2*math.pi*k/K; R = 4.0+g*math.cos(b); v.append((R*math.sin(a), R*math.cos(a)-3, max(-.95, g*.85*math.sin(b))))
    for i in range(N):
        for k in range(K): f.append((i*K+k, i*K+(k+1) % K, (i+1)*K+(k+1) % K, (i+1)*K+k))
    f += [tuple(range(K))[::-1], tuple(range(N*K, N*K+K))]
    o = obj('ml', malla('ml', v, f), ME, loc=(*loc, .95*e)); o.rotation_euler.z = rz; o.scale = (e,)*3
def plato(loc, R): 
    o = torno('pl', curva_suave([(0, 0), (R*.6, 0), (R*.7, .15), (R, .95), (R*1.01, 1.05), (R*.97, 1.02), (R*.68, .35), (0, .3)], 6), 96, CE); o.location = (*loc, 0)
plato((-22, -44), 9); 
for q, a in (((-24, -42), .3), ((-19.5, -46.5), 2.5)): medialuna(q, a, .95); bpy.data.objects[-1]
for o in [o for o in S.objects if o.name.startswith('ml')]: o.location.z += .35
medialuna((15, -33), -.7); medialuna((-19, -14), 1.9)
def terron(x, y, z=0, r=0): o = caja('t', (1.5, 1.5, 1.2), AZ, (x, y, z+.6), .12, 2); o.rotation_euler.z = r
AZ = mat('azucar', '#fbf9f4', .85, sss=.3); n = ruido(AZ, 9, 3, .8); relieve(AZ, n.outputs['Fac'], .5, .05)
for a in ((14, -53, 0, .3), (16, -51.6, 0, 1.1), (14.9, -52.4, 1.2, .8), (-16.5, -27, 0, .5)): terron(*a)
sembrar(granos(), 60, lambda q: q.choice([(q.uniform(8, 26), q.uniform(-70, -40)), (q.uniform(-34, -18), q.uniform(-34, 0)), (q.uniform(20, 32), q.uniform(-20, 0)), (q.uniform(-22, -9), q.uniform(60, 86)), (q.uniform(12, 24), q.uniform(62, 90))]), 5, z=.22)
def cuchara(loc, rz):
    e = bpy.data.objects.new('cu', None); S.collection.objects.link(e); e.location = (*loc, 0); e.rotation_euler.z = rz; q = tubo('mango', [(1.4, 0, .35), (4, 0, .7), (8, 0, .45), (11, 0, .25)], .22, CU); q.parent = e; v = []; f = []
    for i in range(13):
        for k in range(28): a = 2*math.pi*k/28; s = i/12; v.append((1.75*s*math.cos(a), 1.1*s*math.sin(a), -.42*(1-s*s)+.5))
    for i in range(12):
        for k in range(28): f.append((i*28+k, i*28+(k+1) % 28, (i+1)*28+(k+1) % 28, (i+1)*28+k))
    o = obj('pala', malla('pala', v, f), CU); o.parent = e; o.modifiers.new('s', 'SOLIDIFY').thickness = .09
cuchara((11.5, 69.5), math.radians(8)); cuchara((14, -24), math.radians(100))
so = sol(158, 33, 5.6, '#ffd9a0', 1.3); VEN = ventana(so, (0, 0, 2), 190, 90, 100, 3, 3, 4)
luz((40, -60, 60), (0, 0, 0), 26000, 50, '#e8f0ff')
C = camara(46, 4)
todo = np.r_[q0, q1[1:], qh[1:]]
def frente(t): return todo[int(cl((t-T0)/DT, 0, len(todo)-1))] if t < 99 else todo[-1]
fr = np.array([frente(i/FPS) for i in range(FIN+40)]); from scipy.ndimage import gaussian_filter1d as gf; fs = gf(fr, 7, axis=0, mode='nearest')
TV = TC+.42                                          # empieza a servirse
def cuadro(t):
    for o, t0 in fichas:
        if o is ULT: continue
        o.rotation_euler.y = ang((t-t0)/DT)
    # la última: recibe el golpe, se tambalea, frena y al final cae contra la cucharita
    x = t-TU
    if x < 0: a = 0
    elif t < TC: a = tc*.62*math.exp(-x*1.5)*abs(math.sin(x*7.2))*(1 if x < 1.2 else max(0, 1-(x-1.2)*6))+.03*cl(x*4)
    else: y = t-TC; a = min(math.radians(90), .03+.5*y+16*y*y); 
    if t >= TC+.29: y = t-TC-.29; a = math.radians(90)-abs(.09*math.exp(-y*13)*math.sin(y*32))
    ULT.rotation_euler.y = a
    pen = [f for f in fichas if f[0] is not ULT][-1][0]       # la anteúltima queda apoyada sobre la última
    if t > TU:
        lim = float(np.interp(min(a, 1.4), TB, TT)); pen.rotation_euler.y = min(ang((t-fichas[-2][1])/DT), lim)
    # despertador: viene cayendo sobre la primera ficha
    y = cl(t/T0); caida = math.radians(20)+math.radians(46)*y**2; 
    if t > T0: caida = math.radians(66)+math.radians(10)*(1-math.exp(-(t-T0)*5))
    base_ = p0-u0*(5.9); DE.rotation_mode = 'ZYX'; DE.rotation_euler = (0, caida, a0[0]); s = 4.6
    DE.location = (base_[0]+u0[0]*s*math.sin(caida)*.82, base_[1]+u0[1]*s*math.sin(caida)*.82, max(3.95*abs(math.cos(caida))+2.0*math.sin(caida), 3.4)+(.16*abs(math.sin(t*70)) if t < T0+.5 else 0))
    # café
    v = cl((t-TV)/1.7); zl = .36+.75+3.95*sale(v)*1.0; R = rin(zl-.36)+.12; liq.scale = (R, R, 1); liq.location.z = zl; liq.hide_render = v <= 0.01
    k = t-TV; ag = max(0, .05*math.exp(-max(0, k-1.7)*3)) if k > 0 else 0
    pon(lambda X, Y: ag*np.cos(14*np.hypot(X, Y)-16*t)*np.exp(-2*np.hypot(X, Y)))
    top = 40.; pie = zl if k > .16 else top-40*cl(k/.16)+zl*cl(k/.16); arr = top if k < 1.65 else top-90*(k-1.65)-250*(k-1.65)**2
    ch.hide_render = not (0 < k and arr > pie+.1)
    co = chb.copy(); zz = pie+(max(arr, pie)-pie)*co[:, 2]; rad = .26+.10*np.clip((zz-zl)/20, 0, 1)+.30*np.exp(-(zz-zl)*2.2)+.02*np.sin(zz*1.7+t*40); rad = rad*(np.sqrt(np.clip(1-co[:, 2], 0, 1)) if arr < top else 1); co[:, 0] = CX+co[:, 0]*rad+.03*np.sin(zz*.6+t*22); co[:, 1] = CY+co[:, 1]*rad; co[:, 2] = zz
    ch.data.vertices.foreach_set('co', co.ravel().astype('f')); ch.data.update()
    vap(t)
    for o in S.objects:
        if o.name.startswith('vapor'): o.hide_render = k < .9
    # ---- cámara
    f = fs[min(int(t*FPS), len(fs)-1)]
    A1 = (np.array([p0[0]+1.5, p0[1]+3, 3.6]), 24, 62, 30.)          # objetivo, distancia, azimut(desde), elev
    ob = camino(t, [(0, (p0[0]-1.6, p0[1]-.6, 3.7)), (T0, (p0[0]-.4, p0[1]+1.5, 3.2)), (1.35, (f[0], f[1]+1, 1.8))])
    if t > 1.35: ob = (f[0], f[1]+1, 1.8)
    ta, tb = t1-.25, t1+1.0; k1 = ease((t-ta)/(tb-ta)); ob = mez(ob, (4.5, 27, 0), k1)
    di = camino(t, [(0, 33), (T0, 30), (1.5, 23), (ta, 23), (tb, 150), (TU-1.0, 146), (TU+.15, 27), (TC, 22), (TC+.35, 24), (TC+1.3, 31), (TC+3.4, 36), (99, 36)])
    el = camino(t, [(0, 24), (T0, 23), (1.5, 25), (ta, 28), (tb, 89.2), (TU-1.0, 89.2), (TU+.15, 14), (TC, 11), (TC+.5, 20), (TC+2.2, 24), (99, 24)])
    az = camino(t, [(0, -60), (T0, -58), (1.5, -42), (ta, -75), (tb, -90), (TU-1.0, -90), (TU+.15, 20), (TC, 8), (TC+.35, 4), (TC+1.3, -52), (TC+3.4, -72), (99, -72)])
    k2 = ease((t-(TU-1.0))/1.15); ob = mez(ob, (fin2[0]+.6, fin2[1]+.5, 3.0), k2); k3 = ease((t-TC-.1)/1.1); ob = mez(ob, (CX-.2, CY-1.6, 4.0), k3)
    a, e = math.radians(az), math.radians(el); ob = Vector(ob); C.location = ob+Vector((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e)))*di; mirar(C, ob); C.data.dof.focus_distance = di-.5
    VEN.location = Vector((ob.x, ob.y, 2))+Vector(so['dir'])*190 if k1 < .001 or k2 > .999 else VEN.location
if __name__ == '__main__': correr(cuadro, 'domino', FIN)
