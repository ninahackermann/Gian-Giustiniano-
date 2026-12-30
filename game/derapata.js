// The hand on the glass and the weight of the kart.
// The finger does not carry the kart along: it turns the wheel of something heavy, on tyres that grip. A thumb that trembles, gets tired or
// slides very slowly changes nothing. A thumb that RUBS, quick strokes left and right, does not want to go anywhere either: the kart keeps its
// line and the strokes heat the tyres instead, so that the drift and its sparks come sooner. A firm move takes the kart over to a new line,
// where it stays: it leans, slides across and settles, without ever following the finger step by step.
// The numbers were chosen by trying thousands of simulated thumbs, that tremble, see late, correct in jerks and rub.
import { clamp, lerp, sstep } from './core.js';

// ---------- the finger, cleaned (6 px are about a millimetre) ----------
const GIOCO = 10,       // play of the wheel, px
  RITORNO = 10,         // how far back from the end of a stroke makes a turn, px
  CORSA_MIN = 28,       // the shortest stroke that counts as rubbing, px
  TEMPO = 0.5,          // the longest time for a stroke, s
  RIPOSO = 0.28;        // without moving for so long the finger is at rest, s
// x: where the finger wants to go. da, prima: the last two ends; fine: the end of the stroke under way; n: strokes in a row; k: how much it is rubbing; colpo: length of the stroke that has just ended, or 0
export const mano = { x: 0, a: 0, da: 0, prima: 0, fine: 0, verso: 0, primo: 0, t: 0, q: 0, n: 0, k: 0, colpo: 0 }, m = mano;
export function appoggia(x) { m.x = m.a = m.da = m.prima = m.fine = x; m.verso = m.primo = m.t = m.q = m.n = m.k = m.colpo = 0; }
export function leggi(dt, x) {
  const e = x - m.a; if (Math.abs(e) > GIOCO) m.a += e - Math.sign(e) * GIOCO; const p = m.a; m.colpo = 0; m.t += dt; m.q += dt;
  if (!m.verso) { if (Math.abs(p - m.da) > RITORNO) { m.verso = m.primo = Math.sign(p - m.da); m.fine = p; m.t = m.q = 0; } }
  else if ((p - m.fine) * m.verso > 0) { m.fine = p; m.q = 0; }
  else if ((m.fine - p) * m.verso > RITORNO) { const c = Math.abs(m.fine - m.da); if (c > CORSA_MIN && m.t < TEMPO) { m.n++; m.colpo = c; } else { m.n = 0; m.primo = -m.verso; } m.prima = m.da; m.da = m.fine; m.fine = p; m.verso = -m.verso; m.t = m.q = 0; }
  else if (m.q > RIPOSO) { m.verso = m.n = 0; m.da = m.prima = m.fine = p; }
  if (m.t > TEMPO) m.n = 0;
  const lon = m.verso < 0 ? Math.min(m.prima, m.fine) : Math.max(m.prima, m.fine), oltre = Math.abs(p - (m.prima + m.da) / 2) > 0.5 * Math.abs(m.prima - m.da) + 30; // well past the ends of the strokes it is a real move again
  m.k += ((oltre || !m.n ? 0 : m.n > 1 ? 1 : 0.45) - m.k) * (1 - Math.exp(-dt * (m.n ? 25 : 6)));
  return m.x = p + ((lon + m.da) / 2 - p) * m.k;
}

// ---------- the drift: the finger moves the line that the kart holds ----------
const CORSA = 3.2,              // metres sideways for a full sweep of the thumb (about a centimetre and a half)
  GUINZAGLIO = 0.95,            // metres that the line can be ahead of where the kart would stop: a finger that darts away for some centimetres does not drag the kart along, the tyres hold; one that goes over with purpose does
  LATO = 5.2, FUORI = 0.88,     // top sideways speed into the bend (m/s), and how much of it out of the bend
  TIENE = 8.5, SLITTA = 11,     // how quickly that speed can change (m/s2): while the tyres still hold, once they slide
  CALMA = 4.3, PRONTO = 12,     // how it settles on the line
  INERZIA = 0.22;               // seconds the kart needs to straighten up: a new line starts from where it is already going
export const linea = { x: 0, c: 0, u: 0, uP: 0, uvP: 0, vuole: 0 }, d = linea; // vuole: how much the finger is asking for now, -1..1 (+ = left): nose and front wheels answer it at once, the path follows with its weight
// takes the finger where it is now as the resting place; spinta: metres to go over at once (+ = left)
export function fissa(st, spinta = 0) { d.x = d.c = m.x; d.u = st.u + (st.uv || 0) * INERZIA + spinta; d.uP = st.u; d.uvP = st.uv || 0; }

// one step of the sideways motion. o: { dito: led by the finger (else keys), W: width of the screen, R: sweep of the thumb in px, tasto: -1|0|1, HW: half road, curva: outward push of the bend in m/s, manual }
export function deriva(dt, st, o) {
  if (dt <= 0) return; const { HW, R } = o, vk = clamp(st.v / 15, 0, 1), forte = o.manual ? 1.4 : 1;
  if (Math.abs(st.u - d.uP) > 0.25) d.u += st.u - d.uP; if (Math.abs(st.uv - d.uvP) > 1.5) d.u = st.u + st.uv * INERZIA; // something else moved the kart: the line goes with it
  if (o.tasto) d.u = st.u + (o.tasto * st.dDir > 0 ? 8.5 : -5.5) * st.dDir * INERZIA;
  else if (o.dito) {
    d.u -= (m.x - d.x) * CORSA / R; d.x = m.x; const fermo = st.u + st.uv * INERZIA; d.u = clamp(d.u, fermo - GUINZAGLIO, fermo + GUINZAGLIO);
    // by hand, a finger held out keeps pulling (past the end of its way the start goes with it); otherwise only when it has come to the edge of the glass and has no room left
    const p = d.c - m.x, a = Math.abs(p), sg = o.manual ? Math.sign(p) : m.x < o.W / 2 ? 1 : -1, k = o.manual ? Math.pow(clamp((a - 16) / (R - 16), 0, 1), 1.2) * 8 : sstep(22, 10, Math.min(m.x, o.W - m.x)) * 2.6;
    if (a > 1.3 * R) d.c = m.x + Math.sign(p) * 1.3 * R; d.u += sg * k * (sg === st.dDir ? 1 : 0.65) * vk * dt;
  }
  d.u = clamp(d.u + o.curva * dt, -HW, HW);
  const A = lerp(TIENE, SLITTA, st.presa) * forte * (st.air ? 0.5 : 1), n = Math.max(1, Math.ceil(dt / 0.009)), h = dt / n; let u = st.u, w = st.uv;
  for (let i = 0; i < n; i++) { const e = d.u - u, a = Math.abs(e), v = Math.min(a * CALMA * forte, Math.sqrt(1.1 * A * a), LATO * forte * (e * st.dDir > 0 ? 1 : FUORI)) * Math.sign(e) * vk; w += clamp((v - w) * PRONTO, -A, A) * h; u += w * h; }
  d.vuole = clamp((d.u - u) / GUINZAGLIO, -1, 1); st.uv = w; st.giro = clamp(w * st.dDir / LATO, -0.7, 1); d.uvP = w; d.uP = u;
}
