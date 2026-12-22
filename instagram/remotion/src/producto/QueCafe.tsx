// "¿Qué café es?": el vaso se llena, hay que adivinar antes de que se vacíe la barra. Cinco y remate con la máquina.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, T, cl, tr, mz, SAL, ENT, IO, EXP, bote, temblor, foto, VERDE, Golpe, Bajada, Logo, Maq, Explosion, Vapor } from './base';
import { SANS } from '../kit';
export const DUR_P_CAFE = 420;
const P = 63, REV = 38, FIN = 5 * P;
const L = [ // archivo, nombre, bajada, colores del chorro (primero / después)
  ['capuchino', 'Capuchino.', 'Mucha espuma.', '#4a2210', '#fff6e8'], ['espresso', 'Espresso.', 'Corto e intenso.', '#4a2210', '#4a2210'],
  ['latte', 'Latte.', 'Mucha leche.', '#f3dcb8', '#4a2210'], ['largo', 'Café largo.', 'Más agua, más suave.', '#4a2210', '#4a2210'], ['cortado', 'Cortado.', 'Un poco de leche.', '#4a2210', '#f3dcb8']] as const;
const cuadro = (q: string, g: number) => foto(`${q}-${String(Math.round(cl(g) * 23)).padStart(2, '0')}.webp`);
const Vaso: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame(), a = i * P, u = f - a; if (u < (i ? -6 : 0) || u >= P + 1) return null;
  const [q, nom, baj, c1, c2] = L[i], g = i ? cl((u - 2) / 26) : cl(.3 + u / 34), ll = g < 1;
  const en = i ? tr(f, a - 6, a + 3, EXP) : 1, sa = i < 4 ? tr(u, P - 6, P + 1, ENT) : 0, r = bote(u, REV, 9, 230), W = 830, X = 540 + (1 - en) * 1000 - sa * 1000, Y = 1590;
  const onda = tr(u, REV, REV + 12, SAL), corte = g < .55 ? c1 : c2, wb = Math.sin(f * .8) * 2;
  return <>
    {u >= REV && <div style={{ position: 'absolute', left: X - 1300, top: 1180 - 1300, width: 2600, height: 2600, borderRadius: 1300, background: i % 2 ? T.verde : T.ficha, transform: `scale(${onda})`, zIndex: 1 }} />}
    {ll && u > 0 && <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0, zIndex: 3 }}>
      <path d={`M${X - 15 + wb} 560 C${X - 12} 800 ${X - 17 + wb} 1100 ${X - 13} ${Y - 170} L${X + 13} ${Y - 170} C${X + 17 - wb} 1100 ${X + 12} 800 ${X + 15 + wb} 560 Z`} fill={corte} /><rect x={X - 6} y={560} width={5} height={870} fill="#fff" opacity={.28} />
    </svg>}
    <div style={{ position: 'absolute', zIndex: 2, left: X - 320, top: Y - 62, width: 640, height: 110, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(40,52,18,.42), rgba(40,52,18,0))' }} />
    <Img src={cuadro(q, g)} style={{ position: 'absolute', zIndex: 5, width: W, height: W * 1.25, left: X - W / 2, top: Y - W * 1.12, transformOrigin: '50% 90%', transform: `scale(${1 + (u >= REV ? .09 * r : 0)}, ${1 + (u >= REV ? .09 * r : 0)}) rotate(${(1 - en) * 14 - sa * 14 + (ll ? Math.sin(f * 1.7) * .5 : 0)}deg)` }} />
    {u >= REV && <Vapor x={X} y={760} de={a + REV - 20} z={6} />}
    {u >= REV && <Explosion e={(u - REV) * .9} n={26} y={1180} fuerza={1.15} semilla={'q' + i} />}
    <Golpe t={i ? '¿Y este?' : '¿Qué café es?'} y={300} de={i ? a + 1 : -99} a={a + REV - 3} size={i ? 200 : 156} />
    {u < REV && u >= 0 && <div style={{ position: 'absolute', zIndex: 20, left: 290, width: 500, top: 528, height: 26, borderRadius: 13, background: 'rgba(91,110,50,.2)', overflow: 'hidden' }}><div style={{ width: `${(1 - cl(u / (REV - 2))) * 100}%`, height: 26, borderRadius: 13, background: u > 24 ? '#D9822B' : T.oliva }} /></div>}
    <Golpe t={nom} y={278} de={a + REV} a={a + P - 5} size={nom.length > 9 ? 188 : 215} />
    <Bajada t={baj} y={500} de={a + REV + 5} a={a + P - 5} size={64} />
  </>;
};
export const QueCafe: React.FC = () => {
  const f = useCurrentFrame(), n = Math.min(4, Math.floor(f / P)), [tx, ty] = [0, 1, 2, 3, 4].map(i => temblor(f, i * P + REV, 16, 9)).concat([temblor(f, FIN + 46, 26, 12)]).reduce((s, q) => [s[0] + q[0], s[1] + q[1]], [0, 0]);
  const cae = tr(f, FIN + 36, FIN + 46, ENT), fs = f >= FIN + 46 ? Math.exp(-(f - FIN - 46) / 4) * Math.cos((f - FIN - 46) * .9) : 0;
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}><AbsoluteFill style={{ transform: `translate(${tx}px,${ty}px)` }}>
    {f < FIN + 1 && [0, 1, 2, 3, 4].map(i => <Vaso key={i} i={i} />)}
    {f < FIN && <div style={{ position: 'absolute', zIndex: 22, top: 212, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 16 }}>{L.map((_, i) => { const ok = f >= i * P + REV; return <div key={i} style={{ width: 52, height: 52, borderRadius: 26, background: ok ? T.oliva : '#fff', border: `5px solid ${i === n || ok ? T.oliva : '#b9c795'}`, boxSizing: 'border-box', color: ok ? '#fff' : T.oliva, fontFamily: SANS, fontWeight: 700, fontSize: 28, lineHeight: '42px', textAlign: 'center' }}>{i + 1}</div>; })}</div>}
    {f >= FIN && <>
      {f >= FIN + 36 && <Maq w={1180} y={mz(500, 1500, cae)} sx={1 + fs * .05} sy={1 - fs * .08} sombra={cae >= 1} z={4} />}
      {[2, 0, 4, 3, 1].map((j, i) => { const k = bote(f, FIN + i * 3, 12), s = 250, golpe = f >= FIN + 46 ? Math.abs(Math.sin(cl((f - FIN - 46) / 9) * Math.PI)) * (50 + 20 * (i % 2)) : 0; return <Img key={j} src={cuadro(L[j][0], 1)} style={{ position: 'absolute', zIndex: 8, width: s, height: s * 1.25, left: 540 + (i - 2) * 202 - s / 2, top: mz(1400, 1640, 1) - s * 1.12 + (1 - k) * 700 - golpe, transform: `scale(${mz(1.0, 1, cae)}) rotate(${golpe * .12 * (i % 2 ? 1 : -1)}deg)` }} />; })}
      <Golpe t={'¿Cuántos\nadivinaste?'} y={300} de={FIN + 2} a={FIN + 33} size={170} />
      <Golpe t={'Esta los hace\na los cinco.'} y={265} de={FIN + 47} size={136} />
      <Logo y={205} de={FIN + 50} /><Bajada t="Los precios, en el link de la bio." y={1690} de={FIN + 60} size={54} />
    </>}
  </AbsoluteFill></AbsoluteFill>;
};
