"""Reel 5: Adentro del botón. Mecanismo genérico (no es el interior exacto de ningún modelo)."""
from kit3d import *
from mathutils import Matrix
CORTES = (0, 2.9, 5.5, 7.9, 10.5); FIN = 252
S = escena(6, 67, FIN, mundo='#d8dccb', fuerza=.35, exp=.1); rr = random.Random(4)
AC = m_metal('#c6c8cc', .2); AC2 = m_metal('#8f9296', .3); NG = mat('ng', '#1c1c1e', .38, capa=.3); GR = m_grano()
T = [bpy.data.collections.new('t%d' % i) for i in range(4)]
for c in T: S.collection.children.link(c)
act = [0]
def a(o):
    for c in o.users_collection: c.objects.unlink(o)
    T[act[0]].objects.link(o); return o
class Grupo:                                           # todo lo que se crea adentro va a la toma n
    def __init__(s, n): s.n = n
    def __enter__(s): s.antes = set(bpy.data.objects); act[0] = s.n
    def __exit__(s, *_):
        for o in set(bpy.data.objects)-s.antes: a(o)
def muela(r0, r1, h, dientes, giro, prof, M, fuera=False, seg=360, an=130, arco=2*math.pi, esp=1.6):
    """Cono con dientes helicoidales. fuera=True: anillo (dientes hacia adentro) con pared."""
    v = []; f = []; cer = arco > 6.28; S_ = seg if cer else seg+1
    def r(t): return r0+(r1-r0)*t**.8
    for j in range(an+1):
        t = j/an
        for i in range(S_):
            th = arco*i/seg+(0 if cer else math.pi/2-arco/2+0); q = (dientes*(th/(2*math.pi))+giro*t) % 1; d = prof*(q if q < .82 else (1-q)/.18*.82)*(.5+.9*(1-t) if not fuera else .5+.9*(1-t))
            R = r(t)+(d if not fuera else -d); v.append((R*math.cos(th), R*math.sin(th), h*t))
    n = len(v)
    if fuera:
        for z, R in ((h, r1+esp), (0, r1+esp), (0, None)):
            for i in range(S_): th = arco*i/seg+(0 if cer else math.pi/2-arco/2); q = R or r0; v.append((q*math.cos(th), q*math.sin(th), z))
    filas = len(v)//S_
    for j in range(filas-1):
        for i in range(seg): k = (i+1) % S_; f.append((j*S_+i, j*S_+k, (j+1)*S_+k, (j+1)*S_+i))
    if not cer: f += [tuple(j*S_ for j in range(filas)), tuple(j*S_+seg for j in range(filas))[::-1]]
    if not fuera: f.append(tuple(range(an*S_, an*S_+S_)))
    m = malla('mu', v, f); o = obj('muela', m, M, suave=True)
    if not cer: o.data.polygons[len(f)-1].use_smooth = o.data.polygons[len(f)-2].use_smooth = False
    o.modifiers.new('e', 'EDGE_SPLIT').split_angle = math.radians(38); return o
# ============ TOMA 0: caída a la tolva
with Grupo(0):
    torno('tolva', curva_suave([(3.6, -1.6), (3.7, 0), (4.3, 1.2), (9, 6.5), (13, 12), (14, 22), (14.2, 46)], 8), 128, mat('tolva', '#3a3d33', .42, capa=.5, capa_rug=.15))
    M0 = muela(2.95, .95, 4.6, 14, .55, .42, AC); M0.location.z = -1.2; tu = torno('tuerca', [(0, 3.75), (.62, 3.75), (.7, 3.65), (.7, 3.2)], 6, AC2)
    A0 = muela(3.3, 3.75, 1.6, 26, .3, .28, AC2, True); A0.location.z = -1.4
    luz((-9, 6, 44), (0, 0, 0), 26000, 12, '#ffe0b0'); luz((10, -8, 40), (0, 0, 0), 9000, 16, '#dfe8ff')
    G = granos(3); GC = []
    for i in range(135):
        o = bpy.data.objects.new('g', rr.choice(G)); S.collection.objects.link(o); ang = rr.uniform(0, 6.283); o.scale = (1.25,)*3; o.rotation_mode = 'XYZ'
        GC.append((o, ang, rr.random()**.6*8.5, rr.uniform(-1.6, 2.5), [rr.uniform(-7, 7) for _ in range(3)], [rr.uniform(0, 6) for _ in range(3)], rr.uniform(.6, 1.6)))
def toma0(t, tt):
    M0.rotation_euler.z = -tt*8; tu.rotation_euler.z = -tt*8
    ZT = lambda r: float(np.interp(r, [3.7, 4.3, 9, 13, 14], [0, 1.2, 6.5, 12, 22]))
    for o, an, r, t0, w, p, sp in GC:
        x = tt-t0; z = 34-6*x-22*x*x; g = max(ZT(r), .8)+.5
        if z < g and x > 0:                             # tocó la tolva: se desliza hacia la muela
            xc = (-6+math.sqrt(36+88*(34-g)))/44; y = x-xc; rr_ = max(3.05, r-3.2*y-7*y*y); zz = ZT(rr_)+.45-(1.8*max(0, y-(math.sqrt(max(r-3.05, 0)/7)))*2.2 if rr_ <= 3.05 else 0); an2 = an-1.1*y*sp-(2.2*y if rr_ < 4 else 0)
            o.location = (rr_*math.cos(an2), rr_*math.sin(an2), zz); o.rotation_euler = [q+k*min(xc, xc)+k*.35*y for q, k in zip(p, w)]; o.hide_render = zz < -1.6
        else: o.location = (r*math.cos(an), r*math.sin(an), z); o.rotation_euler = [q+k*x for q, k in zip(p, w)]; o.hide_render = z > 36
    z = camino(tt, [(0, 27), (2.9, 11.5)]); th = .5+tt*.22; e = 3.3; C.data.lens = 34; C.location = (e*math.sin(th), -e*math.cos(th)-1.5, z); mirar(C, (0, 0, 0)); C.data.dof.focus_distance = z-1.5; C.data.dof.aperture_fstop = 4
    for o, *_ in GC: o.hide_render = o.hide_render or (o.location-C.location).length < 5.5 or o.location.z > C.location.z-3
# ============ TOMA 1: molienda de costado
FO = mat('fondo5', '#737e55', 1); 
with Grupo(1):
    p = caja('fondo', (300, 2, 300), FO, (0, 60, 0)); M1 = muela(3.7, 1.3, 7.2, 16, .5, .5, AC); A1 = muela(4.15, 6.3, 5.2, 30, .35, .34, AC2, True, arco=math.pi*1.0, esp=1.5); A1.location.z = -.1
    ej = torno('eje', [(0, -14), (.8, -14), (.8, 0), (0, 0)], 32, AC2); tu1 = torno('tu', [(0, 8.1), (.95, 8.1), (1.05, 8), (1.05, 7.1)], 6, AC2)
    luz((-26, -16, 22), (0, 0, 1), 26000, 14, '#ffd9a0'); luz((22, 26, 6), (0, 0, -3), 22000, 12, '#ffc987'); luz((20, -30, 10), (0, 0, 2), 6000, 26, '#e4ecff')
    G1 = granos(3); GL = []
    for i in range(46):
        o = bpy.data.objects.new('g', rr.choice(G1)); S.collection.objects.link(o); o.scale = (1.5,)*3; GL.append((o, math.pi/2+rr.uniform(-1.45, 1.45), rr.random(), rr.uniform(-.4, .4), [rr.uniform(0, 6) for _ in range(3)]))
    NP = 11000; PO = mat('polvo', '#5d3318', .9); R_ = np.random.default_rng(5); pt0 = R_.uniform(-1.4, 3, NP); pth = R_.uniform(0, 2*math.pi, NP); pr = R_.normal(3.95, .18, NP); pv = R_.uniform(-.7, 1.2, NP); ps = np.where(R_.random(NP) < .12, R_.uniform(.07, .11, NP), R_.uniform(.025, .06, NP)); pw = R_.uniform(-3, 3, (NP, 3))
    TE = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)])*.8; fac = [(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)]
    pol = obj('polvo', malla('polvo', np.zeros((NP*4, 3)), [(i*4+x, i*4+y, i*4+z) for i in range(NP) for x, y, z in fac]), PO, suave=False)
def toma1(t, tt):
    M1.rotation_euler.z = tu1.rotation_euler.z = -tt*7
    for o, th, f0, dr, ro in GL:
        q = (f0+tt*.42) % 1; r = 3.1+1.9*(1-q)+dr*(1-q)+.15; z = 9.6-5.6*q-(0 if q < .9 else (q-.9)*8); th2 = th-tt*.5*(q+.2); th2 = math.pi/2+((th2-math.pi/2+1.5) % 3.0)-1.5
        o.location = (r*math.cos(th2), r*math.sin(th2), z); o.rotation_euler = [x+tt*3*q+q*4 for x in ro]; s = 1.5*(1-ease((q-.78)/.22)*.9); o.scale = (s,)*3
    x = tt-pt0; vis = x > 0; X = np.where(vis, x, 0); z = -.1-5*X-24*X*X; r = pr+pv*X*2.2; th = pth-1.6*X
    c = np.c_[r*np.cos(th), r*np.sin(th), z]; ang = pw*tt*4; ca, sa = np.cos(ang[:, 0]), np.sin(ang[:, 0]); V = TE[None]*ps[:, None, None]; Y = V.copy(); Y[:, :, 0] = V[:, :, 0]*ca[:, None]-V[:, :, 1]*sa[:, None]; Y[:, :, 1] = V[:, :, 0]*sa[:, None]+V[:, :, 1]*ca[:, None]
    P = c[:, None, :]+Y*np.where(vis & (z > -16), 1, 0)[:, None, None]; pol.data.vertices.foreach_set('co', P.reshape(-1).astype('f')); pol.data.update()
    C.data.lens = 60; th = math.radians(-90+camino(tt, [(0, -26), (2.7, 14)])); ob = Vector((0, 0, camino(tt, [(0, 4.0), (2.6, -1.4)]))); d = camino(tt, [(0, 27), (2.6, 32)]); el = math.radians(camino(tt, [(0, 24), (2.6, 7)])); C.location = ob+Vector((math.cos(th)*math.cos(el), math.sin(th)*math.cos(el), math.sin(el)))*d; mirar(C, ob); C.data.dof.focus_distance = d-3; C.data.dof.aperture_fstop = 5.6
# ============ TOMA 2: el agua atraviesa el café (corte)
with Grupo(2):
    p = caja('fondo', (300, 2, 300), FO, (0, 60, 0))
    CM = mat('molido', '#4a2712', .9); tc = nodo(CM, 'ShaderNodeTexCoord'); no = nodo(CM, 'ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 4.5; no.inputs['Detail'].default_value = 9; no.inputs['Roughness'].default_value = .75; une(CM, tc.outputs['Object'], no.inputs[0])
    r1 = rampa(CM, no.outputs[0], [(.35, '#2b170b'), (.5, '#553219'), (.65, '#7d5330')]); r2 = rampa(CM, no.outputs[0], [(.35, '#0e0502'), (.55, '#2b1207'), (.7, '#4a2410')])
    sx = nodo(CM, 'ShaderNodeSeparateXYZ'); une(CM, tc.outputs['Object'], sx.inputs[0]); n2 = nodo(CM, 'ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = .8; n2.inputs['Detail'].default_value = 3; une(CM, tc.outputs['Object'], n2.inputs[0])
    ad = nodo(CM, 'ShaderNodeMath', operation='MULTIPLY_ADD'); une(CM, n2.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = 3.4; une(CM, sx.outputs[2], ad.inputs[2]); FR = nodo(CM, 'ShaderNodeMapRange'); une(CM, ad.outputs[0], FR.inputs[0]); mx = nodo(CM, 'ShaderNodeMix', data_type='RGBA'); une(CM, FR.outputs[0], mx.inputs['Factor']); une(CM, r1.outputs[0], mx.inputs[6]); une(CM, r2.outputs[0], mx.inputs[7]); une(CM, mx.outputs[2], bsdf(CM).inputs['Base Color'])
    rg = nodo(CM, 'ShaderNodeMapRange'); une(CM, FR.outputs[0], rg.inputs[0]); rg.inputs[3].default_value = .92; rg.inputs[4].default_value = .32; une(CM, rg.outputs[0], bsdf(CM).inputs['Roughness']); relieve(CM, no.outputs[0], .9, .22)
    def media(perfil, M, arco=math.pi, seg=80):         # corte: queda la mitad de atrás
        v = [(r*math.cos(arco*i/seg), r*math.sin(arco*i/seg), z) for r, z in perfil for i in range(seg+1)]; n = len(perfil); W = seg+1; f = [(j*W+i, j*W+i+1, ((j+1) % n)*W+i+1, ((j+1) % n)*W+i) for j in range(n) for i in range(seg)]
        o = obj('med', malla('med', v, f), M); b = []; 
        for i in (0, seg): b.append([v[j*W+i] for j in range(n)])
        o2 = obj('tapa', malla('tapa', b[0]+b[1], [tuple(range(n)), tuple(range(n, 2*n))[::-1]]), M, suave=False); return o
    media([(6.05, -3), (6.7, -3), (6.7, 4.6), (7.5, 4.6), (7.5, 5.1), (6.05, 5.1)], AC); media([(0, -3.35), (6.7, -3.35), (6.7, -3), (0, -3)], AC2)
    N = 60; v = []; f = []; Zs = np.linspace(-2.98, 1.6, 34); 
    for z in Zs:
        for i in range(N+1): v.append((-6.03+12.06*i/N, -.02, z))
    f = [(j*(N+1)+i, j*(N+1)+i+1, (j+1)*(N+1)+i+1, (j+1)*(N+1)+i) for j in range(len(Zs)-1) for i in range(N)]; obj('corte', malla('corte', v, f), CM)
    media([(0, 1.58), (6.03, 1.58), (6.03, 1.62), (0, 1.62)], CM)
    AG = mat('agua', '#e9f3f2', .03, trans=.95, ior=1.2); ag2, pag = superficie(1, AG, 4, 8); ag2.hide_render = True; AGU = media([(0, 1.64), (6.0, 1.64), (6.0, 3.1), (0, 3.1)], AG)
    media([(0, 5.6), (5.9, 5.6), (5.9, 6.5), (0, 6.5)], AC2)
    CF = mat('esp', '#4d230c', .06, capa=.8); CRM = mat('espc', '#a8642c', .12, capa=.7)
    LL = [(rr.uniform(-5, 5), rr.uniform(.3, 3.2), rr.uniform(0, 1), rr.uniform(.8, 1.3)) for _ in range(42)]; LO = [tubo('ll', [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .055, AG, 3) for _ in LL]
    GT = [(-5+10*i/10+rr.uniform(-.25, .25), rr.uniform(.1, 1.2), rr.uniform(0, 1), rr.uniform(.8, 1.3)) for i in range(11)]; esf = [(math.sin(b)*(1 if b < 1.6 else (1-.0*(b-1.6))), -math.cos(b)*(1 if b < 1.6 else 1.7)) for b in np.linspace(0, math.pi, 22)]
    GO = [torno('gt', esf, 32, CF if i % 3 else CRM) for i in range(len(GT)*2)]
    luz((-22, -22, 20), (0, 0, 0), 24000, 16, '#ffe0b4'); luz((24, -12, -8), (0, 0, -4), 9000, 18, '#ffd0a0'); luz((10, 30, 14), (0, 0, -2), 12000, 16, '#ffffff')
def toma2(t, tt):
    fz = camino(tt, [(0, 3.4), (.15, 3.3), (1.65, -2.6)]); FR.inputs[1].default_value = fz+1.2+.9; FR.inputs[2].default_value = fz+1.2+1.5
    for (x, y, p0, k), o in zip(LL, LO):
        q = (p0+tt*2.4*k) % 1; o.location = (x, y, 5.6-2.9*q-.5); o.scale = (1, 1, .55)
    for i, o in enumerate(GO):
        x, y, p0, k = GT[i % len(GT)]; b = i >= len(GT); ini = 1.15+.35*p0; per = .62*k; q = (tt-ini-(per/2 if b else 0)); o.hide_render = q < 0; q = max(q, 0) % per; cre = min(1, q/(per*.55)); c = max(0, q-per*.55); s = .16+.30*cre; o.scale = (s, s, s*(1+.5*min(1, c*7))); o.location = (x, y, -3.35-s*.7-44*c*c)
    C.data.lens = 62; th = math.radians(-90+camino(tt, [(0, 14), (2.4, -10)])); ob = Vector((0, 0, camino(tt, [(0, 1.4), (2.4, -1.4)]))); d = camino(tt, [(0, 40), (2.4, 45)]); el = math.radians(9); C.location = ob+Vector((math.cos(th)*math.cos(el), math.sin(th)*math.cos(el), math.sin(el)))*d; mirar(C, ob); C.data.dof.focus_distance = d; C.data.dof.aperture_fstop = 6
# ============ TOMA 3: el espresso cae en el vaso
with Grupo(3):
    p = caja('fondo', (300, 2, 300), FO, (0, 60, 0)); caja('mesa', (300, 90, 3), m_madera('#d2ab7c', '#b0824f'), (0, 10, -1.5), .3)
    RV, HV = 3.0, 6.6; VI = m_vidrio_claro('#f6faf4'); torno('vaso', curva_suave([(0, 0), (2.2, 0), (2.45, .15), (2.55, .8), (2.8, 3.6), (3.0, 6.5), (2.95, 6.62), (2.86, 6.5), (2.66, 3.6), (2.4, .95), (0, .85)], 6), 96, VI)
    CFE = mat('cafe5', '#2a1006', .08, capa=.6); LQ = torno('lq', [(1, i/30) for i in range(31)]+[(.5, 1), (0, 1)], 72, CFE); lqb = np.array([v.co[:] for v in LQ.data.vertices])
    CRC = m_crema(.95); LC = torno('lc', [(1, i/6) for i in range(7)]+[(.75, 1), (.5, 1), (.25, 1), (0, 1)], 72, CRC); lcb = np.array([v.co[:] for v in LC.data.vertices])
    CHO = [torno('ch', [(1, i/50) for i in range(51)], 20, mat('chh', '#6b3413', .1, capa=.8)) for _ in (0, 1)]; chb = np.array([v.co[:] for v in CHO[0].data.vertices])
    for s in (-1, 1): torno('pico', [(.2, 13.2), (.42, 13.2), (.5, 13.4), (.62, 16), (.62, 20)], 32, AC).location = (s*.85, 0, 0)
    caja('cab', (7, 5, 6), NG, (0, .4, 19.4), .8, 5); sembrar(granos(), 22, lambda q: (q.uniform(-13, 13), q.choice([q.uniform(4, 12), q.uniform(-9, -5)])), 8, z=.22)
    luz((-24, -8, 22), (0, 0, 4), 22000, 12, '#ffdca6'); luz((16, 34, 16), (0, 0, 3), 26000, 16, '#ffd8a4'); luz((22, -26, 10), (0, 0, 4), 5000, 24, '#e4ecff'); vap = vapor((0, 0, 6), 6, 10, 2, .22)
def toma3(t, tt):
    q = cl((tt+.35)/2.9); zl = .95+3.1*q; zc = .28+.75*ease(q*1.2); rin_ = lambda z: np.interp(z, [.85, .95, 3.6, 6.5], [2.38, 2.4, 2.66, 2.86])-.015
    c = lqb.copy(); z = .87+(zl-.87)*c[:, 2]; R = rin_(z); c[:, 0] *= R; c[:, 1] *= R; c[:, 2] = z; LQ.data.vertices.foreach_set('co', c.ravel().astype('f')); LQ.data.update()
    c = lcb.copy(); z = zl+zc*c[:, 2]; R = rin_(z); c[:, 0] *= R; c[:, 1] *= R; rr2 = np.hypot(np.abs(c[:, 0])-.85, c[:, 1]); c[:, 2] = z+(c[:, 2] > .99)*(.06*np.cos(9*rr2-20*t)*np.exp(-rr2*1.6)); LC.data.vertices.foreach_set('co', c.ravel().astype('f')); LC.data.update()
    for s, o in zip((-1, 1), CHO):
        c = chb.copy(); z = zl+zc+(13.25-zl-zc)*c[:, 2]; R = .13+.17*c[:, 2]**3+.16*np.exp(-(z-zl-zc)*3)+.018*np.sin(z*3+t*34+s); c[:, 0] = c[:, 0]*R+s*.85*(1-.12*(1-c[:, 2]))+.03*np.sin(z*.9+t*15+s); c[:, 1] = c[:, 1]*R+.02*np.sin(z*1.1+t*13); c[:, 2] = z; o.data.vertices.foreach_set('co', c.ravel().astype('f')); o.data.update()
    vap(t); C.data.lens = 60; th = math.radians(-90+camino(tt, [(0, -20), (2.6, 8)])); ob = Vector((0, 0, camino(tt, [(0, 5.6), (2.6, 5.0)]))); d = camino(tt, [(0, 24), (2.6, 30)]); el = math.radians(camino(tt, [(0, 10), (2.6, 16)])); C.location = ob+Vector((math.cos(th)*math.cos(el), math.sin(th)*math.cos(el), math.sin(el)))*d; mirar(C, ob); C.data.dof.focus_distance = d; C.data.dof.aperture_fstop = 3.2
C = camara(50, 4); TO = [toma0, toma1, toma2, toma3]
def cuadro(t):
    i = max(k for k in range(4) if t >= CORTES[k]-1e-6)
    for k, c in enumerate(T): c.hide_render = k != i
    TO[i](t, t-CORTES[i])
if __name__ == '__main__': correr(cuadro, 'boton', FIN)
