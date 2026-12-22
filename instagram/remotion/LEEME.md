# Reels con Remotion

Reel "La cuenta del bar" (pedido de Lucas, 14/12): estilo motion de su grabación de referencia.

```bash
cd instagram/remotion && npm install
npx remotion render src/index.ts LaCuenta /tmp/mudo.mp4 --crf=18 --concurrency=3
python3 sonido.py /tmp/mudo.mp4 ../../assets/img/ig/reels-dic/la-cuenta-remotion.mp4
```

- Fotos, recortes sin fondo, texturas y fuentes salen de `instagram/fotos` (publicDir).
- Se renderiza con chrome-headless-shell (remotion.config.ts): con el Chromium completo salían cuadros en mosaico.
- Las fuentes son locales (`fotos/fuentes`), porque ese navegador no sale a internet.
- `sonido.py` mezcla la música funk sintetizada con los efectos (whoosh, sellos, ka-ching, avión). Si cambian los tiempos en `src/LaCuenta.tsx`, actualizá `EFECTOS`.

## Tres reels más (14/12): Cafeteros, Cajon, Mananas

| Composición | Tema | Música (`musica2.py`) |
|---|---|---|
| `Cafeteros` | ¿Qué tipo de cafetero sos? (5 tipos, "comentá tu número") | `cafeteros` |
| `Cajon` | Regalos que terminan en el cajón | `cajon` (house + Jingle Bells, dominio público) |
| `Mananas` | Tu mañana SIN café vs CON café (comentá A o B) | `mananas` |

```bash
npx remotion render src/index.ts Cajon /tmp/mudo.mp4 --crf=18 --concurrency=3
python3 musica2.py cajon /tmp/mudo.mp4 ../../assets/img/ig/reels-dic/cajon.mp4
```

- Piezas comunes en `src/kit2.tsx` (stickers, números gigantes, barridos, confeti, barra de progreso).
- La música es sintetizada (sin derechos). Si cambian los tiempos de un reel, actualizá `CUES` en `musica2.py`.

## Reels de producto (22/12): ProductoBoton, ProductoEntra, ProductoQueCafe

Código en `src/producto`, sonido en `sonido_producto.py` (120 bpm, un pulso cada 15 cuadros). Si cambian los tiempos, actualizá los dos.

```bash
TRABAJO=/tmp/trabajo PY=python3 bash entregar-producto.sh boton   # o entra, o cafe
```

Los granos, la cápsula y los vasos son 3D propios, hechos con `instagram/blender/recortes.py`, y están en `instagram/fotos/producto`
(24 cuadros cada uno). `lado-sin-chorro.webp` es la foto de la máquina sin los chorros, para poder animarlos.

Estilo: sobrio, sin rebotes ni temblores (pedido de Lucas, 22/12). `instagram/blender/color_vasos.py <pngs> <salida> espresso largo cortado capuchino latte` suaviza la crema y pasa los vasos a webp.

## Serie 3D (22/12): S1 a S10

Piezas comunes en `src/producto/serie.tsx`; S1-S3 en `S1a3.tsx`, S8 y S10 en `S4a10.tsx`, los cinco con voz (S4, S5, S6, S7, S9) en `SVoz.tsx`.
Los tiempos de cada frase de la voz están en `src/producto/voces.ts`: los usan el video y el sonido (`sonido_serie.py`).

```bash
TRABAJO=/tmp/trabajo PY=python3 bash entregar-serie.sh S1 pausa
TRABAJO=/tmp/trabajo PY=python3 bash entregar-serie.sh S4 del-grano-a-la-taza voz/S4.mp3 4   # voz y cuadro donde entra; la música baja sola
```

Objetos nuevos: `instagram/blender/objetos.py` (grano que se deshace, montones, cápsula, pantalla, prensador, N°1) y `recortes.py leche|frasco`.
