// "¿Qué café es?": el vaso se llena y hay que adivinar antes de que se acabe la línea. Cinco, y remate con la máquina.
import React from 'react';
import { AbsoluteFill, Img, useCurrentFrame, T, cl, tr, mz, SAL, IO, CAM, suave, foto, VERDE, Texto, Bajada, Logo, Maq, Vapor } from './base';
import { SANS } from '../kit';
export const DUR_P_CAFE = 450;
const P = 66, REV = 40, FIN = 5 * P, MAQ = FIN + 42;
const L = [ // archivo, nombre, bajada, colores del chorro (primero / después)
  ['capuchino', 'Capuchino.', 'Mucha espuma.', '#5a2c14', '#f6e9d6'], ['espresso', 'Espresso.', 'Corto e intenso.', '#5a2c14', '#5a2c14'],
  ['latte', 'Latte.', 'Mucha leche.', '#edd3ab', '#5a2c14'], ['largo', 'Café largo.', 'Más agua, más suave.', '#5a2c14', '#5a2c14'], ['cortado', 'Cortado.', 'Un poco de leche.', '#5a2c14', '#edd3ab']] as const;
const cuadro = (q: string, g: number) => foto(`${q}-${String(Math.round(cl(g) * 23)).padStart(2, '0')}.webp`);
const Vaso: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame(), a = i * P, u = f - a; if (u < (i ? -6 : 0) || u >= P + 4) return null;
  const [q, nom, baj, c1, c2] = L[i], g = i ? cl((u - 2) / 32) : cl(.3 + u / 44), en = i ? tr(u, -6, 6, IO) : 1, sa = tr(u, P - 7, P + 4, IO), r = tr(u, REV - 4, P, CAM), W = 830 * mz(.97, 1.05, r), Y = 1590, cae = i ? tr(u, 0, 6) : 1, fin = tr(g, .93, 1);
  return <AbsoluteFill style={{ opacity: en * (1 - sa) }}>
    {g < 1 && <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0, zIndex: 3 }}><defs><linearGradient id={'v' + i} x1="0" x2="1" y1="0" y2="0"><stop offset="0" stopColor={g < .55 ? c1 : c2} /><stop offset=".35" stopColor="#fff" stopOpacity=".55" /><stop offset=".5" stopColor={g < .55 ? c1 : c2} /></linearGradient></defs>
      <rect x={530} y={mz(620, 1420, fin)} width={20} height={mz(cae * 800, 0, fin)} rx={10} fill={g < .55 ? c1 : c2} /><rect x={530} y={mz(620, 1420, fin)} width={20} height={mz(cae * 800, 0, fin)} rx={10} fill={`url(#v${i})`} opacity={.5} /></svg>}
    <div style={{ position: 'absolute', zIndex: 2, left: 220, top: Y - 62, width: 640, height: 110, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(40,52,18,.36), rgba(40,52,18,0))' }} />
    <Img src={cuadro(q, g)} style={{ position: 'absolute', zIndex: 5, width: W, height: W * 1.25, left: 540 - W / 2, top: Y - W * 1.12 }} />
    {u >= REV - 6 && <Vapor x={540} y={740} de={a + REV - 6} z={6} />}
    <Texto t={i ? '¿Y este?' : '¿Qué café es?'} y={300} de={i ? a : -99} a={a + REV - 8} size={i ? 180 : 150} />
    {u < REV && <div style={{ position: 'absolute', zIndex: 20, left: 390, width: 300, top: 540, height: 8, borderRadius: 4, background: 'rgba(91,110,50,.18)', opacity: 1 - tr(u, REV - 7, REV) }}><div style={{ width: `${(1 - cl(u / (REV - 5))) * 100}%`, height: 8, borderRadius: 4, background: T.oliva }} /></div>}
    <Texto t={nom} y={290} de={a + REV} size={nom.length > 9 ? 178 : 200} /><Bajada t={baj} y={515} de={a + REV + 5} size={62} />
  </AbsoluteFill>;
};
export const QueCafe: React.FC = () => {
  const f = useCurrentFrame(), n = Math.min(4, Math.floor(f / P)), m = suave(f, MAQ, 30);
  return <AbsoluteFill style={{ background: VERDE, overflow: 'hidden' }}>
    {f < FIN + 4 && [0, 1, 2, 3, 4].map(i => <Vaso key={i} i={i} />)}
    {f < FIN && <div style={{ position: 'absolute', zIndex: 22, top: 222, left: 0, right: 0, textAlign: 'center', fontFamily: SANS, fontWeight: 600, fontSize: 46, letterSpacing: '-.02em', color: T.oliva }}>{n + 1} de 5</div>}
    {f >= FIN - 2 && <>
      {f >= MAQ && <AbsoluteFill style={{ opacity: m }}><Maq w={1000 * mz(1.06, 1, m)} y={1530} sombra z={4} /></AbsoluteFill>}
      {[2, 0, 4, 3, 1].map((j, i) => { const k = suave(f, FIN + i * 4, 24), s = 236; return <Img key={j} src={cuadro(L[j][0], 1)} style={{ position: 'absolute', zIndex: 8, width: s, height: s * 1.25, left: 540 + (i - 2) * 198 - s / 2, top: mz(1260, 1655, tr(f, MAQ - 12, MAQ + 16, CAM)) - s * 1.12 + (1 - k) * 60, opacity: k }} />; })}
      <Texto t={'¿Cuántos\nadivinaste?'} y={420} de={FIN - 3} a={MAQ - 6} size={168} />
      <Logo y={205} de={MAQ + 14} /><Texto t={'Esta los hace\na los cinco.'} y={270} de={MAQ + 6} size={126} /><Bajada t="Los precios, en el link de la bio." y={1700} de={MAQ + 22} size={54} />
    </>}
  </AbsoluteFill>;
};
