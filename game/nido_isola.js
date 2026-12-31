// The nest of the island: a giant shell, open. The lower valve holds a nest of palm strips and down; the upper one stands behind the mother like a fan of mother-of-pearl, and
// lights up a little more at every birth. Shapes and pictures: art/blender/nido_isola.py
import { nidoCotto } from './nido_cotto.js';

const N = nidoCotto('isola', { vento: 0.13 }), L = N.U.uLa.value; export const { carica, casa } = N;
export function vivo() { let nati = 0, luce = 0, colpo = 0; L.set(0, 0, 0); return { via() { nati = luce = colpo = 0; L.set(0, 0, 0); },
  suono(nome) { if (nome === 'nato') { nati++; colpo = 1; } },
  tick(t, dt, T) { colpo *= Math.exp(-dt * 1.3); luce += (Math.min(5, nati) * 0.17 - luce) * (1 - Math.exp(-dt * 1.4)); const k = luce * (1 + 0.10 * Math.sin(T * 0.9)) + 0.42 * colpo; L.set(1.06 * k, 0.94 * k, 0.86 * k); } }; }
