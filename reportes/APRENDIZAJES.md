# Aprendizajes de Instagram — Café en tu Casa

Reglas que salen de los datos de @cafentucasa. Las lee el reporte semanal y las aplica
el Claude que diseña y programa el contenido. Cada regla dice de dónde sale y qué tan
firme es. Cuando un dato nuevo la contradice, se corrige acá.

Firmeza: **señal** (1–2 piezas) · **probado** (3+ piezas o 3+ semanas) · **regla** (se cumple siempre).

## Reels

| Regla | Por qué | Firmeza |
|---|---|---|
| El gancho va en el primer segundo y, si se puede, con un **número concreto** en pantalla ("$240.000 por mes"). Nunca el nombre del modelo solo. | Semana 19-25/10: el reel "Hacé la cuenta" ($210.000 vs $8.308) fue el único que pasó los 10 s de tiempo medio (10,7 s); el resto, 3,3 a 4,7 s. | probado |
| El dato que vende (precio, 20% OFF, beneficio) aparece antes del segundo 6. | Se miran 3 a 5 s: lo que va después del seg. 6 casi nadie lo ve. Reel Día de la Madre (16/10): 103 cuentas, 3,2 s. | probado |
| Duración objetivo: **9 s** (el reporte del 16/11 pide 7 a 9; la regla fija de la rutina es 9 a 12: 9 s cumple las dos). Antes 14 a 25. | 6+ reels medidos entre 98 y 177 vistas, todos abandonados antes de la mitad. Prueba de cápsulas (5/11, mismo tema): 7,7 s → 205 vistas; 13,1 s → 137; 18,5 s → 123. | probado (7 a 9 s: señal) |
| Reels de lista o información ("¿Entra en tu mesada?", "4 preguntas", "Pagaste") mueren a los 3 s: 63 a 83 vistas. Lo que retiene son historias con plata o conflicto ("Dos vecinos", 1.227) y el "por dentro" de la máquina (1.310). Para Navidad, como mucho un reel de lista o información por semana. | Semanas 2-15/11. Confirmado el 14/12: reel 8/12 "¿Alguien hace café?" (lista de 5 fiestas, 17,6 s) 272 vistas pero 2,4 s de tiempo medio y 85 % se va antes de los 3 s; 0 guardados. | probado |
| **Reels sin precio de entretenimiento o persona real** alcanzan ~3× la mediana de reels; los de producto con precio, 1×. (E1, cerrado 14/12: ganó.) | 30/11-13/12: Rubén ep.1 347, cápsulas 344, reel de Lucas 466, fiestas 272, "Mirá la crema" 131 → mediana 344 = 3,1× la base de 111 (reels 9/11-6/12); reel de la Dedica con precio 111 (1,0×). 3 de 5 pasan 3×. Vistas acumuladas, no a 72 h; % de no seguidores sin dato. | probado |
| Lucas en cámara, subido desde la app, sin guion ("¿Cuál es tu preferido?", 7/12): 466 vistas (4,2×), 13,1 s de tiempo medio, 8 guardados + 2 compartidos (10 de los 12 de la semana). Pedir uno por semana. | Una sola pieza: señal. Los reels programados de la misma semana: 2,4 s. | señal |
| Cierre en pantalla en el último segundo (no solo en el texto) y pedir compartir: "Mandáselo a …" + una pregunta fácil (A o B). | Guardados y compartidos en CERO dos semanas seguidas (12-25/10) con "Guardalo". | probado |
| Los reels con **historia y voz** (personajes, un conflicto con números) retienen mucho más que los de producto: ir por ahí. Arrancar con el conflicto en movimiento, no con un plano quieto. | "Dos vecinos" (plano, voz de Valeria, 31 s, 27-28/10): pierde 30 % en el primer segundo y queda en 47 % a los 5 s, pero después baja muy poco: 42 % a los 9 s, 33 % a los 19 s, 27 % a los 27 s. El 88 % de las vistas vino de la pestaña Reels (gente que no sigue la cuenta). La caída final es en el cierre "Comentá CAFÉ". | prueba |
| Los reels llevan música de fondo: lo-fi de `instagram/musica.py` (sin derechos), alternando los temas mañana, tarde y sobremesa. `filmar.mjs` la agrega sola. | Pedido de Lucas, 23/10: sin sonido son aburridos. El catálogo de Instagram vía Metricool da error. | regla |
| Sin montos en videos, salvo el reel de "la cuenta", que lleva los números en pantalla con fecha ("precios del sitio al 27/10") y "valores aproximados". | Los videos quedan viejos; la cuenta es el gancho que funciona. | regla |
| **Zona segura de los reels (1080×1920):** nada de texto ni dato en los 250 px de arriba (usuario) ni en los 350 px de abajo (texto y botones); a la derecha, nada más allá de x = 940 desde y = 1000 (columna de me gusta, comentar, compartir). Márgenes laterales de 150 px y el logo a 285 px del borde. | Reel de las cápsulas (19/11): "espera meses" se salía del cuadro y la grilla quedaba debajo de los botones. Se controla con un script que mide cada escena. | regla |
| **Prueba de duración (19/11):** reel de las cápsulas en 9 s contra 20 s con quiz, re-gancho a mitad y final que empalma con el principio (`instagram/reel-capsulas-kilo/`). Mismo texto y horario; se mide a las 72 h. Gana la de 20 s si duplica el tiempo medio sin perder más del 30 % a los 3 s. | Pedido de Lucas, 19/11. La skill `reels-script` pone el punto justo entre 15 y 35 s; nuestros datos dicen 9 s. | prueba |
| **Lo que depende de subir a mano no sale.** Todo reel que se pueda va programado en Metricool; a mano, solo lo que Metricool no puede hacer (historias con sticker). | 25-27/12: ninguno de los reels planeados para subir desde la app aparece publicado. | señal |
| Reel de fiestas "La mañana del 25" (24/12): 68 vistas, 5,2 s y 81 % saltea en 3 s. No repetir escenas de fiestas. | Una pieza, publicada en Nochebuena: 0,25× la base de 272. | señal |

## Carruseles

| Regla | Por qué | Firmeza |
|---|---|---|
| Carrusel de **dudas reales** > carrusel de producto con precio: FAQ "Lo que siempre nos preguntan" (11/11) 213 vistas contra "Dos cafés, un botón" (13/11) 87. Promedio 3 al 13/11 (3 piezas cada uno): carrusel 159 · foto Flow 97 · reel programado 73. | Reporte del 16/11. | probado |
| Carrusel con **cuenta de plata + quiz** ("Adiviná antes de deslizar: ¿A, B o C?, respuesta en la placa 4") es el mejor carrusel: "Dos vecinos" (10/12) 437 vistas = 2,6× la mediana de carruseles (168), 2,4 vistas por cuenta alcanzada, 1 guardado + 1 compartido. | Confirma que la plata con conflicto retiene también en carrusel ("Dos vecinos" reel 1.227 en octubre). | probado |
| Un carrusel "útil" no se guarda solo por pedirlo: "Café en grano en el súper" (11/12, con machete de gramos y "Guardalo para la próxima compra") 153 vistas (0,9×), 0 guardados; home office (9/12, humor sin producto) 157 (0,9×), 0. | Una semana, 2 piezas. Contradice la idea del backlog de que la guía del grano "se guarda". | señal |
| Priorizar carruseles con precios y comparativas: son lo que más alcanza. Precio en la primera placa. | Día de la Madre (13/10): 430 vistas. Semana 19-25/10: "Las 3 cafeteras, lado a lado" 249 vistas, "Dos cafeteras" 182; todos los reels 68-73. | probado |
| Fotos de ambiente (Google Flow) intercaladas con carruseles y reels, nunca dos del mismo tipo seguidas; marcadas como IA en Metricool y con precio cuando venden un modelo. | Pedido de Lucas, 23/10. | regla |
| Todo post con precio dice cómo pagar: transferencia o efectivo 20% OFF, o cuotas sin interés en Mercado Libre. No se combinan. | Para que nadie espere las dos cosas juntas. | regla |
| Solo modelos con stock. Hoy la Krups Roma está sin stock: no aparece en piezas nuevas (las piezas toman `DISP` en contenido.js). | Pedido de Lucas, 14/10. | regla |
| No decir "garantía oficial", "sellada de fábrica" ni "30 días para devolverla". Solo las políticas de Mercado Libre. | Pedido de Lucas, 14/10: no es así. | regla |

## Textos

| Regla | Por qué | Firmeza |
|---|---|---|
| Terminar con una pregunta fácil de contestar ("¿Vos sos de cortado o de latte?"). | 0 comentarios en la primera pieza. | señal |
| **No usar "Guardalo para comparar".** Cerrar con "Mandáselo a …" o "Guardalo: es/son …" con un motivo concreto. | 0 guardados en todas las piezas, 2 semanas seguidas (2-15/11), con "Guardalo para comparar". | regla (16/11) |
| No repetir el mismo tema dos días seguidos (ej. "transferencia o cuotas" + "dos formas de pagar"). | Calendario de octubre. | regla |
| Contenido de "cómo se compra" (pagos, envíos, pasos): como mucho 1 por semana. Los tips de café sirven más para guardar y compartir. | Hay 5 piezas de "cómo se compra" en 3 semanas. | señal |

## Horarios

| Regla | Por qué | Firmeza |
|---|---|---|
| Fotos y carruseles a las **10:00**, de lunes a viernes. | Mejor horario de Metricool: pico a las 10 todos los días hábiles. Test 10:00 contra 18:00 (3 al 13/11): fotos 102 vs 94,5; ninguna diferencia pasa el 30 %. | probado |
| **Reels a las 18:00** (prueba del 17/11 al 4/12, mínimo 3 reels de historia o con números). Se compara contra la mediana de los reels de la mañana (**112 vistas**), anotando las vistas a las 72 h. Si pasa el 30 % (146+), queda como regla; si no, vuelven a las 10:00. Primer reel de la prueba: Black Friday, lun 23/11 a las 18:00. | Revisión del 17/11 (7/10 al 16/11): mediana de reels de 16 a 22 h = 180 vistas (9 reels) contra 112 de 9 a 10 h (10 reels). Los cuatro mejores (1.330, 1.231, 205, 191) salieron de tarde o de noche. "Dos vecinos" el 27/10: 130 a las 9:00 y 1.231 a las 17:06 (puede ser otra versión del video). Confundido con el contenido: los reels de lista a las 18:00 murieron igual (66 y 83). | prueba |
| Lo que más pesa no es la hora sino el tipo de pieza: los carruseles a las 10:00 bajaron de ~286 vistas (octubre) a ~195 (noviembre) en el mismo horario, y cada pieza llega a 40–60 de los 813 seguidores. | Revisión del 17/11. | señal |
| Prueba de 21:00 con una pieza: foto "Tu rincón, tu ritual" (mié 25/11). El 23/11 se revisan la foto del 19 y el reel del 17; solo se cambia el horario si una diferencia pasa el 30 %. Metricool da acumulados, no el valor a las 72 h. | Reporte del 16/11. | prueba |
| Sábado y domingo: solo historias (la del domingo, solo si hay algo para preguntar). | La audiencia activa del finde es la mitad. | probado |
| Las historias salen solas desde Metricool. Si llevan sticker (encuesta, preguntas, cuenta regresiva), se programan con aviso al celular, nunca en borrador. | Semanas 12-18 y 19-25/10: las historias en borrador no salieron; la semana 19-25 no salió ninguna. | regla |
| Contar los créditos de Metricool antes de programar (20 por mes). | 26/10: el reel de las 10:00 figuró con error "límite de la cuenta" en Metricool. | regla |
| Una pieza de feed por día, como máximo. | Que no compitan entre sí. | regla |

## Estrategia de marca (19/11)

El concepto y la postura de venta están en `marca/ESTRATEGIA.md`: **"El lujo de todos los días"**, compra
emocional ("me lo merezco, lo quiero, puedo"), público de 40 a 60 años y "cápsulas no" como diferencia
principal. La sección 9 de ese archivo cruza la estrategia con estas reglas: si chocan, mandan los datos
de acá.

## Estrategia de diciembre (definida con Lucas el 17/11)

| Decisión | Elección |
|---|---|
| Objetivo | Alcance nuevo (gente que no nos sigue). |
| Público | El que se la compra para sí ("Este año, el regalo es para vos"). |
| Producto foco | Magnifica S (la Dedica acompaña). |
| Tono | Mixto: humor en el gancho y el cierre, datos sobrios en el medio. |
| Estética | **La de la marca, siempre**: blanco, gris claro, negro y un solo acento oliva. Se probó una paleta de colores de café y se descartó. |
| Mecánicas | Contador 3/7, frase al pie que invita a seguir, quiz con la respuesta en la placa siguiente, chat y ticket. |
| Precio | Solo al final del carrusel (penúltima o última placa). |
| Cierre | "Escribinos por WhatsApp" + una pregunta fácil (reemplaza a "Mandáselo a …" en los carruseles de diciembre). |
| Imágenes | Fotos de producto + escenas de Google Flow con nuestras cafeteras como referencia (marcar IA en Metricool). |
| Fotos ya programadas | Se dejan y los 5 carruseles se suman (17 de 20 créditos con Reyes). |
| Concepto (19/11) | "El lujo de todos los días": 3 piezas emocionales en los 3 créditos libres (4, 14 y 23/12). Ver `marca/calendario-dic-2026.md`. |

## Audiencia

- 56% hombres, 28% mujeres. 76% tiene entre 25 y 54 años; el grupo más grande es hombres de 45–54.
- 39% en CABA; después Mar del Plata, Córdoba y Rosario.
- En fechas de regalo (Día de la Madre, Día del Padre, Navidad) hay que hablarle al que compra el regalo.

## Precios para "la cuenta" (relevamiento 26/10/2026)

- Café en un bar: $3.000 a $5.400 (cortado / café con leche). Usamos **$4.000**.
- Kilo de café en grano: comercial ~$23.000 (La Virginia molido); especialidad $40.000 a $60.000 (Bonafide ~$56.600, tostadores $49.000-59.000; Lavazza grano $75.400). Usamos **$60.000** (Lucas: entre $40.000 y $80.000) y 130 tazas por kilo.
- Con esos valores: 2 cafés por día afuera = $240.000/mes; en casa ≈ $27.692/mes. Dedica se paga en ~3 meses; Magnifica S en ~6. Los valores viven en `assets/js/productos.js` (TIENDA) y los usa también la calculadora del sitio.

## Fechas que vienen

- **Día de la Madre: domingo 18/10/2026.** Piezas de regalo del lunes 12 al viernes 16.
- **CyberMonday: lunes 2 al miércoles 4/11/2026** (CACE; iProUP, Universal Assistance y Turismocity coinciden). Cyber Week hasta el 8/11.
- **Black Friday: viernes 27/11.** Pedir la propuesta el lunes 9/11 (dos semanas antes). No anunciar descuentos distintos al 20% por transferencia.
- Las fechas de entrega se confirman con Lucas; no se prometen en las piezas.
- Diciembre: Navidad y Reyes.

## Créditos de Metricool

- 20 por mes, historias incluidas; se gastan al publicarse. Borradores y errores no cuentan. Cambiar texto, video u hora de algo ya programado no gasta.
- Noviembre 2026: 20 de 20 (14 publicadas + 6 pendientes: 16, 17, 19, 23, 25 y 27). Las historias del finde de Black Friday se suben desde la app.
- Diciembre 2026 (al 19/11): 14 programadas (1, 2, 7, 8, 9, 10, 11, 15, 17, 18, 21, 22, 28 y 29/12) + el borrador del 3/12 = 15. Se suman 3 de la estrategia de marca (4, 14 y 23/12) = 18, más 2 reservados para Reyes = 20. **Diciembre queda lleno.**
- Las 2 piezas de noviembre de la estrategia de marca (24 y 30/11) no tienen crédito: se suben a mano desde la app de Instagram, o pasan a enero.
- Enero 2027 (al 17/11): 5 carruseles programados (5, 7, 12, 14 y 19/1, a las 10:00). Quedan 15 libres.
- Imágenes para Metricool: links públicos del repo en GitHub (raw.githubusercontent.com con el hash del commit). Metricool las copia a sus servidores al programar.

---
Última actualización: 14/12/2026 (semana 7-13/12: 2.511 vistas y 1.200 de alcance del 7 al 12/12, 813 seguidores, 12 guardados + compartidos; E1 y E2 cerrados). Anterior: 16/11/2026 (semana 9-15/11: 1.080 vistas, 531 alcanzadas, 24 interacciones, 813 seguidores; 0 guardados y compartidos). Anterior: 26/10/2026 (semana 19-25/10: 1.033 vistas, 435 alcanzadas, 28 interacciones, 812 seguidores; 0 guardados y compartidos por segunda semana).

- **28/12/2026 · Foco de venta (Lucas).** Cada posteo muestra la cafetera y vende una sola cosa: beneficio, característica, uso o lugar. Nombre del modelo arriba. Piezas en `instagram/maquina/enero-venta.html`, fotos `instagram/fotos/ms-*.jpg` (hechas con la foto real de la máquina como referencia: así salen bien las seis teclas).
- **No recomendar la Magnifica S para oficinas ni comercios.** El manual de la ECAM22.110 (misma familia) la limita a uso doméstico y excluye cocinas de personal en tiendas y oficinas. Falta confirmar en el manual de la ECAM11112B. Sí vale "trabajás desde casa".
- 28/12: Lucas pidió basar los posteos en los manuales de los tres modelos (uso, cuidados, diferenciales). Los datos con página y link están en `marketing/MANUALES.md`; lo que no esté ahí ni en `productos.js` no se publica.

- **28/12, estilo elegido por Lucas:** le gustaron "bastante todos" los diseños con letra gigante. Mezclar dos familias: fotos realistas de cocina (madera, paredes blancas, beige, crema y verdes; fondos vacíos en `instagram/fotos/escenas/`) y placas de color con texto, siempre en la línea Apple. **Sin amarillo ni naranja de fondo:** no va con la marca. Solo verdes y crema.

- **28/12, historias:** a Lucas no le gustaron las de fondo liso con lugar para stickers. No quiere encuestas ni deslizadores: solo link, y solo donde haga falta. Van con foto a pantalla completa y una frase gigante. El link de compra es la página del producto: abre con los botones "WhatsApp" y "Cuotas" fijos abajo.

- **28/12, historias A y B:** las de foto a pantalla completa le gustaron a Lucas; algunos textos le quedaron muy grandes. Opción A = `historias/enero-fotos/` (título gigante); opción B = `historias/enero-b/` (mismas fotos, letra más chica, frase con idea). Falta que elija. Su Magnifica S tiene los botones **negros**; las fotos los muestran plateados. Dijo que en las historias lo deja pasar.
- **28/12, historias, decisión de Lucas:** mezclar letra grande y letra chica en la misma tanda. Las definitivas están en `historias/enero-final/`.

- **30/12, banco de 33 ideas (canal agente-marketing, pedido de Lucas):** tanda 1 = ideas 3, 6, 8, 9, 10, 11, 13, 21, 25 y 26, en `assets/img/ig/ideas-1/`, textos en `CAPTIONS-IDEAS-1.md`. Sin programar. La 4 y la 16 esperan material real; la 19 ya sale el 20/1 (Dos a la vez). Corrección con el manual: descalcificar lleva unos 30 min más el enjuague, no 5.

- **30/12, reels de prueba (pedido de Lucas: "5 reels con 10 variantes cada idea… subir muchísimos"):** 50 videos en `assets/img/ig/prueba/`, motor en `instagram/prueba/`. Cada idea = 5 arranques × 2 estilos (a = cocina real, b = verdes y crema), para saber qué arranque y qué estilo retienen. Textos y orden de subida en `marketing/REELS-DE-PRUEBA-50.md`. Temas elegidos por los datos de diciembre: "¿Cuál es tu preferido?" 496 vistas, 9 guardados, 13,1 s; la cuenta y cápsulas, unas 350.
- **30/12:** 50 ideas nuevas en `marketing/IDEAS-50.md` (sin repetir las 33 ni enero).

- **30/12, "reels con todos los modelos que tenemos" (Lucas):** 50 reels de prueba más: 20 Dedica, 20 Krups Roma, 10 con las tres (`marketing/REELS-DE-PRUEBA-MODELOS.md`). Dedica y Krups siguen sin stock: los textos no invitan a comprar. Subirlos lo decide Lucas.

- **30/12, Lucas:** la Dedica y la Krups se consiguen "a pedido porque no tengo stock". Ya se pueden mostrar en contenido. El sitio ya dice "A pedido" en las dos (publicado el 30/12, pedido de cambios 12). Precios confirmados por Lucas ese día: Dedica $790.000 y Krups $1.145.299 en Mercado Libre.
- 30/12/2026: las 50 ideas de `IDEAS-50.md` ya están diseñadas (136 placas, `instagram/maquina/ideas-50.html`, textos en `marketing/CAPTIONS-IDEAS-50.md`). Nada programado; Lucas elige. Para placas nuevas usar `base-ideas.js`: ajusta solo el título para que no pise la máquina.
- 30/12/2026 (v2): Lucas pidió mejorar los diseños de las 50. Lo que cambió: fotos reales de café (`instagram/fotos/cafe/`, hechas en Canva) en lugar de vasos, granos y montañitas 3D; máquina más grande y recortada por abajo; títulos a la izquierda en parte de las placas; mesada panorámica que sigue al deslizar (22, 38 y 42, función `mesa(k)`); sombra de hojas real en los fondos verdes y crema. Canva corta por cuota si se piden muchos diseños juntos, y al armar varias páginas repite fotos: pedir de a una foto por diseño.
