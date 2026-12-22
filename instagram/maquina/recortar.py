"""Saca el fondo blanco de las fotos oficiales (solo lo conectado al borde)."""
import numpy as np
from PIL import Image
from scipy.ndimage import label, gaussian_filter, binary_erosion
for f, caja, u in (('magnifica-s-1', None, 236), ('magnifica-s-2', None, 236), ('magnifica-s', (738, 838, 1046, 1200), 236), ('krups-roma', None, 236), ('dedica', None, 251)):
    im = Image.open(f'assets/img/{f}.webp').convert('RGB'); im = im.crop(caja) if caja else im
    im = im.resize((im.width*2, im.height*2), Image.LANCZOS); a = np.asarray(im).astype('f4'); m = a.min(2) > u
    l, n = label(m); b = np.unique(np.r_[l[0], l[-1], l[:, 0], l[:, -1]]); fondo = np.isin(l, b[b > 0])
    if f == 'dedica':   # al pie hay sombra gris: se recorta por el borde oscuro de la base
        for y in range(1622, a.shape[0]):
            o = np.flatnonzero(a[y].min(1) < 120); ancha = len(o) and o[0] < 192 and o[-1] > 882
            if ancha or y > 1900: fondo[y] = True
            if ancha or (y > 1900 and len(o) > 20): fondo[y, o[0]:o[-1]+1] = False
    al = gaussian_filter(binary_erosion(~fondo, iterations=2, border_value=1).astype('f4'), 1.1)
    Image.fromarray(np.dstack([a, al*255]).astype('u1'), 'RGBA').save(f"instagram/maquina/{'latte' if caja else f}.png")
