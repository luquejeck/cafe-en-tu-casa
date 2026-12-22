"""La Magnifica S (ECAM11.112.B) en 3D, 1 unidad = 1 cm; el frente mira a -y, el centro es x=0 y apoya en z=0.
Las medidas salen de resolver juntas las dos fotos del catálogo (ajuste de cámara) y los símbolos son los del manual oficial
(carpeta magnifica/).  from magnifica import maquina → devuelve un vacío del que cuelga todo."""
from kit3d import *
from PIL import Image
AQUI = os.path.dirname(os.path.abspath(__file__)); TEX = AQUI+'/magnifica/'
def imagen(n):
    im = bpy.data.images.load(TEX+n); im.colorspace_settings.name = 'Non-Color'; im.pack(); return im
def m_negro(n='negro', c='#0a0a0b', r=.12): return mat(n, c, r, capa=1, capa_rug=.03)
def m_cromo(c='#e4e5e8', rug=.1, k=.55):
    """cromado: refleja la escena más un estudio de franjas claras y oscuras (si no, en un estudio oscuro se ve negro)"""
    m = m_metal(c, rug); m.name = 'cromo'; t = nodo(m, 'ShaderNodeTexCoord'); se = nodo(m, 'ShaderNodeSeparateXYZ'); une(m, t.outputs['Reflection'], se.inputs[0]); a = opera(m, 'MULTIPLY_ADD', se.outputs[0], .5, .5)
    p = rampa(m, a, [(0, '#8d9095'), (.10, '#f4f5f6'), (.30, '#d4d6d9'), (.40, '#3a3b3e'), (.47, '#6d6f73'), (.58, '#fbfbfb'), (.74, '#e2e3e5'), (.84, '#4a4b4e'), (1, '#b9bbbf')])
    e = nodo(m, 'ShaderNodeEmission'); une(m, p.outputs[0], e.inputs[0]); mx = nodo(m, 'ShaderNodeMixShader'); mx.inputs[0].default_value = k; une(m, bsdf(m).outputs[0], mx.inputs[1]); une(m, e.outputs[0], mx.inputs[2]); une(m, mx.outputs[0], m.node_tree.nodes['Material Output'].inputs[0]); return m
def opera(m, op, a, b, c=None):
    q = nodo(m, 'ShaderNodeMath', operation=op)
    for k, v in enumerate((a, b, c)):
        if v is None: continue
        if hasattr(v, 'links'): une(m, v, q.inputs[k])
        else: q.inputs[k].default_value = v
    return q.outputs[0]
def dibujo(m, im, cx, cz, w, h, color='#e6e7e9', canal=None, brillo=.10, metal=0, relieve_=0):
    """proyecta la imagen de frente (ejes x, z del objeto): centro cx, cz y tamaño w × h en cm"""
    tc = nodo(m, 'ShaderNodeTexCoord'); s = nodo(m, 'ShaderNodeSeparateXYZ'); une(m, tc.outputs['Object'], s.inputs[0]); c = nodo(m, 'ShaderNodeCombineXYZ')
    une(m, opera(m, 'MULTIPLY_ADD', s.outputs[0], 1/w, .5-cx/w), c.inputs[0]); une(m, opera(m, 'MULTIPLY_ADD', s.outputs[2], 1/h, .5-cz/h), c.inputs[1])
    t = nodo(m, 'ShaderNodeTexImage'); t.image = im; t.extension = 'CLIP'; t.interpolation = 'Cubic'; une(m, c.outputs[0], t.inputs[0]); sal = t.outputs[0]
    if canal is not None: q = nodo(m, 'ShaderNodeSeparateColor'); une(m, sal, q.inputs[0]); sal = q.outputs[0]; pant = q.outputs[1]
    B = bsdf(m); x = nodo(m, 'ShaderNodeMix', data_type='RGBA'); x.inputs[6].default_value = B.inputs['Base Color'].default_value; x.inputs[7].default_value = srgb(color); une(m, sal, x.inputs[0]); fin = x.outputs[2]
    if canal is not None: y = nodo(m, 'ShaderNodeMix', data_type='RGBA'); une(m, opera(m, 'MULTIPLY', pant, .10), y.inputs[0]); une(m, fin, y.inputs[6]); y.inputs[7].default_value = srgb('#c9cbd0'); fin = y.outputs[2]
    une(m, fin, B.inputs['Base Color'])
    if canal is not None:
        eco = opera(m, 'MULTIPLY', pant, opera(m, 'LESS_THAN', s.outputs[0], -2.4)); q2 = nodo(m, 'ShaderNodeMix', data_type='RGBA'); une(m, eco, q2.inputs[0]); une(m, fin, q2.inputs[6]); q2.inputs[7].default_value = srgb('#a9d81c'); une(m, q2.outputs[2], B.inputs['Base Color']); une(m, q2.outputs[2], B.inputs['Emission Color']); sal = opera(m, 'MAXIMUM', sal, opera(m, 'MULTIPLY', eco, 6.))
    une(m, opera(m, 'MULTIPLY', sal, brillo), B.inputs['Emission Strength'])
    if canal is None: B.inputs['Emission Color'].default_value = srgb(color)
    if metal: une(m, opera(m, 'MULTIPLY', sal, metal), B.inputs['Metallic'])
    une(m, opera(m, 'MAXIMUM', opera(m, 'MULTIPLY_ADD', sal, -.9, 1.), 0.), B.inputs['Coat Weight'])
    if relieve_: b = nodo(m, 'ShaderNodeBump'); b.inputs['Distance'].default_value = relieve_; b.inputs['Strength'].default_value = 1; une(m, sal, b.inputs['Height']); une(m, b.outputs[0], B.inputs['Normal'])
    return m
def suave(o, bisel=0, seg=4, ang=38):
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(ang); b.use_clamp_overlap = True; b.harden_normals = False
    w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True; return o
def lofteo(nombre, planta, zs, material, bisel=0, seg=4, ang=38):
    """apila plantas(z) → sólido; planta(z) devuelve siempre la misma cantidad de puntos (antihorario visto de arriba)"""
    R = [planta(z) for z in zs]; n = len(R[0]); v = [(x, y, z) for r, z in zip(R, zs) for x, y in r]; f = [list(range(n))[::-1], [n*(len(zs)-1)+i for i in range(n)]]
    for k in range(len(zs)-1): f += [[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for i in range(n)]
    return suave(obj(nombre, malla(nombre, v, f), material), bisel, seg, ang)
def prisma(nombre, plan, z0, z1, material, bisel=.25, seg=4): return lofteo(nombre, lambda z: plan, [z0, z1], material, bisel, seg)
def esquinas(P, radios, n=9):
    """redondea las esquinas de un polígono; radios: uno por vértice"""
    P = [np.array(p, float) for p in P]; S = []
    for i, p in enumerate(P):
        r = radios[i] if hasattr(radios, '__len__') else radios
        if not r: S.append(tuple(p)); continue
        a, b = P[i-1]-p, P[(i+1) % len(P)]-p; la, lb = np.linalg.norm(a), np.linalg.norm(b); a /= la; b /= lb; t = math.acos(np.clip(a@b, -1, 1)); d = min(r/math.tan(t/2), la*.49, lb*.49); r2 = d*math.tan(t/2); c = p+(a+b)/np.linalg.norm(a+b)*(r2/math.sin(t/2)); p0, p1 = p+a*d, p+b*d
        a0 = math.atan2(*(p0-c)[::-1]); a1 = math.atan2(*(p1-c)[::-1]); da = (a1-a0+math.pi) % (2*math.pi)-math.pi; S += [tuple(c+r2*np.array([math.cos(a0+da*k), math.sin(a0+da*k)])) for k in np.linspace(0, 1, n)]
    return S
def resta(o, *cortes):
    for c in cortes:
        b = o.modifiers.new('r', 'BOOLEAN'); b.operation = 'DIFFERENCE'; b.object = c; b.solver = 'EXACT'; c.hide_render = True; c.hide_viewport = True; b.material_mode = 'TRANSFER'
        k = [m.name for m in o.modifiers]; 
        if 'w' in k: o.modifiers.move(len(k)-1, k.index('w'))
    return o
def cil(nombre, r, h, material, loc, rot=(0, 0, 0), b=.08, seg=96):
    P = [(0, 0)]+[(r-b+b*math.sin(t), b-b*math.cos(t)) for t in np.linspace(0, math.pi/2, 6)]+[(r-b+b*math.cos(t), h-b+b*math.sin(t)) for t in np.linspace(0, math.pi/2, 6)]+[(0, h)]
    o = torno(nombre, P, seg, material); o.location = loc; o.rotation_euler = rot; return o
def frente(nombre, contorno, prof, material, loc, rz=0, rx=0, bisel=.05, seg=3):
    """pieza plana dibujada de frente (x, z), con espesor hacia adelante"""
    n = len(contorno); v = [(x, 0, z) for x, z in contorno]+[(x, -prof, z) for x, z in contorno]; f = [list(range(n))[::-1], list(range(n, 2*n))]+[[i, (i+1) % n, (i+1) % n+n, i+n] for i in range(n)]
    o = suave(obj(nombre, malla(nombre, v, f), material), bisel, seg); o.location = loc; o.rotation_euler = (rx, 0, rz); return o
rect = lambda w, h, r, x=0, z=0: esquinas([(x-w/2, z-h/2), (x+w/2, z-h/2), (x+w/2, z+h/2), (x-w/2, z+h/2)], r)
FR = (math.pi/2, 0, 0)
# ---------- superficies medidas ----------
AN = 11.8
yc = lambda z: -15.15+1.85*(z-23.75)/9.7            # frente del cabezal en el centro: inclinado, abajo sale más
yf = lambda x, z: yc(z)+4.95*(abs(x)/AN)**2          # y su curva
ybj = lambda x, z: -10.3-.092*(z-3.9)+1.95*(x/AN)**2  # frente del cuerpo de abajo
INC = math.atan(1.85/9.7); giro = lambda x: math.atan(2*4.95*x/AN**2)
aro = lambda x: -22+2.62*(x/12)**2                   # borde de la bandeja
costura = [(23.6, -6.6), (21, -7.9), (17, -8.75), (13, -8.35), (9, -7.0), (6, -5.6), (3.75, -4.4)]
def contorno(fy, z, yb, n=48, w=AN, wb=11.45, r=.55, rb=1.6):
    xs = np.linspace(-w, w, n); P = [(x, fy(x, z)) for x in xs]; L = esquinas([P[-2], P[-1], (wb, yb), (-wb, yb), P[0], P[1]], [0, r, rb, rb, r, 0]); return P[2:-2]+L[1:-1]
VR, VH = 3.2, 7.4; PIV = 4.02
def alisa(P):
    P = np.array(P); k = np.exp(-.5*(np.arange(-14, 15)/5)**2); k /= k.sum(); return [tuple(q) for q in np.stack([np.convolve(np.r_[2*c[0]-c[14:0:-1], c, 2*c[-1]-c[-2:-16:-1]], k, 'valid') for c in P.T], 1)]
def _perfil():
    E = curva_suave([(1.35, 0), (1.85, .45), (2.45, 1.7), (2.82, 3.3), (2.92, 4.7), (3.06, 6.0), (3.42, 7.25)], 8); I = curva_suave([(0, .95), (.95, 1.08), (1.85, 1.75), (2.4, 2.9), (2.62, 4.2), (2.82, 5.8), (3.28, 7.25)], 8); return alisa(E), alisa(I)
def _ri(z):
    I = np.array(_perfil()[1]); return float(np.interp(z, I[:, 1], I[:, 0]))
def vidrio(x, y, z):
    """vaso de doble pared, como los de la foto"""
    E, I = _perfil(); m = m_vidrio_claro('#ffffff', .85); a = torno('vaso', [(0, .05), (1.3, .05)]+E+[(3.36, 7.36)]+I[::-1], 128, m); a.visible_shadow = False; a.location = (x, y, z); return a
def fija(piezas):
    """deja hechos los cortes (así cada cuadro arranca rápido) y marca los filos, para que las caras planas no se sombreen raro"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); L = [o for o in piezas if any(m.type == 'BOOLEAN' for m in o.modifiers)]; T = {m.object for o in L for m in o.modifiers if m.type == 'BOOLEAN'}
    N = [bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg) for o in L]
    for o, me in zip(L, N): o.modifiers.clear(); o.data = me; me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(24)); suave(o)
    for c in T: bpy.data.objects.remove(c)
    return [o for o in piezas if o not in T]
_M = {}
def cafe(x, y, z, nivel=1):
    """café y crema de un vaso; nivel 0..1"""
    if not _M:
        k = mat('cremav', '#c08443', .55, emi=.10); r = nodo(k, 'ShaderNodeTexNoise'); r.inputs['Scale'].default_value = 1.6; r.inputs['Detail'].default_value = 6; p = rampa(k, r.outputs[0], [(.35, '#a86a2c'), (.6, '#cf9650'), (.8, '#dba968')]); une(k, p.outputs[0], bsdf(k).inputs['Base Color']); _M.update(c=mat('cafev', '#1d0b04', .12, capa=.6), k=k)
    f = 1.13+max(.04, nivel)*2.45; e = .95*min(1, .3+nivel)
    q = np.linspace(1.12, f, 18); a = torno('cafe', [(0, 1.1)]+[(max(0, _ri(k)-.05), k) for k in q]+[(0, f)], 96, _M['c']); q = np.linspace(f, f+e, 8); b = torno('crema', [(0, f)]+[(_ri(k)-.05, k) for k in q]+[(0, f+e)], 96, _M['k'])
    for o in (a, b): o.location = (x, y, z)
    return [a, b], z+f+e
VASOS = [(-3.5, -14.3, PIV), (3.5, -14.3, PIV)]; SALIDA = [(-1.7, -13.3, 13.45), (1.7, -13.3, 13.45)]      # boca de cada pico
def maquina(vasos=True, lleno=True, luces=True):
    N, NM = m_negro(), mat('satinado', '#111113', .3, capa=.5, capa_rug=.16); CR = m_cromo(); PL = mat('boton', '#dcdddf', .3, metal=.25, capa=.25, emi=.16); hu = mat('hueco', '#020202', .55); GO = mat('goma', '#0c0c0d', .42)
    P = []; A = lambda *o: (P.extend(o), o[0])[1]
    # ---- cuerpo de abajo (cáscara de adelante + costados)
    zs = (3.75, 23.72); C = A(lofteo('cuerpo', lambda z: contorno(ybj, z, 21.6, w=AN+.22*(23.72-z)/20, wb=11.45+.1*(23.72-z)/20), zs, N, .12, 3, 60))
    cun = frente('_agua', esquinas([(-8.3, 18.3), (-7.1, 18.0), (-6.5, 16), (-5.75, 11), (-4.6, 6.7), (-5.5, 6.9), (-6.9, 9.6), (-8.1, 13.2), (-8.5, 16.6)], .25)[::-1], 1.4, hu, (12.3, 0, 0), -math.pi/2, bisel=0); cun.rotation_euler = (0, 0, math.pi/2); cun.location = (10.9, 0, 0); resta(C, cun); P.append(cun)
    for sx in (-1, 1):
        w = lambda y: 11.8-.35*(max(0, y+9)/30.6); W = lambda y, z: w(y)+.22*(23.72-z)/20
        A(tubo('jc', curva_suave([(sx*(W(y, z)+.0), y, z) for z, y in costura], 6), .035, hu)); A(tubo('jp', [(sx*W(-4.4, 4.6), -4.4, 4.6), (sx*(W(19, 4.6)-.03), 19.8, 4.6)], .035, hu)); A(tubo('jm', [(sx*(w(-6.6)+.005), -6.6, 23.72), (sx*(w(19)-.03), 19.8, 23.72)], .05, hu))
    for x in (-6.2, 6.2): A(tubo('jt', [(x, ybj(x, z)-.004, z) for z in np.linspace(3.9, 23.6, 14)], .035, hu))
    A(tubo('jh', [(x, ybj(x, 13.1)-.004, 13.1) for x in np.linspace(-6.2, 6.2, 24)], .04, hu))
    # ---- cabezal
    H = m_negro('cabezal', r=.11); dibujo(H, imagen('panel.png'), 0, 28.5, 24, 11, canal=1); zs = (23.75, 33.45)
    cab = A(lofteo('cabezal', lambda z: contorno(yf, z, -6.2, 72, rb=.05, wb=AN), zs, H, .22, 5, 60))
    X = -9.72; g = giro(X); lz = 30.8; bol = np.array([X, yf(X, lz)])
    # el hueco de la llave es una forma negra mate apoyada sobre la curva (cortarla dejaba el brillo dentado)
    for cont in (rect(1.25, 2.3, .55, 1.15, .8), [(.1+.8*math.cos(t), .8*math.sin(t)) for t in np.linspace(0, 2*math.pi, 48, False)], rect(1.2, .8, .05, .6, .05)): A(obj('hueco_llave', malla('hl', [(X+u*math.cos(g), yf(X+u*math.cos(g), lz+w)-.03, lz+w) for u, w in cont], [list(range(len(cont)))]), hu))
    # techo: parte de atrás del cabezal, con el apoyatazas hundido y la canaleta de adelante
    tz = 33.45; atras = A(lofteo('techo', lambda z: esquinas([(-AN, -6.24), (AN, -6.24), (11.45, 21.6), (-11.45, 21.6)], [.02, .02, 3.2, 3.2]), (23.75, tz), NM, .45, 6, 60))
    ran = [caja('_ran', (1.2, .36, 4.15), hu, (sx*11.75, -1.5+k*1.0, 29.0), .02, 1) for sx in (-1, 1) for k in range(21)]
    v = [q for o in ran for q in [o]]; bpy.ops.object.select_all(action='DESELECT')
    for o in ran: o.select_set(True)
    bpy.context.view_layer.objects.active = ran[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); ran = bpy.context.view_layer.objects.active; ran.name = '_ranuras'; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); resta(atras, ran); P.append(ran)
    for sx in (-1, 1): [A(tubo('rec', [a, b], .04, hu)) for q in [[(sx*(AN-.02), -4.9, 24.0), (sx*(AN-.02), -4.9, 31.7), (sx*11.51, 17.8, 31.7), (sx*11.51, 17.8, 24.0)]] for a, b in zip(q, q[1:])]
    hun = lambda n, d, m: prisma(n, esquinas([(-10.9-d, 5.9), (-10.9-d, -5.0-d), (-6, -6.05-d), (6, -6.05-d), (10.9+d, -5.0-d), (10.9+d, 5.9)], [.1, .9, 6, 6, .9, .1]), 32.95, 34.2, m, 0)
    cz1, cz2 = hun('_deck1', 0, N), hun('_deck2', 0, N); resta(atras, cz1); resta(cab, cz2); P.extend((cz1, cz2))
    can = prisma('_canaleta', [(-6.3, -5.6), (6.3, -5.6), (5.9, -8.3), (-5.9, -8.3)][::-1], 0, 1.2, N, 0); can.rotation_euler = (.13, 0, 0); can.location = (0, 0, 33.62); resta(cab, can); P.append(can)
    dk = m_negro('apoya', '#0b0b0c', .2)
    for i, x in enumerate(np.arange(-9.9, 10, 2.475)):
        for j in range(7):
            y = -4.7+1.5*j+(-.45 if abs(x) < 3 else 0)
            A(torno('hoyuelo', [(0, .0), (.27, .0), (.31, .035), (.35, .05), (.39, .035), (.42, 0)], 32, dk)).location = (x, y, 32.952); A(cil('hoyo', .27, .012, hu, (x, y, 32.95), b=.003, seg=28))
    # ---- tolva y tapa
    cur = lambda w, y0, y1, d: [(x, y0-d*(1-(x/w)**2)) for x in np.linspace(-w, w, 24)]
    A(prisma('tolva', cur(10.85, 5.95, 0, .35)+esquinas([(10.85, 5.95), (10.7, 18.6), (-10.7, 18.6), (-10.85, 5.95)], [0, 1.6, 1.6, 0])[1:-1], 32.9, 35.5, N, .15))
    def tapa(z): k = (z-35.05); return cur(11.02, 5.72+k*.35, 0, .38)+esquinas([(11.02, 5.72+k*.35), (10.9, 18.9), (-10.9, 18.9), (-11.02, 5.72+k*.35)], [0, 1.9, 1.9, 0])[1:-1]
    TA = mat('tapa', '#151517', .27, capa=.6, capa_rug=.14); q = tapa(35.05); cen = (0, 12.8)
    # la tapa tiene comba: se levanta hacia el centro
    zt = lambda x, y: 35.6+.55*(1-min(1, abs(x)/11)**2)+.22*min(1, max(0, (y-6)/11))
    anil = [(1, -.42), (1.0, -.2), (.993, -.07), (.975, 0)]+[(q_, 0) for q_ in (.9, .8, .65, .5, .35, .2, .08)]
    vv = [(cen[0]+(x-cen[0])*s, cen[1]+(y-cen[1])*s, zt(cen[0]+(x-cen[0])*s, cen[1]+(y-cen[1])*s)+d) for s, d in anil for x, y in q]; n = len(q); ff = [list(range(n))[::-1], [n*(len(anil)-1)+i for i in range(n)]]+[[k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i] for k in range(len(anil)-1) for i in range(n)]
    A(suave(obj('tapa', malla('tapa', vv, ff), TA)))
    bo = [(-3.55, 9.0), (3.55, 9.0), (3.55, 12.9), (-3.55, 12.9), (-3.55, 9.0)]; A(tubo('marco', [(x, y, zt(x, y)+.0) for p, r in zip(bo, bo[1:]) for x, y in [np.array(p)*(1-t)+np.array(r)*t for t in np.linspace(0, 1, 12)]], .05, hu))
    A(prisma('una', [(1.05*math.cos(t), 9.05+.75*math.sin(t)) for t in np.linspace(0, math.pi, 24)], 35.6, zt(0, 9.4)+.02, hu, 0))
    # ---- juntas del panel
    for x in (-6.15, 6.15): A(tubo('jv', [(x, yf(x, z)-.002, z) for z in np.linspace(23.8, 33.2, 8)], .032, hu))
    A(tubo('jd', [(x, yf(x, 30.79)-.002, 30.79) for x in np.linspace(-6.15, 6.15, 30)], .032, hu)); A(tubo('ja', [(x, yf(x, 33.2)-.002, 33.2) for x in np.linspace(-6.15, 6.15, 30)], .028, hu))
    # ---- botones, luces, perilla
    for x in (-4.04, 4.04):
        for k, z in enumerate((29.17, 27.27, 25.37)):
            o = A(frente('marco_b', rect(1.52, 1.5, .24), .02, hu, (x, yf(x, z)+.012, z), giro(x), -INC, 0)); o = A(frente('boton', rect(1.40, 1.38, .19), .5, PL, (x, yf(x, z)+.28, z), giro(x), -INC, .07, 4)); o.name = f'tecla{int(x > 0)}{k}'
    VE = mat('verde', '#a6f51e', .3, emi=1.6 if luces else 0); AP = mat('led', '#1a0f0e', .2, capa=1)
    for x, z, on in ((-2.95, 29.12, 0), (-2.95, 26.3, 1), (2.9, 29.12, 0), (2.9, 26.3, 1)): A(cil('led', .10, .06, VE if on and luces else AP, (x, yf(x, z)+.025, z), (math.pi/2-INC, 0, giro(x)), .03, 32)); A(tubo('aro_led', [(x+.14*math.cos(t), yf(x, z)-.004, z+.14*math.sin(t)) for t in np.linspace(0, 2*math.pi, 25)], .018, hu))
    zk = 27.83; RK = (math.pi/2-INC, 0, 0); yk = yf(0, zk); n = np.array([0, -math.cos(INC), math.sin(INC)]); en = lambda d: tuple(np.array([.02, yk, zk])+n*d)
    A(cil('foso', 2.07, .05, hu, en(-.03), RK, .01)); A(cil('collar', 1.93, .62, m_negro('collar', r=.18), en(-.1), RK, .12, 128))
    KN = mat('perilla', '#d9dadc', .3, metal=.35, emi=.2); t = nodo(KN, 'ShaderNodeTexCoord'); mp = nodo(KN, 'ShaderNodeMapping'); une(KN, t.outputs['Object'], mp.inputs[0]); mp.inputs['Scale'].default_value = (40, .5, 1); rr = nodo(KN, 'ShaderNodeTexNoise'); rr.inputs['Scale'].default_value = 1.5; une(KN, mp.outputs[0], rr.inputs[0]); bb = nodo(KN, 'ShaderNodeBump'); bb.inputs['Distance'].default_value = .004; bb.inputs['Strength'].default_value = .5; une(KN, rr.outputs[0], bb.inputs['Height']); une(KN, bb.outputs[0], bsdf(KN).inputs['Normal'])
    # la cara va aparte, con los granos del manual
    A(cil('perilla', 1.83, .92, KN, en(.3), RK, .10, 160)); KG = mat('granos', '#0b0b0b', .4); kt = nodo(KG, 'ShaderNodeTexImage'); kt.image = imagen('perilla.png'); ku = nodo(KG, 'ShaderNodeTexCoord'); une(KG, ku.outputs['UV'], kt.inputs[0]); une(KG, kt.outputs[0], bsdf(KG).inputs['Alpha'])
    me = malla('granos', [(-1.96, -1.96, 0), (1.96, -1.96, 0), (1.96, 1.96, 0), (-1.96, 1.96, 0)], [[0, 1, 2, 3]]); u = me.uv_layers.new(name='uv'); [setattr(u.data[k], 'uv', q) for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)])]
    o = A(obj('granos', me, KG)); o.location = en(1.224); o.rotation_euler = RK; o.visible_shadow = False
    zb = 25.03; A(cil('ch_foso', .49, .03, hu, (0.02, yf(0, zb)+.02, zb), RK, .005, 64), cil('chico', .43, .14, N, (.02, yf(0, zb)+.03, zb), RK, .06, 64), cil('ch_p', .13, .02, hu, tuple(np.array([.02, yf(0, zb)+.03, zb])+n*.13), RK, .004, 32))
    # ---- llave de vapor
    nl = np.array([math.sin(g), -math.cos(g)]); pt = lambda u, d, z: (bol[0]+u*math.cos(g)+nl[0]*d, bol[1]+u*math.sin(g)+nl[1]*d, z)
    A(cil('eje', .42, 1.2, GO, pt(0, -.7, lz), (math.pi/2, 0, g), .05, 48), cil('llave', .64, .62, CR, pt(0, .1, lz), (math.pi/2, 0, g), .16, 96)); o = A(frente('paleta', esquinas([(-.27, .1), (.27, .1), (.25, 1.78), (-.25, 1.78)], [0, 0, .16, .16]), .34, CR, pt(0, .28, lz), g, -.10, .09, 4))
    # ---- pico con el logo
    fp = lambda x: -15.25+.9*(abs(x)/4.7)**2.4; LG = m_negro('pico', r=.12); dibujo(LG, imagen('logo.png'), -.02, 22.64, 4.55, 1.43, color='#dfe0e3', brillo=.04, metal=.55, relieve_=.05)
    A(prisma('pico', [(x, fp(x)) for x in np.linspace(-3.9, 3.9, 40)]+esquinas([(3.9, fp(3.9)), (4.75, -13.9), (4.8, -8), (-4.8, -8), (-4.75, -13.9), (-3.9, fp(3.9))], [0, .9, 0, 0, .9, 0])[1:-1], 21.65, 23.9, LG, .2, 4), prisma('pico2', esquinas([(-5.35, -13.0), (5.1, -13.0), (5.1, -8), (-5.35, -8)], [.6, .6, 0, 0]), 21.85, 23.9, N, .12))
    for (x, y, z) in SALIDA:
        s = 1 if x > 0 else -1; T = ([(x-s*.55, y+1.3)]+[(x+s*(.2-.75*math.cos(t)), y-.05-.85*math.sin(t)) for t in np.linspace(0, math.pi, 32)]+[(x+s*.95, y+1.3)])[::s]; A(prisma('tubo', T, 14.8, 21.8, CR, .06, 3)); A(cil('boquilla', .60, 1.7, CR, (x, y, z), b=.07), cil('salida', .36, .1, hu, (x, y, z-.09), b=.02, seg=48))
    an = lambda r, c, a0, a1, k: [(r*math.cos(t), c+r*math.sin(t)) for t in np.linspace(a0, a1, k)]; pl = [(-1.75, -13.0)]+[(-1.75, -13.9)]+an(1.3, -15.3, math.pi*1.02, 2*math.pi*.99, 40)+[(1.75, -13.9), (1.75, -13.0)]
    pu = A(prisma('puente', esquinas(pl, [0, .3]+[0]*40+[.3, 0]), 14.5, 14.98, CR, .13, 4)); ag = cil('_aro', .82, 2, CR, (0, -15.3, 13.8), b=.02); resta(pu, ag); P.append(ag)
    A(caja('fondo_pico', (2.3, .5, 7.6), N, (0, -11.6, 17.9), .1))
    # ---- vaporizador
    vx, vy = -9.95, -12.6; A(tubo('cano', curva_suave([(vx, -9.6, 23.3), (vx, -10.8, 23.35), (vx, -11.9, 23.05), (vx, vy, 22.2), (vx, vy, 21.0)], 10), .36, CR), cil('bota', .62, 1.2, GO, (vx, -9.9, 23.2), FR, .2, 48))
    A(torno('mango', [(0, 19.0), (.86, 19.0), (.88, 19.08), (.88, 19.3), (.84, 19.36), (.76, 19.4), (.735, 20.5), (.70, 21.05), (.74, 21.1), (.74, 21.4), (.68, 21.5), (.42, 21.52), (0, 21.52)], 96, GO)).location = (vx, vy, 0)
    A(frente('gatillo', esquinas([(-.17, 18.75), (.17, 18.75), (.15, 21.2), (-.15, 21.2)], .1), .22, GO, (vx, vy-.72, 0), 0, 0, .05)); A(cil('vapo', .88, 6.52, m_cromo('#dcdde0', .16, .6), (vx, vy, 12.55), b=.07, seg=128), cil('vapo_b', .7, .05, hu, (vx, vy, 12.53), b=.01, seg=64))
    # ---- base, bandeja y patas
    hund = lambda x: .62*(1+math.cos(math.pi*x/4.4)) if abs(x) < 4.4 else 0; xs = np.linspace(-11.75, 11.75, 90); bf = [(x, -21.9+2.5*(x/12)**2+hund(x)) for x in xs]
    A(prisma('base', bf+esquinas([bf[-1], (11.7, 2.6), (-11.7, 2.6), bf[0]], [0, .3, .3, 0])[1:-1], 0, 3.72, NM, .16, 4)); A(prisma('zocalo', esquinas([(-11.4, 2.5), (11.4, 2.5), (11.3, 21), (-11.3, 21)], .8), 1.9, 3.85, NM, .1))
    for sx in (-1, 1): A(prisma('pata', esquinas([(sx*8.6-2.6, 15), (sx*8.6+2.6, 15), (sx*8.6+2.6, 20), (sx*8.6-2.6, 20)], .5), 0, 2, NM, .15))
    xs = np.linspace(-12, 12, 90); bo = [(x, aro(x)) for x in xs]; lados = esquinas([bo[-1], (11.95, -8.3), (-11.95, -8.3), bo[0]], [0, .2, .2, 0])[1:-1]; mete = lambda q, d: [(x*(1-d/12), y+d*(1 if y < -9 else 0)) for x, y in q]
    RJ = m_negro('rejilla', '#101113', .1); rj = A(prisma('rejilla', mete(bo, .17)+mete(lados, .17), 3.6, PIV, RJ, .05, 2)); ag = []
    for x, ys in ((0, (-17.1, -15.7, -11.0)), (2.45, (-17.1,)), (4.9, (-17.1, -15.55, -11.2)), (7.35, (-17.1, -15.55, -14.1, -12.6, -11.3)), (9.85, (-17.1, -15.55, -14.1, -12.6, -11.3))):
        for s in ((-1, 1) if x else (1,)):
            for y in ys:
                if s < 0 and x > 9 and y < -15: continue
                ag.append((s*x, y, .27, .2))
    ag += [(-9.9, -16.5, 1.0, .75), (-1.45, -14.3, .8, .62), (1.45, -14.3, .8, .62)]
    ob = [prisma('_h', [(x+a*math.cos(t), y+b*math.sin(t)) for t in np.linspace(0, 2*math.pi, 40, False)], 3.3, 4.4, hu, 0) for x, y, a, b in ag]; bpy.ops.object.select_all(action='DESELECT')
    for o in ob: o.select_set(True)
    bpy.context.view_layer.objects.active = ob[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); ob = bpy.context.view_layer.objects.active; ob.name = '_agujeros'; resta(rj, ob); P.append(ob)
    for x, y, a, b in ag: A(tubo('fil', [(x+a*math.cos(t), y+b*math.sin(t), PIV-.005) for t in np.linspace(0, 2*math.pi, 41)], .022, RJ))
    A(cil('flot', .3, .1, mat('rojo', '#7d0d0a', .3), (-9.9, -16.5, 3.4), b=.03, seg=32)); PLA = m_cromo('#cfd0d3', .2, .6)
    ar = bo+[(11.98, -13.5), (11.95, -8.5)]; ar = [(-11.95, -8.5), (-11.98, -13.5)]+ar; vv = []; ff = []; pf = [(-.17, 0), (.0, -.02), (.1, -.1), (.12, -.22), (.06, -.34), (-.02, -.4), (-.2, -.4)]
    Q = np.array(ar); tg = np.gradient(Q, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; no = np.c_[tg[:, 1], -tg[:, 0]]
    for q, nn in zip(Q, no): vv += [(q[0]+nn[0]*d, q[1]+nn[1]*d, PIV+.02+h) for d, h in pf]
    m_ = len(pf); ff = [[i*m_+k, (i+1)*m_+k, (i+1)*m_+(k+1) % m_, i*m_+(k+1) % m_] for i in range(len(ar)-1) for k in range(m_)]; A(suave(obj('aro', malla('aro', vv, ff), PLA)))
    T = {m.object for o in P for m in o.modifiers if m.type == 'BOOLEAN'}; P = fija([o for o in P if o not in T])
    e = bpy.data.objects.new('maquina', None); bpy.context.scene.collection.objects.link(e)
    if vasos: P += [vidrio(*v) for v in VASOS]
    if vasos and lleno: P += [o for v in VASOS for o in cafe(*v)[0]]
    for o in P: o.parent = e
    return e
def estudio(muestras=32, ancho=1080, alto=1350):
    S = escena(muestras, 100, 60, mundo='#e8eede', fuerza=.55, vista='Standard', look='None'); S.render.film_transparent = True
    S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.resolution_x, S.render.resolution_y = ancho, alto; S.cycles.blur_glossy = 0; S.cycles.glossy_bounces = 5
    # el negro brillante vive de lo que refleja: mundo oscuro para los reflejos y paneles de luz alrededor
    w = S.world.node_tree; lp = w.nodes.new('ShaderNodeLightPath'); mx = w.nodes.new('ShaderNodeMixShader'); b2 = w.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value = srgb('#5d6255'); b2.inputs[1].default_value = .30
    w.links.new(lp.outputs['Is Glossy Ray'], mx.inputs[0]); w.links.new(w.nodes['Background'].outputs[0], mx.inputs[1]); w.links.new(b2.outputs[0], mx.inputs[2]); w.links.new(mx.outputs[0], w.nodes['World Output'].inputs[0])
    def panel(loc, hacia, tx, ty, f):
        """panel de luz con borde suave, invisible para la cámara"""
        o = obj('panel', malla('panel', [(-tx/2, -ty/2, 0), (tx/2, -ty/2, 0), (tx/2, ty/2, 0), (-tx/2, ty/2, 0)], [[0, 1, 2, 3]])); o.location = loc; mirar(o, hacia); o.visible_camera = False
        u = o.data.uv_layers.new(name='uv'); [setattr(u.data[k], 'uv', q) for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)])]
        m = bpy.data.materials.new('panel'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = t.nodes.new; tc = n('ShaderNodeTexCoord'); se = n('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['UV'], se.inputs[0]); L = []
        for k in (0, 1):
            a = n('ShaderNodeMath'); a.operation = 'PINGPONG'; a.inputs[1].default_value = .5; t.links.new(se.outputs[k], a.inputs[0]); c = n('ShaderNodeMapRange'); c.interpolation_type = 'SMOOTHSTEP'; c.inputs[2].default_value = .38; t.links.new(a.outputs[0], c.inputs[0]); L.append(c)
        z = n('ShaderNodeMath'); z.operation = 'MULTIPLY'; t.links.new(L[0].outputs[0], z.inputs[0]); t.links.new(L[1].outputs[0], z.inputs[1]); z2 = n('ShaderNodeMath'); z2.operation = 'MULTIPLY'; z2.inputs[1].default_value = f; t.links.new(z.outputs[0], z2.inputs[0])
        e = n('ShaderNodeEmission'); t.links.new(z2.outputs[0], e.inputs[1]); sal = n('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], sal.inputs[0]); o.data.materials.append(m)
    panel((-85, -75, 45), (0, -5, 18), 60, 130, 5.5); panel((95, -45, 40), (0, 0, 18), 45, 130, 4.2); panel((120, 45, 60), (10, 8, 18), 90, 110, 3.6); panel((-120, 45, 60), (-10, 8, 18), 90, 110, 3); panel((0, -20, 110), (0, -4, 20), 110, 80, 4.5); panel((0, 90, 60), (0, 0, 24), 120, 60, .45); panel((130, 70, -20), (10, 8, 10), 130, 130, .7); panel((-130, 70, -20), (-10, 8, 10), 130, 130, .7); panel((35, -170, 75), (0, 0, 20), 50, 40, 2.2); panel((-38, -210, 8), (0, 0, 18), 90, 130, .75)
    return S
if __name__ == '__main__':      # python magnifica.py salida.png ángulo [escala]
    S = estudio(24); S.render.resolution_percentage = int(sys.argv[3]) if len(sys.argv) > 3 else 60; m = maquina(); m.rotation_euler[2] = math.radians(float(sys.argv[2]))
    C = camara(80); C.location = (0, -165, 38); mirar(C, (0, 0, 17)); S.render.filepath = os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
