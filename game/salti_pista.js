// The jumps made of the things of each course (the giant tortoises of the coast, the waves of the island, ...), beside the ready-made ones of salto.js.
// A module adds its own with aggiungi(name, length in metres, builder); the builder gets (group, items, metre, side, extras) and the table 'salti' of forme.js names them.
import { salti as pronti, LUNGHI } from './salto.js';
const PISTA = {}; export const aggiungi = (tipo, lungo, f) => { PISTA[tipo] = f; LUNGHI[tipo] = lungo; };
export function* salti(grp, items, tipo, s, v = 1) { if (PISTA[tipo]) yield* PISTA[tipo](grp, items, s, v, this); else yield* pronti(grp, items, tipo, s, v); }
