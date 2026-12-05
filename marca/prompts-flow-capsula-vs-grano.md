# Prompts de Google Flow: "Cápsula vs. grano" (versión detallada)

## Por qué salían raros los videos

1. **Le pedíamos física difícil** (granos cayendo, rebotando, moviéndose solos). Veo no resuelve bien muchas cosas chicas en movimiento: por eso los granos flotaban.
2. **El prompt no fijaba la estética**: Flow elegía la luz, los colores y el fondo, y cada toma salía distinta y con un look de anuncio genérico.
3. **El texto le pedía a la vez la imagen y el movimiento.** Si la imagen sale mal, el video sale mal.

## El método nuevo: primero la imagen, después el movimiento

1. **Generá la IMAGEN** en Flow con el prompt largo de cada toma. Hacé 4 variantes y elegí la mejor.
   En las tomas con la máquina, sumá `assets/img/magnifica-s-1.webp` como referencia (Ingredients).
2. **Revisala de cerca:** la máquina igual a la real, sin logos inventados, sin piezas de más, con los colores de la marca.
3. **Animala** con *Frames to video* usando esa imagen como primer cuadro y el prompt corto de MOVIMIENTO.
4. **Regla de oro del movimiento:** se mueve **una sola cosa** (el líquido, el vapor o la cámara), a **velocidad real**, nunca en cámara lenta. Todo lo demás queda quieto.

Algunas tomas van **solo como imagen**: el movimiento (acercamiento lento) lo hago yo en la edición. Salen perfectas y no gastan créditos de video.

---

## 1 · Gancho: una cápsula contra un puñado de grano · SOLO IMAGEN

**Imagen**
```
Vertical 9:16 photorealistic editorial still-life photograph for a premium home-coffee brand aimed at adults aged 40 to 60. Eye-level close-up on a light grey honed stone kitchen countertop. On the left third, one single plain brushed-silver aluminum coffee capsule with no logo and no printing, standing upright on its flat base. On the right third, a small generous mound of whole medium-roast coffee beans, evenly roasted, matte to slightly satin, realistic size and shape, every bean resting on the counter. Generous empty space between and above them for text. Background: softly out-of-focus matte white wall and the corner of a light oak shelf, with a small olive branch in a clear glass vase as the only green accent, far in the background. Lighting: soft natural morning window light from the left, slightly warm, gentle long soft shadows to the right, delicate highlight along the capsule's edge. Lens: 100mm macro, f/4, natural depth of field. Color palette strictly white, light grey, black, warm coffee browns and one muted olive green; no saturated colors, no teal-and-orange grading. Clean, calm, true-to-life color grade, low contrast, slightly lifted shadows, very fine film grain. Physically accurate, real objects, nothing floating. No people, no hands, no text, no logos, no brand names, no CGI look.
```

## 2 · Lo que trae una cápsula · SOLO IMAGEN

**Imagen**
```
Vertical 9:16 photorealistic top-down editorial photograph on a light grey honed stone countertop. In the center, one plain brushed-silver coffee capsule with no logo, cut cleanly in half lengthwise and lying on its side, revealing a small, compact amount of very fine dry dark ground coffee inside. Beside it, a few loose grains of the same fine ground coffee and, at a respectful distance on the right, three whole medium-roast coffee beans resting flat on the counter. Lots of clean empty space at the top of the frame for text. Soft natural daylight from a window at the top left, gentle soft shadows, accurate metallic reflections on the cut aluminum edge. 100mm macro lens, everything sharp, overhead flat-lay composition. Palette strictly white, light grey, black and warm coffee browns; neutral true-to-life grade, low contrast, very fine film grain. Physically accurate, nothing floating. No people, no hands, no text, no logos, no brand names, no CGI look.
```

## 3 · El grano en la tolva de la Magnifica S · IMAGEN + video opcional

**Imagen** (con `magnifica-s-1.webp` como referencia)
```
Vertical 9:16 photorealistic close-up photograph looking down at a slight angle into the open bean container on top of a black De'Longhi Magnifica S super-automatic espresso machine, model ECAM11112B, exactly as in the reference image: matte black body, same lid, same proportions. The bean container is filled with whole medium-roast coffee beans, realistic size, resting naturally, slightly glossy with natural oils. The lid of the container is open and rests behind it. The edge of the machine's top and a light grey stone countertop are visible, softly out of focus. Soft natural morning window light from the left, slightly warm, gentle shadows inside the container, subtle highlights on the beans. 85mm lens, f/4, natural depth of field. Palette strictly black, white, light grey and warm coffee browns, with one small out-of-focus olive branch in a glass vase in the background as the only green accent. Clean true-to-life grade, low contrast, very fine film grain. Do not add or remove any part of the machine. No people, no hands, no text, no logos other than the machine's own small original logo, no CGI look.
```

**Movimiento** (Frames to video, con la imagen elegida)
```
Locked-off tripod camera with an extremely slow push-in, about 3% over the whole clip. The coffee beans stay completely still; nothing in the scene moves except the camera. Real-time speed, no slow motion. Natural light stays constant. Sound: quiet kitchen room tone and the low mechanical whirr of a built-in conical coffee grinder starting, no music, no voices. No new objects appear, nothing changes shape.
```

## 4 · El espresso saliendo (toma estrella) · IMAGEN + VIDEO

**Imagen** (con `magnifica-s-1.webp` como referencia)
```
Vertical 9:16 photorealistic close-up photograph at the height of the cup, framed on the coffee outlet of a black De'Longhi Magnifica S super-automatic espresso machine, model ECAM11112B, exactly as in the reference image: matte black body, the original adjustable dual coffee spout in silver-grey, the silver drip tray grille below. A small clear double-walled glass espresso cup sits centered on the drip tray grille, directly under the two spout outlets, already one-third full of espresso with a thick hazelnut-colored crema on top. Background: softly out-of-focus light grey stone countertop and matte white kitchen wall, a hint of an olive branch in a glass vase far behind as the only green accent. Soft natural morning window light from the left, slightly warm, gentle soft reflections on the glass and on the metal spout, no hard highlights. 100mm macro lens, f/3.5, natural depth of field, sharp focus on the spout and the cup. Palette strictly black, white, light grey and warm coffee browns; clean true-to-life grade, low contrast, very fine film grain. Do not add or remove any part of the machine; only two spout outlets. No people, no hands, no text, no logos other than the machine's own small original logo, no CGI look.
```

**Movimiento**
```
Locked-off tripod camera, completely static. Two thin, steady, continuous streams of dark espresso flow from the two spout outlets straight down into the glass cup at natural real-time speed, like real espresso: slightly honey-like, no splashing. The level of espresso in the glass rises slowly and the hazelnut crema on top thickens and lightens in color. Wisps of faint steam rise from the cup. Everything else stays perfectly still: the machine, the cup position, the light. No slow motion, no extra streams, no liquid outside the cup. Sound: soft hum of the machine pump and the gentle trickle of espresso into glass, quiet kitchen room tone, no music, no voices.
```

## 5 · La crema de cerca · IMAGEN + VIDEO

**Imagen**
```
Vertical 9:16 photorealistic top-down macro photograph of a freshly made espresso in a simple matte white ceramic cup on a matching white saucer, resting on a light grey honed stone countertop. The espresso has a thick, fine-bubbled hazelnut and caramel colored crema with natural darker tiger striping, filling the cup to just below the rim. A small stainless steel spoon lies on the saucer. A few whole coffee beans rest on the counter near the saucer. Soft natural window light from the top left, slightly warm, delicate soft shadow of the cup to the right, a subtle soft reflection on the crema. 100mm macro lens, overhead, everything sharp. Palette strictly white, light grey and warm coffee browns; clean true-to-life grade, low contrast, very fine film grain. No people, no hands, no text, no logos, no latte art, no CGI look.
```

**Movimiento**
```
Locked-off overhead camera with an extremely slow push-in, about 3% over the clip. Thin, gentle wisps of steam rise from the espresso and drift slowly to the right. The crema settles very subtly. The cup, saucer, spoon and beans do not move at all. Real-time speed, no slow motion. Sound: quiet morning kitchen room tone, a distant soft clink of a cup, no music, no voices.
```

## 6 · Cierre: la máquina en una cocina real · IMAGEN + VIDEO

**Imagen** (con `magnifica-s-1.webp` como referencia)
```
Vertical 9:16 photorealistic editorial interior photograph of a calm, real, tidy modern kitchen in a Buenos Aires apartment on a weekday morning. A black De'Longhi Magnifica S super-automatic espresso machine, model ECAM11112B, exactly as in the reference image, stands on a light grey honed stone countertop against a matte white wall, seen in three-quarter view from slightly above counter height. Beside it on the counter: a matte white ceramic cup of cappuccino with a simple heart of milk foam, a small clear glass jar of whole coffee beans, and a small olive branch in a clear glass vase as the only green accent. A light oak shelf with a couple of white cups is softly visible. Soft natural morning sunlight enters from a window on the left, slightly warm, creating gentle long soft shadows across the counter. 50mm lens, f/2.8, the machine sharp and the background gently out of focus. Generous calm empty space in the upper third for text. Palette strictly white, light grey, black, warm coffee browns, light oak and one muted olive green; clean true-to-life grade, low contrast, slightly lifted shadows, very fine film grain. Lived-in but uncluttered, believable home, not a showroom. Do not add or remove any part of the machine. No people, no hands, no text, no logos other than the machine's own small original logo, no CGI look.
```

**Movimiento**
```
Tripod camera with a very slow, smooth push-in toward the machine, about 4% over the whole clip. A thin wisp of steam rises gently from the cappuccino cup. The sunlight stays constant. Nothing else moves: the machine, the cup, the jar, the vase and the shelf stay perfectly still and keep their exact shapes. Real-time speed, no slow motion. Sound: quiet morning kitchen room tone, faint birds outside the window, no music, no voices.
```

---

## Checklist antes de quedarte con una toma

- [ ] La máquina es igual a la real: color, dial, botones, una sola salida doble, sin piezas de más.
- [ ] Sin logos ni letras inventadas (en la cápsula, en la taza, en el frasco).
- [ ] Colores de la marca: blanco, gris, negro, marrones del café y un solo verde oliva.
- [ ] Luz de ventana suave, nada de fondos negros de estudio ni reflejos de neón.
- [ ] En el video se mueve una sola cosa y a velocidad real. Si algo flota, se deforma o aparece de la nada, se descarta.
- [ ] Nada que parezca render 3D.

## Cómo lo armo después (~12 s)

| s | Toma | Texto |
|---|---|---|
| 0–2,5 | 1 | **Cápsula vs. grano**: ~5 g contra 7–9 g de café por espresso |
| 2,5–4,5 | 2 | "Molida y sellada meses antes." |
| 4,5–6,5 | 3 | "El grano se muele **en el momento**." |
| 6,5–9,5 | 4 → 5 | "Recién molido, el aroma está entero." |
| 9,5–12 | 6 | "Café de cafetería, en tu casa." · ¿Cápsula o grano? Comentá · WhatsApp |
