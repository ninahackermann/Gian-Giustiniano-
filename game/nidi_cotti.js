// The nests baked in Blender that are only a shape, two pictures and a light that answers the chicks (nido_cotto.js holds their surface). One small piece here for each of them;
// shapes and pictures come with their course: art/blender/nido_<name>.py, baked by nidi_forno.py.
//   carica(), casa(): see nidi.js · vivo() what happens at every birth (famiglia.js calls it: via = from the beginning, suono = the sounds of the story, tick = every picture)
import { nidoCotto } from './nido_cotto.js';

const NIDI = {
  // a giant shell, open: the lower valve holds a nest of palm strips and down; the upper one stands behind the mother like a fan of mother-of-pearl, and lights up a little more
  // at every birth
  isola() { const N = nidoCotto('isola', { vento: 0.13 }), L = N.U.uLa.value; return { ...N, vivo() { let nati = 0, luce = 0, colpo = 0; const zero = () => { nati = luce = colpo = 0; L.set(0, 0, 0); }; zero(); return { via: zero,
    suono(nome) { if (nome === 'nato') { nati++; colpo = 1; } },
    tick(t, dt, T) { colpo *= Math.exp(-dt * 1.3); luce += (Math.min(5, nati) * 0.17 - luce) * (1 - Math.exp(-dt * 1.4)); const k = luce * (1 + 0.10 * Math.sin(T * 0.9)) + 0.42 * colpo; L.set(1.06 * k, 0.94 * k, 0.86 * k); } }; } }; },

  // frosted twigs under cushions of snow, and five great crystals of ice behind the mother. At every birth one of them lights up from inside; with five chicks all five are lit
  neve() { const N = nidoCotto('neve', { vento: 0 }), L = N.U.uLa.value, C = N.U.uCr.value, ORDINE = [2, 1, 3, 0, 4]; return { ...N, vivo() { let nati = 0; const luce = [0, 0, 0, 0, 0], lampo = [0, 0, 0, 0, 0], zero = () => { nati = 0; luce.fill(0); lampo.fill(0); C.fill(0.02); L.set(0, 0, 0); }; zero(); return { via: zero,
    suono(nome) { if (nome === 'nato' && nati < 5) lampo[ORDINE[nati++]] = 1; },
    tick(t, dt, T) { let s = 0; for (let i = 0; i < 5; i++) { const k = ORDINE.indexOf(i); lampo[i] *= Math.exp(-dt * 1.1); luce[i] += ((k < nati ? 1 : 0) - luce[i]) * (1 - Math.exp(-dt * 2.2)); C[i] = 0.02 + luce[i] * (1.10 + 0.12 * Math.sin(T * 0.8 + i * 1.3)) + 1.00 * lampo[i]; s += luce[i] * 0.15 + 0.35 * lampo[i]; } L.set(0.62 * s, 0.92 * s, 1.12 * s); } }; } }; },

  // a great clay bowl pierced with stars, like the lanterns of the desert. A warm light lives inside its wall: it comes out of the stars and draws them on the sand around, a
  // little stronger at every birth
  deserto() { const N = nidoCotto('deserto', { lampada: [0.50, 0.33, 0.16], vento: 0 }), L = N.U.uLa.value; return { ...N, vivo() { let nati = 0, luce = 0, colpo = 0; return { via() { nati = luce = colpo = 0; },
    suono(nome) { if (nome === 'nato') { nati++; colpo = 1; } },
    tick(t, dt, T) { colpo *= Math.exp(-dt * 1.2); luce += (Math.min(5, nati) - luce) * (1 - Math.exp(-dt * 1.4)); const k = (0.50 + 0.22 * luce) * (1 + 0.05 * Math.sin(T * 7.3) * Math.sin(T * 2.1)) + 0.60 * colpo; L.set(1.00 * k, 0.66 * k, 0.32 * k); } }; } }; },

  // threads of spun caramel on a great butter biscuit, and behind the mother a cage of caramel like those of the pastry cooks. At every birth a light runs from the threads of the
  // nest (first number), through its rim (second), up to the top of the cage (third); a little of it stays
  dolci() { const N = nidoCotto('dolci', { vento: 0 }), L = N.U.uLa.value, C = N.U.uCr.value; return { ...N, vivo() { let nati = 0, luce = 0, dopo = 9; const zero = () => { nati = luce = 0; dopo = 9; C.fill(0.10); L.set(0.10, 0.06, 0.02); }; zero(); return { via: zero,
    suono(nome) { if (nome === 'nato') { nati++; dopo = 0; } },
    tick(t, dt, T) { dopo += dt; luce += (Math.min(5, nati) * 0.085 - luce) * (1 - Math.exp(-dt * 1.5)); for (let i = 0; i < 3; i++) { const q = (dopo - 0.12 - i * 0.22) / (0.16 + 0.05 * i); C[i] = 0.10 + 0.03 * i + luce * (1 + 0.10 * Math.sin(T * 1.1 - i * 0.9)) + 0.62 * Math.exp(-q * q); } const k = 0.12 + 1.5 * luce + 0.8 * Math.exp(-dopo * 1.6); L.set(1.00 * k, 0.60 * k, 0.22 * k); } }; } }; },
}, fatti = {};
export const cotto = k => fatti[k] ||= NIDI[k]();
