# Dirección de arte de los reels · "editorial cálida" (29/11/2026)

> Para todos los reels animados (series "Los del PH", "La cuenta de Rubén" y los que vengan). Sale de la
> revisión de las versiones 1 del 29/11: técnicamente bien, pero con estética de video institucional o
> infantil (trazo grueso, cachetes rosados, fondo gris frío, rebotes), que no le habla a alguien de 40-60 que
> está por gastar más de un millón en "el lujo de todos los días".

## La idea en una línea
**El humor en ilustración, el deseo en fotografía real.** La historia la cuentan personajes ilustrados con
elegancia; el momento en que da ganas (la crema que cae, la primera taza) es una foto real que se mueve.

## 1. Paleta y luz
- Fondo: crema cálido `#F3EEE6` y travertino `#E8DFD2`, nunca gris frío. Madera de roble claro `#D9C3A0`.
- Negro de la marca `#101012` para texto y la máquina; un solo acento oliva `#5b6e32` / `#A3C26A`.
- Luz de ventana: un degradé suave desde un costado (amarillo crema muy bajo) y sombras largas y difusas.
- Grano de película muy sutil (2-3 % de ruido) y viñeta leve en todo el reel.

## 2. Personajes
- Trazo fino (2-3 px a 1080), sin contorno negro grueso; formas planas con dos tonos (luz y sombra).
- Sin cachetes rosados ni ojos de dibujo animado: rasgos simples y adultos, pelo con canas, lentes finos.
- Ropa de la paleta: cárdigan beige, sweater de lana oliva, camisa crema, lino.
- Edades creíbles: 50-65. Elegantes, con humor, nunca ridículos.

## 3. Fotografía real (fotos de Flow en `instagram/fotos/`)
- Se usa en el momento de deseo, con un movimiento de cámara lento (zoom de 100 % a 108 % en 3 s), una
  capa de vapor animado suave y la misma viñeta.
- Transición ilustración → foto: un fundido de 8-10 cuadros, o un "match cut" (la taza dibujada se vuelve
  la taza real en la misma posición).
- Fotos disponibles: `manana-manos-taza.jpg` (crema cayendo en la taza, Magnifica S), `manana-sin-apuro-55.jpg`
  (hombre de 55 con su espresso), `pareja-domingo-60*.jpg`, `familia-cafe-mesa.jpg`, `dedica-regalo-navidad.jpg`.

## 4. Tipografía
- Inter, como el manual. Títulos 84-96 px, peso 600, interletra −0,03 em; el dato en 140-180 px.
- Menos cajas: el texto va directo sobre el fondo crema o sobre un velo oscuro en las fotos.
- Diálogos: globos blancos con sombra suave y una colita fina; nombre del personaje en versalitas oliva.

## 5. Movimiento
- Curvas suaves (ease in-out), sin rebotes ni sacudones. Cámara que se desliza o se acerca despacio.
- Cortes en el ritmo de la música; el primer cambio de plano antes de 1,5 s.

## 6. Sonido
- Ambiente real de mañana (cocina, pájaros lejos) muy bajo debajo de todo.
- El molinillo y la crema que cae, en primer plano en el momento de deseo.
- Lo-fi cálido de `instagram/musica.py`, bajo. Mezcla a −14 LUFS.

## 7. Lo que se mantiene
Zona segura (APRENDIZAJES.md), sin precio de la máquina, cierre "Mandáselo a…", y la duración del guion.

## 8. Qué cuentan los reels (Lucas, 29/11/2026)
- **Problemas de la vida real de la gente, resueltos con la cafetera.** Nunca problemas de la máquina
  (ruido, limpieza, que se rompe, que cuesta usarla). El reel de "Los del PH" ep. 1 (el ruido del molinillo)
  se pasó a borrador por esto.
- Le hablan al público de 40-60: el que se da el gusto, el que siempre piensa último en sí mismo, las mañanas
  a las apuradas, la casa que cambió, el momento propio del día.
- **Mínimo dos reels por mes con relato en off** hecho con ElevenLabs (voz rioplatense, cálida, adulta) y
  **siempre con música** de fondo (lo-fi de `instagram/musica.py`, bajo la voz).

## 9. Identidad de los reels de nicho (15/12/2026)
Pedido de Lucas: salir del look "plantilla de IA" y que se vea la marca. Base en `instagram/remotion/src/astra/base.tsx`.
- **Sin cabecera de plantilla**: nada de etiqueta de sección, contador "01 / 05" ni barra de avance arriba.
- **Solo Inter** (como el manual). Nada de serif cursiva ni letra manuscrita. Lo destacado va en Inter 800.
- **Resaltador oliva** (#A3C26A) detrás de la frase clave, que se pinta palabra por palabra (estilo "Marker" de la marca).
- **El punto oliva es la firma**: logo chico arriba en todo el video, punto final de los títulos en oliva, la
  transición es el punto que crece y tapa la pantalla, y el cierre es un botón negro con punto + el logo completo.
- **Fondos solo de la marca**: crema #F3EEE6, travertino #E8DFD2, claro #F5F5F7, negro #101012 u oliva #5B6E32.
- **Legibilidad**: el gancho se lee desde el primer cuadro; cada texto queda en pantalla al menos ~2 s después de
  terminar de entrar; nada importante debajo de y=1450 (ahí van el texto y los botones de Instagram).
- **Ajuste 15/12 (Lucas: "más llamativo, sin perder la marca")**: punto intermedio entre limpio y expresivo.
  Palabras gigantes en Inter 800 que corren detrás de fotos y textos (una en contorno oliva y otra rellena), golpe
  de cámara con sonido de impacto en cada cambio de escena, barrido diagonal oliva, renglón destacado inclinado
  (rompe el eje), fotos con bloque oliva desplazado detrás (tipo riso) y palabras que entran con rebote.

**Decisión 15/12 (Lucas):** entre las tres versiones (Astra original, marca prolija, marca expresiva), se queda con el **estilo Astra**. Los reels de nicho vuelven a: Playfair cursiva para la palabra clave, DM Mono en etiquetas, un color de acento por video y palabras que entran con desenfoque. Se mantienen los arreglos de lectura y superposición, el logo arriba y en el cierre, y sin barra de avance. La capa expresiva (palabras gigantes, sacudón, barridos) queda apagada; los golpes de sonido se reactivan con `GOLPES=True` en `musica_astra10.py`.
