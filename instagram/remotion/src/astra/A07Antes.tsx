// 07 · Antes y después de tener cafetera de grano — deslizador que revela la foto.
import React from 'react';
import { Img, staticFile, useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, En, lin, io, out, MONO, DESTACADO } from './base';

export const DUR_A07 = 660;
const P = PAL.menta;
const S0 = 60, DS = 120, FIN = S0 + 4 * DS;
const PARES = [
  { a: 'Tu café de las 8:', b: 'de recalentado a recién hecho.', antes: 'taza-microondas.jpg', fa: '50% 50%', despues: 'primer-sorbo.jpg', fd: '50% 35%' },
  { a: 'Tu cortado:', b: 'del de la esquina al de tu casa.', antes: 'pedis-cortado-real.jpg', fa: '50% 50%', despues: 'pedis-cortado-ideal.jpg', fd: '45% 45%' },
  { a: 'Cuando vienen visitas:', b: 'de “¿tenés mate?” a “¿me hacés otro?”', antes: 'visita-mate.jpg', fa: '50% 35%', despues: 'familia-cafe-mesa.jpg', fd: '50% 50%' },
  { a: 'Las mañanas:', b: 'de apurado a sin apuro.', antes: 'hora-11-compu.jpg', fa: '50% 35%', despues: 'manana-sin-apuro-55.jpg', fd: '55% 45%' },
];
const X = 70, Y = 590, W = 940, H = 840;

const Chip: React.FC<{ t: string; lado: 'izq' | 'der'; op: number; fondo: string }> = ({ t, lado, op, fondo }) =>
  <div style={{ position: 'absolute', top: 26, [lado === 'izq' ? 'left' : 'right']: 26, padding: '10px 22px', borderRadius: 40, background: fondo, color: '#fff',
    fontFamily: MONO, fontWeight: 700, fontSize: 26, letterSpacing: '.14em', opacity: op, zIndex: 4 }}>{t}</div>;

const Par: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame();
  const p = PARES[i], s = S0 + i * DS;
  if (f < s || f >= s + DS) return null;
  const entra = lin(f, s, s + 16, 0, 1, io), sale = lin(f, s + DS - 12, s + DS, 0, 1, io);
  // el deslizador amaga, vuelve un poco y termina de abrir
  const pos = lin(f, s + 26, s + 46, 0, .42, io) - lin(f, s + 48, s + 56, 0, .08, io) + lin(f, s + 58, s + 84, 0, .66, io);
  const hx = W * Math.min(1, pos);
  return <div style={{ position: 'absolute', left: X, top: Y + (1 - entra) * 120 - sale * 60, width: W, height: H, borderRadius: 32, overflow: 'hidden',
    opacity: entra * (1 - sale), filter: `blur(${(1 - entra) * 14 + sale * 14}px)`, boxShadow: '0 30px 70px rgba(0,0,0,.18)' }}>
    <Img src={staticFile(p.antes)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: p.fa,
      filter: 'saturate(.55) brightness(.95)', transform: `scale(${lin(f, s, s + DS, 1.12, 1.02)})` }} />
    <Img src={staticFile(p.despues)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: p.fd,
      clipPath: `inset(0 ${100 - Math.min(1, pos) * 100}% 0 0)`, transform: `scale(${lin(f, s, s + DS, 1.02, 1.1)})` }} />
    <Chip t="ANTES" lado="der" op={lin(f, s + 10, s + 18) * (1 - lin(f, s + 70, s + 80))} fondo="rgba(20,20,20,.72)" />
    <Chip t="DESPUÉS" lado="izq" op={lin(f, s + 30, s + 38)} fondo={P.acento} />
    {pos > 0 && pos < 1 && <>
      <div style={{ position: 'absolute', left: hx - 3, top: 0, bottom: 0, width: 6, background: '#fff', zIndex: 5, boxShadow: '0 0 20px rgba(0,0,0,.3)' }} />
      <div style={{ position: 'absolute', left: hx - 46, top: H / 2 - 46, width: 92, height: 92, borderRadius: '50%', background: '#fff', zIndex: 6,
        display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 34, color: P.tinta, boxShadow: '0 8px 24px rgba(0,0,0,.25)' }}>‹ ›</div>
    </>}
  </div>;
};

// gancho: el deslizador ya se mueve en el primer cuadro
const Gancho: React.FC = () => {
  const f = useCurrentFrame();
  const pos = .5 + Math.sin(f / 9) * .32, sale = lin(f, S0 - 12, S0, 0, 1, io);
  return <div style={{ position: 'absolute', left: X, top: Y, width: W, height: H, borderRadius: 32, overflow: 'hidden', opacity: 1 - sale,
    filter: `blur(${sale * 14}px)`, boxShadow: '0 30px 70px rgba(0,0,0,.18)' }}>
    <Img src={staticFile('cara-decepcion-60.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', filter: 'saturate(.55)' }} />
    <Img src={staticFile('pareja-domingo-60.jpg')} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', clipPath: `inset(0 ${100 - pos * 100}% 0 0)` }} />
    <div style={{ position: 'absolute', left: W * pos - 3, top: 0, bottom: 0, width: 6, background: '#fff', boxShadow: '0 0 20px rgba(0,0,0,.3)' }} />
    <div style={{ position: 'absolute', left: W * pos - 46, top: H / 2 - 46, width: 92, height: 92, borderRadius: '50%', background: '#fff', display: 'flex',
      alignItems: 'center', justifyContent: 'center', fontFamily: MONO, fontSize: 34, color: P.tinta }}>‹ ›</div>
  </div>;
};

export const A07Antes: React.FC = () => (
  <Marco pal={P} etiqueta="ANTES / DESPUÉS" cortes={[0, ...PARES.map((_, i) => S0 + i * DS), FIN]} dur={DUR_A07} gigantes={[[0, 'ANTES • DESPUÉS'], [S0, '8 AM'], [S0 + DS, 'CORTADO'], [S0 + 2 * DS, 'VISITAS'], [S0 + 3 * DS, 'MAÑANAS'], [FIN, 'TU ETAPA']]}>
    <En a={0} b={S0 + 2}><Titulo a="Tener cafetera de grano en casa," b="antes y después." desde={-14} hasta={S0 - 8} top={240} size={72} /><Gancho /></En>
    {PARES.map((p, i) => <En key={i} a={S0 + i * DS} b={S0 + (i + 1) * DS}>
      <Titulo a={p.a} b={p.b} desde={S0 + i * DS + 2} hasta={S0 + (i + 1) * DS - 12} top={240} size={66} />
      <Par i={i} />
    </En>)}
    <Cierre desde={FIN} a="¿En qué etapa" b="estás vos?" cta="Comentá: antes o después" top={620} ctaTop={1060} />
  </Marco>);
void out;
