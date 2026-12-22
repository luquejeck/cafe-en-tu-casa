"""Une cuadros + tipografía de marca + sonido.  python componer.py v1 carpeta_cuadros salida.mp4 [ver t t t]"""
import sys, os, json, math, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__)); RAIZ = os.path.join(AQUI, '..', '..'); W, H, FPS = 1080, 1920, 24
OLIVA, TINTA, BLANCO, OLCL = (91, 110, 50), (29, 29, 31), (255, 255, 255), (163, 194, 106)
def fuente(peso, tam, c={}):
    if (peso, tam) not in c:
        ruta = os.path.join(tempfile.gettempdir(), f'Inter-{peso}.ttf')
        if not os.path.exists(ruta):
            from fontTools.ttLib import TTFont
            f = TTFont(os.path.join(AQUI, '..', 'fotos', 'fuentes', f'Inter-normal-{peso}.woff2')); f.flavor = None; f.save(ruta)
        q = c[peso, tam] = ImageFont.truetype(ruta, tam)
        try: q.set_variation_by_axes([peso] if len(q.get_variation_axes()) == 1 else [min(32, max(14, tam)), peso])
        except OSError: pass
    return c[peso, tam]
def cl(x, a=0., b=1.): return max(a, min(b, x))
def sale(x): return 1-(1-cl(x))**4
def linea(txt, peso, tam, color, sombra, tr=-.035):
    """Renglón con interletrado de marca; devuelve lista de palabras (imagen, x) y ancho."""
    f = fuente(peso, tam); x = 0; out = []; esp = f.getlength(' ')*(1+tr*2)
    for p in txt.split(' '):
        ps = [0]; 
        for i in range(1, len(p)+1): ps.append(f.getlength(p[:i])+tr*tam*i)
        an = int(ps[-1]+tam*.12); im = Image.new('RGBA', (an+80, int(tam*1.35)+80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for i, c in enumerate(p): d.text((40+ps[i], 40+tam*1.02), c, font=f, fill=color+(255,), anchor='ls')
        if sombra:
            a = im.getchannel('A').filter(ImageFilter.GaussianBlur(tam*.16)).point(lambda v: int(min(255, v*1.25)*sombra)); s = Image.new('RGBA', im.size, (12, 12, 8, 0)); s.putalpha(a); im = Image.alpha_composite(s, im)
        out.append((im, x-40)); x += ps[-1]+esp
    return out, x-esp
def con_alfa(im, a):
    if a >= .999: return im
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v*a))); return im
class Texto:
    """Entra palabra por palabra subiendo; sale con fundido."""
    def __init__(s, t0, t1, y, renglones, color=BLANCO, x=None, ali='c', sombra=.55, paso=.07, inter=1.10):
        s.t0, s.t1, s.y, s.paso = t0, t1, y, paso; s.p = []; yy = 0; n = 0
        for txt, peso, tam in renglones:
            pal, an = linea(txt, peso, tam, color, sombra, -.035 if tam > 60 else -.015); x0 = {'c': (W-an)/2, 'i': x or 90, 'd': (x or W-90)-an}[ali] if not (ali == 'c' and x) else x-an/2
            assert x0 >= 48 and x0+an <= W-48, (txt, x0, an)
            for im, dx in pal: s.p.append((im, x0+dx, yy, n)); n += 1
            yy += tam*(1.22 if tam > 120 and len(renglones) > 1 else inter)
    def pintar(s, im, t, ctx):
        if not s.t0 <= t < s.t1: return
        fin = 1-cl((t-(s.t1-.22))/.22) if s.t1 < 90 else 1
        for w, x, dy, i in s.p:
            q = 1 if s.t0 <= 0 else sale((t-s.t0-i*s.paso)/.45)
            if q <= 0 or fin <= 0: continue
            im.alpha_composite(con_alfa(w, q*fin), (int(x), int(s.y+dy-40+(1-q)*46-(1-fin)*18)))
class Ficha:
    """Círculo con letra. donde = (x,y) fijo o función(t)->(x,y)|None."""
    def __init__(s, t0, t1, letra, donde, r=46, fondo=BLANCO, tinta=TINTA):
        k = 3; s.t0, s.t1, s.d, s.r = t0, t1, donde, r; q = Image.new('RGBA', ((2*r+40)*k,)*2, (0, 0, 0, 0)); d = ImageDraw.Draw(q); c = (r+20)*k
        d.ellipse((c-r*k, c-r*k+6*k, c+r*k, c+r*k+6*k), fill=(0, 0, 0, 90)); q = q.filter(ImageFilter.GaussianBlur(7*k)); d = ImageDraw.Draw(q); d.ellipse((c-r*k, c-r*k, c+r*k, c+r*k), fill=fondo+(255,)); d.text((c, c+1*k), letra, font=fuente(700, int(r*1.15*k)), fill=tinta+(255,), anchor='mm'); s.im = q.resize((2*r+40,)*2, 1)
    def pintar(s, im, t, ctx):
        if not s.t0 <= t < s.t1: return
        p = s.d(t) if callable(s.d) else s.d
        if not p: return
        q = 1 if s.t0 <= 0 else sale((t-s.t0)/.35); q *= 1-cl((t-(s.t1-.2))/.2) if s.t1 < 90 else 1; w = max(2, int(s.im.width*(.6+.4*q))); x, y = p
        im.alpha_composite(con_alfa(s.im.resize((w, w), 1) if w != s.im.width else s.im, q), (int(cl(x-w/2, 10, W-w-10)), int(max(10, y-w/2))))
class Velo:
    """Degradé suave para que el texto se lea sin tapar la imagen."""
    def __init__(s, t0, t1, arriba=True, alto=760, a=.42):
        g = np.zeros((alto, W, 4), 'u1'); k = np.linspace(1, 0, alto)**1.4; g[..., 3] = ((k if arriba else k[::-1])*255*a)[:, None]; g[..., :3] = (14, 15, 9); s.im = Image.fromarray(g); s.y = 0 if arriba else H-alto; s.t0, s.t1 = t0, t1
    def pintar(s, im, t, ctx):
        q = (1 if s.t0 <= 0 else cl((t-s.t0)/.3))*(cl((s.t1-t)/.3) if s.t1 < 90 else 1)
        if s.t0 <= t < s.t1 and q > 0: im.alpha_composite(con_alfa(s.im, q), (0, s.y))
class Logo:
    def __init__(s, t0, t1, y, color=BLANCO, punto=OLCL, tam=44, sombra=.5, xd=None):
        pal, an = linea('Café en tu Casa', 600, tam, color, sombra, -.02); d = int(tam*.42); ancho = d+tam*.34+an; x = xd-ancho if xd else (W-ancho)/2; s.t0, s.t1, s.y = t0, t1, y; k = 4; b = Image.new('RGBA', (d*k,)*2, (0, 0, 0, 0)); ImageDraw.Draw(b).ellipse((0, 0, d*k-1, d*k-1), fill=punto+(255,)); s.b = b.resize((d, d), 1); s.bx = int(x); s.by = int(tam*1.02-tam*.36-d/2); s.p = [(im, x+d+tam*.34+dx) for im, dx in pal]
    def pintar(s, im, t, ctx):
        if not s.t0 <= t < s.t1: return
        q = sale((t-s.t0)/.5)*(1-cl((t-(s.t1-.2))/.2) if s.t1 < 90 else 1); im.alpha_composite(con_alfa(s.b, q), (s.bx, s.y+s.by))
        for w, x in s.p: im.alpha_composite(con_alfa(w, q), (int(x), s.y-40))
class Foto:
    """Foto a pantalla completa con acercamiento lento."""
    def __init__(s, t0, ruta, z0=1.0, z1=1.07, foco=(.5, .5)): s.t0 = t0; s.im = Image.open(os.path.join(RAIZ, ruta)).convert('RGB'); s.z = (z0, z1); s.f = foco
    def cuadro(s, t):
        k = (t-s.t0)/3; z = s.z[0]+(s.z[1]-s.z[0])*k; w, h = s.im.size; e = max(W/w, H/h)*z; cw, ch = W/e, H/e; x = (w-cw)*s.f[0]; y = (h-ch)*s.f[1]; return s.im.resize((W, H), Image.LANCZOS, box=(x, y, x+cw, y+ch))
def cerco_suave(im):
    """v1: el follaje del fondo se desenfoca (con muestras bajas titila); lo de adelante no se toca."""
    from scipy.ndimage import label, gaussian_filter, binary_opening, binary_dilation, minimum_filter
    a = np.asarray(im).astype('f4'); m = (a[..., 1] > a[..., 2]*1.45) & (a[..., 1] >= a[..., 0]*.98) & (a[..., 1] < 165); m = binary_opening(m, iterations=1); l, n = label(m)
    if not n: return im
    top = np.bincount(l[:40].ravel(), minlength=n+1); top[0] = 0; cu = np.bincount(l.ravel()); ok = np.zeros(n+1, bool); alt = np.where(l.any(1))[0].max() if n else 0
    k = int(top.argmax()); 
    if top[k] < 500: return im
    fila = np.where((l == k).any(1))[0].max(); ids = np.unique(l[:fila]); ids = ids[ids > 0]
    cand = np.isin(l, ids); cand[fila+1:] = False
    v = a[..., 1]; bw = cand.astype('f4'); s = 7.; den = gaussian_filter(bw, s)+1e-4; q = np.stack([gaussian_filter(a[..., c]*bw, s)/den for c in range(3)], -1)
    w = gaussian_filter(minimum_filter(bw, 3), .8)[..., None]; return Image.fromarray((a*(1-w)+q*w).clip(0, 255).astype('u1'))
def pos_v4(k):
    P = json.load(open(os.path.join(AQUI, 'v4_pos.json')))
    def f(t):
        i = str(min(312, int(round(t*FPS))+1)); x, y, z = P[i][k]; return (x*W, y*H-44) if z > 0 and -.05 < x < 1.05 and .02 < y < .98 else None
    return f
T, V, FI, L = Texto, Velo, Ficha, Logo
G, M, P_ = 118, 92, 46                                 # título, título chico, epígrafe
PIEZAS = {
 'v1': dict(dur=10.5, limpiar=cerco_suave, capas=lambda: [
    T(0, 2.35, 232, [('35 grados.', 600, 128), ('Y vos: “me hago un cafecito”.', 600, 66)], TINTA, sombra=0),
    V(3.0, 6.6), T(3.05, 4.45, 215, [('El agua está divina.', 600, M)]), T(5.0, 6.5, 205, [('Un hielito y listo.', 600, M)]),
    V(7.7, 9.55, a=.5), T(7.9, 9.5, 300, [('Hay gente así.', 600, 94), ('La queremos.', 600, 94)], ali='d', x=1000), L(8.4, 9.5, 545, xd=1000)]),
 'v2': dict(dur=11.5, capas=lambda: [
    V(0, 90, alto=640, a=.35), T(0, 1.15, 232, [('¿Cuál sos?', 600, 150)]),
    T(1.2, 3.1, 205, [('A. Cortado.', 600, 124), ('Café y un chorrito de leche.', 500, 54)]),
    T(3.8, 5.95, 205, [('B. Capuchino.', 600, 124), ('Café, leche y mucha espuma.', 500, 54)]),
    T(6.55, 8.5, 205, [('C. Latte.', 600, 124), ('Mucha leche, poca espuma.', 500, 54)]),
    T(9.2, 10.85, 262, [('¿A, B o C?', 600, 150), ('¿Y el de tu vieja?', 500, 64)]), FI(9.3, 10.85, 'A', (190, 830), fondo=OLIVA, tinta=BLANCO), FI(9.42, 10.85, 'B', (515, 830), fondo=OLIVA, tinta=BLANCO), FI(9.54, 10.85, 'C', (895, 700), fondo=OLIVA, tinta=BLANCO), L(9.6, 10.85, 1330, TINTA, OLIVA, sombra=0)]),
 'v3': dict(dur=13.0, capas=lambda: [
    V(0, 3.2, alto=820, a=.5), T(0, 3.1, 232, [('No me hables', 600, 112), ('hasta el primer café.', 600, 104)]),
    T(6.45, 7.66, 330, [('Todavía no.', 600, G)], TINTA, sombra=0),
    T(9.75, 99, 205, [('Ahora sí. Buen día.', 600, 104)], TINTA, sombra=0), T(10.7, 99, 340, [('Mandáselo al que no se le puede hablar.', 500, 46)], TINTA, sombra=0), L(11.0, 99, 1482, TINTA, OLIVA, sombra=0)]),
 'v4': dict(dur=13.0, capas=lambda: [
    V(0, 1.75, alto=760, a=.35), T(0, 1.7, 250, [('Elegí uno:', 600, G), ('¿cuál llega primero?', 600, 100)])]
    +[FI(0, 10.1 if k == 2 else 9.4, 'CBA'[k], pos_v4(k), r=40) for k in (0, 1, 2)]
    +[V(10.9, 99, alto=760, a=.5), T(11.0, 99, 285, [('Ganó el A.', 600, G), ('¿Le acertaste?', 600, G)]), T(11.7, 99, 1372, [('Mandáselo al que siempre pierde.', 600, 40)], TINTA, x=440, sombra=0), L(11.9, 99, 1440, TINTA, OLIVA, tam=40, sombra=0, xd=600)]),
 'v5': dict(dur=14.6, desfase=1.1, abre=(1.6, Foto(0, 'assets/img/escenas/magnifica-mueble.jpg', 1.0, 1.0, (.75, .8))), foto=Foto(11.6, 'assets/img/escenas/magnifica-mueble.jpg', 1.0, 1.10, (.75, .8)), capas=lambda: [
    V(0, 1.6, alto=900, a=.55), T(0, 1.6, 225, [('Apretás el botón', 600, G), ('y adentro pasa esto.', 600, 98)]),
    T(1.95, 3.95, 215, [('Caen los granos.', 600, G)]), T(4.75, 6.5, 1210, [('Los muele.', 600, G)]), T(6.75, 8.9, 215, [('Pasa el agua caliente.', 600, 90)]), T(9.15, 11.5, 215, [('Y sale el café.', 600, G)]),
    T(1.95, 11.5, 1440, [('Representación ilustrativa.', 500, 34)], sombra=.7),
    V(11.6, 99, alto=900, a=.55), T(11.75, 99, 225, [('Vos, un botón.', 600, G), ('El resto lo hace sola.', 600, 98)]), L(12.5, 99, 500)]),
}
def fotograma(pz, car, t, capas, cache={}):
    f = pz.get('foto'); ab = pz.get('abre')
    if ab and t < ab[0]:
        k = cl((t-.95)/(ab[0]-.95))**3; ab[1].z = (1+.03*t+1.9*k,)*2; ab[1].f = (.80, .74); im = ab[1].cuadro(t)
    elif f and t >= f.t0: im = f.cuadro(t)
    else:
        n = int(round((t-pz.get('desfase', 0))*FPS))+1; r = f'{car}/{n:04d}.png'
        while not os.path.exists(r) and n > 1: n -= 1; r = f'{car}/{n:04d}.png'
        im = Image.open(r).convert('RGB')
        if pz.get('limpiar'): im = pz['limpiar'](im)
        im = im.resize((W, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    im = im.convert('RGBA')
    for c in capas: c.pintar(im, t, None)
    a = np.asarray(im.convert('RGB')).astype('i2'); g = cache.setdefault('g', [np.random.default_rng(i).normal(0, 2.1, (H, W, 1)).astype('i2') for i in range(6)]); return np.clip(a+g[int(t*FPS) % 6], 0, 255).astype('u1')
if __name__ == '__main__':
    k, car, sal = sys.argv[1:4]; pz = PIEZAS[k]; capas = pz['capas']()
    if len(sys.argv) > 4:
        ims = [Image.fromarray(fotograma(pz, car, float(t), capas)).resize((360, 640), 1) for t in sys.argv[5:]]; h = Image.new('RGB', (360*len(ims), 640)); [h.paste(x, (i*360, 0)) for i, x in enumerate(ims)]; h.save(sal, quality=88); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-nostdin' if False else '-hide_banner', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-movflags', '+faststart', sal], stdin=subprocess.PIPE)
    from multiprocessing import get_context
    def _uno(i): return fotograma(pz, car, i/FPS, capas).tobytes()
    with get_context('fork').Pool(3) as pool:
        for b in pool.imap(_uno, range(round(pz['dur']*FPS)), chunksize=2): p.stdin.write(b)
    p.stdin.close(); assert p.wait() == 0; print('listo', sal)
