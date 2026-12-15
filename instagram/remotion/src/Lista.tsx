// Motor de reels "lista" (10 reels de diciembre 2026). Los textos y fotos de cada reel están en reels.json;
// los tiempos los lee también musica3.py para poner la música y los efectos en el mismo cuadro.
import React from 'react';
import { AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame } from 'remotion';
import { C, SERIF, SANS, MANO, MONO, lin, out, Papel, Grano, Vineta, Luz, Escribe, Trazo, elipse, Sello, Chip, Chispas, Arcos, Escena } from './kit';
import { Sticker, Emoji, NumeroGigante, Barrido, Rasgos, Golpe, Rotulo, Logo, Progreso, pulso, Confeti, Nieve } from './kit2';
import REELS from './reels.json';
import ASPECTOS from './aspectos.json';

export const T0 = 60, FINAL = 150, FINAL_REVELA = 180;
type Item = any; type Reel = any;
export const durReel = (r: Reel) => T0 + r.items.length * r.dt + (r.final.revela ? FINAL_REVELA : FINAL);
export const LISTA: Reel[] = REELS as any;
const asp = (src: string) => (ASPECTOS as any)[src] ?? 1.3;
// ancho del sticker para que entre en una caja (ancho máx, alto máx)
const encaja = (src: string, w: number, altoMax: number) => Math.min(w, altoMax / asp(src));

// ---------- textos ----------
const partir = (t: string, max = 16) => {
  if (t.length <= max) return [t];
  const m = t.length / 2; let mejor = -1;
  for (let i = 0; i < t.length; i++) if (t[i] === ' ' && (mejor < 0 || Math.abs(i - m) < Math.abs(mejor - m))) mejor = i;
  return mejor < 0 ? [t] : [t.slice(0, mejor), t.slice(mejor + 1)];
};
// título serif que se escribe letra por letra, en una o dos líneas; devuelve el borde de abajo
const medirTitulo = (t: string, top: number, max = 130) => {
  const ls = partir(t); const size = Math.min(max, ...ls.map(l => 1800 / Math.max(l.length, 1)));
  return { ls, size, abajo: top + ls.length * size * 1.04 + size * .28 };
};
const Titulo: React.FC<{ texto: string; top: number; desde: number; color?: string; max?: number; paso?: number }> = ({ texto, top, desde, color = C.verde, max = 130, paso = 1 }) => {
  const m = medirTitulo(texto, top, max);
  return <>{m.ls.map((l, i) => <Escribe key={i} texto={l} desde={desde + i * l.length * paso * .6} size={m.size} top={top + i * m.size * 1.04} paso={paso} color={color} />)}</>;
};
// texto a mano que se escribe y puede ocupar varias líneas
const Mano: React.FC<{ texto: string; y: number; desde: number; size?: number; color?: string; rot?: number; vel?: number }> =
  ({ texto, y, desde, size = 60, color = C.tinta, rot = -2, vel = .9 }) => {
  const f = useCurrentFrame(); if (f < desde) return null;
  const n = Math.floor(lin(f - desde, 0, texto.length * vel, 0, texto.length));
  return <div style={{ position: 'absolute', left: 120, right: 120, top: y, zIndex: 9, textAlign: 'center', transform: `rotate(${rot}deg)`, fontFamily: MANO, fontWeight: 700,
    fontSize: size, color, lineHeight: 1.05 }}>{texto.slice(0, n)}<span style={{ opacity: 0 }}>{texto.slice(n)}</span></div>;
};
const Sans: React.FC<{ texto: string; top: number; desde: number; size: number; color: string; rot?: number }> = ({ texto, top, desde, size, color, rot = 0 }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: 60, right: 60, top, textAlign: 'center', fontFamily: SANS, fontWeight: 800, fontSize: size, color, letterSpacing: '-.02em', zIndex: 5,
    lineHeight: 1.02, opacity: lin(f, desde, desde + 4), transform: `scale(${lin(f, desde, desde + 7, 1.5, 1, out)}) rotate(${rot}deg)` }}>{texto}</div>;
};
const Badge: React.FC<{ x: number; y: number; desde: number; texto: string; fondo: string; size?: number }> = ({ x, y, desde, texto, fondo, size = 80 }) => {
  const f = useCurrentFrame();
  return <div style={{ position: 'absolute', left: x - size / 2, top: y - size / 2, zIndex: 7, width: size, height: size, borderRadius: size / 2, background: fondo, color: '#fff',
    fontFamily: SERIF, fontStyle: 'italic', fontWeight: 900, fontSize: size * .66, textAlign: 'center', lineHeight: `${size * .96}px`, border: '4px solid #F4EEDF',
    opacity: lin(f, desde, desde + 3), transform: `scale(${lin(f, desde, desde + 6, 2, 1, out) * (1 + .1 * Math.exp(-((f + 3) % 15) / 3))})` }}>{texto}</div>;
};
const claro = (hex: string) => ['#E7B9A6', '#F0D79A', '#C9DDA6', '#B7CBE0', '#D7C6E3', '#F2D27A'].includes(hex);

// ---------- portada ----------
const Portada: React.FC<{ r: Reel }> = ({ r }) => {
  const f = useCurrentFrame(); const p = r.portada;
  const sA = Math.min(86, 1450 / p.arriba.length), sB = Math.min(108, 1650 / p.abajo.length);
  const cosas: string[] = p.stickers || p.emojis;
  const n = cosas.length;
  const pos = n <= 3 ? [[260, 1230], [820, 1210], [540, 1420]] : n === 4 ? [[250, 1130], [830, 1110], [300, 1430], [790, 1420]] : [[230, 1080], [850, 1070], [200, 1400], [880, 1390], [540, 1480]];
  return (
    <Escena dur={T0 + 4} entra="zoom">
      <AbsoluteFill style={{ background: p.fondo }} />
      <AbsoluteFill style={{ background: 'radial-gradient(circle at 50% 38%, rgba(255,255,255,.2), rgba(0,0,0,.3) 80%)' }} />
      <Sans texto={p.arriba} top={330} desde={0} size={sA} color="#F4EEDF" />
      <Escribe texto={p.grande} desde={0} size={Math.min(250, 1900 / p.grande.length)} top={330 + sA * 1.15} color="#F2D27A" paso={.9} />
      <Sans texto={p.abajo} top={330 + sA * 1.15 + 250} desde={8} size={sB} color="#F4EEDF" rot={-3} />
      {cosas.map((c, i) => p.stickers
        ? <Sticker key={i} src={c} w={encaja(c, n <= 3 ? 420 : 380, n <= 3 ? 440 : 400)} x={pos[i][0]} y={pos[i][1]} desde={12 + i * 4} rot={[-9, 8, 4, -7, 2][i]} ancla="centro" borde={6} />
        : <Emoji key={i} e={c} size={230} x={pos[i][0]} y={pos[i][1]} desde={12 + i * 4} rot={[-9, 8, 4, -7, 2][i]} />)}
      <Chip x={540} y={330 + sA * 1.15 + 250 + sB * 1.1 + 60} desde={30} rot={-3} fondo="#F4EEDF" color={C.tinta} size={42}>{p.chip}</Chip>
    </Escena>
  );
};

// ---------- escena de cada ítem ----------
const rotulo = (r: Reel, it: Item, i: number) => (r.rotulo || '{n} DE {N}').replace('{n}', String(i + 1)).replace('{N}', String(r.items.length))
  .replace('{fecha}', it.fecha || '').replace('{hora}', it.hora || '').replace('{flagTexto}', it.flag === 'red' ? 'RED FLAG 🚩' : 'GREEN FLAG 💚');

const ItemEscena: React.FC<{ r: Reel; it: Item; i: number }> = ({ r, it, i }) => {
  const f = useCurrentFrame(); const k = r.dt / 90; const T = (x: number) => Math.round(x * k);
  const tipo = it.tipo || 'normal';
  const acento = it.selloColor || (tipo === 'flag' ? (it.flag === 'red' ? C.rojo : C.verde) : (tipo === 'vf' ? (it.veredicto === 'FALSO' ? C.rojo : C.verde) : r.acento));
  const color = tipo === 'flag' ? (it.flag === 'red' ? '#EBB3A8' : '#C9DDA6') : it.color || '#F0D79A';
  const topT = tipo === 'hora' ? 520 : 370;
  const mt = medirTitulo(it.titulo, topT, tipo === 'vf' ? 104 : 130);
  const yNota = mt.abajo + 34;
  const notaSize = it.nota && it.nota.length > 30 ? 56 : 70;
  const notaLineas = it.nota && it.nota.length > 34 ? 2 : 1;
  let piso = yNota + notaLineas * notaSize * 1.05 + 40;
  if (it.regalo) piso += 110;
    const altoSticker = 1490 - piso;
  return (
    <Escena dur={r.dt + 6} entra={i % 2 ? 'barrido' : 'zoom'} sale="zoom">
      {it.fondo && <AbsoluteFill style={{ opacity: lin(f, 0, 8) }}>
        <Img src={staticFile(it.fondo)} style={{ width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1.15 - .1 * f / r.dt})`, filter: 'saturate(.9)' }} />
        <AbsoluteFill style={{ background: `linear-gradient(180deg, ${C.papel} 0%, ${C.papel}EE 36%, ${C.papel}00 62%)` }} /></AbsoluteFill>}
      {!it.fondo && <Barrido color={color} desde={0} lado={i % 2 ? -1 : 1} top={900} alto={900} />}
      {!it.fondo && <Arcos cy={1120} />}
      {!it.fondo && tipo !== 'flag' && <NumeroGigante n={r.items.length > 9 ? String(i + 1) : `0${i + 1}`} color={acento} x={720} y={1000} size={r.items.length > 9 ? 520 : 620} />}
      {tipo === 'flag' && <Emoji e={it.flag === 'red' ? '🚩' : '💚'} size={260} x={860} y={1040} desde={T(6)} rot={10} z={2} />}
      {tipo === 'hora'
        ? <div style={{ position: 'absolute', left: 540, top: 300, zIndex: 10, transform: `translateX(-50%) scale(${lin(f, 0, 8, 1.6, 1, out)})`, background: C.tinta, color: '#F4EEDF',
            fontFamily: MONO, fontSize: 150, padding: '6px 40px', borderRadius: 24, letterSpacing: '.04em', opacity: lin(f, 0, 4) }}>
            {it.hora.slice(0, 2)}<span style={{ opacity: Math.floor(f / 15) % 2 ? .2 : 1 }}>:</span>{it.hora.slice(3)}</div>
        : <Rotulo texto={tipo === 'vf' ? `¿MITO O VERDAD? · ${i + 1}/${r.items.length}` : rotulo(r, it, i)} y={300} desde={2}
            fondo={tipo === 'flag' ? acento : C.tinta} />}
      <Titulo texto={it.titulo} top={topT} desde={3} max={tipo === 'vf' ? 104 : 130} color={tipo === 'flag' ? acento : C.verde} paso={k < .7 ? .6 : 1} />
      <Trazo d={`M 200 ${mt.abajo + 6} C 420 ${mt.abajo + 30}, 680 ${mt.abajo - 16}, 880 ${mt.abajo + 10}`} desde={T(14)} dur={8} color={acento} ancho={9} />
      {it.brilla && <Chispas n={10} semilla={'br' + i} color={C.dorado} zona={[160, 650, 920, 1450]} />}

      {/* imagen */}
      {it.src && tipo !== 'versus' && <Sticker src={it.src} w={encaja(it.src, it.w * 1.12, altoSticker)} y={1490} desde={T(4)} rot={i % 2 ? 3 : -3} />}
      {it.emoji && <Emoji e={it.emoji} size={k < .7 ? 400 : 330} x={540} y={1060} desde={T(4)} rot={-6} />}
      {it.cafe && <Emoji e={it.cafe} size={190} x={830} y={1330} desde={T(14)} rot={12} />}
      {tipo === 'versus' && (() => {
        const wa = encaja(it.a.src, 470, 520), wb = encaja(it.b.src, 470, 520), ha = wa * asp(it.a.src), hb = wb * asp(it.b.src);
        return <>
          <Chip x={290} y={1170 - Math.max(ha, hb) / 2 - 60} desde={T(6)} rot={-3} fondo={C.verde} size={38}>LO QUE PEDÍS ✅</Chip>
          <Sticker src={it.a.src} w={wa} x={285} y={1170} desde={T(8)} rot={-4} ancla="centro" />
          <Chip x={800} y={1170 - Math.max(ha, hb) / 2 - 60} desde={T(36)} rot={3} fondo={C.rojo} size={38}>LO QUE TE LLEGA ❌</Chip>
          <Sticker src={it.b.src} w={wb} x={800} y={1170} desde={T(38)} rot={5} desdeX={300} ancla="centro" />
          <Badge x={545} y={1170} desde={T(30)} texto="vs" fondo={C.tinta} size={130} />
        </>;
      })()}

      {/* textos y remates */}
      {it.nota && tipo !== 'vf' && (r.notaGrande ? <Golpe texto={it.nota} desde={T(10)} top={yNota + 10} size={68} paso={1} peso={700} />
        : <Mano texto={it.nota} y={yNota} desde={T(18)} size={notaSize} />)}
      {tipo === 'vf' && <>
        <AbsoluteFill style={{ background: '#fff', opacity: lin(f, T(44), T(44) + 2) * lin(f, T(46), T(52), 1, 0), zIndex: 30 }} />
        {f >= T(45) && <div style={{ position: 'absolute', left: 540, top: 1230, zIndex: 20, background: acento, color: '#fff', fontFamily: SANS, fontWeight: 900, fontSize: 120,
          padding: '8px 44px', borderRadius: 22, border: '8px solid #fff', boxShadow: '0 18px 40px rgba(0,0,0,.35)', letterSpacing: '.03em',
          transform: `translate(-50%,-50%) rotate(-8deg) scale(${lin(f, T(45), T(45) + 6, 2.6, 1, out)})` }}>{it.veredicto}</div>}
        <Golpe texto={it.nota} desde={T(50)} top={yNota + 6} size={52} paso={1} peso={700} color={acento} />
      </>}
      {it.barras && <Rasgos items={it.barras} x={150} y={1260} desde={T(28)} color={acento} />}
      {tipo === 'flag' && <Sello texto={it.flag === 'red' ? 'RED FLAG' : 'GREEN FLAG'} x={540} y={Math.max(820, piso + 60)} desde={T(30)} rot={-8} color={acento} size={70} />}
      {it.sello && tipo !== 'vf' && <Sello texto={it.sello} x={tipo === 'versus' ? 800 : 770} y={tipo === 'versus' ? 1330 : Math.max(760, piso + 40)} desde={T(tipo === 'versus' ? 54 : 34)} rot={10} color={acento} size={50} />}
      {it.regalo && <Chip x={540} y={yNota + notaLineas * notaSize + 70} desde={T(44)} rot={-2} fondo={C.verde} size={42}>🎁 {it.regalo}</Chip>}
      {it.brilla && <Confeti desde={T(36)} n={50} cx={540} cy={900} />}
    </Escena>
  );
};

// ---------- modo libreta (propósitos) ----------
const Libreta: React.FC<{ r: Reel }> = ({ r }) => {
  const f = useCurrentFrame(); const dur = r.items.length * r.dt;
  return (
    <Escena dur={dur + 6} entra="zoom" sale="zoom">
      <AbsoluteFill>
        <Img src={staticFile('libreta-propositos.jpg')} style={{ position: 'absolute', left: -1340, top: -40, width: 2420, transform: `translateY(${-f * .15}px)` }} />
      </AbsoluteFill>
      <div style={{ position: 'absolute', left: 150, top: 300, zIndex: 9, fontFamily: MANO, fontWeight: 700, fontSize: 112, color: C.tinta, transform: 'rotate(-3deg)', opacity: lin(f, 0, 6) }}>
        Propósitos 2027 ✍️</div>
      <Trazo d="M 150 445 C 400 470, 700 430, 930 452" desde={6} dur={10} color={C.rojo} ancho={8} />
      {r.items.map((it: Item, i: number) => {
        const t0 = i * r.dt + 8, y = 520 + i * 170, txt = `${i + 1}. ${it.titulo}`, w = Math.min(860, txt.length * 42);
        return <React.Fragment key={i}>
          <Mano texto={txt} y={y} desde={t0} size={104} rot={-1.5} vel={.7} color="#25313F" />
          <Emoji e={it.emoji} size={96} x={110} y={y + 60} desde={t0 + 4} rot={-8} />
          <Mano texto={it.nota} y={y + 104} desde={t0 + 28} size={58} color={it.cumple ? C.verde : C.gris} rot={-1} />
          {!it.cumple && <Trazo d={`M ${540 - w / 2} ${y + 60} C ${540 - w / 6} ${y + 48}, ${540 + w / 6} ${y + 70}, ${540 + w / 2} ${y + 54}`} desde={t0 + 22}
            dur={it.fuerte ? 5 : 8} color={C.rojo} ancho={it.fuerte ? 16 : 9} />}
          {it.fuerte && <Sello texto="JAMÁS" x={860} y={y + 20} desde={t0 + 30} rot={14} color={C.rojo} size={60} />}
          {it.cumple && <><Trazo d={elipse(540, y + 60, w / 2 + 50, 78, -3)} desde={t0 + 22} dur={14} color={C.verde} ancho={9} />
            <Confeti desde={t0 + 34} n={50} cx={540} cy={y} /><Emoji e="✅" size={120} x={940} y={y + 40} desde={t0 + 32} rot={10} /></>}
        </React.Fragment>;
      })}
    </Escena>
  );
};

// ---------- final ----------
const grilla = (n: number): number[][] => n <= 4 ? [[300, 960], [780, 960], [300, 1290], [780, 1290]]
  : n === 5 ? [[320, 900], [760, 900], [320, 1150], [760, 1150], [540, 1360]]
  : n === 6 ? [[230, 960], [540, 960], [850, 960], [230, 1250], [540, 1250], [850, 1250]]
  : Array.from({ length: n }).map((_, i) => [210 + (i % 4) * 220, 900 + Math.floor(i / 4) * 200]);

const Final: React.FC<{ r: Reel; dur: number }> = ({ r, dur }) => {
  const f = useCurrentFrame(); const fi = r.final;
  const sz = Math.min(104, 1500 / Math.max(...partir(fi.titulo, 18).map((l: string) => l.length)) * 1.1);
  const cosas: string[] = fi.grid || fi.emojis || [];
  const pos = grilla(cosas.length);
  const yChips = 330 + (fi.titulo.length * sz * .55 > 800 ? 2 : 1) * sz * 1.1 + 70;
  return (
    <Escena dur={dur + 10} sale="nada">
      <Arcos cy={1050} />
      <Golpe texto={fi.titulo} desde={0} top={330} size={sz} paso={3} />
      {fi.revela && <>
        <Sticker src="recortes/caja-regalo-kraft.png" w={480} x={540} y={1150} desde={6} ancla="centro" z={4}
          rot={f > 20 && f < 48 ? Math.sin(f * 2.3) * 7 : 0} />
        {f >= 48 && <AbsoluteFill style={{ background: '#fff', opacity: lin(f, 48, 56, 1, 0), zIndex: 30 }} />}
        {f >= 48 && <AbsoluteFill style={{ background: C.papel, zIndex: 4 }} />}
        {f >= 48 && <Arcos cy={1120} />}
        {f >= 48 && <Sticker src={fi.revela} w={encaja(fi.revela, 720, 620)} x={540} y={1470} desde={48} z={5} />}
        <Confeti desde={50} n={80} cx={540} cy={1000} />
        <Chispas n={10} semilla="rv" color={C.dorado} zona={[150, 800, 930, 1450]} />
      </>}
      {cosas.map((c, i) => fi.grid
        ? <Sticker key={i} src={c} w={encaja(c, cosas.length > 4 ? 320 : 380, cosas.length > 4 ? 300 : 340)} x={pos[i][0]} y={pos[i][1]} desde={8 + i * 4} rot={[-8, 7, 5, -6, 0, 4][i]} ancla="centro" borde={6} z={i === 4 ? 5 : 3} />
        : <Emoji key={i} e={c} size={cosas.length > 6 ? 150 : 190} x={pos[i][0]} y={pos[i][1]} desde={8 + i * 3} rot={[-8, 7, 5, -6, 0, 4][i % 6]} />)}
      {(fi.numeros || fi.etiquetas) && cosas.map((_, i) => <Badge key={'b' + i} x={pos[i][0] - 120} y={pos[i][1] - 100} desde={12 + i * 4} fondo={r.acento}
        texto={fi.etiquetas ? fi.etiquetas[i] : String(i + 1)} size={fi.etiquetas ? 96 : 80} />)}
      {fi.chips.map(([t, c]: [string, string], i: number) =>
        <Chip key={i} x={540} y={yChips + i * 96} desde={fi.revela ? 70 + i * 10 : 30 + i * 10} rot={i ? 3 : -3}
          fondo={c} size={t.length > 34 ? 34 : 42}>{t}</Chip>)}
      <Logo desde={fi.revela ? 90 : 46} y={1510} />
    </Escena>
  );
};

// ---------- reel completo ----------
export const ReelLista: React.FC<{ id: string }> = ({ id }) => {
  const r = LISTA.find(x => x.id === id)!;
  const f = useCurrentFrame(); const total = durReel(r); const fin = T0 + r.items.length * r.dt;
  return (
    <AbsoluteFill style={{ background: C.papel, overflow: 'hidden' }}>
      <AbsoluteFill style={{ transform: `scale(${pulso(f, T0, fin, .018)}) rotate(${Math.sin(f / 37) * .3}deg)` }}>
        <Papel />
        <Sequence from={-6} durationInFrames={T0 + 10}><Portada r={r} /></Sequence>
        {r.modo === 'libreta'
          ? <Sequence from={T0 - 3} durationInFrames={fin - T0 + 6}><Libreta r={r} /></Sequence>
          : r.items.map((it: Item, i: number) => <Sequence key={i} from={T0 + i * r.dt - 3} durationInFrames={r.dt + 6}><ItemEscena r={r} it={it} i={i} /></Sequence>)}
        <Sequence from={fin - 3}><Final r={r} dur={total - fin} /></Sequence>
      </AbsoluteFill>
      {r.nieve && <Nieve n={30} opacidad={.6} />}
      <Progreso total={total} color={r.acento} />
      <Luz fuerza={.5} />
      <Vineta />
      <Grano />
    </AbsoluteFill>
  );
};
