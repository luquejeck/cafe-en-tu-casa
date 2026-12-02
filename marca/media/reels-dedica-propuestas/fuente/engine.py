"""Mini motor de edición: tomas -> frames con PIL -> ffmpeg. 30 fps, 1080x1920."""
import os, subprocess, math, wave, functools
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = os.path.dirname(os.path.abspath(__file__))
W, H, FPS, SRC_FPS = 1080, 1920, 30, 24
FD = '/usr/share/fonts/opentype/inter/'
OLIVA = (163, 194, 106); WA = (37, 211, 102); INK = (29, 29, 31)

@functools.lru_cache(maxsize=64)
def font(name, size): return ImageFont.truetype(FD + name, size)

@functools.lru_cache(maxsize=48)
def frame(clip, idx):
    n = len(os.listdir(f'{D}/fr/{clip}'))
    idx = max(1, min(n, idx))
    return Image.open(f'{D}/fr/{clip}/{idx:04d}.jpg').convert('RGB')

def ease(p): p = max(0, min(1, p)); return 1 - (1 - p) ** 3
def ease_io(p): p = max(0, min(1, p)); return p * p * (3 - 2 * p)

class Shot:
    def __init__(s, clip, dur, src=0.0, speed=1.0, freeze=None, zoom=(1.0, 1.0), punch=0.0,
                 center=(0.5, 0.5), blur=0, dark=0.0, flash=False, srcfn=None, amb=0.0):
        s.__dict__.update(locals()); del s.__dict__['s']
    def src_time(s, t):
        if s.srcfn: return s.srcfn(t)
        if s.freeze is not None and t >= s.freeze: t = s.freeze
        return s.src + s.speed * t
    def image(s, t):
        im = frame(s.clip, int(round(s.src_time(t) * SRC_FPS)) + 1)
        z = s.zoom[0] + (s.zoom[1] - s.zoom[0]) * ease_io(t / s.dur)
        if s.punch: z *= 1 + s.punch * (1 - ease(t / 0.25))
        if z != 1.0:
            cw, ch = W / z, H / z
            cx, cy = s.center[0] * W, s.center[1] * H
            x0 = min(max(cx - cw / 2, 0), W - cw); y0 = min(max(cy - ch / 2, 0), H - ch)
            im = im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
        if s.blur:
            im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(s.blur / 4)).resize((W, H), Image.BILINEAR)
        if s.dark: im = ImageEnhance.Brightness(im).enhance(1 - s.dark)
        if s.flash and t < 0.2:
            im = Image.blend(im, Image.new('RGB', (W, H), 'white'), 0.85 * (1 - t / 0.2))
        return im

# ---------- texto ----------
def text_w(txt, f, track):
    return sum(f.getlength(c) for c in txt) + track * f.size * (len(txt) - 1)

def text_layer(txt, f, color, x, y, track=-0.035, anchor='c', shadow=True, underline=None):
    """Devuelve capa RGBA con el texto (tracking manual). underline=(prog) dibuja subrayado oliva."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    tw = text_w(txt, f, track)
    x0 = x - tw / 2 if anchor == 'c' else (x - tw if anchor == 'r' else x)
    if underline is not None and underline > 0:
        uy = y + f.size * 0.98
        d.rectangle((x0, uy, x0 + tw * ease(underline), uy + max(6, f.size * 0.09)), fill=OLIVA + (235,))
    cx = x0
    for c in txt:
        d.text((cx, y), c, font=f, fill=color)
        cx += f.getlength(c) + track * f.size
    if shadow:
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        a = lay.split()[3].point(lambda v: v * 0.8)
        sh.putalpha(a); sh = sh.filter(ImageFilter.GaussianBlur(14))
        base = Image.new('RGBA', (W, H), (0, 0, 0, 0)); base.alpha_composite(sh, (0, 5)); base.alpha_composite(lay)
        return base
    return lay

_tcache = {}
def T(img, t, t0, txt, size, y, weight='SemiBold', color=(255, 255, 255), x=W / 2, anchor='c',
      track=-0.035, rise=36, dur_in=0.35, until=None, underline=False, shadow=True, display=True, alpha=1.0):
    """Pone texto que entra subiendo + fade en t0."""
    if t < t0 or (until is not None and t >= until): return
    key = (txt, size, y, weight, color, x, anchor, track, shadow, display, underline and round(min(1, (t - t0 - 0.3) / 0.4), 2))
    p = ease((t - t0) / dur_in)
    fname = ('InterDisplay-' if display else 'Inter-') + weight + '.otf'
    if key not in _tcache:
        ul = None
        if underline: ul = max(0, min(1, (t - t0 - 0.3) / 0.4))
        _tcache[key] = text_layer(txt, font(fname, size), color, x, y, track, anchor, shadow, ul)
        if len(_tcache) > 400: _tcache.clear()
    lay = _tcache[key]
    a = p * alpha
    if a < 1:
        lay = lay.copy(); lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
    img.alpha_composite(lay, (0, int(rise * (1 - p))))

def epi(img, t, t0, txt, y, **k):  # epígrafe mayúsculas oliva
    T(img, t, t0, txt.upper(), max(36, k.pop('size', 38)), y, weight='Bold', color=(200, 226, 146), track=0.08, display=False, rise=20, **k)

_grad = {}
def top_grad(img, strength=185, h=1100):
    if (strength, h) not in _grad:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for y in range(h): d.line([(0, y), (W, y)], fill=(0, 0, 0, int(strength * (1 - y / h) ** 1.7)))
        _grad[(strength, h)] = g
    img.alpha_composite(_grad[(strength, h)])

def pill(img, t, t0, txt, y, size=46):
    if t < t0: return
    p = ease((t - t0) / 0.35); f = font('Inter-SemiBold.otf', size)
    tw = f.getlength(txt); pw, ph = tw + 96, size + 50
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0 = (W - pw) / 2; d.rounded_rectangle((x0, y, x0 + pw, y + ph), ph / 2, fill=WA + (int(255 * p),))
    d.text((W / 2, y + ph / 2), txt, font=f, fill=(255, 255, 255, int(255 * p)), anchor='mm')
    img.alpha_composite(lay, (0, int(24 * (1 - p))))

def line(img, t, t0, pts, dur=0.3, width=3, color=(255, 255, 255)):
    if t < t0: return
    p = ease((t - t0) / dur); d = ImageDraw.Draw(img)
    (x1, y1), (x2, y2) = pts
    d.line([(x1, y1), (x1 + (x2 - x1) * p, y1 + (y2 - y1) * p)], fill=color + (255,), width=width)
    if p >= 1: d.ellipse((x2 - 9, y2 - 9, x2 + 9, y2 + 9), outline=color + (255,), width=width)

def fmt_money(v): return '$' + f'{int(round(v)):,}'.replace(',', '.')

# ---------- render ----------
def render(shots, overlay, out, total=None, audio=None):
    starts = []; acc = 0
    for s in shots: starts.append(acc); acc += s.dur
    total = total or acc; n = int(round(total * FPS))
    vid = out.replace('.mp4', '_v.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    k = 0
    for i in range(n):
        tg = i / FPS
        while k + 1 < len(shots) and tg >= starts[k + 1]: k += 1
        s = shots[k]; tl = tg - starts[k]
        img = s.image(tl).convert('RGBA')
        overlay(img, tg, k, tl)
        if tg > total - 0.5:  # fade final
            img = Image.blend(img, Image.new('RGBA', (W, H), (0, 0, 0, 255)), (tg - (total - 0.5)) / 0.5)
        p.stdin.write(img.convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', vid, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], check=True)
    os.remove(vid)
    return starts

# ---------- audio ----------
SR = 48000
def load_wav(path):
    w = wave.open(path); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, w.getnchannels()).astype(np.float32) / 32768
    return x if x.shape[1] == 2 else np.repeat(x, 2, 1)

def clip_audio(clip_prefix, start, dur):
    U = '/root/.claude/uploads/7271dfcb-d896-58aa-ad65-38407ae40cdc/'
    f = [x for x in os.listdir(U) if x.startswith(clip_prefix)][0]
    tmp = f'{D}/_amb.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(start), '-t', str(dur), '-i', U + f, '-ar', str(SR), '-ac', '2', tmp], check=True)
    return load_wav(tmp)

def sfx_boom(gain=0.55):
    t = np.arange(int(SR * 0.7)) / SR
    f = 52 + 60 * np.exp(-t * 18)
    y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5.5) * gain
    return np.stack([y, y], 1)

def sfx_tick(gain=0.18):
    t = np.arange(int(SR * 0.03)) / SR
    y = (np.random.RandomState(1).randn(len(t)) * 0.4 + np.sin(2 * np.pi * 3200 * t)) * np.exp(-t * 260) * gain
    return np.stack([y, y], 1)

def sfx_ding(gain=0.22):
    t = np.arange(int(SR * 1.0)) / SR
    y = (np.sin(2 * np.pi * 2093 * t) + 0.6 * np.sin(2 * np.pi * 3136 * t) + 0.3 * np.sin(2 * np.pi * 4186 * t)) * np.exp(-t * 4) * gain
    return np.stack([y, y], 1)

def sfx_whoosh(gain=0.25, dur=0.35):
    n = int(SR * dur); t = np.arange(n) / SR
    noise = np.random.RandomState(2).randn(n)
    # filtro pasabanda barato: diferencia de medias móviles
    k1, k2 = 6, 40
    a = np.convolve(noise, np.ones(k1) / k1, 'same') - np.convolve(noise, np.ones(k2) / k2, 'same')
    env = np.sin(np.pi * t / dur) ** 2
    y = a * env * gain * 2
    return np.stack([y, y], 1)

def mix(total, music, events, ducks=(), music_gain=0.9):
    n = int(total * SR); out = np.zeros((n, 2), np.float32)
    m = music[:n] * music_gain
    g = np.ones(len(m), np.float32)
    for (a, b, lvl) in ducks:  # (inicio, fin, nivel 0..1) con rampas de 40 ms
        ia, ib = int(a * SR), int(b * SR); r = int(0.04 * SR)
        g[ia:ib] = np.minimum(g[ia:ib], lvl)
        g[max(0, ia - r):ia] = np.minimum(g[max(0, ia - r):ia], np.linspace(1, lvl, ia - max(0, ia - r)))
        g[ib:ib + r] = np.minimum(g[ib:ib + r], np.linspace(lvl, 1, len(g[ib:ib + r])))
    out[:len(m)] += m * g[:, None]
    for (t0, sig) in events:
        i = int(t0 * SR); j = min(n, i + len(sig)); out[i:j] += sig[:j - i]
    fo = int(0.8 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]
    peak = np.abs(out).max(); out = out / max(1.0, peak / 0.95)
    return out

def write_wav(path, x):
    w = wave.open(path, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

def master(inp, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', inp, '-af', 'loudnorm=I=-14:TP=-1.5', '-ar', str(SR), out], check=True)
