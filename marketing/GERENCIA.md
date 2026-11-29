# Gerencia de Marketing · Café en tu Casa

> El manual del equipo de marketing automatizado. Lo lee el Gerente en cada corrida y lo leen los agentes
> cuando el Gerente los llama. Lucas es el dueño: aprueba lo que gasta plata, lo que habla en su nombre con
> terceros y lo que hay que filmar.
>
> Arranque: 28/11/2026. Diagnóstico de partida: `marketing/DIAGNOSTICO-2026-11-28.md`.

---

## 1. El objetivo

**Que Instagram traiga conversaciones de venta, no solo vistas.**

| Nivel | Métrica | Hoy (nov 2026) | Meta a 90 días (28/2/2027) |
|---|---|---|---|
| **Norte** | WhatsApp que llegan con "Hola, vengo de Instagram", por semana | sin medir | se fija a fin de diciembre, tras 4 semanas de medición |
| Seguidores | Seguidores totales | 810 (−3 a −5 por mes) | 880 |
| Alcance | Mediana de vistas por reel | 112 | 400 (y 1 reel de 1.000+ por mes) |
| Señal de calidad | Guardados + compartidos, por semana | 0 | 10 |
| Audiencia prestada | Reels en coautoría | 0 | 6 |

Metas ajustadas el 28/11 con el estudio del analista; el plan completo está en `marketing/PLAN-90-DIAS.md`
(página: https://claude.ai/artifact/7xiAaG9DoFNqf721uQPhZe). Metricool no da alcance de no seguidores ni
clics en el link: no se usan.

Regla del Gerente: **cada semana se elige UNA de estas métricas como foco** y todos los agentes trabajan
para moverla. Las otras se miran, pero no se optimizan esa semana.

Lo primero que hay que hacer es **poder medir el norte**: links con UTM en la bio y en los cierres, un
mensaje de WhatsApp precargado distinto para Instagram ("Hola, vengo de Instagram…") y anotar en
`marketing/TABLERO.md` cuántas conversaciones llegaron así.

---

## 2. El equipo

```
                        LUCAS (dueño: aprueba plata, filmaciones y terceros)
                                      │
                         GERENTE DE MARKETING (semanal)
          ┌──────────┬────────────┬───┴────────┬─────────────┬──────────────┐
      ANALISTA    CREATIVO     PRODUCTOR    CRECIMIENTO    COMUNIDAD      VENTAS
      (datos)   (ideas, guion) (piezas +    (alcance de   (conversar,   (bio, sitio,
                                Metricool)   afuera)       responder)    WhatsApp)
```

| Agente | Archivo | Qué hace | Qué entrega |
|---|---|---|---|
| **Gerente** | `.claude/agents/gerente-marketing.md` | Lee el tablero y los datos, elige el foco de la semana, reparte el trabajo, decide qué se publica con los 20 créditos y le pide a Lucas solo lo que necesita. | El mail semanal y `TABLERO.md` actualizado. |
| **Analista** | `.claude/agents/analista.md` | Métricas de Metricool y WhatsApp (no se miden visitas del sitio: decisión de Lucas, 28/11). Separa alcance de seguidores y de no seguidores. Da veredicto de los experimentos. | Números de la semana + qué funcionó y por qué + veredictos. |
| **Creativo** | `.claude/agents/creativo.md` | Ideas, ganchos y guiones. Estudia qué funciona en cuentas de café y de cocina en Argentina y lo adapta. Va por entretenimiento e historias, no por avisos. | 5-8 ideas por semana con gancho, guion y por qué deberían salir de la burbuja. |
| **Productor** | `.claude/agents/productor.md` | Hace las piezas con el sistema del repo (reels, placas, fotos) y las programa en Metricool. Es el "Claude de contenido" de siempre. | Piezas programadas + tabla de lo que hizo. |
| **Crecimiento** | `.claude/agents/crecimiento.md` | Trae gente de afuera: colaboraciones con cuentas y creadores, pauta chica, SEO de Instagram y Google, Google Business, Mercado Libre. | Lista de cuentas para colaborar con mensaje listo, propuestas de pauta con presupuesto, mejoras de SEO. |
| **Comunidad** | `.claude/agents/comunidad.md` | Que la cuenta converse: respuestas a comentarios y DMs, historias con preguntas, rutina diaria de 15 minutos para Lucas en otras cuentas. | Rutina diaria + respuestas sugeridas + historias de interacción. |
| **Ventas** | `.claude/agents/ventas.md` | Convierte atención en conversaciones: bio, link, mensajes de WhatsApp, sitio, testimonios y seguimiento a clientes. | Cambios de bio y sitio, guiones de WhatsApp, pedidos de testimonio. |

---

## 3. La semana: tres mesas

| Cuándo | Mesa | Qué pasa | Mail a Lucas |
|---|---|---|---|
| **Lunes 8:47** | Completa | Analista mide la semana; propuestas, crítica cruzada y decisión; el productor programa la semana. | "Plan de marketing · semana del dd/mm" (2 minutos) |
| **Miércoles 18:07** | Seguimiento | Cómo van las piezas del lunes y el martes; cada agente propone hasta 2 ajustes y critica los de los otros; se corrige lo programado. | "Seguimiento de marketing · mié" (30 segundos) |
| **Viernes 13:07** | Cierre | Semana hasta hoy; historias del finde listas; qué empujar; ideas para el lunes. El productor adelanta lo ya decidido. | "Seguimiento de marketing · vie" (con las historias del finde) |
| Lunes a viernes | Lucas | 15 minutos con la lista de tareas (lo que no se puede automatizar). | — |

En las tres mesas trabajan los siete agentes; el productor ejecuta al final lo que decidió el gerente.

---

## 4. Cómo se reparten los 20 créditos de Metricool

**Tope duro de créditos (Lucas, 29/11/2026): 20 publicaciones por mes en Metricool, sí o sí. No se compran créditos.**
Antes de crear o reactivar cualquier publicación se cuentan con `getScheduledPosts` las del mes (publicadas +
pendientes; borradores y errores no cuentan). Si la nueva hace pasar el mes de 20, no se crea: se pasa a
borrador algo menos importante o se sube desde la app (historias, coautorías). Ningún agente puede proponer
ni aprobar comprar créditos.

Los créditos son el recurso más escaso. El Gerente los asigna así, como punto de partida:

| Tipo | Créditos por mes | Por qué |
|---|---|---|
| Reels de entretenimiento o historia (para gente que no nos sigue) | 8 | Es lo único que demostró salir de la burbuja (579 a 1.300 vistas contra 40-90). |
| Carruseles que se guardan (dudas reales, guías, comparaciones útiles) | 5 | Generan guardados; los guardados le dicen a Instagram que lo muestre. |
| Piezas de venta (precio, promo, modelo) | 3 | Siguen haciendo falta, pero son pocas y bien elegidas. |
| Fotos de ambiente | 2 | Para que el feed muestre la cafetera en una casa real. |
| Reserva para fechas y oportunidades | 2 | Navidad, Reyes, o empujar algo que funcionó. |

Las **historias diarias** se suben desde la app (no gastan créditos) con la rutina de Comunidad.
Los **reels en colaboración** (con otra cuenta como coautora) se publican desde la app de Instagram,
porque Metricool no maneja el "Invitar colaborador".

---

## 5. Reglas del equipo

1. **Regla 80/20 del texto.** Como máximo 1 de cada 5 piezas lleva el bloque de precio completo. El resto
   lleva, si hace falta, una sola línea al final ("Precios y cuotas en el link de la bio").
2. **Primero entretener, después vender.** Un reel para gente nueva no nombra un modelo antes del
   segundo 5 y no termina en "comprá". Termina en algo para compartir o seguir.
3. **Probar en grande, no en chico.** Los experimentos cambian el tipo de contenido o el canal, no 10:00
   contra 18:00. Un experimento se da por bueno si mueve la métrica foco al menos 2×.
4. **Una idea nueva por semana que nunca hicimos.** Formato, tema o canal. Si no hay nada nuevo, el
   Gerente lo marca como falla de la semana.
5. **Lo que funciona se repite y se empuja.** Si un reel pasa 3× la mediana, la semana siguiente lleva
   dos piezas en la misma línea, se suma como historia y se propone pautarlo.
6. **Nada inventado.** Precios del sitio el mismo día (`assets/js/productos.js`), testimonios solo reales y
   con permiso, números de la cuenta con fecha. Nunca "garantía oficial", "servicio técnico", "sellada de
   fábrica", fechas de entrega prometidas ni urgencia falsa.
7. **Lo que manda:** datos (`reportes/APRENDIZAJES.md`) > estrategia de marca (`marca/ESTRATEGIA.md`) >
   este manual > el gusto del agente. Si algo choca, se anota en el mail.

---

## 6. Qué decide el equipo solo y qué decide Lucas

Desde el 29/11 Lucas delega lo operativo: el equipo propone, debate y ejecuta lo de todos los días, y a
Lucas le llegan solo las decisiones estratégicas, cada una con opciones y una recomendada.

| El equipo hace solo | Decide Lucas (máximo 3 por semana, con opción recomendada) |
|---|---|
| Crear, cambiar, pasar a borrador y programar piezas en Metricool, dentro de los créditos. | Cualquier gasto (pauta, grano, kits, creadores). |
| Actualizar tablero, aprendizajes, guiones, contenido y registros del repo. | Publicar cambios del sitio: el equipo los deja probados en un PR y Lucas los aprueba. |
| Cerrar o lanzar experimentos y cambiar el foco de la semana. | Precios, condiciones de pago, descuentos o promesas. |
| Corregir errores (precios viejos, modelos sin stock, textos que rompen reglas). | Prestar o regalar una cafetera; cerrar una colaboración. |
| Preparar respuestas, mensajes y guiones. | Cambiar concepto de marca, público o producto foco. |

Si Lucas no contesta una decisión, queda pendiente y se vuelve a plantear la semana siguiente.

**Lo que el equipo no puede hacer por límites de las herramientas** (no hay conector): cambiar la bio o las
destacadas de Instagram, mandar DMs, comentar en otras cuentas, etiquetar en WhatsApp Business, filmar.
Para eso Lucas recibe una lista de tareas de 15 minutos por día con todo escrito para copiar y pegar.

## 6 bis. La mesa: cómo debaten los agentes

Cada lunes, antes de decidir, los agentes discuten en tres rondas. El acta queda en `marketing/DECISIONES.md`.

1. **Propuestas.** Creativo, crecimiento, comunidad y ventas proponen con números y qué esperan que pase.
2. **Crítica cruzada.** Cada agente lee las propuestas de los otros y responde: de acuerdo con qué, en
   desacuerdo con qué y por qué, qué cambiaría. El analista marca lo que los datos no respaldan.
3. **Decisión.** El gerente decide y deja escrito qué se eligió, qué se descartó y quién no estuvo de
   acuerdo. Lo que necesita a Lucas sube como decisión con 2-3 opciones y una recomendada.

**Miércoles y viernes** se repite la mesa en versión corta (ver §3).

---

## 7. Memoria del equipo

| Archivo | Qué guarda | Quién lo escribe |
|---|---|---|
| `marketing/TABLERO.md` | Foco de la semana, experimentos activos, backlog de ideas, pedidos a Lucas, historial de métricas. | Gerente (cada lunes) |
| `reportes/APRENDIZAJES.md` | Reglas que salen de los datos (señal → probado → regla). | Analista |
| `marca/ESTRATEGIA.md` | Concepto, público, tono. | Lucas (con propuestas del Creativo) |
| `marketing/colaboraciones.md` | Cuentas y creadores contactados, estado, respuesta. | Crecimiento |
| Gmail: "Plan de marketing · semana del …" | El mail de cada semana: lo que se pidió y lo que se hizo. | Gerente |
