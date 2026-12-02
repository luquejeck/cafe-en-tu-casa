from engine import *
TOTAL = 25.5
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 44)
MONOB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf', 52)
shots = [
    Shot('espresso', 1.5, src=0.6, blur=22, dark=0.3, punch=0.08, flash=True),   # 0  gancho
    Shot('frente', 3.5, src=0.0, blur=22, dark=0.3),                              # 1.5 ticket
    Shot('espresso', 3.5, src=1.0, speed=0.6, zoom=(1.05, 1.12)),                 # 5  hecho en casa
    Shot('orbita', 3.0, src=0.4, speed=1.2),                                      # 8.5 costo por taza
    Shot('botones', 2.0, src=0.4, speed=1.2, punch=0.08),                         # 11.5 ¿y la cafetera?
    Shot('vapor', 2.5, src=2.0, zoom=(1.0, 1.08), center=(0.6, 0.45)),            # 13.5 producto
    Shot('general', 5.5, src=0.4),                                                # 16 se paga sola
    Shot('frente', 4.0, src=4.9, speed=0.0, dark=0.5),                            # 21.5 cierre
]

def ticket(img, tl):
    x0, x1, y0 = 170, 910, 300
    rows = [('Cortado mañana', '$4.000'), ('Cortado tarde', '$4.000'), ('x 30 días', '')]
    nshow = min(len(rows), int(max(0, tl - 0.3) / 0.5) + (1 if tl >= 0.3 else 0))
    total_on = tl >= 0.3 + 0.5 * 3
    h_target = 150 + 80 * nshow + (150 if total_on else 0)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    p = ease(tl / 0.35); yoff = -60 * (1 - p)
    yb = y0 + h_target + yoff
    d.rectangle((x0, y0 + yoff, x1, yb), fill=(252, 251, 247, 255))
    for i in range(int((x1 - x0) / 30)):  # borde dentado
        xa = x0 + i * 30; d.polygon([(xa, yb), (xa + 15, yb + 16), (xa + 30, yb)], fill=(252, 251, 247, 255))
    d.text(((x0 + x1) / 2, y0 + 40 + yoff), 'BAR · CONSUMO DEL MES', font=MONO, fill=(120, 120, 120), anchor='mt')
    d.line([(x0 + 40, y0 + 110 + yoff), (x1 - 40, y0 + 110 + yoff)], fill=(170, 170, 170), width=3)
    for i in range(nshow):
        y = y0 + 140 + i * 80 + yoff
        d.text((x0 + 40, y), rows[i][0], font=MONO, fill=INK)
        d.text((x1 - 40, y), rows[i][1], font=MONO, fill=INK, anchor='ra')
    if total_on:
        y = y0 + 140 + 3 * 80 + yoff
        for xx in range(x0 + 40, x1 - 40, 24): d.line([(xx, y + 10), (xx + 12, y + 10)], fill=(150, 150, 150), width=3)
        d.text((x0 + 40, y + 45), 'TOTAL', font=MONOB, fill=INK)
        d.text((x1 - 40, y + 45), '$240.000', font=MONOB, fill=INK, anchor='ra')
        if tl > 2.4:  # sello
            sp = ease((tl - 2.4) / 0.2); st = Image.new('RGBA', (440, 130), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
            sd.rounded_rectangle((4, 4, 436, 126), 18, fill=(200, 226, 146, int(245 * sp)), outline=(255, 255, 255, int(245 * sp)), width=6)
            sd.text((220, 65), 'POR MES', font=font('InterDisplay-Bold.otf', 72), fill=(29, 29, 31, int(245 * sp)), anchor='mm')
            st = st.rotate(-8, expand=True, resample=Image.BICUBIC); sc = 1.4 - 0.4 * sp
            st = st.resize((int(st.width * sc), int(st.height * sc)))
            lay.alpha_composite(st, (int(700 - st.width / 2), int(y0 + h_target + yoff + 110 - st.height / 2)))
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sh.putalpha(lay.split()[3].point(lambda v: v * 0.5))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)), (0, 0) if False else (0, 0)); img.alpha_composite(lay)

def footer(img, t):
    if t < 0.4 or t > TOTAL - 4.2: return
    T(img, 1, 0, 'Valores aproximados. Café y kilo relevados el 26/10/2026;', 26, 1500, weight='Medium', display=False, track=0, alpha=0.85)
    T(img, 1, 0, 'cafetera: precio de Mercado Libre al 02/12/2026.', 26, 1536, weight='Medium', display=False, track=0, alpha=0.85)

def ov(img, t, k, tl):
    if k not in (1, 7): top_grad(img)
    if k == 0:
        epi(img, tl, 0.0, '2 cortados por día en el bar', 470, dur_in=0.01)
        T(img, tl, 0.0, '$240.000', 200, 530, weight='Bold', rise=0, dur_in=0.01)
        T(img, tl, 0.0, 'por mes.', 80, 770, rise=0, dur_in=0.01)
    elif k == 1:
        ticket(img, tl)
    elif k == 2:
        epi(img, tl, 0.0, 'hecho en casa', 300)
        v = 240000 - (240000 - 27692) * ease_io(min(1, max(0, tl - 0.3) / 1.5))
        T(img, tl, 0.0, fmt_money(v), 170, 350, weight='Bold', rise=0, dur_in=0.15)
        T(img, tl, 1.9, 'por mes.', 72, 560, underline=True)
        T(img, tl, 2.3, '2 cafés por día · 30 días', 44, 670, weight='Medium', display=False, track=0)
    elif k == 3:
        epi(img, tl, 0.0, 'cuánto sale cada taza', 300)
        T(img, tl, 0.3, 'Kilo de café: $60.000', 70, 360)
        T(img, tl, 0.8, '÷ 130 tazas', 70, 460)
        T(img, tl, 1.3, '= $462 la taza', 110, 570, weight='Bold', underline=True)
    elif k == 4:
        T(img, tl, 0.1, '¿Y la cafetera?', 120, 330, weight='Bold')
    elif k == 5:
        epi(img, tl, 0.0, "De'Longhi", 300)
        T(img, tl, 0.1, 'Dedica EC685', 120, 350, weight='Bold')
        epi(img, tl, 0.6, '15 bares · lista en ~40 s · espuma para lattes', 520, size=32)
    elif k == 6:
        T(img, tl, 0.1, 'Se paga en', 90, 280)
        T(img, tl, 0.5, 'unos 3 meses.', 140, 380, weight='Bold', underline=True)
        T(img, tl, 2.0, '$632.000 por transferencia (20% OFF)', 48, 590, weight='SemiBold', display=False, track=-0.01)
        T(img, tl, 2.5, 'o 9 cuotas sin interés en Mercado Libre ($790.000)', 38, 660, weight='Medium', display=False, track=0)
    elif k == 7:
        T(img, tl, 0.1, 'Mandáselo al que', 92, 640, weight='SemiBold')
        T(img, tl, 0.4, 'vive en el bar.', 92, 750, weight='Bold', underline=True)
        pill(img, tl, 1.0, 'Escribinos por WhatsApp', 920)
    footer(img, t)

if __name__ == '__main__':
    render(shots, ov, f'{D}/v3_cuenta.mp4', TOTAL, audio=f'{D}/a3.wav')
