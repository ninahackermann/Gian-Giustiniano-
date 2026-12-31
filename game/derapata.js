// The hand on the glass and the weight of the kart.
// Two laws.
// Where the finger goes the kart goes. As far as the finger, to the same side, at once; when the finger stops the kart stops: one can aim at an ear of millet, a feather, a box.
// Two centimetres of thumb are more than half of a side of the road, wherever the thumb is. The kart never goes the other way.
// While the finger goes to and fro the kart HOLDS. A thumb that oscillates, fast or slow, short or long, evenly or not, does not want to go anywhere: the line stays in the middle of its
// strokes and the strokes heat the tyres (sparks come sooner). If the middle of the strokes moves, the kart moves with it; if the thumb goes well out of them, the kart is with the thumb
// again; if it stops, the kart stays where it was holding. A thumb at rest has a few millimetres of play, so its trembling changes nothing.
// The side of a drift is chosen by the push that starts it, and it stays the same for as long as the finger is on the glass, whatever the finger and the road do. The finger still takes the
// kart across, to both sides, but the way it faces does not change: it turns in more when the finger pulls that way, less when it pulls away, and never looks to the other side. To drift the
// other way one lifts the finger, which gives the turbo, and pushes again. (The player: "if I keep my finger down it does not matter whether I am moving it right and left: the car must
// move, but the way it faces must stay that one".)
// The numbers were chosen with thousands of races of simulated players, who see late, tremble, correct in jerks or without a pause, wind up before a turn, and rub unevenly.
import { clamp, lerp, sstep } from './core.js';

// ---------- the finger (60 px are about a centimetre) ----------
const GIOCO = 8.5,        // play of the wheel around a thumb at rest, px
  FERMO = 9, RIPOSA = 0.24, // a thumb that has stayed within so many px for so long (s) is at rest again
  RITORNO = 8,            // how far back from the end of a stroke makes a turn, px
  CORSA_MIN = 20,         // the shortest stroke that counts as rubbing, px
  TEMPO = 0.90,           // the longest time for a stroke, s
  ATTESA = 0.42,          // a thumb that was rubbing gets a little longer before it is called at rest, s
  GIRA = 0.30,            // the longest time spent at the end of a stroke by a thumb that rubs, s
  UGUALI = [0.45, 2.2],   // strokes in a row are more or less alike: a correction is much shorter than the move before it
  MARGINE = [6, 0.15],    // how much further than its strokes (px, and part of a stroke) a thumb that rubs may go without moving the kart
  RITORNA = 0.6,          // how much of the first way back the kart does not follow: it may be the beginning of a rub
  PASSO = 45,             // how quickly the move reaches the line, 1/s
  MEMORIA = 4.5;          // how quickly a push is forgotten, 1/s
// p: the finger. a: where it rested (while it moves: the finger itself). quanto: how long it has been on the glass, s. passo: how much it has moved the line in this step, px; resto: what has still to reach it
// n: quick strokes in a row; k: is it rubbing, 0|1; colpo: length of the stroke that has just ended, or 0; mezzo: how long the strokes are. slancio: how hard it has been pushed to one side lately, px (+ = right); ferma: for how long it has been still, s
// casa: under the wings the finger is a stick: when the wheels touch the road again it may go back to the middle of that stick (casa) without moving the kart. scelto: the side of the drift this touch has begun, 0 = none yet; primo: which way its first stroke went (+ = left)
export const mano = {}, m = mano;
export function appoggia(x) { Object.assign(m, { x, p: x, a: x, v: 0, w: x, q: 0, qs: 0, mosso: false, passo: 0, resto: 0, da: x, fine: x, verso: 0, t: 0, n: 0, k: 0, colpo: 0, mezzo: 0.16, slancio: 0, ferma: 0, quanto: 0, casa: null, casaT: 0, scelto: 0, primo: 0, c1: 0, tipo: 0, cen: x, cc: x, mez: 0, fuori: 0, r: 0, e: 0 }); }
appoggia(0);
export function posa(casa = null) { m.a = m.p; m.passo = m.resto = m.e = m.r = 0; m.casa = casa !== null && Math.abs(casa - m.p) > 14 ? casa : null; m.casaT = 0; } // whatever has been done so far has nothing to do with the line that begins now
export function stacca(x) { return m.casa !== null ? 0 : m.mosso ? m.resto + (m.k ? 0 : x - m.p - m.e) : Math.abs(x - m.a) > GIOCO * 1.4 ? x - m.a : 0; } // the finger leaves the glass: a flick is a move too, this is what was left of it
const fermo = () => { if (m.n > 1) m.e = m.r = 0; m.n = m.tipo = 0; }; // a thumb that has rubbed and stops leaves the kart where it was holding
export function leggi(dt, x) {
  m.colpo = m.passo = 0; if (dt <= 0) return m.x; m.t += dt; m.quanto += dt;
  const p0 = m.p; m.p += (x - m.p) * (1 - Math.exp(-dt * 40)); const p = m.p, dp = p - p0; m.v = lerp(m.v, dp / dt, 1 - Math.exp(-dt * 18)); m.ferma = Math.abs(m.v) < 75 ? m.ferma + dt : 0; m.slancio = m.slancio * Math.exp(-dt * MEMORIA) + dp;
  // ---- the strokes: they are only counted ----
  if (!m.verso) { if (Math.abs(p - m.da) > RITORNO) { m.verso = Math.sign(p - m.da); m.fine = p; m.t = m.qs = 0; } }
  else if ((p - m.fine) * m.verso > 0) { if ((p - m.fine) * m.verso > 45 * dt) m.qs = 0; else m.qs += dt; m.fine = p; }
  else { m.qs += dt;
    if ((m.fine - p) * m.verso > RITORNO) { const c = Math.abs(m.fine - m.da);
      if (c > CORSA_MIN && m.t < TEMPO && m.qs < GIRA) { m.colpo = c; m.primo ||= -m.verso;
        if (m.tipo && c > 1.7 * m.tipo) { m.n = 2; m.mez = m.tipo / 2; m.cen = m.cc = m.fine - m.verso * m.mez; } // a long one among others all alike: the thumb has gone somewhere else, and rubs there
        else { const z = (m.fine + m.da) / 2; if (m.n && c > UGUALI[0] * m.c1 && c < UGUALI[1] * m.c1) { m.n++; const q = (z + m.cc) / 2 - m.cen; if (Math.abs(q) > GIOCO) m.cen += q - Math.sign(q) * GIOCO; m.mez = Math.max(c / 2, (m.mez + c / 2) / 2); m.tipo = m.tipo ? lerp(m.tipo, c, 0.4) : (c + m.c1) / 2; } else { m.n = 1; m.cen = z; m.mez = c / 2; m.tipo = 0; } m.cc = z; }
        m.c1 = c; m.mezzo = clamp(lerp(m.mezzo, m.t * (m.n < 2 ? 1.2 : 1), m.n < 2 ? 1 : 0.4), 0.07, 0.40); } else m.n = m.tipo = 0; m.fuori = 0;
      m.da = m.fine; m.fine = p; m.verso = -m.verso; m.t = m.qs = 0; } }
  if (m.qs > GIRA + 0.02) fermo(); else if (m.t > Math.max(0.5, 2.2 * m.mezzo)) m.n = m.tipo = 0; // no more strokes: the finger has stopped, or goes somewhere
  if (m.n) { const o = p - m.cen, g = MARGINE[0] + 2 * MARGINE[1] * m.mez, f = Math.abs(o) - m.mez - g; // out of its strokes: it goes somewhere, and the kart with it
    if (f > 0) { if (m.n < 2 || f > m.mez) m.n = 0; else { m.fuori = Math.max(m.fuori, f); m.cen = p - Math.sign(o) * (m.mez + g * (1 - sstep(0, 16, m.fuori))); } } }
  m.k = m.n > 1 ? 1 : 0;
  // ---- at rest: the tyres hold it again ----
  if (Math.abs(p - m.w) > FERMO) { m.w = p; m.q = 0; } else m.q += dt;
  if (m.q > (m.n > 1 ? ATTESA : RIPOSA)) { if (m.q > ATTESA || !m.n) { fermo(); m.verso = 0; m.da = m.fine = p; } if (m.mosso && !m.n) { m.mosso = false; m.a = p; } if (m.casaT > 0.3) m.casa = null; }
  // ---- what it means ----
  let dq = dp; if (m.casa !== null) { m.casaT += dt; const o = m.casa - p0; if (m.casaT > 1.4) m.casa = null; else if (dp * o > 0) { if (Math.abs(dp) < Math.abs(o)) dq = 0; else { dq = dp - o; m.casa = null; } if (!dq) m.a = p; } }
  if (m.mosso || dq !== dp) { m.resto += dq; m.a = p; m.mosso ||= dq !== 0; }
  else { const e = p - m.a; if (Math.abs(e) > GIOCO) { m.mosso = true; m.resto += e; m.a = p; } else m.a += e * (1 - Math.exp(-dt * 0.8)); } // a few millimetres only change where the thumb rests
  // ---- the hold: while it rubs the line stays in the middle of the strokes ----
  { const t = m.n > 1 ? 1 : m.n && m.q < RIPOSA ? RITORNA * sstep(0.25, 0.6, Math.abs(p - m.da) / (2 * m.mez)) : 0; m.r += (t - m.r) * (1 - Math.exp(-dt * 30)); const e = m.r < 0.004 ? 0 : m.r * (m.cen - p); m.resto += e - m.e; m.e = e; }
  if (m.resto) { const d = m.resto * (1 - Math.exp(-dt * PASSO)); m.resto -= d; m.passo += d; }
  return m.x = p;
}

// ---------- the line: the finger moves it, and the kart goes there ----------
const METRI = [4.4, 5.8],     // metres of road for a centimetre and a half of finger: a short move, a long one
  DERAPA = 0.92,              // and how much of it while drifting
  LATO = [10.6, 10.4], FUORI = 0.94, // top sideways speed (m/s), driving and drifting, and how much of it out of the bend
  TIENE = [23, 24],           // how quickly that speed can change (m/s2)
  FRENA = 1.5,                // and how much more when it has to turn back
  PRIMA = 0.18, SALE = [0.05, 0.24], // the friction of the start: how much of that there is at once, and between which times it all comes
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
  d.tira = o.dito ? lerp(d.tira, clamp((m.k ? m.cen - m.p : m.a - m.p - m.v * 0.05) / R * 1.6, -1, 1), 1 - Math.exp(-dt * 22)) : d.tira * Math.exp(-dt * 12);
  d.u = clamp(d.u + o.curva * dt, -HW, HW);
  const A = TIENE[dr] * corsa * forte * (st.air ? 0.6 : 1) * lerp(0.42, 1, tiene), P = PRONTO * lerp(0.2, 1, tiene), L = LATO[dr] * corsa * forte, n = Math.max(1, Math.ceil(dt / 0.009)), h = dt / n; let u = st.u, w = st.uv;
  { const e = d.u - u, sg = Math.abs(e) > 0.25 ? Math.sign(e) : 0; if (sg !== d.sc) { d.sc = sg; d.tc = 0; } else d.tc += dt; } const presto = lerp(PRIMA, 1, sstep(SALE[0], SALE[1], d.tc)); // the friction to win at the start; then it goes by itself
  for (let i = 0; i < n; i++) { const e = d.u - u, a = Math.abs(e), v = Math.min(a * CALMA * forte, Math.sqrt(1.3 * A * a), L * (!dir || e * dir > 0 ? 1 : FUORI)) * Math.sign(e) * vk, q = (v - w) * P, B = q * w < 0 ? A * (e * w < 0 ? FRENA : 1.15) : A * presto; w += clamp(q, -B, B) * h; u += w * h; } // straightening up is always at full grip
  d.vuole = clamp((d.u - u) / 1.5, -1, 1); st.uv = w; st.giro = clamp(w * dir / 8, -1, 1); d.uvP = w; d.uP = u;
}

// ---------- the drift: when it starts, and to which side ----------
// curva: how the road bends in the next instants, 1/m (+ = left); poi: which way the next bend goes. A firm push starts the drift to its own side, always: easily into the bend, with a longer push on a straight (a
// short one only changes lane), with a very long one against the bend. A thumb that rubs starts it too: into the bend, this one or the next. Whoever was drifting a moment
// ago (freddo, s) with this same touch, and was hit or was in the air, goes on to the same side. Returns -1, 0, 1 (+ = left)
const CURVA = 0.004, // below this the road is straight (radius 250 m)
  DRITTO = 0.27, PIEGA = 0.43, CONTRO = 0.21, // how far the nose turns on a straight, in a bend, and in a bend that goes the other way, rad
  SEGUE = 0.12; // how much of the way across is still seen in the nose when the kart slides away from the side it is facing
export function chiede(R, curva = 0, poi = 0, freddo = 9) {
  if (m.quanto < 0.12) return 0; const lato = -Math.sign(m.slancio), via = Math.abs(m.slancio), c = Math.abs(curva) > CURVA ? Math.sign(curva) : 0;
  if (m.scelto && freddo < 1.2) return m.n > 1 || via > 0.35 * R ? m.scelto : 0;
  if (m.n > 2) return c || Math.sign(poi) || m.primo || 1; return via > (c === lato ? 0.42 : c ? 0.95 : 0.64) * R ? lato : 0; }
// how far the nose is turned from the road, rad (+ = left): a lot into a bend, less on a straight and in a bend that goes the other way (the kick of the start is always seen). The finger turns it in or opens it up, never to the other side
export const muso = (st, curva) => { const D = st.dDir, g = clamp(0.5 * st.giro + 0.6 * d.vuole * D + 0.35 * d.tira * D, -1, 1), a = Math.max(lerp(lerp(DRITTO, CONTRO, sstep(0.0015, 0.0075, -curva * D)), PIEGA, sstep(0.0015, 0.0075, curva * D)), 0.38 * Math.exp(-st.driftT * 2.4)); return D * a * (1 + g * (g > 0 ? 0.26 : 0.36)); };
// and the way across, which turns the whole kart where it is going: in a drift only towards the side it faces; when the finger takes it to the other side it slides there without looking
export const prua = st => { const a = Math.atan2(st.uv, Math.max(st.v, 4)); return st.drift && a * st.dDir < 0 ? a * SEGUE : a; };
