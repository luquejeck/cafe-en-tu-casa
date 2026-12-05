"""Reels 11-15 con relato (Valeria, ElevenLabs): la voz manda el ritmo; cada toma dura lo que su frase."""
import sys, importlib, numpy as np
import c5, sonido2 as S2
from engine import SR, load_wav, write_wav, master, render, D
SEG = {
 'r11_receta': ([0, 5.341, 10.217, 15.348, 20.155, 24.091, 31.277], [4.516, 9.451, 14.512, 19.354, 23.301, 30.372, 34.273]),
 'r12_crema': ([0, 4.098, 9.822, 16.637, 21.153, 23.545, 28.735], [3.309, 9.067, 15.859, 20.387, 22.732, 27.933, 31.579]),
 'r13_cortos': ([0, 7.047, 13.351, 17.867, 22.79, 26.354, 34.11], [6.269, 12.481, 17.066, 22.047, 25.588, 33.344, 36.362]),
 'r14_heladera': ([0, 3.692, 7.686, 12.26, 18.437, 21.049, 25.693], [2.891, 6.931, 11.505, 17.16, 20.225, 24.613, 28.096]),
 'r15_amargo': ([0, 4.168, 12.632, 18.402, 21.49, 27.748, 32.787], [3.309, 11.819, 17.52, 20.701, 26.901, 31.858, 35.341]),
}
TEMPO, GAP, LEAD, TAIL = 1.08, 0.38, 0.25, 1.9
name = sys.argv[1]; vid = {'r11_receta': 11, 'r12_crema': 12, 'r13_cortos': 13, 'r14_heladera': 14, 'r15_amargo': 15}[name]
# voz: recortar cada frase, acelerar un poco, pegar con pausas cortas
import subprocess
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'voz/r{vid}.wav', '-af', f'atempo={TEMPO},highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=80', f'voz/r{vid}_t.wav'], check=True)
v = load_wav(f'voz/r{vid}_t.wav'); st, en = SEG[name]
segs = [v[int(a / TEMPO * SR):int((b / TEMPO + 0.06) * SR)].copy() for a, b in zip(st, en)]
for s in segs:
    f = int(0.012 * SR); s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
durs = [len(s) / SR + GAP for s in segs]; durs[0] += LEAD; durs[-1] += TAIL - GAP
vstarts = [LEAD] + list(np.cumsum(durs)[:-1])
cfg = {'r11_receta': ('m100.wav', 4), 'r12_crema': ('mus48_sobremesa.wav', 4), 'r13_cortos': ('m95.wav', 4), 'r14_heladera': ('mus48_manana.wav', 4), 'r15_amargo': ('mus48_tarde.wav', 3)}[name]
def capture():
    cap = {}; c5.run = lambda n, shots, ov, mu, ex=(): cap.update(shots=shots, ov=ov); return cap
cap = capture(); mod = importlib.import_module(name)
shots = cap['shots']
for s, d in zip(shots, durs): s.dur = d
Ss, texts = S2.scan(mod, shots); total = Ss[-1]; n = int(total * SR)
# música + curva de energía (como sonido2) con ducking bajo la voz
m = load_wav(cfg[0])
reps = int(np.ceil(n / len(m))); m = np.concatenate([m] * reps)[:n].copy()
m = S2.hp(m, 70) * 0.85
c = int(Ss[1] * SR); x = int(0.35 * SR); lpm = S2.lp(m, 650) * 1.25
w = np.ones(n); w[:c] = 0; w[c:c + x] = np.linspace(0, 1, x); m = lpm * (1 - w[:, None]) + m * w[:, None]
g = np.ones(n)
for a, s in zip(vstarts, segs):
    ia, ib = int((a - 0.12) * SR), int((a + len(s) / SR + 0.15) * SR); r = int(0.15 * SR)
    g[ia:ib] = np.minimum(g[ia:ib], 0.30)
    g[max(0, ia - r):ia] = np.minimum(g[max(0, ia - r):ia], np.linspace(1, 0.30, ia - max(0, ia - r)))
    g[ib:ib + r] = np.minimum(g[ib:ib + r], np.linspace(0.30, 1, len(g[ib:ib + r])))
rh = cfg[1]; r0 = int(Ss[rh] * SR); a0 = r0 - int(1.0 * SR)
g[a0:r0] = np.minimum(g[a0:r0], np.linspace(0.6, 0.2, r0 - a0))
out = (m * g[:, None]).astype(np.float32)
def add(t0, sig):
    i = int(t0 * SR); j = min(n, i + len(sig))
    if j > i: out[i:j] += sig[:j - i]
add(0, S2.sub(0.3)); add(0, S2.whoosh(0.06, 0.6))
for t0 in Ss[1:-1]:
    if abs(t0 - Ss[rh]) > 0.01: add(t0 - 0.25, S2.whoosh(0.07, 0.45, (-0.5, 0.5) if int(t0 * 10) % 2 else (0.5, -0.5)))
add(Ss[rh] - 1.2, S2.riser(0.14, 1.2)); add(Ss[rh], S2.sub(0.35))
for t0, kind in texts:
    if t0 < 0.05 or any(abs(t0 - s) < 0.06 for s in Ss): continue
    add(t0, S2.pop(0.03, 1500, 900) if kind == 'e' else S2.pop(0.05))
fol = {'r11_receta': [(0, 'bbd4c82b', 1.0), (2, 'bbd4c82b', 2.4), (3, 'bbd4c82b', 4.0)], 'r12_crema': [(1, 'bbd4c82b', 1.0)],
       'r13_cortos': [(4, 'bbd4c82b', 1.0), (5, 'bbd4c82b', 3.4)], 'r14_heladera': [], 'r15_amargo': [(0, 'bbd4c82b', 1.0), (2, 'bbd4c82b', 1.6)]}[name]
for k, p, s0 in fol: add(Ss[k], S2.amb(p, s0, min(6.0, shots[k].dur), 0.3))
if name == 'r11_receta': [add(Ss[3] + i * 0.11, S2.tickwood(0.07)) for i in range(28)]
if name in ('r12_crema', 'r14_heladera', 'r15_amargo'): add(Ss[-2] + 0.2, S2.clink(0.05))
add(Ss[-1] - 1.7, S2.stinger(0.09))
rt = S2.lp(S2.amb('f9121a55', 0.5, 7.5, 0.16), 3000)
for k in range(0, n, len(rt) - SR):
    j = min(n, k + len(rt)); seg = rt[:j - k].copy(); f = min(len(seg), SR // 2)
    seg[:f] *= np.linspace(0, 1, f)[:, None]; seg[-f:] *= np.linspace(1, 0, f)[:, None]; out[k:j] += seg
for a, s in zip(vstarts, segs): add(a, s * 1.0)
fo = int(0.9 * SR); out[-fo:] *= np.linspace(1, 0, fo)[:, None]; out /= max(1.0, np.abs(out).max() / 0.95)
write_wav(f'v_{name}_raw.wav', out); master(f'v_{name}_raw.wav', f'v_{name}.wav')
# render con funciones de dibujo originales
importlib.reload(c5); del sys.modules[name]; cap = capture(); mod = importlib.import_module(name)
for s, d in zip(cap['shots'], durs): s.dur = d
render(cap['shots'], cap['ov'], f'{D}/{name}_voz.mp4', total, audio=f'{D}/v_{name}.wav')
print(name, round(total, 1), [round(d, 2) for d in durs])
