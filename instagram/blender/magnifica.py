"""La Magnifica S en 3D (24 x 44 x 36 cm), modelada con las medidas del catálogo y las proporciones de las fotos.
1 unidad = 1 cm; el frente mira a -y; la base está en z=0. from magnifica import maquina → devuelve un vacío del que cuelga todo."""
from kit3d import *
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter, minimum_filter
AQUI = os.path.dirname(os.path.abspath(__file__)); FOTOS = AQUI+'/../fotos/producto/'
PX, CX, Y0, Z0 = 45.4, 1100, 889, 22.5          # foto de frente: píxeles por cm, centro, y del borde inferior del panel y su altura
def imagen(nombre, a):                          # a: (alto, ancho) 0..1 → imagen de Blender
    h, w = a.shape; im = bpy.data.images.new(nombre, w, h, alpha=False, float_buffer=True); im.colorspace_settings.name = 'Non-Color'
    p = np.ones((h, w, 4), np.float32); p[..., :3] = a[::-1, :, None]; im.pixels.foreach_set(p.ravel()); im.pack(); return im
def letra(t): return ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', t)
def serigrafia():
    """los dibujitos blancos del panel, sacados de la foto"""
    l = np.asarray(Image.open(FOTOS+'frente.webp').convert('L'), float)/255; r = np.clip((l-gaussian_filter(l, 13))*3.6-.28, 0, 1); m = np.zeros_like(r)
    f = lambda x0, y0, x1, y1: (slice(int(100+y0*1.074), int(100+y1*1.074)), slice(int(521+x0*1.074), int(521+x1*1.074)))
    for c in [(272, 488, 321, 712), (411, 494, 440, 536), (410, 558, 447, 583), (598, 630, 634, 658), (430, 628, 478, 656), (472, 674, 508, 712), (564, 674, 592, 712), (759, 488, 800, 712), (830, 392, 992, 456)]: m[f(*c)] = 1
    yy, xx = np.mgrid[:2200, :2200]; d = np.hypot(xx-(521+537*1.074), yy-(100+577*1.074))/1.074; m[(d > 92) & (d < 113) & (yy < 100+640*1.074)] = 1
    # al doble de tamaño; el nombre sale de la otra foto (más nítida) y MIN / MAX se escriben de nuevo
    r = np.asarray(Image.fromarray((r*m*255).astype('uint8')).resize((4400, 4400), Image.LANCZOS), float)/255
    X = lambda d: int(2*(521+d*1.074)); Y = lambda d: int(2*(100+d*1.074)); r[Y(385):Y(462), X(822):X(1004)] = 0
    n = Image.open(FOTOS+'lado.webp').convert('L').crop((1306, 440, 1532, 524)).resize((X(1000)-X(828), Y(460)-Y(388)), Image.LANCZOS); n = np.asarray(n, float)/255; r[Y(388):Y(388)+n.shape[0], X(828):X(828)+n.shape[1]] = np.clip((n-gaussian_filter(minimum_filter(n, 25), 10)-.10)*3, 0, 1)
    im = Image.fromarray((np.clip(r, 0, 1)*255).astype('uint8')); d = ImageDraw.Draw(im); f = letra(42)
    for t, x, y in (('MIN', 429, 571), ('MAX', 622, 650)): d.rectangle((X(x-17), Y(y-13), X(x+17), Y(y+13)), fill=0); d.text((X(x), Y(y)), t, font=f, fill=235, anchor='mm')
    return imagen('serigrafia', np.asarray(im, float)/255)
def logo():
    l = np.asarray(Image.open(FOTOS+'lado.webp').convert('L').crop((868, 842, 1102, 924)).resize((936, 328), Image.LANCZOS), float)/255
    m = Image.new('L', (936, 328), 0); q = l > .62; ys, xs = np.where(q); c = (int(np.percentile(xs, .3))-6, int(np.percentile(ys, .3))-6, int(np.percentile(xs, 99.7))+6, int(np.percentile(ys, 99.7))+6)
    ImageDraw.Draw(m).rounded_rectangle(c, radius=(c[3]-c[1])//2, fill=255)      # afuera del óvalo, nada
    return imagen('logo', np.clip((l-.45)*2.6, 0, 1)*np.asarray(m, float)/255)
def m_negro(n='negro', c='#08080a', r=.16): return mat(n, c, r, capa=1, capa_rug=.05)
def con_dibujo(m, im, uv):
    """uv(nodo separador) → pone el dibujo blanco sobre el negro"""
    t = nodo(m, 'ShaderNodeTexImage'); t.image = im; t.extension = 'CLIP'; une(m, uv, t.inputs[0]); x = nodo(m, 'ShaderNodeMix', data_type='RGBA')
    x.inputs[6].default_value = bsdf(m).inputs['Base Color'].default_value; x.inputs[7].default_value = srgb('#e9eaec'); une(m, t.outputs[0], x.inputs[0]); une(m, x.outputs[2], bsdf(m).inputs['Base Color'])
    une(m, t.outputs[0], bsdf(m).inputs['Emission Strength']); bsdf(m).inputs['Emission Color'].default_value = srgb('#9a9b9d'); return m
def prisma(nombre, plan, z0, z1, material, bisel=.25, seg=4):
    n = len(plan); v = [(x, y, z0) for x, y in plan]+[(x, y, z1) for x, y in plan]
    f = [list(range(n))[::-1], list(range(n, 2*n))]+[[i, (i+1) % n, (i+1) % n+n, i+n] for i in range(n)]
    o = obj(nombre, malla(nombre, v, f), material); 
    if bisel: b = o.modifiers.new('b', 'BEVEL'); b.width = bisel; b.segments = seg; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.keep_sharp = True
    return o
def planta(W, yc, yl, yb, n=28, r=0):
    """contorno visto de arriba: frente curvo (yc al centro, yl en las puntas), laterales rectos hasta yb"""
    xs = np.linspace(-W, W, n); return [(x, yl+(yc-yl)*(1-(x/W)**2)) for x in xs]+[(W, yb-r), (W-r, yb), (-W+r, yb), (-W, yb-r)]
def cil(nombre, r, h, material, loc, rot=(0, 0, 0), b=.08, seg=96):
    return_o = torno(nombre, [(0, 0), (r-b, 0), (r-b*.3, b*.3), (r, b), (r, h-b), (r-b*.3, h-b*.3), (r-b, h), (0, h)], seg, material); return_o.location = loc; return_o.rotation_euler = rot; return return_o
FR = (math.pi/2, 0, 0)                          # acuesta un torno para que mire al frente (-y)
yp = lambda x: -9.8-2.7*(1-(x/12)**2)           # curva del panel
VR, VH = 3.0, 7.4
rx = lambda k: VR*(.62+.38*(max(0, k)**.6))
def vidrio(x, y, z):
    K = np.linspace(0, 1, 24); g = torno('vaso', [(0, 0), (rx(0)*.9, 0)]+[(rx(k), .1+k*VH) for k in K]+[(rx(k)-.16, .1+k*VH) for k in K[::-1] if k*VH > .6]+[(0, .7)], 96, m_vidrio_claro('#ffffff', .5)); g.visible_shadow = False; g.location = (x, y, z); return g
_M = {}
def cafe(x, y, z, nivel=1):
    """café y crema de un vaso; nivel 0..1"""
    if not _M: _M.update(c=mat('cafev', '#2a1006', .2, capa=.5, emi=.12), k=mat('cremav', '#b9783c', .5, emi=.25))
    h = max(.05, 3.7*nivel); q = np.linspace(.09, (.7+h)/VH, 14); a = torno('cafe', [(0, .72)]+[(rx(k)-.2, .1+k*VH) for k in q]+[(0, .1+q[-1]*VH)], 96, _M['c'])
    e = .10*min(1, .25+nivel); q2 = np.linspace(q[-1], q[-1]+e, 6); b = torno('crema', [(0, .1+q2[0]*VH)]+[(rx(k)-.2, .1+k*VH) for k in q2]+[(0, .1+q2[-1]*VH)], 96, _M['k'])
    for o in (a, b): o.location = (x, y, z)
    return [a, b], z+.1+q2[-1]*VH
VASOS = [(-3.1, -12.7, 4.35), (3.1, -12.7, 4.35)]
def maquina(vasos=True, lleno=True):
    N, NM, CR, PL = m_negro(), mat('lateral', '#1c1c1f', .36, capa=.4, capa_rug=.25), m_metal('#dcdde0', .13), mat('boton', '#eceded', .3, metal=.15, capa=.4, emi=.16)
    hueco = mat('hueco', '#010101', .6); P = []; A = lambda *o: P.extend(o)
    # cuerpo
    A(prisma('cuerpo', planta(11.9, -9.2, -9.0, 22, r=1.5), 4.0, 22.6, N, .35), prisma('cuerpo2', planta(12, -9.3, -9.2, 22, r=1.5), 22.5, 32.8, NM, .3))
    A(prisma('pie', planta(11.6, -8, -8, 19, r=1), .0, 4.2, NM, .3))
    # cabezal curvo con el panel
    H = m_negro('cabezal'); tc = nodo(H, 'ShaderNodeTexCoord'); s = nodo(H, 'ShaderNodeSeparateXYZ'); une(H, tc.outputs['Object'], s.inputs[0]); c = nodo(H, 'ShaderNodeCombineXYZ')
    for k, (a, b) in enumerate([(PX/2200, CX/2200), (PX/2200, 1-(Y0+PX*Z0)/2200)]):
        q = nodo(H, 'ShaderNodeMath', operation='MULTIPLY_ADD'); une(H, s.outputs[k*2], q.inputs[0]); q.inputs[1].default_value = a; q.inputs[2].default_value = b; une(H, q.outputs[0], c.inputs[k])
    con_dibujo(H, serigrafia(), c.outputs[0]); A(prisma('cabezal', planta(12.05, -12.5, -9.8, -6, n=60), 22.5, 32.8, H, .28, 5))
    for x in (-6.45, 6.45): A(caja('junta', (.07, .1, 10.0), hueco, (x, yp(x)+.02, 27.6)))
    xs = np.linspace(-6.4, 6.4, 30); A(tubo('junta2', [(x, yp(x)+.0, 29.55) for x in xs], .035, hueco))
    # perilla y botones
    zk = 26.25; A(cil('aro', 2.05, .5, mat('aro', '#050505', .3), (0, -12.35, zk), FR), cil('perilla', 1.82, 1.15, m_metal('#e4e5e7', .2), (0, -12.4, zk), FR, .14))
    for sx in (-1, 1):
        o = torno('granito', [(0, 0), (.36, 0), (.36, .03), (0, .03)], 32, hueco); o.scale = (.62, 1.1, 1); o.location = (sx*.3, -13.545, zk); o.rotation_euler = (math.pi/2, -.5, 0); A(o)
    for x in (-4.3, 4.25):
        for z in (27.8, 25.82, 23.85): o = caja('boton', (1.42, .7, 1.42), PL, (x, yp(x)-.05, z), .16, 4); o.rotation_euler = (0, 0, .45*x/12*.98); o.name = f'tecla{int(x > 0)}{int(28-z)//2}'; A(o)
    A(cil('chico', .32, .25, mat('goma', '#111111', .5), (0, -12.4, 23.7), FR))
    # llave de vapor
    A(cil('llave', .62, 1.2, CR, (-10.1, yp(10.1)+.2, 29.9), FR, .2), tubo('palanca', [(-10.1, yp(10.1)-.75, 29.9), (-10.1, yp(10.1)-.95, 30.8), (-10.1, yp(10.1)-.8, 31.8)], .3, CR))
    # pico con el logo y dos salidas
    A(prisma('pico', [(x, -12.9+.35*(x/4.4)**2) for x in np.linspace(-4.4, 4.4, 24)]+[(4.4, -8), (-4.4, -8)], 20.25, 22.45, m_negro('pico'), .22))
    L = m_negro('logo'); uv = nodo(L, 'ShaderNodeTexCoord'); con_dibujo(L, logo(), uv.outputs['UV'])
    xs = np.linspace(-2.65, 2.65, 13); v = [(x, -12.93+.35*(x/4.4)**2, z) for z in (20.42, 22.28) for x in xs]; me = malla('logo', v, [[i, i+1, i+14, i+13] for i in range(12)]); u = me.uv_layers.new(name='uv')
    for l in me.loops: u.data[l.index].uv = ((v[l.vertex_index][0]+2.65)/5.3, float(v[l.vertex_index][2] > 21))
    A(obj('logo', me, L))
    for x in (-1.95, 1.95):
        A(cil('salida', .68, 7.6, CR, (x, -11.4, 12.9), b=.12), cil('boquilla', .42, 1.0, CR, (x, -11.4, 12.1), b=.1))
    A(caja('puente', (3.4, .9, .45), CR, (0, -11.4, 13.5), .15, 4), caja('fondo', (2.8, 1.2, 7), N, (0, -9.8, 16.9), .2))
    # vaporizador
    A(tubo('codo', [(-10.2, -9, 21.3), (-10.2, -10.4, 21.4), (-10.2, -11.1, 20.6), (-10.2, -11.1, 19.4)], .33, CR), torno('grip', curva_suave([(0, 17.2), (.75, 17.2), (.8, 18), (.62, 19.0), (.72, 19.8), (.45, 20.1), (0, 20.1)], 6), 64, mat('gr', '#0b0b0c', .45)), cil('vapo', .8, 6.4, CR, (-10.2, -11.1, 10.9), b=.12)); P[-2].location = (-10.2, -11.1, 0)
    # bandeja
    fr = lambda x, d=0: -19.7-2.3*(1-(x/12.3)**2)-d
    xs = np.linspace(-12.1, 12.1, 60); onda = lambda x: .55*math.exp(-(x/2.6)**2); A(prisma('bandeja', [(x, fr(x)+onda(x)) for x in xs]+[(12.1, -8), (-12.1, -8)], .0, 4.0, N, .2))
    xs = np.linspace(-12.45, 12.45, 60); T = mat('rejilla', '#1a1b1d', .2, metal=.7, capa=1); bo = [(x, fr(x, .25)) for x in xs]; A(prisma('rejilla', bo+[(12.1, -9), (-12.1, -9)], 4.0, 4.32, T, .06, 2), tubo('filo', [(12.2, -10, 4.2)]+[(x, y, 4.2) for x, y in bo[::-1]]+[(-12.2, -10, 4.2)], .2, CR))
    for x in np.arange(-10, 10.1, 2.5):
        for j, y in enumerate(np.arange(-18.3, -10, 1.9)):
            if not (x < -8 and j in (0, 1)): A(cil('ag', .2, .02, hueco, (x, y-.9*(1-(x/12)**2), 4.32), b=.004, seg=20))
    A(cil('flot', .95, .02, hueco, (-10, -17.6, 4.33), b=.004, seg=48))
    # techo: rejilla de aire, tolva y tapa
    A(prisma('techo', planta(11.2, -9.6, -8.3, 20, r=1), 32.7, 33.5, mat('techo', '#0a0a0b', .4), .15)); A(prisma('pestaña', planta(5.6, -12.2, -11.4, -9), 32.75, 33.15, N, .12))
    for x in np.linspace(-9.6, 9.6, 9):
        for k in range(3): A(caja('ranura', (.55, .16, .1), mat('ra', '#3a3b3e', .4), (x, -8.6+k*.45+.12*(x/9)**2, 33.52), .03, 2))
    A(prisma('tolva', planta(10.0, -7.6, -6.9, 19, r=1), 33.4, 35.1, N, .2), prisma('tapa', planta(10.7, -8.3, -7.4, 19.6, r=1.2), 35.0, 36.0, mat('tapa', '#1b1b1e', .3, capa=.5, capa_rug=.2), .4, 5), caja('tirador', (6.4, 2.2, .08), mat('ti', '#0c0c0d', .3), (0, -4.6, 36.0), .03))
    # laterales: junta, ranuras de aire y tapa del agua
    for sx in (-1, 1):
        A(tubo('jl', [(sx*11.98, -8.8, 22.55), (sx*11.98, 20, 22.55)], .05, hueco))
        for k in range(16): A(caja('aire', (.12, .28, 4.6), hueco, (sx*12.0, 7+k*.75, 28.6), .03, 2))
    A(tubo('agua', [(11.93, -6.4, 5), (11.93, -6.4, 22)], .05, hueco), caja('visor', (.1, .7, 9), mat('vis', '#26282c', .1, capa=1), (11.9, -3.4, 13), .04))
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
    panel((-85, -75, 45), (0, -5, 18), 60, 130, 5.5); panel((95, -45, 40), (0, 0, 18), 45, 130, 4.2); panel((120, 45, 60), (10, 8, 18), 90, 110, 3.6); panel((-120, 45, 60), (-10, 8, 18), 90, 110, 3); panel((0, -20, 110), (0, -4, 20), 110, 80, 4.5); panel((0, 90, 60), (0, 0, 24), 120, 60, 5); panel((35, -170, 75), (0, 0, 20), 50, 40, 2.2); panel((-38, -210, 8), (0, 0, 18), 90, 130, .75)
    return S
if __name__ == '__main__':      # python magnifica.py salida.png ángulo [escala]
    S = estudio(24); S.render.resolution_percentage = int(sys.argv[3]) if len(sys.argv) > 3 else 60; m = maquina(); m.rotation_euler[2] = math.radians(float(sys.argv[2]))
    C = camara(80); C.location = (0, -140, 34); mirar(C, (0, 0, 16.5)); S.render.filepath = os.path.abspath(sys.argv[1]); bpy.ops.render.render(write_still=True)
