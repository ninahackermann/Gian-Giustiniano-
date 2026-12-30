// How many pictures a second. What tires the eye is not a low number but an uneven one: sixty that every now and then become forty are worse than thirty that never miss.
// So the game keeps a steady step, the fastest this phone can hold: when the pictures begin to come late, first the smallest far things go and then a little sharpness; if that is not enough
// one picture every two beats of the screen, always the same, with all the beauty back. Later it tries again, and each time it did not work it waits longer.
import { renderer, GFX, isMobile } from './core.js';

const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), RISP = GFX === 'risparmio';
// what is given up, from the first step to the last: how early the far things go (0, 1, 2), how much sharpness is left. Before PIENO: sharper than usual, for the strongest phones
const GRADI = [[0, 1.34], [0, 1.17], [0, 1], [1, 1], [1, 0.87], [2, 0.78], [2, 0.67], [2, 0.56]], PIENO = 2, FINE60 = 5, FINE30 = 7;
const SCHERMI = [1000 / 60, 1000 / 75, 1000 / 90, 1000 / 120, 1000 / 144, 1000 / 165];

export class Passo {
  constructor({ rapido = 10.5, applica = () => { }, nit = g => GRADI[g][1] } = {}) { Object.assign(this, { rapido, applica, nit, base: 1000 / 60, tempo: 1000 / 60, grado: PIENO, attesa: 15000, quando: 0, calma: 1500, bene: 0, prova: null, salta: 0, raf: -1, ultimo: -1e9, n: 0, tardi: 0, corti: [], svelto: true }); this.tempo = this.primo(); }
  primo() { return Math.ceil(this.rapido / this.base - 0.05) * this.base; } // the fastest step on this screen
  lento() { return Math.ceil(29 / this.base - 0.05) * this.base; } // the slowest one: about thirty
  // a beat of the screen: is there a picture to draw?
  batte(now) {
    const g = now - this.raf; this.raf = now; if (g > 250 || g < 0) { this.ultimo = now; this.vuota(); this.salta = 4; return true; } // it has been away
    this.corti.push(g); if (this.corti.length >= 90) this.schermo();
    const d = now - this.ultimo; if (d < this.tempo - this.base * 0.4) return false; this.ultimo = now; this.dt = d;
    if (this.salta > 0) this.salta--; else if (d < 110) { this.n++; if (d > this.tempo + this.base * 0.6) this.tardi++; if (this.n >= 40 || this.prova && this.n >= 12 && this.tardi > this.n * 0.45) this.giudica(now); }
    return true; }
  vuota() { this.n = this.tardi = 0; }
  // how fast this screen beats: the short times that come back again and again
  schermo() { const c = this.corti.sort((a, b) => a - b)[18]; this.corti = []; this.svelto = c < this.tempo * 0.75 || this.tempo < 25; let b = SCHERMI[0]; if (c < 15.3) for (const q of SCHERMI) if (Math.abs(q - c) < Math.abs(b - c)) b = q; if (b === this.base) return; const v = this.tempo; this.base = b; this.tempo = v > 25 ? this.lento() : this.primo(); this.vuota(); }
  // they are off: what was sharper than usual keeps a margin
  parte() { if (this.prova) { [this.tempo, this.grado] = this.prova; this.prova = null; } const g = this.grado < PIENO ? this.grado + 1 : this.grado; this.metti(this.tempo, g); this.applica(GRADI[g][0], this.nit(g)); this.bene = 0; }
  metti(tempo, grado) { this.tempo = tempo; if (grado !== this.grado) { this.grado = grado; this.applica(GRADI[grado][0], this.nit(grado)); this.salta = 5; } this.vuota(); }
  vale(g) { return GRADI[g][0] + ' ' + this.nit(g).toFixed(2); } // (on some screens two steps are the same thing)
  giudica(now) { const r = this.tardi / this.n; this.vuota();
    if (r > 0.12) { this.bene = 0; this.quando = now; if (this.prova) { const [t, g] = this.prova; if (this.grado < PIENO) this.calma = Math.min(300000, this.calma * 5); else this.attesa = Math.min(150000, this.attesa * 2.2); this.prova = null; this.metti(t, g); return; } // the attempt did not work: back as it was
      const ultimo = this.tempo >= this.lento() - 0.1, fine = ultimo ? FINE30 : FINE60; let g = this.grado; for (let k = r > 0.5 ? 2 : 1; k > 0 && g < fine; k--) { const v = this.vale(g); do g++; while (g < fine && this.vale(g) === v); }
      if (g !== this.grado && this.vale(g) !== this.vale(this.grado)) this.metti(this.tempo, g); else if (!ultimo) this.metti(this.tempo + this.base, PIENO); }
    else if (r <= 0.03) { this.bene++; if (this.prova) { if (this.bene >= 4) { this.prova = null; this.quando = now; this.attesa = Math.max(15000, this.attesa / 1.5); } return; }
      let t = this.tempo, g = this.grado; const cima = t <= this.primo() + 0.1, sopra = this.fermo ? 0 : PIENO; /* sharper than usual only while nobody is racing */ if (this.bene < 4 || now - this.quando < (cima && g <= PIENO ? this.calma : this.attesa)) return;
      if (g > PIENO || g > sopra && cima) { const v = this.vale(g); do g--; while (g > sopra && this.vale(g) === v); if (this.vale(g) === v) return; } else if (!cima && this.svelto) { t -= this.base; g = 4; } else return;
      this.prova = [this.tempo, this.grado]; this.bene = 0; this.metti(t, g); }
    else this.bene = Math.max(0, this.bene - 1); }
}

const PR0 = renderer.getPixelRatio(), GIU = RISP ? 0.75 : 1, SU = Math.min(devicePixelRatio, GFX === 'hd' ? isMobile ? 2.2 : 2.5 : RISP ? 1 : 2), nitido = g => clamp(PR0 * GRADI[g][1], Math.min(GIU, PR0), Math.max(PR0, SU));
export const cura = { lontano: 0 }; // how early the small far things go: 0, 1, 2 (game.js, vista.js)
const passo = new Passo({ rapido: RISP ? 29 : 10.5, nit: nitido, applica: (l, pr) => { cura.lontano = GFX === 'hd' ? 0 : l; if (Math.abs(renderer.getPixelRatio() - pr) > 0.02) renderer.setPixelRatio(pr); } });
// what this phone could hold last time is where it starts from
const NOTA = 'pulli_passo'; try { const q = JSON.parse(localStorage.getItem(NOTA) || 'null'); if (q && q.g === GFX && Date.now() - q.t < 3 * 864e5) { if (q.lento) passo.tempo = passo.lento(); passo.grado = clamp(q.grado | 0, 0, FINE30); passo.applica(GRADI[passo.grado][0], nitido(passo.grado)); } } catch { /* it starts from the best */ }
export function passoSalva() { try { const [t, g] = passo.prova || [passo.tempo, passo.grado]; localStorage.setItem(NOTA, JSON.stringify({ g: GFX, grado: g, lento: t > 25, t: Date.now() })); } catch { /* never mind */ } }

// ---------- "Misura fluidità": while you race it writes down how long every picture took and where; at the end the numbers are there to be read (they stay on this phone) ----------
export const misura = { on: localStorage.getItem('pulli_misura') === '1', L: [], cpu: 0, n: 0 };
export function misuraCambia() { misura.on = !misura.on; localStorage.setItem('pulli_misura', misura.on ? '1' : '0'); }
export const misuraVia = () => { misura.L = []; misura.cpu = misura.n = 0; misura.da = 0; };

// at every beat of the screen: true = draw a picture. corre: they are racing; s: where
let t0 = 0, correva = false; const fatto = () => { misura.cpu += performance.now() - t0; misura.n++; };
export function battuta(now, corre, s) { passo.fermo = !corre; if (corre && !correva) passo.parte(); correva = corre; if (!passo.batte(now)) return false; if (misura.on && corre) { if (misura.da && passo.dt < 1000) misura.L.push([s, passo.dt]); misura.da = 1; t0 = performance.now(); Promise.resolve().then(fatto); } return true; }
export const passoOra = () => ({ tempo: +passo.tempo.toFixed(1), base: +passo.base.toFixed(1), grado: passo.grado, prova: !!passo.prova, pr: +renderer.getPixelRatio().toFixed(2), lontano: cura.lontano });

// the numbers of a race: pictures a second on the whole, in the worst second, and the places where it slowed down
export function misuraConti() { const L = misura.L; if (L.length < 200) return null; let t = 0; for (const q of L) t += q[1]; const T = []; let a = 0, somma = 0; for (let i = 0; i < L.length; i++) { somma += L[i][1]; while (somma > 1000) { T.push([(i - a + 1) / somma * 1000, L[a][0]]); somma -= L[a++][1]; } } T.sort((x, y) => x[0] - y[0]);
  const P = []; for (const [f, s] of T) { if (P.length >= 3 || f > 0.8 * L.length / t * 1000) break; if (P.every(q => Math.abs(q.s - s) > 160)) P.push({ s: Math.round(s), f: Math.round(f) }); }
  const B = L.filter(q => q[1] > 80).map(q => ({ s: Math.round(q[0]), ms: Math.round(q[1]) })).sort((x, y) => y.ms - x.ms).slice(0, 3);
  return { media: Math.round(L.length / t * 1000), minimo: Math.round(T[0]?.[0] || 0), posti: P, blocchi: B, quanti: L.filter(q => q[1] > 80).length, cpu: +(misura.cpu / Math.max(1, misura.n)).toFixed(1), ...passoOra(), schermo: Math.round(1000 / passo.base), punti: devicePixelRatio }; }
