/* Guiones de los reels de fotos de diciembre (fotos-reel.html). Cada escena: img (de instagram/fotos/),
   d (segundos), ep (rótulo chico), h (título), p (bajada), pos ('arriba' | 'abajo'), fin (placa crema final).
   Reglas: gancho en el primer cuadro, cambio de foto cada 2-3 s, se entiende sin sonido, sin precio, cierre
   con "Mandáselo a…". Problemas de la gente, nunca de la máquina. Fotos de Flow: marcar como IA.
   Cuando estén las fotos nuevas de PROMPTS (instagram/fotos/PROMPTS-fiestas.md) se cambia el nombre y se vuelve a filmar. */
const GUIONES = {
  // mar 8/12 18:00 · diciembre y la frase que todos dicen en las fiestas
  'alguien-hace-cafe': { musica: 'sobremesa', portada: 1.6, escenas: [
    { img: 'magnifica-sobremesa-noche.jpg', d: 2.6, ep: 'Diciembre', h: 'Este mes vas a escuchar esta frase <mark>5 veces</mark>.' },
    { img: 'familia-cafe-mesa.jpg', d: 2.4, h: '“¿Alguien<br>hace café?”', grande: 1 },
    { img: 'brindis-oficina.jpg', d: 1.5, ep: '1 · El brindis de la oficina', h: 'Para doce.' },
    { img: 'pareja-magnifica.jpg', d: 1.5, ep: '2 · La cena con amigos', h: 'A la una de la mañana.' },
    { img: 'mesa-navidad-noche.jpg', d: 1.5, ep: '3 · Nochebuena', h: 'Con el pan dulce.' },
    { img: 'pareja-domingo-60-c.jpg', d: 1.5, ep: '4 y 5 · Navidad y Año Nuevo', h: 'Después de la sobremesa eterna.' },
    { img: 'manana-manos-taza.jpg', d: 2.4, h: 'Y siempre lo hace <mark>la misma persona</mark>.' },
    { fin: 1, d: 4.2, ep: 'Café en casa, para todos', h: 'Mandáselo a quien hace el café <mark>en todas las fiestas</mark>.' }
  ]},
  // dom 13/12 18:00 · relato 1 "Siempre último en la lista" · voz: voz/siempre-ultimo-a.mp3 (Andrea, ElevenLabs)
  // tiempos de escena atados a la voz (entra a los 0,3 s)
  'siempre-ultimo': { musica: 'tarde', portada: 1.6, escenas: [
    { img: 'relato-regalos-916.jpg', d: 3.0, ep: 'Diciembre', h: 'Este año compraste regalos <mark>para todos</mark>.' },
    { img: 'familia-cafe-mesa.jpg', d: 2.7, h: 'Tus hijos. Tu pareja.' },
    { img: 'amigo-invisible-cafe.jpg', d: 2.6, h: 'Hasta el amigo invisible <mark>de la oficina</mark>.' },
    { img: 'manana-manos-taza-b.jpg', d: 1.1, h: '¿Y vos?', grande: 1 },
    { img: 'manana-sin-apuro-55.jpg', d: 2.5, h: '¿Cuándo fue la última vez que <mark>te diste un gusto</mark>?' },
    { img: 'magnifica-latte-cenital.jpg', d: 4.3, h: 'Un café como el de tu cafetería preferida.', p: 'Todas las mañanas. En tu casa.' },
    { fin: 1, d: 4.2, ep: 'Este año', h: 'El regalo es <mark>para vos</mark>.', p: 'Mandáselo a quien siempre se deja para el final.' }
  ]},
  // mié 16/12 18:00 · relato 2 "Las mañanas a las apuradas" · voz: voz/mananas-apuradas-a.mp3 (Andrea, ElevenLabs)
  'mananas-apuradas': { musica: 'manana', portada: 1.4, escenas: [
    { img: 'relato-apurado-916.jpg', d: 2.9, ep: '7:40', h: 'Llegás tarde. <mark>Otra vez.</mark>', grande: 1 },
    { img: 'relato-apurado-flow-916.jpg', d: 3.9, h: 'El café de la estación:', p: 'tibio, caro y tomado caminando.' },
    { img: 'manana-manos-taza.jpg', d: 2.3, h: '¿Y si la mañana <mark>empezara distinto</mark>?' },
    { img: 'espresso-magnifica.jpg', d: 2.3, h: 'Un botón.', p: 'Grano recién molido.' },
    { img: 'manana-sin-apuro-55.jpg', d: 2.5, h: 'Tu café, como te gusta, <mark>antes de salir</mark>.' },
    { fin: 1, d: 4.2, ep: 'Café de cafetería, en tu casa', h: 'Los mejores 5 minutos del día <mark>ya son tuyos</mark>.', p: 'Mandáselo a quien vive corriendo a la mañana.' }
  ]},
  // jue 24/12 11:00 · Nochebuena: la mañana del 25
  'manana-del-25': { musica: 'manana', portada: 1.6, escenas: [
    { img: 'magnifica-sobremesa-noche.jpg', d: 2.6, ep: 'Navidad', h: 'La mejor parte <mark>no es la cena</mark>.' },
    { img: 'relato-regalos-flow-916.jpg', d: 2.0, h: 'Ni los regalos.' },
    { img: 'manana-25-arbolito.jpg', d: 2.4, h: 'Es el 25 <mark>a la mañana</mark>.' },
    { img: 'manana-sin-apuro-55.jpg', d: 2.6, h: 'Todos duermen.', p: 'La casa en silencio.' },
    { img: 'magnifica-latte-cenital.jpg', d: 2.4, h: 'Y vos, <mark>con tu café</mark>.' },
    { fin: 1, d: 4.2, ep: '¡Feliz Navidad!', h: 'Mandáselo a quien se levanta <mark>primero el 25</mark>.' }
  ]},
  // aguinaldo (pedido de Lucas 10/12): la barra de abajo muestra cuánto queda del aguinaldo en cada escena
  'aguinaldo': { musica: 'sobremesa', portada: 1.4, saldo: 'Tu aguinaldo', escenas: [
    { img: 'relato-regalos-916.jpg', d: 2.6, ep: 'Diciembre', h: 'Tu aguinaldo, <mark>en 10 segundos</mark>.', grande: 1, s: 100 },
    { img: 'amigo-invisible-cafe.jpg', d: 2.0, h: 'Regalos para todos.', p: 'Hasta el amigo invisible.', s: 72 },
    { img: 'mesa-navidad-noche.jpg', d: 2.0, h: 'El asado del 24.', p: 'Y el del 31.', s: 48 },
    { img: 'brindis-oficina.jpg', d: 1.8, h: 'La vaquita del brindis.', s: 34 },
    { img: 'relato-apurado-flow-916.jpg', d: 2.0, h: 'La tarjeta', p: 'que venía de noviembre.', s: 9 },
    { img: 'manana-manos-taza-b.jpg', d: 1.6, h: '¿Y para vos?', grande: 1, s: 9 },
    { img: 'manana-sin-apuro-55.jpg', d: 2.4, h: 'Este año, algo que te dure <mark>365 mañanas</mark>.' },
    { img: 'magnifica-latte-cenital.jpg', d: 2.4, h: 'Café de cafetería, en tu casa.', p: 'Un botón: muele el grano en el momento.' },
    { fin: 1, d: 4.2, ep: 'Aguinaldo', h: 'Mandáselo a quien ya lo gastó <mark>antes de cobrarlo</mark>.' }
  ]},
  // misma idea con voz (Andrea, ElevenLabs, voz/aguinaldo-a.mp3 · entra a los 0,3 s); tiempos atados a la voz
  // música "funk" (elegida por Lucas 10/12; la cumbia "fiesta" no gustó y quedó alta), bien por debajo de la voz
  'aguinaldo-voz': { musica: 'funk', musicaVol: 0.16, portada: 1.4, saldo: 'Tu aguinaldo', escenas: [
    { img: 'relato-regalos-916.jpg', d: 2.9, ep: 'Diciembre', h: 'Cobraste el aguinaldo. <mark>Mirá cuánto dura.</mark>', grande: 1, s: 100 },
    { img: 'amigo-invisible-cafe.jpg', d: 3.3, h: 'Regalos para todos.', p: 'Hasta el amigo invisible.', s: 72 },
    { img: 'mesa-navidad-noche.jpg', d: 3.0, h: 'El asado del 24.', p: 'Y el del 31.', s: 48 },
    { img: 'brindis-oficina.jpg', d: 1.45, h: 'La vaquita del brindis.', s: 34 },
    { img: 'relato-apurado-flow-916.jpg', d: 2.3, h: 'La tarjeta', p: 'que venía de noviembre.', s: 9 },
    { img: 'manana-manos-taza-b.jpg', d: 1.35, h: '¿Y para vos?', grande: 1, s: 9 },
    { img: 'manana-sin-apuro-55.jpg', d: 4.3, h: 'Este año, algo que te dure <mark>365 mañanas</mark>.' },
    { img: 'magnifica-latte-cenital.jpg', d: 3.3, h: 'Café de cafetería, en tu casa.', p: 'Un botón: muele el grano en el momento.' },
    { fin: 1, d: 4.2, ep: 'Aguinaldo', h: 'Mandáselo a quien ya lo gastó <mark>antes de cobrarlo</mark>.' }
  ]},
  // PROTOTIPO "La cuenta del bar" (pedido de Lucas 14/12: estilo texto cinético, sin voz). Plantilla cinetica.html
  // $4.000 x 365 = $1.460.000 (el guion original decía "dos millones": se usa la cuenta real)
  'la-cuenta-bar': { pagina: 'cinetica.html', musica: 'funk', portada: 2.0, escenas: [
    { d: 2.5, fondo: 'negro', pre: 'Todas las mañanas pagás', big: '$4.000', obj: 'ticket' },
    { d: 2.2, fondo: 'crema', pre: 'por un café', big: 'tibio', obj: 'taza' },
    { d: 2.0, img: 'relato-apurado-916.jpg', pre: 'tomado', big: 'caminando' },
    { d: 3.4, fondo: 'oliva', pre: 'Al año son', contar: 1460000, obj: 'billetes', nota: '$4.000 × 365 días · valores aproximados' },
    { d: 3.6, img: 'espresso-magnifica.jpg', pre: '¿Y si el mejor café del día', big: 'estuviera<br>en tu cocina?' },
    { fin: 1, d: 4.0, h: 'Mandáselo a quien baja al bar <mark>todos los días</mark>.' }
  ]},
  // Versión COLLAGE (Lucas 14/12: "más realista, con texturas, fotos reales"). Plantilla collage.html.
  // Fotos del ticket, el café frío y los billetes: generadas con Canva (IA), en instagram/fotos/cuenta-*.jpg
  'la-cuenta-motion': { pagina: 'motion.html', musica: 'funk', portada: 2.4, escenas: [
    { d: 2.7, pre: 'Todas las mañanas pagás', big: '$4.000', obj: 'recortes/cuenta-ticket.png', ow: 860 },
    { d: 2.4, pre: 'por un café', big: 'tibio', obj: 'recortes/cuenta-tibio.png', ow: 540 },
    { d: 2.5, pre: 'tomado', big: 'caminando', obj: 'recortes/relato-apurado-916.png', ow: 700, oy: 20, camina: 1 },
    { d: 3.6, pre: 'Al año son', contar: 1460000, nota: '$4.000 × 365 días · valores aprox.', obj: 'recortes/cuenta-billetes.png', ow: 760, lluvia: 'recortes/cuenta-billetes.png' },
    { d: 3.6, pre: '¿Y si el mejor café del día', big: 'estuviera<br>en tu cocina?', obj: 'recortes/espresso-magnifica.png', ow: 860, oy: 10, color: 1 },
    { fin: 1, d: 4.0, pre: 'Mandáselo a quien baja al bar', big: 'todos los días.', obj: 'recortes/espresso-magnifica.png', ow: 580, oy: -130, color: 1 }
  ]},
  'la-cuenta-collage': { pagina: 'collage.html', musica: 'funk', portada: 2.2, escenas: [
    { d: 2.6, img: 'cuenta-ticket.jpg', pre: 'Todas las mañanas pagás', big: '$4.000', rot: -4 },
    { d: 2.3, img: 'cuenta-tibio.jpg', pre: 'por un café', big: 'tibio', rot: 5 },
    { d: 2.2, img: 'relato-apurado-916.jpg', pre: 'tomado', big: 'caminando', rot: -3 },
    { d: 3.5, img: 'cuenta-billetes.jpg', pre: 'Al año son', contar: 1460000, nota: '$4.000 × 365 días · valores aprox.', rot: 4 },
    { d: 3.7, img: 'espresso-magnifica.jpg', pre: '¿Y si el mejor café del día', big: 'estuviera<br>en tu cocina?', rot: -2, x: 0, y: 0 },
    { fin: 1, d: 4.0, h: 'Mandáselo a quien baja al bar <mark>todos los días</mark>.' }
  ]},
  // jue 31/12 11:00 · fin de año: tu 2026 en cafés
  'anio-en-cafes': { musica: 'sobremesa', portada: 1.6, escenas: [
    { img: 'pedido-bar-tazas.jpg', d: 2.6, ep: 'Fin de año', h: 'Tu 2026, <mark>en cafés</mark>.', grande: 1 },
    { img: 'espresso-magnifica.jpg', d: 2.4, h: 'Dos por día:', p: 'unos 730 cafés en el año.' },
    { img: 'relato-apurado-916.jpg', d: 2.0, h: 'Algunos, <mark>apurados</mark>.' },
    { img: 'pedido-bar-tazas-2.jpg', d: 2.0, h: 'Algunos, en el bar.' },
    { img: 'familia-cafe-mesa.jpg', d: 2.4, h: 'Los mejores, <mark>en casa</mark>.', p: 'Y con alguien.' },
    { img: 'primero-de-enero-terraza.jpg', d: 2.4, h: '2027: que sean <mark>más de esos</mark>.' },
    { fin: 1, d: 4.2, ep: '¡Feliz año nuevo!', h: 'Mandáselo a quien compartió <mark>tus cafés</mark> este año.' }
  ]}
};
if (typeof module !== 'undefined') module.exports = GUIONES;
