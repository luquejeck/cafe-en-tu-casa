// 03 · Anatomía de un espresso — zoom de cámara y llamadas que se dibujan.
import React from 'react';
import { Img, staticFile, useCurrentFrame } from 'remotion';
import { Marco, PAL, Titulo, Cierre, Etiqueta, En, lin, io, out, back, SERIF, SANS, DESTACADO } from './base';

export const DUR_A03 = 600;
const P = PAL.noche;
// foto 1792x2400 a pantalla completa (cover): escala .8, ancho 1433.6, corrida según objectPosition
const FX = .49, ESC = .8 * 1792, OFF = (1080 - ESC) * FX;
const pix = (nx: number, ny: number) => [nx * ESC + OFF, ny * 1920];
const VASO = pix(.49, .745), Z = 2.0, SUBE = -300;
const pant = (nx: number, ny: number) => { const [x, y] = pix(nx, ny); return [VASO[0] + Z * (x - VASO[0]), VASO[1] + Z * (y - VASO[1]) + SUBE]; };

const C0 = 100, DC = 78;
const LLAMADAS = [
  { n: 'Crema', d: 'color avellana, pareja', p: [.49, .705], lado: 1, y: 640 },
  { n: '7–9 g', d: 'de café recién molido', p: [.483, .545], lado: -1, y: 520 },
  { n: '25–30 s', d: 'de extracción', p: [.483, .62], lado: 1, y: 860 },
  { n: '9 bar', d: 'de presión', p: [.43, .585], lado: -1, y: 1180 },
  { n: '≈ 30 ml', d: 'en la taza', p: [.49, .775], lado: 1, y: 1300 },
];
const FIN = C0 + LLAMADAS.length * DC;

const Llamada: React.FC<{ i: number }> = ({ i }) => {
  const f = useCurrentFrame();
  const l = LLAMADAS[i], s = C0 + i * DC;
  const [px, py] = pant(l.p[0], l.p[1]);
  const lx = l.lado > 0 ? 720 : 340, ly = l.y;
  const t = lin(f, s + 4, s + 18, 0, 1, io);
  const viejo = f > s + DC ? .35 : 1;
  const sale = lin(f, FIN - 10, FIN + 6);
  const ex = px + (lx - px) * t, ey = py + (ly - py) * t;
  return <div style={{ position: 'absolute', inset: 0, opacity: viejo * (1 - sale), zIndex: 12 }}>
    <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0 }}>
      <circle cx={px} cy={py} r={10 * lin(f, s, s + 8, 0, 1, back(2))} fill={P.acento} />
      <circle cx={px} cy={py} r={10 + ((f - s) % 30) * 1.4} fill="none" stroke={P.acento} strokeWidth={2} opacity={f < s + DC ? 1 - ((f - s) % 30) / 30 : 0} />
      <line x1={px} y1={py} x2={ex} y2={ey} stroke={P.tinta} strokeWidth={2.5} />
    </svg>
    <div style={{ position: 'absolute', top: ly - 70, ...(l.lado > 0 ? { left: lx + 18 } : { right: 1080 - lx + 18 }), textAlign: l.lado > 0 ? 'left' : 'right',
      opacity: lin(f, s + 12, s + 20), filter: `blur(${lin(f, s + 12, s + 22, 12, 0, out)}px)`, transform: `translateX(${lin(f, s + 12, s + 22, 30 * l.lado, 0, out)}px)` }}>
      <div style={{ ...DESTACADO, fontSize: 86, color: P.acento, lineHeight: 1, textShadow: '0 4px 24px rgba(0,0,0,.6)' }}>{l.n}</div>
      <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 34, color: P.tinta, marginTop: 8, textShadow: '0 2px 14px rgba(0,0,0,.7)' }}>{l.d}</div>
    </div>
  </div>;
};

export const A03Anatomia: React.FC = () => {
  const f = useCurrentFrame();
  const z = lin(f, 70, 104, 0, 1, io), zf = lin(f, FIN, FIN + 30, 0, 1, io);
  const zoom = 1 + (Z - 1) * z * (1 - zf * .35);
  // tarjeta -> pantalla completa
  const card = 1 - z;
  const w = 1080 - card * 240, h = 1920 - card * 760, x = (1080 - w) / 2, y = 560 * card + 0;
  const deriva = Math.sin(f / 50) * 8 * z;
  return (
    <Marco pal={P} etiqueta="ANATOMÍA · ESPRESSO" cortes={[0, C0, C0 + DC, C0 + 2 * DC, C0 + 3 * DC, C0 + 4 * DC, FIN]} dur={DUR_A03} grano={.08} puntos={[FIN + 12]} gigEncima gigantes={[[0, 'ESPRESSO'], [C0, 'CREMA'], [C0 + DC, '7–9 G'], [C0 + 2 * DC, '25 SEGUNDOS'], [C0 + 3 * DC, '9 BAR'], [C0 + 4 * DC, '30 ML'], [FIN + 12, 'GUARDALO']]}>
      <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: 30 * card, overflow: 'hidden', zIndex: 2,
        filter: `brightness(${1 - z * .25 - zf * .45})` }}>
        <div style={{ position: 'absolute', left: -x, top: -y, width: 1080, height: 1920,
          transform: `translate(${deriva}px, ${SUBE * z * (1 - zf * .35)}px) scale(${zoom})`, transformOrigin: `${VASO[0]}px ${VASO[1]}px` }}>
          <Img src={staticFile('espresso-magnifica.jpg')} style={{ width: 1080, height: 1920, objectFit: 'cover', objectPosition: `${FX * 100}% 50%` }} />
        </div>
        <div style={{ position: 'absolute', inset: 0, background: `linear-gradient(180deg, ${P.fondo}DD 0%, transparent 22%, transparent 70%, ${P.fondo}CC 100%)`, opacity: z }} />
      </div>
      <En a={0} b={92}><Titulo a="Esto es un espresso" b="bien hecho." desde={-14} hasta={72} top={280} size={86} /></En>
      <En a={60} b={FIN}><Etiqueta texto="¿CÓMO SE RECONOCE?" desde={74} hasta={FIN - 10} top={230} color={P.tinta} /></En>
      {LLAMADAS.map((_, i) => <Llamada key={i} i={i} />)}
      <Cierre desde={FIN + 14} a="Ahora ya sabés" b="cómo es uno bueno." cta="Guardalo para tu próximo café" top={330} ctaTop={1380} />
    </Marco>);
};
