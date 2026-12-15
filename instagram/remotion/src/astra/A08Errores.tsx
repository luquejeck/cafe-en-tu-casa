// 08 · 3 errores que arruinan tu café en casa — documento a máquina, el error se tacha con barra negra.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, Etiqueta, Foto, En, lin, io, out, back, SERIF, SANS, MONO, DESTACADO } from './base';

export const DUR_A08 = 660;
const P = PAL.blanco;
const E0 = 60, DE = 160, FIN = E0 + 3 * DE;
const ERR = [
  { mal: 'Guardar el café en la heladera.', bien: 'Frasco cerrado, lugar fresco y oscuro.', por: 'La heladera le pasa humedad y olores.', foto: 'cafe-heladera.jpg', foco: '50% 50%' },
  { mal: 'Comprar molido para todo el mes.', bien: 'Grano entero, molido en el momento.', por: 'El molido pierde aroma mucho más rápido.', foto: 'capsula-vs-grano.jpg', foco: '62% 55%' },
  { mal: 'Recalentarlo en el microondas.', bien: 'Hacelo cuando lo vas a tomar.', por: 'Recalentado se pone más amargo.', foto: 'taza-microondas.jpg', foco: '50% 50%' },
];

const Error: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame();
  const e = ERR[i], s = E0 + i * DE;
  const n = Math.floor(lin(f, s + 6, s + 28, 0, e.mal.length));
  const barra = lin(f, s + 34, s + 44, 0, 1, io);
  const nb = Math.floor(lin(f, s + 50, s + 72, 0, e.bien.length));
  const sale = lin(f, s + DE - 12, s + DE, 0, 1, io);
  return <div style={{ position: 'absolute', inset: 0, opacity: 1 - sale, filter: `blur(${sale * 12}px)` }}>
    <div style={{ position: 'absolute', left: 70, top: 220, display: 'flex', alignItems: 'center', gap: 18, fontFamily: SANS, fontWeight: 700, fontSize: 28, letterSpacing: '.14em', color: P.gris,
      opacity: lin(f, s, s + 8) }}>
      <span style={{ width: 44, height: 44, borderRadius: '50%', background: P.acento, color: '#fff', display: 'inline-flex', alignItems: 'center', justifyContent: 'center',
        fontSize: 26, letterSpacing: 0, transform: `scale(${lin(f, s, s + 12, 0, 1, back(2))})` }}>✕</span>ERROR N.º 0{i + 1}</div>
    <div style={{ position: 'absolute', left: 70, right: 70, top: 300, fontFamily: SANS, fontWeight: 600, fontSize: 60, lineHeight: 1.25, letterSpacing: '-.03em', color: P.tinta }}>
      <span style={{ backgroundImage: `linear-gradient(${P.tinta}, ${P.tinta})`, backgroundRepeat: 'no-repeat', backgroundSize: `${barra * 100}% 88%`, backgroundPosition: '0 60%',
        WebkitBoxDecorationBreak: 'clone', boxDecorationBreak: 'clone', padding: '0 6px' } as React.CSSProperties}>{e.mal.slice(0, n)}</span>{n < e.mal.length && Math.floor(f / 5) % 2 === 0 ? <span style={{ color: P.acento }}>▌</span> : null}</div>
    <div style={{ position: 'absolute', left: 70, top: 520, fontFamily: SANS, fontWeight: 700, fontSize: 28, letterSpacing: '.14em', color: P.acento, opacity: lin(f, s + 46, s + 52) }}>MEJOR:</div>
    <div style={{ position: 'absolute', left: 70, right: 60, top: 560, ...DESTACADO, fontSize: 74, lineHeight: 1.12, color: P.acento }}>
      {e.bien.slice(0, nb)}</div>
    <Foto src={e.foto} x={70} y={790} w={940} h={560} desde={s + 10} foco={e.foco} radio={26} filtro={`grayscale(${barra}) brightness(${1 - barra * .1})`} zoom={[1.18, 1.04]} />
    {/* sello sobre la foto */}
    <div style={{ position: 'absolute', left: 540, top: 1070, transform: `translate(-50%,-50%) rotate(-8deg) scale(${lin(f, s + 40, s + 48, 2.4, 1, out)})`, opacity: lin(f, s + 40, s + 44),
      border: `6px solid #fff`, color: '#fff', background: P.tinta + 'CC', fontFamily: SANS, fontWeight: 900, fontSize: 96, padding: '6px 40px', borderRadius: 18, letterSpacing: '.04em', zIndex: 8 }}>NO</div>
    <div style={{ position: 'absolute', left: 70, right: 70, top: 1385, fontFamily: SANS, fontWeight: 500, fontSize: 44, color: P.tinta, letterSpacing: '-.02em',
      opacity: lin(f, s + 76, s + 84), filter: `blur(${lin(f, s + 76, s + 86, 10, 0, out)}px)` }}><b style={{ color: P.acento }}>Por qué:</b> {e.por}</div>
  </div>;
};

export const A08Errores: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Marco pal={P} etiqueta="ERRORES COMUNES" cortes={[0, E0, E0 + DE, E0 + 2 * DE, FIN]} dur={DUR_A08} gigantes={[[0, 'ERRORES'], [E0, 'HELADERA'], [E0 + DE, 'MOLIDO'], [E0 + 2 * DE, 'MICROONDAS'], [FIN, '¿CUÁNTOS?']]}>
      <En a={0} b={E0 + 2}>
        <Titulo a="3 errores que" b="arruinan tu café en casa." desde={-14} hasta={E0 - 8} top={280} size={84} />
        <Etiqueta texto="¿CUÁNTOS HACÉS?" desde={12} hasta={E0 - 10} top={650} color={P.acento} />
        {[0, 1, 2].map(k => <div key={k} style={{ position: 'absolute', left: 120 + k * 290, top: 800, width: 260, height: 360, borderRadius: 20, overflow: 'hidden',
          transform: `rotate(${(k - 1) * 4}deg) translateY(${lin(f, 4 + k * 4, 20 + k * 4, 200, 0, out)}px)`, opacity: lin(f, 4 + k * 4, 14 + k * 4) * (1 - lin(f, E0 - 10, E0)) }}>
          <Foto src={ERR[k].foto} x={0} y={0} w={260} h={360} entra="nada" foco={ERR[k].foco} radio={20} zoom={[1, 1]} sombra={false} />
          <div style={{ position: 'absolute', inset: 0, background: P.tinta, transformOrigin: 'left', transform: `scaleY(${lin(f, 30 + k * 5, 38 + k * 5)})`, opacity: .85, zIndex: 9 }} />
        </div>)}
      </En>
      {ERR.map((_, i) => <En key={i} a={E0 + i * DE} b={E0 + (i + 1) * DE}><Error i={i} /></En>)}
      <Cierre desde={FIN} a="¿Cuántos" b="hacías?" cta="Mandáselo al que guarda el café en la heladera" top={600} ctaTop={1000} />
    </Marco>);
};
