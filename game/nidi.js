// The nest of each course: what it is made of, what the mother puts in the middle, who is in the last egg. A theme is a module of its own, that comes together with its
// course (with a bad connection nothing of the others is downloaded). What a theme can give:
//   carica()  a promise: pictures and models it needs · casa() the nest itself (its rim 3.5 from the middle and 2.46 high, its bed like letto() of famiglia.js)
//   posti, guscio(m, pieces), caldo(i, egg, dt) (optional): where the eggs lie, what their shells are made of, how warm each one is
//   storia(C) (optional) the story of the chicks at the finish: see nido_costa.js and famiglia.js
import * as THREE from 'three';
import { nido } from './calopsite.js';

// (one line each, so that the two sessions do not write on the same one)
const TEMI = {
  costa: () => import('./nido_costa.js'),
  jazz: () => import('./nido_jazz.js'),
  faro: () => import('./nido_faro.js'),
  citta: () => import('./nido_citta.js'),
  vulcano: () => import('./nido_vulcano.js'),
  roma: () => import('./nido_roma.js'),
  isola: () => import('./nidi_cotti.js').then(m => m.cotto('isola')),
  neve: () => import('./nidi_cotti.js').then(m => m.cotto('neve')),
  deserto: () => import('./nidi_cotti.js').then(m => m.cotto('deserto')),
  dolci: () => import('./nidi_cotti.js').then(m => m.cotto('dolci')),
  libro: () => import('./nido_libro.js'),
  villa: () => import('./nido_villa.js'),
  capovolta: () => import('./nido_capovolta.js'),
}, arrivati = {}, viaggio = {};
export const temaDi = t => TEMI[t] ? t : '';
export const temaCarica = t => viaggio[t] ||= TEMI[t]().then(async m => { await m.carica(); return arrivati[t] = m; }).catch(e => { delete viaggio[t]; throw e; });
export const tema = t => arrivati[t] || null;
// the nest for makeNest(): it is empty until its pieces are here (userData.pronto tells when); if they do not come, the nest of twigs
export function nidoDi(t) { const g = new THREE.Group(), m = tema(t); if (m) g.add(m.casa()); else g.userData.pronto = temaCarica(t).then(m => { g.add(m.casa()); }).catch(e => { console.warn('Nido', t, e); g.add(nido()); }); return g; }
