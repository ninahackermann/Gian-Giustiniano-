// How many pictures a second. What tires the eye is not a low number but an uneven one: sixty that every now and then become forty are worse than thirty that never miss.
// So the game keeps a steady step, the fastest this phone can hold: when the pictures begin to come late, first the smallest far things go and then a little sharpness; if that is not enough
// one picture every two beats of the screen, always the same, with all the beauty back. Later it tries again, and each time it did not work it waits longer: at once only when it has seen
// that the graphics card is done with every picture a whole beat before it is needed.
import * as THREE from 'three';
import { renderer, GFX, isMobile } from './core.js';

const clamp = (x, a, b) => Math.max(a, Math.min(b, x)), RISP = GFX === 'risparmio';
// what is given up, from the first step to the last: how early the far things go (0, 1, 2), how much sharpness is left. Before PIENO: sharper than usual, for the strongest phones
const GRADI = [[0, 1.34], [0, 1.17], [0, 1], [1, 1], [1, 0.87], [2, 0.78], [2, 0.67], [2, 0.56]], PIENO = 2, FINE60 = 5, FINE30 = 7;
const SCHERMI = [1000 / 60, 1000 / 75, 1000 / 90, 1000 / 120, 1000 / 144, 1000 / 165];

export class Passo {
  constructor({ rapido = 10.5, applica = () => { }, nit = g => GRADI[g][1] } = {}) { Object.assign(this, { rapido, applica, nit, pronta: null, peso: () => 0, base: 1000 / 60, tempo: 1000 / 60, grado: PIENO, attesa: 20000, quando: 0, calma: 1500, bene: 0, comodo: 0, prova: null, salta: 0, raf: -1, ultimo: -1e9, n: 0, tardi: 0, presto: 0, visti: 0, chiesto: true, corti: [], svelto: true }); this.tempo = this.primo(); }
  primo() { return Math.ceil(this.rapido / this.base - 0.05) * this.base; } // the fastest step on this screen
  lento() { return Math.ceil(29 / this.base - 0.05) * this.base; } // the slowest one: about thirty
  // a beat of the screen: is there a picture to draw?
  batte(now) {
    const g = now - this.raf; this.raf = now; if (g > 250 || g < 0) { this.ultimo = now; this.vuota(); this.salta = 4; return true; } // it has been away
    this.corti.push(g); if (this.corti.length >= 90) this.schermo();
    const d = now - this.ultimo; if (d < this.tempo - this.base * 0.4) { if (!this.chiesto && this.pronta && d > this.tempo - this.base * 1.4) { this.chiesto = true; const p = this.pronta(); if (p !== null) { this.visti++; if (p) this.presto++; } } return false; } this.ultimo = now; this.dt = d; this.chiesto = false;
    if (this.salta > 0) this.salta--; else if (d < 110) { this.n++; if (d > this.tempo + this.base * 0.6) this.tardi++; if (this.n >= 40 || this.prova && this.n >= 12 && this.tardi > this.n * 0.45) this.giudica(now); }
    return true; }
  vuota() { this.n = this.tardi = this.presto = this.visti = 0; }
  // how fast this screen beats: the short times that come back again and again
  schermo() { const c = this.corti.sort((a, b) => a - b)[18]; this.corti = []; this.svelto = c < this.tempo * 0.75 || this.tempo < 25; let b = SCHERMI[0]; if (c < 15.3) for (const q of SCHERMI) if (Math.abs(q - c) < Math.abs(b - c)) b = q; if (b === this.base) return; const v = this.tempo; this.base = b; this.tempo = v > 25 ? this.lento() : this.primo(); this.vuota(); }
  // they are off: what was sharper than usual keeps a margin. ric: what the last race held: a menu that was slow because it was still loading does not count
  parte(ric = null) { if (this.prova) { [this.tempo, this.grado] = this.prova; this.prova = null; } if (ric && ric[0] < this.tempo - 0.1) [this.tempo, this.grado] = ric; const g = this.grado < PIENO ? this.grado + 1 : this.grado; this.metti(this.tempo, g); this.applica(GRADI[g][0], this.nit(g)); this.bene = this.comodo = this.salito = 0; this.attesa = 20000; return this.nit(g); }
  metti(tempo, grado) { this.tempo = tempo; if (grado !== this.grado) { this.grado = grado; this.applica(GRADI[grado][0], this.nit(grado)); this.salta = 5; } this.vuota(); }
  vale(g) { return GRADI[g][0] + ' ' + this.nit(g).toFixed(2); } // (on some screens two steps are the same thing)
  giudica(now) { const r = this.tardi / this.n; this.comodo = this.visti > 12 && this.presto >= this.visti * 0.97 && r <= 0.03 ? this.comodo + 1 : 0; this.vuota();
    if (r > 0.12) { this.bene = 0; if (this.salito && now - this.salito < 12000) this.attesa = Math.min(300000, this.attesa * 2.5); /* (it had just gone up again) */ this.salito = 0; this.quando = now; if (this.prova) { const [t, g] = this.prova; if (this.grado < PIENO) this.calma = Math.min(300000, this.calma * 5); else this.attesa = Math.min(300000, this.attesa * 2.5); this.prova = null; this.metti(t, g); return; } // the attempt did not work: back as it was
      const ultimo = this.tempo >= this.lento() - 0.1, fine = ultimo ? FINE30 : FINE60; if (!ultimo && this.peso() > this.tempo * 0.8) { this.metti(this.lento(), PIENO); return; } /* (it is the processor that is late: less sharpness would not help) */ let g = this.grado; for (let k = r > 0.5 ? 2 : 1; k > 0 && g < fine; k--) { const v = this.vale(g); do g++; while (g < fine && this.vale(g) === v); }
      if (g !== this.grado && this.vale(g) !== this.vale(this.grado)) this.metti(this.tempo, g); else if (!ultimo) this.metti(this.tempo + this.base, PIENO); }
    else if (r <= 0.03) { this.bene++; if (this.prova) { if (this.bene >= 4) { if (this.tempo < this.prova[0] - 0.1) this.salito = now; this.prova = null; this.quando = now; } return; }
      let t = this.tempo, g = this.grado; const cima = t <= this.primo() + 0.1, sopra = this.fermo ? 0 : PIENO; /* sharper than usual only while nobody is racing */ if (this.bene < 4 || now - this.quando < (cima && g <= PIENO ? this.calma : !cima && this.comodo >= 5 && this.attesa < 60000 ? 5000 : this.attesa)) return;
      if (g > PIENO || g > sopra && cima) { const v = this.vale(g); do g--; while (g > sopra && this.vale(g) === v); if (this.vale(g) === v) return; } else if (!cima && this.svelto) { t -= this.base; g = 4; } else return;
      this.prova = [this.tempo, this.grado]; this.bene = 0; this.metti(t, g); }
    else this.bene = Math.max(0, this.bene - 1); }
}

const PR0 = renderer.getPixelRatio(), GIU = RISP ? 0.75 : isMobile && innerWidth * innerHeight > 6e5 ? 0.72 : 1, /* (on a tablet the points of the page are many: it can go lower) */ SU = isMobile && innerWidth * innerHeight > 6e5 ? PR0 * 1.2 : Math.min(devicePixelRatio, GFX === 'hd' ? isMobile ? 2.2 : 2.5 : RISP ? 1 : 2), nitido = g => clamp(PR0 * GRADI[g][1], Math.min(GIU, PR0), Math.max(PR0, SU));
export const cura = { lontano: 0 }; // how early the small far things go: 0, 1, 2 (game.js, vista.js)
// To give the canvas another size stops the picture for three or six hundredths of a second. So it is done only in the menu: while they race the canvas keeps the size it has, the picture is drawn in its lower left corner
// and the page enlarges that corner to the whole window (the corner is taken one point smaller: at its edge there is the nothing around it)
const tela = renderer.domElement, veroPR = renderer.getPixelRatio.bind(renderer), veroSetPR = renderer.setPixelRatio.bind(renderer); let parte = 1, libero = true; renderer.getPixelRatio = () => veroPR() * parte;
// (the built-in points are measured in points of the canvas: here too they become smaller with the picture)
const quota = new THREE.Vector2(1, 1); quota.clone = () => quota; THREE.ShaderLib.points.uniforms.uQuota = { value: quota }; THREE.ShaderLib.points.vertexShader = 'uniform vec2 uQuota;\n' + THREE.ShaderLib.points.vertexShader.replace('gl_PointSize = size;', 'gl_PointSize = size * uQuota.x;');
export const usata = () => parte === 1 ? [tela.width, tela.height] : [Math.max(2, Math.round(tela.width * parte)), Math.max(2, Math.round(tela.height * parte))]; // how many points of the canvas the picture takes
export function riprendi() { const [w, h] = usata(), p = veroPR(); quota.set(parte, parte); if (parte === 1) { renderer.setViewport(0, 0, tela.width / p, tela.height / p); tela.style.transform = ''; } else { renderer.setViewport(0, 0, w / p, h / p); tela.style.transform = `scale(${tela.width / (w - 1)},${tela.height / (h - 1)})`; } } // (after a change of the window as well)
function nitida(pr, vera = libero) { if (vera) { parte = 1; if (Math.abs(veroPR() - pr) > 0.02) veroSetPR(pr); } else parte = Math.abs(1 - pr / veroPR()) < 0.02 ? 1 : Math.min(1, pr / veroPR()); riprendi(); }
renderer.setPixelRatio = pr => { nitida(pr, true); };
// a photograph takes the whole canvas, as sharp as it is asked for, and then everything goes back as it was
export function perFoto(pr, disegna, prendi) { const v = veroPR(), q = parte; parte = 1; veroSetPR(pr); riprendi(); disegna(); prendi(); veroSetPR(v); parte = q; riprendi(); disegna(); }
const passo = new Passo({ rapido: RISP ? 29 : 10.5, nit: nitido, applica: (l, pr) => { cura.lontano = GFX === 'hd' ? 0 : l; nitida(pr); } });
// is the last picture ready? (a mark in the queue of the graphics card, asked for a beat before the next picture is due); and how long the processor works on one
const gl = renderer.getContext(); let segnale = null, cpu = 0; passo.pronta = () => segnale ? gl.getSyncParameter(segnale, gl.SYNC_STATUS) === gl.SIGNALED : null; passo.peso = () => cpu;
// what this phone could hold last time is where it starts from
const NOTA = 'pulli_passo', tenuti = new Map(); let ricordo = [0, PIENO]; try { const q = JSON.parse(localStorage.getItem(NOTA) || 'null'); if (q && q.g === GFX && Date.now() - q.t < 3 * 864e5) { if (q.lento) passo.tempo = passo.lento(); passo.grado = clamp(q.grado | 0, 0, FINE30); passo.applica(GRADI[passo.grado][0], nitido(passo.grado)); ricordo = [q.lento ? 1 : 0, passo.grado]; } } catch { /* it starts from the best */ }
// (the step it held longest during the race, not the one of the last bend)
export function passoSalva() { let m = 0; for (const [k, v] of tenuti) if (v > m) { m = v; ricordo = [k >= 10 ? 1 : 0, k % 10]; } tenuti.clear(); try { localStorage.setItem(NOTA, JSON.stringify({ g: GFX, grado: ricordo[1], lento: !!ricordo[0], t: Date.now() })); } catch { /* never mind */ } }

// ---------- "Misura fluidità": while you race it writes down how long every picture took and where; at the end the numbers are there to be read (they stay on this phone) ----------
export const misura = { on: localStorage.getItem('pulli_misura') === '1', L: [], cpu: 0, n: 0, menu: 0, via: 0 }; try { performance.setResourceTimingBufferSize(1500); } catch { /* the first 250 will do */ }
export function misuraCambia() { misura.on = !misura.on; localStorage.setItem('pulli_misura', misura.on ? '1' : '0'); }
export const misuraVia = () => { misura.L = []; misura.cpu = misura.n = 0; misura.da = 0; misura.via = performance.now(); };
// what has come through the network: how big it all is, how much of it travelled this time and how fast, and how many files arrived while racing
export function reteConti() { let mb = 0, ora = 0, gara = 0; const I = []; for (const e of performance.getEntriesByType('resource')) { const q = e.transferSize || 0; mb += e.decodedBodySize || 0; ora += q; if (q > 2000) I.push([e.responseStart || e.startTime, e.responseEnd]); if (misura.via && e.responseEnd > misura.via) gara++; }
  I.sort((a, b) => a[0] - b[0]); let t = 0, f = 0; for (const [a, b] of I) { t += Math.max(0, b - Math.max(a, f)); f = Math.max(f, b); } return { mb: mb / 1e6, ora: ora / 1e6, mbit: t ? ora * 8 / t / 1e3 : 0, gara, menu: misura.menu }; }

// at every beat of the screen: true = draw a picture. corre: they are racing; s: where
let t0 = 0, corsa = false; const fatto = () => { const d = performance.now() - t0; cpu += (d - cpu) * 0.04; if (corsa) { misura.cpu += d; misura.n++; } if (segnale) { gl.deleteSync(segnale); segnale = null; } if (passo.tempo > passo.primo() + 0.1) segnale = gl.fenceSync(gl.SYNC_GPU_COMMANDS_COMPLETE, 0); };
export function battuta(now, corre, s, menu = !corre) { if (menu !== libero) { if (libero) { libero = false; passo.fermo = true; tenuti.clear(); const pr = passo.parte([ricordo[0] ? passo.lento() : passo.primo(), ricordo[1]]); nitida(Math.max(pr, nitido(PIENO)), true); nitida(pr); } else { libero = true; nitida(nitido(passo.grado)); } } /* the canvas for this race: as sharp as it may have to be */
  passo.fermo = menu; if (!passo.batte(now)) return false; corsa = corre; if (corre && passo.dt < 1000) { const k = (passo.tempo > 25 ? 10 : 0) + passo.grado; tenuti.set(k, (tenuti.get(k) || 0) + passo.dt); } if (misura.on && corre) { if (misura.da && passo.dt < 1000) misura.L.push([s, passo.dt]); misura.da = 1; } t0 = performance.now(); Promise.resolve().then(fatto); return true; }
export const battito = () => passo.base; // one beat of this screen, in milliseconds
export const passoOra = () => ({ tempo: +passo.tempo.toFixed(1), base: +passo.base.toFixed(1), grado: passo.grado, prova: !!passo.prova, pr: +renderer.getPixelRatio().toFixed(2), parte: +parte.toFixed(2), comodo: passo.comodo, attesa: Math.round(passo.attesa / 1000), lontano: cura.lontano });

// the numbers of a race: pictures a second on the whole, in the worst second, and the places where it slowed down
export function misuraConti() { const L = misura.L; if (L.length < 200) return null; let t = 0; for (const q of L) t += q[1]; const T = []; let a = 0, somma = 0; for (let i = 0; i < L.length; i++) { somma += L[i][1]; while (somma > 1000) { T.push([(i - a + 1) / somma * 1000, L[a][0]]); somma -= L[a++][1]; } } T.sort((x, y) => x[0] - y[0]);
  const P = []; for (const [f, s] of T) { if (P.length >= 3 || f > 0.8 * L.length / t * 1000) break; if (P.every(q => Math.abs(q.s - s) > 160)) P.push({ s: Math.round(s), f: Math.round(f) }); }
  const B = L.filter(q => q[1] > 80).map(q => ({ s: Math.round(q[0]), ms: Math.round(q[1]) })).sort((x, y) => y.ms - x.ms).slice(0, 3);
  return { media: Math.round(L.length / t * 1000), minimo: Math.round(T[0]?.[0] || 0), posti: P, blocchi: B, quanti: L.filter(q => q[1] > 80).length, cpu: +(misura.cpu / Math.max(1, misura.n)).toFixed(1), ...passoOra(), schermo: Math.round(1000 / passo.base), punti: devicePixelRatio }; }
