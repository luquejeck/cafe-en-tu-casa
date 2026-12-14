// Reel "Regalos que terminan en el cajón" · 22 s · 120 BPM. Navidad: envíos ("mandáselo a quien no sabe qué regalar").
// 0-60 portada · 60-300 cuatro regalos caen al cajón (uno por compás) · 300-360 subida · 360 drop: la caja se abre · 540 cierre.
import React from 'react';
import { AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, spring, Img, staticFile } from 'remotion';
import { C, SERIF, SANS, lin, out, inn, Papel, Grano, Vineta, Luz, Escribe, Trazo, Sello, Chip, Chispas, Arcos, Escena, FotoFondo } from './kit';
import { Sticker, Emoji, Golpe, AMano, Rotulo, Logo, Progreso, pulso, Confeti, Nieve, TIEMPO } from './kit2';

export const DUR_CAJON = 660;
const REGALOS = [
  { e: '🧦', nombre: 'Las medias con renos', nota: 'usadas: 1 vez' },
  { e: '🕯️', nombre: 'La vela "canela y vainilla"', nota: 'nunca se prendió' },
  { e: '☕', nombre: 'La taza "Mejor tío del mundo"', nota: 'al fondo de la alacena' },
  { e: '🧴', nombre: 'El kit de baño de la farmacia', nota: 'todavía con el celofán' },
];

// cajón de madera: abierto (se ve el interior oscuro) y con rebote cuando cae algo
const CajonMueble: React.FC<{ golpes: number[]; y?: number; salida?: number }> = ({ golpes, y = 1180, salida = 1e9 }) => {
  const f = useCurrentFrame();
  const g = golpes.reduce((a, t) => a + (f >= t && f < t + 10 ? Math.exp(-(f - t) / 2.5) * Math.sin((f - t) * 1.6) : 0), 0);
  const sal = lin(f, salida, salida + 12, 0, 1, inn);
  return <div style={{ position: 'absolute', left: 140, top: y, width: 800, zIndex: 6, transform: `translateY(${g * 14 + sal * 700}px) rotate(${g * .6}deg)` }}>
    <div style={{ height: 90, margin: '0 26px', background: 'linear-gradient(#24160C, #4A2E19)', borderRadius: '10px 10px 0 0', boxShadow: 'inset 0 18px 30px rgba(0,0,0,.6)' }} />
    <div style={{ height: 250, borderRadius: 16, background: 'linear-gradient(180deg, #B07D49 0%, #93633A 60%, #7C522E 100%)', position: 'relative',
      boxShadow: '0 30px 40px rgba(40,25,10,.35), inset 0 3px 0 rgba(255,255,255,.25)', overflow: 'hidden' }}>
      {Array.from({ length: 9 }).map((_, i) => <div key={i} style={{ position: 'absolute', left: 0, right: 0, top: 18 + i * 27, height: 2, background: 'rgba(60,35,15,.18)',
        transform: `skewY(${(i % 3 - 1) * .6}deg)` }} />)}
      <div style={{ position: 'absolute', left: 300, top: 104, width: 200, height: 40, borderRadius: 20, background: 'linear-gradient(#E9E3D6,#A9A193)', boxShadow: '0 6px 10px rgba(0,0,0,.35)' }} />
    </div>
  </div>;
};

const Contador: React.FC<{ marcas: number[] }> = ({ marcas }) => {
  const f = useCurrentFrame(); const n = marcas.filter(t => f >= t).length;
  const ult = Math.max(...marcas.filter(t => f >= t), -100);
  return <div style={{ position: 'absolute', left: 540, top: 1120, zIndex: 8, transform: `translateX(-50%) scale(${1 + .25 * Math.exp(-(f - ult) / 3)})`, opacity: lin(f, 60, 66),
    fontFamily: SANS, fontWeight: 800, fontSize: 34, color: '#F4EEDF', background: C.tinta, padding: '8px 22px', borderRadius: 30 }}>en el cajón: {n} 🗄️</div>;
};

const Regalo: React.FC<{ r: typeof REGALOS[0]; i: number }> = ({ r, i }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  // f local 0-60: entra, se muestra, a los 24 cae y a los 30 desaparece dentro del cajón
  const cae = lin(f, 36, 44, 0, 1, inn);
  const y = 820 + cae * 420, s = 1 - cae * .55;
  return <>
    <Rotulo texto={`REGALO ${i + 1} DE 4`} y={300} desde={0} fondo={C.rojo} />
    <div style={{ position: 'absolute', left: 140, right: 140, top: 360, textAlign: 'center', zIndex: 10, fontFamily: SERIF, fontStyle: 'italic', fontWeight: 800,
      fontSize: r.nombre.length > 24 ? 82 : 96, lineHeight: 1.02, color: C.verde, opacity: lin(f, 0, 4) * lin(f, 50, 58, 1, 0),
      transform: `scale(${lin(f, 0, 6, 1.2, 1, out)})` }}>{r.nombre}</div>
    {f < 44 && <div style={{ position: 'absolute', left: 0, top: 0, zIndex: 5, transform: `translate(540px, ${y}px) scale(${s}) rotate(${cae * 40}deg)` }}>
      <Emoji e={r.e} size={300} x={0} y={0} desde={0} rot={i % 2 ? 8 : -8} />
    </div>}
    <AMano texto={r.nota} x={540} y={600} desde={8} size={66} color={C.rojo} rot={-3} />
  </>;
};

const Portada: React.FC = () => {
  const f = useCurrentFrame();
  return <>
    <Golpe texto="Regalos que terminan" desde={0} top={340} size={70} paso={2} />
    <Escribe texto="en el cajón" desde={6} size={180} top={440} paso={1} color={C.rojo} />
    <Emoji e="🎁" size={170} x={250} y={900} desde={10} rot={-12} />
    <Emoji e="🙄" size={150} x={830} y={880} desde={16} rot={10} />
    <Chip x={540} y={760} desde={20} rot={-3} fondo={C.verde} size={38}>¿te pasó? 👇</Chip>
  </>;
};

const Subida: React.FC = () => {
  const f = useCurrentFrame();
  const tiembla = lin(f, 0, 60, 0, 1) ** 2;
  return <>
    <Golpe texto="Y el regalo que se usa…" desde={0} top={340} size={80} paso={3} />
    <Escribe texto="todos los días" desde={18} size={150} top={470} paso={1.6} color={C.rojo} tiembla={tiembla * 3} />
    <CajaRegalo abre={1e9} tiembla={tiembla} />
  </>;
};

const CajaRegalo: React.FC<{ abre: number; tiembla?: number }> = ({ abre, tiembla = 0 }) => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const sh = tiembla * 10;
  const tapa = f >= abre ? spring({ frame: f - abre, fps, config: { damping: 14, stiffness: 90 } }) : 0;
  const cuerpoSale = lin(f, abre + 8, abre + 20, 0, 1, inn);
  return <div style={{ position: 'absolute', left: 540 - 220, top: 950, width: 440, zIndex: 6,
    opacity: 1 - cuerpoSale, transform: `translate(${Math.sin(f * 2.1) * sh}px, ${Math.cos(f * 2.7) * sh + cuerpoSale * 300}px) rotate(${Math.sin(f * 1.7) * sh * .3}deg) scale(${1 - cuerpoSale * .4})` }}>
    <div style={{ position: 'relative', height: 110, margin: '0 -20px', zIndex: 2, transform: `translateY(${-tapa * 1500}px) translateX(${-tapa * 500}px) rotate(${tapa * -70}deg)`, transformOrigin: '20% 100%', opacity: 1 - tapa * .6 }}>
      <div style={{ position: 'absolute', inset: 0, background: 'linear-gradient(#D44A33,#B5361F)', borderRadius: 14, boxShadow: '0 10px 18px rgba(0,0,0,.25)' }} />
      <div style={{ position: 'absolute', left: 215, width: 50, top: 0, bottom: 0, background: '#E9B85A' }} />
      <div style={{ position: 'absolute', left: 240, top: -90, fontSize: 130, transform: 'translateX(-50%)', fontFamily: 'Noto Color Emoji' }}>🎀</div>
    </div>
    <div style={{ position: 'relative', height: 330, background: 'linear-gradient(#C63F28,#9E2E1A)', borderRadius: '0 0 16px 16px', boxShadow: '0 30px 40px rgba(40,25,10,.35)' }}>
      <div style={{ position: 'absolute', left: 195, width: 50, top: 0, bottom: 0, background: '#E9B85A' }} />
    </div>
  </div>;
};

const Rayos: React.FC<{ desde: number }> = ({ desde }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 540 - 1000, top: 1050 - 1000, width: 2000, height: 2000, zIndex: 2, opacity: lin(f, desde, desde + 8, 0, .7),
    background: `repeating-conic-gradient(from ${f * .8}deg, rgba(233,184,90,.6) 0deg 8deg, rgba(233,184,90,0) 8deg 20deg)`, WebkitMaskImage: 'radial-gradient(circle, #000 8%, transparent 60%)' }} />;
};

const Revelacion: React.FC = () => {
  const f = useCurrentFrame(); const { fps } = useVideoConfig();
  const usos = Math.round(lin(f, 50, 110, 1, 365, out));
  const pum = f > 110 ? Math.exp(-(f - 110) / 4) : 0;
  return <>
    <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 55%, #FBEFD5 0%, #F1DDB6 60%, #E7C996 100%)', opacity: lin(f, 0, 6) }} />
    <FotoFondo src="regalatela-magnifica.jpg" opacidad={.28} color dur={180} y={40} />
    <Rayos desde={0} />
    <CajaRegalo abre={0} />
    <Sticker src="recortes/espresso-magnifica.png" w={760} y={1450} desde={6} desdeY={500} />
    <Confeti desde={2} n={80} cx={540} cy={1000} />
    <Chispas n={10} semilla="rv" color={C.dorado} zona={[160, 700, 920, 1450]} />
    <Golpe texto="El café de todas las mañanas" desde={14} top={330} size={72} paso={2} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 480, textAlign: 'center', zIndex: 10, fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: 130,
      color: C.verde, opacity: lin(f, 48, 52), transform: `scale(${1 + .15 * pum})` }}>{usos} usos</div>
    <AMano texto="(y no va al cajón)" x={540} y={640} desde={80} size={64} color={C.rojo} rot={-3} />
    <Sello texto="AL AÑO" x={830} y={470} desde={110} rot={12} size={42} />
  </>;
};

const Cierre: React.FC = () => <>
  <Golpe texto="Mandáselo a quien" desde={0} top={340} size={84} paso={2} />
  <Escribe texto="no sabe qué regalar" desde={8} size={96} top={460} paso={1} color={C.rojo} />
  <Emoji e="🎁" size={220} x={540} y={850} desde={20} rot={-6} />
  <Chip x={540} y={1080} desde={30} rot={-2} fondo={C.verde} size={36}>escribinos y te contamos qué hay disponible</Chip>
  <Chip x={540} y={1180} desde={38} rot={2} fondo="#F4EEDF" color={C.tinta} size={36}>¿qué regalo tenés en el cajón? 👇</Chip>
  <Logo desde={46} y={1460} />
</>;

export const Cajon: React.FC = () => {
  const f = useCurrentFrame();
  const golpes = REGALOS.map((_, i) => 60 + i * 60 + 44);
  const s = pulso(f, 0, 300, .016) * pulso(f, 360, 540, .022);
  return (
    <AbsoluteFill style={{ background: C.papel, overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: `scale(${s})` }}>
        <Papel />
        <Arcos cy={1000} />
        <Sequence from={-8} durationInFrames={314}>
          <Escena dur={314} entra="zoom">
            <Sequence from={4} durationInFrames={64}><Portada /></Sequence>
            {REGALOS.map((r, i) => <Sequence key={i} from={68 + i * 60} durationInFrames={60}><Regalo r={r} i={i} /></Sequence>)}
            <CajonMueble golpes={golpes.map(g => g + 8)} salida={298} />
            <Contador marcas={golpes.map(g => g + 8)} />
          </Escena>
        </Sequence>
        <Sequence from={300} durationInFrames={66}><Escena dur={66} entra="zoom" sale="nada"><Subida /></Escena></Sequence>
        <Sequence from={360} durationInFrames={186}><Escena dur={186} entra="flash"><Revelacion /></Escena></Sequence>
        <Sequence from={540}><Escena dur={130} entra="zoom" sale="nada"><Cierre /></Escena></Sequence>
      </AbsoluteFill>
      <Nieve n={36} opacidad={.75} />
      <AbsoluteFill style={{ background: '#FFF8EA', opacity: f >= 360 && f < 366 ? (366 - f) / 6 : 0, zIndex: 50 }} />
      <Progreso total={DUR_CAJON} color={C.rojo} />
      <Luz fuerza={.5} />
      <Vineta />
      <Grano />
    </AbsoluteFill>
  );
};
