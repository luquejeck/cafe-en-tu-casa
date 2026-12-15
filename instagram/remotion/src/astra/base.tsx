// Base de los reels de nicho con la identidad de Café en tu Casa (manual de marca):
// Inter en todo, negro #101012, oliva #5B6E32 / #A3C26A, crema y travertino.
// Firma propia: el punto oliva del logo. Abre el video, cierra los títulos (punto final oliva),
// hace de transición (crece y tapa la pantalla) y firma el cierre con el logo.
// Palabra clave con barra de resaltador oliva (estilo "Marker" de la marca).
import React from 'react';
import { AbsoluteFill, Img, staticFile, useCurrentFrame, Easing } from 'remotion';
import { SANS, lin, out, inn, Grano } from '../kit';
// la marca usa solo Inter: los alias viejos apuntan a Inter para no romper nada
export const SERIF = SANS, MONO = SANS, MANO = SANS;
export { SANS, lin, out, inn };
export const io = Easing.inOut(Easing.cubic);
export const back = (s = 1.4) => Easing.out(Easing.back(s));
// reemplazo de la cursiva: Inter pesada
export const DESTACADO: React.CSSProperties = { fontFamily: SANS, fontWeight: 800, letterSpacing: '-.04em' };
export const ETIQ: React.CSSProperties = { fontFamily: SANS, fontWeight: 600, textTransform: 'uppercase' };

export const MARCA = { negro: '#101012', oliva: '#5B6E32', olivaCl: '#A3C26A', claro: '#F5F5F7', crema: '#F3EEE6', travertino: '#E8DFD2' };

export type Paleta = { fondo: string; tinta: string; gris: string; acento: string; marca?: string; sobreMarca?: string; punto?: string; oscuro?: boolean };
const claroBase = { tinta: MARCA.negro, gris: '#7C776E', acento: MARCA.oliva, marca: MARCA.olivaCl, sobreMarca: MARCA.negro, punto: MARCA.oliva };
const PCREMA: Paleta = { fondo: MARCA.crema, ...claroBase };
const PTRAV: Paleta = { fondo: MARCA.travertino, ...claroBase, gris: '#7A6F60' };
const PCLARO: Paleta = { fondo: MARCA.claro, ...claroBase, gris: '#6E6E73' };
const PNEGRO: Paleta = { fondo: MARCA.negro, tinta: MARCA.claro, gris: '#8E8E93', acento: MARCA.olivaCl, marca: MARCA.oliva, sobreMarca: MARCA.claro, punto: MARCA.oliva, oscuro: true };
const POLIVA: Paleta = { fondo: MARCA.oliva, tinta: MARCA.crema, gris: '#C9D3B3', acento: '#D9E8B8', marca: MARCA.olivaCl, sobreMarca: MARCA.negro, punto: MARCA.negro, oscuro: true };
// las claves viejas quedan, pero todas caen en colores de la marca
export const PAL: Record<string, Paleta> = {
  crema: PCREMA, papel: PCREMA, arena: PTRAV, ciruela: PTRAV, tinta: PCLARO, menta: PCLARO, blanco: PCLARO,
  noche: PNEGRO, cacao: PNEGRO, oliva: POLIVA, negro: PNEGRO, travertino: PTRAV, claro: PCLARO,
};
const Ctx = React.createContext<Paleta>(PCREMA);
export const usePal = () => React.useContext(Ctx);

// punto final en oliva: si la palabra termina en "." el punto va en color de marca
const conPunto = (w: string, color: string) => w.endsWith('.') && !w.endsWith('..')
  ? <>{w.slice(0, -1)}<span style={{ color }}>.</span></> : <>{w}</>;

// palabras que entran rápido (para que se lean enteras) y salen con desenfoque.
// destacado (antes "serif"): Inter 800 con barra de resaltador que se pinta palabra por palabra
export const Linea: React.FC<{ texto: string; desde: number; size: number; serif?: boolean; color?: string; hasta?: number; peso?: number;
  paso?: number; align?: 'center' | 'flex-start' | 'flex-end'; mono?: boolean; espacio?: number | string; marcador?: boolean }> =
  ({ texto, desde, size, serif, color, hasta = 1e9, peso = 700, paso = 2, align = 'center', mono, espacio, marcador }) => {
    const f = useCurrentFrame(); const p = usePal();
    const sal = lin(f, hasta, hasta + 9);
    const marca = serif && marcador !== false && !color;
    const words = texto.split(' ');
    return <div style={{ display: 'flex', justifyContent: align, flexWrap: 'wrap', gap: marca ? `${size * .08}px 0` : `0 ${size * .26}px`, lineHeight: marca ? 1.16 : 1.1 }}>
      {words.map((w, i) => {
        const a = desde + i * paso;
        const pinta = lin(f, a + 4, a + 12, 0, 100, out);
        return <span key={i} style={{ fontFamily: SANS, fontWeight: serif ? 800 : mono ? 600 : peso, textTransform: mono ? 'uppercase' : undefined,
          fontSize: mono ? size * .92 : size, color: color ?? (marca ? p.sobreMarca : serif ? p.acento : p.tinta),
          letterSpacing: espacio ?? (mono ? '.12em' : '-.035em'), display: 'inline-block',
          padding: marca ? `0 ${size * .13}px` : undefined,
          backgroundImage: marca ? `linear-gradient(${p.marca},${p.marca})` : undefined, backgroundRepeat: 'no-repeat',
          backgroundPosition: '0 62%', backgroundSize: marca ? `${pinta}% 58%` : undefined,
          opacity: lin(f, a, a + 7) * (1 - sal), filter: `blur(${lin(f, a, a + 8, 10, 0, out) + sal * 14}px)`,
          transform: `translateY(${lin(f, a, a + 10, 30, 0, back(2.2)) - sal * 20}px) scale(${lin(f, a, a + 9, 1.35, 1, out)})` }}>{marca ? w : conPunto(w, p.punto ?? p.acento)}</span>;
      })}
    </div>;
  };

export const Bloque: React.FC<{ top: number; left?: number; right?: number; children: React.ReactNode; align?: 'center' | 'left' | 'right'; z?: number }> =
  ({ top, left = 70, right = 70, children, align = 'center', z = 10 }) =>
    <div style={{ position: 'absolute', left, right, top, textAlign: align, zIndex: z }}>{children}</div>;

// título de dos renglones: Inter + renglón destacado con resaltador
export const Titulo: React.FC<{ a: string; b: string; desde: number; hasta?: number; top: number; size?: number; align?: 'center' | 'flex-start'; inclina?: number }> =
  ({ a, b, desde, hasta, top, size = 84, align = 'center', inclina = -2.5 }) =>
    <Bloque top={top} align={align === 'center' ? 'center' : 'left'}>
      <Linea texto={a} desde={desde} size={size} hasta={hasta} align={align} />
      <div style={{ height: size * .14 }} />
      <div style={{ transform: `rotate(${inclina}deg)`, transformOrigin: '50% 50%' }}>
        <Linea texto={b} desde={desde + 6} size={size * 1.08} serif hasta={hasta} align={align} /></div>
    </Bloque>;

export const Etiqueta: React.FC<{ texto: string; desde: number; hasta?: number; top: number; color?: string; align?: 'center' | 'flex-start' }> =
  ({ texto, desde, hasta, top, color, align = 'center' }) => {
    const p = usePal();
    return <Bloque top={top}><Linea texto={texto} desde={desde} size={28} mono color={color ?? p.gris} hasta={hasta} paso={1} align={align} /></Bloque>;
  };

// el logo: punto oliva + "Café en tu Casa" en Inter seminegrita (manual, sección 5)
export const Logo: React.FC<{ size?: number; color?: string; punto?: string }> = ({ size = 40, color, punto }) => {
  const p = usePal();
  return <div style={{ display: 'inline-flex', alignItems: 'center', gap: size * .32, fontFamily: SANS, fontWeight: 600, fontSize: size, letterSpacing: '-.02em',
    color: color ?? p.tinta, whiteSpace: 'nowrap' }}>
    <i style={{ width: size * .42, height: size * .42, borderRadius: '50%', background: punto ?? (p.oscuro ? MARCA.olivaCl : MARCA.oliva), display: 'block' }} />Café en tu Casa</div>;
};

// firma fija arriba (reemplaza la cabecera tipo plantilla)
const Firma: React.FC = () => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 128, textAlign: 'center', zIndex: 40, opacity: .9 }}><Logo size={30} /></div>;
};

// transición de marca: el punto crece desde el centro, tapa la pantalla y se achica
const Puntos: React.FC<{ en: number[] }> = ({ en }) => {
  const f = useCurrentFrame(); const p = usePal();
  const c = en.find(c => f >= c - 11 && f <= c + 11);
  if (c === undefined) return null;
  const k = f < c ? lin(f, c - 11, c, 0, 1, inn) : lin(f, c, c + 11, 1, 0, out);
  const d = 2300 * k;
  return <div style={{ position: 'absolute', left: 540 - d / 2, top: 960 - d / 2, width: d, height: d, borderRadius: '50%', background: p.punto, zIndex: 60 }} />;
};

// foto en tarjeta con esquinas redondeadas y zoom lento
export const Foto: React.FC<{ src: string; x: number; y: number; w: number; h: number; desde?: number; hasta?: number; radio?: number;
  zoom?: [number, number]; foco?: string; sombra?: boolean; entra?: 'clip' | 'sube' | 'blur' | 'nada'; z?: number; filtro?: string; style?: React.CSSProperties }> =
  ({ src, x, y, w, h, desde = 0, hasta = 1e9, radio = 28, zoom = [1.12, 1], foco = '50% 50%', sombra = true, entra = 'clip', z = 5, filtro = '', style }) => {
    const f = useCurrentFrame(); const p = usePal();
    const t = lin(f, desde, desde + 20, 0, 1, io), s = lin(f, hasta, hasta + 12, 0, 1, inn);
    if (f < desde - 1 || f > hasta + 14) return null;
    const clip = entra === 'clip' ? `inset(${(1 - t) * 50}% ${(1 - t) * 50}% ${(1 - t) * 50}% ${(1 - t) * 50}% round ${radio}px)` : `inset(0 round ${radio}px)`;
    const dy = entra === 'sube' ? (1 - t) * 120 : 0;
    const bl = entra === 'blur' ? (1 - t) * 20 : 0;
    const off = 22 * t;
    return <>
    {sombra && <div style={{ position: 'absolute', left: x + off, top: y + dy + off, width: w, height: h, zIndex: z - 1, borderRadius: radio,
      background: p.oscuro ? MARCA.oliva : MARCA.olivaCl, opacity: t * (1 - s) }} />}
    <div style={{ position: 'absolute', left: x, top: y + dy, width: w, height: h, zIndex: z, clipPath: clip,
      opacity: (entra === 'clip' ? 1 : t) * (1 - s), filter: `blur(${bl + s * 16}px) ${filtro}`,
      borderRadius: radio, overflow: 'hidden', ...style }}>
      <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: foco,
        transform: `scale(${lin(f, desde, hasta === 1e9 ? desde + 200 : hasta, zoom[0], zoom[1])})`, transformOrigin: foco }} />
    </div></>;
  };

// cierre: título, botón lleno con la llamada a la acción y el logo de la marca firmando
export const Cierre: React.FC<{ desde: number; a: string; b: string; cta: string; top?: number; ctaTop?: number }> = ({ desde, a, b, cta, top = 300, ctaTop = 1380 }) => {
  const f = useCurrentFrame(); const p = usePal();
  if (f < desde) return null;
  const ct = Math.min(ctaTop, 1400);
  return <>
    <Titulo a={a} b={b} desde={desde + 4} top={top} />
    <Bloque top={ct}>
      <div style={{ display: 'inline-flex', alignItems: 'center', gap: 18, padding: '22px 40px', borderRadius: 60, background: p.tinta, fontFamily: SANS, fontWeight: 700, fontSize: Math.min(38, 800 / (cta.length * .54)), whiteSpace: 'nowrap',
        color: p.fondo, letterSpacing: '-.02em', opacity: lin(f, desde + 18, desde + 28), transform: `translateY(${lin(f, desde + 18, desde + 32, 24, 0, out)}px)` }}>
        <i style={{ width: 16, height: 16, borderRadius: '50%', background: p.oscuro ? MARCA.oliva : MARCA.olivaCl, display: 'block', flex: 'none' }} />{cta}</div>
    </Bloque>
    <div style={{ position: 'absolute', left: 0, right: 0, top: ct + 132, textAlign: 'center', zIndex: 10, opacity: lin(f, desde + 30, desde + 40),
      transform: `translateY(${lin(f, desde + 30, desde + 44, 16, 0, out)}px)` }}>
      <Logo size={44} />
      <div style={{ fontFamily: SANS, fontWeight: 500, fontSize: 28, color: p.gris, marginTop: 10, letterSpacing: '.01em' }}>@cafentucasa</div>
    </div>
  </>;
};

export const Marco: React.FC<{ pal: Paleta; etiqueta?: string; cortes: number[]; dur: number; children: React.ReactNode; grano?: number; puntos?: number[]; bajar?: number; firma?: boolean;
  gigantes?: [number, string][]; gigEncima?: boolean }> =
  ({ pal, cortes, children, grano = .06, puntos, bajar = 0, firma = true, gigantes, gigEncima }) => {
    const f = useCurrentFrame();
    const en = puntos ?? [cortes[1], cortes[cortes.length - 1]].filter(c => c > 20);
    // golpe de cámara en cada corte: zoom que rebota + sacudón corto
    const g = cortes.filter(c => c > 0).reduce((acc, c) => acc + (f >= c && f < c + 14 ? Math.exp(-(f - c) / 3.2) : 0), 0);
    const tr = `translateY(${bajar}px) translate(${Math.sin(f * 2.9) * g * 12}px, ${Math.cos(f * 3.7) * g * 9}px) scale(${1 + g * .055}) rotate(${Math.sin(f * 1.7) * g * .8}deg)`;
    const barridos = cortes.filter(c => c > 0 && !en.includes(c));
    return <Ctx.Provider value={pal}>
      <AbsoluteFill style={{ background: pal.fondo, overflow: 'hidden' }}>
        <AbsoluteFill style={{ transform: tr }}>
          {gigantes && !gigEncima && <Gigantes lista={gigantes} />}
          {children}
          {gigantes && gigEncima && <Gigantes lista={gigantes} encima />}
        </AbsoluteFill>
        {firma && <Firma />}
        <Barridos en={barridos} />
        <Puntos en={en} />
        <Grano opacidad={grano} />
      </AbsoluteFill>
    </Ctx.Provider>;
  };

// palabras gigantes que corren detrás (o encima, fundidas) de fotos y textos: dos renglones en sentido contrario
const Gigantes: React.FC<{ lista: [number, string][]; encima?: boolean }> = ({ lista, encima }) => {
  const f = useCurrentFrame(); const p = usePal();
  const k = lista.reduce((acc, [a], i) => (f >= a ? i : acc), -1);
  if (k < 0) return null;
  const [a, w] = lista[k];
  const t = f - a, ent = lin(f, a, a + 10, 0, 1, out);
  const fila = (txt: string) => Array(4).fill(txt).join('  •  ');
  const base: React.CSSProperties = { position: 'absolute', left: 0, whiteSpace: 'nowrap', fontFamily: SANS, fontWeight: 800, fontSize: 330, letterSpacing: '-.05em', lineHeight: 1,
    zIndex: encima ? 30 : 0, pointerEvents: 'none', mixBlendMode: encima ? 'overlay' : undefined };
  const contorno = p.oscuro ? MARCA.olivaCl : MARCA.oliva;
  return <>
    <div style={{ ...base, top: 560, color: 'transparent', WebkitTextStroke: `4px ${contorno}`, opacity: (encima ? .9 : .5) * ent,
      transform: `translateX(${-200 - t * 4.5 + (1 - ent) * 500}px) rotate(-7deg)` }}>{fila(w)}</div>
    <div style={{ ...base, top: 1130, color: encima ? '#fff' : (p.oscuro ? MARCA.oliva : MARCA.olivaCl), opacity: (encima ? .55 : .35) * ent,
      transform: `translateX(${-2600 + t * 4.5 - (1 - ent) * 500}px) rotate(-7deg)` }}>{fila(w)}</div>
  </>;
};

// barrido de marca en los cortes: una franja oliva cruza en diagonal
const Barridos: React.FC<{ en: number[] }> = ({ en }) => {
  const f = useCurrentFrame(); const p = usePal();
  const c = en.find(c => f >= c - 6 && f <= c + 6);
  if (c === undefined) return null;
  const k = lin(f, c - 6, c + 6, 0, 1, io);
  return <div style={{ position: 'absolute', left: -1200 + k * 2400, top: -400, width: 520, height: 2800, zIndex: 55, transform: 'rotate(18deg)',
    background: p.oscuro ? MARCA.olivaCl : MARCA.oliva, boxShadow: `140px 0 0 ${p.oscuro ? MARCA.oliva : MARCA.olivaCl}` }} />;
};

// ventana de tiempo
export const En: React.FC<{ a: number; b: number; children: React.ReactNode }> = ({ a, b, children }) => {
  const f = useCurrentFrame(); return f >= a && f < b ? <>{children}</> : null;
};
