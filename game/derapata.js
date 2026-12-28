// The drift led by a finger. The finger does not give the kart a sideways speed (every tremble of the thumb would shake it, and coming
// back in time would be a matter of luck): it moves the LINE that the kart holds, and the kart goes there with all its weight.
// The tyres grip like dry friction: a thumb that trembles, gets tired or slides very slowly changes nothing (about 3 mm of play, wherever
// the finger is); a firm move breaks the grip, the kart slides over to the new line and settles on it without swinging back.
// The side never changes: out of the bend the kart goes more slowly than into it, and its nose keeps looking inside.
import { clamp, lerp, sstep } from './core.js';

const FERMO = 21, SVELTO = 8.5, // play of the tyres in px (6 px are about a millimetre): with a slow finger, with a firm move
  CORSA = 7.8,                  // metres sideways for a full sweep of the thumb
  DENTRO = 9.5, FUORI = 6.2,    // top sideways speed, into the bend and out of it (m/s)
  TIENE = 12, SLITTA = 25,      // how quickly that speed can change (m/s2): while the tyres still hold, once they slide
  INERZIA = 0.26;               // seconds the kart needs to straighten up: a new line starts from where it is already going
export const linea = { f: 0, v: 0, n: 0, g: FERMO, c: 0, px: 0, u: 0, uP: 0, uvP: 0, mossa: 0, tratto: 0 }, d = linea;

// takes the finger where it is now as the resting place; spinta: metres to go over at once (+ = left)
export function fissa(x, st, spinta = 0) { d.f = d.n = d.c = d.px = x; d.v = 0; d.g = FERMO; d.mossa = 0; d.tratto = 0; d.u = st.u + (st.uv || 0) * INERZIA + spinta; d.uP = st.u; d.uvP = st.uv || 0; }

// how far the finger has really pushed the tyres since the last frame, in px (+ = left)
function dito(dt, x, sens) {
  d.v += ((x - d.px) / dt - d.v) * (1 - Math.exp(-dt / 0.07)); d.px = x; const sv = Math.abs(d.v); // a tremble goes back and forth: its mean speed is nothing
  d.f += (x - d.f) * (1 - Math.exp(-dt * 6.283 * (3 + 0.03 * sv))); // a still finger is smoothed a lot, a quick one hardly at all
  d.g += (lerp(FERMO, SVELTO, sstep(100, 330, sv)) * sens - d.g) * (1 - Math.exp(-dt * 14));
  const e = d.f - d.n; if (Math.abs(e) <= d.g) { d.n += e * (1 - Math.exp(-dt * 0.9)); return 0; } // it holds: the resting place creeps after the finger, so that tiredness never adds up
  const m = e - Math.sign(e) * d.g; d.n += m; d.tratto = m * d.tratto > 0 ? d.tratto + m : m;
  return -m * lerp(0.5, 1.22, sstep(4, 46, Math.abs(d.tratto))); // the longer the move, the more it counts: a small correction stays small
}

// one step of the sideways motion. o: { x: finger (null = keys), R: sweep of the thumb in px, sens, tasto: -1|0|1, HW: half road, curva: outward push of the bend in m/s, manual }
export function deriva(dt, st, o) {
  if (dt <= 0) return; const { HW, R } = o, vk = clamp(st.v / 15, 0, 1);
  if (Math.abs(st.u - d.uP) > 0.25) d.u += st.u - d.uP; if (Math.abs(st.uv - d.uvP) > 1.5) d.u = st.u + st.uv * INERZIA; // something else moved the kart: the line goes with it
  let tira = 0;
  if (o.tasto) { tira = o.tasto * st.dDir > 0 ? 8.5 * st.dDir : -5.5 * st.dDir; d.u = st.u + tira * INERZIA; }
  else if (o.x !== null) {
    const m = dito(dt, o.x, o.sens); d.mossa = Math.abs(m) / dt / R; d.u += m * CORSA / R;
    // held well out, the finger keeps pulling, slowly; past the end of its way the start goes with it, so that turning back answers at once
    const p = d.c - d.f, a = Math.abs(p), sg = Math.sign(p), k = o.manual ? Math.pow(clamp((a - FERMO) / (R - FERMO), 0, 1), 1.2) * 8 : clamp((a - 0.9 * R) / (0.35 * R), 0, 1) * 3.2;
    if (a > 1.3 * R) d.c = d.f + sg * 1.3 * R; d.u += sg * k * (sg === st.dDir ? 1 : 0.65) * vk * dt;
  }
  d.u = clamp(d.u + o.curva * dt, -HW, HW);
  const A = lerp(TIENE, SLITTA, st.presa) * (st.air ? 0.5 : 1), n = Math.max(1, Math.ceil(dt / 0.012)), h = dt / n; let u = st.u, w = st.uv;
  for (let i = 0; i < n; i++) { const e = d.u - u, a = Math.abs(e), v = Math.min(a * 3.6, Math.sqrt(1.1 * A * a), e * st.dDir > 0 ? DENTRO : FUORI) * Math.sign(e) * vk; w += clamp((v - w) * 13, -A, A) * h; u += w * h; }
  st.uv = w; st.giro = clamp(w * st.dDir / DENTRO, -0.7, 1); d.uvP = w; d.uP = u;
}
