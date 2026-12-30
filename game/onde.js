// The waves of the island course. They are waves of the sea itself: world.js raises the water with the same shape that is written here (uOa: a point of the
// crest and the way the road goes; uOb: height, where along the crest it is highest, how long the side the kart climbs is, how steep the other side is).
// Two come towards the karts: one climbs them and leaps from the crest, further from where it is highest. The third, near the end, goes the same way as
// the karts: whoever climbs on its back is carried along at full speed, until it breaks on the beach.
import { worldAt, pathAt, clamp, lerp, sstep, trackNow } from './core.js';
import { aggiungi } from './salti_pista.js'; import { sbuffo } from './balene.js';

const ONDE = new Map(), tp = {}, LARGA = 6; let su = 0; // su: where the player is across the road
const cresta = (u, o) => o.k * o.H * (0.56 + 0.44 * Math.exp(-(((u - o.pk) / LARGA) ** 2))); // height along the crest
const nuova = (s0, q) => { let o = ONDE.get(s0); if (!o) ONDE.set(s0, o = { s0, k: 0, ...q }); Object.assign(o, { k: 0, stato: 0, t: 0, s: s0 + 45, sp: 0, pista: trackNow() }); return o; };
aggiungi('onda', 40, function* (grp, items, s0, v) { const o = nuova(s0, { H: 3.9, pk: v * 4.2, F: 11, B: 60 });
  items.push(o.it = { kind: 'ramp', tipo: 'onda', s: o.s - o.F, u: 0, L: o.F, H: 3.2, W: 30, o, get salto() { return 0.72 + 0.42 * Math.exp(-(((su - o.pk) / 4.5) ** 2)); }, prof: (z, T, x = 0) => cresta(x, o) * Math.pow(clamp(z / o.F, 0, 1), 1.7), vola: () => {} }); });
aggiungi('surf', 190, function* (grp, items, s0) { const o = nuova(s0, { H: 3.6, pk: 0, F: 17, B: 13, surf: true }); o.s = s0 + 40;
  items.push(o.it = { kind: 'ramp', tipo: 'surf', s: o.s - o.F, u: 0, L: o.F, H: 2.4, W: 30, o, salto: 1.2, prof: (z, T, x = 0) => cresta(x, o) * Math.pow(clamp(z / o.F, 0, 1), 1.35), sopra: () => { o.tocca = true; }, vola: () => {} }); });
export function ondeTick(dt, T, st, attivo, waterU, suoni) {
  const A = waterU.uOa.value, B = waterU.uOb.value; let n = 0; if (!attivo) { waterU.uOk.value = 0; return; } su = st.u;
  for (const o of ONDE.values()) { const da = o.s0 - st.s; if (o.stato === 9 || da > 175 || !o.it || o.pista !== trackNow()) continue; const v = Math.max(8, st.v || 0);
    if (!o.surf) { // towards the kart, so that they meet at s0
      if (o.stato === 0) { o.stato = 1; o.s = o.s0 + Math.max(0, da) * 0.30; suoni.arriva(0.6); } o.s -= Math.max(3.5, 0.30 * v) * dt; o.k += ((o.s - st.s < -26 ? 0 : 1) - o.k) * (1 - Math.exp(-dt * (o.s - st.s < -26 ? 1.6 : 1.9))); if (o.s - st.s < -70) o.stato = 9; }
    else { o.t += dt; if (o.stato === 0) { o.stato = 1; o.s = o.s0 + 40; suoni.arriva(0.9); }
      if (o.stato === 1) { o.k += (1 - o.k) * (1 - Math.exp(-dt * 1.6)); o.s += Math.min(13, 0.4 * v) * dt; if (o.tocca && st.s - (o.s - o.F) > 9.5 && !st.air) { o.stato = 2; o.t = 0; o.z = st.s - (o.s - o.F); suoni.surf(); } if (st.s > o.s + 40) o.stato = 4; }
      else if (o.stato === 2) { o.z += (13.4 + 0.7 * Math.sin(T * 2.1) - o.z) * (1 - Math.exp(-dt * 3)); o.s = st.s - o.z + o.F; o.sp = v; o.pk += (st.u - o.pk) * (1 - Math.exp(-dt * 1.3)); suoni.corre(dt); if (st.air) o.stato = 3; if (o.t > 4.6 || st.s > o.s0 + 172) { o.stato = 3; o.t = 0; } }
      else if (o.stato === 3) { o.sp *= Math.exp(-dt * 1.7); o.s += o.sp * 0.55 * dt; if (o.t > 0.7) o.stato = 4; } // it slows down and breaks: the kart goes over the crest and flies
      else { o.k *= Math.exp(-dt * 1.5); o.s += 5 * dt; if (o.k < 0.03) { o.k = 0; o.stato = 9; } } }
    o.it.s = o.s - o.F; if (n < 2 && o.k > 0.02) { const w = worldAt(o.s, 0), h = pathAt(o.s, tp).h; A[n].set(w.x, w.z, Math.sin(h), Math.cos(h)); B[n].set(o.H * o.k, o.pk, o.F, o.B); n++;
      if (Math.abs(o.s - st.s) < 130 && (o.sp2 = (o.sp2 || 0) - dt) < 0) { o.sp2 = 0.10; const u = o.pk + (Math.random() - 0.5) * 26, q = worldAt(o.s + 0.5, u); sbuffo(q.x, cresta(u, o) - 0.5, q.z, 0.9 + 0.9 * Math.random(), 0.65, 1.8); } } } // spray blown off the crest
  waterU.uOk.value = n; }
