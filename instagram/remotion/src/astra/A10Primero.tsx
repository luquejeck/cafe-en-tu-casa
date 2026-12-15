// 10 · POV: tu primer café de grano en casa — formato película: franjas negras, capítulos y subtítulos.
import React from 'react';
import { Img, staticFile, useCurrentFrame } from 'remotion';
import { Marco, Paleta, Cierre, En, lin, io, out, SERIF, MONO, DESTACADO } from './base';

export const DUR_A10 = 720;
const P: Paleta = { fondo: '#101012', tinta: '#F5F5F7', gris: '#8E8E93', acento: '#A3C26A', marca: '#5B6E32', sobreMarca: '#F5F5F7', punto: '#5B6E32', oscuro: true };
const C0 = 75, DC = 125, FINAL = C0 + 4 * DC, FIN = FINAL + 70;
const CAPS = [
  { n: 'I', t: 'El paquete', foto: 'oler-paquete.jpg', foco: '50% 30%', s1: 'Lo abrís. Lo olés dos veces.', s2: 'Nadie te avisó de este olor.' },
  { n: 'II', t: 'El ruido', foto: 'granos-oscuros.jpg', foco: '50% 55%', s1: 'Muele en el momento.', s2: 'La cocina entera huele a bar.' },
  { n: 'III', t: 'La extracción', foto: 'espresso-magnifica.jpg', foco: '47% 72%', s1: 'Cae lento. Con crema.', s2: 'No podés dejar de mirar.' },
  { n: 'IV', t: 'El primer sorbo', foto: 'primer-sorbo.jpg', foco: '50% 35%', s1: 'Silencio.', s2: 'Listo. Ya entendiste todo.' },
];
const BANDA = 230;

const Plano: React.FC<{ src: string; foco: string; a: number; b: number; zoom?: [number, number]; dx?: number }> = ({ src, foco, a, b, zoom = [1.04, 1.18], dx = 30 }) => {
  const f = useCurrentFrame();
  if (f < a || f >= b) return null;
  return <div style={{ position: 'absolute', inset: 0, opacity: lin(f, a, a + 12) * (1 - lin(f, b - 8, b)) }}>
    <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: foco, transformOrigin: foco,
      transform: `scale(${lin(f, a, b, zoom[0], zoom[1])}) translateX(${lin(f, a, b, -dx, dx)}px)`, filter: 'contrast(1.05) saturate(.92)' }} />
    <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(180deg, transparent 50%, rgba(16,16,18,.55) 72%, rgba(16,16,18,.75) 100%)' }} />
  </div>;
};

const Sub: React.FC<{ t: string; a: number; b: number }> = ({ t, a, b }) => {
  const f = useCurrentFrame();
  if (f < a || f >= b) return null;
  return <div style={{ position: 'absolute', left: 80, right: 80, top: 1920 - BANDA - 210, textAlign: 'center', zIndex: 22, ...DESTACADO,
    fontSize: 64, lineHeight: 1.15, color: '#fff', textShadow: '0 4px 30px rgba(0,0,0,.75)', opacity: lin(f, a, a + 8) * (1 - lin(f, b - 8, b)),
    filter: `blur(${lin(f, a, a + 10, 10, 0, out) + lin(f, b - 8, b, 0, 10)}px)` }}>{t}</div>;
};

export const A10Primero: React.FC = () => {
  const f = useCurrentFrame();
  const banda = lin(f, 0, 14, 0, BANDA, io) * (1 - lin(f, FIN - 10, FIN, 0, 1, io));
  return (
    <Marco pal={P} etiqueta="POV · TU PRIMER CAFÉ" cortes={[0, ...CAPS.map((_, i) => C0 + i * DC), FINAL]} dur={DUR_A10} grano={.12} puntos={[C0, FIN]} gigEncima gigantes={[[0, 'POV'], ...CAPS.map((c, i) => [C0 + i * DC, c.t.toUpperCase()] as [number, string]), [FINAL, 'SIN VUELTA ATRÁS'], [FIN, 'EL MÍO FUE']]}>
      {/* gancho */}
      <Plano src="oler-paquete.jpg" foco="50% 25%" a={-12} b={C0} zoom={[1.25, 1.1]} />
      <En a={0} b={C0}>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 1180, textAlign: 'center', zIndex: 22, fontFamily: MONO, fontWeight: 700, fontSize: 34, letterSpacing: '.3em', color: P.acento,
          opacity: lin(f, 2, 8) * (1 - lin(f, C0 - 8, C0)) }}>POV</div>
        <div style={{ position: 'absolute', left: 80, right: 80, top: 1240, textAlign: 'center', zIndex: 22, ...DESTACADO, fontSize: 96,
          lineHeight: 1.08, color: '#fff', textShadow: '0 6px 40px rgba(0,0,0,.7)', opacity: lin(f, -4, 6) * (1 - lin(f, C0 - 8, C0)),
          filter: `blur(${lin(f, -4, 8, 16, 0, out)}px)` }}>es tu primer café de grano en casa.</div>
      </En>
      {CAPS.map((c, i) => {
        const s = C0 + i * DC;
        return <React.Fragment key={i}>
          {/* tarjeta de capítulo sobre negro */}
          <En a={s} b={s + 24}>
            <div style={{ position: 'absolute', inset: 0, background: P.fondo, zIndex: 15 }} />
            <div style={{ position: 'absolute', left: 0, right: 0, top: 860, textAlign: 'center', zIndex: 22, fontFamily: MONO, fontWeight: 600, fontSize: 30, letterSpacing: '.3em', color: P.gris,
              opacity: lin(f, s, s + 6) * (1 - lin(f, s + 18, s + 24)) }}>CAPÍTULO {c.n}</div>
            <div style={{ position: 'absolute', left: 0, right: 0, top: 910, textAlign: 'center', zIndex: 22, ...DESTACADO, fontSize: 92,
              color: P.acento, opacity: lin(f, s + 2, s + 8) * (1 - lin(f, s + 18, s + 24)), letterSpacing: `${lin(f, s, s + 24, .02, .08)}em` }}>{c.t}</div>
          </En>
          <Plano src={c.foto} foco={c.foco} a={s + 22} b={s + DC} dx={i % 2 ? -30 : 30} />
          <Sub t={c.s1} a={s + 34} b={s + 78} />
          <Sub t={c.s2} a={s + 80} b={s + DC - 2} />
        </React.Fragment>;
      })}
      <Plano src="manana-sin-apuro-55.jpg" foco="55% 45%" a={FINAL} b={FIN} zoom={[1.02, 1.12]} />
      <Sub t="Y ya no hay vuelta atrás." a={FINAL + 8} b={FIN} />
      {/* franjas de cine */}
      <div style={{ position: 'absolute', left: 0, right: 0, top: 0, height: banda, background: '#000', zIndex: 20 }} />
      <div style={{ position: 'absolute', left: 0, right: 0, bottom: 0, height: banda, background: '#000', zIndex: 20 }} />
      <Cierre desde={FIN} a="Contanos cómo fue" b="tu primer café." cta="Comentá «el mío fue…»" top={640} ctaTop={1060} />
    </Marco>);
};
