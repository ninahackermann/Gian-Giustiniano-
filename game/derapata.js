// The hand on the glass and the weight of the kart.
// The finger does not carry the kart along: it turns the wheel of something heavy, on tyres that grip. What counts is what the hand MEANS.
// A thumb that trembles, gets tired or slides very slowly changes nothing. A thumb that RUBS, quick strokes left and right of a centimetre or two,
// does not want to go anywhere: the strokes heat the tyres, the drift starts at once and its sparks come sooner, while the kart keeps its line as if on
// rails. A longer move, one that goes over and STAYS there, is a decision: the kart leans, goes across to the new line and settles on it.
// How the two are told apart: whoever rubs keeps crossing the place where the hand rests, whoever steers remains on one side of it. So the hand is
// believed little by little, the longer it stays on one side; and while it is rubbing it must stay there longer than one of its own strokes.
// The numbers were chosen by trying thousands of simulated thumbs, that tremble, see late, correct in jerks, rub unevenly and wander.
import { clamp, lerp, sstep } from './core.js';

// ---------- the finger (60 px are about a centimetre) ----------
const GIOCO = 7,          // play of the wheel, px: a trembling thumb stays inside it
  RITORNO = 9,            // how far back from the end of a stroke makes a turn, px
  CORSA_MIN = 20,         // the shortest stroke that counts as rubbing, px
  TEMPO = 0.42,           // the longest time for a stroke, s
  SOSTA = 0.13,           // a finger that rests for so long at the end of a stroke is not rubbing: it has arrived somewhere
  CREDE = [0.035, 0.15],  // how long the finger must stay on one side to be believed: from when, and when fully (s)
  PASSO = 13;             // how quickly what is believed reaches the kart, 1/s
// p: the finger without its trembling. a: where the hand rests, as far as it has been believed. passo: how much was believed in this step, px (it moves the line).
// n: quick strokes in a row; k: how much it is rubbing, 0..1; colpo: length of the stroke that has just ended, or 0; primo: which way the first one went; mezzo, ampio: how long and how wide the strokes are
export const mano = { x: 0, p: 0, a: 0, passo: 0, lato: 0, ts: 0, dato: 0, da: 0, prima: 0, fine: 0, verso: 0, primo: 0, t: 0, q: 0, n: 0, k: 0, colpo: 0, mezzo: 0.16, ampio: 80, spinta: 0 }, m = mano;
export function appoggia(x) { m.x = m.p = m.a = m.da = m.prima = m.fine = x; m.passo = m.lato = m.ts = m.dato = m.verso = m.primo = m.t = m.q = m.n = m.k = m.colpo = m.spinta = 0; m.mezzo = 0.16; m.ampio = 80; }
export function leggi(dt, x) {
  m.colpo = m.passo = 0; if (dt <= 0) return m.x;
  { const e = x - m.p; if (Math.abs(e) > GIOCO) m.p += e - Math.sign(e) * GIOCO; } const p = m.p; m.t += dt;
  // ---- the strokes ----
  let gira = false;
  if (!m.verso) { if (Math.abs(p - m.da) > RITORNO) { m.verso = m.primo = Math.sign(p - m.da); m.fine = p; m.t = m.q = 0; } }
  else if ((p - m.fine) * m.verso > 0) { if ((p - m.fine) * m.verso > 40 * dt) m.q = 0; else m.q += dt; m.fine = p; }
  else { m.q += dt;
    if ((m.fine - p) * m.verso > RITORNO) { const c = Math.abs(m.fine - m.da); gira = true;
      if (c > CORSA_MIN && m.t < TEMPO && m.q < SOSTA + 0.05) { m.n++; m.colpo = c; const w = m.n < 2 ? 1 : m.n < 4 ? 0.5 : 0.3; m.mezzo = clamp(lerp(m.mezzo, m.t * (m.n < 2 ? 1.3 : 1), w), 0.07, 0.34); m.ampio = lerp(m.ampio, c, w); } else { m.n = 0; m.primo = -m.verso; }
      m.prima = m.da; m.da = m.fine; m.fine = p; m.verso = -m.verso; m.t = m.q = 0; } }
  if (m.n && (m.t > Math.max(0.24, 1.9 * m.mezzo) || m.q > SOSTA + 0.05)) m.n = 0; // no more strokes: the finger has stopped, or goes somewhere
  if (!m.n && m.q > 0.3) { m.verso = 0; m.da = m.prima = m.fine = p; }
  // ---- how much it is rubbing: known as soon as the first stroke comes back ----
  const torna = m.n === 1 && Math.abs(p - m.da) > 0.55 * Math.abs(m.da - m.prima), sfrega = m.n > 1 || torna;
  if (sfrega && m.k < 0.5) { m.passo = -m.dato; m.dato = 0; m.a = m.n > 1 ? (m.da + m.prima) / 2 : (m.da + p) / 2; m.k = 1; m.lato = m.ts = 0; } // it was not a move after all: what had been believed of the first stroke is given back, and the hand rests in the middle of its strokes
  m.k = sfrega ? 1 : m.k * Math.exp(-dt * (m.n ? 0 : 5));
  // ---- what it means ----
  const D = p - m.a, a = Math.abs(D), sg = a > 4 ? Math.sign(D) : 0; if (sg !== m.lato) { m.lato = sg; m.ts = 0; if (!m.k) m.dato = 0; } else m.ts += dt;
  let c = sstep(lerp(CREDE[0], 1.15 * m.mezzo, m.k), lerp(CREDE[1], 2.0 * m.mezzo, m.k), m.ts);
  if (m.k > 0.5) c = Math.max(c, sstep(1.1, 1.7, a / m.ampio) * sstep(0.04, 0.09, m.ts)); // well beyond its strokes it is a real move, even in the middle of the rubbing
  if (sg) { let d = D * (1 - Math.exp(-dt * PASSO * c)); m.a += d; if (a > 11 || m.k > 0.1 || m.spinta) { m.passo += d; m.dato += d; } } // a few millimetres only change where the hand rests
  if (a < 14 && m.k < 0.1) m.a += (p - m.a) * (1 - Math.exp(-dt * 0.7)); // a thumb that slides away slowly takes its resting place along
  m.spinta *= Math.exp(-dt * 4.5); if (Math.abs(m.spinta) < 0.5) m.spinta = 0; m.spinta += m.passo;
  return m.x = p;
}

// ---------- the line: what is believed of the finger moves it, and the kart goes there ----------
const METRI = [1.35, 2.9],      // metres of road for a centimetre and a half of finger: a short move, a long one: the longer and the more decided, the further it goes
  LATO = 8, FUORI = 0.94,     // top sideways speed into the bend (m/s), and how much of it out of the bend
  TIENE = 17, SLITTA = 20,      // how quickly that speed can change (m/s2): while the tyres still hold, once they slide
  CALMA = 4.8, PRONTO = 15,     // how it settles on the line
  INERZIA = 0.17;               // seconds the kart needs to straighten up: a new line starts from where it is already going
export const linea = { x: 0, c: 0, u: 0, uP: 0, uvP: 0, vuole: 0, tira: 0, via: 0 }, d = linea; // vuole: how far the kart still has to go, -1..1 (+ = left): the nose leans that way before the path does. tira: how the finger is pulling right now: only the front wheels and the arms of the driver answer it. via: how long the present move is, px
// takes the finger where it is now as the resting place; spinta: metres to go over at once (+ = left)
export function fissa(st, spinta = 0) { d.x = d.c = m.a; d.u = st.u + (st.uv || 0) * INERZIA + spinta; d.uP = st.u; d.uvP = st.uv || 0; d.via = 0; }

// one step of the sideways motion. o: { dito: led by the finger (else keys), W: width of the screen, R: sweep of the thumb in px, tasto: -1|0|1, HW: half road, curva: outward push of the bend in m/s, manual, presa: grip 0..1 (ice), passo: px believed of the finger since the last step }
export function deriva(dt, st, o) {
  if (dt <= 0) return; const { HW, R } = o, vk = clamp(st.v / 15, 0, 1), forte = o.manual ? 1.3 : 1, tiene = o.presa ?? 1, dir = st.dDir || 0;
  if (Math.abs(st.u - d.uP) > 0.25) d.u += st.u - d.uP; if (Math.abs(st.uv - d.uvP) > 1.5) d.u = st.u + st.uv * INERZIA; // something else moved the kart: the line goes with it
  { const q = o.passo; if (q * d.via < 0) d.via = 0; d.via += q; d.via *= Math.exp(-dt * (q ? 0.3 : 2.5)); d.u -= q / R * lerp(METRI[0], METRI[1], sstep(0.35, 1.5, Math.abs(d.via) / R)); d.x = m.a; }
  if (o.tasto) d.u = st.u + (o.tasto * dir > 0 ? 8.5 : -5.5) * dir * INERZIA;
  else if (o.dito) {
    // by hand, a finger held out keeps pulling (past the end of its way the start goes with it); otherwise only when it has come to the edge of the glass and has no room left
    const p = d.c - m.a, a = Math.abs(p), sg = o.manual ? Math.sign(p) : m.a < o.W / 2 ? 1 : -1, k = o.manual ? Math.pow(clamp((a - 16) / (R - 16), 0, 1), 1.2) * 8 : m.k > 0.3 ? 0 : sstep(22, 10, Math.min(m.a, o.W - m.a)) * 2.6;
    if (a > 1.3 * R) d.c = m.a + Math.sign(p) * 1.3 * R; d.u += sg * k * (!dir || sg === dir ? 1 : 0.65) * vk * dt;
  }
  d.tira = o.dito ? lerp(d.tira, clamp((m.a - m.p) / R * 1.6, -1, 1), 1 - Math.exp(-dt * 22)) : d.tira * Math.exp(-dt * 12);
  d.u = clamp(d.u + o.curva * dt, -HW, HW);
  const A = lerp(TIENE, SLITTA, st.presa) * forte * (st.air ? 0.5 : 1) * lerp(0.42, 1, tiene), P = PRONTO * lerp(0.2, 1, tiene), n = Math.max(1, Math.ceil(dt / 0.009)), h = dt / n; let u = st.u, w = st.uv;
  for (let i = 0; i < n; i++) { const e = d.u - u, a = Math.abs(e), v = Math.min(a * CALMA * forte, Math.sqrt(1.1 * A * a), LATO * forte * (!dir || e * dir > 0 ? 1 : FUORI)) * Math.sign(e) * vk; w += clamp((v - w) * P, -A, A) * h; u += w * h; }
  d.vuole = clamp((d.u - u) / 1.5, -1, 1); st.uv = w; st.giro = clamp(w * dir / LATO, -0.7, 1); d.uvP = w; d.uP = u;
}
// does the hand ask for a drift? a rubbing thumb does, at once (the way of the next bend, or of its first stroke); and so does a firm, quick push to one side: -1, 0, 1 (+ = left). curva: which way the road is about to bend
export const chiede = (R, curva = 0) => m.k > 0.5 ? curva || -m.primo || 1 : Math.abs(m.spinta) > 0.40 * R ? -Math.sign(m.spinta) : 0;
