// The hand on the glass and the weight of the kart.
// The finger is the steering wheel. Held to one side it takes the kart to that side for as long as it stays there, the further the quicker; brought back it straightens it up. The kart has a weight:
// it answers at once, but it cannot be thrown about, so a finger that sweeps quickly to and fro only warms the tyres (the sparks come sooner) while the kart holds its line.
// THE DRIFT. The first push of the finger starts it, and chooses its side: straight away, fast or slow, whatever the road does. That side stays for as long as the finger is on the glass: the finger takes the
// kart across, to both sides, but the kart never looks to the other one. Lifting the finger gives the turbo, and the next push chooses again. (The player: "the drift must follow the direction you give it at the
// beginning", "if I keep my finger down it does not matter whether I am moving it right and left: the car must move, but the way it faces must stay that one", "it is the finger that decides where to go".)
// Where the wheel stands straight is under the thumb where it touches the glass; then it goes slowly after it: a thumb never comes back to the same place twice.
import { clamp, lerp, sstep } from './core.js';

// ---------- the finger (60 px are about a centimetre) ----------
const GIOCO = 7,            // play of the wheel, px: a thumb that trembles changes nothing
  PIENA = 0.74, MOLLE = 1.15, // how far out the wheel is turned all the way (part of R, the sweep of a thumb), and how much softer its first millimetres are
  AVANTI = 0.11,            // s: the wheel already knows where a thumb on the move is going: the kart comes back as soon as the thumb does
  OLTRE = 10,               // px: further out than that, the middle comes along
  LASCIA = [4.2, 3],             // s: how slowly the middle goes after a thumb that moves, and after one that stays where it is
  TORNA = 10, RESTA = [0.2, 0.7], RESO = 0.5, // px it has to come back, after so long (s) out there, and how much of the way the middle goes to where it was
  MEZZO = 0.40,             // s: and how quickly it goes to the middle of the strokes of a thumb that sweeps
  SPONDA = 0.30,            // s: the kart is already at the edge of the road: to push on is no use, and the way back is ready
  FERMO = 9, RIPOSA = 0.22, // a thumb that has stayed within so many px for so long (s) is at rest: what it does next is a new move
  RITORNO = 8, CORSA_MIN = 18, TEMPO = 0.9, // a stroke ends when the thumb turns back by so many px; the shortest that counts, px; the longest time for it, s
  LESTO = [0.58, 0.30], TENUTA = 0.42, // strokes as quick as this (s) are a sweep: the wheel then turns only this much of it
  VIA = [0.205, 0.18], SVELTO = [90, 300]; // the push that starts a drift (part of R): slow, quick; what slow and quick are, px/s
// p: the finger. c: where the wheel stands straight (a: the same, for the stick of the flights). s: how far the wheel is turned, -1..1 (+ = left). w, q: where it is staying, and since when
// da, fine, verso, t: where the present stroke began, how far it has gone, which way, for how long; n: quick strokes in a row; colpo: length of the stroke that has just ended, or 0; mezzo: how long the strokes are, s; cen: the middle of them
// k: how much it is sweeping, 0..1. quanto: how long it has been on the glass. scelto: the side of the drift of this touch, 0 = none yet. i: where it was laid. parte, fuori, cima: on which side of the middle it is, since when, how far it has been. coda: what is left of a flick once the finger has gone. sponda: the kart is at the edge it is being pushed to
export const mano = {}, m = mano;
export function appoggia(x) { Object.assign(m, { x, p: x, c: x, a: x, s: 0, v: 0, w: x, q: 0, da: x, fine: x, verso: 0, t: 0, qs: 0, n: 0, colpo: 0, mezzo: 0.5, cen: x, cc: x, k: 0, quanto: 0, scelto: 0, coda: 0, sponda: false, parte: 0, fuori: 0, cima: x, i: x }); }
appoggia(0);
export function posa(casa = null) { m.c = m.a = casa === null ? m.p : casa; m.da = m.fine = m.cen = m.cc = m.p; m.verso = m.n = m.k = 0; m.t = m.qs = 0; } // the wheels are on the road again: the stick of the flight becomes the steering wheel, with the same middle
export function stacca() { m.coda = m.quanto < 0.32 ? m.s : 0; m.s = m.k = m.n = 0; m.colpo = 0; } // the finger leaves the glass: a flick is a move too
export function leggi(dt, x, R = 97.5, W = 390) {
  m.colpo = 0; if (dt <= 0) return m.x; m.t += dt; m.quanto += dt; const F = PIENA * R;
  const p0 = m.p; m.p += (x - m.p) * (1 - Math.exp(-dt * 45)); const p = m.p; m.v = lerp(m.v, (p - p0) / dt, 1 - Math.exp(-dt * 18));
  // ---- the strokes ----
  if (!m.verso) { if (Math.abs(p - m.da) > RITORNO) { m.verso = Math.sign(p - m.da); m.fine = p; m.t = m.qs = 0; } }
  else if ((p - m.fine) * m.verso > 0) { if ((p - m.fine) * m.verso > 45 * dt) m.qs = 0; else m.qs += dt; m.fine = p; }
  else { m.qs += dt;
    if ((m.fine - p) * m.verso > RITORNO) { const c = Math.abs(m.fine - m.da), z = (m.fine + m.da) / 2;
      if (c > CORSA_MIN && m.t < TEMPO) { m.colpo = c; m.n++; m.mezzo = m.n < 2 ? m.t : lerp(m.mezzo, m.t, 0.5); m.cen = m.n < 2 ? z : (z + m.cc) / 2; m.cc = z; } else m.n = 0;
      m.da = m.fine; m.fine = p; m.verso = -m.verso; m.t = m.qs = 0; } }
  if (m.t > Math.max(0.5, 2.2 * m.mezzo)) m.n = 0; // no more strokes: it is going somewhere
  // ---- it has stayed out to one side for a while, and now it comes back: the kart comes back with it, from there ----
  { const o = p - m.c, g = Math.sign(o); if (Math.abs(o) > GIOCO) { if (g !== m.parte) { m.parte = g; m.fuori = 0; m.cima = p; } m.fuori += dt; if ((p - m.cima) * g > 0) m.cima = p; else if ((m.cima - p) * g > TORNA && m.k < 0.3) { m.c += RESO * sstep(RESTA[0], RESTA[1], m.fuori) * (m.cima - m.c); m.cima = p; m.fuori = 0; } } else m.fuori = 0; }
  // ---- at rest ----
  if (Math.abs(p - m.w) > FERMO) { m.w = p; m.q = 0; } else m.q += dt;
  const fermo = m.q > RIPOSA; if (fermo) { m.n = m.verso = 0; m.da = m.w; m.fine = p; }
  m.k += ((m.n > 1 ? sstep(LESTO[0], LESTO[1], m.mezzo) : 0) - m.k) * (1 - Math.exp(-dt * 12));
  // ---- where the wheel stands straight ----
  { const o = p - m.c, g = Math.sign(o); if (Math.abs(o) > F + OLTRE) m.c = p - g * (F + OLTRE); else if (m.k > 0.5) m.c += (m.cen - m.c) * (1 - Math.exp(-dt / MEZZO)); else if (Math.abs(o) > GIOCO) m.c += (o - g * GIOCO) * (1 - Math.exp(-dt / (m.sponda ? SPONDA : LASCIA[fermo ? 1 : 0]))); m.a = m.c; }
  // ---- how far it is turned ----
  const e = p + m.v * AVANTI * (1 - m.k) - m.c, r = Math.min(p, W - p); let s = -Math.sign(e) * Math.pow(clamp((Math.abs(e) - GIOCO) / (F - GIOCO), 0, 1), MOLLE);
  const bordo = p < W / 2 ? 1 : -1; if (r < 30 && m.k < 0.5 && (m.i - p) * bordo > 14) { const g = bordo; s = g * Math.max(s * g, 0.6 * sstep(30, 12, r)); } // at the rim of the glass there is no room left: it keeps pulling
  m.s = s * lerp(1, TENUTA, m.k); return m.x = p;
}

// ---------- the kart: it has a weight ----------
const LARGO = [10.6, 10.6, 9.2], // top sideways speed (m/s): driving; drifting, towards the side it faces; and away from it
  PRONTO = [9, 6, 9.5],       // how quickly it answers, 1/s: driving; a drift that begins, with the friction to win; a drift that slides
  FORZA = [33, 25, 42],       // and how much its way across can change, m/s2
  SCIVOLA = [0.04, 0.34],     // s: when the tyres give
  ORLO = 24;                  // m/s2: how it straightens up along the edge of the road
export const linea = { vuole: 0, tira: 0 }, d = linea; // how far the wheel is turned, -1..1 (+ = left): vuole for the nose, tira (at once) for the front wheels and the arms of the driver

// one step of the sideways motion. o: { dito: led by the finger (else keys), tasto: -1|0|1, HW: half road, curva: what the road and the wind add, m/s, manual, presa: grip 0..1 (ice) }
export function deriva(dt, st, o) {
  if (dt <= 0) return; const { HW } = o, vk = clamp(st.v / 15, 0, 1), corsa = clamp(st.v / 38, 1, 1.4), tiene = o.presa ?? 1, dir = st.dDir || 0; // corsa: in a turbo it goes across faster too, with the same angle to the road
  let s = o.dito ? m.s : o.tasto ? o.tasto * 0.9 : m.coda; if (!o.dito) { m.coda *= Math.exp(-dt / 0.15); if (Math.abs(m.coda) < 0.02) m.coda = 0; }
  d.tira = lerp(d.tira, s, 1 - Math.exp(-dt * 24)); d.vuole = lerp(d.vuole, s, 1 - Math.exp(-dt * 13));
  const g = st.drift ? sstep(SCIVOLA[0], SCIVOLA[1], st.driftT) : 0, P = (st.drift ? lerp(PRONTO[1], PRONTO[2], g) : PRONTO[0]) * lerp(0.2, 1, tiene), A = (st.drift ? lerp(FORZA[1], FORZA[2], g) : FORZA[0]) * corsa * (o.manual ? 1.3 : 1) * (st.air ? 0.85 : 1) * lerp(0.42, 1, tiene);
  const L = (st.drift ? s * dir >= 0 ? LARGO[1] : LARGO[2] : LARGO[0]) * corsa * (o.manual ? 1.3 : 1), n = Math.max(1, Math.ceil(dt / 0.009)), h = dt / n; let u = st.u, w = st.uv;
  for (let i = 0; i < n; i++) { let v = s * L * vk + o.curva; if (v * u > 0) { const M = Math.sqrt(2 * ORLO * Math.max(0, HW - 0.12 - Math.abs(u))); v = clamp(v, -M, M); } w += clamp((v - w) * P, -A, A) * h; if (w * u > 0) { const M = Math.sqrt(2 * ORLO * 1.5 * Math.max(0, HW - Math.abs(u))) + 0.05; w = clamp(w, -M, M); } u += w * h; }
  m.sponda = o.dito && Math.abs(u) > HW - 0.7 && s * u > 0;
  st.uv = w; st.giro = clamp(w * dir / 8, -1, 1);
}

// ---------- the drift: when it starts, and how the kart stands ----------
// freddo: for how long it has not been drifting, s; su: the finger is going up or down the glass (it is using an item). Returns -1, 0, 1 (+ = left). The first push decides. This touch keeps its side: after a blow or a flight the drift goes on to the same one
export function chiede(R, freddo = 9, su = false) {
  if (m.scelto) return freddo > 0.2 ? m.scelto : 0; if (su) return 0;
  const c = m.p - m.da; return Math.abs(c) > lerp(VIA[0], VIA[1], sstep(SVELTO[0], SVELTO[1], Math.abs(m.v))) * R ? -Math.sign(c) : 0; }
// how far the nose is turned, rad (+ = left), from the way the kart is going. What counts is how it is SEEN: always well turned to its side, whatever the bend does and wherever the view looks (vista: how far the eye is turned from
// the way the kart is going). The finger turns it in or opens it up, never to the other side
const POSA = [0.42, 0.62, 0.76], MINIMO = 0.26, MASSIMO = 1.15; // on the screen: the finger pulls away, rests, pulls in; and never less, never more than this from the road
export const muso = (st, vista = 0) => { const D = st.dDir, g = clamp(d.vuole * D, -1, 1); return D * clamp((g > 0 ? lerp(POSA[1], POSA[2], g) : lerp(POSA[1], POSA[0], -g)) + vista * D, MINIMO, MASSIMO); };
// the way the kart is going, across the road
export const prua = st => Math.atan2(st.uv, Math.max(st.v, 4));
