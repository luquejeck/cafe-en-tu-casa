// 02 · Grano, molido o cápsula — tres columnas y rondas de ✓/✗.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Linea, Bloque, Foto, Cierre, En, lin, io, out, back, SERIF, SANS, MONO, DESTACADO } from './base';

export const DUR_A02 = 630;
const P = PAL.tinta;
const COLS = [
  { n: 'GRANO', foto: 'granos-oscuros.jpg', foco: '50% 55%', z: [1.2, 1.05] as [number, number] },
  { n: 'MOLIDO', foto: 'capsula-vs-grano.jpg', foco: '63% 47%', z: [2.7, 2.35] as [number, number] },
  { n: 'CÁPSULA', foto: 'capsula-vs-grano.jpg', foco: '20% 32%', z: [2.7, 2.35] as [number, number] },
];
const X = [70, 400, 730], W = 280;
const RONDAS = [
  { t: 'Se muele en el momento', m: [1, 0, 0] },
  { t: 'Elegís cualquier café del mercado', m: [1, 1, 0] },
  { t: 'Sin un envase descartable por taza', m: [1, 1, 0] },
];
const R0 = 90, DR = 110, PUNTAJE = R0 + 3 * DR, FIN = 520;
const RY = [945, 1095, 1245];

const Marca: React.FC<{ ok: boolean; x: number; y: number; desde: number }> = ({ ok, x, y, desde }) => {
  const f = useCurrentFrame();
  const s = lin(f, desde, desde + 12, 0, 1, back(2));
  return <svg width={74} height={74} viewBox="0 0 74 74" style={{ position: 'absolute', left: x - 37, top: y - 37, transform: `scale(${s})`, opacity: s > 0 ? 1 : 0, zIndex: 8 }}>
    {ok ? <><circle cx={37} cy={37} r={34} fill={P.acento} /><path d="M22 38 L33 49 L53 27" stroke="#fff" strokeWidth={7} fill="none" strokeLinecap="round" strokeLinejoin="round" /></>
      : <><circle cx={37} cy={37} r={32} fill="none" stroke={P.gris} strokeWidth={3} /><path d="M27 27 L47 47 M47 27 L27 47" stroke={P.gris} strokeWidth={5} strokeLinecap="round" /></>}
  </svg>;
};

export const A02Tres: React.FC = () => {
  const f = useCurrentFrame();
  const gana = lin(f, PUNTAJE + 20, PUNTAJE + 40, 0, 1, io);
  const sale = lin(f, FIN - 14, FIN, 0, 1, io);
  return (
    <Marco pal={P} etiqueta="CAFÉ EN CASA · COMPARATIVA" cortes={[0, R0, R0 + DR, R0 + 2 * DR, PUNTAJE, FIN]} dur={DUR_A02} puntos={[FIN]} gigantes={[[0, 'GRANO MOLIDO CÁPSULA'], [PUNTAJE, 'GRANO'], [FIN, 'EQUIPO']]}>
      <En a={0} b={PUNTAJE + 24}><Titulo a="Grano, molido o cápsula:" b="¿cuál conviene en casa?" desde={-14} hasta={PUNTAJE + 12} top={230} size={72} /></En>
      <En a={PUNTAJE + 24} b={FIN}><Titulo a="Por eso en casa" b="somos de grano." desde={PUNTAJE + 26} hasta={FIN - 14} top={230} size={72} /></En>
      <div style={{ opacity: 1 - sale, filter: `blur(${sale * 12}px)` }}>
        {COLS.map((c, i) => {
          const dim = i > 0 ? gana : 0;
          const puntos = RONDAS.filter((r, k) => r.m[i] && f >= R0 + k * DR + 25 + i * 6).length;
          return <div key={i} style={{ opacity: 1 - dim * .7, filter: `grayscale(${dim})` }}>
            <Foto src={c.foto} x={X[i]} y={480 - (i === 0 ? gana * 30 : 0)} w={W} h={300 + (i === 0 ? gana * 30 : 0)} desde={14 + i * 7} foco={c.foco} radio={24} zoom={c.z} />
            <div style={{ position: 'absolute', left: X[i], width: W, top: 800, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 30, letterSpacing: '.12em',
              color: i === 0 && gana > .5 ? P.acento : P.tinta, opacity: lin(f, 30 + i * 7, 42 + i * 7) }}>{c.n}</div>
            {f >= PUNTAJE && <div style={{ position: 'absolute', left: X[i], width: W, top: 1345, textAlign: 'center', ...DESTACADO,
              fontSize: 120, color: i === 0 ? P.acento : P.gris, opacity: lin(f, PUNTAJE + i * 5, PUNTAJE + 10 + i * 5),
              transform: `scale(${lin(f, PUNTAJE + i * 5, PUNTAJE + 14 + i * 5, 1.6, 1, back())})` }}>{puntos}<span style={{ fontSize: 60, color: P.gris }}>/3</span></div>}
          </div>;
        })}
        {RONDAS.map((r, k) => {
          const s = R0 + k * DR;
          return <React.Fragment key={k}>
            <div style={{ position: 'absolute', left: 70, right: 70, top: RY[k] - 80, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 38, color: P.tinta,
              letterSpacing: '-.02em', opacity: lin(f, s, s + 10) * (k === RONDAS.length - 1 || f < s + DR ? 1 : .45), filter: `blur(${lin(f, s, s + 12, 10, 0, out)}px)` }}>{r.t}</div>
            <div style={{ position: 'absolute', left: 70, right: 70, top: RY[k] + 60, height: 1, background: P.tinta + '22', opacity: lin(f, s, s + 20) }} />
            {r.m.map((m, i) => <Marca key={i} ok={!!m} x={X[i] + W / 2} y={RY[k] + 12} desde={s + 25 + i * 6} />)}
          </React.Fragment>;
        })}
      </div>
      <Cierre desde={FIN} a="¿Vos de qué" b="equipo sos?" cta="Comentá: grano, molido o cápsula" top={300} ctaTop={1480} />
      <En a={FIN} b={DUR_A02}>
        <Bloque top={760}>
          {['grano', 'molido', 'cápsula'].map((w, i) =>
            <div key={i} style={{ ...DESTACADO, fontSize: 150, lineHeight: 1.05, color: i === 0 ? P.acento : P.tinta + '33',
              opacity: lin(f, FIN + 14 + i * 6, FIN + 26 + i * 6), filter: `blur(${lin(f, FIN + 14 + i * 6, FIN + 28 + i * 6, 14, 0, out)}px)` }}>{w}</div>)}
        </Bloque>
      </En>
    </Marco>);
};
