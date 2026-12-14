// Piezas reutilizables para reels "motion" de Café en tu Casa (Remotion).
// Papel, grano, luz, recortes, letras que se escriben, trazos a mano, sellos, chips y transiciones.
import React from 'react';
import { AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing, random } from 'remotion';
import { evolvePath } from '@remotion/paths';
import { delayRender, continueRender } from 'remotion';
// fuentes locales (instagram/fotos/fuentes): el navegador de render no sale a internet
const FUENTES: [string, string, string][] = [
  ['Playfair Display', 'italic', '700'], ['Playfair Display', 'italic', '800'], ['Playfair Display', 'italic', '900'],
  ['Inter', 'normal', '400'], ['Inter', 'normal', '500'], ['Inter', 'normal', '600'], ['Inter', 'normal', '700'], ['Inter', 'normal', '800'],
  ['Caveat', 'normal', '600'], ['Caveat', 'normal', '700'], ['DM Mono', 'normal', '400'], ['DM Mono', 'normal', '500']];
if (typeof document !== 'undefined') {
  const h = delayRender('fuentes');
  Promise.all(FUENTES.map(([fam, st, w]) => {
    const ff = new FontFace(fam, `url(${staticFile(`fuentes/${fam.replace(/ /g, '')}-${st}-${w}.woff2`)})`, { style: st, weight: w });
    return ff.load().then(x => { (document.fonts as any).add(x); });
  })).then(() => continueRender(h));
}
export const SERIF = "'Playfair Display', Georgia, serif";
export const SANS = "'Inter', Helvetica, Arial, sans-serif";
export const MANO = "'Caveat', cursive";
export const MONO = "'DM Mono', monospace";

export const C = { papel: '#EEE6D4', tinta: '#22201C', gris: '#7A7467', verde: '#3C6A2A', verdeCl: '#B9D77E', rojo: '#C2412D', azul: '#3E6E9E', dorado: '#E9B85A' };

export const clamp = { extrapolateLeft: 'clamp', extrapolateRight: 'clamp' } as const;
export const lin = (f: number, a: number, b: number, from = 0, to = 1, ease?: (t: number) => number) =>
  interpolate(f, [a, b], [from, to], { ...clamp, easing: ease });
export const out = Easing.out(Easing.cubic);
export const inn = Easing.in(Easing.cubic);

// ---------- fondo ----------
export const Papel: React.FC<{ tono?: string }> = () => (
  <AbsoluteFill><Img src={staticFile('textura/papel.jpg')} style={{ width: '100%', height: '100%' }} /></AbsoluteFill>
);

export const Grano: React.FC<{ opacidad?: number }> = ({ opacidad = .1 }) => {
  const f = useCurrentFrame();
  return <Img src={staticFile(`textura/grano${f % 6}.png`)} style={{ position: 'absolute', inset: 0, width: 1080, height: 1920, mixBlendMode: 'overlay', opacity: opacidad, pointerEvents: 'none' }} />;
};

export const Vineta: React.FC = () => (
  <AbsoluteFill style={{ background: 'radial-gradient(ellipse 85% 70% at 50% 46%, rgba(0,0,0,0) 55%, rgba(60,40,18,.32) 100%)', pointerEvents: 'none' }} />
);

export const Luz: React.FC<{ fuerza?: number; color?: string }> = ({ fuerza = .5, color = '255,170,90' }) => {
  const f = useCurrentFrame();
  const x = 50 + Math.sin(f / 40) * 35, y = 20 + Math.cos(f / 55) * 15;
  return <AbsoluteFill style={{ background: `radial-gradient(circle at ${x}% ${y}%, rgba(${color},${.35 * fuerza}) 0%, rgba(${color},0) 45%)`, mixBlendMode: 'screen', pointerEvents: 'none' }} />;
};

// foto completa superpuesta, en B/N y fundida con el papel (doble exposición)
export const FotoFondo: React.FC<{ src: string; opacidad?: number; color?: boolean; dur?: number; x?: number; y?: number }> = ({ src, opacidad = .28, color = false, dur = 100, x = 50, y = 45 }) => {
  const f = useCurrentFrame();
  const s = 1.08 + .1 * (f / dur);
  return (
    <AbsoluteFill style={{ opacity: opacidad * lin(f, 0, 10), mixBlendMode: color ? 'normal' : 'multiply',
      WebkitMaskImage: 'radial-gradient(ellipse 70% 55% at 50% 48%, #000 30%, transparent 75%)' }}>
      <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: `${x}% ${y}%`, transform: `scale(${s})`,
        filter: color ? 'saturate(.9) blur(2px)' : 'grayscale(1) contrast(1.25) sepia(.2)' }} />
    </AbsoluteFill>
  );
};

// ---------- recortes ----------
export const Recorte: React.FC<{ src: string; w: number; x?: number; bottom?: number; desde?: number; gris?: boolean; sombra?: boolean;
  rotY?: number; flotar?: number; style?: React.CSSProperties; z?: number }> =
  ({ src, w, x = 540, bottom = 330, desde = 0, gris = true, sombra = true, rotY = -38, flotar = 1, style, z = 2 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const sp = spring({ frame: f - desde, fps, config: { damping: 13, mass: .8 } });
  const t = f - desde;
  return (
    <div style={{ position: 'absolute', left: x - w / 2, bottom, width: w, zIndex: z, perspective: 1400, opacity: lin(t, 0, 5), ...style }}>
      <div style={{ transformOrigin: '50% 100%', filter: `blur(${(1 - Math.min(sp, 1)) * 10}px)`,
        transform: `rotateY(${(1 - sp) * rotY}deg) rotateX(${(1 - sp) * 12}deg) translateY(${(1 - sp) * 80 + Math.sin(t / 13) * 7 * flotar}px) scale(${.82 + .18 * sp + .03 * Math.min(t / 100, 1)}) rotate(${Math.sin(t / 21) * .9 * flotar}deg)` }}>
        <Img src={staticFile(src)} style={{ width: '100%', display: 'block',
          filter: (gris ? 'grayscale(1) sepia(.22) contrast(1.2) brightness(1.03) ' : 'saturate(1.02) ') + (sombra ? 'drop-shadow(0 28px 30px rgba(50,35,15,.35)) drop-shadow(0 4px 6px rgba(50,35,15,.3))' : '') }} />
      </div>
    </div>
  );
};

// ---------- texto ----------
// palabra grande: se escribe letra por letra (sube, se enfoca y se achica)
export const Escribe: React.FC<{ texto: string; desde: number; size: number; top: number; color?: string; fuente?: string; peso?: number;
  paso?: number; tiembla?: number; eco?: boolean; italic?: boolean; left?: number; align?: 'center' | 'left'; skew?: number }> =
  ({ texto, desde, size, top, color = C.verde, fuente = SERIF, peso = 800, paso = 1.6, tiembla = 0, eco = false, italic = true, left, align = 'center', skew = 0 }) => {
  const f = useCurrentFrame();
  const letras = [...texto];
  const capa = (dx: number, op: number, k: number) => (
    <div key={k} style={{ position: 'absolute', left: left ?? 0, right: left != null ? undefined : 0, top, textAlign: align, whiteSpace: 'nowrap',
      fontFamily: fuente, fontStyle: italic ? 'italic' : 'normal', fontWeight: peso, fontSize: size, lineHeight: 1, color, opacity: op,
      transform: `translateX(${dx}px) skewX(${skew}deg)`, letterSpacing: '-0.01em', zIndex: 5 }}>
      {letras.map((l, i) => {
        const t = f - desde - i * paso;
        const x = lin(t, 0, 6, 0, 1, out);
        const w = tiembla ? Math.sin((f + i * 7) * .9) * tiembla : 0;
        return <span key={i} style={{ display: 'inline-block', opacity: x, filter: `blur(${(1 - x) * 10}px)`,
          transform: `translateY(${(1 - x) * 40 + w}px) scale(${1.3 - .3 * x}) rotate(${w * .8}deg)` }}>{l === ' ' ? ' ' : l}</span>;
      })}
    </div>
  );
  return <>{eco && [capa(-70, .12, 1), capa(-36, .22, 2)]}{capa(0, 1, 0)}</>;
};

// frase chica que entra palabra por palabra
export const Frase: React.FC<{ texto: string; desde: number; top: number; size?: number; color?: string; peso?: number; fuente?: string; paso?: number }> =
  ({ texto, desde, top, size = 50, color = C.gris, peso = 500, fuente = SANS, paso = 2.4 }) => {
  const f = useCurrentFrame();
  return (
    <div style={{ position: 'absolute', left: 150, right: 150, top, textAlign: 'center', fontFamily: fuente, fontWeight: peso, fontSize: size, color, lineHeight: 1.15, zIndex: 5 }}>
      {texto.split(' ').map((w, i) => { const x = lin(f - desde - i * paso, 0, 6, 0, 1, out);
        return <span key={i} style={{ display: 'inline-block', marginRight: '.28em', opacity: x, filter: `blur(${(1 - x) * 6}px)`, transform: `translateY(${(1 - x) * 18}px)` }}>{w}</span>; })}
    </div>
  );
};

// ---------- trazos a mano ----------
export const Trazo: React.FC<{ d: string; desde: number; dur?: number; color?: string; ancho?: number; z?: number; flecha?: boolean }> =
  ({ d, desde, dur = 14, color = C.rojo, ancho = 7, z = 6, flecha }) => {
  const f = useCurrentFrame();
  const p = lin(f, desde, desde + dur, 0, 1, out);
  if (p <= 0) return null;
  const ev = evolvePath(p, d);
  return (
    <svg width="1080" height="1920" style={{ position: 'absolute', inset: 0, zIndex: z, pointerEvents: 'none', overflow: 'visible' }}>
      <path d={d} fill="none" stroke={color} strokeWidth={ancho} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={ev.strokeDasharray} strokeDashoffset={ev.strokeDashoffset} />
    </svg>
  );
};
// elipse "a mano" (no cierra perfecto)
export const elipse = (cx: number, cy: number, rx: number, ry: number, rot = -4) => {
  const pts: string[] = []; const n = 48;
  for (let i = 0; i <= n * 1.12; i++) { const a = (i / n) * Math.PI * 2 - .4; const k = 1 + .05 * Math.sin(i * .7);
    const x = Math.cos(a) * rx * k, y = Math.sin(a) * ry * k; const r = rot * Math.PI / 180;
    pts.push(`${(cx + x * Math.cos(r) - y * Math.sin(r)).toFixed(1)},${(cy + x * Math.sin(r) + y * Math.cos(r)).toFixed(1)}`); }
  return 'M' + pts.join(' L');
};

// marcador: rectángulo que se pinta detrás de un texto
export const Marcador: React.FC<{ x: number; y: number; w: number; h: number; desde: number; color?: string; rot?: number }> =
  ({ x, y, w, h, desde, color = C.verdeCl, rot = -1.5 }) => {
  const f = useCurrentFrame(); const p = lin(f, desde, desde + 9, 0, 1, out);
  return <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, background: color, opacity: .85, mixBlendMode: 'multiply', zIndex: 4,
    transformOrigin: '0 50%', transform: `rotate(${rot}deg) scaleX(${p})`, borderRadius: '6px 18px 8px 14px' }} />;
};

// sello que cae de golpe
export const Sello: React.FC<{ texto: string; x: number; y: number; desde: number; rot?: number; color?: string; size?: number }> =
  ({ texto, x, y, desde, rot = -12, color = C.rojo, size = 54 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (f < desde) return null;
  const sp = spring({ frame: f - desde, fps, config: { damping: 9, stiffness: 220 } });
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 7, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${3 - 2 * sp})`, opacity: Math.min(1, (f - desde) / 2),
    fontFamily: SANS, fontWeight: 800, fontSize: size, color, border: `6px solid ${color}`, borderRadius: 14, padding: '6px 22px', letterSpacing: '.04em',
    mixBlendMode: 'multiply', whiteSpace: 'nowrap', maskImage: 'radial-gradient(circle at 30% 40%, #000 60%, rgba(0,0,0,.75) 100%)' }}>{texto}</div>;
};

// chip/etiqueta que aparece con rebote
export const Chip: React.FC<{ x: number; y: number; desde: number; children: React.ReactNode; rot?: number; fondo?: string; color?: string; size?: number }> =
  ({ x, y, desde, children, rot = 3, fondo = C.tinta, color = '#F4EEDF', size = 34 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  if (f < desde) return null;
  const sp = spring({ frame: f - desde, fps, config: { damping: 11 } });
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 7, transform: `translate(-50%,-50%) rotate(${rot + Math.sin(f / 18) * 1.2}deg) scale(${sp})`,
    background: fondo, color, fontFamily: SANS, fontWeight: 700, fontSize: size, padding: '10px 22px', borderRadius: 40, whiteSpace: 'nowrap',
    boxShadow: '0 10px 24px rgba(40,25,10,.25)' }}>{children}</div>;
};

// cinta adhesiva
export const Cinta: React.FC<{ x: number; y: number; rot: number; desde: number; w?: number }> = ({ x, y, rot, desde, w = 170 }) => {
  const f = useCurrentFrame(); const p = lin(f, desde, desde + 5, 0, 1, out);
  return <div style={{ position: 'absolute', left: x, top: y, width: w, height: 50, zIndex: 8, background: 'rgba(236,226,196,.82)', opacity: p,
    transform: `translate(-50%,-50%) rotate(${rot}deg) scaleX(${.6 + .4 * p})`, boxShadow: '0 2px 6px rgba(0,0,0,.12)', borderLeft: '3px dotted rgba(0,0,0,.08)', borderRight: '3px dotted rgba(0,0,0,.08)' }} />;
};

// destellos ✦ que titilan
export const Chispas: React.FC<{ n?: number; semilla?: string; color?: string; zona?: [number, number, number, number] }> = ({ n = 6, semilla = 'a', color = C.tinta, zona = [150, 300, 930, 1500] }) => {
  const f = useCurrentFrame();
  return <>{Array.from({ length: n }).map((_, i) => {
    const x = zona[0] + random(semilla + i) * (zona[2] - zona[0]), y = zona[1] + random(semilla + 'y' + i) * (zona[3] - zona[1]);
    const ph = ((f + i * 13) % 40) / 40, s = Math.sin(ph * Math.PI);
    return <div key={i} style={{ position: 'absolute', left: x, top: y, fontSize: 30 + random(semilla + 's' + i) * 26, color, opacity: .7 * s, zIndex: 6,
      transform: `translate(-50%,-50%) scale(${.4 + .8 * s}) rotate(${ph * 120}deg)` }}>✦</div>;
  })}</>;
};

// arcos punteados que giran (como en la referencia)
export const Arcos: React.FC<{ cy?: number }> = ({ cy = 1050 }) => {
  const f = useCurrentFrame();
  return <svg width="1080" height="1920" style={{ position: 'absolute', inset: 0, zIndex: 1, pointerEvents: 'none' }}>
    <g transform={`rotate(${f * .3} 540 ${cy})`} fill="none" stroke={C.tinta} strokeLinecap="round" strokeDasharray="2 13">
      <circle cx="540" cy={cy} r="470" strokeOpacity=".25" strokeWidth="2.4" /><circle cx="540" cy={cy} r="565" strokeOpacity=".13" strokeWidth="2" /></g>
  </svg>;
};

// ---------- transición: la escena entra desde más grande con blur y sale metiéndose la cámara ----------
export const Escena: React.FC<{ dur: number; children: React.ReactNode; entra?: 'zoom' | 'barrido' | 'flash'; sale?: 'zoom' | 'barrido' | 'nada' }> =
  ({ dur, children, entra = 'zoom', sale = 'zoom' }) => {
  const f = useCurrentFrame();
  const xin = lin(f, 0, 9, 0, 1, out), xout = lin(f, dur - 9, dur, 0, 1, inn);
  let tr = '', blur = 0, op = 1;
  if (entra === 'barrido') { tr += `translateX(${(1 - xin) * 1100}px) skewX(${(1 - xin) * -12}deg) `; blur += (1 - xin) * 14; }
  else { tr += `scale(${1.25 - .25 * xin}) `; blur += (1 - xin) * 12; op *= Math.min(1, xin * 1.5); }
  if (sale === 'barrido') { tr += `translateX(${-xout * 1100}px) skewX(${xout * 12}deg) `; blur += xout * 14; }
  else if (sale === 'zoom') { tr += `scale(${1 + xout * 1.8}) `; blur += xout * 18; op *= 1 - xout; }
  return <AbsoluteFill style={{ transform: tr, filter: `blur(${blur}px)`, opacity: op, transformOrigin: '50% 55%' }}>{children}</AbsoluteFill>;
};
