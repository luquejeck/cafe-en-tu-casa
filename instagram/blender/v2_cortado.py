"""Reel 2: Cortado al medio."""
from kit3d import *
from scipy.interpolate import PchipInterpolator as PC
FIN = 276; S = escena(6, 67, FIN, mundo='#dfe7ee', fuerza=.5, exp=.1)
# pared oliva con sol de ventana y mesada de piedra clara
PA = mat('pared', '#48522f', .9); n = ruido(PA, .06, 6, .6); r = rampa(PA, n.outputs['Fac'], [(.3, '#414a2b'), (.7, '#4d5834')]); une(PA, r.outputs[0], bsdf(PA).inputs['Base Color'])
q = caja('pared', (600, 2, 260), PA, (0, 46, 60)); q.visible_shadow = False
ME = mat('piedra', '#e9e4da', .35, capa=.3, capa_rug=.2); n = ruido(ME, .22, 10, .62, 2.2); r = rampa(ME, n.outputs['Fac'], [(.40, '#efeae1'), (.5, '#dcd4c7'), (.58, '#f1ece4')]); une(ME, r.outputs[0], bsdf(ME).inputs['Base Color'])
caja('mesa', (600, 130, 5), ME, (0, -14, -2.5), .5)
CE = m_ceramica('#faf7f1', .22)
SEG = 72
def medio(nombre, perfil, M, lado):
    """Medio sólido de revolución: perfil [(r_int, r_ext, z)]; lado=+1 atrás (y>0), -1 adelante."""
    N = len(perfil); v = []; f = []
    for ri, re, z in perfil:
        for i in range(SEG+1): a = lado*math.pi*i/SEG; v.append((re*math.cos(a), re*math.sin(a), z))
        for i in range(SEG+1): a = lado*math.pi*i/SEG; v.append((ri*math.cos(a), ri*math.sin(a), z))
    W = 2*(SEG+1); I = SEG+1
    for j in range(N-1):
        for i in range(SEG):
            f.append((j*W+i, j*W+i+1, (j+1)*W+i+1, (j+1)*W+i)); f.append((j*W+I+i+1, j*W+I+i, (j+1)*W+I+i, (j+1)*W+I+i+1))
    m = malla(nombre, v, f); m.polygons.foreach_set('use_smooth', [True]*len(f))
    v2 = []; f2 = []                                       # tapas del corte y discos
    for i in (0, SEG):
        b = len(v2)
        for j in range(N): v2 += [v[j*W+i], v[j*W+I+i]]
        f2 += [(b+2*j, b+2*j+1, b+2*j+3, b+2*j+2) for j in range(N-1)]
    for j in (0, N-1):
        b = len(v2); v2 += v[j*W:j*W+W]; f2 += [(b+i, b+i+1, b+I+i+1, b+I+i) for i in range(SEG)]
    o1 = obj(nombre, m, M); o2 = obj(nombre+'c', malla(nombre+'c', v2, f2), M, suave=False); return [o1, o2]
def m_capas(H0, H1, capas, semilla):
    """Color por altura con límites ondulados. capas=[(z0..1, color)]."""
    m = mat('capas', '#ffffff', .3, capa=.45, capa_rug=.12, sss=.05); tc = nodo(m, 'ShaderNodeTexCoord'); mp = nodo(m, 'ShaderNodeMapping'); mp.inputs['Location'].default_value = (semilla*7, 0, 0); une(m, tc.outputs['Object'], mp.inputs[0])
    n = nodo(m, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .62; n.inputs['Detail'].default_value = 7; n.inputs['Distortion'].default_value = 1.8; une(m, mp.outputs[0], n.inputs['Vector'])
    s = nodo(m, 'ShaderNodeSeparateXYZ'); une(m, tc.outputs['Object'], s.inputs[0])
    a = nodo(m, 'ShaderNodeMapRange'); a.inputs[1].default_value = H0; a.inputs[2].default_value = H1; une(m, s.outputs[2], a.inputs[0])
    k = nodo(m, 'ShaderNodeMath', operation='MULTIPLY_ADD'); une(m, n.outputs['Fac'], k.inputs[0]); k.inputs[1].default_value = .34; k.inputs[2].default_value = -.17
    q = nodo(m, 'ShaderNodeMath', operation='ADD'); une(m, a.outputs[0], q.inputs[0]); une(m, k.outputs[0], q.inputs[1])
    r = rampa(m, q.outputs[0], capas); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); return m
def m_espuma():
    m = mat('espuma', '#f6ead6', .75, sss=.35); v = nodo(m, 'ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 3.6; tc = nodo(m, 'ShaderNodeTexCoord'); une(m, tc.outputs['Object'], v.inputs['Vector'])
    r = rampa(m, v.outputs[0], [(0, '#cdb08a'), (.22, '#efe0c8'), (.5, '#fbf3e4')]); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); relieve(m, v.outputs[0], .55, .09); return m
FORMA = PC([0, .03, .10, .22, .42, .7, 1], [.50, .60, .72, .845, .94, .985, 1.0])
def bebida(x, R, H, asa, capas, lleno, esp, semilla, vidrio=False, tope=None):
    """Taza o vaso cortado. lleno=fracción de altura; esp=alto de la espuma (cm)."""
    e = .34 if not vidrio else .22
    if vidrio: rx = lambda t: R*(.72+.28*t**.8)
    else: rx = lambda t: R*float(FORMA(t))
    zs = np.concatenate([np.linspace(0, .2, 16), np.linspace(.22, 1, 34)]); base = .55 if not vidrio else .7
    pared = [(max(0, rx(z)-e) if z*H > base else 0, rx(z), z*H) for z in zs]
    j = next(i for i, z in enumerate(zs) if z*H > base); pared = pared[:j]+[(0, rx(base/H), base)]+[(rx(base/H)-e, rx(base/H), base+.001)]+pared[j:]
    pared += [(R-e*.82, R-e*.18, H+.09), (R-e*.6, R-e*.4, H+.13)]
    zl = lleno*H; Lq = [(0, rx(z/H)-e*1.02, z) for z in np.linspace(base+.01, zl, 26)]
    ZE = [(0, rx(min(1, z/H))-e*1.02 if z < H else (R-e)*math.sqrt(max(0.02, 1-((z-H)/(esp*.9+.01))**2)), z) for z in np.linspace(zl+.001, zl+esp, 14)]
    MV = CE if not vidrio else VI; ML = m_capas(base, zl, capas, semilla); MF = m_espuma(); part = {}
    for lado in (1, -1):
        E = bpy.data.objects.new('mit', None); S.collection.objects.link(E); E.location = (x, 0, 0)
        for o in medio('pared', pared, MV, lado)+medio('liq', Lq, ML, lado)+(medio('esp', ZE, MF, lado) if esp else []): o.parent = E
        if tope and lado: pass
        part[lado] = E
    if asa:
        q = tubo('asa', [(R*.92, .55, H*.80), (R*1.36, .55, H*.84), (R*1.55, .55, H*.58), (R*1.25, .55, H*.30), (R*.84, .55, H*.27)], .33, CE); q.parent = part[1]
    return part
VI = mat('vidrio', '#dfece6', .04, capa=1, capa_rug=.02, alfa=.26)
CAF, MED, LEC = '#241006', '#a2683a', '#f0dcc0'
X = [0, 21, 42]
A = bebida(X[0], 3.1, 5.6, True, [(0, '#1d0c04'), (.55, '#2f1508'), (.80, '#6b3a1b'), (.92, '#b8814d')], .86, .22, 1)
Bb = bebida(X[1], 4.5, 6.6, True, [(0, '#241006'), (.30, '#3a1c0c'), (.44, '#9a6236'), (.62, '#e2c49c'), (1, '#f1dfc4')], .60, 2.75, 2)
Cc = bebida(X[2], 3.5, 10.6, False, [(0, '#ecd6b6'), (.52, '#e6cba4'), (.66, '#c08f5e'), (.80, '#6d3d1f'), (.96, '#5a2f16')], .84, 1.05, 3, vidrio=True)
TA = [A, Bb, Cc]
# polvo de cacao sobre el capuchino y granos en la mesada
CC = mat('cacao', '#5a2f16', .95); rr = random.Random(5); mc = torno('cc', [(.05*math.sin(a), -.03*math.cos(a)) for a in np.linspace(0, math.pi, 5)], 6, CC); mc.hide_render = True
for i in range(420):
    a = rr.uniform(0, 6.283); q = 2.9*math.sqrt(rr.random()); o = bpy.data.objects.new('cc', mc.data); S.collection.objects.link(o); lado = 1 if math.sin(a) > 0 else -1
    zt = 6.6*.60+2.75-.02-.30*(q/4)**3; o.location = (q*math.cos(a), q*math.sin(a), zt); o.scale = (rr.uniform(.5, 1.5),)*3; o.parent = Bb[lado]
sembrar(granos(), 60, lambda q: (q.uniform(-12, 54), q.choice([q.uniform(8, 16), q.uniform(-14, -9)])), 11, z=.22)
so = sol(-140, 40, 5.4, '#ffe0b0', 1.4); VEN = ventana(so, (0, 0, 6), 150, 84, 96, 3, 3, 4)
luz((-20, -40, 34), (20, 0, 4), 14000, 34, '#eef3ff')
C = camara(62, 3.2)
T1, T2 = (2.9, 3.7), (5.7, 6.5)
def cuadro(t):
    # mitades de adelante: cada una se levanta cuando llega la cámara
    j = camino(t, [(8.3, 0), (9.4, 1), (10.6, 1), (11.45, 0)]); XX = [X[0]+10.2*j, X[1]-.4*j, X[2]-10.0*j]
    for i, (P, a) in enumerate(zip(TA, (.15, 3.2, 6.0))):
        P[1].location.x = XX[i]
        k = ease((t-a)/1.15); F = P[-1]; ini = .45 if i == 0 else 0.0
        if t > 11.0 and i == 0: k = 1-ease((t-10.95)/.5)
        F.location = (XX[i], -ini-5.5*k, 22*k*k); F.rotation_euler = (-.5*k, 0, 0); F.scale = (.0001,)*3 if k > .985 else (1,)*3
    x = camino(t, [(0, X[0]), (T1[0], X[0]+.4), (T1[1], X[1]), (T2[0], X[1]+.4), (T2[1], X[2]), (8.3, X[2]+.3), (9.4, 22.6), (10.6, 22.6), (11.45, X[0])])
    d = camino(t, [(0, 27), (1.6, 25), (T1[0], 23), (T1[1], 34), (T2[0], 30), (T2[1], 36), (8.3, 33), (9.4, 97), (10.6, 94), (11.45, 27)])
    z = camino(t, [(0, 3.2), (T1[0], 3.1), (T1[1], 3.9), (T2[0], 3.9), (T2[1], 5.6), (8.3, 5.6), (9.4, 5.6), (10.6, 5.6), (11.45, 3.2)])
    el = camino(t, [(0, 17), (T1[0], 10), (T1[1], 14), (T2[0], 11), (T2[1], 10), (8.3, 8), (9.4, 11), (10.6, 11), (11.45, 17)])
    az = math.radians(-90+camino(t, [(0, -9), (T1[0], 7), (T1[1], -8), (T2[0], 6), (T2[1], -8), (8.3, 4), (9.4, 0), (10.6, 0), (11.45, -9)])); e = math.radians(el)
    ob = Vector((x, 0, z)); C.location = ob+Vector((math.cos(az)*math.cos(e), math.sin(az)*math.cos(e), math.sin(e)))*d; mirar(C, ob); C.data.dof.focus_distance = d-.2
    VEN.location = Vector((x, 0, 6))+Vector(so['dir'])*150
if __name__ == '__main__': correr(cuadro, 'cortado', FIN)
