"""Vaso de iced latte en tres pasos (hielo, leche, espresso), con fondo transparente. python helado.py <carpeta> <1|2|3>"""
import sys, os
sal, paso = sys.argv[1], int(sys.argv[2]); sys.argv = ['x', 'latte', sal, '24']
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'recortes.py')).read().split('LAST = []')[0]
exec(src)
S.cycles.samples = 48; S.render.resolution_x, S.render.resolution_y = 960, 1200; S.cycles.transparent_max_bounces = 24
r = lambda z: rx(z)-e*1.04
def liquido(zl, capas): torno('liq', [(0, B+.01)]+[(r(z), z) for z in np.linspace(B+.01, zl, 24)]+[(0, zl)], 128, capas_m(capas))
if paso == 2: liquido(4.0, [(0, '#f1e4cf'), (7, '#fbf3e6')])
if paso == 3: liquido(6.1, [(0, '#f1e4cf'), (2.9, '#ecd9bb'), (3.9, '#b67f50'), (4.9, '#6e3a1c'), (6.1, '#5a2c14')])
h = mat('hielo', '#f3f9fa', .12, capa=.8, capa_rug=.04, alfa=.62); bsdf(h).inputs['Emission Color'].default_value = srgb('#eaf4f6'); bsdf(h).inputs['Emission Strength'].default_value = .22
random.seed(11); L = 2.05
filas = [(1.95, 3, .95, .3), (3.75, 3, 1.15, 1.3), (5.55, 4, 1.42, .5), (7.15, 3, 1.25, 1.0)]
for z, n, d, g0 in filas:
    for k in range(n):
        a = g0+2*math.pi*k/n
        o = caja('h', (L, L*.94, L*.9), h, (d*math.cos(a), d*math.sin(a), z+random.uniform(-.12, .12)), .28, 5); o.rotation_euler = (random.uniform(-.3, .3), random.uniform(-.3, .3), a+random.uniform(-.4, .4))
S.render.filepath = f'{sal}/helado-{paso}.png'; bpy.ops.render.render(write_still=True)
