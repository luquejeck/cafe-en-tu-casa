// Reel de prueba con estilo "editorial premium" (referencia: demo de Astra que pasó Lucas).
// Mucho blanco, un solo acento, serif cursiva para la palabra clave, mosaico de fotos que pasa
// de pared a esfera, carrusel de palabras con desenfoque y profundidad, ritmo pausado.
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, Easing } from 'remotion';
import { SERIF, SANS, MONO, lin, out, Grano } from './kit';

export const DUR_ASTRA = 600;
const FONDO = '#F3EFE8', TINTA = '#161513', GRIS = '#8C8579', ACENTO = '#B4532A';
const io = Easing.inOut(Easing.cubic);

const FOTOS = ['pedis-cortado-real', 'taza-microondas', 'granos-oscuros', 'primer-sorbo', 'visita-mate', 'hora-11-compu', 'cafe-heladera',
  'abuela-pan-dulce', 'oler-paquete', 'taza-olvidada', 'pedis-latte-ideal', 'hora-23-insomne', 'tio-fiestas', 'manana-sin-apuro-55',
  'cara-decepcion-60', 'pedido-bar-tazas', 'hora-17-merienda', 'mitos-frasco', 'visita-experto', 'cuenta-tibio', 'pareja-domingo-60',
  'pedis-latte-real', 'familia-cafe-mesa', 'magnifica-latte-cenital', 'visita-azucar', 'jefe-55', 'prima-iced', 'cunado-opina',
  'manana-manos-taza-b', 'pedis-cortado-ideal', 'suegra-70', 'iced-latte-magnifica', 'dos-vecinos', 'tiene-todo-60', 'cuenta-ticket', 'visita-descafeinado'];

// ---------- mosaico: pared 9x9 -> esfera ----------
const COLS = 9, FILAS = 9, N = COLS * FILAS, TAM = 96, GAP = 12, R = 430;
const BUENOS = new Set([12, 30, 44, 58, 71]); // las pocas tazas que "valieron la pena"
const tiles = Array.from({ length: N }, (_, i) => {
  const c = i % COLS, r = Math.floor(i / COLS);
  const wx = (c - (COLS - 1) / 2) * (TAM + GAP), wy = (r - (FILAS - 1) / 2) * (TAM + GAP);
  const y = 1 - 2 * (i + .5) / N, ry = ((i * Math.PI * (3 - Math.sqrt(5))) % (2 * Math.PI)) - Math.PI; // ángulo acotado: se pliega sin dar vueltas
  const rx = Math.asin(y);
  const dist = Math.hypot(c - 4, r - 4);
  return { wx, wy, rx, ry, dist, foto: FOTOS[(i * 7) % FOTOS.length] };
});

const Mosaico: React.FC = () => {
  const f = useCurrentFrame();
  const t = lin(f, 210, 258, 0, 1, io);                         // pared -> esfera
  const giro = lin(f, 200, 600, 0, 260) * Math.PI / 180;        // la esfera gira sola
  const fondoSc = lin(f, 300, 330, 1, .62, io), fondoBlur = lin(f, 300, 330, 0, 7), fondoOp = lin(f, 300, 330, 1, .28);
  const colapso = lin(f, 458, 486, 0, 1, Easing.in(Easing.cubic));
  const gris = lin(f, 165, 190);
  const cy = lin(f, 90, 120, 1160, 1080, out);
  if (f < 88 || f > 492) return null;
  return (
    <div style={{ position: 'absolute', left: 540, top: cy, width: 0, height: 0, perspective: 1700, transformStyle: 'preserve-3d',
      transform: `scale(${fondoSc * (1 - colapso * .9)})`, filter: `blur(${fondoBlur}px)`, opacity: fondoOp * (1 - colapso) }}>
      <div style={{ position: 'absolute', transformStyle: 'preserve-3d', transform: `rotateX(${-12 * t}deg) rotateY(${giro * t}rad)` }}>
        {tiles.map((p, i) => {
          const entra = lin(f, 92 + p.dist * 6, 108 + p.dist * 6, 0, 1, out);
          const z = Math.cos(p.rx) * Math.cos(p.ry + giro); // profundidad aproximada en la esfera
          const prof = t * (1 - z) / 2;                       // 0 adelante, 1 atrás
          const bueno = BUENOS.has(i);
          const destaca = bueno ? lin(f, 175, 190) * (1 - t) : 0;
          const sat = bueno ? 1 : 1 - gris * .92;
          return (
            <div key={i} style={{ position: 'absolute', width: TAM, height: TAM, left: -TAM / 2, top: -TAM / 2,
              transform: `translate3d(${p.wx * (1 - t)}px, ${p.wy * (1 - t)}px, 0) rotateY(${p.ry * t}rad) rotateX(${p.rx * t}rad) translateZ(${R * t}px) scale(${entra * (1 + destaca * .22)})`,
              opacity: entra * (1 - prof * .75), filter: `blur(${prof * 5}px) saturate(${sat}) brightness(${1 + (1 - sat) * .08})`,
              borderRadius: 14, overflow: 'hidden', backfaceVisibility: t > .85 ? 'hidden' : 'visible',
              boxShadow: bueno && destaca > 0 ? `0 0 0 ${5 * destaca}px ${ACENTO}, 0 14px 30px rgba(0,0,0,.18)` : '0 8px 18px rgba(0,0,0,.10)' }}>
              <Img src={staticFile(`${p.foto}.jpg`)} style={{ width: '100%', height: '100%', objectFit: 'cover' }} />
            </div>);
        })}
      </div>
    </div>);
};

// ---------- tipografía ----------
// palabras que entran con desenfoque (como el carrusel de Astra)
const Linea: React.FC<{ texto: string; desde: number; size: number; serif?: boolean; color?: string; hasta?: number; peso?: number }> =
  ({ texto, desde, size, serif, color = TINTA, hasta = 1e9, peso = 600 }) => {
    const f = useCurrentFrame();
    return <div style={{ display: 'flex', justifyContent: 'center', flexWrap: 'wrap', gap: `0 ${size * .26}px`, lineHeight: 1.08 }}>
      {texto.split(' ').map((w, i) => {
        const a = desde + i * 4, sal = lin(f, hasta, hasta + 10);
        return <span key={i} style={{ fontFamily: serif ? SERIF : SANS, fontStyle: serif ? 'italic' : 'normal', fontWeight: serif ? 700 : peso, fontSize: size,
          color, letterSpacing: serif ? '-.01em' : '-.035em', display: 'inline-block',
          opacity: lin(f, a, a + 10) * (1 - sal), filter: `blur(${lin(f, a, a + 12, 14, 0, out) + sal * 14}px)`,
          transform: `translateY(${lin(f, a, a + 14, 26, 0, out) - sal * 20}px)` }}>{w}</span>;
      })}
    </div>;
  };

const Bloque: React.FC<{ top: number; children: React.ReactNode }> = ({ top, children }) =>
  <div style={{ position: 'absolute', left: 70, right: 70, top, textAlign: 'center' }}>{children}</div>;

const Contador: React.FC = () => {
  const f = useCurrentFrame();
  const v = Math.round(lin(f, 8, 46, 0, 730, Easing.out(Easing.quad)));
  const vel = Math.max(0, lin(f, 8, 46, 1, 0, Easing.out(Easing.quad)));
  const sal = lin(f, 80, 96);
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 640, textAlign: 'center', fontFamily: SERIF, fontStyle: 'italic', fontWeight: 700,
    fontSize: 330, lineHeight: 1, color: ACENTO, letterSpacing: '-.03em', fontVariantNumeric: 'tabular-nums',
    opacity: lin(f, 4, 10) * (1 - sal), filter: `blur(${vel * 4 + sal * 16}px)`, transform: `translateY(${-sal * 40}px) scale(${1 + vel * .04})` }}>{v}</div>;
};

// ---------- carrusel de palabras ----------
const PALABRAS = ['quemado', 'recalentado', 'instantáneo', 'el de la oficina', 'tibio', 'olvidado', 'aguado', 'perfecto'];
const Carrusel: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 318 || f > 476) return null;
  // avanza un lugar por tiempo (15 cuadros), con frenada larga al final
  let p = 0;
  for (let k = 1; k < PALABRAS.length; k++) {
    const a = 330 + (k - 1) * 15;
    const ease = k === PALABRAS.length - 1 ? Easing.out(Easing.back(1.4)) : io;
    p += lin(f, a, a + (k === PALABRAS.length - 1 ? 20 : 11), 0, 1, ease);
  }
  const ent = lin(f, 318, 334, 0, 1, out), sal = lin(f, 462, 476);
  const fin = lin(f, 436, 446);
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 0, bottom: 0, perspective: 1200, opacity: ent * (1 - sal) }}>
    {PALABRAS.map((w, k) => {
      const o = k - p, a = Math.abs(o);
      if (a > 3.2) return null;
      const ultimo = k === PALABRAS.length - 1;
      return <div key={k} style={{ position: 'absolute', left: 0, right: 0, top: 960 + o * 150 - 80, textAlign: 'center',
        fontFamily: SERIF, fontStyle: 'italic', fontWeight: 700, fontSize: 150, lineHeight: '160px', letterSpacing: '-.02em',
        color: ultimo ? (fin > 0 ? ACENTO : TINTA) : TINTA,
        opacity: Math.max(0, 1 - a * .42) * (ultimo ? 1 : 1 - fin * .9),
        filter: `blur(${a * 7}px)`, transform: `rotateX(${-o * 24}deg) scale(${1 - Math.min(a, 3) * .16})` }}>{w}</div>;
    })}
  </div>;
};

// ---------- cierre ----------
const Revela: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 470) return null;
  const t = lin(f, 470, 500, 0, 1, io);
  const w = 96 + (700 - 96) * t, h = 96 + (860 - 96) * t;
  return <div style={{ position: 'absolute', left: 540 - w / 2, top: 1080 - h / 2, width: w, height: h, borderRadius: 14 + 18 * t, overflow: 'hidden',
    boxShadow: `0 ${30 * t}px ${70 * t}px rgba(0,0,0,.18)` }}>
    <Img src={staticFile('espresso-magnifica.jpg')} style={{ position: 'absolute', left: '50%', top: '50%', width: 700, height: 860, objectFit: 'cover',
      transform: `translate(-50%,-50%) scale(${1.15 - .15 * lin(f, 470, 600)})` }} />
  </div>;
};

const Cabecera: React.FC = () => {
  const f = useCurrentFrame();
  const n = f < 90 ? 1 : f < 210 ? 2 : f < 318 ? 3 : f < 470 ? 4 : 5;
  return <>
    <div style={{ position: 'absolute', left: 70, top: 96, fontFamily: MONO, fontSize: 26, color: GRIS, letterSpacing: '.12em', opacity: lin(f, 0, 8) }}>CAFÉ EN TU CASA — 2026</div>
    <div style={{ position: 'absolute', right: 70, top: 96, fontFamily: MONO, fontSize: 26, color: GRIS, letterSpacing: '.12em', opacity: lin(f, 0, 8) }}>
      0{n} <span style={{ opacity: .5 }}>/ 05</span></div>
    <div style={{ position: 'absolute', left: 70, right: 70, top: 146, height: 2, background: TINTA, opacity: .12 }}>
      <div style={{ width: `${(f / DUR_ASTRA) * 100}%`, height: '100%', background: ACENTO }} /></div>
  </>;
};

export const Astra: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: FONDO, overflow: 'hidden' }}>
      <Cabecera />
      {/* 1 · gancho */}
      {f < 100 && <>
        <Bloque top={470}><Linea texto="Este año tomaste" desde={0} size={76} hasta={82} /></Bloque>
        <Contador />
        <Bloque top={1010}><Linea texto="cafés." desde={40} size={110} serif hasta={84} /></Bloque>
        <Bloque top={1190}><Linea texto="(si fueron dos por día)" desde={52} size={40} color={GRIS} peso={500} hasta={86} /></Bloque>
      </>}
      {/* 2 · pared */}
      {f >= 92 && f < 214 && <Bloque top={330}>
        {f < 150 ? <><Linea texto="730 tazas." desde={96} size={84} hasta={146} /><Linea texto="Una por una." desde={104} size={84} serif color={ACENTO} hasta={146} /></>
          : <><Linea texto="¿Cuántas fueron" desde={152} size={84} hasta={206} /><Linea texto="buenas de verdad?" desde={160} size={84} serif color={ACENTO} hasta={206} /></>}
      </Bloque>}
      {/* 3 · esfera */}
      {f >= 214 && f < 320 && <Bloque top={330}>
        <Linea texto="La mayoría," desde={222} size={84} hasta={308} /><Linea texto="ni te acordás." desde={230} size={84} serif color={ACENTO} hasta={308} />
      </Bloque>}
      <Mosaico />
      {/* 4 · carrusel */}
      {f >= 318 && f < 478 && <Bloque top={420}><Linea texto="Tu café de 2026 fue…" desde={320} size={56} color={GRIS} peso={500} hasta={462} /></Bloque>}
      <Carrusel />
      {f >= 446 && f < 478 && <Bloque top={1240}><Linea texto="dos o tres veces, con suerte." desde={446} size={46} color={GRIS} peso={500} hasta={464} /></Bloque>}
      {/* 5 · cierre */}
      <Revela />
      {f >= 476 && <>
        <Bloque top={250}><Linea texto="Que en 2027" desde={480} size={84} /><Linea texto="sean todos así." desde={490} size={96} serif color={ACENTO} /></Bloque>
        <Bloque top={1560}><Linea texto="Mandáselo a tu compañero de café" desde={520} size={40} peso={600} /></Bloque>
        <div style={{ position: 'absolute', left: 0, right: 0, top: 1650, textAlign: 'center', fontFamily: MONO, fontSize: 26, color: GRIS, letterSpacing: '.14em',
          opacity: lin(f, 532, 546) }}>@CAFENTUCASA</div>
      </>}
      <Grano opacidad={.05} />
    </AbsoluteFill>);
};
