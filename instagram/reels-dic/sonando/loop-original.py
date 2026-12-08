"""Repite el audio original del clip con fundidos cruzados hasta 20 s (la canción dura ~18 y después se apaga).
Uso: python3 loop-original.py entrada.wav salida.wav"""
import sys, wave
import numpy as np
SR = 44100
with wave.open(sys.argv[1]) as w:
    x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2).astype(float) / 32768
x = x[int(.12 * SR):]                       # el clip arranca con un silencio corto
cf = int(.6 * SR); ramp = np.linspace(0, 1, cf)[:, None]
out = x.copy()
while len(out) < 20 * SR:
    out = np.concatenate([out[:-cf], out[-cf:] * (1 - ramp) + x[:cf] * ramp, x[cf:]])
out = out[:20 * SR]
t = np.arange(len(out)) / SR
out *= (np.minimum(1, t / .15) * np.clip((19.2 - t) / 1.6, 0, 1))[:, None]
with wave.open(sys.argv[2], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
