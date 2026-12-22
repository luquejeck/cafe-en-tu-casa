// Base de los reels de producto (22/12): blanco y verdes de marca, sin fondos negros, golpe cada 15 cuadros (120 bpm).
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, Easing, random, spring } from 'remotion';
import { SANS } from '../kit';
export { AbsoluteFill, Img, staticFile, useCurrentFrame, random };
export const T = { tinta: '#1D1D1F', gris: '#6E6E73', oliva: '#5B6E32', osc: '#3A481D', claro: '#EEF2E2', verde: '#CFDCAE', ficha: '#DDE7C4', cafe: '#4A2413', crema: '#C58A4C' };
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const tr = (f: number, a: number, b: number, e: (n: number) => number = n => n) => e(cl((f - a) / (b - a)));
export const mz = (a: number, b: number, k: number) => a + (b - a) * k;
export const SAL = Easing.out(Easing.cubic), ENT = Easing.in(Easing.cubic), IO = Easing.inOut(Easing.cubic), EXP = Easing.out(Easing.exp);
export const bote = (f: number, a: number, d = 11, s = 190) => spring({ frame: f - a, fps: 30, config: { damping: d, stiffness: s, mass: .7 } });
export const temblor = (f: number, a: number, amp: number, dur = 12) => { const k = f < a ? 0 : Math.max(0, 1 - (f - a) / dur) ** 2 * amp; return [Math.sin(f * 9.1) * k, Math.cos(f * 7.3) * k]; };
export const foto = (n: string) => staticFile('producto/' + n);
export const VERDE = `linear-gradient(${T.claro}, ${T.verde})`;

// palabra que entra a golpe, letra por letra
export const Golpe: React.FC<{ t: string; y: number; de?: number; a?: number; size?: number; color?: string; peso?: number; paso?: number; vibra?: number; z?: number }> =
  ({ t, y, de = -99, a = 1e9, size = 170, color = T.osc, peso = 700, paso = .9, vibra = 0, z = 20 }) => {
    const f = useCurrentFrame(); if (f < de || f >= a + 5) return null;
    const s = tr(f, a, a + 5, ENT); let n = 0;
    return <div style={{ position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', zIndex: z, fontFamily: SANS, fontWeight: peso, fontSize: size, lineHeight: 1.0, letterSpacing: '-.045em', color, opacity: 1 - s, transform: `translateY(${-s * 70}px)` }}>
      {t.split('\n').map((r, i) => <div key={i} style={{ whiteSpace: 'nowrap' }}>{r.split('').map((c, j) => {
        const k = de < 0 ? 1 : bote(f, de + (n++) * paso); const v = vibra * Math.sin(f * 5 + j * 2.1);
        return <span key={j} style={{ display: 'inline-block', whiteSpace: 'pre', opacity: cl(k * 3), transform: `translateY(${(1 - k) * 90 + v}px) scale(${mz(.5, 1, k)}) rotate(${(1 - k) * (j % 2 ? 9 : -9)}deg)` }}>{c}</span>;
      })}</div>)}
    </div>;
  };
export const Bajada: React.FC<{ t: string; y: number; de?: number; a?: number; size?: number; color?: string; peso?: number }> = ({ t, y, de = -99, a = 1e9, size = 58, color = T.oliva, peso = 500 }) => {
  const f = useCurrentFrame(); if (f < de || f >= a + 5) return null; const k = de < 0 ? 1 : tr(f, de, de + 9, EXP);
  return <div style={{ position: 'absolute', left: 40, right: 40, top: y, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: peso, fontSize: size, letterSpacing: '-.02em', lineHeight: 1.15, color, opacity: k * (1 - tr(f, a, a + 5)), transform: `translateY(${(1 - k) * 40}px)` }}>{t}</div>;
};
export const Logo: React.FC<{ y: number; de?: number; color?: string }> = ({ y, de = -99, color = T.tinta }) => {
  const f = useCurrentFrame(); if (f < de) return null;
  return <div style={{ position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', zIndex: 21, fontFamily: SANS, fontWeight: 600, fontSize: 44, letterSpacing: '-.02em', color, opacity: de < 0 ? 1 : tr(f, de, de + 8) }}>
    <span style={{ display: 'inline-block', width: 18, height: 18, borderRadius: 9, background: T.oliva, marginRight: 14, verticalAlign: 4 }} />Café en tu Casa</div>;
};

// texto sobre cartel blanco: se lee aunque pasen granos o la máquina por detrás
export const Cartel: React.FC<{ t: string; y: number; de?: number; a?: number; size?: number; vibra?: number; padd?: string }> = ({ t, y, de = -99, a = 1e9, size = 128, vibra = 0, padd = '34px 54px 40px' }) => {
  const f = useCurrentFrame(); if (f < de || f >= a + 5) return null; const k = de < 0 ? 1 : bote(f, de, 12, 230), s = tr(f, a, a + 5, ENT);
  return <div style={{ position: 'absolute', left: 0, right: 0, top: y, zIndex: 25, display: 'flex', justifyContent: 'center' }}><div style={{ background: '#fff', borderRadius: 48, padding: padd, textAlign: 'center', whiteSpace: 'pre', fontFamily: SANS, fontWeight: 700, fontSize: size, lineHeight: 1.02, letterSpacing: '-.045em', color: T.osc, boxShadow: '0 24px 60px rgba(40,52,18,.3)', transform: `scale(${mz(.4, 1, k) * (1 - s)}) rotate(${-1.5 + (1 - k) * 8 + Math.sin(f * 5) * vibra * .25}deg) translateX(${Math.sin(f * 3.3) * vibra}px)` }}>{t}</div></div>;
};

// foto cuadrada con el punto (fx, fy) puesto en (x, y)
export const Maq: React.FC<{ src?: string; w: number; fx?: number; fy?: number; x?: number; y: number; giro?: number; rx?: number; ry?: number; sx?: number; sy?: number; blur?: string; z?: number; sombra?: boolean }> =
  ({ src = 'frente.webp', w, fx = .5, fy = .947, x = 540, y, giro = 0, ry = 0, sx = 1, sy = 1, blur, z = 5, sombra }) => <>
    {sombra && <div style={{ position: 'absolute', zIndex: z - 1, left: x - w * .36, top: y - w * .045, width: w * .72, height: w * .1, borderRadius: '50%', background: 'radial-gradient(closest-side, rgba(40,52,18,.55), rgba(40,52,18,0))' }} />}
    <Img src={foto(src)} style={{ position: 'absolute', zIndex: z, width: w, height: w, left: x - fx * w, top: y - fy * w, transformOrigin: `${fx * 100}% ${fy * 100}%`, transform: `perspective(2400px) rotateY(${ry}deg) rotate(${giro}deg) scale(${sx},${sy})`, filter: blur }} />
  </>;

// sprite 3D que gira (24 cuadros)
export const Sprite: React.FC<{ q?: string; i: number; x: number; y: number; s: number; vel?: number; rot?: number; blur?: number; z?: number; o?: number }> = ({ q = 'grano', i, x, y, s, vel = 1, rot = 0, blur = 0, z = 6, o = 1 }) => {
  const f = useCurrentFrame(); if (x < -s || x > 1080 + s || y < -s || y > 1920 + s || o <= 0) return null;
  const n = ((Math.floor(f * vel + random('s' + i) * 24) % 24) + 24) % 24;
  return <Img src={foto(`${q}-${String(n).padStart(2, '0')}.webp`)} style={{ position: 'absolute', zIndex: z, opacity: o, width: s, height: s, left: x - s / 2, top: y - s / 2, transform: `rotate(${rot + random('r' + i) * 360}deg)`, filter: blur ? `blur(${blur}px)` : undefined }} />;
};
// explosión de granos: e = cuadros desde el estallido (se puede rebobinar)
export const Explosion: React.FC<{ e: number; x?: number; y?: number; n?: number; q?: string; fuerza?: number; semilla?: string; esc?: number }> = ({ e, x = 540, y = 1060, n = 64, q = 'grano', fuerza = 1, semilla = 'e', esc = 1 }) => {
  if (e <= 0) return null;
  return <>{Array.from({ length: n }, (_, i) => {
    const a = random(semilla + i) * Math.PI * 2, p = random(semilla + 'p' + i), cerca = i % 8 === 0, d = (cerca ? 980 : 330 + 720 * p) * fuerza, k = 1 - Math.exp(-e / 9);
    const s = (cerca ? mz(60, 330, k) : mz(30, 70 + 85 * p, Math.min(1, e / 8)));
    return <Sprite key={i} q={q} i={i} x={x + Math.cos(a) * d * k + Math.cos(a) * e * 1.5} y={y + Math.sin(a) * d * 1.25 * k + .16 * e * e * (cerca ? .5 : 1)} s={s * esc} vel={.5 + p} blur={cerca ? 5 : 0} z={cerca ? 15 : i % 3 ? 4 : 8} />;
  })}</>;
};
// líquido con olas que sube: k = 0 vacío, 1 pantalla llena
export const Ola: React.FC<{ k: number; c1: string; c2: string; borde: string; z?: number; alto?: number; op?: number }> = ({ k, c1, c2, borde, z = 30, alto = 70, op = 1 }) => {
  const f = useCurrentFrame(); if (k <= 0) return null; const y0 = mz(2060, -180, k), id = 'g' + c1.slice(1);
  const L = (d: number, h: number, v: number) => { let p = `M0 1920 L0 ${y0 + d}`; for (let x = 0; x <= 1080; x += 30) p += ` L${x} ${y0 + d + Math.sin(x / 170 + f * v) * h + Math.sin(x / 73 - f * v * 1.7) * h * .35}`; return p + ' L1080 1920 Z'; };
  return <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0, zIndex: z, opacity: op }}>
    <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={c1} /><stop offset="1" stopColor={c2} /></linearGradient></defs>
    <path d={L(-34, alto, .24)} fill={borde} opacity={.55} /><path d={L(0, alto * .8, .3)} fill={borde} /><path d={L(38, alto * .7, .27)} fill={`url(#${id})`} />
    {Array.from({ length: 26 }, (_, i) => { const r = 5 + 17 * random('b' + i), y = 1950 - ((f * (5 + 9 * random('v' + i)) + 1950 * random('y' + i)) % 1950); return y > y0 + 130 ? <circle key={i} cx={1080 * random('x' + i) + 14 * Math.sin(f * .15 + i)} cy={y} r={r} fill={borde} opacity={.32} /> : null; })}
  </svg>;
};
export const Vapor: React.FC<{ x: number; y: number; de?: number; z?: number; esc?: number }> = ({ x, y, de = 0, z = 9, esc = 1 }) => {
  const f = useCurrentFrame() - de; if (f < 0) return null;
  return <>{Array.from({ length: 7 }, (_, i) => { const p = ((f + i * 11) % 77) / 77; if (f < i * 5) return null; return <div key={i} style={{ position: 'absolute', zIndex: z, left: x - 90 * esc + Math.sin(p * 6 + i * 2) * 60 * esc, top: y - p * 480 * esc, width: 180 * esc, height: 220 * esc, borderRadius: '50%', opacity: Math.sin(p * Math.PI) * .34, background: 'radial-gradient(closest-side, #fff, rgba(255,255,255,0))' }} />; })}</>;
};
export const Destello: React.FC<{ en: number; color?: string }> = ({ en, color = '#fff' }) => { const f = useCurrentFrame(); return f < en || f > en + 6 ? null : <AbsoluteFill style={{ background: color, opacity: (1 - (f - en) / 6) * .75, zIndex: 40 }} />; };
