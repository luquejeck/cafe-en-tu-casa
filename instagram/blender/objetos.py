"""Objetos 3D grandes con fondo transparente para los reels (22/12).
python objetos.py <rompe|pila|capsulag|pantalla|pison|n1> <carpeta> [solo_cuadro]"""
from kit3d import *
que, sal = sys.argv[1:3]; solo = int(sys.argv[3]) if len(sys.argv) > 3 else None
os.makedirs(sal, exist_ok=True); rg = np.random.default_rng(5)
S = escena(20, 100, 60, mundo='#ffffff', fuerza=.45, vista='Standard', look='None')
S.render.film_transparent = True; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'; S.render.threads_mode = 'FIXED'; S.render.threads = 2
def tam(x, y): S.render.resolution_x, S.render.resolution_y = x, y
def render(i):
    S.render.filepath = f'{sal}/{que}-{i:02d}.png'; bpy.ops.render.render(write_still=True)
C = camara(85)
def luces(e=1): luz((-6, -8, 9), e=1100*e, tam=6); luz((8, -4, 3), e=380*e, tam=6, color='#fff0dd'); luz((0, 8, 6), e=700*e, tam=5)
# ---- café molido: miles de migas irregulares en una sola malla
ico = bpy.data.meshes.new('i'); import bmesh; b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); b.to_mesh(ico); b.free()
IV = np.array([v.co[:] for v in ico.vertices]); IF = np.array([p.vertices[:] for p in ico.polygons])
def migas(n):
    v = IV[None]*rg.uniform(.65, 1.3, (n, len(IV), 1)); q = rg.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1)[:, None]; w, x, y, z = q.T
    M = np.stack([1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w), 2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w), 2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)], -1).reshape(n, 3, 3)
    return np.einsum('nij,nkj->nki', M, v*rg.uniform(.6, 1.1, (n, 1, 3)))
def m_molido():
    m = mat('molido', '#5a3018', .7); g = nodo(m, 'ShaderNodeNewGeometry'); r = rampa(m, g.outputs['Random Per Island'], [(0, '#2f1509'), (.5, '#5b2f16'), (1, '#8a5228')]); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); return m
MM = m_molido()
def nube(v, p, s):
    n = len(p); V = (v*s[:, None, None]+p[:, None]).reshape(-1, 3); F = (IF[None]+np.arange(n)[:, None, None]*len(IV)).reshape(-1, 3)
    return obj('migas', malla('migas', V, F), MM, suave=False)
def monton(n, Rm, Hm):
    r = Rm*np.sqrt(rg.random(n)); a = rg.random(n)*2*np.pi; h = Hm*np.clip(1-r/Rm, 0, 1)**1.15
    return np.stack([r*np.cos(a), r*np.sin(a), h*(1-rg.random(n)**3*.25)+.02], -1)

if que == 'rompe':       # 0-23 el grano da una vuelta; 24-63 se deshace y cae en un montón
    tam(720, 960); luces(2.2); C.location = (0, -26, 5.5); mirar(C, (0, 0, 3.1))
    g = obj('g', granos(1)[0]); K = 3.2; g.scale = (K,)*3; Z = 6.6; g.location = (0, 0, Z)
    def pose(i): a = 2*math.pi*i/24; g.rotation_euler = (a+1.75, .5+.3*math.sin(a), .35*math.sin(a))
    pose(24); bpy.context.view_layer.update(); mw = np.array(g.matrix_world)
    n = 11000; vs = np.array([v.co[:] for v in g.data.vertices]); lo, hi = vs.min(0), vs.max(0); c0, h0 = (lo+hi)/2, (hi-lo)/2
    u = rg.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; u *= rg.random((n, 1))**(1/6)*.97
    p0 = (np.c_[u*h0+c0, np.ones(n)] @ mw.T)[:, :3]; tg = monton(n, 2.9, 1.7); tg = tg[np.argsort(tg[:, 2])]
    t0 = (p0[:, 2]-p0[:, 2].min())/np.ptp(p0[:, 2])*13+rg.uniform(0, 5, n); o = np.argsort(t0); p0, t0 = p0[o], t0[o]; v = migas(n); s = rg.uniform(.035, .10, n); cv = rg.normal(0, .55, (n, 2)); L = None
    for i in range(64):
        if i < 24: pose(i)
        else:
            if L: bpy.data.objects.remove(L, do_unlink=True)
            g.hide_render = True; t = np.maximum(0, i-24-t0); z = p0[:, 2]-.022*t*t; k = np.clip((p0[:, 2]-z)/(p0[:, 2]-tg[:, 2]), 0, 1); e = k**.8
            xy = p0[:, :2]*(1-e)[:, None]+tg[:, :2]*e[:, None]+cv*np.sin(np.pi*k)[:, None]; L = nube(v, np.c_[xy, np.maximum(z, tg[:, 2])], s)
        if solo is None or i == solo: render(i)
elif que == 'pila':      # 13 moliendas, de más fina a más gruesa
    tam(800, 520); luces(1.6); C.location = (0, -22, 7.5); mirar(C, (0, 0, .75)); L = []
    for i in range(13):
        if solo is not None and i != solo: continue
        for x in L: bpy.data.objects.remove(x, do_unlink=True)
        s = .045*(8.2**(i/12)); n = int(min(26000, 95/s**2/2)); r = 3.6
        nuc = torno('nuc', [(0, 0), (r*.93, 0)]+[(r*.93*(1-k), max(0, 2.0*k**1.15-s*.9)) for k in np.linspace(.02, 1, 20)], 64, MM); L = [nuc, nube(migas(n), monton(n, r, 2.05), rg.uniform(.7, 1.2, n)*s)]; render(i)
elif que == 'capsulag':
    tam(800, 800); luces(1.2); S.world.node_tree.nodes['Background'].inputs[1].default_value = .5; C.location = (0, -10.5, 0); mirar(C, (0, 0, 0))
    M = m_metal('#c9a24a', .3); o = torno('cap', [(0, -1.25), (.62, -1.25), (.72, -1.15), (1.02, .55), (1.08, .62), (1.32, .64), (1.36, .69), (1.32, .74), (0, .74)], 128, M)
    for i in range(36):
        if solo is None or i == solo: a = 2*math.pi*i/36; o.rotation_euler = (-.55+.35*math.sin(a), .35*math.cos(a), a); render(i)
elif que == 'pantalla':
    tam(720, 800); luces(1.5); C.location = (0, -16, 0); mirar(C, (0, 0, 0)); e = bpy.data.objects.new('e', None); S.collection.objects.link(e)
    P = [caja('marco', (3.6, .42, 4.9), mat('marco', '#d9dbdc', .25, capa=.5), (0, 0, 0), .2, 6), caja('vid', (3.2, .1, 4.45), mat('vid', '#eef3e4', .12, capa=1, emi=.35), (0, -.19, 0), .04, 3)]
    cols = ['#5B6E32', '#c58a4c', '#9fb46b', '#3A481D', '#e0a35a', '#7f9450', '#b9c99a', '#8a5228', '#5B6E32']
    for j, cc in enumerate(cols): P.append(caja(f'ic{j}', (.78, .1, .78), mat(f'ic{j}', cc, .3, emi=.2), ((j % 3-1)*1.0, -.25, .95-(j//3)*1.05), .05, 3))
    P.append(caja('bar', (2.7, .1, .28), mat('bar', '#c9d3b4', .3), (0, -.25, 1.8), .05, 3))
    for x in P: x.parent = e
    for i in range(36):
        if solo is None or i == solo: a = 2*math.pi*i/36; e.rotation_euler = (.12*math.sin(a+1), .08*math.cos(a), .62*math.sin(a)); render(i)
elif que == 'pison':     # el pisón que usan los baristas
    tam(720, 800); luces(1.4); C.location = (0, -17, 0); mirar(C, (0, 0, 0)); e = bpy.data.objects.new('e', None); S.collection.objects.link(e)
    a = torno('base', [(0, -2.3), (1.42, -2.3), (1.46, -2.25), (1.46, -1.75), (1.38, -1.66), (.62, -1.35), (.5, -1.1), (.5, -.8), (0, -.8)], 128, m_metal('#d5d6d8', .2))
    q = torno('mango', curva_suave([(0, -.82), (.52, -.82), (.62, -.5), (.55, 0), (.72, .8), (.95, 1.5), (.86, 2.05), (.45, 2.3), (0, 2.34)], 8), 96, m_madera())
    for x in (a, q): x.parent = e
    for i in range(36):
        if solo is None or i == solo: k = 2*math.pi*i/36; e.rotation_euler = (.35+.12*math.sin(k), .42+.12*math.cos(k), k); render(i)
elif que == 'n1':
    tam(1000, 760); luces(1.5); C.location = (0, -15, 1.2); mirar(C, (0, 0, 0)); c = bpy.data.curves.new('n1', 'FONT'); c.body = 'N°1'
    f = os.environ.get('FUENTE'); 
    if f: c.font = bpy.data.fonts.load(f)
    c.size = 3.1; c.extrude = .42; c.bevel_depth = .07; c.bevel_resolution = 5; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.space_character = .95
    o = bpy.data.objects.new('n1', c); S.collection.objects.link(o); c.materials.append(mat('oliva', '#6d8439', .22, capa=.8, capa_rug=.06)); e = bpy.data.objects.new('e', None); S.collection.objects.link(e); o.parent = e; o.rotation_euler = (math.pi/2, 0, 0)
    for i in range(48):
        if solo is None or i == solo: a = 2*math.pi*i/48; e.rotation_euler = (.06*math.cos(a), 0, .5*math.sin(a)); render(i)
