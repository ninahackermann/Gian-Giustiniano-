// The nest of «Fiabe di Carta»: strips of printed pages woven in a ring, on a great open book. Behind the mother stands a pile of old books, with one open on top: at every birth a
// piece of a paper castle rises from its pages, with its windows lit: the walls, two towers, the palace, the keep where somebody lives. With five chicks the castle is whole.
// And there is a sixth egg, of paper: the last to open (draghetto.js).
// Shapes and pictures: art/blender/nido_libro.py, scrivania.py (the books, that lie gigantic on the desk too: libro.js), nido_castello.py.
import * as THREE from 'three';
import * as drago from './draghetto.js';
import { cosaCotta, nidoCotto } from './nido_cotto.js';

const PI = Math.PI, DE = [-0.902, 0.432], LA = [0.432, 0.902]; export const GIRO = Math.atan2(DE[0], DE[1]); // towards who looks, and to the right of who looks (as in Blender)
export const LIBRI = cosaCotta('scrivania', { oro: 1 }), TAVOLO = cosaCotta('tavolo', { oro: 1 }); const CARTA = cosaCotta('castello');
const PILA = [-3.0, -12.5, 0.25], CIMA = 5.02 + 0.30, K = 0.61; // the pile: to the right, towards who looks, height; the pages of the open book on it; how big the castle is
// the pieces in the order in which they rise: to the right, towards who looks (from the middle of the pile)
const PEZZI = [[0, 1.25], [-1.92, 0.90], [2.00, 0.84], [-0.22, 0.45], [-0.93, 0.05]]; let torri = [];
const posto = (o, la, de, y) => { o.position.set(DE[0] * de + LA[0] * la, y, DE[1] * de + LA[1] * la); return o; };
// (with one star the whole nest flies away: books and castle stay where they are)
let ferma = false; const M0 = new THREE.Matrix4(); let terra = null;
function aggiungi(casa) { const g = terra = new THREE.Group(); g.updateMatrixWorld = function (f) { if (!ferma) { THREE.Object3D.prototype.updateMatrixWorld.call(this, f); return; } this.matrixWorld.copy(M0); for (const c of this.children) if (c.visible) c.updateMatrixWorld(true); }; casa.add(g); const p = posto(LIBRI.forma('libri'), ...PILA); p.userData = { keep: true, vivo: true }; g.add(p);
  torri = PEZZI.map(([la, de], i) => { const o = posto(CARTA.forma('t' + i), PILA[0] + la, PILA[1] + de, PILA[2] + CIMA); o.rotation.set(-PI / 2, GIRO, 0, 'YXZ'); o.scale.setScalar(K); o.visible = false; o.userData = { keep: true, vivo: true, sempre: true }; g.add(o); return o; }); }
const N = nidoCotto('libro', { vento: 0, carica: () => Promise.all([LIBRI.carica(), CARTA.carica(), drago.carica().catch(e => console.warn('Draghetto', e))]), casa: aggiungi });
export const carica = N.carica, casa = N.casa;

export function vivo(C0) { const { o } = C0, dr = drago.pronto() ? drago.draghetto(C0) : null; let S = null; const L = CARTA.U.uLa.value, C = CARTA.U.uCr.value, eta = [-1, -1, -1, -1, -1]; let nati = 0; const giu = () => { nati = 0; ferma = false; eta.fill(-1); C.fill(0.04); for (const p of torri) p.visible = false; }; giu();
  return { via(n, s) { giu(); S = s; dr?.via(n, s); }, cam(...a) { dr?.cam(...a); },
    suono(nome, i) { dr?.suono(nome, i); if (nome !== 'nato' || nati >= 5) return; eta[nati++] = 0; },
    // each piece turns on the fold of the page like a real pop-up: fast, a little too far, then it settles; the paper glows for a moment, as if somebody lit the candles inside
    tick(t, dt, T, via) { if (S && t > S.parte && !ferma && terra) { M0.copy(terra.matrixWorld); ferma = true; } dr?.tick(t, dt, T, via); torri.forEach((p, i) => { if (eta[i] < 0) return; const prima = eta[i]; eta[i] += dt; const q = eta[i] - 0.30; if (q >= 0 && prima < 0.30) o().rumore?.('pagina', 0.34, 1.02 + 0.07 * i); if (q < 0) return; p.visible = true; const k = 1 - Math.exp(-4.2 * q) * Math.cos(8.2 * q); p.rotation.x = -PI / 2 * (1 - k) + 0.010 * Math.sin(T * 1.25 + i * 1.9) * Math.min(1, q); C[i] = 0.04 + 0.34 * Math.exp(-q * 1.5) * Math.min(1, q * 6); });
      const f = 1 + 0.05 * Math.sin(T * 5.1) * Math.sin(T * 1.7); L.set(1.05 * f, 0.66 * f, 0.28 * f); } }; }
