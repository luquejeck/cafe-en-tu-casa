# Ventas: de Instagram a WhatsApp a la venta · 28/11/2026

> Lo arma el agente de Ventas para el Plan para revivir Instagram. Base: `marketing/DIAGNOSTICO-2026-11-28.md`,
> `marca/ESTRATEGIA.md`, `marca/guiones-whatsapp.md`, `index.html` y `assets/js/productos.js`.
> **Cómo se mide (decisión de Lucas):** sin analytics del sitio. Se cuentan los WhatsApp que llegan con
> "Hola, vengo de Instagram." Meta norte de `GERENCIA.md`: 5 por semana. Hoy: sin medir.

Precios usados en este documento (del sitio, 28/11): Magnifica S $1.499.367 en ML (9 cuotas de $166.596) o
**$1.199.494 por transferencia**; Dedica EC685 $790.000 en ML (9 cuotas de $87.778) o **$632.000 por
transferencia**. Krups Roma **sin stock**: no se ofrece en ninguna placa. Si cambian en `productos.js`,
cambian también acá y en las placas.

---

## 1. El embudo, paso por paso

| # | Paso | Qué pasa hoy | Dónde se pierde la gente | Qué cambiar |
|---|---|---|---|---|
| 1 | **Reel o pieza** | 19 de 21 piezas son avisos con precio. Llegan a 22-60 cuentas. | No hay a quién convertir: casi nadie nuevo nos ve. | Lo resuelven Creativo y Crecimiento (E1, E2). Ventas solo pone el **cierre** (ver 1.5). |
| 2 | **Perfil** | El nombre no tiene palabra clave; la bio no dice qué hacer en el celular. | El que llega desde un reel de humor no entiende en 3 s qué vendemos. | Nombre con "Cafeteras", bio de 3 líneas (ver 1.1). |
| 3 | **Destacadas** | Propuestas en `guiones-whatsapp.md` 6 (Elegí, Cápsulas no, Mañanas, Clientes, Comprar, Tips), no consta que estén armadas. | Seis son muchas; las dudas que frenan (precio, envío, cuál) no están a un toque. | Cuatro: **Precios, Envíos, Cuál elegir, Clientes** (ver 1.2). |
| 4 | **Link de la bio** | Sin UTM: no hay forma de saber que la consulta vino de Instagram. | Medición: perdemos todo el dato. | Un solo link con `utm_source=instagram` (ver 1.3). El sitio ya lo reconoce (ver sección 2). |
| 5 | **Primera pantalla del sitio (celular)** | Probada a 390 × 844 con Playwright: barra de Black Friday, logo, **una foto que ocupa casi la mitad**, título "Tu casa merece café de verdad", botón "Ver cafeteras". | **No hay precio ni botón de WhatsApp visible** (el flotante aparece recién al scrollear; arriba hay un ícono chico). Dice qué es, pero no cuánto sale ni cómo escribir. | Tres cambios concretos (ver 1.4). |
| 6 | **WhatsApp** | Guiones buenos, pero no se sabe de dónde viene cada uno, y el seguimiento está a "3 o 4 días". | Sin rotular, no se puede contar; sin un seguimiento definido, el que "lo piensa" se enfría. | Mensaje precargado "Hola, vengo de Instagram." (hecho), etiqueta en WhatsApp Business, un solo seguimiento a los 2-3 días (sección 4). |
| 7 | **Venta y después** | Se despacha y se pide testimonio "una o dos semanas después". | No hay guía de primer uso ni pedido de referido: el cliente feliz no trae a nadie. | Guía de primer uso, testimonio, referido con un kilo de grano (sección 3). |

### 1.1 Perfil

**Nombre del perfil** (el campo "Nombre", que Instagram usa en la búsqueda; el @ no se toca):

> **Café en tu Casa · Cafeteras en grano**

(36 caracteres; el límite es 64. Instagram deja cambiar el nombre 2 veces cada 14 días: hacerlo una vez y
dejarlo.)

**Bio** (3 líneas, 122 caracteres con saltos; el límite es 150):

> Cafeteras De'Longhi de café en grano para tu casa
> Te ayudamos a elegir la tuya · Envío gratis
> Precios y WhatsApp acá abajo

Por qué así: línea 1 = qué vendemos (con las palabras que la gente busca: cafetera, De'Longhi, grano);
línea 2 = por qué a nosotros (ayudamos a elegir, no apuramos; envío gratis es cierto según el sitio);
línea 3 = qué hacer. Sin precio en la bio: el precio cambia y queda viejo; vive en la destacada y en el sitio.

**Botones de contacto del perfil:** dejar activo el botón de **WhatsApp** del perfil de empresa (si no está,
se agrega desde "Editar perfil > Opciones de contacto"). Ese botón no precarga texto: por eso el primer
mensaje de WhatsApp pregunta cómo nos conoció (sección 4).

### 1.2 Destacadas (4, en este orden)

Portadas: fondo blanco, ícono de línea negro, acento oliva, como el resto de la marca. Cada placa es una
historia 1080 × 1920 con un solo mensaje. Todas las placas con link llevan el sticker de enlace con UTM.

**1. Precios**

| Placa | Texto | Sticker |
|---|---|---|
| 1 | **Cuánto sale cada una** · Precios del 28/11. Los de hoy, siempre en el link. | — |
| 2 | **De'Longhi Magnifica S** · Superautomática: muele el grano y te sirve el café con un botón. · $1.199.494 por transferencia · o 9 cuotas sin interés de $166.596 en Mercado Libre | Enlace "Ver Magnifica S" → `https://cafe-en-tu-casa.vercel.app/magnifica-s.html?utm_source=instagram&utm_medium=social&utm_campaign=destacada-precios` |
| 3 | **De'Longhi Dedica EC685** · Espresso manual, solo 15 cm de ancho. · $632.000 por transferencia · o 9 cuotas sin interés de $87.778 en Mercado Libre | Enlace "Ver Dedica" → `https://cafe-en-tu-casa.vercel.app/dedica.html?utm_source=instagram&utm_medium=social&utm_campaign=destacada-precios` |
| 4 | **¿Por qué el 20% por transferencia?** · Porque nos ahorramos la comisión y te la pasamos a vos. Siempre, no es una promo. | Enlace "Escribinos" → `https://wa.me/5491136567560?text=Hola%2C%20vengo%20de%20Instagram.%20Quiero%20saber%20precios.` |

(Si cambia un precio en `productos.js`, se rehacen las placas 2 y 3 el mismo día. La placa 4 hay que
confirmarla con Lucas: si el 20% no es "siempre", se saca "Siempre, no es una promo".)

**2. Envíos**

| Placa | Texto | Sticker |
|---|---|---|
| 1 | **Envío gratis a todo el país** · Por Mercado Envíos. | — |
| 2 | **Cómo es** · Pagás por transferencia o en Mercado Libre → despachamos el mismo día hábil si el pago entra antes de las 15 h → te pasamos el número de seguimiento. | — |
| 3 | **¿Cuándo llega?** · Depende de tu zona y del correo. Te mandamos el seguimiento para que lo veas vos. | — |
| 4 | **Comprando por Mercado Libre tenés Compra Protegida.** · Si no recibís lo que compraste, te devuelven la plata. | Enlace "Preguntanos" → `https://wa.me/5491136567560?text=Hola%2C%20vengo%20de%20Instagram.%20Tengo%20una%20consulta%20sobre%20el%20env%C3%ADo.` |

(No se pone fecha de llegada. "Despacho el mismo día hábil antes de las 15 h" está en la FAQ del sitio: si
deja de ser cierto, se saca de las dos partes.)

**3. Cuál elegir**

| Placa | Texto | Sticker |
|---|---|---|
| 1 | **¿Cuál es para vos?** · Tres preguntas y lo sabés. | — |
| 2 | **¿Querés apretar un botón y listo?** → Magnifica S. Muele el grano en el momento y te lo sirve sola. | — |
| 3 | **¿Te gusta hacerlo con tus manos?** → Dedica. Dosificás, tampeás y ves caer el espresso. Ocupa 15 cm. | — |
| 4 | **¿Todavía no sabés?** · Hacé el test de un minuto, o contanos cómo tomás el café y te recomendamos. Si te sirve la más barata, te lo decimos. | Enlace "Hacer el test" → `https://cafe-en-tu-casa.vercel.app/elegir.html?utm_source=instagram&utm_medium=social&utm_campaign=destacada-elegir` |

**4. Clientes**

Se arma **recién cuando haya 2 testimonios reales con permiso por escrito** (ver "Testimonios" en la sección 3). Mientras
tanto no existe: una destacada "Clientes" vacía o con una sola placa juega en contra.

| Placa | Texto |
|---|---|
| 1 | **Lo que nos dicen** |
| 2-n | Captura o foto del cliente con su frase **textual**, nombre de pila (si lo autorizó) y modelo. Una por placa. |
| última | **¿Querés la tuya?** · Te ayudamos a elegir. Sticker de enlace a WhatsApp con el texto precargado de Instagram. |

### 1.3 El link de la bio

Un solo link, a la portada (donde se ven las dos cafeteras y su precio):

> `https://cafe-en-tu-casa.vercel.app/?utm_source=instagram&utm_medium=social&utm_campaign=bio`

Para todos los demás links desde Instagram (historias, destacadas, mensajes directos), el mismo patrón
cambiando solo `utm_campaign` (`historia-AAAA-MM-DD`, `destacada-precios`, etc.). **Lo único que el sitio
lee es `utm_source=instagram`**; lo demás queda para que Lucas reconozca el link a simple vista. No hay
analytics: los parámetros no se mandan a ningún lado.

Links directos a WhatsApp desde Instagram (sticker de historia, mensaje directo): siempre con el texto
precargado, así también cuentan:

> `https://wa.me/5491136567560?text=Hola%2C%20vengo%20de%20Instagram.`

### 1.4 Primera pantalla del sitio, en el celular

Lo que ve alguien que toca el link desde Instagram (captura a 390 × 844, como un iPhone 13):

- **Qué es:** sí ("Cafeteras superautomáticas y espresso para tu casa" + "Tu casa merece café de verdad").
- **Cuánto sale:** **no.** El primer precio aparece después de la franja de beneficios y el catálogo.
- **Cómo escribir:** **casi no.** Solo un ícono de WhatsApp chico en la barra. El botón flotante se esconde
  hasta pasar el 60% de la pantalla.

Propuestas (no implementadas: el encargo fue no tocar más nada del sitio; quedan para que el Gerente y
Lucas las aprueben):

1. **Una línea de precio bajo el subtítulo, visible en celular:**
   "Desde $632.000 por transferencia · o hasta 9 cuotas sin interés". Calculada desde `productos.js`
   (el mínimo de `P.transferencia` entre los modelos con stock), para que nunca quede vieja.
2. **Cambiar el segundo botón del hero en celular:** en lugar de "Cómo comprar y pagar", un botón verde
   "Te ayudamos a elegir por WhatsApp" (`data-wa-general`, ya toma el "vengo de Instagram").
   "Ver cafeteras" queda como botón principal.
3. **Foto del hero más baja en celular** (de ~4:3 a ~16:9): hoy empuja el botón al borde inferior de la
   pantalla. Con la foto más baja entran título, precio y los dos botones sin scrollear.
4. Opcional: si la visita viene de Instagram (`VIENE_DE_IG`), mostrar el botón flotante de WhatsApp desde
   el primer momento.

**Para el Gerente, por la regla de no presionar:** la barra de Black Friday muestra "Termina en 2d 04:34:45"
junto a "20% OFF transferencia". El 20% por transferencia sigue igual después del 30/11 (en `productos.js`
el descuento de Black Friday es el mismo que el de siempre), así que la cuenta regresiva da a entender que
el descuento se termina y no es así. Es urgencia falsa. La fecha de fin es real y la barra se apaga sola
el 1/12, pero propongo sacar el "Termina en" (o la barra entera) por los dos días que le quedan. No lo
toqué.

### 1.5 Cierres de los textos (para Creativo y Productor)

Una sola línea al final, nunca el bloque de precio. Según el tipo de pieza:

| Tipo de pieza | Cierre |
|---|---|
| Reel de humor o historia (E1) | "Mandáselo a ese amigo que todavía toma café de cápsula." / "Mandáselo a quien te hace el café a la mañana." (sin link, sin precio) |
| Educativo / guardable | "Guardalo para la próxima vez que compres grano." |
| Comparación | "¿Cuál es la tuya? Te ayudamos a elegir por WhatsApp. Link en la bio." |
| Pieza de venta (máx. 1 de cada 5) | "Precios y cuotas en el link de la bio. Si no sabés cuál, escribinos y te ayudamos a elegir." |
| Historia | Sticker de enlace con UTM (web) o `wa.me` con "Hola, vengo de Instagram." Texto del sticker: "Escribinos" o "Ver precios". |
| Respuesta a un comentario que pregunta precio | "¡Hola! Te paso todo por mensaje privado así te ayudo a elegir." Y por DM: el link de la portada con `utm_campaign=dm`. |

---

## 2. Medición: "Hola, vengo de Instagram."

**Implementado en `assets/js/productos.js`** (único archivo del sitio que cambió; sin commit, en la rama
`claude/funny-rubin-8e9bnn`, para que Lucas lo publique):

- Si la visita llega con `?utm_source=instagram`, **todos** los links de WhatsApp del sitio (barra, menú,
  botones de compra, consulta sin stock, test de `elegir.html`, pie, flotante) arrancan con
  "Hola, vengo de Instagram." y siguen con el mensaje de siempre. Ejemplos reales del sitio:
  - "Hola, vengo de Instagram. Quiero asesoramiento para elegir una cafetera."
  - "Hola, vengo de Instagram. Quiero comprar la De'Longhi Magnifica S por transferencia con el precio de
    Black Friday: 20% OFF ($1.199.494). ¿Me pasás los datos?"
- Se recuerda durante la visita (`sessionStorage`): si entra por la portada y pasa a una ficha o al test,
  sigue valiendo. Si la visita llega con otro `utm_source`, se borra. Una visita nueva sin UTM, normal.
- No se manda nada a ningún lado; no es analytics.

**Prueba con Playwright** (sitio local con `python3 -m http.server`, celular iPhone 13): 7 de 7 casos OK.
Sin UTM, 9 links sin saludo; con UTM, 9 de 9 con saludo; ficha de Magnifica S sin UTM en la misma visita,
7 de 7; `elegir.html`, 5 de 5; `utm_source=facebook`, sin saludo; visita nueva, sin saludo; sin errores de JS.

**Cómo cuenta Lucas (2 minutos por semana):**
1. En WhatsApp Business, crear dos etiquetas: **Instagram** y **Vendido**.
2. Cada mensaje que empieza con "Hola, vengo de Instagram." o que dice que nos vio en Instagram (o que
   vino por el botón del perfil o por DM) → etiqueta **Instagram**.
3. Cuando se concreta la venta → suma **Vendido**.
4. El lunes, contar las dos etiquetas de la semana y anotarlas en la columna "WhatsApp de IG" del
   `TABLERO.md` (por ejemplo "4 / 1 vendida").

---

## 3. Ofertas y mecánicas de conversión (sin descuentos nuevos ni urgencia)

El único descuento sigue siendo el 20% por transferencia. Nada de "últimas unidades", "solo hoy" ni
cuentas regresivas. Ordenadas por costo.

| # | Mecánica | Costo aprox. | Por qué convertiría | Estado |
|---|---|---|---|---|
| 1 | **"Te ayudamos a elegir por WhatsApp"** como promesa central (bio, destacada, cierres, botón del hero) | $0. Tiempo de Lucas: ~10 min por conversación. | El público de 40-60 pregunta antes de comprar y desconfía. Que alguien le diga "para vos, la más barata" genera la confianza que una ficha no da. Baja la barrera: no es "comprá", es "preguntá". | Listo para usar. |
| 2 | **Video corto personalizado** ("¿Querés que te mande 30 s de cómo se hace un café con leche?") | $0. Se graba una vez por modelo con el celular. | Responde "debe ser complicada" mejor que cualquier texto. Es el "por dentro" (el reel que más funcionó) en versión privada. | Falta grabar 2 videos (Magnifica S y Dedica). |
| 3 | **Guía de primer uso** (una hoja: primer encendido, cómo elegir el grano en el súper, molienda, 3 recetas, limpieza en 2 minutos). Va por WhatsApp al despachar, y se menciona antes de la venta: "Con la compra te mandamos nuestra guía para que la primera mañana salga bien". | $0 en PDF (el Productor la arma con los specs de `productos.js`). Impresa: ~$500 por copia. | Saca el miedo a "no voy a saber usarla", baja el arrepentimiento y prepara un cliente contento que después da testimonio. | Propuesta: lo arma el Productor; Lucas revisa. |
| 4 | **Recordatorio de limpieza / descalcificación** al mes y a los 3 meses, por WhatsApp. | $0. | No vende hoy, pero mantiene la conversación viva con el cliente y abre la puerta al testimonio y al referido. "La fidelidad se gana con una cafetera que funciona bien durante años." | Texto listo en `guiones-whatsapp.md`. |
| 5 | **Kit de bienvenida**: 250 g de grano de un tostador + tarjeta escrita a mano ("Que tengas una buena primera mañana"). | ~$15.000 de grano (a $60.000 el kilo) + ~$500 de tarjeta ≈ **$15.500 por venta** (1,3% del precio por transferencia de la Magnifica S; 2,5% de la Dedica). | Resuelve "¿y qué café le pongo?" y hace que la primera taza sea el día que llega. Se dice en la conversación ("te va con 250 g de grano para la primera semana"), no como promo con fecha. Es regalo, no descuento: no compite con el 20%. | **Para aprobar por Lucas** (es un costo). Probarlo 1 mes y ver si se menciona en las conversaciones. |
| 6 | **Referidos: "Si un amigo tuyo compra, te mandamos un kilo de grano."** El amigo escribe "Vengo de parte de [nombre]". El amigo no tiene descuento extra. | ~$60.000 por referido que compra (5% del precio por transferencia de la Magnifica S; 9,5% de la Dedica). Solo se paga si hay venta. | El público confía más en un conocido que en un aviso; la persona que ya la usa es la mejor vendedora. El premio es café, no plata: refuerza "el lujo de todos los días". | **Propuesta para que Lucas apruebe.** Si aprueba, se ofrece en el mensaje de las 2 semanas, después del testimonio. |
| 7 | **"Para regalar"**: tarjeta escrita con el mensaje que diga el que regala, sin precio adentro. | ~$500. | La persona "el que regala" quiere que el regalo hable por él. Sirve para Navidad sin inventar urgencia. | Propuesta; mismo circuito que el kit. |

Lo que **no** se propone: descuento al amigo referido, 2×1, "precio especial por hoy", "quedan pocas",
cuotas que no sean las de ML, ni regalo de accesorios que no tengamos con stock seguro.

### Testimonios

No hay en el repo una lista de clientes (nombres, fecha de compra), así que no puedo armar la lista nominal.
**Pedido a Lucas:** una lista de quienes compraron entre el 1/10 y el 20/11 (nombre, modelo, fecha). Con eso
se arma la tabla y a cada uno le va el mensaje de la sección 5 de `guiones-whatsapp.md`, 1-2 semanas
después de la compra. Lo que llegue (textual y con permiso por escrito) pasa al Productor como pieza y a la
destacada Clientes.

---

## 4. Seguimiento: quien escribe y no compra

Regla: **un solo seguimiento**, amable, a los 2-3 días, que traiga algo útil (no "¿y?"). Después, silencio:
si vuelve, se retoma.

| Cuándo | Situación | Qué se le dice |
|---|---|---|
| Al toque (ideal: en menos de 1 hora, en horario) | Llega "Hola, vengo de Instagram." | "¡Hola! Gracias por escribir. Te ayudo a elegir la que va con vos. Contame tres cosas: ¿cuántos cafés toman por día en casa? ¿Solo o con leche? ¿Preferís apretar un botón o te gusta prepararlo con tus manos?" |
| Al toque | Escribe sin el saludo (botón del perfil, número agendado) | Lo mismo, y al final: "¿Cómo nos conociste?" (para saber si cuenta como Instagram). |
| Mismo día | Contestó las preguntas | Recomendación (guion 2). Si la barata le sirve, decirlo. Ofrecer el video corto. |
| — | Dice "lo voy a pensar" | "Dale, tranqui. Cualquier duda me escribís. Te dejo el test de un minuto para comparar: [elegir.html con UTM]." |
| **Día 2-3** | No volvió a escribir (haya dicho "lo pienso" o haya dejado de contestar) | **"¡Hola [nombre]! ¿Pudiste pensarlo? Te dejo un video de 30 segundos de cómo se hace un café con leche con la [modelo], por si te ayuda. Si querés lo vemos juntos, sin apuro."** |
| Después | Sigue sin contestar | Nada más. Queda con la etiqueta Instagram y sin Vendido. |
| Excepción | Preguntó por la Krups (sin stock) y pidió que le avisemos | Un solo mensaje cuando vuelva a haber stock: "¡Hola! Me pediste que te avise: volvió la Krups Roma. Si todavía te interesa, te paso el precio de hoy." |
| Excepción | Es para regalar y dijo una fecha (Navidad, cumpleaños) | El seguimiento de los 2-3 días puede nombrar la fecha que dijo él ("Para que llegue bien para el 24…"), sin inventar plazos de entrega. |

Nunca: segundo recordatorio, "se termina la promo", "me quedan pocas", ni prometer fecha de llegada.

---

## Pedidos a Lucas que salen de este estudio

1. Cambiar nombre de perfil y bio (textos de 1.1) y poner el link de 1.3.
2. Armar las destacadas Precios, Envíos y Cuál elegir (placas de 1.2). Clientes, cuando haya 2 testimonios.
3. Publicar el cambio de `assets/js/productos.js` (merge de la rama a main).
4. Crear las etiquetas Instagram y Vendido en WhatsApp Business y contar cada lunes.
5. Aprobar o no: kit de bienvenida (~$15.500 por venta), referidos con un kilo de grano (~$60.000 por
   referido que compra), y los cambios de la primera pantalla (1.4).
6. Decidir si se saca el "Termina en" de la barra de Black Friday (urgencia que no corresponde).
7. Pasar la lista de clientes del 1/10 al 20/11 para pedir testimonios.
