"""Kit 3D de Café en tu Casa (Blender 5.3 como módulo, Cycles por CPU).
Unidades: 1 = 1 cm. Todo se dibuja por código; no usa modelos ajenos."""
import bpy, math, random, sys, os, time
import numpy as np
from mathutils import Vector, noise

FPS = 24
def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple((x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4) for x in c) + (1,)
OLIVA, OLIVA_OSC, NEGRO, GRIS, BLANCO = '#5B6E32', '#38451f', '#101012', '#F5F5F7', '#FFFFFF'

# ------------------------------------------------------------------ escena
def escena(samples=24, pct=67, fin=288, mundo='#ffffff', fuerza=.35, vista='AgX', look='AgX - Medium High Contrast', exp=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S = bpy.context.scene
    S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'
    S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1080, 1920, pct
    c = S.cycles
    c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = .15
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.transparent_max_bounces = 12
    c.caustics_reflective = False; c.caustics_refractive = False; c.sample_clamp_indirect = 6; c.blur_glossy = .5
    S.render.use_persistent_data = True
    S.render.fps = FPS; S.frame_start = 1; S.frame_end = fin
    S.view_settings.view_transform = vista
    c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'
    try: S.view_settings.look = look
    except TypeError: pass
    S.view_settings.exposure = exp
    w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True
    bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    bg.inputs[0].default_value = srgb(mundo); bg.inputs[1].default_value = fuerza
    return S

def obj(nombre, malla, mat=None, suave=True, loc=(0, 0, 0)):
    o = bpy.data.objects.new(nombre, malla); bpy.context.scene.collection.objects.link(o); o.location = loc
    if mat: malla.materials.append(mat)
    if suave and hasattr(malla, 'polygons'): malla.polygons.foreach_set('use_smooth', [True]*len(malla.polygons))
    return o

def malla(nombre, v, f):
    m = bpy.data.meshes.new(nombre); m.from_pydata([tuple(map(float, p)) for p in v], [], [tuple(map(int, q)) for q in f]); m.update(); return m

# --------------------------------------------------------------- materiales
def mat(nombre, color='#ffffff', rug=.4, metal=0, trans=0, ior=1.45, capa=0, capa_rug=.05, sss=0, sss_col=None, emi=0, alfa=1):
    m = bpy.data.materials.new(nombre); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; I = b.inputs
    I['Base Color'].default_value = srgb(color); I['Roughness'].default_value = rug; I['Metallic'].default_value = metal
    I['Transmission Weight'].default_value = trans; I['IOR'].default_value = ior
    I['Coat Weight'].default_value = capa; I['Coat Roughness'].default_value = capa_rug
    if sss: I['Subsurface Weight'].default_value = sss; I['Subsurface Radius'].default_value = (.3, .15, .08); I['Subsurface Scale'].default_value = .5
    if emi: I['Emission Color'].default_value = srgb(color); I['Emission Strength'].default_value = emi
    I['Alpha'].default_value = alfa
    return m

def nodo(m, tipo, **k):
    n = m.node_tree.nodes.new(tipo)
    for a, v in k.items(): setattr(n, a, v)
    return n
def une(m, a, b): m.node_tree.links.new(a, b)
def bsdf(m): return m.node_tree.nodes['Principled BSDF']

def ruido(m, escala=8, det=6, rug=.6, dist=0, coord='Object', estira=(1, 1, 1)):
    tc = nodo(m, 'ShaderNodeTexCoord'); mp = nodo(m, 'ShaderNodeMapping'); mp.inputs['Scale'].default_value = estira
    n = nodo(m, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = escala; n.inputs['Detail'].default_value = det
    n.inputs['Roughness'].default_value = rug; n.inputs['Distortion'].default_value = dist
    une(m, tc.outputs[coord], mp.inputs[0]); une(m, mp.outputs[0], n.inputs['Vector']); return n
def rampa(m, fac, paradas):
    r = nodo(m, 'ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(paradas): e.new(.5)
    for el, (p, c) in zip(e, paradas): el.position = p; el.color = srgb(c)
    une(m, fac, r.inputs[0]); return r
def relieve(m, alt, fuerza=.3, dist=.05):
    b = nodo(m, 'ShaderNodeBump'); b.inputs['Strength'].default_value = fuerza; b.inputs['Distance'].default_value = dist
    une(m, alt, b.inputs['Height']); une(m, b.outputs[0], bsdf(m).inputs['Normal']); return b

def m_ceramica(color='#f4f1ea', rug=.28): return mat('ceramica'+color, color, rug, capa=.6, capa_rug=.06, sss=.06)
def m_grano(claro='#6b3d1f', osc='#2a1409'):
    m = mat('grano', '#3d2010', .42, capa=.35, capa_rug=.25)
    n = ruido(m, 3.2, 8, .65); oi = nodo(m, 'ShaderNodeObjectInfo')
    r = rampa(m, n.outputs['Fac'], [(.28, osc), (.72, claro)])
    mx = nodo(m, 'ShaderNodeHueSaturation'); une(m, r.outputs[0], mx.inputs['Color'])
    mr = nodo(m, 'ShaderNodeMapRange'); mr.inputs[3].default_value = .72; mr.inputs[4].default_value = 1.35
    une(m, oi.outputs['Random'], mr.inputs[0]); une(m, mr.outputs[0], mx.inputs['Value'])
    une(m, mx.outputs[0], bsdf(m).inputs['Base Color'])
    f = ruido(m, 14, 8, .7); relieve(m, f.outputs['Fac'], .35, .06); return m
def m_cafe(): return mat('cafe', '#1a0a04', .06, ior=1.33, capa=.3)
def m_crema(tono=1):
    m = mat('crema', '#b9783c', .35, sss=.15, capa=.35, capa_rug=.2)
    n = ruido(m, .75, 9, .62, 1.6); r = rampa(m, n.outputs['Fac'], [(.25, '#5e2f12'), (.45, '#a4622b'), (.62, '#c98d4d'), (.8, '#e2b378')])
    hs = nodo(m, 'ShaderNodeHueSaturation'); hs.inputs['Value'].default_value = tono; hs.inputs['Saturation'].default_value = 1.0; hs.inputs['Hue'].default_value = .505; une(m, r.outputs[0], hs.inputs['Color']); une(m, hs.outputs[0], bsdf(m).inputs['Base Color'])
    v = nodo(m, 'ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 9; relieve(m, v.outputs[0], .12, .03); return m
def m_madera(a='#b98a5a', b='#8a5f38', rug=.45):
    m = mat('madera', a, rug, capa=.15, capa_rug=.3); n = ruido(m, .35, 10, .6, 1.2, estira=(1, 9, 1))
    r = rampa(m, n.outputs['Fac'], [(.3, b), (.5, a), (.7, b)]); une(m, r.outputs[0], bsdf(m).inputs['Base Color'])
    relieve(m, n.outputs['Fac'], .12, .05); return m
def m_vidrio(): return mat('vidrio', '#ffffff', 0, trans=1, ior=1.45)
def m_metal(color='#c9cace', rug=.22): return mat('metal'+color, color, rug, metal=1)

# --------------------------------------------------------------- geometrías
def torno(nombre, perfil, seg=96, material=None, cerrar=False):
    """perfil = [(r,z)...] alrededor de Z."""
    v = [(r*math.cos(2*math.pi*i/seg), r*math.sin(2*math.pi*i/seg), z) for r, z in perfil for i in range(seg)]
    n = len(perfil); f = []
    for j in range(n-1 if not cerrar else n):
        k = (j+1) % n
        for i in range(seg): f.append((j*seg+i, j*seg+(i+1) % seg, k*seg+(i+1) % seg, k*seg+i))
    return obj(nombre, malla(nombre, v, f), material)

def curva_suave(p, n=8):
    """Catmull-Rom sobre puntos 2D."""
    p = [np.array(q, float) for q in p]; out = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(i-1, 0)], p[i], p[i+1], p[min(i+2, len(p)-1)]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3)))
    return out+[tuple(p[-1])]

def tubo(nombre, puntos, radio, material, res=6, cerrado=False):
    cu = bpy.data.curves.new(nombre, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = radio; cu.bevel_resolution = res; cu.resolution_u = 16
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(puntos)-1)
    for bp, q in zip(s.bezier_points, puntos): bp.co = q; bp.handle_left_type = bp.handle_right_type = 'AUTO'
    s.use_cyclic_u = cerrado; cu.use_fill_caps = True; cu.materials.append(material)
    o = bpy.data.objects.new(nombre, cu); bpy.context.scene.collection.objects.link(o); return o

def taza(R=4, H=5.6, material=None, plato=True, asa=True, padre=None, e=.32):
    """Taza torneada con asa y plato. Devuelve (empty, radio interior en función de z)."""
    M = material or m_ceramica()
    ext = [(0, 0), (R*.5, 0), (R*.55, .12), (R*.60, .35), (R*.80, H*.22), (R*.95, H*.52), (R, H*.85), (R*1.01, H)]
    inn = [(R*1.01-e*.5, H+.10), (R-e, H-.02), (R*.95-e, H*.52), (R*.78-e, H*.24), (R*.45, .55), (0, .5)]
    o = torno('taza', curva_suave(ext, 8)+curva_suave(inn, 8), 128, M)
    emp = bpy.data.objects.new('taza_e', None); bpy.context.scene.collection.objects.link(emp); o.parent = emp
    if asa:
        a = tubo('asa', [(R*.90, 0, H*.82), (R*1.42, 0, H*.86), (R*1.60, 0, H*.58), (R*1.25, 0, H*.28), (R*.80, 0, H*.26)], .36, M); a.parent = emp
        a.scale = (1, 1.0, 1)
    if plato:
        P = [(0, -.35), (R*.9, -.35), (R*1.1, -.25), (R*1.75, .25), (R*1.9, .45), (R*1.88, .56), (R*1.7, .42), (R*1.1, -.02), (R*.8, -.04), (0, -.04)]
        p = torno('plato', curva_suave(P, 6), 128, M); p.parent = emp
    def rin(z):
        t = max(0, min(1, z/H)); return np.interp(t, [0, .1, .24, .52, .98], [R*.2, R*.45, R*.78-e, R*.95-e, R-e])
    return emp, rin

def disco(nombre, r, material, anillos=24, seg=96, ondas=0, borde=.08, loc=(0, 0, 0)):
    v = [(0, 0, 0)]; f = []
    for a in range(1, anillos+1):
        q = r*a/anillos
        for i in range(seg):
            t = 2*math.pi*i/seg; z = ondas*noise.noise(Vector((q*math.cos(t)*.6, q*math.sin(t)*.6, 3))) + (borde*max(0, (a/anillos-.93)/.07)**2)
            v.append((q*math.cos(t), q*math.sin(t), z))
    f += [(0, 1+i, 1+(i+1) % seg) for i in range(seg)]
    for a in range(anillos-1):
        for i in range(seg): f.append((1+a*seg+i, 1+(a+1)*seg+i, 1+(a+1)*seg+(i+1) % seg, 1+a*seg+(i+1) % seg))
    return obj(nombre, malla(nombre, v, f), material, loc=loc)

def grano_malla(L=1.15, W=.82, T=.52, seg=64, anillos=40, semilla=0):
    """Grano de café: medio elipsoide con panza, cara plana y surco en S."""
    v = []; f = []
    for j in range(anillos+1):
        ph = math.pi*j/anillos
        for i in range(seg):
            th = 2*math.pi*i/seg
            x = math.cos(ph); y = math.sin(ph)*math.cos(th); z = math.sin(ph)*math.sin(th)
            x = math.copysign(abs(x)**.92, x)
            zz = z*T if z > 0 else z*T*.42
            X, Y = x*L/2*1.0, y*W/2
            if z < 0:                       # cara plana con surco
                s = .055*math.sin(x*2.6); d = abs(Y-s)
                h = max(0, 1-abs(x)**6)
                zz += h*(.20*math.exp(-(d/.045)**2)) - h*.05*math.exp(-((d-.12)/.07)**2)
            r = 1+.025*noise.noise(Vector((x*2+semilla, y*2, z*2)))
            v.append((X*r, Y*r, zz*r))
    for j in range(anillos):
        for i in range(seg): f.append((j*seg+i, j*seg+(i+1) % seg, (j+1)*seg+(i+1) % seg, (j+1)*seg+i))
    return malla('grano', v, f)

def grano_bajo():                          # versión liviana para miles de copias
    return grano_malla(seg=28, anillos=18)

def fondo(color='#ece9e3', rug=.75, z=0, ancho=160, prof=70, alto=90, radio=22):
    """Ciclorama de estudio."""
    m = mat('fondo'+color, color, rug); n = 14
    p = [(-90, z)]+[(prof-radio+radio*math.sin(a), z+radio-radio*math.cos(a)) for a in np.linspace(0, math.pi/2, n)]+[(prof, z+alto)]
    v = [(x, y, q) for y, q in p for x in (-ancho, ancho)]
    return obj('fondo', malla('fondo', v, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(p)-1)]), m)

# ------------------------------------------------------------- luz y cámara
def mirar(o, a):
    o.rotation_euler = (Vector(a)-o.location).to_track_quat('-Z', 'Y').to_euler()
def luz(loc, hacia=(0, 0, 0), e=8000, tam=20, color='#ffffff', tam_y=None, disp=None):
    d = bpy.data.lights.new('l', 'AREA'); d.energy = e; d.size = tam; d.color = srgb(color)[:3]
    if tam_y: d.shape = 'RECTANGLE'; d.size_y = tam_y
    if disp is not None: d.spread = disp
    o = bpy.data.objects.new('l', d); bpy.context.scene.collection.objects.link(o); o.location = loc; mirar(o, hacia); o.visible_camera = False; return o
def camara(lente=50, f=None):
    c = bpy.data.cameras.new('c'); c.lens = lente; c.sensor_width = 36; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.clip_start = .05; c.clip_end = 2000
    o = bpy.data.objects.new('c', c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    if f: c.dof.use_dof = True; c.dof.aperture_fstop = f
    return o

# ------------------------------------------------------------------ tiempos
def cl(x, a=0, b=1): return max(a, min(b, x))
def tramo(t, a, b): return cl((t-a)/(b-a))
def ease(x): x = cl(x); return x*x*x*(x*(6*x-15)+10)
def sale(x): return 1-(1-cl(x))**3
def rebote(x, s=1.4): x = cl(x)-1; return x*x*((s+1)*x+s)+1
def mez(a, b, x): return tuple(p+(q-p)*x for p, q in zip(a, b)) if hasattr(a, '__len__') else a+(b-a)*x
def camino(t, claves):
    """claves=[(seg, valor)]: interpola con entrada y salida suaves."""
    if t <= claves[0][0]: return claves[0][1]
    for (a, va), (b, vb) in zip(claves, claves[1:]):
        if t <= b: return mez(va, vb, ease((t-a)/(b-a)))
    return claves[-1][1]

def correr(cuadro, nombre, fin):
    """cuadro(t) mueve la escena. Uso: python x.py salida paso [cuadros|desde hasta]"""
    S = bpy.context.scene; out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    arg = sys.argv[2:] or ['todo']
    if arg[0] == 'ver': lista = [round(float(x)*FPS)+1 for x in arg[1:]]
    elif arg[0] == 'parte': k, n = int(arg[1]), int(arg[2]); lista = list(range(1, fin+1))[k::n]
    else: lista = list(range(1, fin+1))
    if os.environ.get('PCT'): S.render.resolution_percentage = int(os.environ['PCT'])
    if os.environ.get('SPP'): S.cycles.samples = int(os.environ['SPP'])
    S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGB'
    for fr in lista:
        p = f'{out}/{fr:04d}.png'
        if arg[0] != 'ver' and os.path.exists(p) and os.path.getsize(p) > 1000: continue
        t0 = time.time(); S.frame_set(fr); cuadro((fr-1)/FPS); S.render.filepath = p
        bpy.ops.render.render(write_still=True); print('CUADRO', nombre, fr, round(time.time()-t0, 1), flush=True)

# ------------------------------------------------------- utilería compartida
def sol(rumbo=-50, alto=32, e=5, color='#ffd9a8', ang=1.2):
    d = bpy.data.lights.new('sol', 'SUN'); d.energy = e; d.color = srgb(color)[:3]; d.angle = math.radians(ang)
    o = bpy.data.objects.new('sol', d); bpy.context.scene.collection.objects.link(o)
    a, b = math.radians(rumbo), math.radians(alto); v = Vector((math.cos(a)*math.cos(b), math.sin(a)*math.cos(b), math.sin(b)))
    o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); o['dir'] = v; return o
def caja(nombre, dim, material, loc=(0, 0, 0), bisel=0, seg=3):
    x, y, z = [q/2 for q in dim]
    v = [(a*x, b*y, c*z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = obj(nombre, malla(nombre, v, f), material, suave=bool(bisel), loc=loc)
    if bisel:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bisel; m.segments = seg; m.harden_normals = True
    return o
def ventana(luz_sol, centro=(0, 0, 0), dist=140, ancho=70, alto=80, col=2, fil=3, barra=5, hojas=True):
    """Marco que recorta el sol y deja la sombra de una ventana (con hojas) sobre la escena."""
    m = mat('marco', '#000000', 1); d = Vector(luz_sol['dir']); q = d.to_track_quat('Z', 'Y'); E = bpy.data.objects.new('vent', None)
    bpy.context.scene.collection.objects.link(E); E.location = Vector(centro)+d*dist; E.rotation_mode = 'QUATERNION'; E.rotation_quaternion = q
    P = []
    for i in range(col+1): P.append(((barra if 0 < i < col else 1, alto+2, .5), ((i/col-.5)*ancho, 0, 0)))
    for j in range(fil+1): P.append(((ancho+2, barra if 0 < j < fil else 1, .5), (0, (j/fil-.5)*alto, 0)))
    for sx in (-1, 1): P.append(((400, 1200, .5), (sx*(ancho/2+200), 0, 0))); P.append(((ancho, 400, .5), (0, sx*(alto/2+200), 0)))
    for dim, loc in P:
        o = caja('marco', dim, m, loc); o.parent = E; o.visible_camera = False; o.visible_glossy = False; o.visible_diffuse = False
    if hojas:
        r = random.Random(3)
        for k in range(16):
            n = 14; L = r.uniform(14, 24); W = L*.2
            v = []; f = []
            for i in range(n+1):
                s = i/n; w = W*math.sin(math.pi*s**.8)*.9; v += [(s*L, -w, 0), (s*L, w, 0)]
                if i: f.append((2*i-2, 2*i-1, 2*i+1, 2*i))
            o = obj('hoja', malla('hoja', v, f), m); o.parent = E
            o.location = (ancho*.5-r.uniform(0, 12), -alto*.5+r.uniform(0, 46), 30+r.uniform(0, 20)); o.rotation_euler = (0, 0, math.radians(r.uniform(95, 200)))
            o.visible_camera = o.visible_glossy = o.visible_diffuse = False
    return E
def sembrar(mallas, n, puntos, semilla=1, z=.2, planos=True):
    r = random.Random(semilla); out = []
    for i in range(n):
        o = bpy.data.objects.new('g', r.choice(mallas)); bpy.context.scene.collection.objects.link(o)
        x, y = puntos(r); o.location = (x, y, z); o.rotation_euler = ((r.choice([0, math.pi]) if planos else r.uniform(0, 6.3)), r.uniform(-.25, .25), r.uniform(0, 6.28)); out.append(o)
    return out
def granos(k=3, bajo=False, material=None):
    M = material or m_grano(); L = []
    for i in range(k):
        g = grano_malla(L=1.15+.08*i, W=.82-.03*i, semilla=i*5, **(dict(seg=28, anillos=18) if bajo else {})); g.materials.append(M); g.polygons.foreach_set('use_smooth', [True]*len(g.polygons)); L.append(g)
    return L
def vapor(loc, ancho=7, alto=13, n=3, fuerza=.5, semilla=0):
    """Vapor liviano: láminas translúcidas con ruido que sube. Llamar out(t) por cuadro."""
    M = bpy.data.materials.new('vapor'); M.use_nodes = True; nt = M.node_tree; nt.nodes.clear()
    N = lambda t, **k: nodo(M, t, **k); L = lambda a, b: nt.links.new(a, b)
    out = N('ShaderNodeOutputMaterial'); mix = N('ShaderNodeMixShader'); tr = N('ShaderNodeBsdfTransparent'); em = N('ShaderNodeEmission'); em.inputs[0].default_value = srgb('#fff6ea'); em.inputs[1].default_value = 1.1
    tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.1, 1, 1.0); no = N('ShaderNodeTexNoise', noise_dimensions='4D'); no.inputs['Scale'].default_value = 1.9; no.inputs['Detail'].default_value = 3; no.inputs['Distortion'].default_value = 1.1
    oi = N('ShaderNodeObjectInfo'); L(oi.outputs['Random'], no.inputs['W'])
    L(tc.outputs['UV'], mp.inputs[0]); L(mp.outputs[0], no.inputs['Vector'])
    r = N('ShaderNodeValToRGB'); r.color_ramp.elements[0].position = .5; r.color_ramp.elements[1].position = .78; L(no.outputs['Fac'], r.inputs[0])
    sx = N('ShaderNodeSeparateXYZ'); L(tc.outputs['UV'], sx.inputs[0])
    def m1(op, a, b=None):
        q = N('ShaderNodeMath', operation=op); 
        for k, z in enumerate((a, b)):
            if z is None: continue
            if isinstance(z, (int, float)): q.inputs[k].default_value = z
            else: L(z, q.inputs[k])
        return q.outputs[0]
    u, v = sx.outputs[0], sx.outputs[1]
    bu = m1('SINE', m1('MULTIPLY', u, math.pi)); bv = m1('MULTIPLY', m1('SINE', m1('MULTIPLY', m1('POWER', v, .55), math.pi)), 1)
    a = m1('MULTIPLY', m1('MULTIPLY', m1('POWER', bu, 2), bv), m1('MULTIPLY', r.outputs[0], fuerza))
    L(a, mix.inputs[0]); L(tr.outputs[0], mix.inputs[1]); L(em.outputs[0], mix.inputs[2]); L(mix.outputs[0], out.inputs[0])
    P = []
    for i in range(n):
        me = malla('vap', [(-ancho/2, 0, 0), (ancho/2, 0, 0), (ancho/2, 0, alto), (-ancho/2, 0, alto)], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
        for k, q in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[k].uv = q
        o = obj('vapor', me, M, suave=False, loc=(loc[0], loc[1]+(i-1)*.8, loc[2])); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; P.append(o)
    def paso(t):
        mp.inputs['Location'].default_value = (.05*math.sin(t*.8+semilla), -t*.42, 0); no.inputs['W'].default_value = t*.15
        c = bpy.context.scene.camera
        for o in P: d = c.location-o.location; o.rotation_euler = (0, 0, math.atan2(d.x, -d.y)*1.0)
    return paso
def superficie(R, material, anillos=60, seg=120, loc=(0, 0, 0)):
    """Líquido con altura por función: devuelve (obj, poner(fn(x,y)->z))."""
    o = disco('liq', R, material, anillos, seg, 0, 0, loc); n = len(o.data.vertices); co = np.empty(n*3, 'f'); o.data.vertices.foreach_get('co', co); co = co.reshape(-1, 3)
    X, Y = co[:, 0].copy(), co[:, 1].copy()
    def poner(fn): co[:, 2] = fn(X, Y); o.data.vertices.foreach_set('co', co.ravel()); o.data.update()
    return o, poner
def proyectar(p):
    from bpy_extras.object_utils import world_to_camera_view as w
    q = w(bpy.context.scene, bpy.context.scene.camera, Vector(p)); return [q.x, 1-q.y, q.z]

def m_vidrio_claro(tinte='#ffffff', fuerza=.55):
    """Vidrio fino que no lava lo que hay adentro: transparente + reflejo según el ángulo."""
    m = bpy.data.materials.new('vc'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); L = nt.links.new
    o = nodo(m, 'ShaderNodeOutputMaterial'); mx = nodo(m, 'ShaderNodeMixShader'); t = nodo(m, 'ShaderNodeBsdfTransparent'); t.inputs[0].default_value = srgb(tinte); g = nodo(m, 'ShaderNodeBsdfAnisotropic') if hasattr(bpy.types, 'ShaderNodeBsdfAnisotropic') else nodo(m, 'ShaderNodeBsdfGlossy')
    g.inputs['Roughness'].default_value = .04; w = nodo(m, 'ShaderNodeLayerWeight'); w.inputs[0].default_value = .22
    k = nodo(m, 'ShaderNodeMath', operation='MULTIPLY_ADD'); L(w.outputs['Facing'], k.inputs[0]); k.inputs[1].default_value = fuerza; k.inputs[2].default_value = .03
    L(k.outputs[0], mx.inputs[0]); L(t.outputs[0], mx.inputs[1]); L(g.outputs[0], mx.inputs[2]); L(mx.outputs[0], o.inputs[0]); return m
