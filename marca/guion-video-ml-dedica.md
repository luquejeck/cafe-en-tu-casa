# Video Mercado Libre — De'Longhi Dedica EC685 (blanca)

Formato: vertical 9:16, ~30 s, sin personas, sin voz (solo texto en pantalla + música suave).
Datos tomados de `assets/js/productos.js`.

| # | Seg. | Toma (solo la máquina) | Texto en pantalla |
|---|------|------------------------|-------------------|
| 1 | 0–4 | Frente de la Dedica sobre mesada clara, la cámara se acerca despacio. Luz de mañana. | **De'Longhi Dedica EC685** / Espresso de cafetería, en casa |
| 2 | 4–9 | Vista lateral: la cámara gira alrededor y muestra lo angosta que es. | **Solo 15 cm de ancho** / Entra en cualquier mesada |
| 3 | 9–14 | Primer plano de los 3 botones frontales; se encienden las luces. | **Lista en unos 40 segundos** / Sistema Thermoblock |
| 4 | 14–20 | Plano bajo: el portafiltro puesto y el espresso cayendo en una taza con crema. | **15 bares de presión** / Espresso simple o doble |
| 5 | 20–25 | Lanza de vapor quieta, como es en la realidad, soltando un poco de vapor (sin jarra). Alternativa: un cappuccino con espuma al lado de la máquina. | **Cappuccino System** / Leche caliente o espuma para cortados y lattes |
| 6 | 25–30 | Plano general 3/4 de la máquina con la taza servida al lado. | **Depósito de 1,1 L extraíble** · Café molido o pastillas E.S.E. / **Comprala acá en Mercado Libre** |

## Reglas para que Mercado Libre no lo rechace
- Mostrar solo lo que viene en la caja (no sumar molinillo, tazas como si fueran parte del producto, etc.).
- Nada de precios, cuotas, teléfonos, WhatsApp ni links en el video.
- El producto tiene que verse igual al real: mismo color, logo y botones.

## Cómo generarlo en Google Flow (labs.google/flow)

1. Nuevo proyecto → modelo **Veo** → formato **vertical 9:16**.
2. Modo **Ingredientes a video** (o **Fotogramas a video**): subí la foto real
   `assets/img/dedica.webp` (o una foto tuya de la máquina) para que respete logo, color y botones.
3. Pegá un prompt por toma (están en inglés porque Veo los entiende mejor). Cada clip sale de 8 s;
   después se recortan al tiempo del guion.
4. **No le pidas texto a Flow**: lo escribe mal. Los textos del guion se ponen después en la edición.
5. Si algún clip cambia el logo, los botones o el color, descartalo (Mercado Libre puede rechazarlo).

Base que va al final de todos los prompts:
> *The exact De'Longhi Dedica EC685 espresso machine from the reference image, white body with chrome details and black base, logo and three front buttons unchanged. No people, no hands, no text, no captions. Photorealistic product commercial, soft natural morning light, shallow depth of field, vertical 9:16.*

| # | Prompt |
|---|--------|
| 1 | The espresso machine stands on a light marble kitchen counter against a clean white wall. Slow dolly-in from a medium shot to a close-up of the front. Calm, premium mood. + base |
| 2 | Slow 90-degree orbit around the espresso machine on the marble counter, from the front to its side profile, revealing how slim and narrow it is. + base |
| 3 | Macro close-up of the three round front buttons on the top of the machine; their small lights turn on one by one. Gentle push-in. + base |
| 4 | Low-angle close-up under the portafilter: a rich espresso with golden crema pours in two thin streams into a small white ceramic cup on the drip tray. Light steam rises. Slow motion. + base |
| 5 | Static side close-up of the steam wand exactly as in the reference image: a straight chrome tube pointing straight down with a black plastic sleeve marked HOT MILK / CAPPUCCINO, attached to the right side of the machine. Only a thin, gentle wisp of steam comes out of the tip. No milk pitcher, no extra objects, the wand does not move. Locked-off camera. + base. Alternativa (si la lanza sigue saliendo mal): Macro close-up of a freshly made cappuccino with thick creamy milk foam in a white ceramic cup on the marble counter, the white espresso machine softly out of focus behind it. Slow push-in. + base |
| 6 | Three-quarter wide shot of the espresso machine on the marble counter with a freshly made cappuccino in a white cup next to it. Very slow pull-back, warm sunlight from a window. + base |

Cuando tengas los 6 clips, subilos a `marca/media/video-ml-dedica/` (o pasámelos) y los monto
a 9:16 con los textos del guion y música libre de derechos.
