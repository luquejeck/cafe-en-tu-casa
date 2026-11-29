"""Banda de sonido de "Los del PH", ep. 1, VERSIÓN 2 (dirección de arte "editorial cálida", sección 6):
ambiente real de mañana muy bajo debajo de todo (cocina, pájaros lejos), el molinillo y la crema que cae en
primer plano en el momento de deseo (4-8 s, la foto), y el lo-fi cálido de musica.py (tema "manana") bajo.
Mezcla a -14 LUFS (loudnorm en dos pasadas).

Uso (lo llama ph-ep1-v2-filmar.js):  python3 instagram/reels-dic/ph-ep1-v2-sonido.py eventos.json video.mp4

Los eventos (segundo exacto y tipo) salen de window.EVENTOS de ph-ep1-v2.html. Todo se sintetiza acá, sin
samples ni derechos de autor. Reusa de ph-ep1-sonido.py (v1) el molinillo, el aire, el olfateo, el toc-toc,
el whoosh y el acorde; suma el ambiente, el molinillo de cerca, la bomba, la crema, el platito y un "tic"
suave para los globos (en lugar del "pop", más de dibujo animado).
Sin voz: ElevenLabs no tenía créditos el 29/11; los diálogos van en globos.
"""
import importlib.util, json, os, re, subprocess, sys, tempfile
import numpy as np

aqui = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(aqui, ".."))
import musica as M  # noqa: E402

_spec = importlib.util.spec_from_file_location("ph_v1", os.path.join(aqui, "ph-ep1-sonido.py"))
V1 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(V1)

SR = M.SR
rng = np.random.default_rng(29)


def ambiente(segundos):
    """Cocina a la mañana: aire de la habitación, la heladera muy lejos y pájaros afuera."""
    n = int(segundos * SR); t = np.arange(n) / SR
    cuarto = M.pasabajos(rng.standard_normal(n), 380) * .5 + M.pasabajos(M.pasaaltos(rng.standard_normal(n), 2000), 6000) * .05
    cuarto /= np.abs(cuarto).max()
    heladera = np.sin(2 * np.pi * 50 * t) * .05 + np.sin(2 * np.pi * 100 * t) * .03
    pajaros = np.zeros(n + SR)
    tt = .3
    while tt < segundos:
        f0 = rng.uniform(2600, 4200); notas = rng.integers(2, 5)
        for k in range(notas):
            m = int(rng.uniform(.05, .11) * SR); u = np.arange(m) / SR
            f = f0 * (1 + rng.uniform(-.25, .25) * u / u[-1]) * (1 + .03 * np.sin(2 * np.pi * 38 * u))
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * u / u[-1]) ** 2 * rng.uniform(.4, 1)
            i = int((tt + k * .13) * SR); pajaros[i:i + m] += s
        tt += rng.uniform(.9, 2.2)
    pajaros = M.pasabajos(pajaros[:n], 5000)        # lejos: sin brillo
    pajaros /= max(1e-9, np.abs(pajaros).max())
    x = .55 * cuarto + .3 * heladera + .45 * pajaros
    return x / np.abs(x).max()


def molinillo_cerca(dur=1.35):
    """El mismo molinillo, de cerca: más crujido de grano y más presencia."""
    x = V1.molinillo(dur)
    n = len(x); crujidos = np.zeros(n)
    for _ in range(int(dur * 420)):
        i = rng.integers(0, n - 300); L = rng.integers(40, 220)
        crujidos[i:i + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(.3, 1)
    crujidos = M.pasaaltos(crujidos, 1800); crujidos /= np.abs(crujidos).max()
    t = np.arange(n) / SR
    y = x / np.abs(x).max() + .45 * crujidos * np.minimum(1, t / .05)
    y *= np.minimum(1, (dur - t) / .35).clip(0)
    return y / np.abs(y).max() * .62


def bomba(dur=2.9):
    """El zumbido de la bomba mientras sale el café, grave y parejo."""
    n = int(dur * SR); t = np.arange(n) / SR
    x = np.tanh(1.5 * (np.sin(2 * np.pi * 50 * t) + .5 * np.sin(2 * np.pi * 100 * t) + .2 * np.sin(2 * np.pi * 150 * t)))
    x = M.pasabajos(x, 600) * (1 + .1 * np.sin(2 * np.pi * 7 * t))
    x *= np.minimum(1, t / .25) * np.minimum(1, (dur - t) / .4).clip(0)
    return x / np.abs(x).max() * .16


def crema(dur=2.85):
    """La crema que cae en la taza: un chorro espeso, con burbujeo suave, en primer plano."""
    n = int(dur * SR); t = np.arange(n) / SR
    hilo = M.pasaaltos(M.pasabajos(rng.standard_normal(n), 3200), 280)
    hilo *= .75 + .25 * np.sin(2 * np.pi * 9 * t + rng.uniform(0, 6))
    burbujas = np.zeros(n)
    for _ in range(int(dur * 34)):
        m = 2400; i = rng.integers(0, n - m); u = np.arange(m) / SR
        f = rng.uniform(450, 1100) * (1 + 3 * u)
        burbujas[i:i + m] += np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-u * 70) * rng.uniform(.3, 1)
    # a medida que se llena la taza, el sonido baja de tono (más cuerpo)
    llena = np.clip(t / dur, 0, 1)
    x = hilo / np.abs(hilo).max() * (.55 + .2 * llena) + .5 * burbujas / max(1e-9, np.abs(burbujas).max())
    x = M.pasabajos(x, 5200)
    x *= np.minimum(1, t / .35) * np.minimum(1, (dur - t) / .5).clip(0)
    return x / np.abs(x).max() * .42


def platito():
    """La taza de cerámica que se apoya: un clic corto y opaco."""
    n = int(.35 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * a * np.exp(-t * d) for f, a, d in ((1850, 1, 40), (2900, .5, 55), (4300, .25, 70)))
    s += M.pasabajos(rng.standard_normal(n), 5000) * np.exp(-t * 300) * .4
    return s / np.abs(s).max() * .18


def tic():
    """Entrada de un globo: un toque de madera suave, nada de 'pop'."""
    n = int(.12 * SR); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * 980 * t) * np.exp(-t * 60) + .4 * np.sin(2 * np.pi * 1960 * t) * np.exp(-t * 90)
    return s * np.minimum(1, t / .002) * .07


def aire(dur=1.4):
    return V1.aire(dur) * .8


SON = {"molinillo": V1.molinillo, "molinillo_cerca": molinillo_cerca, "bomba": bomba, "crema": crema,
       "platito": platito, "aire": aire, "olfato": V1.olfato, "toc": V1.toc, "tic": tic,
       "whoosh": lambda: V1.whoosh() * .6, "acorde": V1.acorde}


def banda(eventos, segundos):
    n = int(segundos * SR); t = np.arange(n) / SR
    musica = M.componer("manana", segundos)[:n]
    musica = np.pad(musica, (0, n - len(musica)))
    fx = np.zeros(n + 4 * SR)
    for e in eventos:
        s = SON[e["tipo"]](e["dur"]) if "dur" in e else SON[e["tipo"]]()
        i = int(e["t"] * SR); fx[i:i + len(s)] += s[: len(fx) - i]
    fx = fx[:n]
    # el molinillo del principio (el "ruido" que despierta a Héctor) se oye a través de la pared
    pared = (t < 3.6)
    fx = np.where(pared, M.pasabajos(fx, 2200) * .6, fx)
    # el momento de deseo (la foto, 4,15 a 8,05 s): la música se corre y deja adelante molinillo y crema
    deseo = np.clip(np.minimum((t - 4.0) / .3, (8.2 - t) / .4), 0, 1)
    nivel = M.pasabajos(np.abs(fx), 6); nivel /= max(1e-9, nivel.max())
    mus = musica * .3 * (1 - .25 * nivel) * (1 - .55 * deseo)
    amb = ambiente(segundos) * .02 * (1 - .4 * (t > 14.95))
    mezcla = mus + fx + amb
    mezcla *= np.minimum(1, (segundos - t) / .3).clip(0)
    return mezcla / np.abs(mezcla).max() * .9


def loudnorm(entrada, salida_wav):
    """Normaliza a -14 LUFS integrados, pico -1,5 dBTP, en dos pasadas (lineal)."""
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", entrada, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True, check=True)
    m = json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])
    filtro = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", entrada, "-af", filtro, "-ar", "44100", salida_wav], check=True)


def main(ruta_eventos, video):
    eventos = json.load(open(ruta_eventos))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True, check=True).stdout)
    with tempfile.TemporaryDirectory() as tmp:
        crudo, wav, mp4 = (os.path.join(tmp, f) for f in ("crudo.wav", "banda.wav", "salida.mp4"))
        M.guardar(banda(eventos, dur), crudo)
        loudnorm(crudo, wav)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", video, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", mp4], check=True)
        os.replace(mp4, video)
    print(f"{os.path.basename(video)}: ambiente + música «manana» + {len(eventos)} efectos, {dur:.2f} s, -14 LUFS")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
