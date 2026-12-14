// Reel "La cuenta del bar" (pedido de Lucas 14/12, estilo de su grabación de pantalla de referencia).
// 1080x1920, 30 fps, 20 s. Sin voz. La música y los efectos se agregan después (render.sh).
import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame, Img, staticFile, random, spring, useVideoConfig } from 'remotion';
import { C, SERIF, SANS, MANO, MONO, lin, out, inn, Papel, Grano, Vineta, Luz, FotoFondo, Recorte, Escribe, Frase, Trazo, elipse, Marcador,
  Sello, Chip, Cinta, Chispas, Arcos, Escena } from './kit';

// escenas: [desde, duración]
const S = { cuenta: [0, 96], tibio: [88, 84], caminando: [164, 88], anio: [244, 142], cocina: [378, 112], fin: [482, 118] } as const;
export const DURACION = 600;
export const CORTES = [88, 164, 244, 378, 482].map(f => f / 30); // para los "whoosh"

const pesos = (n: number) => '$' + Math.round(n).toLocaleString('es-AR');

// ---------------- 1. $4.000 ----------------
const Cuenta: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Escena dur={S.cuenta[1] + 8} entra="flash">
      <FotoFondo src="cuenta-ticket.jpg" opacidad={.3} dur={96} />
      <Arcos />
      <Frase texto="Todas las mañanas pagás" desde={0} top={330} />
      <Escribe texto="$4.000" desde={5} size={250} top={400} />
      <Trazo d={elipse(540, 530, 360, 150, -5)} desde={26} dur={16} />
      <Recorte src="recortes/cuenta-ticket.png" w={860} bottom={300} desde={2} />
      <Trazo d="M 870 720 C 930 860, 900 960, 780 1040" desde={40} dur={10} ancho={6} />
      <Trazo d="M 800 1005 L 776 1044 L 826 1050" desde={48} dur={5} ancho={6} />
      <Chip x={250} y={790} desde={14} rot={-6}>☀ 8:15 a.m.</Chip>
      <Sello texto="1 CORTADO" x={760} y={1380} desde={52} rot={-9} />
      <Chispas n={5} semilla="c1" />
    </Escena>
  );
};

// ---------------- 2. tibio ----------------
const Vapor: React.FC<{ x: number; y: number; vivo?: boolean; color?: string }> = ({ x, y, vivo = false, color = C.tinta }) => {
  const f = useCurrentFrame();
  return <svg width="1080" height="1920" style={{ position: 'absolute', inset: 0, zIndex: 3, pointerEvents: 'none' }}>
    {[0, 1, 2].map(i => {
      const t = (f + i * 11) % 34, sube = t * (vivo ? 5 : 3);
      const muere = vivo ? 1 : lin(f, 10, 60, 1, 0);
      const d = `M ${x + (i - 1) * 45} ${y - sube} c 30 -40, -30 -70, 0 -110 s -30 -70, 0 -110`;
      return <path key={i} d={d} fill="none" stroke={color} strokeWidth={vivo ? 7 : 5} strokeLinecap="round" opacity={(1 - t / 34) * .55 * muere} />;
    })}
  </svg>;
};
const Termometro: React.FC<{ x: number; y: number; desde: number }> = ({ x, y, desde }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const sp = spring({ frame: f - desde, fps, config: { damping: 12 } });
  const temp = Math.round(lin(f, desde + 6, desde + 50, 72, 38, out));
  const p = (temp - 30) / 50;
  const col = `rgb(${Math.round(194 * p + 62 * (1 - p))},${Math.round(65 * p + 110 * (1 - p))},${Math.round(45 * p + 158 * (1 - p))})`;
  return <div style={{ position: 'absolute', left: x, top: y, zIndex: 7, transform: `translate(-50%,-50%) scale(${sp}) rotate(6deg)`, display: 'flex', alignItems: 'center', gap: 16,
    background: '#F7F1E3', padding: '16px 26px', borderRadius: 26, boxShadow: '0 12px 30px rgba(40,25,10,.25)' }}>
    <div style={{ width: 26, height: 150, borderRadius: 13, background: '#E2D9C6', position: 'relative', overflow: 'hidden' }}>
      <div style={{ position: 'absolute', bottom: 0, width: '100%', height: `${p * 100}%`, background: col, borderRadius: 13 }} /></div>
    <div style={{ fontFamily: MONO, fontSize: 64, fontWeight: 500, color: col }}>{temp}°</div>
  </div>;
};
const Tibio: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Escena dur={S.tibio[1]}>
      <FotoFondo src="cuenta-tibio.jpg" opacidad={.34} dur={84} y={60} />
      <AbsoluteFill style={{ background: 'rgba(62,110,158,1)', opacity: lin(f, 10, 70, 0, .1), zIndex: 1 }} />
      <Arcos />
      <Frase texto="por un café" desde={0} top={330} />
      <Escribe texto="tibio" desde={4} size={300} top={385} tiembla={lin(f, 20, 40, 0, 3)} />
      <Trazo d="M 330 735 l 40 -22 l 40 22 l 40 -22 l 40 22 l 40 -22 l 40 22 l 40 -22 l 40 22 l 40 -22" desde={22} dur={12} color={C.azul} ancho={8} />
      <Vapor x={540} y={950} />
      <Recorte src="recortes/cuenta-tibio.png" w={500} bottom={300} desde={3} rotY={30} />
      <Termometro x={830} y={1120} desde={14} />
      <Chip x={265} y={1340} desde={40} rot={-5} fondo={C.azul}>se enfrió 🥶</Chip>
      <Chispas n={4} semilla="c2" />
    </Escena>
  );
};

// ---------------- 3. caminando ----------------
const Lineas: React.FC = () => {
  const f = useCurrentFrame();
  return <>{Array.from({ length: 14 }).map((_, i) => {
    const y = 300 + random('l' + i) * 1250, w = 120 + random('w' + i) * 340, v = 30 + random('v' + i) * 40;
    const x = ((1200 - (f * v + random('x' + i) * 1500)) % 1500 + 1500) % 1500 - 300;
    return <div key={i} style={{ position: 'absolute', left: x, top: y, width: w, height: 4, borderRadius: 2, background: C.tinta, opacity: .18, zIndex: 1 }} />;
  })}</>;
};
const Caminando: React.FC = () => {
  const f = useCurrentFrame();
  const camina = lin(f, 0, 50, -320, 0, out);
  return (
    <Escena dur={S.caminando[1]} entra="barrido" sale="zoom">
      <FotoFondo src="relato-apurado-916.jpg" opacidad={.2} dur={88} />
      <Lineas />
      <Frase texto="tomado" desde={4} top={330} />
      <Escribe texto="caminando" desde={8} size={190} top={405} eco skew={-8} paso={1.2} />
      <Recorte src="recortes/relato-apurado-916.png" w={700} bottom={280} desde={4} rotY={-20} style={{ transform: `translateX(${camina}px)` }} />
      <Chip x={290} y={760} desde={24} rot={-7} fondo={C.rojo}>⏱ 7:42 · tarde otra vez</Chip>
      <Sello texto="SIN TIEMPO" x={790} y={1330} desde={46} rot={10} color={C.tinta} size={46} />
      <Trazo d="M 220 1120 q 60 -40 120 0 t 120 0" desde={30} dur={10} color={C.tinta} ancho={5} />
    </Escena>
  );
};

// ---------------- 4. al año ----------------
const Calendario: React.FC<{ desde: number }> = ({ desde }) => {
  const f = useCurrentFrame();
  const llenos = Math.round(lin(f, desde, desde + 40, 0, 365, out));
  const cols = 21, tam = 30, gap = 7, x0 = 540 - (cols * (tam + gap)) / 2, y0 = 760;
  const op = lin(f, desde - 4, desde + 4) * lin(f, desde + 62, desde + 74, 1, 0);
  return <div style={{ position: 'absolute', inset: 0, zIndex: 2, opacity: op }}>
    {Array.from({ length: 365 }).map((_, i) => {
      const c = i % cols, r = Math.floor(i / cols), on = i < llenos, recien = on && i > llenos - 12;
      return <div key={i} style={{ position: 'absolute', left: x0 + c * (tam + gap), top: y0 + r * (tam + gap), width: tam, height: tam, borderRadius: '50%',
        border: `2.5px solid ${on ? C.verde : 'rgba(34,32,28,.22)'}`, background: on ? C.verde : 'transparent', transform: `scale(${recien ? 1.35 : 1})` }} />;
    })}
    <div style={{ position: 'absolute', left: 0, right: 0, top: y0 + 18 * (tam + gap) + 10, textAlign: 'center', fontFamily: MONO, fontSize: 34, color: C.gris }}>
      día {String(Math.max(1, llenos)).padStart(3, '0')} / 365</div>
  </div>;
};
const Lluvia: React.FC<{ desde: number }> = ({ desde }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', inset: 0, zIndex: 3 }}>{Array.from({ length: 7 }).map((_, i) => {
    const t = f - desde - i * 5; if (t < 0) return null;
    const x = 60 + random('bx' + i) * 900, r0 = (random('br' + i) - .5) * 90, vr = (random('bv' + i) - .5) * 7, s = .32 + random('bs' + i) * .3;
    return <Img key={i} src={staticFile('recortes/cuenta-billetes.png')} style={{ position: 'absolute', left: x - 380 * s, top: 640 + t * 22, width: 760 * s, opacity: lin(t, 0, 5),
      transform: `rotate(${r0 + t * vr}deg) translateX(${Math.sin(t / 7 + i) * 40}px)`, filter: 'grayscale(1) sepia(.2) contrast(1.15) drop-shadow(0 10px 12px rgba(0,0,0,.25))' }} />;
  })}</div>;
};
const Anio: React.FC = () => {
  const f = useCurrentFrame();
  const dc = 14; const p = lin(f, dc, dc + 42, 0, 1, out);
  const fin = f >= dc + 42; const { fps } = useVideoConfig();
  const pum = fin ? spring({ frame: f - dc - 42, fps, config: { damping: 8, stiffness: 260 } }) : 0;
  return (
    <Escena dur={S.anio[1]}>
      <Arcos />
      <Frase texto="Al año son" desde={0} top={330} />
      <Marcador x={175} y={440} w={730} h={115} desde={dc + 44} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 410, textAlign: 'center', fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 138,
        color: C.verde, zIndex: 10, opacity: lin(f, dc - 2, dc + 2), transform: `scale(${1 + .1 * Math.sin(pum * Math.PI)})`, filter: `blur(${fin ? 0 : 1}px)` }}>
        {pesos(Math.round(1460000 * p / 1000) * 1000)}</div>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 612, textAlign: 'center', fontFamily: MONO, fontSize: 32, color: C.gris, zIndex: 5, opacity: lin(f, dc + 50, dc + 58) }}>
        $4.000 × 365 días · valores aprox.</div>
      <Calendario desde={dc} />
      <Sello texto="× 365" x={835} y={335} desde={dc + 44} rot={12} size={60} />
      {f > dc + 70 && <Recorte src="recortes/cuenta-billetes.png" w={680} bottom={300} desde={dc + 72} rotY={45} />}
      <Lluvia desde={dc + 46} />
      <Chip x={540} y={1490} desde={dc + 90} rot={-4} fondo={C.verde}>🎁 ¿cuántos regalos son?</Chip>
    </Escena>
  );
};

// ---------------- 5. en tu cocina ----------------
const Rayos: React.FC = () => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 540 - 900, top: 1080 - 900, width: 1800, height: 1800, zIndex: 1, opacity: lin(f, 6, 24, 0, .55),
    background: `repeating-conic-gradient(from ${f * .6}deg, rgba(233,184,90,.55) 0deg 7deg, rgba(233,184,90,0) 7deg 20deg)`,
    WebkitMaskImage: 'radial-gradient(circle, #000 10%, transparent 62%)' }} />;
};
const Etiqueta: React.FC<{ x: number; y: number; desde: number; texto: string; lado: 1 | -1; hacia: [number, number] }> = ({ x, y, desde, texto, lado, hacia }) => (
  <>
    <Trazo d={`M ${x} ${y + 26} Q ${(x + hacia[0]) / 2} ${y + 90}, ${hacia[0]} ${hacia[1]}`} desde={desde} dur={9} color={C.tinta} ancho={4} />
    <div style={{ position: 'absolute', left: x, top: y, zIndex: 8, transform: `translateX(${lado < 0 ? '-100%' : '0'})`, fontFamily: MANO, fontWeight: 700, fontSize: 58,
      color: C.tinta, opacity: lin(useCurrentFrame(), desde + 4, desde + 10), whiteSpace: 'nowrap' }}>{texto}</div>
  </>
);
const Cocina: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Escena dur={S.cocina[1]}>
      <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 55%, #F6E7C8 0%, #EEDDBF 55%, #E4CFAA 100%)', opacity: lin(f, 0, 12) }} />
      <FotoFondo src="magnifica-sobremesa-noche.jpg" opacidad={.35} color dur={112} y={40} />
      <Rayos />
      <Frase texto="¿Y si el mejor café del día" desde={0} top={330} color={C.tinta} />
      <Escribe texto="estuviera" desde={10} size={170} top={400} paso={1.3} />
      <Escribe texto="en tu cocina?" desde={22} size={150} top={565} paso={1.3} />
      <Trazo d="M 230 742 C 420 720, 640 735, 860 718" desde={44} dur={10} color={C.dorado} ancho={12} />
      <Vapor x={545} y={1120} vivo color="#FFFFFF" />
      <Recorte src="recortes/espresso-magnifica.png" w={820} bottom={300} desde={6} gris={false} rotY={-30} />
      <Chip x={330} y={800} desde={50} rot={-6} fondo="#F7F1E3" color={C.tinta} size={40}>☕ de grano a taza</Chip>
      <Chip x={760} y={1440} desde={62} rot={5} fondo={C.verde} size={40}>en tu casa ♥</Chip>
      <Chispas n={9} semilla="c5" color={C.dorado} zona={[160, 760, 920, 1500]} />
    </Escena>
  );
};

// ---------------- 6. cierre ----------------
const Avion: React.FC<{ desde: number }> = ({ desde }) => {
  const f = useCurrentFrame();
  const d = 'M 130 1420 C 300 1330, 420 1500, 600 1400 S 860 1260, 960 1330';
  const p = lin(f, desde, desde + 34, 0, 1, Easing2);
  if (p <= 0) return null;
  // posición aproximada sobre la curva (bezier cúbica en dos tramos)
  const pt = (t: number) => {
    const seg = t < .5 ? [[130, 1420], [300, 1330], [420, 1500], [600, 1400]] : [[600, 1400], [780, 1300], [860, 1260], [960, 1330]];
    const u = t < .5 ? t * 2 : (t - .5) * 2, m = 1 - u;
    return [0, 1].map(k => m * m * m * seg[0][k] + 3 * m * m * u * seg[1][k] + 3 * m * u * u * seg[2][k] + u * u * u * seg[3][k]);
  };
  const [x, y] = pt(p), [x2, y2] = pt(Math.min(1, p + .01)); const ang = Math.atan2(y2 - y, x2 - x) * 180 / Math.PI;
  return <>
    <Trazo d={d} desde={desde} dur={34} color={C.tinta} ancho={4} />
    <svg width="1080" height="1920" style={{ position: 'absolute', inset: 0, zIndex: 9 }}>
      <g transform={`translate(${x} ${y}) rotate(${ang}) scale(1.6)`}><path d="M -26 -18 L 30 0 L -26 18 L -14 0 Z" fill="#F7F1E3" stroke={C.tinta} strokeWidth="3" strokeLinejoin="round" /><path d="M -14 0 L 30 0" stroke={C.tinta} strokeWidth="2.5" /></g>
    </svg>
  </>;
};
function Easing2(t: number) { return t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
const Recuerdo: React.FC<{ src: string; x: number; y: number; desde: number; rot: number; tachar?: boolean; gris?: boolean; w?: number }> = ({ src, x, y, desde, rot, tachar = true, gris = true, w = 170 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const sp = spring({ frame: f - desde, fps, config: { damping: 12 } });
  return <>
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: w * 1.15, zIndex: 6, transform: `translate(-50%,-50%) rotate(${rot}deg) scale(${sp})`,
      background: '#FBF8F1', padding: 10, boxShadow: '0 10px 20px rgba(40,25,10,.22)' }}>
      <Img src={staticFile(src)} style={{ width: '100%', height: '100%', objectFit: 'contain', filter: gris ? 'grayscale(1) contrast(1.1)' : 'none' }} />
    </div>
    {tachar && <Trazo d={`M ${x - w * .55} ${y - w * .45} L ${x + w * .55} ${y + w * .5}`} desde={desde + 8} dur={5} ancho={8} z={7} />}
  </>;
};
const Fin: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <Escena dur={S.fin[1] + 10} sale="nada">
      <Arcos cy={1000} />
      <Frase texto="Mandáselo a quien baja al bar" desde={0} top={360} size={48} color={C.tinta} peso={600} />
      <Escribe texto="todos los días." desde={14} size={148} top={440} paso={1.3} />
      <Trazo d="M 190 615 C 400 650, 700 600, 900 630" desde={38} dur={10} color={C.verde} ancho={10} />
      <Recuerdo src="recortes/cuenta-ticket.png" x={230} y={820} desde={30} rot={-8} />
      <Recuerdo src="recortes/cuenta-tibio.png" x={420} y={800} desde={34} rot={5} />
      <Recuerdo src="recortes/relato-apurado-916.png" x={610} y={825} desde={38} rot={-4} />
      <Recuerdo src="recortes/cuenta-billetes.png" x={800} y={805} desde={42} rot={7} />
      <Recuerdo src="recortes/espresso-magnifica.png" x={540} y={1120} desde={52} rot={-3} tachar={false} gris={false} w={300} />
      <Sello texto="✓ MEJOR ASÍ" x={770} y={1250} desde={66} rot={-10} color={C.verde} size={44} />
      <Avion desde={70} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 1490, textAlign: 'center', zIndex: 9, fontFamily: SANS, fontWeight: 800, fontSize: 42, color: C.tinta,
        opacity: lin(f, 80, 90) }}><span style={{ display: 'inline-block', width: 22, height: 22, borderRadius: 11, background: C.verde, marginRight: 12, verticalAlign: 2 }} />Café en tu Casa</div>
      <Chispas n={6} semilla="c6" />
    </Escena>
  );
};

// ---------------- cabecera fija (detalle editorial) ----------------
const Cabecera: React.FC = () => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 150, right: 150, top: 262, display: 'flex', justifyContent: 'space-between', zIndex: 20,
    fontFamily: MONO, fontSize: 24, color: C.gris, letterSpacing: '.08em', opacity: lin(f, 4, 14) * lin(f, 470, 482, 1, 0) }}>
    <span>LA CUENTA DEL BAR</span><span>Nº {String(Math.min(365, 1 + Math.floor(f / 1.6))).padStart(3, '0')}</span>
  </div>;
};

const Flash: React.FC = () => {
  const f = useCurrentFrame();
  const v = Math.max(...[...CORTES.map(c => c * 30), 0].map(c => Math.max(0, 1 - Math.abs(f - c) / 3))) * .35;
  return <AbsoluteFill style={{ background: '#FFF8EA', opacity: v, zIndex: 30, pointerEvents: 'none' }} />;
};

export const LaCuenta: React.FC = () => {
  const f = useCurrentFrame();
  const cam = `translate(${Math.sin(f / 23) * 5}px, ${Math.cos(f / 29) * 4}px) rotate(${Math.sin(f / 41) * .35}deg)`;
  return (
    <AbsoluteFill style={{ background: C.papel, overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: cam }}>
        <Papel />
        <Sequence from={S.cuenta[0] - 8} durationInFrames={S.cuenta[1] + 8}><Cuenta /></Sequence>
        <Sequence from={S.tibio[0]} durationInFrames={S.tibio[1]}><Tibio /></Sequence>
        <Sequence from={S.caminando[0]} durationInFrames={S.caminando[1]}><Caminando /></Sequence>
        <Sequence from={S.anio[0]} durationInFrames={S.anio[1]}><Anio /></Sequence>
        <Sequence from={S.cocina[0]} durationInFrames={S.cocina[1]}><Cocina /></Sequence>
        <Sequence from={S.fin[0]} durationInFrames={S.fin[1]}><Fin /></Sequence>
        <Cabecera />
      </AbsoluteFill>
      <Luz fuerza={.6} />
      <Vineta />
      <Grano />
      <Flash />
    </AbsoluteFill>
  );
};
