// Base común de la serie "Astra" (estilo editorial premium): mucho blanco, un acento por video,
// Playfair cursiva para la palabra clave, cabecera tipo revista, textos que entran con desenfoque.
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, Easing } from 'remotion';
import { SERIF, SANS, MONO, MANO, lin, out, inn, Grano } from '../kit';
export { SERIF, SANS, MONO, MANO, lin, out, inn };
export const io = Easing.inOut(Easing.cubic);
export const back = (s = 1.4) => Easing.out(Easing.back(s));

export type Paleta = { fondo: string; tinta: string; gris: string; acento: string; linea?: string };
export const PAL: Record<string, Paleta> = {
  crema: { fondo: '#F3EFE8', tinta: '#161513', gris: '#8C8579', acento: '#B4532A' },
  oliva: { fondo: '#EEEDE4', tinta: '#1C1E17', gris: '#83857A', acento: '#5B6B2F' },
  noche: { fondo: '#121110', tinta: '#F3EEE4', gris: '#8A8378', acento: '#D9A55B' },
  tinta: { fondo: '#F1F0EC', tinta: '#101828', gris: '#7D8391', acento: '#2747A8' },
  papel: { fondo: '#FAF8F3', tinta: '#111111', gris: '#8F8B84', acento: '#C0322B' },
  arena: { fondo: '#EFE6D8', tinta: '#2A1E14', gris: '#94826E', acento: '#8A4B22' },
  menta: { fondo: '#EAF0EB', tinta: '#14201A', gris: '#7E8B83', acento: '#1F7A5A' },
  blanco: { fondo: '#FFFFFF', tinta: '#0E0E0E', gris: '#9A9A9A', acento: '#E2552C' },
  cacao: { fondo: '#1B1512', tinta: '#F1E7DA', gris: '#9A8B7C', acento: '#E7B07A' },
  ciruela: { fondo: '#F4EFEF', tinta: '#1E1418', gris: '#8E8287', acento: '#7A2E4A' },
};
const Ctx = React.createContext<Paleta>(PAL.crema);
export const usePal = () => React.useContext(Ctx);

// palabras que entran (y salen) con desenfoque
export const Linea: React.FC<{ texto: string; desde: number; size: number; serif?: boolean; color?: string; hasta?: number; peso?: number;
  paso?: number; align?: 'center' | 'flex-start' | 'flex-end'; mono?: boolean; espacio?: number }> =
  ({ texto, desde, size, serif, color, hasta = 1e9, peso = 600, paso = 4, align = 'center', mono, espacio }) => {
    const f = useCurrentFrame(); const p = usePal();
    const sal = lin(f, hasta, hasta + 10);
    return <div style={{ display: 'flex', justifyContent: align, flexWrap: 'wrap', gap: `0 ${size * .26}px`, lineHeight: 1.1 }}>
      {texto.split(' ').map((w, i) => {
        const a = desde + i * paso;
        return <span key={i} style={{ fontFamily: mono ? MONO : serif ? SERIF : SANS, fontStyle: serif ? 'italic' : 'normal', fontWeight: serif ? 700 : mono ? 400 : peso,
          fontSize: size, color: color ?? (serif ? p.acento : p.tinta), letterSpacing: espacio ?? (mono ? '.1em' : serif ? '-.01em' : '-.035em'), display: 'inline-block',
          opacity: lin(f, a, a + 10) * (1 - sal), filter: `blur(${lin(f, a, a + 12, 14, 0, out) + sal * 14}px)`,
          transform: `translateY(${lin(f, a, a + 14, 26, 0, out) - sal * 20}px)` }}>{w}</span>;
      })}
    </div>;
  };

export const Bloque: React.FC<{ top: number; left?: number; right?: number; children: React.ReactNode; align?: 'center' | 'left' | 'right'; z?: number }> =
  ({ top, left = 70, right = 70, children, align = 'center', z = 10 }) =>
    <div style={{ position: 'absolute', left, right, top, textAlign: align, zIndex: z }}>{children}</div>;

// título de dos renglones: sans + serif cursiva en acento
export const Titulo: React.FC<{ a: string; b: string; desde: number; hasta?: number; top: number; size?: number; align?: 'center' | 'flex-start' }> =
  ({ a, b, desde, hasta, top, size = 84, align = 'center' }) =>
    <Bloque top={top} align={align === 'center' ? 'center' : 'left'}>
      <Linea texto={a} desde={desde} size={size} hasta={hasta} align={align} />
      <Linea texto={b} desde={desde + 8} size={size * 1.06} serif hasta={hasta} align={align} />
    </Bloque>;

export const Etiqueta: React.FC<{ texto: string; desde: number; hasta?: number; top: number; color?: string; align?: 'center' | 'flex-start' }> =
  ({ texto, desde, hasta, top, color, align = 'center' }) => {
    const p = usePal();
    return <Bloque top={top}><Linea texto={texto} desde={desde} size={26} mono color={color ?? p.gris} hasta={hasta} paso={2} align={align} /></Bloque>;
  };

// cabecera de revista: marca, sección y barra de avance
export const Cabecera: React.FC<{ etiqueta: string; cortes: number[]; dur: number }> = ({ etiqueta, cortes, dur }) => {
  const f = useCurrentFrame(); const p = usePal();
  const n = cortes.filter(c => f >= c).length;
  const tot = String(cortes.length).padStart(2, '0');
  return <>
    <div style={{ position: 'absolute', left: 70, top: 96, fontFamily: MONO, fontSize: 25, color: p.gris, letterSpacing: '.12em', opacity: lin(f, 0, 8), zIndex: 30 }}>{etiqueta}</div>
    <div style={{ position: 'absolute', right: 70, top: 96, fontFamily: MONO, fontSize: 25, color: p.gris, letterSpacing: '.12em', opacity: lin(f, 0, 8), zIndex: 30 }}>
      {String(Math.max(1, n)).padStart(2, '0')} <span style={{ opacity: .5 }}>/ {tot}</span></div>
    <div style={{ position: 'absolute', left: 70, right: 70, top: 144, height: 2, background: p.tinta + '1F', zIndex: 30 }}>
      <div style={{ width: `${(f / dur) * 100}%`, height: '100%', background: p.acento }} /></div>
  </>;
};

// foto en tarjeta con esquinas redondeadas y zoom lento
export const Foto: React.FC<{ src: string; x: number; y: number; w: number; h: number; desde?: number; hasta?: number; radio?: number;
  zoom?: [number, number]; foco?: string; sombra?: boolean; entra?: 'clip' | 'sube' | 'blur' | 'nada'; z?: number; filtro?: string; style?: React.CSSProperties }> =
  ({ src, x, y, w, h, desde = 0, hasta = 1e9, radio = 28, zoom = [1.12, 1], foco = '50% 50%', sombra = true, entra = 'clip', z = 5, filtro = '', style }) => {
    const f = useCurrentFrame();
    const t = lin(f, desde, desde + 22, 0, 1, io), s = lin(f, hasta, hasta + 14, 0, 1, inn);
    if (f < desde - 1 || f > hasta + 16) return null;
    const clip = entra === 'clip' ? `inset(${(1 - t) * 50}% ${(1 - t) * 50}% ${(1 - t) * 50}% ${(1 - t) * 50}% round ${radio}px)` : `inset(0 round ${radio}px)`;
    const dy = entra === 'sube' ? (1 - t) * 120 : 0;
    const bl = entra === 'blur' ? (1 - t) * 20 : 0;
    return <div style={{ position: 'absolute', left: x, top: y + dy, width: w, height: h, zIndex: z, clipPath: clip,
      opacity: (entra === 'clip' ? 1 : t) * (1 - s), filter: `blur(${bl + s * 16}px) ${filtro}`,
      boxShadow: sombra ? '0 30px 70px rgba(0,0,0,.16)' : undefined, borderRadius: radio, overflow: 'hidden', ...style }}>
      <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: foco,
        transform: `scale(${lin(f, desde, hasta === 1e9 ? desde + 200 : hasta, zoom[0], zoom[1])})`, transformOrigin: foco }} />
    </div>;
  };

// cierre con llamada a la acción (cambia por video para comparar)
export const Cierre: React.FC<{ desde: number; a: string; b: string; cta: string; top?: number; ctaTop?: number }> = ({ desde, a, b, cta, top = 300, ctaTop = 1560 }) => {
  const f = useCurrentFrame(); const p = usePal();
  if (f < desde) return null;
  return <>
    <Titulo a={a} b={b} desde={desde + 4} top={top} />
    <Bloque top={ctaTop}>
      <div style={{ display: 'inline-block', padding: '18px 38px', borderRadius: 60, border: `2px solid ${p.tinta}`, fontFamily: SANS, fontWeight: 600, fontSize: 38,
        color: p.tinta, letterSpacing: '-.02em', opacity: lin(f, desde + 30, desde + 42), transform: `translateY(${lin(f, desde + 30, desde + 46, 24, 0, out)}px)` }}>{cta}</div>
    </Bloque>
    <div style={{ position: 'absolute', left: 0, right: 0, top: ctaTop + 110, textAlign: 'center', fontFamily: MONO, fontSize: 25, color: p.gris, letterSpacing: '.14em',
      opacity: lin(f, desde + 44, desde + 56) }}>@CAFENTUCASA</div>
  </>;
};

export const Marco: React.FC<{ pal: Paleta; etiqueta: string; cortes: number[]; dur: number; children: React.ReactNode; grano?: number }> =
  ({ pal, etiqueta, cortes, dur, children, grano = .05 }) =>
    <Ctx.Provider value={pal}>
      <AbsoluteFill style={{ background: pal.fondo, overflow: 'hidden' }}>
        <Cabecera etiqueta={etiqueta} cortes={cortes} dur={dur} />
        {children}
        <Grano opacidad={grano} />
      </AbsoluteFill>
    </Ctx.Provider>;

// ventana de tiempo
export const En: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => {
  const f = useCurrentFrame(); return f >= a && f < b ? <>{children}</> : null;
};
