// 04 · Tu café de la mañana en 60 segundos — reloj circular que avanza con las fotos adentro.
import React from 'react';
import { Img, staticFile, useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, En, Etiqueta, lin, io, out, back, MONO, DESTACADO } from './base';

export const DUR_A04 = 700;
const P = PAL.oliva;
const A = 75, B = 525;                       // el reloj corre 60 s en 450 cuadros
const seg = (f: number) => lin(f, A, B, 0, 60);
const cuadro = (s: number) => A + (s / 60) * (B - A);
const PASOS = [
  { s: 0, a: 'Apretás', b: 'un botón.', foto: 'espresso-magnifica.jpg', foco: '42% 30%' },
  { s: 8, a: 'Muele el grano', b: 'en el momento.', foto: 'granos-oscuros.jpg', foco: '50% 55%' },
  { s: 22, a: 'Cae el espresso,', b: 'lento y con crema.', foto: 'espresso-magnifica.jpg', foco: '47% 74%' },
  { s: 44, a: 'Primer sorbo.', b: 'Silencio.', foto: 'primer-sorbo.jpg', foco: '50% 30%' },
  { s: 60, a: 'Listo.', b: 'Te sobró la mañana.', foto: 'manana-sin-apuro-55.jpg', foco: '55% 45%' },
];
const CX = 540, CY = 960, R = 320;

export const A04Minuto: React.FC = () => {
  const f = useCurrentFrame();
  const s = seg(f);
  const aro = lin(f, 20, 60, 0, 1, io);
  const sale = lin(f, 590, 604, 0, 1, io);
  const golpe = lin(f, B, B + 6, 0, 1) * lin(f, B + 6, B + 20, 1, 0);
  const cortes = [0, ...PASOS.map(p => Math.round(cuadro(p.s))), 604];
  return (
    <Marco pal={P} etiqueta="RITUAL · 60 SEGUNDOS" cortes={cortes} dur={DUR_A04} puntos={[604]} gigantes={[[0, '60 SEGUNDOS'], ...PASOS.map(p => [Math.round(cuadro(p.s)), p.a.replace(/[.,]/g, '').toUpperCase()] as [number, string]), [604, 'TU TIEMPO']]}>
      <En a={0} b={A + 4}><Titulo a="Tu café de la mañana," b="en 60 segundos." desde={-14} hasta={A - 8} top={270} size={84} /></En>
      {PASOS.map((p, i) => {
        const a = Math.round(cuadro(p.s)), b = i < PASOS.length - 1 ? Math.round(cuadro(PASOS[i + 1].s)) : 592;
        return <En key={i} a={a} b={b + 2}>
          <Etiqueta texto={`00:${String(p.s).padStart(2, '0')}`} desde={a} hasta={b - 10} top={228} color={P.acento} />
          <Titulo a={p.a} b={p.b} desde={a + 2} hasta={b - 10} top={270} size={80} />
        </En>;
      })}
      <div style={{ position: 'absolute', inset: 0, opacity: 1 - sale, filter: `blur(${sale * 14}px)`, transform: `scale(${1 - sale * .1 + golpe * .03})`, transformOrigin: `${CX}px ${CY}px` }}>
        {/* fotos dentro del círculo, se funden entre pasos */}
        <div style={{ position: 'absolute', left: CX - R + 26, top: CY - R + 26, width: (R - 26) * 2, height: (R - 26) * 2, borderRadius: '50%', overflow: 'hidden',
          transform: `scale(${lin(f, 30, 75, .6, 1, out)})`, opacity: lin(f, 30, 60) }}>
          {PASOS.map((p, i) => {
            const a = cuadro(p.s);
            const op = i === 0 ? 1 : lin(f, a - 6, a + 8);
            return <Img key={i} src={staticFile(p.foto)} style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: p.foco,
              opacity: op, transform: `scale(${lin(f, a, a + 120, 1.18, 1.04)})`, transformOrigin: p.foco }} />;
          })}
        </div>
        <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0 }}>
          {Array.from({ length: 60 }, (_, k) => {
            const ang = (k / 60) * Math.PI * 2 - Math.PI / 2, largo = k % 5 === 0 ? 26 : 12;
            const r1 = R + 22, r2 = r1 + largo;
            return <line key={k} x1={CX + Math.cos(ang) * r1} y1={CY + Math.sin(ang) * r1} x2={CX + Math.cos(ang) * r2} y2={CY + Math.sin(ang) * r2}
              stroke={k < s ? P.acento : P.tinta} strokeOpacity={(k < s ? 1 : .25) * lin(f, 20 + k * .4, 30 + k * .4)} strokeWidth={k % 5 === 0 ? 4 : 2} />;
          })}
          <circle cx={CX} cy={CY} r={R} fill="none" stroke={P.tinta} strokeOpacity={.12} strokeWidth={14} strokeDasharray={`${2 * Math.PI * R * aro} 9999`}
            transform={`rotate(-90 ${CX} ${CY})`} />
          <circle cx={CX} cy={CY} r={R} fill="none" stroke={P.acento} strokeWidth={14} strokeLinecap="round"
            strokeDasharray={`${2 * Math.PI * R * (s / 60)} 9999`} transform={`rotate(-90 ${CX} ${CY})`} />
          {s > 0 && s < 60 && <circle cx={CX + Math.cos((s / 60) * Math.PI * 2 - Math.PI / 2) * R} cy={CY + Math.sin((s / 60) * Math.PI * 2 - Math.PI / 2) * R} r={20} fill={P.acento} />}
        </svg>
        <div style={{ position: 'absolute', left: 0, right: 0, top: CY + R + 90, textAlign: 'center', fontFamily: MONO, fontWeight: 800, fontSize: 130, color: P.tinta, letterSpacing: '-.02em',
          opacity: lin(f, 40, 60), fontVariantNumeric: 'tabular-nums', transform: `scale(${1 + golpe * .12})` }}>
          {s >= 60 ? <span style={{ color: P.acento }}>01:00</span> : <>00:{String(Math.floor(s)).padStart(2, '0')}</>}</div>
      </div>
      <Cierre desde={606} a="¿Cuánto tardás" b="vos hoy?" cta="Comentá tu tiempo" top={560} ctaTop={1100} />
    </Marco>);
};
// marca para que el compilador no se queje de back sin uso
void back;
