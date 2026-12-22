"""Recortes 3D con fondo transparente para los reels de Remotion (granos, cápsula y vasos que se llenan).
python recortes.py <grano|capsula|espresso|largo|cortado|capuchino|latte|leche|frasco> <carpeta> [cuadros] [solo_cuadro]"""
import re, inspect
from kit3d import *
import kit3d
que, sal = sys.argv[1:3]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 24; solo = int(sys.argv[4]) if len(sys.argv) > 4 else None
os.makedirs(sal, exist_ok=True)
S = escena(20, 100, N, mundo='#ffffff', fuerza=.75, vista='Standard', look='None')
S.render.film_transparent = True; S.render.image_settings.file_format = 'PNG'; S.render.image_settings.color_mode = 'RGBA'
S.render.threads_mode = 'FIXED'; S.render.threads = 2
C = camara(85)
def render(i): S.render.filepath = f'{sal}/{que}-{i:02d}.png'; bpy.ops.render.render(write_still=True)
if que in ('grano', 'capsula'):
    S.render.resolution_x = S.render.resolution_y = 320
    luz((-6, -7, 8), e=900, tam=5); luz((7, -3, 2), e=260, tam=5, color='#fff0dd'); luz((0, 7, 5), e=500, tam=4)
    S.world.node_tree.nodes['Background'].inputs[1].default_value = .35
    if que == 'grano': o = obj('g', granos(1)[0]); o.scale = (1.5,)*3; d = 5.0
    else:
        M = m_metal('#c9a24a', .28); M2 = m_metal('#e6e6e8', .25)
        o = torno('cap', [(0, -1.25), (.62, -1.25), (.72, -1.15), (1.02, .55), (1.08, .62), (1.32, .64), (1.36, .69), (1.32, .74), (0, .74)], 96, M); d = 9
    C.location = (0, -d, 0); mirar(C, (0, 0, 0))
    for i in range(N):
        if solo is not None and i != solo: continue
        a = 2*math.pi*i/N; o.rotation_euler = (a, .5+.35*math.sin(a), a if que == 'grano' else .5*math.sin(a)); render(i)
    sys.exit()

# ---- vaso: una sola forma para todas las bebidas, cambia lo que tiene adentro
S.render.resolution_x, S.render.resolution_y = 640, 800
R, H, e, B = 3.5, 7.6, .20, .75
rx = lambda z: R*(.70+.30*(max(0, min(1, z/H)))**.75)
VI = m_vidrio_claro('#ffffff', .42)
ext = [(0, 0), (rx(0)*.9, 0), (rx(0), .16)]+[(rx(z), z) for z in np.linspace(.4, H, 26)]
inn = [(R-e*.5, H+.07)]+[(rx(z)-e, z) for z in np.linspace(H, B, 26)]+[(0, B)]
torno('vaso', ext+inn, 128, VI).visible_shadow = False
def brillo(m, r, f):     # un poco de luz propia: el café no se ve gris detrás del vidrio
    une(m, r.outputs[0], bsdf(m).inputs['Emission Color']); bsdf(m).inputs['Emission Strength'].default_value = f
CAF, CLA = '#45200e', '#c08a57'
def capas_m(paradas):
    """color por altura absoluta (cm) con bordes apenas ondulados"""
    m = mat('capas', '#ffffff', .22, capa=.5, capa_rug=.08, sss=.04); tc = nodo(m, 'ShaderNodeTexCoord'); n = nodo(m, 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value = .5; n.inputs['Detail'].default_value = 5
    une(m, tc.outputs['Object'], n.inputs['Vector']); s = nodo(m, 'ShaderNodeSeparateXYZ'); une(m, tc.outputs['Object'], s.inputs[0])
    k = nodo(m, 'ShaderNodeMath', operation='MULTIPLY_ADD'); une(m, n.outputs['Fac'], k.inputs[0]); k.inputs[1].default_value = .7; k.inputs[2].default_value = -.35
    q = nodo(m, 'ShaderNodeMath', operation='ADD'); une(m, s.outputs[2], q.inputs[0]); une(m, k.outputs[0], q.inputs[1])
    v = nodo(m, 'ShaderNodeMath', operation='DIVIDE'); une(m, q.outputs[0], v.inputs[0]); v.inputs[1].default_value = H
    r = rampa(m, v.outputs[0], [(z/H, c) for z, c in paradas]); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); brillo(m, r, .45); return m
def espuma_m():
    m = mat('espuma', '#fbf4e8', .8, sss=.3); v = nodo(m, 'ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 5; tc = nodo(m, 'ShaderNodeTexCoord'); une(m, tc.outputs['Object'], v.inputs['Vector'])
    r = rampa(m, v.outputs[0], [(0, '#e6d3b6'), (.25, '#f7ecd9'), (.5, '#fffaf0')]); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); relieve(m, v.outputs[0], .35, .06); brillo(m, r, .3); return m
def crema_m():
    m = mat('crema', '#b87a3d', .5, sss=.1); n = ruido(m, 1.6, 8, .65, 1.5); r = rampa(m, n.outputs['Fac'], [(.32, '#8f5526'), (.5, '#bd8043'), (.68, '#dba768')]); une(m, r.outputs[0], bsdf(m).inputs['Base Color']); brillo(m, r, .4); return m
# bebida: (altura del líquido, [(z, color)], alto de lo que flota, material de lo que flota, cuánto sobresale)
DEF = {
 'espresso': (2.7, [(0, '#3a1809'), (2.4, '#54270f')], .42, crema_m, 0),
 'largo':    (6.0, [(0, '#45200e'), (5.0, '#673417'), (6.0, '#7a4020')], .34, crema_m, 0),
 'cortado':  (4.5, [(0, CAF), (2.7, '#5a2c14'), (3.3, '#a26a3e'), (4.5, CLA)], .45, espuma_m, 0),
 'capuchino':(4.7, [(0, CAF), (2.1, '#5a2c14'), (2.9, '#a8703f'), (4.7, '#c89564')], 2.75, espuma_m, .75),
 'leche':    (3.7, [(0, '#f3e8d6'), (7, '#fbf3e6')], 3.6, espuma_m, .7),   # leche que se espuma con vapor
 'frasco':   (0, [(0, CAF), (7, CAF)], 0, crema_m, 0),                      # granos que caen (cuerpos rígidos)
 'latte':    (6.5, [(0, '#e9cfa9'), (2.6, '#dcb88a'), (3.7, '#a56c3d'), (4.9, '#9a6236'), (6.5, '#cfa273')], .85, espuma_m, .15),
}
LV, CP, FL, MF, DO = DEF[que]; LECHE = MF is espuma_m; ML = capas_m(CP); MF = MF()
luz((-13, -13, 15), (0, 0, 4), 1500, 5, tam_y=16); luz((15, -7, 9), (0, 0, 4), 650, 4, '#fff2e2', tam_y=16); luz((0, 15, 12), (0, 0, 4), 900, 12)
C.location = (0, -27, 10.6); mirar(C, (0, 0, 4.0)); S.world.node_tree.nodes['Background'].inputs[1].default_value = .42
if que == 'frasco':
    # paredes invisibles altas para que ningún grano se escape
    P = [(0, B-1.5), (R+3, B-1.5), (R+3, 90)]+[(rx(z)-e-.03, z) for z in np.r_[[90], np.linspace(H, B, 20)]]+[(0, B)]
    col = torno('col', P, 64, None); col.hide_render = True
    bpy.ops.rigidbody.world_add(); W = S.rigidbody_world; W.substeps_per_frame = 10; W.solver_iterations = 20; S.gravity = (0, 0, -60); W.point_cache.frame_end = 200
    def rb(o, tipo, forma):
        bpy.context.view_layer.objects.active = o
        for x in bpy.context.selected_objects: x.select_set(False)
        o.select_set(True); bpy.ops.rigidbody.object_add(type=tipo); o.rigid_body.collision_shape = forma; o.rigid_body.friction = .6; o.rigid_body.restitution = .05; o.rigid_body.use_margin = True; o.rigid_body.collision_margin = .01
    rb(col, 'PASSIVE', 'MESH'); G = granos(3); random.seed(4)
    for n in range(60):
        g = bpy.data.objects.new(f'g{n}', G[n % len(G)]); S.collection.objects.link(g); g.scale = (.78,)*3
        a = random.random()*6.28; q = 2.0*random.random()**.5; g.location = (q*math.cos(a), q*math.sin(a), 9+n*2.1); g.rotation_euler = [random.random()*6.28 for _ in range(3)]
        rb(g, 'ACTIVE', 'CONVEX_HULL')
    for i in range(N):
        S.frame_set(i+1); render(i) if solo in (None, i) else None
    sys.exit()
LAST = []
for i in range(N):
    if solo is not None and i != solo: continue
    for o in LAST: bpy.data.objects.remove(o, do_unlink=True)
    LAST = []; g = i/(N-1)
    if g > 0 or que == 'leche':
        zl = B+(LV-B)*min(1, g/.78 if LECHE else g) if que != 'leche' else B+(LV-B)*(1-.12*g); fl = FL*(min(1, g*5) if not LECHE else max(0, (g-.6)/.4) if que != 'leche' else g)
        r = lambda z: rx(z)-e*1.04
        LAST.append(torno('liq', [(0, B+.01)]+[(r(z), z) for z in np.linspace(B+.01, zl, 24)]+[(0, zl)], 128, ML))
        if fl > .01:
            zt = zl+fl; P = [(0, zl+.001)]+[(r(min(H, z)), z) for z in np.linspace(zl+.001, min(zt, H-.02), 12)]
            dm = DO*(fl/FL); P += [(r(min(H, zt))*math.cos(a), min(zt, H-.02)+dm*math.sin(a)+.05*math.sin(a)) for a in np.linspace(.08, math.pi/2-.02, 14)]+[(0, min(zt, H-.02)+dm+.05)]
            LAST.append(torno('flota', P, 128, MF))
    render(i)
