# suaviza la crema (color avellana) y saca el velo gris del café; escribe el webp final
import sys, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, binary_opening, binary_closing
def arregla(a, crema=True):
    rgb, al = a[..., :3].astype(float), a[..., 3]
    r, g, b = [rgb[..., i] for i in range(3)]
    raw = (al > 200) & (r - b > 48) & (r > 150) & (r < 235)
    m = binary_opening(binary_closing(raw, iterations=5), iterations=3)
    if crema and m.sum() > 500:
        w = m.astype(float); n = G(w, 11) + 1e-6
        s = np.stack([G(rgb[..., i] * w, 11) / n for i in range(3)], -1)
        fino = np.stack([G(rgb[..., i] * w, 1.6) / (G(w, 1.6) + 1e-6) for i in range(3)], -1)
        nu = s + (fino - s) * .22
        nu = nu * np.array([1.02, .93, .78])
        k = G(w, 1.2)[..., None] * m[..., None]
        rgb = rgb * (1 - k) + nu * k
    lum = G(rgb.sum(-1), 1.5); t = np.clip((470 - lum) / 230, 0, 1); k = (t * t * (3 - 2 * t) * np.clip((al - 150) / 90., 0, 1))[..., None]
    rgb = rgb * (1 - k * (1 - np.array([.93, .76, .62])))
    return np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8)
if __name__ == '__main__':
    for q in sys.argv[3:]:
        for i in range(24):
            Image.fromarray(arregla(np.array(Image.open(f'{sys.argv[1]}/{q}-{i:02d}.png').convert('RGBA')), q in ('espresso', 'largo'))).save(f'{sys.argv[2]}/{q}-{i:02d}.webp', quality=88, method=4)
