// 05 · Diccionario del cafetero — páginas que giran, definición a máquina de escribir.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, Etiqueta, Foto, En, lin, io, out, SERIF, SANS, MONO, MANO, DESTACADO } from './base';

export const DUR_A05 = 690;
// verde oliva de la marca (pedido de Lucas 18/12: lo naranja pasa a verde)
const P = { ...PAL.papel, acento: '#5B6E32' };
const E0 = 60, DE = 108, FIN = E0 + 5 * DE;
const ENTRADAS = [
  { w: 'Ristretto', fon: '/ris·tré·to/', g: 's. m.', d: 'Espresso corto y concentrado: la misma dosis de café, con menos agua.', ej: '«Un ristretto, por favor.»', foto: 'espresso-magnifica.jpg', foco: '47% 72%' },
  { w: 'Lungo', fon: '/lún·go/', g: 's. m.', d: 'Espresso largo: pasa más agua por el café. Más suave, más taza.', ej: '«Un lungo para la mañana larga.»', foto: 'home-office-magnifica.jpg', foco: '50% 45%' },
  { w: 'Cortado', fon: '/cor·tá·do/', g: 's. m.', d: 'Espresso con un chorrito de leche. Patrimonio nacional.', ej: '«Cortado en jarrito, como siempre.»', foto: 'pedis-cortado-ideal.jpg', foco: '40% 45%' },
  { w: 'Crema', fon: '/cré·ma/', g: 's. f.', d: 'La capa dorada arriba del espresso. Señal de café fresco y bien hecho.', ej: '«Mirá esa crema.»', foto: 'mitos-frasco.jpg', foco: '58% 60%' },
  { w: 'Blend', fon: '/blend/', g: 's. m.', d: 'Mezcla de granos de distintos orígenes para lograr un sabor parejo.', ej: '«Es un blend de Brasil y Colombia.»', foto: 'granos-oscuros.jpg', foco: '50% 55%' },
];

const Pagina: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame();
  const e = ENTRADAS[i], s = E0 + i * DE;
  if (f < s - 2 || f > s + DE + 2) return null;
  const entra = lin(f, s, s + 16, 0, 1, io), sale = lin(f, s + DE - 14, s + DE, 0, 1, io);
  const ang = (1 - entra) * 80 - sale * 80;
  const n = Math.floor(lin(f, s + 16, s + 16 + e.d.length / 3, 0, e.d.length));
  const cursor = f < s + 16 + e.d.length / 3 + 10 && Math.floor(f / 6) % 2 === 0;
  return <div style={{ position: 'absolute', inset: 0, perspective: 1800, zIndex: 5 }}>
    <div style={{ position: 'absolute', left: 60, right: 60, top: 200, bottom: 120, transformOrigin: sale > 0 ? '0% 50%' : '100% 50%', transform: `rotateY(${ang}deg)`,
      opacity: 1 - Math.abs(ang) / 110, borderRadius: 8 }}>
      <div style={{ position: 'absolute', left: 30, right: 30, top: 60, display: 'flex', justifyContent: 'space-between', fontFamily: SANS, fontWeight: 600, fontSize: 26, color: P.gris, letterSpacing: '.12em' }}>
        <span>N.º 0{i + 1}</span><span>{e.w.toUpperCase().slice(0, 3)}—</span></div>
      <div style={{ position: 'absolute', left: 30, right: 30, top: 106, height: 2, background: P.tinta }} />
      <div style={{ position: 'absolute', left: 24, top: 150, ...DESTACADO, fontSize: 170, color: P.acento, lineHeight: 1,
        letterSpacing: '-.02em', filter: `blur(${lin(f, s + 6, s + 16, 14, 0, out)}px)`, opacity: lin(f, s + 6, s + 14) }}>{e.w}{<span style={{ color: P.acento }}>.</span>}</div>
      <div style={{ position: 'absolute', left: 30, top: 345, fontFamily: SANS, fontWeight: 500, fontSize: 34, color: P.gris, opacity: lin(f, s + 10, s + 18) }}>
        {e.fon} <span style={{ fontFamily: SANS, fontWeight: 700, marginLeft: 16 }}>{e.g}</span></div>
      <div style={{ position: 'absolute', left: 30, right: 40, top: 430, fontFamily: SANS, fontWeight: 500, fontSize: 52, lineHeight: 1.28, color: P.tinta, letterSpacing: '-.02em' }}>
        {e.d.slice(0, n)}<span style={{ opacity: cursor ? 1 : 0, color: P.acento }}>|</span></div>
      <div style={{ position: 'absolute', left: 30, right: 30, top: 670, display: 'flex', alignItems: 'center', gap: 18, fontFamily: SANS, fontWeight: 700, fontSize: 50, color: P.acento, letterSpacing: '-.03em',
        opacity: lin(f, s + 42, s + 50), transform: `translateX(${lin(f, s + 42, s + 54, 30, 0, out)}px)` }}><i style={{ width: 16, height: 16, borderRadius: '50%', background: P.acento, flex: 'none' }} />{e.ej}</div>
      <Foto src={e.foto} x={30} y={790} w={900} h={470} desde={s + 12} foco={e.foco} radio={18} entra="blur" sombra={false} zoom={[1.15, 1.03]} />
    </div>
  </div>;
};

// gancho: las 5 palabras pasan rápido, desenfocadas
const Ruleta: React.FC = () => {
  const f = useCurrentFrame();
  const k = Math.floor(f / 7) % ENTRADAS.length, t = (f % 7) / 7;
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 1080, textAlign: 'center', ...DESTACADO, fontSize: 130,
    color: P.tinta + '30', filter: `blur(${Math.abs(t - .5) * 10}px)`, transform: `translateY(${(t - .5) * -60}px)`, opacity: 1 - lin(f, E0 - 10, E0) }}>{ENTRADAS[k].w}</div>;
};

export const A05Diccionario: React.FC = () => (
  <Marco pal={P} etiqueta="DICCIONARIO DEL CAFETERO" cortes={[0, ...ENTRADAS.map((_, i) => E0 + i * DE), FIN]} dur={DUR_A05} puntos={[FIN]} gigantes={[[0, 'DICCIONARIO'], ...ENTRADAS.map((e, i) => [E0 + i * DE, e.w.toUpperCase()] as [number, string]), [FIN, 'TU PALABRA']]}>
    <En a={0} b={E0 + 2}>
      <Titulo a="Diccionario del" b="cafetero." desde={-14} hasta={E0 - 8} top={560} size={110} />
      <Etiqueta texto="5 PALABRAS PARA PEDIR COMO UN EXPERTO" desde={14} hasta={E0 - 10} top={930} />
      <Ruleta />
    </En>
    {ENTRADAS.map((_, i) => <Pagina key={i} i={i} />)}
    <Cierre desde={FIN} a="¿Cuál es" b="tu palabra?" cta="Mandáselo al que pide «un café» y listo" top={640} ctaTop={1080} />
  </Marco>);
