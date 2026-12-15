"""Música para los 10 reels "lista" (src/Lista.tsx + src/reels.json).
Uso: python3 instagram/remotion/musica3.py <Id> video_mudo.mp4 salida.mp4   (Id = Pedis, Visitas, Familia, ...)
Usa el motor de musica2.py; los tiempos salen de reels.json, así música y efectos caen en el mismo cuadro que la imagen.
Todo es sintetizado (sin derechos); las canciones navideñas que suenan son de dominio público."""
import json, os, sys, subprocess, tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from musica2 import (Mezcla, poner, subida, impacto, barrido_lp, FX, FXG, AM, HOOK_AM, DMAY, HOOK_D, C_MAY, JB_ACORDES, JINGLE, guardar)

AQUI = os.path.dirname(os.path.abspath(__file__))
REELS = {r['id']: r for r in json.load(open(os.path.join(AQUI, 'src', 'reels.json')))}
T0, FINAL, FINAL_REVELA = 60, 150, 180
F = lambda c: c / 30

def arpegio(prog, pasos=((0, 0, 2), (3, 1, 1), (4, 2, 2), (6, 3, 2), (8, 2, 3), (12, 1, 2), (14, 0, 2))):
    """melodía simple con notas de cada acorde, una octava arriba"""
    def sube(n): return n[:-1] + str(int(n[-1]) + 1)
    return [[(p, sube(ac[i % len(ac)]), l) for p, i, l in pasos] for ac, _ in prog]

EM = [(['E4', 'G4', 'B4', 'D5'], 'E1'), (['A3', 'C#4', 'E4', 'G4'], 'A1'), (['E4', 'G4', 'B4', 'D5'], 'E1'), (['B3', 'D4', 'F#4', 'A4'], 'B1')]
GMAY = [(['G3', 'B3', 'D4', 'F#4'], 'G1'), (['D4', 'F#4', 'A4', 'C#5'], 'D2'), (['E4', 'G4', 'B4', 'D5'], 'E1'), (['C4', 'E4', 'G4', 'B4'], 'C2')]
FMAY = [(['F3', 'A3', 'C4', 'E4'], 'F1'), (['D4', 'F4', 'A4', 'C5'], 'D2'), (['A#3', 'D4', 'F4', 'A4'], 'A#1'), (['C4', 'E4', 'G4', 'A#4'], 'C2')]
DECK = [('G5', 1.5), ('F5', .5), ('E5', 1), ('D5', 1), ('C5', 1), ('D5', 1), ('E5', 1), ('C5', 1), ('D5', .5), ('E5', .5), ('F5', .5), ('D5', .5), ('E5', 1.5), ('D5', .5),
        ('C5', 1), ('B4', 1), ('C5', 4)] * 2

# estilo por reel: (progresión, gancho, estilo de batería, canción navideña)
ESTILOS = {
    'Pedis': (EM, arpegio(EM), 'funk', None), 'Flags': (EM, arpegio(EM, ((0, 3, 1), (2, 2, 1), (6, 0, 2), (8, 1, 2), (11, 2, 1), (12, 3, 3))), 'funk', None),
    'Visitas': (GMAY, arpegio(GMAY), 'house', None), 'Horas': (FMAY, arpegio(FMAY), 'house', None), 'Propositos': (C_MAY, arpegio(C_MAY), 'house', None),
    'Familia': (JB_ACORDES, None, 'navidad', JINGLE), 'Regalar': (C_MAY, None, 'navidad', DECK),
    'Signos': (DMAY, HOOK_D, 'pop', None), 'Mitos': (AM, HOOK_AM, 'pop', None), 'Entiende': (FMAY, arpegio(FMAY, ((0, 2, 3), (4, 3, 2), (8, 1, 3), (12, 0, 4))), 'pop', None),
}

def cues(r):
    k = r['dt'] / 90; T = lambda x: round(x * k); n = len(r['items'])
    fin = T0 + n * r['dt']; fx = [(F(T0) + .05, 'pop')]
    if r.get('modo') == 'libreta':
        for i, it in enumerate(r['items']):
            t0 = T0 - 3 + i * r['dt'] + 8
            fx += [(F(t0), 'pop'), (F(t0 + 22), 'scratch')] if not it.get('cumple') else [(F(t0), 'pop'), (F(t0 + 32), 'brillo')]
            if it.get('fuerte'): fx.append((F(t0 + 30), 'golpe'))
    else:
        for i, it in enumerate(r['items']):
            a = T0 + i * r['dt'] - 3; tipo = it.get('tipo', 'normal')
            if i: fx.append((F(a) - .2, 'whoosh'))
            fx.append((F(a + T(6)), 'pop'))
            if tipo == 'versus': fx += [(F(a + T(38)), 'whoosh'), (F(a + T(54)), 'golpe')]
            elif tipo == 'vf': fx += [(F(a + T(45)), 'impacto'), (F(a + T(45)), 'golpe')]
            elif tipo == 'flag': fx.append((F(a + T(30)), 'golpe'))
            elif it.get('sello'): fx.append((F(a + T(34)), 'golpe'))
            if it.get('brilla'): fx.append((F(a + T(36)), 'brillo'))
            if it.get('regalo'): fx.append((F(a + T(44)), 'pop'))
    fx.append((F(fin) - .25, 'whoosh'))
    if r['final'].get('revela'): fx += [(F(fin + 48), 'impacto'), (F(fin + 50), 'brillo'), (F(fin + 70), 'caja')]
    else: fx.append((F(fin + 30), 'brillo'))
    return {'drop': F(T0), 'fin': F(fin), 'fx': fx}

def tema(rid, dur):
    r = REELS[rid]; prog, gancho, estilo, cancion = ESTILOS[rid]; c = cues(r)
    m = Mezcla(dur); drop, fin = c['drop'], c['fin']
    shak = estilo in ('house', 'navidad'); casc = estilo == 'navidad'
    patron = (2, 6, 10, 14) if estilo == 'funk' else (0, 3, 6, 10, 12)
    bajo = (0, 3, 6, 10, 11, 14) if estilo == 'funk' else (2, 6, 10, 14)
    # intro filtrada con subida
    m.bateria(0, drop, clap_on=False, abierto=False, shak=shak)
    m.armonia(0, drop, prog, g=.7, bajo_on=False, patron=patron)
    poner(m.fx, subida(drop), 0, .8); poner(m.fx, impacto(), drop, .7)
    # cuerpo
    m.bateria(drop, fin, shak=shak, casc=casc)
    m.armonia(drop, fin, prog, patron=patron, bajo_patron=bajo, g=.85)
    if cancion:
        m.cancion_libre(cancion, drop, 'campana', 1.0)
        largo = sum(b for _, b in cancion) * 60 / 120
        if drop + largo < fin: m.cancion_libre(cancion, drop + largo, 'lead', .65)
    else:
        m.melodia(drop, drop + 8, gancho, inst='campana', g=.8)
        m.melodia(drop + 8, fin, gancho, g=.7)
    # cierre
    m.armonia(fin, dur, prog, modo='pad', bajo_patron=(0, 8))
    m.bateria(fin, dur, medio=True, casc=casc)
    if gancho: m.melodia(fin, dur, gancho, inst='campana', g=.6)
    for t, nombre in c['fx']: poner(m.fx, FX[nombre](), t, FXG.get(nombre, 1))
    return m.render(lambda x: barrido_lp(x, lambda s: 900 + 15000 * min(1, max(0, (s - .2) / (drop - .2))) ** 2 if s < drop else 18000))

def main(rid, entrada, salida):
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', entrada], capture_output=True, text=True).stdout)
    st = tema(rid, dur)
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav'); guardar(st, wav)
        if salida.endswith('.wav'): os.replace(wav, salida); return
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-i', entrada, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '23', '-preset', 'slow',
                        '-pix_fmt', 'yuv420p', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
    print('listo', salida)

if __name__ == '__main__':
    main(*sys.argv[1:4])
