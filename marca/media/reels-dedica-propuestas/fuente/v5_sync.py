"""Reel 5 'Cápsula vs. casa' con voz: textos sincronizados (tiempos de whisper +0,12 s; video = voz - 1,3 s)."""
from engine import *
OFF = 1.3; TOTAL = 33.6
V = lambda tv: tv + 0.12 - OFF
shots = [
    Shot('espresso', 6.0, src=0.6, speed=0.6, zoom=(1.10, 1.22)),        # 0
    Shot('frente', 4.5, src=0.0, blur=22, dark=0.35),                    # 6.0
    Shot('botones', 2.4, src=0.6, speed=1.0),                            # 10.5
    Shot('espresso', 3.7, src=1.4, speed=0.7, zoom=(1.0, 1.08)),         # 12.9
    Shot('vapor', 4.2, src=1.8, zoom=(1.0, 1.1), center=(0.6, 0.45)),    # 16.6
    Shot('orbita', 3.7, src=0.0, speed=1.3, freeze=3.2),                 # 20.8
    Shot('general', 2.9, src=0.4),                                       # 24.5
    Shot('general', 6.2, src=3.3, speed=0.0, dark=0.5),                  # 27.4
]
ST = [0, 6.0, 10.5, 12.9, 16.6, 20.8, 24.5, 27.4]

def footer(img, t):
    if t < 0.3 or t > 27.4: return
    T(img, 1, 0, 'Valores aproximados: cápsula original ~$2.500; café molido $60.000/kg, 7 g por taza;', 25, 1500, weight='Medium', display=False, track=0, alpha=0.85)
    T(img, 1, 0, '2 tazas por día. Precio de la cafetera por transferencia al 02/12/2026.', 25, 1534, weight='Medium', display=False, track=0, alpha=0.85)

def ov(img, t, k, tl):
    if k != 7: top_grad(img, 200 if k == 1 else 185)
    L = lambda tv: V(tv) - ST[k]
    if k == 0:
        epi(img, tl, 0.0, 'lo que te sale cada café', 300, dur_in=0.01)
        T(img, tl, 0.0, 'Cápsula: $2.500', 104, 360, weight='SemiBold', rise=0, dur_in=0.01)
        f = font('InterDisplay-Bold.otf', 130); w1 = text_w('En casa: ', f, -0.035); w2 = text_w('$420', f, -0.035)
        x0 = (W - w1 - w2) / 2
        T(img, tl, L(4.22), 'En casa:', 130, 500, weight='Bold', x=x0, anchor='l')
        T(img, tl, L(5.76), '$420', 130, 500, weight='Bold', x=x0 + w1, anchor='l', underline=True)
    elif k == 1:
        epi(img, tl, L(7.34), 'con 2 por día', 420)
        T(img, tl, L(8.50), '$1.800.000', 170, 480, weight='Bold', rise=0, dur_in=0.15)
        T(img, tl, L(10.16), 'al año en cápsulas.', 70, 700, underline=True)
    elif k == 2:
        epi(img, tl, L(11.78), 'contra', 300)
        T(img, tl, L(12.10), '$302.400', 170, 350, weight='Bold', rise=0, dur_in=0.15)
        T(img, tl, L(12.84), 'con café molido.', 64, 570, underline=True)
    elif k == 3:
        T(img, tl, L(14.14), 'Espresso de verdad', 76, 300, weight='SemiBold')
        n = int(round(15 * ease(min(1, max(0, tl - L(15.32)) / 0.6))))
        T(img, tl, L(15.32), str(n), 240, 390, weight='Bold', rise=0, dur_in=0.12)
        epi(img, tl, L(15.48), 'bares de presión', 640)
        T(img, tl, L(16.44), 'Un café bien cremoso.', 58, 700)
    elif k == 4:
        epi(img, tl, L(17.86), 'con el vapor', 300)
        for j, (w, tv) in enumerate([('Cortado.', 19.46), ('Cappuccino.', 20.26), ('Latte.', 21.20)]):
            T(img, tl, L(tv), w, 100, 350 + j * 115, weight='Bold', underline=(j == 2))
    elif k == 5:
        T(img, tl, max(0, L(22.08)), 'Lista', 110, 300, weight='Bold')
        T(img, tl, L(22.60), 'en ~40 segundos', 76, 430)
        T(img, tl, L(23.82), 'y mide solo 15 cm.', 76, 530, underline=True)
    elif k == 6:
        epi(img, tl, L(25.82), "De'Longhi Dedica", 280)
        T(img, tl, L(26.30), 'Se paga sola', 96, 330, weight='SemiBold')
        T(img, tl, L(27.00), 'en unos 5 meses.', 110, 440, weight='Bold', underline=True)
    elif k == 7:
        T(img, tl, max(0, L(28.72)), 'Café de cafetería,', 92, 470, weight='SemiBold')
        T(img, tl, L(29.70), 'en tu casa.', 92, 580, weight='Bold', underline=True)
        T(img, tl, 0.5, '$632.000 por transferencia (20% OFF)', 44, 760, weight='SemiBold', display=False, track=-0.01)
        T(img, tl, 0.8, 'o 9 cuotas sin interés en Mercado Libre ($790.000)', 34, 825, weight='Medium', display=False, track=0)
        pill(img, tl, L(30.80), 'Escribinos por WhatsApp', 960)
        T(img, tl, L(31.72), 'o entrá al link del perfil', 48, 1110, weight='Medium', display=False, track=0)
    footer(img, t)

if __name__ == '__main__':
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'audio':
        vz = load_wav('voz5.wav')[int(OFF * SR):int(34.4 * SR)].copy()
        r = int(0.03 * SR); vz[:r] *= np.linspace(0, 1, r)[:, None]; vz[-r:] *= np.linspace(1, 0, r)[:, None]
        m = load_wav('m95.wav')
        ev = [(0.0, vz), (0.0, sfx_ding(0.18)), (0.0, clip_audio('bbd4c82b', 0.6, 3.0) * 0.15)]
        for c in ST[1:]: ev.append((c - 0.15, sfx_whoosh(0.08)))
        x = mix(TOTAL, m, ev, ducks=[(0.05, V(34.12) + 0.2, 0.32)], music_gain=0.8)
        write_wav('a5s_raw.wav', x); master('a5s_raw.wav', 'a5s.wav')
    else:
        render(shots, ov, f'{D}/v5_sync.mp4', TOTAL, audio=f'{D}/a5s.wav')
