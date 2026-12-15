import React from 'react';
import { Composition } from 'remotion';
import { LaCuenta, DURACION } from './LaCuenta';
import { Cafeteros, DUR_CAFETEROS } from './Cafeteros';
import { Cajon, DUR_CAJON } from './Cajon';
import { Mananas, DUR_MANANAS } from './Mananas';
import { Astra, DUR_ASTRA } from './Astra';
import { ReelLista, LISTA, durReel } from './Lista';
const V = { fps: 30, width: 1080, height: 1920 };
export const Root: React.FC = () => (<>
  <Composition id="LaCuenta" component={LaCuenta} durationInFrames={DURACION} {...V} />
  <Composition id="Cafeteros" component={Cafeteros} durationInFrames={DUR_CAFETEROS} {...V} />
  <Composition id="Cajon" component={Cajon} durationInFrames={DUR_CAJON} {...V} />
  <Composition id="Mananas" component={Mananas} durationInFrames={DUR_MANANAS} {...V} />
  <Composition id="Astra" component={Astra} durationInFrames={DUR_ASTRA} {...V} />
  {LISTA.map(r => <React.Fragment key={r.id}><Composition id={r.id} component={ReelLista as any} defaultProps={{ id: r.id }} durationInFrames={durReel(r)} {...V} /></React.Fragment>)}
</>);
