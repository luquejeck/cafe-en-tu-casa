// Base de los reels de producto: blanco y verdes de marca, sin fondos negros. Estilo sobrio (pedido de Lucas, 22/12):
// nada rebota, tiembla ni entra torcido; todo aparece con desenfoque suave y frena despacio.
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, Easing, random } from 'remotion';
import { SANS } from '../kit';
export { AbsoluteFill, Img, staticFile, useCurrentFrame, random };
export const T = { tinta: '#1D1D1F', gris: '#6E6E73', oliva: '#5B6E32', osc: '#3A481D', claro: '#EEF2E2', verde: '#CFDCAE', ficha: '#DDE7C4', cafe: '#4A2413', crema: '#C58A4C' };
export const cl = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const tr = (f: number, a: number, b: number, e: (n: number) => number = n => n) => e(cl((f - a) / (b - a)));
export const mz = (a: number, b: number, k: number) => a + (b - a) * k;
export const SAL = Easing.out(Easing.cubic), ENT = Easing.in(Easing.cubic), IO = Easing.inOut(Easing.cubic), EXP = Easing.out(Easing.exp);
export const LENTO = Easing.bezier(.22, .8, .2, 1), CAM = Easing.bezier(.65, 0, .2, 1);
export const suave = (f: number, a: number, d = 20) => tr(f, a, a + d, LENTO);
export const foto = (n: string) => staticFile('producto/' + n);
export const VERDE = `linear-gradient(${T.claro}, ${T.verde})`;

// texto que aparece palabra por palabra, con desenfoque; velo = degradé detrás para que se lea sobre los granos
export const Texto: React.FC<{ t: string; y: number; de?: number; a?: number; size?: number; color?: string; peso?: number; z?: number; velo?: string }> =
  ({ t, y, de = -99, a = 1e9, size = 150, color = T.osc, peso = 600, z = 20, velo }) => {
    const f = useCurrentFrame(); if (f < de || f >= a + 9) return null; const s = tr(f, a, a + 9, IO); let n = 0;
    return <>{velo && <div style={{ position: 'absolute', zIndex: z - 1, left: 0, right: 0, top: 0, height: y + size * 1.05 * t.split('\n').length + 130, opacity: (de < 0 ? 1 : tr(f, de, de + 12)) * (1 - s), background: `linear-gradient(${velo} 80%, ${velo}00)` }} />}
    <div style={{ position: 'absolute', left: 30, right: 30, top: y, textAlign: 'center', zIndex: z, fontFamily: SANS, fontWeight: peso, fontSize: size, lineHeight: 1.04, letterSpacing: '-.045em', color, opacity: 1 - s, filter: s ? `blur(${s * 12}px)` : undefined }}>
      {t.split('\n').map((r, i) => <div key={i} style={{ whiteSpace: 'nowrap' }}>{r.split(' ').map((c, j) => { const k = de < 0 ? 1 : suave(f, de + (n++) * 3, 18);
        return <span key={j} style={{ display: 'inline-block', marginRight: j < r.split(' ').length - 1 ? '.24em' : 0, opacity: k, transform: `translateY(${(1 - k) * 34}px)`, filter: k < 1 ? `blur(${(1 - k) * 16}px)` : undefined }}>{c}</span>; })}</div>)}
    </div></>;
  };
export const Bajada: React.FC<{ t: string; y: number; de?: number; a?: number; size?: number; color?: string; peso?: number }> = ({ t, y, de = -99, a = 1e9, size = 58, color = T.oliva, peso = 500 }) => {
  const f = useCurrentFrame(); if (f < de || f >= a + 5) return null; const k = de < 0 ? 1 : suave(f, de, 18);
  return <div style={{ position: 'absolute', left: 40, right: 40, top: y, textAlign: 'center', zIndex: 20, fontFamily: SANS, fontWeight: peso, fontSize: size, letterSpacing: '-.02em', lineHeight: 1.15, color, opacity: k * (1 - tr(f, a, a + 5)), transform: `translateY(${(1 - k) * 24}px)`, filter: k < 1 ? `blur(${(1 - k) * 10}px)` : undefined }}>{t}</div>;
};
export const Logo: React.FC<{ y: number; de?: number; color?: string }> = ({ y, de = -99, color = T.tinta }) => {
  const f = useCurrentFrame(); if (f < de) return null;
  return <div style={{ position: 'absolute', left: 0, right: 0, top: y, textAlign: 'center', zIndex: 21, fontFamily: SANS, fontWeight: 600, fontSize: 44, letterSpacing: '-.02em', color, opacity: de < 0 ? 1 : tr(f, de, de + 8) }}>
    <span style={{ display: 'inline-block', width: 18, height: 18, borderRadius: 9, background: T.oliva, marginRight: 14, verticalAlign: 4 }} />Café en tu Casa</div>;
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
    const a = random(semilla + i) * Math.PI * 2, p = random(semilla + 'p' + i), cerca = i % 8 === 0, d = (cerca ? 980 : 330 + 720 * p) * fuerza, k = 1 - Math.exp(-e / 13);
    const s = (cerca ? mz(60, 330, k) : mz(30, 70 + 85 * p, Math.min(1, e / 8)));
    return <Sprite key={i} q={q} i={i} x={x + Math.cos(a) * d * k + Math.cos(a) * e * 1.1} y={y + Math.sin(a) * d * 1.25 * k + .035 * e * e * (cerca ? .5 : 1)} s={s * esc} vel={.18 + p * .3} blur={cerca ? 5 : 0} z={cerca ? 15 : i % 3 ? 4 : 8} />;
  })}</>;
};
// agua que sube con la superficie casi quieta
export const Agua: React.FC<{ k: number; c1: string; c2: string; z?: number }> = ({ k, c1, c2, z = 6 }) => {
  const f = useCurrentFrame(); if (k <= 0) return null; const y0 = mz(1960, 0, k);
  const L = (h: number, fase: number) => { let p = `M0 1920 L0 ${y0 + Math.sin(fase) * h}`; for (let x = 0; x <= 1080; x += 20) p += ` L${x} ${y0 + Math.sin(x / 230 + f * .07 + fase) * h}`; return p + ' L1080 1920 Z'; };
  return <svg width={1080} height={1920} style={{ position: 'absolute', inset: 0, zIndex: z }}><defs><linearGradient id="agua" gradientUnits="userSpaceOnUse" x1="0" y1={y0} x2="0" y2="1920"><stop offset="0" stopColor={c1} /><stop offset="1" stopColor={c2} /></linearGradient></defs>
    <path d={L(16, 2.2)} fill={c1} opacity={.4} /><path d={L(13, 0)} fill="url(#agua)" /></svg>;
};
export const Vapor: React.FC<{ x: number; y: number; de?: number; z?: number; esc?: number }> = ({ x, y, de = 0, z = 9, esc = 1 }) => {
  const f = useCurrentFrame() - de; if (f < 0) return null;
  return <>{Array.from({ length: 7 }, (_, i) => { const p = ((f + i * 11) % 77) / 77; if (f < i * 5) return null; return <div key={i} style={{ position: 'absolute', zIndex: z, left: x - 90 * esc + Math.sin(p * 6 + i * 2) * 60 * esc, top: y - p * 480 * esc, width: 180 * esc, height: 220 * esc, borderRadius: '50%', opacity: Math.sin(p * Math.PI) * .34, background: 'radial-gradient(closest-side, #fff, rgba(255,255,255,0))' }} />; })}</>;
};
