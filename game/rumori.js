// The sounds of the race. The files are in suoni/ and are all computed by art/suoni: no recordings of anybody.
// rumore(name) plays a sound once, anello(name, volume) keeps one going round for as long as somebody asks for it in every frame.
// Every course loads only its own, all in one file (suoni/pista_<course>.mp3), besides those of everybody; until a sound has arrived rumore() answers false and the old little tones of the game play in its place
import { ELENCO, PISTE } from './suoni/elenco.js';
import * as THREE from 'three';
import { THEME, GIRO, TOUR, clamp, inMolo, sstep } from './core.js';
const pezzi = new Map(), giri = new Map(), viaggio = new Map(), voci = new Map(), servono = new Set(); // name -> buffer; name -> every how many seconds it goes round; file -> on its way; the loops that sound now; what this course needs
let AC = null, BUS = null, suonano = 0, acceso = true, qui = ''; // (qui: the file of this course)
const FORTE = 0.8, LETTO = 0.5; // how loud everything is, and the loops under the rest
const CURVA = Float32Array.from({ length: 2049 }, (_, i) => { const x = (i / 1024 - 1) * 2, a = Math.abs(x); return a < 0.55 ? x : Math.sign(x) * (0.55 + 0.35 * Math.tanh((a - 0.55) / 0.35)); }); // a soft ceiling: many blows together never crackle (its input is halved: it hears up to 2)
const caso = L => L[Math.random() * L.length | 0], tra = (s, a, b, m = 70) => sstep(a - m, a, s) * sstep(b + m, b, s);

// ---------- which sounds a course needs
const BASE = 'tasto1 tasto2 tasto3 spiga stellina cubo rulletta oggetto lancio uovo colpito carica conto via tocco conferma indietro turbo salto atterra varco legno vela tuffo spruzzo tonfo strido cip1 cip2 cip3 trillo richiamo chiacchiera gioia festa slancio paraurti scatto blop allarme frenesia boing sparge traguardo arrivati motore_basso motore_alto corsa gomme'.split(' ');
const DI = {
  giro: 'post_drin post_timbro fenice_esce fenice_grido fenice_botto albero_volo albero_passa albero_foglie',
  isola: 'cascata mare riva giungla ruote_acqua attraverso goccia1 goccia2 goccia3 gabbiano1 gabbiano2 vento schianto pietra delfino1 delfino2 delfino_clic sbuffo assi guardia_testa guardia_ali guardia_nota uovo_campana geyser_colpo geyser_ricade tubo_sale tubo tubo_esce cigno_coppia cigno_ali biglia cocco sughero',
  costa: 'mare bosco giungla ruote_acqua gabbiano1 gabbiano2 delfino1 delfino2 delfino_clic vento fuoco cinque scimmia1 scimmia2 scimmia3 liana fruscio fenicottero1 fenicottero2 stormo farfalle ghirlanda1 ghirlanda2 ghirlanda3 petali_via pavone schiocco gnam',
  faro: 'vento mare fuoco pecora1 pecora2 pecora3 cane campanello balena1 balena2 gabbiano1 gabbiano2 fischio sbuffo treno catena ferro pietra nave ingranaggi campana fune campanaccio litofono',
  citta: 'citta metro folla ingranaggi campana nave clacson vetro ferro catena fischietto frulla tuba fuoco_su fuoco_1 fuoco_2 crepitio bancone schiuma spazzola risciacquo soffiante ala_grande',
  neve: 'vento bufera valanga valanga_parte ghiaccio neve_ruote pietra neve_tump boato_pinguini oh_pinguini lago_crepa lago_canto lago_tonfo mammut_voce mammut_passo mammut_bomba mammut_getto',
  vulcano: 'lava fuoco sterrato tuono_lontano pietra schianto sbuffo camino goccia1 goccia2 goccia3 fiume_lava zattera_su zattera_tuffo zattera_urto zattera_rompe litofono canna crepa1 crepa2 campana_nera cascate_verdi pelo_acqua arcobaleno vampa cicale',
  deserto: 'vento sterrato pietra vetro schianto sbuffo rotola coccio1 coccio2 coccio3 giara tappeto ossa verme_sorge verme_scaglia verme_lancio verme_scia verme_sotto verme_esce verme_gnam verme_rutto mietitrice mietitrice_corno libellula voce_sabbia gong mostrino1 mostrino2 cammello etciu',
  roma: 'folla riva campana stoviglie raviolo fettuccine gnocco matterello sfoglia gonfia penne1 penne2 penne_tutte fusillo rigatone pomodoro1 pomodoro2 ape trombetta venditore1 venditore2 venditore3 nonna mestolo sugo mandolino grattugia macinapepe pulli_oro lupa_gira bocca_apre bocca_fiato bocca_chiude',
  jazz: 'citta folla tom_a tom_b tom_c rullante1 rullante2 rullata cassa_grande piatto_grande badumtss bacchette timpano fisa_nota fisa_lunga fisa_apre fisa_sospiro proiettore tacco1 tacco2 metro_tic metro_toc',
  vita: 'mare_tuffo mare_esce mare_entra medusa trilo_chiude trilo_botta gigante_passa gigante_salta gigante_cade pesce_verso sotto_mare muro_mare mare giungla vento lava sterrato tuono_vicino tuono_lontano pietra ruote_acqua passo_gigante guscio_via nascita ruggito scintilla glop mammut_voce specchio_varco cella_pelle mito_batte filo_passo fiore_apre arpa_vetro',
  libro: 'pagina vento mare balena1 balena2 drago_toc drago_su singhiozzo coriandoli ali_carta fiammella drago_felice', // (the little paper dragon in its nest)
  capovolta: 'viale piega_pietra gravita specchio_varco aggancio acqua_anello lieve_su lieve_giu case_cric vento riva rintocco st_primavera st_notte st_autunno st_inverno st_fruscio st_grillo st_gelo',
  dolci: 'biscotto cioccolato passetti rotola bosco vento gelatina caramello sportello strega zucchero omino1 omino2 omino3 crac tuffo tonfo scaffale barattoli scivolo monete soffice civetta saltello gnam cespuglio puff splat paracadute risatine evviva ehi_qui grazie molla_pala tonfo_panna colata_ciocco fuoco',
  villa: 'treno ferro pioggia vetri fuoco vento orologio padella strillo rintocco brindisi1 brindisi2 brindisi3 stoviglie porta portone tostapane budino lenzuolo lente indizio tuono_vicino tuono_lontano gufo grilli catena pagina legno schianto goccia1 goccia2 goccia3 tonfo ossa cigolio sussurro sussulto russo etciu molle folla gioiello scatto posate latta rimpicciolisce risatina smascherato',
  artico: 'mare vento neve_ruote lago_crepa oh_pinguini saltello lastra_tocco lastra_rotta ponte_legno balena_sbuffo campana_nave corno_nave motore_nave scia_ghiaccio neve_scoppia neve_alta campanella elastico_tira fionda_via paglia orlo foglie guscio_crepa guscio_apre oro tempo_scade', // (the steamer that breaks the pack; the frozen lake)
  sala: 'argento tintinno pluf_denso blup cricchio cucchiaino sciolto rotola soffice tonfo_panna stoviglie folla', // (the silver tray on the hot chocolate)
  arena: 'scoppio oro_su oro_preso in_testa superato uovone sirena nascita guscio_via folla',
};

// ---------- loading
// A decoded sound weighs a lot more than its file. It is kept at a lower rate than the one of the machine: half of the memory, and no phone lets one hear the difference
const laboratori = {}, laboratorio = r => laboratori[r] ??= (() => { try { return new (window.OfflineAudioContext || window.webkitOfflineAudioContext)(2, 128, r); } catch (e) { return AC; } })();
const apri = (C, b) => new Promise((si, no) => { const p = C.decodeAudioData(b, si, no); if (p && p.then) p.then(si, no); }); // old Safari only knows the two functions
const decodifica = async (b, r) => { const C = laboratorio(r); if (C === AC) return apri(AC, b); const copia = b.slice(0); try { return await apri(C, b); } catch (e) { laboratori[r] = AC; return apri(AC, copia); } };
const tavola = f => f.startsWith('pista_') ? PISTE[f.slice(6)] : null, casa = n => PISTE[qui]?.[n] ? 'pista_' + qui : ELENCO[n] ? ELENCO[n].f || n : ''; // what is in the file of a course; in which file a sound is
// where the file really begins: every browser leaves a little more or less silence in front of an mp3
function ritardo(B, f) { const p = (tavola(f) || ELENCO[f])?.p; if (!p) return 0; const S = B.getChannelData(0), D = B.numberOfChannels > 1 ? B.getChannelData(1) : S, n = Math.min(S.length, B.sampleRate * 0.4), v = i => Math.max(Math.abs(S[i]), Math.abs(D[i])); let m = 0; for (let i = 0; i < n; i++) m = Math.max(m, v(i)); for (let i = 0; i < n; i++) if (v(i) > m / 2) return i / B.sampleRate - p; return 0; } // (the first one louder than half of the loudest: art/suoni/piste.py writes where it should be)
function taglia(B, a, l) { // one sound out of a collection, with one channel only when the two are equal
  const r = B.sampleRate, da = clamp(Math.round((a - 0.002) * r), 0, B.length - 2), n = Math.max(1, Math.min(B.length - da, Math.round((l + 0.03) * r))), S = B.getChannelData(0), D = B.numberOfChannels > 1 ? B.getChannelData(1) : S;
  let uno = true; if (D !== S) for (let i = da; i < da + n; i += 5) if (Math.abs(S[i] - D[i]) > 4e-4) { uno = false; break; }
  const c = AC.createBuffer(uno ? 1 : 2, n, r); c.getChannelData(0).set(S.subarray(da, da + n)); if (!uno) c.getChannelData(1).set(D.subarray(da, da + n)); return c; }
const coda = []; let corrono = 0;
function porta(f) { if (viaggio.has(f)) return; viaggio.set(f, 1); coda.push(f); avanti(); }
function avanti() { while (corrono < 2 && coda.length) { const f = coda.shift(); corrono++; una(f).catch(e => console.warn('Suono', f, e)).finally(() => { corrono--; viaggio.delete(f); avanti(); }); } }
async function una(f, prove = 2) {
  let b; try { const r = await fetch(new URL('./suoni/' + f + '.mp3', import.meta.url)); if (!r.ok) throw new Error(r.status); b = await r.arrayBuffer(); } catch (e) { if (!prove) throw e; await new Promise(k => setTimeout(k, 900)); return una(f, prove - 1); }
  const T = tavola(f), g = !T && ELENCO[f].g, B = await decodifica(b, g ? 24000 : 32000); if (g) { if (servono.has(f)) { giri.set(f, g); pezzi.set(f, B); } return; }
  const o = ritardo(B, f), prende = (n, a, l, g) => { if (!servono.has(n) || pezzi.has(n)) return; if (g) giri.set(n, g); pezzi.set(n, taglia(B, a + o, l)); };
  if (T) { for (const n in T) if (n !== 'p') prende(n, ...T[n]); } else for (const n in ELENCO) if (ELENCO[n].f === f) prende(n, ELENCO[n].a, ELENCO[n].l, ELENCO[n].g); }
function prendi() { if (!AC || !acceso) return; for (const n of servono) { const f = !pezzi.has(n) && casa(n); if (f) porta(f); } }

// ---------- for the game
export function rumoriVia(ac, uscita, su = true) { AC = ac; acceso = su; BUS = ac.createGain(); BUS.gain.value = FORTE / 2; const li = ac.createWaveShaper(); li.curve = CURVA; BUS.connect(li); li.connect(uscita); if (!servono.size) for (const n of BASE) servono.add(n); prendi(); }
export function rumoriAccesi(su) { acceso = su; if (su) prendi(); }
// a course is about to begin: its sounds come, those of the others go
export function rumoriPer() { rumoriFermi(false); qui = GIRO ? 'giro' : THEME; servono.clear(); for (const n of BASE) servono.add(n); for (const t of GIRO ? [...TOUR.map(q => q[1]), 'giro'] : [THEME]) for (const n of (DI[t] || '').split(' ')) if (n) servono.add(n); for (const n of [...pezzi.keys()]) if (!servono.has(n)) { pezzi.delete(n); spegni(n); } prendi(); }
export const rumoriFermi = q => { if (BUS) BUS.gain.setTargetAtTime(q ? 0 : FORTE / 2, AC.currentTime, q ? 0.05 : 0.15); }; // the pause
export const pronto = n => pezzi.has(n);
export const rumoriStato = () => ({ pezzi: [...pezzi].map(([n, b]) => [n, b.numberOfChannels, +b.duration.toFixed(3), b.sampleRate]), voci: [...voci].map(([n, v]) => [n, +v.q.toFixed(3), +v.r.toFixed(2)]), viaggio: [...viaggio.keys()], suonano });

const ALTRO = { fruscio: 'cespuglio', attraverso: 'soffice', gufo: 'civetta' }; // the same thing, in the collection of another course
export function rumore(n, vol = 1, rate = 1, pan = 0, fra = 0) {
  if (Array.isArray(n)) n = caso(n); const b = pezzi.get(n) || pezzi.get(ALTRO[n]); if (!b || !AC || !acceso) return false; if (AC.state !== 'running' || suonano > 26 || vol < 0.004) return true;
  const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = b; s.playbackRate.value = rate; g.gain.value = vol; s.connect(g); let u = g;
  if (pan && AC.createStereoPanner) { u = AC.createStereoPanner(); u.pan.value = clamp(pan, -1, 1); g.connect(u); }
  u.connect(BUS); suonano++; s.onended = () => { suonano--; u.disconnect(); g.disconnect(); }; s.start(AC.currentTime + fra); return true; }

// The little tones of the game pass here first. A steady note becomes a small bar of wood (and takes its own overtones with it), a low blow gets a body that
// even a phone can play, a tone that climbs is a strap that lets go, a short rising one a bubble, a tick a tooth of wood. Several tones together are one thing only. True: the real sound has taken its place
let nota = { f: 1, t: -1, v: 0 }, botta = -1, lancio = -1, goccia = -1, dente = -1;
export function alPosto(f0, f1, dur, vol, tipo) {
  if (!AC || !acceso) return false; const t = AC.currentTime, su = f1 / f0;
  if (Math.abs(su - 1) < 0.035 && dur > 0.03 && dur <= 1.25 && f0 > 120 && (tipo === 'triangle' || tipo === 'sine')) {
    const r = f0 / nota.f; if (t - nota.t < 0.03 && vol < nota.v * 0.7 && r > 1.3) return true; if (dur < 0.06) return tipo === 'triangle' && f0 >= 600 && rumore('scatto', clamp(vol * 3.2, 0.04, 0.4), clamp(f0 / 1600, 0.6, 1.9)); const n = f0 < 450 ? 'tasto1' : f0 < 1300 ? 'tasto2' : 'tasto3', b = n === 'tasto1' ? 261.63 : n === 'tasto2' ? 783.99 : 2093;
    if (!rumore(n, Math.min(0.6, vol * 2.6), f0 / b)) return false; nota = { f: f0, t, v: vol }; return true; }
  if (f1 <= 74 && f0 <= 200 && f1 < f0 && vol >= 0.075 && dur < 1 && tipo !== 'square') { if (!pezzi.has('tonfo')) return false; if (t - botta > 0.05) { botta = t; rumore('tonfo', Math.min(0.55, vol * 3), clamp(f0 / 115, 0.75, 1.35)); } return tipo !== 'sine'; }
  if (tipo === 'sawtooth' && f0 >= 240 && f0 <= 420 && f1 >= 700 && pezzi.has('turbo')) return true;
  if (su >= 1.7 && f0 >= 80 && f0 <= 720 && f1 >= 300 && (dur >= 0.2 && dur <= 0.8)) { if (t - lancio < 0.14) return true; if (!rumore('slancio', clamp(vol * 5.5, 0.12, 0.55), clamp(0.72 + f1 / 3000, 0.78, 1.35))) return false; lancio = t; return true; }
  if (su >= 1.25 && dur < 0.2 && f0 >= 60 && f0 <= 1000 && f1 <= 2000 && tipo !== 'square') { if (t - goccia < 0.03) return true; if (!rumore('blop', clamp(vol * 3, 0.05, 0.5), clamp(Math.sqrt(f0 * f1) / 270, 0.6, 2.2))) return false; goccia = t; return true; }
  if ((su <= 0.86 || tipo === 'square') && dur <= 0.085 && f0 >= 600) { if (t - dente < 0.012) return true; if (!rumore('scatto', clamp(vol * 3.2, 0.04, 0.4), clamp(f0 / 1600, 0.6, 1.9))) return false; dente = t; return true; }
  if (su <= 0.86 && f0 >= 60 && f0 <= 640 && f1 <= 240 && dur <= (tipo === 'sine' ? 0.6 : 1.3)) { if (t - botta < 0.05) return true; const r = Math.sqrt(f0 * f1); if (!(tipo === 'square' ? rumore('paraurti', clamp(vol * 3, 0.06, 0.5), clamp(r / 200, 0.7, 1.6)) : rumore('tonfo', clamp(vol * 2.8, 0.05, 0.5), clamp(r / 112, 0.7, 1.8)))) return false; botta = t; return true; }
  return false; }

function spegni(k) { const v = voci.get(k); if (!v) return; try { v.s.stop(); } catch (e) {} v.u.disconnect(); v.g.disconnect(); voci.delete(k); }
export function anello(n, vol, { rate = 1, lp = 0, pan, chiave = n } = {}) {
  let v = voci.get(chiave); if (!v) { const b = pezzi.get(n); if (!b || !AC || !acceso || vol < 0.004) return false;
    const s = AC.createBufferSource(), g = AC.createGain(); s.buffer = b; s.loop = true; s.loopStart = 0.25; s.loopEnd = 0.25 + giri.get(n); g.gain.value = 0; s.playbackRate.value = rate; v = { n, s, g, u: g, q: 0, r: rate, m: 0 };
    if (lp) { v.f = AC.createBiquadFilter(); v.f.type = 'lowpass'; v.f.frequency.value = lp; s.connect(v.f); v.f.connect(g); } else s.connect(g);
    if (pan !== undefined && AC.createStereoPanner) { v.p = v.u = AC.createStereoPanner(); g.connect(v.p); } v.u.connect(BUS); s.start(0, 0.25 + Math.random() * giri.get(n)); voci.set(chiave, v); }
  v.vivo = true; v.vol = vol * LETTO; v.rate = rate; if (v.f && lp) v.f.frequency.value = lp; if (v.p && pan !== undefined) v.p.pan.value = clamp(pan, -1, 1); return true; }
// the volumes follow softly; whoever was not asked for in this frame fades away and stops
function giraVoci(dt) { for (const [k, v] of voci) { const q = v.vivo ? v.vol : 0; v.q += (q - v.q) * (1 - Math.exp(-dt * (q > v.q ? 9 : 5))); v.g.gain.value = v.q; if (Math.abs(v.rate - v.r) > 0.002) { v.r += (v.rate - v.r) * (1 - Math.exp(-dt * 16)); v.s.playbackRate.value = v.r; } v.vivo = false; v.m = v.q < 0.003 ? v.m + dt : 0; if (v.m > 1.5) spegni(k); } }
// from where a sound comes: 1 next to the camera and less and less far away, on the left or on the right
const _d = new THREE.Vector3();
export function dove(p, cam, r = 16) { _d.copy(p).applyMatrix4(cam.matrixWorldInverse); const d = _d.length(); return { k: 1 / (1 + (d / r) ** 2), pan: clamp(_d.x / (d + 5), -0.8, 0.8), d }; }

// ---------- the bed of every course, metre by metre: what one hears there even standing still
const LETTI = {
  isola: s => ({ mare: 0.58 * (1 - 0.82 * tra(s, 1200, 2540, 140)) * (1 - 0.85 * tra(s, 3130, 3430)) * (1 - 0.75 * tra(s, 3766, 3886, 20)), tubo: 0.95 * tra(s, 3766, 3886, 24), riva: 0.5 * tra(s, 2590, 2830) + 0.4 * tra(s, 0, 260), giungla: 0.85 * tra(s, 1080, 1640, 120) + tra(s, 1900, 2560), vento: 0.75 * tra(s, 3130, 3430) }),
  costa: s => ({ mare: 0.28 + 0.30 * tra(s, 1480, 1920) + 0.34 * tra(s, 2700, 3560), bosco: 0.95 * (1 - 0.5 * tra(s, 1480, 1920)) * (1 - 0.6 * tra(s, 2720, 3540)), giungla: 0.55 * tra(s, 820, 1060) + 0.5 * tra(s, 2280, 2640) }),
  faro: s => ({ vento: 0.42 + 0.42 * tra(s, 300, 790) + 0.25 * tra(s, 2700, 3100), mare: 0.20 + 0.42 * tra(s, 2660, 3620, 160) + 0.25 * tra(s, 3620, 4500) }),
  citta: s => ({ citta: 0.95 * (1 - 0.8 * tra(s, 420, 600, 30)) * (1 - 0.85 * tra(s, 3350, 3680, 30)), folla: 0.30 * tra(s, 430, 600, 30) + 0.42 * tra(s, 2960, 3260) }),
  neve: s => ({ vento: 0.62, bufera: 0.40 * tra(s, 2950, 3950, 200), valanga: 0.85 * tra(s, 1385, 1590, 60) }), // the avalanche of snowballs is between 1398 and 1606
  vulcano: s => ({ lava: 0.30 + 0.45 * sstep(1600, 4100, s) + 0.34 * tra(s, 244, 338, 24) + 0.22 * tra(s, 1190, 1260, 60) + 0.26 * tra(s, 575, 655, 60), fiume_lava: 0.95 * tra(s, 1215, 1500, 26) + 0.22 * (tra(s, 572, 576, 24) + 1.7 * tra(s, 612, 618, 30) + tra(s, 653, 657, 24)), fuoco: 0.10 + 0.40 * sstep(3000, 4200, s) + 0.22 * tra(s, 244, 338, 24) + 0.52 * tra(s, 3440, 3683, 16) * Math.cos(Math.PI * (s - 3440) / 27) ** 4, cascate_verdi: 0.80 * tra(s, 900, 1078, 64), cicale: 0.70 * tra(s, 1936, 2082, 44) }), // (the pools at the foot of the walls of the cave, and the shore of the chimneys)
  deserto: s => ({ vento: 0.60 }),
  roma: s => ({ folla: 0.30 + 0.26 * tra(s, 1950, 2240) + 0.14 * tra(s, 3040, 3400), riva: 0.50 * tra(s, 1706, 1750, 26) + 0.62 * tra(s, 2096, 2166, 34) + 0.46 * tra(s, 3256, 3306, 26) + 0.34 * tra(s, 4150, 4236, 40) }), // the people; the fountains one passes: the Triton, the Barcaccia, the Four Rivers, Trevi
  jazz: s => ({ citta: 0.30 }),
  vita: s => ({ lava: 0.65 * tra(s, -80, 540), mare: 0.28 * tra(s, 680, 1470) + 0.62 * tra(s, 2170, 2560), giungla: 0.80 * tra(s, 2600, 3110) + 0.62 * tra(s, 3680, 4070), vento: 0.42 * tra(s, 4170, 5200) }), // the newborn Earth, the microbes, the sea, the dinosaurs, the laboratory, the first apes, us
  libro: s => ({}),
  capovolta: s => ({ viale: 0.75 * tra(s, -200, 1560, 120) + 0.42 * tra(s, 2200, 3860, 120), riva: 0.9 * tra(s, 2310, 2470, 60), vento: 0.14 + 0.42 * tra(s, 1610, 1790, 50) + 0.40 * tra(s, 3060, 3250, 50) + 0.40 * tra(s, 3900, 4400, 60) }),
  dolci: s => ({ bosco: 0.55 * tra(s, -200, 420, 120), cioccolato: 0.5 * tra(s, 700, 1010, 70), colata_ciocco: 1.0 * tra(s, 850, 1040, 170), fuoco: 0.75 * tra(s, 3665, 3790, 60), vento: 0.34 * tra(s, 2060, 2680, 120) }),
  villa: s => ({ pioggia: 0.55 * tra(s, -300, 96, 40) + 0.10 * tra(s, 96, 1000, 60), orologio: 0.30 * tra(s, 130, 470, 60) + 0.22 * tra(s, 2650, 3000, 60) + 0.30 * tra(s, 3712, 3960, 60), fuoco: 0.26 * tra(s, 520, 980, 80) + 0.20 * tra(s, 2060, 2560, 60), padella: 0.34 * tra(s, 1120, 1420, 70), vento: 0.26 * tra(s, 1590, 1780, 50) + 0.24 * tra(s, 2050, 2560, 60) + 0.34 * tra(s, 3240, 3710, 60), folla: 0.20 * tra(s, 180, 430, 60) + 0.30 * tra(s, 520, 760, 60) + 0.42 * tra(s, 3990, 4420, 60) }), // (the guests who chat: in the hall, at table until the light goes out, at the party)
};
// what passes by now and then: [every how many seconds, from, to, names, how loud, how fast]
const OGNI = {
  isola: [[9, 0, 1150, ['gabbiano1', 'gabbiano2'], 0.32], [11, 3450, 4400, ['gabbiano1', 'gabbiano2'], 0.32], [1.5, 1700, 1850, ['goccia1', 'goccia2', 'goccia3'], 0.7], [6, 1950, 2500, ['richiamo', 'trillo', 'chiacchiera'], 0.28]],
  costa: [[5.5, 0, 4400, ['richiamo', 'trillo', 'cip1', 'cip3', 'chiacchiera'], 0.30], [12, 2700, 3560, ['gabbiano1', 'gabbiano2'], 0.30], [7, 40, 760, ['scimmia1', 'scimmia2', 'scimmia3'], 0.20], [4, 3060, 3240, ['fenicottero1', 'fenicottero2'], 0.22]],
  faro: [[8, 200, 1300, ['gabbiano1', 'gabbiano2'], 0.32], [7, 2650, 4400, ['gabbiano1', 'gabbiano2'], 0.32]],
  capovolta: [[8, 20, 1290, ['cip1', 'cip2', 'trillo', 'chiacchiera'], 0.26], [12, 1970, 3900, ['rintocco'], 0.30], [10, 2200, 3300, ['cip3', 'chiacchiera'], 0.18]],
  dolci: [[9, 20, 380, ['civetta'], 0.30], [8, 420, 760, ['zucchero', 'trillo'], 0.35], [7, 1060, 1500, ['zucchero', 'caramello'], 0.28], [9, 2680, 2900, ['zucchero', 'trillo'], 0.30], [11, 3220, 3430, ['strega', 'civetta'], 0.40]],
  vulcano: [[0.55, 244, 334, ['goccia1', 'goccia2', 'goccia3'], 0.6], [1.9, 930, 1092, ['sbuffo'], 0.13]], // (the steam of the spires of sulphur)
  villa: [[1.7, 1590, 2560, ['goccia1', 'goccia2', 'goccia3'], 0.45], [9, 2700, 3100, ['pagina', 'legno'], 0.35], [7, 3240, 3690, ['legno', 'gufo'], 0.26], [15, 20, 100, ['gufo'], 0.34], [5, 190, 430, ['brindisi2', 'brindisi3'], 0.18], [4, 530, 760, ['stoviglie', 'brindisi2', 'brindisi3'], 0.24], [10, 1660, 2030, ['sussurro', 'catena'], 0.26], [9, 2090, 2540, ['risatina', 'sussurro'], 0.22], [3.5, 3990, 4420, ['brindisi1', 'brindisi2', 'brindisi3', 'stoviglie'], 0.26]],
  citta: [[13, 650, 1900, ['clacson'], 0.20], [13, 2060, 2900, ['clacson'], 0.18]],
  roma: [[1.9, 1566, 1668, ['grattugia', 'macinapepe'], 0.40], [7, 2380, 2900, ['richiamo', 'trillo', 'cip1', 'chiacchiera'], 0.24]], // over the giant carbonara the cheese and the pepper come down; the birds of the park
};
// what one drives through, or past so near that the air is squeezed between it and the kart: a door, a gate, a pillar: [metre, side (1 left, -1 right, 0 all around), how loud, which sound]
const VARCHI = {
  costa: [[96, 0, 0.5], [1084, 0, 0.7], [3500, 0, 0.5]],
  citta: [[392, 0, 0.7], [608, 0, 0.6], [1113, 0, 0.5], [3320, 0, 0.8], [3692, 0, 0.7], [3706, 0, 0.35], [3743, 0, 0.35], [3780, 0, 0.35], [3902, 0, 0.6]],
  faro: [[1400, 0, 0.8], [2436, 0, 0.8], [2540, 0, 0.6]],
  isola: [[1692, 0, 0.8], [1850, 0, 0.6]],
  neve: [[3796, 0, 0.8], [3916, 0, 0.6]],
  jazz: [[138, 0, 0.5]],
  roma: [[170, 0, 0.8], [1010, 0, 1], [1224, 0, 0.7], [1303, 0, 0.4], [1383, 0, 0.7], [1948, 0, 0.8], [2948, 0, 0.7]],
  villa: [52, 440, 1006, 1583, 2572, 3636, 3880].map(s => [s, 0, 0.7]),
  dolci: [[1046, 0, 0.75], [3440, 0, 0.7], [3652, 0, 0.6]],
  vulcano: [[236, 0, 0.8], ...[247.5, 267, 286, 305.5, 324, 341].map(s => [s, 1, 0.6]), [1205, -1, 0.9, 'camino'], [1241, -1, 1.1, 'camino'], [1278, -1, 1, 'camino'], [1600, 0, 1.1], [2872, 0, 0.9], [3036, 0, 1]], // the six pillars of the cave, on the side of the sea; the chimneys of lava
};
let soglia = null; // where the kart will be when the air is at its loudest
const SCADE = new Map(), TEMPI = new Map();
// a loop that lasts only a while: the gears of the bridge, the train that leaves
export function durata(n, sec, vol, { da = 1, a = 1, pan, chiave = n } = {}) { if (!pezzi.has(n) || !acceso) return false; TEMPI.set(chiave, { n, sec, vol, da, a, pan, t: 0 }); return true; }
// ---------- the kart and its surroundings, once per frame
const TERRA = { neve: 'neve_ruote', artico: 'neve_ruote', deserto: 'sterrato', vita: 'sterrato', vulcano: 'sterrato', dolci: 'biscotto' };
let era = null;
export function rumoriCura(dt, q) { // q: { st, fase, nuoto, sotto, bots, cam, folle }
  if (!AC) return; const { st, fase } = q, v = Math.abs(st.v || 0), corre = fase === 'race' || fase === 'finish' || fase === 'gioco', gara = fase === 'race';
  if (fase !== 'menu' && fase !== 'gioco') {
    // the engine: two loops of the same motor, slow and fast, one into the other
    const su = st.boost > 0 ? 1 : 0, F = 44 + v * 1.75 + su * 10 + (q.folle || 0) * 40, k = sstep(58, 88, F), arrivo = fase === 'finish' ? clamp(1 - (q.arrivoT || 0) / 2.2, 0, 1) : 1, vola = st.air || st.glide ? 0.8 : 1, M = (0.36 + 0.20 * Math.min(1, v / 40) + 0.10 * su) * arrivo * vola * (q.sotto ? 0.7 : 1) * (q.senzaMotore ? 0 : 1);
    anello('motore_basso', M * Math.cos(k * 1.571), { rate: clamp(F / 46, 0.8, 2) }); anello('motore_alto', M * Math.sin(k * 1.571), { rate: clamp(F / 104, 0.55, 1.5) });
    // the air that rushes past
    anello('corsa', 0.75 * clamp(v / 50, 0, 1.15) ** 2 * (st.air || st.glide ? 1.25 : 1) * arrivo, { rate: 0.85 + 0.3 * clamp(v / 50, 0, 1.2) });
    // the wheels: what they roll on, and how they slide
    const terra = !q.vola && !st.air && !st.glide && !(st.hopY > 0.3), T = THEME === 'isola' && inMolo(st.s) ? 'assi' : q.zattera ? null : q.suolo || TERRA[THEME], striscia = terra && st.drift && !q.nuoto ? 0.55 + 0.30 * (st.presa || 0) + 0.25 * Math.min(1, st.wigK || 0) : 0;
    if (T) anello(T, terra && !q.nuoto && corre ? 0.30 * clamp(v / 38, 0, 1) + 0.75 * striscia : 0, { rate: 0.75 + 0.4 * clamp(v / 45, 0, 1.2) });
    else anello('gomme', striscia * 0.62, { rate: 0.86 + 0.16 * Math.min(1, Math.abs(st.slip || 0) * 1.6) + 0.10 * clamp(v / 50, 0, 1) });
    anello('ruote_acqua', q.nuoto ? 0.62 * clamp(v / 30, 0, 1) : 0);
    // the nearest of the others, on its side
    let b = null; for (const x of q.bots || []) if (x.on && x.mesh.visible && !x.arr && (!b || Math.abs(x.s - st.s) < Math.abs(b.s - st.s))) b = x;
    if (b && gara) { const D = dove(b.mesh.position, q.cam, 7); anello('motore_alto', 0.55 * D.k, { rate: clamp((40 + (b.v || 0) * 1.9) / 104, 0.55, 1.6) * 1.12, pan: D.pan, chiave: 'altro' }); }
    // where one is
    const L = LETTI[THEME]?.(GIRO ? 0 : st.s) || {}, piano = (q.sotto ? 0.35 : 1) * (fase === 'finish' ? 0.75 : 1); if (GIRO) for (const n in L) L[n] = Math.min(0.7, L[n]); for (const n in L) if (L[n] > 0.004) anello(n, L[n] * piano);
    if (gara) (OGNI[GIRO ? '' : THEME] || []).forEach((o, i) => { const c = THEME + i, t = (SCADE.get(c) ?? o[0] * Math.random()) - dt; if (st.s > o[1] && st.s < o[2] && t < 0) { rumore(o[3], o[4] * (0.6 + 0.6 * Math.random()), 0.94 + 0.14 * Math.random(), Math.random() * 1.6 - 0.8); SCADE.set(c, o[0] * (0.6 + 0.8 * Math.random())); } else SCADE.set(c, Math.max(0, t)); });
    const V = gara && !GIRO && VARCHI[THEME]; if (V) { const s = st.s + v * 0.17; if (soglia !== null && s > soglia && s - soglia < 30) for (const [m, l, k, n = 'varco'] of V) if (m > soglia && m <= s) rumore(n, 0.55 * k * clamp((v - 8) / 30, 0, 1.15), (0.86 + 0.24 * clamp(v / 50, 0, 1.1)) * (0.96 + 0.08 * Math.random()), -l * 0.65); soglia = s; } else soglia = null;
  }
  // what happens to the kart: it leaves the ground, comes back, gets a push
  const ora = { aria: !!(st.air && !st.glide), v: st.hopV || 0, h: st.hopY || 0, boost: st.boost || 0, vela: !!st.glide };
  if (era && gara) {
    if (ora.aria && !era.aria && ora.v > 3) rumore('salto', clamp(0.22 + ora.v * 0.030, 0.2, 0.75), 1.12 - clamp(ora.v, 0, 20) * 0.014);
    if (!ora.aria && era.aria && !ora.vela) { const c = clamp(-era.v / 16, 0.15, 1.1); if (q.nuoto) rumore('spruzzo', 0.35 + 0.4 * c); else rumore('atterra', 0.26 + 0.40 * c, 1.16 - 0.26 * c); }
    if (ora.boost > era.boost + 0.25 && ora.boost > 0.3) rumore('turbo', clamp(0.26 + 0.18 * ora.boost, 0.26, 0.58), clamp(0.92 + 0.10 * ora.boost, 0.9, 1.15));
    if (ora.vela && !era.vela) rumore('vela', 0.8);
  }
  era = ora; for (const [k, q] of TEMPI) { q.t += dt; const x = q.t / q.sec; if (x >= 1) { TEMPI.delete(k); continue; } anello(q.n, q.vol * Math.min(1, x * 6, (1 - x) * 3.5), { rate: q.da + (q.a - q.da) * x, pan: q.pan, chiave: k }); }
  giraVoci(dt); }
