// The hand on the glass and the weight of the kart.
// The kart goes where the finger goes: as far as the finger, at once, and when the finger stops the kart stops. Two centimetres of thumb are more than half of a side of the road, always the
// same, wherever the thumb is: so one can aim at an ear of millet, a feather, a box. Under it there are tyres that grip, and what is not a decision does not move them:
// - a thumb at rest is held by a few millimetres of play, so its trembling changes nothing. Past them there is the friction of the start to win; from there on the kart follows
//   the finger to the millimetre, also when it slides slowly, until the thumb rests again;
// - a thumb that RUBS, quick strokes left and right of a centimetre or two, does not want to go anywhere: the strokes heat the tyres, the drift starts and its sparks come sooner,
//   while the kart keeps its line as if on rails. Only what goes well beyond the strokes is a real move.
// How the two are told apart: whoever corrects the way stops for an instant, looks, and then comes back; whoever rubs turns round in a few hundredths of a second, without ever stopping.
// The numbers were chosen with thousands of races of simulated players, who see late, tremble, correct in jerks or without a pause, and rub unevenly.
import { clamp, lerp, sstep } from './core.js';

// ---------- the finger (60 px are about a centimetre) ----------
const GIOCO = 8.5,        // play of the wheel around a thumb at rest, px
  FERMO = 9, RIPOSA = 0.24, // a thumb that has stayed within so many px for so long (s) is at rest again
  RITORNO = 8,            // how far back from the end of a stroke makes a turn, px
  CORSA_MIN = 20,         // the shortest stroke that counts as rubbing, px
  TEMPO = 0.60,           // the longest time for a stroke, s
  GIRA = 0.085,           // the longest time spent at the end of a stroke by a thumb that rubs, s
  OLTRE = 26,             // how far beyond its strokes a rubbing finger must go to be believed, px
  PASSO = 45;             // how quickly the move reaches the line, 1/s
// p: the finger. a: where it rested (while it moves: the finger itself; while it rubs: the middle of its strokes). quanto: how long it has been on the glass, s. passo: how much it has moved the line in this step, px; resto: what has still to reach it; dato: what the present move has given so far
// n: quick strokes in a row; k: is it rubbing, 0|1; colpo: length of the stroke that has just ended, or 0; primo: which way the first one went; mezzo: how long the strokes are; lo, hi: between which places they go
export const mano = {}, m = mano;
export function appoggia(x) { Object.assign(m, { x, p: x, a: x, v: 0, w: x, q: 0, qs: 0, mosso: false, passo: 0, resto: 0, dato: 0, da: x, prima: x, fine: x, verso: 0, primo: 0, t: 0, n: 0, k: 0, colpo: 0, mezzo: 0.16, lo: x, hi: x, spinta: 0, quanto: 0 }); }
appoggia(0);
export function posa() { m.a = m.p; m.passo = m.resto = m.dato = 0; } // whatever has been done so far has nothing to do with the line that begins now
export function stacca(x) { return m.k ? 0 : m.mosso ? m.resto + x - m.p : Math.abs(x - m.a) > GIOCO * 1.4 ? x - m.a : 0; } // the finger leaves the glass: a flick is a move too, this is what was left of it
export function leggi(dt, x) {
  m.colpo = m.passo = 0; if (dt <= 0) return m.x; m.t += dt; m.quanto += dt;
  const p0 = m.p; m.p += (x - m.p) * (1 - Math.exp(-dt * 40)); const p = m.p, dp = p - p0; m.v = lerp(m.v, dp / dt, 1 - Math.exp(-dt * 18));
  // ---- the strokes ----
  if (!m.verso) { if (Math.abs(p - m.da) > RITORNO) { m.verso = m.primo = Math.sign(p - m.da); m.fine = p; m.t = m.qs = 0; } }
  else if ((p - m.fine) * m.verso > 0) { if ((p - m.fine) * m.verso > 45 * dt) m.qs = 0; else m.qs += dt; m.fine = p; }
  else { m.qs += dt;
    if ((m.fine - p) * m.verso > RITORNO) { const c = Math.abs(m.fine - m.da);
      if (c > CORSA_MIN && m.t < TEMPO && m.qs < GIRA + 0.03) { m.n++; m.colpo = c; m.mezzo = clamp(lerp(m.mezzo, m.t * (m.n < 2 ? 1.2 : 1), m.n < 2 ? 1 : 0.4), 0.07, 0.40); } else { m.n = 0; m.dato = 0; m.primo = -m.verso; }
      m.prima = m.da; m.da = m.fine; m.fine = p; m.verso = -m.verso; m.t = m.qs = 0; if (m.k) { m.lo = Math.min(m.da, m.prima); m.hi = Math.max(m.da, m.prima); m.a = (m.lo + m.hi) / 2; } } }
  if (m.n && (m.t > Math.max(0.2, 1.6 * m.mezzo) || m.qs > GIRA + 0.05)) m.n = 0; // no more strokes: the finger has stopped, or goes somewhere
  // ---- at rest: the tyres hold it again ----
  if (Math.abs(p - m.w) > FERMO) { m.w = p; m.q = 0; } else m.q += dt;
  if (m.q > RIPOSA) { if (m.mosso) { m.mosso = false; m.a = p; } m.verso = m.n = 0; m.da = m.prima = m.fine = p; m.dato = 0; }
  // ---- is it rubbing? known as soon as the first stroke comes back: then it was not a move after all, and what had been believed of it is given back ----
  const sfrega = m.n > 1 || m.n === 1 && Math.abs(p - m.da) > 0.45 * Math.abs(m.da - m.prima);
  if (sfrega && !m.k) { m.passo = -m.dato; m.dato = m.resto = 0; m.k = 1; const o = m.prima - (m.da - m.prima) * 1.15; m.lo = Math.min(m.da, o); m.hi = Math.max(m.da, o); m.a = m.prima; } // the first stroke may be only half of one: as much room on the other side
  if (!sfrega && m.k) { m.k = 0; m.mosso = false; m.a = p; m.dato = 0; }
  // ---- what it means ----
  if (m.k) { const o = p > m.hi + OLTRE ? p - m.hi - OLTRE : p < m.lo - OLTRE ? p - m.lo + OLTRE : 0; if (o) { m.resto += o; if (o > 0) m.hi += o; else m.lo += o; } }
  else if (m.mosso) { m.resto += dp; m.a = p; }
  else { const e = p - m.a; if (Math.abs(e) > GIOCO) { m.mosso = true; m.resto += e; m.a = p; } else m.a += e * (1 - Math.exp(-dt * 0.8)); } // a few millimetres only change where the thumb rests
  if (m.resto) { const d = m.resto * (1 - Math.exp(-dt * PASSO)); m.resto -= d; m.passo += d; m.dato += d; }
  m.spinta = m.spinta * Math.exp(-dt * 4.5) + m.passo; if (Math.abs(m.spinta) < 0.5) m.spinta = 0;
  return m.x = p;
}

// ---------- the line: the finger moves it, and the kart goes there ----------
const METRI = [4.4, 5.8],     // metres of road for a centimetre and a half of finger: a short move, a long one
  DERAPA = 0.92,              // and how much of it while drifting
  LATO = [10.6, 10.4], FUORI = 0.94, // top sideways speed (m/s), driving and drifting, and how much of it out of the bend
  TIENE = [23, 24],           // how quickly that speed can change (m/s2)
  PRIMA = 0.28, SALE = [0.03, 0.20], // the friction of the start: how much of that there is at once, and between which times it all comes
  CALMA = 5.2, PRONTO = 19,   // how it settles on the line
  INERZIA = 0.13;             // seconds the kart needs to straighten up: a new line starts from where it is already going
export const linea = { c: 0, u: 0, uP: 0, uvP: 0, vuole: 0, tira: 0, via: 0, sc: 0, tc: 0 }, d = linea; // vuole: how far the kart still has to go, -1..1 (+ = left): the nose leans that way before the path does. tira: how the finger is pulling right now: only the front wheels and the arms of the driver answer it. via: how long the present move is, px; sc, tc: which way it is going, and since when
// a new line from where the kart is; spinta: metres to go over at once (+ = left)
export function fissa(st, spinta = 0) { d.c = m.a; d.u = st.u + (st.uv || 0) * INERZIA + spinta; d.uP = st.u; d.uvP = st.uv || 0; d.via = d.sc = d.tc = 0; }

// one step of the sideways motion. o: { dito: led by the finger (else keys), W: width of the screen, R: sweep of the thumb in px, tasto: -1|0|1, HW: half road, curva: outward push of the bend in m/s, manual, presa: grip 0..1 (ice), passo: px the finger has moved the line since the last step }
export function deriva(dt, st, o) {
  if (dt <= 0) return; const { HW, R } = o, vk = clamp(st.v / 15, 0, 1), forte = o.manual ? 1.3 : 1, tiene = o.presa ?? 1, dir = st.dDir || 0, dr = st.drift ? 1 : 0, corsa = clamp(st.v / 38, 1, 1.4); // corsa: in a turbo it goes across faster too, with the same angle to the road
  if (Math.abs(st.u - d.uP) > 0.25) d.u += st.u - d.uP; if (Math.abs(st.uv - d.uvP) > 1.5) d.u = st.u + st.uv * INERZIA; // something else moved the kart: the line goes with it
  { const q = o.passo; if (q * d.via < 0) d.via = 0; d.via += q; d.via *= Math.exp(-dt * (q ? 0.3 : 3)); d.u -= q / R * lerp(METRI[0], METRI[1], sstep(0.2, 1.1, Math.abs(d.via) / R)) * (o.manual ? 0.55 : dr ? DERAPA : 1); } // by hand the finger held out does the rest
  if (o.tasto) d.u = st.u + (o.tasto * dir > 0 ? 8.5 : -5.5) * dir * INERZIA;
  else if (o.dito) {
    // by hand, a finger held out keeps pulling (past the end of its way the start goes with it); otherwise only when it has come to the edge of the glass and has no room left
    const p = d.c - m.a, a = Math.abs(p), sg = o.manual ? Math.sign(p) : m.p < o.W / 2 ? 1 : -1, k = o.manual ? Math.pow(clamp((a - 16) / (R - 16), 0, 1), 1.2) * 8 : m.k ? 0 : sstep(30, 12, Math.min(m.p, o.W - m.p)) * 6;
    if (a > 1.3 * R) d.c = m.a + Math.sign(p) * 1.3 * R; d.u += sg * k * (!dir || sg === dir ? 1 : 0.65) * vk * dt;
  }
  d.tira = o.dito ? lerp(d.tira, clamp((m.a - m.p - (m.k ? 0 : m.v * 0.05)) / R * 1.6, -1, 1), 1 - Math.exp(-dt * 22)) : d.tira * Math.exp(-dt * 12);
  d.u = clamp(d.u + o.curva * dt, -HW, HW);
  const A = TIENE[dr] * corsa * forte * (st.air ? 0.6 : 1) * lerp(0.42, 1, tiene), P = PRONTO * lerp(0.2, 1, tiene), L = LATO[dr] * corsa * forte, n = Math.max(1, Math.ceil(dt / 0.009)), h = dt / n; let u = st.u, w = st.uv;
  { const e = d.u - u, sg = Math.abs(e) > 0.25 ? Math.sign(e) : 0; if (sg !== d.sc) { d.sc = sg; d.tc = 0; } else d.tc += dt; } const presto = lerp(PRIMA, 1, sstep(SALE[0], SALE[1], d.tc)); // the friction to win at the start; then it goes by itself
  for (let i = 0; i < n; i++) { const e = d.u - u, a = Math.abs(e), v = Math.min(a * CALMA * forte, Math.sqrt(1.3 * A * a), L * (!dir || e * dir > 0 ? 1 : FUORI)) * Math.sign(e) * vk, q = (v - w) * P, B = q * w < 0 ? A * 1.15 : A * presto; w += clamp(q, -B, B) * h; u += w * h; } // straightening up is always at full grip
  d.vuole = clamp((d.u - u) / 1.5, -1, 1); st.uv = w; st.giro = clamp(w * dir / 8, -0.7, 1); d.uvP = w; d.uP = u;
}
// does the hand ask for a drift? a rubbing thumb does, at once (the way of the next bend, or of its first stroke); and so does a firm, quick push to one side: -1, 0, 1 (+ = left). curva: which way the road is about to bend
export const chiede = (R, curva = 0) => m.k ? curva || -m.primo || 1 : m.quanto > 0.14 && Math.abs(m.spinta) > 0.5 * R ? -Math.sign(m.spinta) : 0; // (a flick, there and gone, only changes lane)
