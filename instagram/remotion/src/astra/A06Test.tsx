// 06 · Test: ¿qué cafetera va con vos? — preguntas con cuenta regresiva y opciones A/B.
import React from 'react';
import { useCurrentFrame } from 'remotion';
import { Marco, Titulo, Linea, Bloque, Cierre, Etiqueta, Foto, En, lin, io, out, back, SERIF, SANS, MONO, DESTACADO } from './base';

export const DUR_A06 = 690;
// verde oliva de la marca sobre crema (pedido de Lucas 17/12: nada de violeta)
const P = { fondo: '#F3EEE6', tinta: '#101012', gris: '#7C776E', acento: '#5B6E32' };
const Q0 = 70, DQ = 110, RES = Q0 + 3 * DQ, FIN = RES + 180;
const PREG = [
  { q: 'A la mañana tenés…', a: '5 minutos', b: 'media hora' },
  { q: 'En casa toman café…', a: 'varios', b: 'solo yo' },
  { q: 'Lo que más disfrutás es…', a: 'tomarlo', b: 'prepararlo' },
];

const Opcion: React.FC<{ letra: string; texto: string; y: number; desde: number }> = ({ letra, texto, y, desde }) => {
  const f = useCurrentFrame();
  const t = lin(f, desde, desde + 14, 0, 1, back(1.6));
  return <div style={{ position: 'absolute', left: 110, right: 110, top: y, height: 170, borderRadius: 90, border: `3px solid ${P.tinta}`, display: 'flex', alignItems: 'center',
    gap: 34, padding: '0 40px', transform: `scale(${.8 + .2 * t}) translateY(${(1 - t) * 40}px)`, opacity: Math.min(1, t * 1.4), background: P.fondo }}>
    <div style={{ width: 104, height: 104, borderRadius: '50%', background: P.acento, color: '#fff', ...DESTACADO, fontSize: 70,
      display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{letra}</div>
    <div style={{ fontFamily: SANS, fontWeight: 600, fontSize: 62, color: P.tinta, letterSpacing: '-.03em' }}>{texto}</div>
  </div>;
};

export const A06Test: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Marco pal={P} etiqueta="TEST · 3 PREGUNTAS" cortes={[0, Q0, Q0 + DQ, Q0 + 2 * DQ, RES, FIN]} dur={DUR_A06} gigantes={[[0, 'A O B'], [Q0, 'MAÑANA'], [Q0 + DQ, 'EN CASA'], [Q0 + 2 * DQ, 'DISFRUTAR'], [RES, 'RESULTADO'], [FIN, 'ESCRIBINOS']]}>
      <En a={0} b={Q0 + 2}>
        <Titulo a="¿Qué cafetera" b="va con vos?" desde={-14} hasta={Q0 - 8} top={500} size={110} />
        <Etiqueta texto="ANOTÁ TUS LETRAS · A O B" desde={16} hasta={Q0 - 10} top={850} color={P.acento} />
        {['A', 'B'].map((l, k) => <div key={k} style={{ position: 'absolute', left: 540 - 220 + k * 300 - 70, top: 1080, width: 140, height: 140, borderRadius: '50%',
          background: k ? P.tinta : P.acento, color: '#fff', ...DESTACADO, fontSize: 96, display: 'flex', alignItems: 'center', justifyContent: 'center',
          transform: `translateY(${Math.abs(Math.sin((f + k * 8) / 7)) * -50}px) scale(${lin(f, 6 + k * 4, 18 + k * 4, 0, 1, back(2))})`, opacity: 1 - lin(f, Q0 - 10, Q0) }}>{l}</div>)}
      </En>
      {PREG.map((p, i) => {
        const s = Q0 + i * DQ, cuenta = lin(f, s + 30, s + DQ - 10);
        return <En key={i} a={s} b={s + DQ}>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 230, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 30, color: P.gris, letterSpacing: '.14em',
            opacity: lin(f, s, s + 8) }}>PREGUNTA {i + 1} DE 3</div>
          <Bloque top={470}><Linea texto={p.q} desde={s + 4} hasta={s + DQ - 12} size={84} peso={700} /></Bloque>
          <div style={{ opacity: 1 - lin(f, s + DQ - 12, s + DQ) }}>
            <Opcion letra="A" texto={p.a} y={760} desde={s + 12} />
            <Opcion letra="B" texto={p.b} y={970} desde={s + 16} />
          </div>
          {/* barra de tiempo */}
          <div style={{ position: 'absolute', left: 110, right: 110, top: 1210, height: 12, borderRadius: 6, background: P.tinta + '18', opacity: lin(f, s + 28, s + 34) * (1 - lin(f, s + DQ - 12, s + DQ)) }}>
            <div style={{ width: `${(1 - cuenta) * 100}%`, height: '100%', borderRadius: 6, background: P.acento }} />
          </div>
          <div style={{ position: 'absolute', left: 0, right: 0, top: 1250, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 44, color: P.tinta,
            opacity: lin(f, s + 28, s + 34) * (1 - lin(f, s + DQ - 12, s + DQ)) }}>{Math.max(1, Math.ceil(3 - cuenta * 3))}</div>
        </En>;
      })}
      {/* resultados */}
      <En a={RES} b={FIN}>
        <Etiqueta texto="RESULTADOS" desde={RES} hasta={FIN - 12} top={230} color={P.acento} />
        <Titulo a="Si sacaste" b="mayoría de A…" desde={RES + 2} hasta={RES + 80} top={300} size={80} />
        <Foto src="espresso-magnifica.jpg" x={255} y={530} w={570} h={760} desde={RES + 8} hasta={RES + 78} foco="50% 50%" zoom={[1.05, 1]} radio={30} />
        <Bloque top={1325}><Linea texto="Automática de grano: botón, y listo." desde={RES + 16} hasta={RES + 80} size={50} peso={600} /></Bloque>
        {f >= RES + 88 && <>
          <Titulo a="Si sacaste" b="mayoría de B…" desde={RES + 90} hasta={FIN - 12} top={300} size={80} />
          <Foto src="oler-paquete.jpg" x={255} y={530} w={570} h={760} desde={RES + 94} hasta={FIN - 14} foco="50% 35%" zoom={[1.05, 1]} radio={30} />
          <Bloque top={1325}><Linea texto="Te gusta el ritual: molinillo y cafetera manual." desde={RES + 102} hasta={FIN - 12} size={50} peso={600} /></Bloque>
        </>}
      </En>
      <Cierre desde={FIN} a="Comentá tus letras" b="y te decimos cuál." cta="Escribinos y te contamos qué hay disponible" top={560} ctaTop={1000} />
    </Marco>);
};
void io;
