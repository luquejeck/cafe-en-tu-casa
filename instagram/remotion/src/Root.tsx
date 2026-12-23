import React from 'react';
import { Composition } from 'remotion';
import { LaCuenta, DURACION } from './LaCuenta';
import { Cafeteros, DUR_CAFETEROS } from './Cafeteros';
import { Cajon, DUR_CAJON } from './Cajon';
import { Mananas, DUR_MANANAS } from './Mananas';
import { Astra, DUR_ASTRA } from './Astra';
import { A01Verdades, DUR_A01 } from './astra/A01Verdades';
import { A02Tres, DUR_A02 } from './astra/A02Tres';
import { A03Anatomia, DUR_A03 } from './astra/A03Anatomia';
import { A04Minuto, DUR_A04 } from './astra/A04Minuto';
import { A05Diccionario, DUR_A05 } from './astra/A05Diccionario';
import { A06Test, DUR_A06 } from './astra/A06Test';
import { A07Antes, DUR_A07 } from './astra/A07Antes';
import { A08Errores, DUR_A08 } from './astra/A08Errores';
import { A09Origen, DUR_A09 } from './astra/A09Origen';
import { A10Primero, DUR_A10 } from './astra/A10Primero';
import { ReelLista, LISTA, durReel } from './Lista';
import { Boton, DUR_P_BOTON } from './producto/Boton';
import { Entra, DUR_P_ENTRA } from './producto/Entra';
import { S4, S5, S6, S7, S9, DUR_S4, DUR_S5, DUR_S6, DUR_S7, DUR_S9 } from './producto/SVoz';
import { S8, S10, DUR_S8, DUR_S10 } from './producto/S4a10';
import { S11, DUR_S11 } from './producto/S11';
import { S12, DUR_S12 } from './producto/S12';
import { S1, S2, S3, DUR_S1, DUR_S2, DUR_S3 } from './producto/S1a3';
import { QueCafe, DUR_P_CAFE } from './producto/QueCafe';
const V = { fps: 30, width: 1080, height: 1920 };
export const Root: React.FC = () => (<>
  <Composition id="LaCuenta" component={LaCuenta} durationInFrames={DURACION} {...V} />
  <Composition id="Cafeteros" component={Cafeteros} durationInFrames={DUR_CAFETEROS} {...V} />
  <Composition id="Cajon" component={Cajon} durationInFrames={DUR_CAJON} {...V} />
  <Composition id="Mananas" component={Mananas} durationInFrames={DUR_MANANAS} {...V} />
  <Composition id="Astra" component={Astra} durationInFrames={DUR_ASTRA} {...V} />
  <Composition id="A01Verdades" component={A01Verdades} durationInFrames={DUR_A01} {...V} />
  <Composition id="A02Tres" component={A02Tres} durationInFrames={DUR_A02} {...V} />
  <Composition id="A03Anatomia" component={A03Anatomia} durationInFrames={DUR_A03} {...V} />
  <Composition id="A04Minuto" component={A04Minuto} durationInFrames={DUR_A04} {...V} />
  <Composition id="A05Diccionario" component={A05Diccionario} durationInFrames={DUR_A05} {...V} />
  <Composition id="A06Test" component={A06Test} durationInFrames={DUR_A06} {...V} />
  <Composition id="A07Antes" component={A07Antes} durationInFrames={DUR_A07} {...V} />
  <Composition id="A08Errores" component={A08Errores} durationInFrames={DUR_A08} {...V} />
  <Composition id="A09Origen" component={A09Origen} durationInFrames={DUR_A09} {...V} />
  <Composition id="A10Primero" component={A10Primero} durationInFrames={DUR_A10} {...V} />
  <Composition id="ProductoBoton" component={Boton} durationInFrames={DUR_P_BOTON} {...V} />
  <Composition id="ProductoEntra" component={Entra} durationInFrames={DUR_P_ENTRA} {...V} />
  <Composition id="S1" component={S1} durationInFrames={DUR_S1} {...V} />
  <Composition id="S2" component={S2} durationInFrames={DUR_S2} {...V} />
  <Composition id="S3" component={S3} durationInFrames={DUR_S3} {...V} />
  <Composition id="S8" component={S8} durationInFrames={DUR_S8} {...V} />
  <Composition id="S10" component={S10} durationInFrames={DUR_S10} {...V} />
  <Composition id="S11" component={S11} durationInFrames={DUR_S11} {...V} />
  <Composition id="S12" component={S12} durationInFrames={DUR_S12} {...V} />
  <Composition id="S4" component={S4} durationInFrames={DUR_S4} {...V} />
  <Composition id="S5" component={S5} durationInFrames={DUR_S5} {...V} />
  <Composition id="S6" component={S6} durationInFrames={DUR_S6} {...V} />
  <Composition id="S7" component={S7} durationInFrames={DUR_S7} {...V} />
  <Composition id="S9" component={S9} durationInFrames={DUR_S9} {...V} />
  <Composition id="ProductoQueCafe" component={QueCafe} durationInFrames={DUR_P_CAFE} {...V} />
  {LISTA.map(r => <React.Fragment key={r.id}><Composition id={r.id} component={ReelLista as any} defaultProps={{ id: r.id }} durationInFrames={durReel(r)} {...V} /></React.Fragment>)}
</>);
