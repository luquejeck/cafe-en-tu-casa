"""Prueba: la Magnifica S en 3D. Gira, se acerca al botón, el botón se hunde y sale el café (260 cuadros a 30 por segundo).
python v6_magnifica.py <carpeta> [desde] [paso] [escala] [cuadros sueltos separados por coma]   (retoma donde quedó)"""
from magnifica import *
sal = sys.argv[1]; ini, paso = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1); pct = int(sys.argv[4]) if len(sys.argv) > 4 else 70
LISTA = [int(k) for k in sys.argv[5].split(',')] if len(sys.argv) > 5 else range(ini, 260, paso); os.makedirs(sal, exist_ok=True)
S = estudio(16, 1080, 1920); S.render.resolution_percentage = pct; S.render.threads_mode = 'FIXED'; S.render.threads = 2 if paso > 1 else 4
piso = obj('piso', malla('piso', [(-150, -150, 0), (150, -150, 0), (150, 150, 0), (-150, 150, 0)], [[0, 1, 2, 3]]), mat('piso', '#ffffff', .9)); piso.is_shadow_catcher = True; piso.visible_glossy = False
m = maquina(lleno=False); T = bpy.data.objects['tecla02']; t0 = T.location.copy(); C = camara(80); C.data.clip_end = 1000; MC = mat('chorro', '#5a2a10', .15, capa=1, emi=.12); viejos = []
# claves: (cuadro, giro, posición de cámara, hacia dónde mira)
K = [(0, -40, (0, -205, 40), (-1.5, 0, 21)), (74, 28, (0, -200, 36), (1.5, 0, 21)), (118, 8, (-2, -146, 34), (-.6, 0, 23)), (134, 7, (-2, -144, 34), (-.6, 0, 23)), (164, -5, (0, -142, 27), (0, 0, 21)), (222, -12, (0, -136, 26), (0, 0, 20.5)), (259, -30, (0, -200, 38), (-1, 0, 21))]
def clave(f):
    for a, b in zip(K, K[1:]):
        if f <= b[0]: k = ease((f-a[0])/(b[0]-a[0])); return [mez(a[i], b[i], k) for i in (1, 2, 3)]
for f in LISTA:
    d = f'{sal}/{f:03d}.png'
    if os.path.exists(d): continue
    g, c, h = clave(f); m.rotation_euler[2] = math.radians(g); C.location = c; mirar(C, h)
    T.location = t0+Vector((0, .24*(ease(tramo(f, 120, 126))-ease(tramo(f, 131, 139))), 0))
    for o in viejos: bpy.data.objects.remove(o, do_unlink=True)
    viejos = []; n = tramo(f, 150, 218)
    if n > 0:
        for (x, y, z), sx in zip(VASOS, (-1.95, 1.95)):
            L, top = cafe(x, y, z, n); viejos += L; ar, ab = 12.15-(12.15-top)*0, 12.15-(12.15-top)*tramo(f, 143, 150)
            if f > 218: ar = mez(12.15, top, tramo(f, 218, 224))
            if ar-ab > .05: q = np.linspace(ar, ab, 10); viejos.append(torno('chorro', [(0, ar)]+[(.13+.035*math.sin(k*3+f*.9), k) for k in q]+[(0, ab)], 20, MC)); viejos[-1].location = (sx, -11.4, 0)
    elif f >= 143:
        for sx in (-1.95, 1.95): ab = 12.15-7.2*tramo(f, 143, 150)-.05; viejos.append(torno('chorro', [(0, 12.15), (.14, 12.15), (.12, ab+.1), (0, ab)], 20, MC)); viejos[-1].location = (sx, -11.4, 0)
    for o in viejos: o.parent = m
    S.render.filepath = os.path.abspath(d); bpy.ops.render.render(write_still=True)
