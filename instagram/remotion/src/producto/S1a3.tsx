import React from 'react';
import { useCurrentFrame, T, cl, tr, mz, IO, CAM, SAL, suave, Texto, Bajada, Vapor, Vaso, Cierre, Fondo, Linea, CAFE, LECHE, SANS, Pieza } from './serie';

// 1 · Pausá el video: ese es tu café de hoy. Un café nuevo cada 4 cuadros, siempre nítido para que la pausa caiga bien.
export const DUR_S1 = 390;
const C5 = [['capuchino', 'Capuchino'], ['espresso', 'Espresso'], ['latte', 'Latte'], ['largo', 'Café largo'], ['cortado', 'Cortado']] as const;
const ORD = [0, 3, 1, 4, 2, 0, 1, 3, 2, 4, 1, 0, 4, 3, 2, 1, 4, 0, 2, 3];
export const S1: React.FC = () => {
  const f = useCurrentFrame(), G = 216, R = 300; const p = f < G - 40 ? Math.floor(f / 4) : f < G ? 44 + Math.floor(5 * Math.sqrt((f - G + 40) / 40) * 1) : 49, c = C5[ORD[p % 20]], q = suave(f, G, 26), sale = tr(f, R - 10, R, IO);
  return <Fondo>
    {f < G + 14 && <div style={{ opacity: 1 - tr(f, G, G + 12, IO) }}>
      <Vaso q={c[0]} w={800} y={1430} /><div style={{ position: 'absolute', zIndex: 20, left: 0, right: 0, top: 1500, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 150, letterSpacing: '-.045em', color: T.osc }}>{c[1]}</div></div>}
    <Texto t="Pausá el video." y={225} a={G - 6} size={138} /><Bajada t="Ese es tu café de hoy." y={390} a={G - 6} size={72} peso={600} />
    {f >= G && f < R + 6 && <div style={{ opacity: 1 - sale }}>{[2, 0, 4, 3, 1].map((j, i) => { const k = suave(f, G + 6 + i * 3, 24); return <Vaso key={j} q={C5[j][0]} w={236} x={540 + (i - 2) * 200} y={1230 + (1 - k) * 60} o={k} sombra={false} />; })}<Texto t={'¿Cuál\nte tocó?'} y={400} de={G + 4} a={R - 10} size={200} /></div>}
    <Cierre de={R} t={'Esta te hace\nlos cinco.'} />
  </Fondo>;
};

// 2 · ¿Cuánta leche lleva cada uno?
export const DUR_S2 = 435;
const LEC = [['espresso', 'Espresso.', 'Nada de leche', 0, 0], ['cortado', 'Cortado.', 'Un poco', .28, .42], ['latte', 'Latte.', 'Mucha', 1, .35], ['capuchino', 'Capuchino.', 'Menos leche, más espuma', .62, .42]] as const;
export const S2: React.FC = () => {
  const f = useCurrentFrame(), A = 54, P = 72, FIN = A + 4 * P;
  const barra = (i: number) => i < 0 ? 0 : LEC[i][3], i = Math.floor((f - A) / P), u = f - A - i * P, kb = f < A ? 0 : i > 3 ? barra(3) : mz(barra(i - 1), barra(i), tr(u, 4, 40, IO));
  return <Fondo>
    {f < A + 8 && <div style={{ opacity: 1 - tr(f, A - 6, A + 6, IO) }}><Vaso q="latte" g={.30 + .7 * cl(f / 44)} chorro={f < 30 ? LECHE : CAFE} k={1 + tr(f, 38, 46)} /></div>}
    <Texto t={'¿Cuánta leche\nlleva?'} y={215} a={A - 8} size={142} />
    {LEC.map(([q, n, b, , g0], j) => { const v = f - A - j * P; if (v < -6 || v > P + 6) return null; const g = g0 + (1 - g0) * tr(v, 2, 40); return <div key={j} style={{ opacity: tr(v, -6, 6, IO) * (1 - tr(v, P - 6, P + 6, IO)) }}>
      <Vaso q={q} g={g} w={810 * mz(.98, 1.03, tr(v, 0, P))} y={1500} chorro={j ? LECHE : CAFE} k={v < 38 ? cl((v + 2) / 6) : 1 + tr(v, 38, 46)} />{v > 38 && <Vapor x={540} y={700} de={A + j * P + 38} z={6} />}
      <Texto t={n} y={212} de={A + j * P} a={A + (j + 1) * P - 8} size={180} /><Bajada t={b} y={420} de={A + j * P + 5} a={A + (j + 1) * P - 6} size={70} peso={600} /></div>; })}
    {f >= A - 6 && f < FIN + 8 && <div style={{ position: 'absolute', zIndex: 22, left: 190, width: 700, top: 1600, opacity: tr(f, A - 6, A + 6) }}><div style={{ height: 44, borderRadius: 22, background: 'rgba(91,110,50,.20)', overflow: 'hidden' }}><div style={{ height: 44, width: `${kb * 100}%`, borderRadius: 22, background: 'linear-gradient(#fff, #f3e7d3)', boxShadow: '0 4px 14px rgba(40,52,18,.25)' }} /></div><div style={{ textAlign: 'center', marginTop: 18, fontFamily: SANS, fontWeight: 600, fontSize: 48, letterSpacing: '-.02em', color: T.oliva }}>leche</div></div>}
    <Cierre de={FIN} t={'La leche,\na tu gusto.'} />
  </Fondo>;
};

// 3 · ¿Cuál es más fuerte? Mismo grano, distinta agua.
export const DUR_S3 = 390;
export const S3: React.FC = () => {
  const f = useCurrentFrame(), Q = 84, M = 156, D = 222, FIN = 300;
  const gana = tr(f, Q, Q + 20, CAM) * (1 - tr(f, M - 4, M + 16, CAM)), agua = tr(f, D, D + 20, CAM), sale = tr(f, FIN - 8, FIN + 4), gr = f - M;
  const ge = cl(.25 + f / 50), gl = cl(.25 + f / 78);
  return <Fondo>{f < FIN + 8 && <div style={{ opacity: 1 - sale }}>
    <Vaso q="espresso" g={ge} x={mz(290, 540, gana)} w={mz(520, 780, gana)} y={mz(1400, 1540, gana)} o={1 - .75 * agua} chorro={CAFE} k={ge < 1 ? 1 : 1 + tr(f, 38, 46)} z={8} />
    <Vaso q="largo" g={gl} x={mz(790, 1250, gana)} w={mz(520, 480, gana) * (1 + .08 * agua)} y={1400} o={1 - gana} chorro={CAFE} k={gl < 1 ? 1 : 1 + tr(f, 59, 67)} />
    {f < Q + 8 || (f >= M + 6) ? <div style={{ position: 'absolute', left: 0, right: 0, top: 1440, zIndex: 20, fontFamily: SANS, fontWeight: 600, fontSize: 62, letterSpacing: '-.03em', color: T.oliva, opacity: f < Q + 8 ? 1 - tr(f, Q - 4, Q + 4) : tr(f, M + 8, M + 18) }}><span style={{ position: 'absolute', left: 0, width: 580, textAlign: 'center' }}>corto</span><span style={{ position: 'absolute', left: 500, width: 580, textAlign: 'center' }}>largo</span></div> : null}
    <Texto t={'¿Cuál es\nmás fuerte?'} y={225} a={Q - 8} size={160} /><Linea y={600} de={0} a={Q} />
    <Texto t="El corto." y={270} de={Q + 2} a={M - 8} size={200} /><Bajada t="Menos agua, más intenso." y={500} de={Q + 8} a={M - 8} size={66} />
    <Texto t={'Mismo grano.'} y={250} de={M} size={150} /><Texto t={'Distinta agua.'} y={420} de={D} size={150} />
    {gr > 0 && gr < 80 && [0, 1].map(s => <Pieza key={s} q="grano" n={(gr * .6) % 24} w={150} x={s ? 790 : 290} y={mz(560, 760, tr(gr, 0, 40, SAL))} o={tr(gr, 2, 12) * (1 - tr(gr, 56, 68))} z={9} />)}
  </div>}<Cierre de={FIN} t={'Vos elegís\ncuál.'} />
  </Fondo>;
};
