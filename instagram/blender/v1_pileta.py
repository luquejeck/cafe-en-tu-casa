"""Reel 1: La pileta más chica. python v1_pileta.py salida [ver seg...|parte k n]"""
from kit3d import *
FIN = 252
S = escena(6, 67, FIN, mundo='#cfe0f0', fuerza=.55, exp=.15); random.seed(2)
# patio: mesa de lajas claras y fondo verde
P = mat('piedra', '#d9d1c2', .7); n = ruido(P, .5, 9, .65); r = rampa(P, n.outputs['Fac'], [(.3, '#cfc5b3'), (.7, '#e6dfd2')]); une(P, r.outputs[0], bsdf(P).inputs['Base Color']); relieve(P, n.outputs['Fac'], .25, .06)
caja('mesa', (70, 60, 3), P, (0, 6, -1.86), .8, 4)
piso = mat('piso', '#b9ab93', .9); caja('piso', (900, 900, 1), piso, (0, 0, -72))
VE = mat('verde', '#40542a', .85); nv = ruido(VE, .09, 8, .75); rv = rampa(VE, nv.outputs['Fac'], [(.35, '#1e2b12'), (.55, '#4d6530'), (.7, '#8ba657')]); une(VE, rv.outputs[0], bsdf(VE).inputs['Base Color'])
o = caja('cerco', (900, 4, 170), VE, (0, 190, 5)); o.visible_shadow = False
R, H = 5, 5.4; Z = 4.55
CE = m_ceramica('#f6f3ec', .25); taza_e, rin = taza(R, H, CE); taza_e.rotation_euler.z = math.radians(-35)
CR = m_crema(tono=.75); liq, poner = superficie(rin(Z)+.1, CR, loc=(0, 0, Z)); bsdf(CR).inputs['Roughness'].default_value = .16; bsdf(CR).inputs['Coat Weight'].default_value = .8
OL, BL, CO = mat('oliva', OLIVA, .55), mat('bl', '#f7f4ee', .6), m_metal('#d5d7da', .15)
# flotador rayado
def flotador(R1, r1, m1, m2):
    e = bpy.data.objects.new('flo', None); S.collection.objects.link(e); N = 72; K = 24; v = []; fa = []; idx = []
    for i in range(N):
        a = 2*math.pi*i/N
        for k in range(K): b = 2*math.pi*k/K; q = R1+r1*math.cos(b); v.append((q*math.cos(a), q*math.sin(a), r1*math.sin(b)))
    for i in range(N):
        for k in range(K): fa.append((i*K+k, ((i+1) % N)*K+k, ((i+1) % N)*K+(k+1) % K, i*K+(k+1) % K)); idx.append((i*8//N) % 2)
    o = obj('f', malla('f', v, fa), m1); o.data.materials.append(m2); o.data.polygons.foreach_set('material_index', idx); o.parent = e; return e
FM = mat('inflable', OLIVA, .3, capa=.7); FM2 = mat('inflable2', '#fbf8f2', .3, capa=.7)
F = flotador(.86, .33, FM, FM2)
# pelotita
pel = torno('pel', [(.42*math.sin(a), .42*-math.cos(a)) for a in np.linspace(0, math.pi, 24)], 48, FM2)
# escalerita cromada en el borde
Ea = bpy.data.objects.new('esc', None); S.collection.objects.link(Ea)
for s in (-.42, .42):
    q = tubo('b', [(R-.62, s, 3.3), (R-.62, s, 5.6), (R-.45, s, 6.55), (R-.05, s, 6.75), (R+.28, s, 6.3), (R+.3, s, 5.4)], .075, CO); q.parent = Ea
for z in (4.0, 4.75, 5.5): q = tubo('p', [(R-.62, -.42, z), (R-.62, 0, z), (R-.62, .42, z)], .07, CO); q.parent = Ea
Ea.rotation_euler.z = math.radians(118)
# sombrilla sobre el plato
def sombrilla(loc, rad=2.6, alto=7.6, inc=(.10, -.16)):
    e = bpy.data.objects.new('som', None); S.collection.objects.link(e); e.location = loc; e.rotation_euler = (inc[0], inc[1], .2)
    t = tubo('mastil', [(0, 0, 0), (0, 0, alto/2), (0, 0, alto)], .09, m_madera()); t.parent = e
    G = 8; v = []; f = []; mi = []; A = 10
    for g in range(G):
        b0 = len(v)
        for i in range(A+1):
            for k in range(7):
                a = 2*math.pi*(g+k/6)/G; q = rad*i/A; c = math.sin(math.pi*k/6)
                rr = q*(1-.06*c*(i/A)); v.append((rr*math.cos(a), rr*math.sin(a), alto-.05-1.15*(q/rad)**1.7+.14*c*(i/A)))
        for i in range(A):
            for k in range(6): f.append((b0+i*7+k, b0+(i+1)*7+k, b0+(i+1)*7+k+1, b0+i*7+k+1)); mi.append(g % 2)
    o = obj('tela', malla('tela', v, f), OL); o.data.materials.append(BL); o.data.polygons.foreach_set('material_index', mi); o.parent = e
    m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .05
    b = torno('bola', [(.14*math.sin(a), alto+.05-.14*math.cos(a)) for a in np.linspace(0, math.pi, 12)], 20, m_madera()); b.parent = e; return e
sombrilla((-6.6, 3.3, .4)); 
# reposera
def reposera(loc, rz):
    e = bpy.data.objects.new('rep', None); S.collection.objects.link(e); e.location = loc; e.rotation_euler.z = rz; W = m_madera('#c89d6c', '#a77b4c')
    for s in (-.62, .62):
        for pts in ([(-1.5, s, .1), (0, s, .75), (1.5, s, 1.35)][::1], [(-1.5, s, .75), (-.2, s, .7), (.7, s, .1)], [(.55, s, .72), (1.0, s, 1.4), (1.5, s, 2.15)]):
            q = tubo('l', pts, .06, W); q.parent = e
    v = []; f = []; mi = []; P2 = [(-1.5, .78), (-.8, .68), (0, .62), (.55, .74), (1.0, 1.42), (1.5, 2.18)]; P2 = curva_suave(P2, 6); K = 10
    for x, z in P2:
        for k in range(K+1): v.append((x, -.6+1.2*k/K, z-.05*math.sin(math.pi*k/K)))
    for i in range(len(P2)-1):
        for k in range(K): f.append((i*(K+1)+k, (i+1)*(K+1)+k, (i+1)*(K+1)+k+1, i*(K+1)+k+1)); mi.append((k//2) % 2)
    o = obj('lona', malla('lona', v, f), BL); o.data.materials.append(OL); o.data.polygons.foreach_set('material_index', mi); o.parent = e; o.modifiers.new('s', 'SOLIDIFY').thickness = .05; return e
rep = reposera((-6.3, -3.6, .28), math.radians(-150))
# toalla y ojotas sobre el plato, cucharita y granos en la mesa
TO = caja('toalla', (2.6, 1.3, .07), OL, (5.6, -5.1, .32), .03); TO.rotation_euler = (.06, -.1, math.radians(-45))
CU = m_metal('#cfd1d4', .18)
def cuchara(loc, rz):
    e = bpy.data.objects.new('cu', None); S.collection.objects.link(e); e.location = loc; e.rotation_euler.z = rz
    q = tubo('mango', [(1.4, 0, .22), (4, 0, .55), (8, 0, .35), (11, 0, .3)], .2, CU); q.parent = e
    v = []; f = []; 
    for i in range(13):
        for k in range(28): a = 2*math.pi*k/28; s = i/12; v.append((1.75*s*math.cos(a), 1.1*s*math.sin(a), -.42*(1-s*s)+.42))
    for i in range(12):
        for k in range(28): f.append((i*28+k, i*28+(k+1) % 28, (i+1)*28+(k+1) % 28, (i+1)*28+k))
    o = obj('pala', malla('pala', v, f), CU); o.parent = e; o.modifiers.new('s', 'SOLIDIFY').thickness = .09
cuchara((13, -7, -.36), math.radians(70))
sembrar(granos(), 16, lambda q: (q.uniform(-15, 16), q.uniform(-17, -11)), 7, z=-.1)
# hielo
IC = mat('hielo', '#f7fcff', .12, trans=.72, ior=1.2, capa=.5, sss=.2); hi = caja('hielo', (2.5, 2.5, 2.5), IC, (0, 0, 40), .32, 5)
nh = ruido(IC, .9, 4, .5); relieve(IC, nh.outputs['Fac'], .12, .1); hi.visible_shadow = False
hielos = [caja('hielo', (1.5, 1.5, 1.5), IC, (9.4+i*1.9, 9.5-i*1.4, .4), .2, 4) for i in range(0)]
# gotas de la ola
GO = mat('gota', '#9a5a2a', .08, capa=.6); gotas = []
for i in range(150):
    q = random.choice([.035, .05, .07, .1, .14]); o = torno('go', [(q*math.sin(a), -q*math.cos(a)) for a in np.linspace(0, math.pi, 9)], 12, GO); a = random.uniform(0, 6.283); v = random.uniform(2.5, 9); gotas.append((o, a, v, random.uniform(11, 25)))
# ventilador al fondo
V = bpy.data.objects.new('ven', None); S.collection.objects.link(V); V.location = (-11.5, 27, 16); V.rotation_euler = (0, 0, math.radians(18)); NG = mat('ng', '#1b1b1d', .4)
tubo('pie', [(-11.5, 27.5, -.3), (-11.5, 28.6, 6), (-11.5, 28.2, 15)], .55, NG); torno('base', [(0, 1), (3.6, .8), (4.4, .2), (4.4, -.3), (0, -.3)], 48, NG).location = (-11.5, 28, 0)
for rr, y in ((8.5, 0), (8.5, 2.2), (5.7, -.5), (2.9, -.8)):
    q = tubo('aro', [(rr*math.cos(a), y, rr*math.sin(a)) for a in np.linspace(0, 6.283, 12, endpoint=False)], .11 if rr < 8 else .18, CO, cerrado=True); q.parent = V
for a in np.linspace(0, 6.283, 28, endpoint=False):
    q = tubo('ra', [(1.2*math.cos(a), -.9, 1.2*math.sin(a)), (5*math.cos(a), -.6, 5*math.sin(a)), (8.5*math.cos(a), 0, 8.5*math.sin(a))], .06, CO, 2); q.parent = V
q = torno('cen', [(0, .5), (1.3, .35), (1.4, 0), (0, 0)], 32, OL); q.rotation_euler.x = math.pi/2; q.location.y = -.8; q.parent = V
AS = bpy.data.objects.new('asp', None); S.collection.objects.link(AS); AS.parent = V; AS.location.y = .8
for k in range(4):
    v = []; f = []
    for i in range(12):
        s = i/11
        for j in range(8): u = j/7-.5; a = u*1.05*(.6+.4*s)+k*math.pi/2; rr = 1+6.6*s; v.append((rr*math.cos(a), u*1.7, rr*math.sin(a)))
    for i in range(11):
        for j in range(7): f.append((i*8+j, i*8+j+1, (i+1)*8+j+1, (i+1)*8+j))
    o = obj('pala', malla('p', v, f), OL); o.parent = AS
vap = vapor((0, 0, 4.9), 7, 10, 2, .4)
so = sol(-152, 47, 5.2, '#ffe2b8', 1.0)
luz((25, -20, 40), (0, 0, 0), 9000, 30, '#e8f0ff')
C = camara(50, 5.6)
TI = 4.55                                                   # impacto del hielo
def cuadro(t):
    k = t-TI
    def h(x, y):
        z = .035*np.sin(1.5*x+2.1*t)+.03*np.sin(1.9*y-1.7*t+1)+.018*np.sin(2.6*(x+y)+2.6*t)
        if k > 0:
            d = np.hypot(x-.4, y+.6); on = np.exp(-k*.85); fr = 5.2*k
            z = z+on*1.05*np.cos(2.1*(d-fr))*np.exp(-((d-fr)/2.4)**2)*np.clip(k*6, 0, 1)
            z = z+on*.34*np.sin(1.05*x+5.2*k)*np.clip(k*2, 0, 1)+on*.2*np.sin(1.3*y+6.3*k)*np.clip(k*2, 0, 1)
            z = z-1.5*np.exp(-(d/1.3)**2)*np.exp(-k*5)*np.clip(k*10, 0, 1)
        r = np.hypot(x, y); return z+.10*np.clip((r-3.9)/.5, 0, 1)**2
    poner(h); at = lambda x, y: float(h(np.array([x]), np.array([y]))[0])
    def flota(o, x, y, base, giro):
        e = .35; o.location = (x, y, Z+base+at(x, y)); sx = (at(x+e, y)-at(x-e, y))/(2*e); sy = (at(x, y+e)-at(x, y-e))/(2*e); o.rotation_euler = (math.atan(sy)*.8, -math.atan(sx)*.8, giro)
    emp = 1-math.exp(-max(0, k)*1.6); vol = max(0, 1-t/10.5)
    flota(F, -1.25-.9*emp+.12*math.sin(t*.7), .55+.7*emp+.1*math.cos(t*.6), .12, .25*t+1.5*emp)
    flota(pel, 1.9+.7*emp, 1.75+.35*emp, .2, 1.2*emp); 
    if k < 0: hi.location = (.4, -.6, Z+1+ .5*98*min(1, 1)*(min(0, k)**2)*1.1); hi.rotation_euler = (.5+k*2.2, .4-k*1.7, k*1.5)
    else:
        b = Z+.25-1.9*math.exp(-k*3.2)*math.cos(k*7.5)+at(.4, -.6)*.6; hi.location = (.4+.35*emp, -.6-.55*emp, b); hi.rotation_euler = (.5*math.exp(-k*1.5)+.12+.1*math.sin(3*k)*math.exp(-k*.5), .4*math.exp(-k*1.5)+.1*math.cos(2.6*k)*math.exp(-k*.5), .5*emp)
    q = 1-ease((t-7.6)/2.6); hi.scale = (max(q, .02),)*3; hi.hide_render = t < TI-.95 or q < .03
    for o, a, v, vz in gotas:
        kk = k-.03; z = Z+.2+vz*kk-49*kk*kk; o.hide_render = not (0 < kk and z > Z-.2 or 0 < kk < .06); o.location = (.4+math.cos(a)*(.9+v*kk), -.6+math.sin(a)*(.9+v*kk), z)
    if k > 0: s = math.exp(-k*3.5)*math.sin(k*26); rep.rotation_euler.x = .10*s; rep.location.z = .28+.35*max(0, math.sin(min(k*7, math.pi)))
    AS.rotation_euler.y = t*9.5; V.rotation_euler.z = math.radians(18+16*math.sin(t*.7))
    # cámara: cenital, a ras, impacto, se aleja, vuelve a cenital (empalma)
    an = camino(t, [(0, -90-10), (2.0, -90+6), (3.9, -90+22), (6.2, -90+30), (8.4, -90+4), (9.2, -90+2), (10.5, -90-10)])
    el = camino(t, [(0, 74), (1.9, 70), (3.9, 24), (6.0, 27), (8.3, 19), (9.2, 20), (10.5, 74)])
    di = camino(t, [(0, 34), (1.9, 30), (3.9, 19), (6.0, 21), (8.3, 62), (9.2, 63), (10.5, 34)])
    ob = camino(t, [(0, (-1.7, .6, 4.2)), (1.9, (-1.4, .5, 4.2)), (3.9, (-.7, 0, 5.3)), (6.0, (-.5, 0, 5.2)), (8.3, (-1.6, 2, 9.0)), (9.2, (-1.6, 2, 9.0)), (10.5, (-1.7, .6, 4.2))])
    a, e = math.radians(an), math.radians(el); C.location = Vector(ob)+Vector((math.cos(a)*math.cos(e), math.sin(a)*math.cos(e), math.sin(e)))*di
    if 0 < k < .6: C.location += Vector((math.sin(k*60), math.cos(k*47), math.sin(k*53)))*.10*math.exp(-k*6)
    mirar(C, ob); C.data.dof.focus_distance = di-1.5; vap(t)
if __name__ == '__main__': correr(cuadro, 'pileta', FIN)
