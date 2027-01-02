// Meta game: what brings a player back.
//  - score with combo during each race (kart-tour style: every action scores, chaining actions raises the multiplier)
//  - three challenges per route that stay until done, then get harder (rewards: feathers)
//  - driver level (XP = race score), feathers to spend in the garage (paints and trails)
//  - daily challenge with a streak, achievements, golden feathers hidden on each route, best score per route
import * as THREE from 'three';
import { paint, driver, passenger, wearCostume, toonAll, setBuddy, setPilot, setKart, setGlider, setHair } from './actors.js';
import { HAIR, MODEL_OF, inArrivoModello } from './personaggi.js';
import { soloFile } from './modelli.js';
import { AUTO } from './auto.js';
import { fotoDi, inAttesa } from './tessere.js';
import { PIUMA, MEDAGLIA } from './menu.js';
import { abilita } from './abilita.js';
import ICONE from './modelli/oggetti.js';
const C3 = c => new THREE.Color(c);
const $ = id => document.getElementById(id);
const KEY = 'pulli_profile';
const today = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const P = Object.assign({ xp: 0, lvl: 1, piume: 0, owned: ['platino', 'nessuna'], paint: 'originale', trail: 'nessuna', hat: 'nessuno', cos: 'calopsita', cosM: 'base', hair: 'originale', hairM: 'originale', kart: 'spider', glider: 'classico', buddy: 'mirtilla', pilota: 'coppia', ach: {}, miss: {}, best: {}, gold: {}, rare: {}, daily: {}, streak: 0, lastDaily: '',
  stats: { races: 0, wins: 0, millet: 0, drifts: 0, ultra: 0, hits: 0, tricks: 0, glides: 0, perfect: 0, five: 0, roma: 0, marathon: 0, buys: 0, clean: 0 } }, JSON.parse(localStorage.getItem(KEY) || '{}'));
if (P.cos === 'yor' || P.cos === 'mezzanotte') P.cos = 'abito_nero'; if (P.cosM === 'agente') P.cosM = 'laguna'; if (P.cosM === 'elfo' && !inAttesa('cosm', 'arciere')) P.cosM = 'arciere'; // looks replaced by new designs
P.stats = Object.assign({ races: 0, wins: 0, millet: 0, drifts: 0, ultra: 0, hits: 0, tricks: 0, glides: 0, perfect: 0, five: 0, roma: 0, marathon: 0, buys: 0, clean: 0 }, P.stats);
if (!P.v3d) { P.v3d = 1; if (P.paint === 'platino') P.paint = 'originale'; } // the karts now have colours of their own
const save = () => localStorage.setItem(KEY, JSON.stringify(P));
export const profile = P;
export const routeKey = (sec, track) => sec === 89 ? 's89' : ['roma', 'citta', 'deserto', 'neve', 'vulcano', 'faro', 'isola', 'giro', 'jazz', 'vita', 'libro', 'villa', 'dolci', 'capovolta'].includes(track) ? track : 's' + sec;
const ROUTE_NAME = { s30: 'Sfida in volo', s89: 'In aereo', s60: 'Tropici Selvaggi', s100: 'Tropici Selvaggi', roma: 'Roma', citta: 'Città', deserto: 'Deserto', neve: 'Neve', vulcano: 'Vulcano', faro: 'Faro', isola: 'Isola', giro: 'Gran Tour', jazz: 'Jazz', vita: 'Evoluzione', libro: 'Fiabe di Carta', villa: 'Cena con delitto', dolci: 'Marzapane', capovolta: 'Antigravità' };
export const xpNeed = l => 4000 + 3000 * (l - 1);
const NUM = new Intl.NumberFormat('it-IT'), fmtN = n => NUM.format(Math.round(n)); // (one for all: made anew it held the picture still for seven milliseconds)

// ---------- points ----------
const PTS = { vortex: 150, millet: 20, drift1: 120, drift2: 220, drift3: 380, rocket1: 150, rocket2: 250, rocket3: 450, trick: 180, jump: 120, glide: 250, bounce: 150, hit: 300, bump: 200, coco: 250, box: 60, overtake: 150, monument: 120, gold: 600, frenzy: 300, dodge: 200, coin: 100, magic: 800, cerchio: 100, assolo: 500 };
const NAMES = { vortex: 'Vortice', drift1: 'Mini-turbo', drift2: 'Super turbo', drift3: 'Ultra turbo', rocket1: 'Partenza', rocket2: 'Super partenza', rocket3: 'Partenza perfetta', trick: 'Acrobazia', jump: 'Salto', glide: 'Planata', bounce: 'Rimbalzo', hit: 'Colpita!', bump: 'Sportellata', coco: 'Cocco!', overtake: 'Sorpasso', monument: 'Turista', gold: "Piuma d'oro!", frenzy: 'Frenesia', dodge: 'Schivata', coin: 'Anello', magic: 'Uovo magico!', cerchio: 'Cerchio', assolo: 'Assolo perfetto!' };

// ---------- challenges ----------
// each template: what is counted in the race (k), how the target grows with route length (f) and tier (t)
const MT = [
  { id: 'millet', k: 'millet', txt: n => `Raccogli ${n} spighe`, n: (f, t) => Math.round(28 * f * (1 + 0.22 * t)) },
  { id: 'drift', k: 'drift', txt: n => `Fai ${n} turbo in derapata`, n: (f, t) => Math.ceil(3 * f * (1 + 0.3 * t)) },
  { id: 'ultra', k: 'ultra', txt: n => n > 1 ? `Fai ${n} ultra turbo viola` : 'Fai un ultra turbo viola', n: (f, t) => Math.max(1, Math.round(Math.sqrt(f) * (0.8 + 0.4 * t))) },
  { id: 'hits', k: 'hits', txt: n => n > 1 ? `Colpisci ${n} avversarie con le uova` : "Colpisci un'avversaria con un uovo", n: (f, t) => Math.max(1, Math.round(1.5 * f * (1 + 0.35 * t))) },
  { id: 'tricks', k: 'tricks', txt: n => n > 1 ? `Fai ${n} acrobazie in volo` : "Fai un'acrobazia in volo", n: (f, t) => Math.max(1, Math.round(1.5 * f * (1 + 0.3 * t))) },
  { id: 'boxes', k: 'boxes', txt: n => `Prendi ${n} scatole oggetto`, n: (f, t) => Math.round(5 * f * (1 + 0.25 * t)) },
  { id: 'combo', k: 'maxCombo', txt: n => `Fai una combo da ${n}`, n: (f, t) => Math.round((8 + 3 * f) * (1 + 0.3 * t)) },
  { id: 'score', k: 'score', txt: n => `Fai ${fmtN(n)} punti`, n: (f, t) => Math.round(7000 * f * (1 + 0.3 * t) / 500) * 500 },
  { id: 'rocket', k: 'rocket3', txt: () => 'Fai una partenza a razzo perfetta', n: () => 1 },
  { id: 'pos', k: 'posOK', txt: n => n === 1 ? 'Arriva primo' : 'Arriva sul podio', n: (f, t) => t >= 1 ? 1 : 3, pos: true },
  { id: 'clean', k: 'clean', txt: () => 'Arriva al nido senza farti colpire', n: () => 1 },
  { id: 'frenzy', k: 'frenzy', txt: () => 'Attiva la Frenesia (tre oggetti uguali)', n: () => 1 },
  { id: 'gold', k: 'gold', txt: () => "Prendi una piuma d'oro", n: () => 1 },
  { id: 'bumps', k: 'bumps', txt: n => n > 1 ? `Dai ${n} sportellate alle rivali` : 'Dai una sportellata a una rivale', n: (f, t) => Math.max(1, Math.round(1.2 * f * (1 + 0.3 * t))) },
  { id: 'vortex', k: 'vortex', txt: n => `Entra in ${n} vortici d'aria`, n: (f, t) => Math.min(6, 3 + t), only: 's30' },
  { id: 'coins', k: 'coin', txt: n => `Passa dentro ${n} anelli`, n: (f, t) => Math.min(9, 4 + 2 * t), only: 's30' },
  { id: 'magic', k: 'magic', txt: () => "Trova l'uovo magico", n: () => 1, only: 's30' },
  { id: 'nest', k: 'nested', txt: () => 'Atterra dentro il nido delle calopsite', n: () => 1, only: 's30', end: true },
  { id: 'overtake', k: 'overtake', txt: n => `Fai ${n} sorpassi`, n: (f, t) => Math.round(4 * Math.sqrt(f) * (1 + 0.3 * t)) },
  // one that can be done only on that course (whoever plays the scene sends it: meta.ev('cinque'))
  { id: 'scimmie', k: 'cinque', txt: n => `Batti il cinque a ${n} scimmie`, n: (f, t) => Math.min(6, 4 + t), only: 's100' },
  { id: 'assolo', k: 'assolo', txt: n => n > 1 ? `Suona ${n} assoli perfetti` : 'Suona un assolo perfetto', n: (f, t) => Math.min(2, 1 + t), only: 'jazz' },
  { id: 'notaperfetta', k: 'notaperfetta', txt: () => 'Salta dal centro della fisarmonica', n: () => 1, only: 'jazz' },
  { id: 'masso', k: 'masso', txt: n => `Spacca ${n} massi`, n: (f, t) => Math.min(5, 2 + t), only: 'vulcano' },
  { id: 'zattera', k: 'zattera', txt: n => n > 1 ? `Porta a riva ${n} zattere intere` : 'Porta a riva la zattera intera', n: (f, t) => Math.min(3, 1 + t), only: 'vulcano' },
  { id: 'arcobaleno', k: 'arcobaleno', txt: () => "Passa sotto l'arcobaleno del lago", n: () => 1, only: 'vulcano' },
  { id: 'colata', k: 'colata', txt: n => n > 1 ? `Prendi tutte le bolle di ${n} colate` : 'Prendi tutte le bolle di una colata', n: (f, t) => Math.min(3, 1 + t), only: 'vulcano' },
  { id: 'briciole', k: 'briciola', txt: n => n > 1 ? `Segui fino in fondo ${n} scie di briciole` : 'Segui fino in fondo una scia di briciole', n: (f, t) => Math.min(2, 1 + t), only: 'dolci' },
  { id: 'gabbia', k: 'gabbia', txt: () => 'Libera le calopsite dalla gabbia', n: () => 1, only: 'dolci' },
  { id: 'vasi', k: 'vaso', txt: n => `Rompi ${n} vasi`, n: (f, t) => Math.min(12, 5 + 2 * t), only: 'deserto' },
  { id: 'scarabeo', k: 'scarabeo', txt: () => 'Resta in scia allo scarabeo', n: () => 1, only: 'deserto' },
  { id: 'balena', k: 'balena', txt: () => 'Entra nella bocca della balena', n: () => 1, only: 'deserto' },
  { id: 'verme', k: 'verme', txt: () => 'Cavalca il verme gigante fino alla testa', n: () => 1, only: 'deserto' },
  { id: 'primovolo', k: 'primovolo', txt: () => 'Accompagna il primo volo del fenicottero', n: () => 1, only: 's100' },
  { id: 'farfalle', k: 'farfalle', txt: () => 'Fatti sollevare dalle farfalle della serra', n: () => 1, only: 's100' },
  { id: 'strike', k: 'strike', txt: () => 'Fai strike con la lana', n: () => 1, only: 'faro' },
  { id: 'soffioni', k: 'soffioni', txt: () => 'Soffia via tutti e sette i soffioni', n: () => 1, only: 'faro' },
  { id: 'disgelo', k: 'disgelo', txt: () => 'Attraversa il lago che si rompe senza bagnarti', n: () => 1, only: 'neve' },
  { id: 'gol', k: 'gol', txt: n => n > 1 ? `Segna ${n} gol al pinguino` : 'Segna un gol al pinguino', n: (f, t) => Math.min(2, 1 + (t >> 1)), only: 'neve' },
  { id: 'lavaggio', k: 'lavaggio', txt: () => 'Passa tutte e tre le spazzole dell’autolavaggio', n: () => 1, only: 'citta' },
  { id: 'indizi', k: 'indizi', txt: () => 'Trova tutti e cinque gli indizi', n: () => 1, only: 'villa' },
  { id: 'colpevole', k: 'colpevole', txt: () => 'Scopri chi c’è sotto il lenzuolo', n: () => 1, only: 'villa' },
  { id: 'guardiani', k: 'guardiani', txt: () => 'Accendi i cinque medaglioni dei Guardiani', n: () => 1, only: 'isola' },
  { id: 'fenice', k: 'fenice', txt: () => 'Vola nella scia della fenice', n: () => 1, only: 'giro' },
  { id: 'lucefaro', k: 'lucefaro', txt: () => 'Passa nella luce del faro', n: () => 1, only: 'giro' },
  { id: 'francobollo', k: 'francobollo', txt: n => `Prendi ${n} francobolli dalla postina del Gran Tour`, n: () => 4, only: 'giro' },
  { id: 'surfista', k: 'surfista', txt: () => 'Surfa sulla parete della grande onda', n: () => 1, only: 'isola' },
  { id: 'uovoballa', k: 'uovoballa', txt: () => 'In volo, fai suonare l’uovo che balla sul geyser', n: () => 1, only: 'isola' },
  { id: 'disegno', k: 'disegno', txt: () => 'Unisci tutti i puntini', n: () => 1, only: 'libro' },
  { id: 'claudy', k: 'claudy', txt: () => 'Trova tutte le lettere di CLAUDY', n: () => 1, only: 'libro' },
  { id: 'lume', k: 'lume', txt: n => `Raccogli ${n} luci dove non c'è più peso`, n: (f, t) => Math.min(15, 8 + 2 * t), only: 'capovolta' },
  { id: 'meduse', k: 'meduse', txt: n => n > 1 ? `Fai ${n} volte 3 meduse di fila` : 'Rimbalza su 3 meduse di fila', n: (f, t) => Math.min(3, 1 + t), only: 'vita' },
  { id: 'strega', k: 'strega', txt: () => 'Prendi al volo Hansel e Gretel', n: () => 1, only: 'dolci' },
  { id: 'segreto', k: 'segreto', txt: () => 'Trova il passaggio segreto nella casa della strega', n: () => 1, only: 'dolci' },
  { id: 'tesoro', k: 'tesoro', txt: () => 'Trova il tesoro in cantina', n: () => 1, only: 'dolci' },
];
const MIE = ['arcobaleno', 'meduse', 'cinque', 'assolo', 'masso', 'colata', 'briciola', 'gabbia', 'strega', 'vaso', 'scarabeo', 'balena', 'primovolo', 'farfalle', 'strike', 'soffioni', 'gol', 'lavaggio', 'disegno', 'claudy', 'segreto', 'tesoro', 'lume', 'guardiani', 'uovoballa', 'francobollo', 'fenice', 'lucefaro', 'notaperfetta', 'girocompleto', 'surfista', 'indizi', 'colpevole'];
const VOLI = ['s30', 's89'], fOf = key => ({ s30: 0.4, s89: 0.6 })[key] || 0.85;
function newMission(key, tier, avoid) {
  const VOK = ['score', 'rocket', 'vortex', 'nest', 'coins', 'magic', 'pos', 'millet', 'hits'];
  const pool = MT.filter(m => !avoid.includes(m.id) && (VOLI.includes(key) ? VOK.includes(m.id) && !(key === 's89' && m.id === 'vortex') : !m.only || m.only === key)); const m = pool[Math.floor(Math.random() * pool.length)];
  return { id: m.id, t: tier, n: m.n(fOf(key), tier) };
}
function missionsFor(key) {
  let L = P.miss[key]; if (key === 's30' && L && L.some(m => !mDef(m.id))) L = null; // old saves: some challenges of the first flight are gone
  const sua = MT.find(m => m.only === key && MIE.includes(m.k)); // (who already had three of the usual ones gets the one of the course once, in the place of the first)
  if (sua && L && L.length === 3 && !(P.mie ||= {})[key]) { P.mie[key] = 1; if (!L.some(m => m.id === sua.id)) { L[0] = { id: sua.id, t: 0, n: sua.n(fOf(key), 0) }; save(); } }
  if (!L || L.length !== 3) { L = []; const first = VOLI.includes(key) ? ['nest', 'coins', 'pos'] : [sua ? sua.id : 'millet', 'drift', 'pos']; for (const id of first) { const m = MT.find(x => x.id === id); L.push({ id, t: 0, n: m.n(fOf(key), 0) }); } P.miss[key] = L; save(); }
  return L;
}
const mDef = id => MT.find(m => m.id === id);
const mTxt = m => mDef(m.id).txt(m.n);
const mReward = m => 25 + 15 * m.t;

// ---------- daily challenge ----------
const MODS = [
  { id: 'spighe', name: "Spighe d'oro", txt: 'Ogni spiga vale il triplo dei punti' },
  { id: 'drift', name: 'Scintille rapide', txt: 'La derapata carica le scintille il doppio più in fretta' },
  { id: 'combo', name: 'Combo lunga', txt: 'Hai 7 secondi per allungare la combo' },
];
function hash(s) { let h = 2166136261; for (const c of s) { h ^= c.charCodeAt(0); h = Math.imul(h, 16777619); } return h >>> 0; }
export function dailyInfo() {
  const d = today(), h = hash(d), routes = [[100, 'costa'], [90, 'roma'], [92, 'giro'], [94, 'isola'], [93, 'faro'], [97, 'neve'], [98, 'vulcano'], [96, 'deserto'], [95, 'citta'], [91, 'jazz'], [99, 'vita'], [101, 'libro']];
  const [sec, track] = routes[h % routes.length], mod = MODS[(h >>> 4) % MODS.length], key = routeKey(sec, track);
  const target = Math.round(9000 * fOf(key) * (mod.id === 'spighe' ? 1.35 : 1.1) / 500) * 500;
  return { date: d, sec, track, mod, key, target, done: P.daily[d] === true, best: typeof P.daily[d] === 'number' ? P.daily[d] : P.daily[d] === true ? (P.daily[d + '_s'] || target) : 0 };
}

// ---------- achievements ----------
const ACH = [
  { id: 'first', name: 'Primo viaggio', txt: 'Arriva al nido per la prima volta', ok: (s) => s.races >= 1, r: 50 },
  { id: 'win', name: 'Campione', txt: 'Arriva primo in una gara', ok: s => s.wins >= 1, r: 80 },
  { id: 'win10', name: 'Re della costa', txt: 'Vinci 10 gare', ok: s => s.wins >= 10, r: 250 },
  { id: 'five', name: 'Mamma felice', txt: 'Fai nascere i pulli con 5 stelle', ok: s => s.five >= 1, r: 80 },
  { id: 'perfect', name: 'Razzo perfetto', txt: 'Fai una partenza a razzo perfetta', ok: s => s.perfect >= 1, r: 60 },
  { id: 'ultra', name: 'Scintille viola', txt: 'Fai un ultra turbo viola', ok: s => s.ultra >= 1, r: 60 },
  { id: 'combo20', name: 'In serie', txt: 'Fai una combo da 20', ok: (s, r) => r && r.maxCombo >= 20, r: 100 },
  { id: 'combo40', name: 'Inarrestabile', txt: 'Fai una combo da 40', ok: (s, r) => r && r.maxCombo >= 40, r: 200 },
  { id: 'pts10', name: 'Diecimila', txt: 'Fai 10.000 punti in una gara', ok: (s, r) => r && r.total >= 10000, r: 80 },
  { id: 'pts30', name: 'Trentamila', txt: 'Fai 30.000 punti in una gara', ok: (s, r) => r && r.total >= 30000, r: 250 },
  { id: 'millet1k', name: 'Granaio', txt: 'Raccogli 1.000 spighe in tutto', ok: s => s.millet >= 1000, r: 150 },
  { id: 'hits50', name: 'Lanciatore', txt: 'Colpisci 50 avversarie in tutto', ok: s => s.hits >= 50, r: 150 },
  { id: 'gold3', name: 'Cercatore', txt: "Trova le 3 piume d'oro di un percorso", ok: () => Object.values(P.gold).some(m => m === 7), r: 150 },
  { id: 'goldAll', name: 'Collezionista', txt: "Trova le piume d'oro di Tropici Selvaggi, Roma e Gran Tour", ok: () => ['s100', 'roma', 'giro'].every(k => P.gold[k] === 7), r: 500 },
  { id: 'roma', name: 'Turista a Roma', txt: 'Completa la Visita Roma', ok: s => s.roma >= 1, r: 60 },
  { id: 'clean', name: 'Senza un graffio', txt: 'Vinci senza farti colpire', ok: s => s.clean >= 1, r: 120 },
  { id: 'lvl5', name: 'Pilota esperto', txt: 'Raggiungi il livello 5', ok: () => P.lvl >= 5, r: 150 },
  { id: 'lvl10', name: 'Pilota leggendario', txt: 'Raggiungi il livello 10', ok: () => P.lvl >= 10, r: 400 },
  { id: 'francobolli', name: 'Posta in arrivo', txt: 'Raccogli tutti e sei i francobolli del Gran Tour in una sola gara', ok: (s, run) => run.girocompleto > 0, r: 200 },
  { id: 'stagioni', name: 'Quattro stagioni', txt: 'Vedi Antigravità in primavera, d’estate, in autunno e in inverno', ok: () => { try { return +localStorage.pulli_stagioni === 15; } catch { return false; } }, r: 200 },
  { id: 'streak3', name: 'Tre giorni di fila', txt: 'Completa la sfida del giorno 3 giorni di fila', ok: () => P.streak >= 3, r: 150 },
  { id: 'streak7', name: 'Una settimana', txt: 'Completa la sfida del giorno 7 giorni di fila', ok: () => P.streak >= 7, r: 400 },
  { id: 'buy', name: 'Nuovo look', txt: "Compra qualcosa in officina", ok: s => s.buys >= 1, r: 40 },
];
function checkAch(run = {}) { const out = []; for (const a of ACH) if (!P.ach[a.id] && a.ok(P.stats, run)) { P.ach[a.id] = 1; P.piume += a.r; out.push(a); } return out; }

// ---------- garage ----------
export const PAINTS = [
  { id: 'originale', name: 'Colori del kart', own: true, col: 0xe9e8ea, m: 0.85, r: 0.22, cost: 0, lvl: 1 },
  { id: 'platino', name: 'Platino', col: 0xe9e8ea, m: 0.85, r: 0.22, cost: 0, lvl: 1 },
  { id: 'rosso', name: 'Rosso corsa', col: 0xd8231c, m: 0.35, r: 0.25, cost: 150, lvl: 1 },
  { id: 'laguna', name: 'Azzurro laguna', col: 0x18b6d8, m: 0.4, r: 0.22, cost: 150, lvl: 1 },
  { id: 'smeraldo', name: 'Verde smeraldo', col: 0x0f9d58, m: 0.5, r: 0.22, cost: 200, lvl: 2 },
  { id: 'mango', name: 'Giallo mango', col: 0xffc21a, m: 0.3, r: 0.25, cost: 200, lvl: 2 },
  { id: 'fenicottero', name: 'Rosa fenicottero', col: 0xff7fb0, m: 0.35, r: 0.25, cost: 250, lvl: 3 },
  { id: 'tramonto', name: 'Viola tramonto', col: 0x7b3fd1, m: 0.6, r: 0.2, cost: 300, lvl: 3 },
  { id: 'notte', name: 'Nero notte', col: 0x15171d, m: 0.7, r: 0.18, cost: 350, lvl: 4 },
  { id: 'oro', name: 'Oro zecchino', col: 0xffc845, m: 1, r: 0.16, cost: 800, lvl: 6 },
  { id: 'arcobaleno', name: 'Arcobaleno', col: 0xff4d4d, m: 0.5, r: 0.2, cost: 1500, lvl: 8, rainbow: true },
];
export const TRAILS = [
  { id: 'nessuna', name: 'Nessuna scia', cost: 0, lvl: 1 },
  { id: 'petali', name: 'Petali di ibisco', cost: 200, lvl: 1, cols: [0xff5a7a, 0xff8fb0, 0xfff0f5] },
  { id: 'stelle', name: 'Stelline', cost: 300, lvl: 2, cols: [0xfff3a0, 0xffffff, 0xffd23f], star: true },
  { id: 'bolle', name: 'Bolle di mare', cost: 300, lvl: 3, cols: [0xbff4ff, 0x8fe3ff, 0xffffff] },
  { id: 'piume', name: 'Piume di calopsita', cost: 400, lvl: 4, cols: [0xffe680, 0xf4f1ea, 0xff9a5a] },
  { id: 'fuoco', name: 'Fiamme', cost: 500, lvl: 5, cols: [0xff4d1a, 0xffa31a, 0xffe14d] },
  { id: 'arcobaleno', name: 'Arcobaleno', cost: 900, lvl: 7, cols: [0xff4d4d, 0xffa31a, 0xffe14d, 0x4dd36b, 0x4da6ff, 0x9b5bff], star: true },
];
// hats and accessories for both travellers (built from simple rounded shapes, sitting on top of the head)
export const HATS = [
  { id: 'nessuno', name: 'Nessuno', cost: 0, lvl: 1 },
  { id: 'fiori', name: 'Corona di fiori', cost: 250, lvl: 2 },
  { id: 'lei', name: 'Collana hawaiana', cost: 250, lvl: 2 },
  { id: 'paglia', name: 'Cappello di paglia', cost: 350, lvl: 3 },
  { id: 'elmetto', name: 'Casco da corsa', cost: 450, lvl: 4 },
  { id: 'corona', name: 'Corona d\'oro', cost: 1000, lvl: 6 },
];
const hatMat = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.6 });
function buildHat(id, R) {
  const g = new THREE.Group(), add = (geo, m, x, y, z, rx = 0, ry = 0, rz = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); o.rotation.set(rx, ry, rz); o.castShadow = true; g.add(o); return o; };
  if (id === 'fiori' || id === 'lei') { const cols = [0xff5a7a, 0xffd23f, 0xffffff, 0xff8a3d, 0xb05bff], n = id === 'lei' ? 16 : 12, r = id === 'lei' ? 0.2 : R * 0.95;
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2, m = hatMat(cols[i % cols.length]); const f = add(new THREE.SphereGeometry(id === 'lei' ? 0.045 : 0.05, 8, 6), m, Math.cos(a) * r, 0, Math.sin(a) * r); f.scale.set(1, 0.6, 1);
      if (i % 2 === 0) add(new THREE.SphereGeometry(0.035, 6, 4), hatMat(0x3f8a32), Math.cos(a + 0.2) * r, -0.01, Math.sin(a + 0.2) * r).scale.set(1.3, 0.4, 0.8); }
    g.position.y = id === 'lei' ? 0.47 : R * 0.72; if (id === 'fiori') g.rotation.x = -0.2; g.userData.onTorso = id === 'lei'; return g; }
  if (id === 'paglia') { const straw = new THREE.MeshStandardMaterial({ color: 0xe8c776, roughness: 0.9 });
    add(new THREE.CylinderGeometry(R * 1.75, R * 1.85, 0.025, 28), straw, 0, 0, 0); add(new THREE.CylinderGeometry(R * 0.82, R * 0.95, R * 0.55, 24), straw, 0, R * 0.28, 0);
    add(new THREE.CylinderGeometry(R * 0.96, R * 0.97, 0.06, 24), hatMat(0xd8231c), 0, 0.05, 0); g.position.y = R * 0.78; g.rotation.x = -0.12; return g; }
  if (id === 'elmetto') { add(new THREE.SphereGeometry(R * 1.42, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.5), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.25, clearcoat: 1 }), 0, 0, 0);
    add(new THREE.TorusGeometry(R * 1.42, 0.03, 8, 36, Math.PI), hatMat(0xe0352b), 0, 0.005, 0, 0, Math.PI / 2, 0); add(new THREE.TorusGeometry(R * 1.42, 0.022, 8, 40), hatMat(0xe0352b), 0, 0, 0, Math.PI / 2); g.scale.y = 1.12; g.position.set(0, R * 0.42, -R * 0.12); g.rotation.x = -0.22; return g; }
  if (id === 'corona') { const gold = new THREE.MeshStandardMaterial({ color: 0xffc845, metalness: 1, roughness: 0.2, emissive: 0x6a4500, emissiveIntensity: 0.3 });
    add(new THREE.CylinderGeometry(R * 0.62, R * 0.58, 0.12, 20, 1, true), gold, 0, 0.06, 0);
    for (let i = 0; i < 7; i++) { const a = i / 7 * Math.PI * 2; add(new THREE.ConeGeometry(0.035, 0.11, 6), gold, Math.cos(a) * R * 0.6, 0.17, Math.sin(a) * R * 0.6); add(new THREE.SphereGeometry(0.02, 6, 4), hatMat([0xff2a4a, 0x2a8aff, 0x2acc6a][i % 3]), Math.cos(a) * R * 0.63, 0.07, Math.sin(a) * R * 0.63); }
    g.position.y = R * 0.86; g.rotation.x = -0.15; return g; }
  return g;
}
// cosplay costumes for her (the 3D pieces live in actors.js)
// costumes are free for now (to try them out)
export const COS = [
  { id: 'calopsita', name: 'Calopsita', cost: 0, lvl: 1 },
  { id: 'maga', name: 'Maghetta delle stelle', cost: 0, lvl: 1 },
  { id: 'gattina', name: 'Gattina arancione', cost: 0, lvl: 1 },
  { id: 'piratessa', name: 'Piratessa', cost: 0, lvl: 1 },
  { id: 'kimono', name: 'Kimono dei fiori', cost: 0, lvl: 1 },
  { id: 'fata', name: 'Fata del bosco', cost: 0, lvl: 1 },
  { id: 'astronauta', name: 'Astronauta', cost: 0, lvl: 1 },
  { id: 'guerriera', name: 'Guerriera delle piume', cost: 0, lvl: 1 },
  { id: 'monaca', name: 'Strega delle erbe', cost: 0, lvl: 1 },
  { id: 'falena', name: 'Dama delle falene', cost: 0, lvl: 1 },
  { id: 'alba', name: "Fata dell'alba", cost: 0, lvl: 1 },
  { id: 'felina', name: 'Ladra felina', cost: 0, lvl: 1 },
  { id: 'diavoletta', name: 'Diavoletta in vernice', cost: 0, lvl: 1 },
  { id: 'dama', name: 'Dama in nero', cost: 0, lvl: 1 },
  { id: 'abito_nero', name: 'Rosa di Mezzanotte', cost: 0, lvl: 1 },
  { id: 'mirtilla', name: 'Mirtilla', cost: 0, lvl: 1 }, // she sits beside Gabri; Biscotto in the wagon can come along or not (no effect on points)
].filter(c => !inAttesa('cos', c.id)); // who still waits for a yes is not shown (tessere.js)
// cosplay for him (Gabri)
export const COSM = [
  { id: 'base', name: 'Gabri', cost: 0, lvl: 1 },
  { id: 'comandante', name: 'Comandante delle mongolfiere', cost: 0, lvl: 1 },
  { id: 'impiegato', name: 'Capitan Brina', cost: 0, lvl: 1 },
  { id: 'stregone', name: 'Astronomo delle comete', cost: 0, lvl: 1 },
  { id: 'elfo', name: 'Arciere elfico', cost: 0, lvl: 1 },
  { id: 'arciere', name: "Arciere d'autunno", cost: 0, lvl: 1 },
  { id: 'rovi', name: 'Principe dei rovi', cost: 0, lvl: 1 },
  { id: 'laguna', name: 'Agente Laguna', cost: 0, lvl: 1 },
].filter(c => !inAttesa('cosm', c.id) && (c.id !== 'elfo' || inAttesa('cosm', 'arciere')));
// karts: original designs modelled in Blender (free for now, to try them out)
export const KARTS = [
  { id: 'spider', name: 'PULLI Spider', cost: 0, lvl: 1 },
  { id: 'cometa', name: 'Cometa Volante', cost: 0, lvl: 1 },
  { id: 'acciaio', name: "Saetta d'Acciaio", cost: 0, lvl: 1 },
  { id: 'panzer', name: 'Carro Armato', cost: 0, lvl: 1 },
  { id: 'aereo', name: 'Finto Aereo', cost: 0, lvl: 1 },
  { id: 'notturna', name: 'Roadster Notturna', cost: 0, lvl: 1 },
  { id: 'aurora', name: 'Cabrio Aurora', cost: 0, lvl: 1 },
  { id: 'freccia', name: 'Freccia Laguna', cost: 0, lvl: 1 },
  { id: 'cocco', name: 'Cocco Buggy', cost: 0, lvl: 1 },
  { id: 'gelato', name: 'Gelato Retrò', cost: 0, lvl: 1 },
  { id: 'banana', name: 'Banana Sbucciata', cost: 0, lvl: 1 },
  { id: 'torta', name: 'Torta di Compleanno', cost: 0, lvl: 1 },
  { id: 'luna', name: 'Luna e Pianeti', cost: 0, lvl: 1 },
  { id: 'glitter', name: 'Glitterato', cost: 0, lvl: 1 },
  { id: 'ombra', name: 'Ombra Laguna', cost: 0, lvl: 1 },
  { id: 'ufficio', name: 'Ufficio Volante', cost: 0, lvl: 1 },
  { id: 'nocciolina', name: 'Nocciolina Turbo', cost: 0, lvl: 1 },
  { id: 'delorean', name: 'DeLorean', cost: 0, lvl: 1 },
  { id: 'slitta', name: 'Slitta di Babbo Natale', cost: 0, lvl: 1 },
];
// some looks come with a kart of their own: picking the look picks the kart, leaving it brings the old kart back.
// Any kart can still be chosen by hand in the Kart tab, and then it stays.
const LOOK_KART = { laguna: 'ombra', mirtilla: 'nocciolina' };
// who drives: the couple, or Mirtilla on her own (then her dog rides in the wagon)
export const PILOTS = [
  { id: 'coppia', name: 'Gabri e Lei', cost: 0, lvl: 1 },
  { id: 'mirtilla', name: 'Mirtilla', cost: 0, lvl: 1 },
];
if (P.pilota === 'mirtilla') { P.cos = 'mirtilla'; P.pilota = 'coppia'; } // Mirtilla moved from the Pilota tab to the girls
const kidDrives = () => false, herKid = () => P.cos === 'mirtilla', buddyNow = () => herKid() && P.buddy === 'mirtilla' ? 'biscotto' : P.buddy;
function applyPilot() { applyCostume(); applyHair(); applyBuddy(); pairKart(); }
function pairKart() { const k = LOOK_KART[P.cosM] || (herKid() ? LOOK_KART.mirtilla : null), old = P.kart;
  if (k && P.kart !== k) { if (!Object.values(LOOK_KART).includes(P.kart)) P.kart0 = P.kart; P.kart = k; } else if (!k && P.kart0) { P.kart = P.kart0; P.kart0 = ''; }
  if (P.kart !== old) applyKart(ok => toast(ok ? 'Kart: ' + KARTS.find(x => x.id === P.kart).name : 'Kart non caricato, riprova', ok ? undefined : '#c8443a')); }
// the motto under the name
const PLATE = { base: 'Con bovaro e calopsita', impiegato: "Il freddo è solo un'opinione" };
export const kartId = () => P.kart;
export function applyKart(done) { setKart(KARTS.some(k => k.id === P.kart) ? P.kart : 'spider', done); }
// hang gliders for the big jumps and the flying challenge: only the look changes
export const GLIDERS = [
  { id: 'classico', name: 'Vela Laguna', cost: 0, lvl: 1 },
  { id: 'piuma', name: 'Piume di Calopsita', cost: 0, lvl: 1 },
  { id: 'petali', name: 'Petali in Fiore', cost: 0, lvl: 1 },
  { id: 'stelle', name: 'Vela di Stelle', cost: 0, lvl: 1 },
  { id: 'foglia', name: 'Foglia Tropicale', cost: 0, lvl: 1 },
];
// who rides along in the little wagon beside the kart
export const BUDDIES = [
  { id: 'mirtilla', name: 'Mirtilla e Biscotto', cost: 0, lvl: 1 },
  { id: 'biscotto', name: 'Solo Biscotto', cost: 0, lvl: 1 },
  { id: 'nessuno', name: 'Senza vagoncino', cost: 0, lvl: 1 },
];
export function applyBuddy(done) { setBuddy(BUDDIES.some(b => b.id === P.buddy) ? buddyNow() : 'mirtilla', done); }
export function applyGlider(done) { setGlider(P.glider, done); }
// hair colours for her and for him (free): one of the list or a colour of your own ('#rrggbb'); they stay with every costume
export function applyHair() { setHair(passenger, herKid() ? 'originale' : P.hair); setHair(driver, kidDrives() ? 'originale' : P.hairM); }
// the greeting bubbles at the start: each one introduces the look chosen in the garage (no voice)
// every character introduces itself with its own name
const SAY = { base: 'Gabri', comandante: 'il Comandante delle mongolfiere', impiegato: 'Capitan Brina', stregone: "l'Astronomo delle comete", elfo: "l'Arciere elfico", arciere: "l'Arciere d'autunno", rovi: 'il Principe dei rovi', laguna: "l'Agente Laguna",
  calopsita: 'la Calopsita', maga: 'la Maghetta delle stelle', gattina: 'la Gattina arancione', piratessa: 'la Piratessa', kimono: 'la ragazza del Kimono dei fiori', fata: 'la Fata del bosco', astronauta: "l'Astronauta",
  guerriera: 'la Guerriera delle piume', monaca: 'la Strega delle erbe', falena: 'la Dama delle falene', alba: "la Fata dell'alba", felina: 'la Ladra felina', diavoletta: 'la Diavoletta in vernice', dama: 'la Dama in nero', abito_nero: 'Rosa di Mezzanotte', mirtilla: 'Mirtilla' };
// the race music follows the looks in the car: the agents get spy jazz, the others a song of their own world
const THEME_HER = { piratessa: 'pirate', maga: 'magic', fata: 'magic', falena: 'mystic', alba: 'magic', kimono: 'kimono', dama: 'tango', astronauta: 'space', guerriera: 'hero', monaca: 'celtic', gattina: 'cute', mirtilla: 'cute', felina: 'spy', diavoletta: 'funky', abito_nero: 'spy', mezzanotte: 'spy' };
const THEME_HIM = { laguna: 'spy', comandante: 'hero', stregone: 'mystic', elfo: 'celtic', arciere: 'celtic', rovi: 'celtic', impiegato: 'pirate' };
export function musicTheme() { if (P.cosM === 'laguna' || P.cos === 'abito_nero') return 'spy'; return THEME_HER[P.cos] || THEME_HIM[P.cosM] || ''; }
export function greetings() { return ['Ciao, sono ' + (SAY[P.cosM] || 'Gabri') + '!', 'Ciao, sono ' + (SAY[P.cos] || 'la Calopsita') + '!']; }
export function applyCostume() { setPilot(kidDrives()); if (passenger && passenger.outfitG) wearCostume(passenger, COS.some(c => c.id === P.cos) ? P.cos : 'calopsita'); if (driver && driver.outfitG) wearCostume(driver, kidDrives() ? 'mirtilla' : COSM.some(c => c.id === P.cosM) ? P.cosM : 'base'); applyHat(); }
// Gabri's own hair is narrower than the costumes' and has a tall quiff: hats to his measure [width, height, depth, how much higher]
const SU_GABRI = { elmetto: [0.78, 0.78, 0.8, 0], fiori: [0.9, 1, 0.85, 0], paglia: [1, 1.5, 1, 0], corona: [1, 1, 1, 0.07] };
const worn = [];
export function applyHat() {
  for (const w of worn) w.parent && w.parent.remove(w); worn.length = 0;
  if (!P.hat || P.hat === 'nessuno') return;
  for (const p of [driver, passenger]) { if (!p || !p.head || (p === passenger ? ['maga', 'piratessa', 'mirtilla', 'guerriera', 'monaca', 'falena', 'alba'].includes(P.cos) : ['comandante', 'impiegato', 'stregone', 'arciere', 'rovi'].includes(P.cosM))) continue; const h = buildHat(P.hat, 0.275); const s = p === driver && P.cosM === 'base' && !kidDrives() && SU_GABRI[P.hat]; if (s) { h.scale.set(h.scale.x * s[0], h.scale.y * s[1], h.scale.z * s[2]); h.position.y += s[3]; } (h.userData.onTorso ? (p.body || p.torso) : p.head).add(h); toonAll(h); worn.push(h); }
}
export function applyPaint() {
  const p = PAINTS.find(x => x.id === P.paint) || PAINTS[0]; paint.color.setHex(p.col); paint.metalness = p.m; paint.roughness = p.r; paint.userData.rainbow = !!p.rainbow; paint.userData.own = !!p.own;
}
export const trailOf = () => { const t = TRAILS.find(x => x.id === P.trail); return t && t.cols ? t : null; };

// ---------- the race in progress ----------
export let run = null;
export function startRun(ctx) {
  const key = routeKey(ctx.sec, ctx.track);
  run = { ...ctx, key, vortex: 0, nested: 0, coin: 0, magic: 0, score: 0, combo: 0, comboT: 0, maxCombo: 0, millet: 0, drift: 0, ultra: 0, hits: 0, bumps: 0, tricks: 0, glides: 0, boxes: 0, frenzy: 0, gold: 0, overtake: 0, hurt: 0, rocket3: 0, ...Object.fromEntries(MIE.map(k => [k, 0])),
    mod: ctx.daily ? dailyInfo().mod.id : null, missions: missionsFor(key).map(m => ({ ...m, done: false })), log: {} };
  renderScore(true);
  return run;
}
export const mod = id => run && run.mod === id;
const comboWin = () => mod('combo') ? 7 : 3.5;
export function ev(type, n = 1) {
  if (!run || run.over) return 0;
  if (type === 'hurt') { run.hurt++; if (run.combo >= 5) pop('Combo persa', '#ff8a7a'); run.combo = 0; run.comboT = 0; renderScore(); return 0; }
  const counters = { vortex: 'vortex', millet: 'millet', hit: 'hits', bump: 'bumps', trick: 'tricks', glide: 'glides', box: 'boxes', frenzy: 'frenzy', gold: 'gold', overtake: 'overtake', coin: 'coin', magic: 'magic' };
  if (counters[type]) run[counters[type]] += n; else if (MIE.includes(type)) run[type] += n;
  if (type.startsWith('drift')) { run.drift++; if (type === 'drift3') run.ultra++; }
  if (type === 'rocket3') run.rocket3 = 1;
  let base = (PTS[type] || 0) * n; if (type === 'millet' && mod('spighe')) base *= 3;
  if (!base) { if (MIE.includes(type)) liveMissions(); return 0; }
  run.combo++; run.comboT = comboWin(); run.maxCombo = Math.max(run.maxCombo, run.combo); if (run.combo % 5 === 0 && comboHook) comboHook(run.combo);
  const mult = comboMult(), pts = Math.round(base * mult);
  run.score += pts; run.log[type] = (run.log[type] || 0) + pts;
  if (type !== 'millet') pop((NAMES[type] || '') + ' +' + pts, '#fff');
  liveMissions(); renderScore();
  return pts;
}
let comboHook = null; export const onCombo = f => { comboHook = f; };
export const comboMult = () => run ? Math.min(3, 1 + Math.floor(run.combo / 5) * 0.25) : 1;
export function tick(dt) {
  if (!run || run.over) return;
  if (run.comboT > 0) { run.comboT -= dt; if (run.comboT <= 0) { run.comboT = 0; if (run.combo >= 5) pop('Combo ×' + run.combo + ' chiusa!', '#ffc93c'); run.combo = 0; } renderCombo(); }
}
function mVal(m, endPos) {
  const d = mDef(m.id); if (d.pos) return endPos && endPos <= m.n ? m.n : 0;
  if (d.k === 'clean') return endPos && run.hurt === 0 ? 1 : 0;
  if (d.end) return endPos ? run[d.k] || 0 : 0;
  return run[d.k];
}
function liveMissions() {
  for (const m of run.missions) if (!m.done && !mDef(m.id).pos && !mDef(m.id).end && m.id !== 'clean' && mVal(m) >= m.n) m.done = true;
}

// ---------- end of the race ----------
export function finishRun({ pos, stars, seeds, time, nested, classe = 150 }) {
  if (!run) return null; run.over = true; run.nested = nested ? 1 : 0;
  const s = P.stats, key = run.key;
  for (const m of run.missions) if (!m.done && mVal(m, pos) >= m.n) m.done = true;
  const posBonus = [2500, 1600, 1100, 700, 400][pos - 1] || 300, nestBonus = run.nested ? 1000 : 0, starBonus = stars * 400, cleanBonus = run.hurt === 0 ? 800 : 0;
  const total = Math.round((run.score + posBonus + nestBonus + starBonus + cleanBonus) * ({ 100: 0.9, 200: 1.15 }[classe] || 1)); run.total = total; // the faster class is worth more
  const bestPrev = P.best[key] || 0, newBest = total > bestPrev; if (newBest) P.best[key] = total;
  s.races++; if (pos === 1) s.wins++; s.millet += run.millet; s.drifts += run.drift; s.ultra += run.ultra; s.hits += run.hits; s.tricks += run.tricks; s.glides += run.glides;
  if (run.rocket3) s.perfect++; if (stars >= 5) s.five++; if (key === 'roma') s.roma++; if (key === 's300') s.marathon++; if (pos === 1 && run.hurt === 0) s.clean++;
  // feathers: challenges, a share of the score, the daily challenge
  let gain = Math.round(total / 400); const miss = [];
  const L = missionsFor(key);
  run.missions.forEach((m, i) => { if (m.done) { const r = mReward(m); gain += r; const nm = newMission(key, m.t + 1, L.map(x => x.id)); miss.push({ txt: mTxt(m), done: true, r, next: mTxt(nm) }); L[i] = nm; } else miss.push({ txt: mTxt(m), done: false, have: Math.min(mVal(m, pos), m.n), n: mDef(m.id).pos ? 1 : m.n }); });
  let daily = null;
  if (run.daily) { const d = dailyInfo(); const was = P.daily[d.date] === true; daily = { target: d.target, got: total >= d.target, first: false, mod: d.mod };
    if (!was) { if (total >= d.target) { const y = new Date(); y.setDate(y.getDate() - 1); P.streak = P.lastDaily === today(y) ? P.streak + 1 : 1; P.lastDaily = d.date; P.daily[d.date] = true; P.daily[d.date + '_s'] = total; gain += 120 + 20 * Math.min(P.streak, 7); daily.first = true; } else P.daily[d.date] = Math.max(+P.daily[d.date] || 0, total); }
    daily.streak = P.streak; }
  // XP and levels (each level up gives feathers)
  const lvl0 = P.lvl, xp0 = P.xp; P.xp += total; const ups = [];
  while (P.xp >= xpNeed(P.lvl)) { P.xp -= xpNeed(P.lvl); P.lvl++; const r = 100 + 25 * P.lvl; gain += r; ups.push({ lvl: P.lvl, r, unlock: [...KARTS, ...PAINTS, ...TRAILS, ...HATS, ...COS, ...COSM].filter(x => x.lvl === P.lvl).map(x => x.name) }); }
  P.piume += gain;
  const ach = checkAch(run);
  save();
  return { run, pos, stars, posBonus, nestBonus, starBonus, cleanBonus, total, bestPrev, newBest, miss, daily, lvl0, xp0, ups, gain, ach };
}
// rare cockatiels hatched from the magic egg: a collection of 6
export function rareGot(id) { const isNew = !P.rare[id]; P.rare[id] = (P.rare[id] || 0) + 1; if (isNew) P.piume += 50; save(); return isNew; }
export const rareHave = () => Object.keys(P.rare);
// the two games with the eggs (giochi.js)
export const GIOCHI = { 209: { nome: 'Uova al nido', cosa: 'Un ciliegio, una fionda e sette nidi: due uova tue nello stesso nido, e nascono i pulcini. Vince chi ne ha di più!' }, 201: { nome: 'Pallavolo', cosa: 'Due deltaplani, una rete e sempre più uova: rimandale di là col tappeto elastico. Perde chi ne spiaccica 15!' }, 202: { nome: 'Battaglia', cosa: 'Tre uova legate al kart, novanta secondi: ogni uovo che rompi agli altri è un pulcino che ti segue. Vince chi ne ha di più!' }, 203: { nome: 'Vassoio', cosa: 'Un vassoio d’argento in bilico sulla cioccolata calda. Sportellate col turbo, zuccherini e biscotti: vince chi resta su per ultimo!' }, 207: { nome: 'Lago ghiacciato', cosa: 'Cinque giri cortissimi, tutti in derapata. Attento alle palle di neve!' }, 208: { nome: 'Fuga sul ghiaccio', cosa: 'Salta da una lastra all’altra prima che si spacchi e butta in acqua gli altri: vince chi sale per primo sulla nave!' }, 204: { nome: 'Poker', cosa: 'Cinque carte contro la calopsita: cambia quelle che vuoi e punta le tue piume.' }, 205: { nome: 'Coppie', cosa: 'Due carte uguali che si toccano volano via. Svuota il tavolo!' }, 206: { nome: 'Ti ricordi?', cosa: 'Guarda bene dove sono, poi trova le coppie. Hai tre uova: ogni errore ne rompe una.' } };
export function premio(n) { P.piume += n; save(); } // feathers won in the games with the eggs
export function goldGot(key, i) { const had = (P.gold[key] || 0) >> i & 1; if (!had) { P.gold[key] = (P.gold[key] || 0) | 1 << i; P.piume += 30; save(); } return !had; }
export const goldMask = key => P.gold[key] || 0;
export const bestScore = key => P.best[key] || 0;

// ---------- HUD ----------
const css = document.createElement('style'); css.textContent = `
#scoreBox{position:absolute;top:calc(130px + env(safe-area-inset-top));left:14px;text-align:left;display:none;font:900 20px Nunito,sans-serif;color:#fff;text-shadow:0 2px 6px rgba(0,0,0,.5);font-variant-numeric:tabular-nums}
#hud.racing #scoreBox{display:block}#scoreBox small{font-size:11px;opacity:.85;display:block;margin-top:-3px}
#comboBox{margin-top:4px;display:inline-block;background:linear-gradient(90deg,#ff9f43,#ff6b57);border-radius:12px;padding:2px 9px;font-size:15px;opacity:0;transform:scale(.6);transition:opacity .2s,transform .25s cubic-bezier(.2,1.6,.4,1);position:relative;overflow:hidden}
#comboBox.on{opacity:1;transform:scale(1)}#comboBox i{position:absolute;left:0;bottom:0;height:3px;background:#fff;opacity:.85}
#comboBox.big{background:linear-gradient(90deg,#c45ab3,#ff7aa8)}
#ptPop{position:absolute;top:calc(176px + env(safe-area-inset-top));left:14px;font:900 15px Nunito,sans-serif;text-shadow:0 2px 6px rgba(0,0,0,.6);opacity:0;white-space:nowrap}
#ptPop.go{animation:ptUp .9s ease-out}@keyframes ptUp{0%{opacity:0;transform:translateY(8px) scale(.8)}15%{opacity:1;transform:none}75%{opacity:1}100%{opacity:0;transform:translateY(-14px)}}
#mChips{position:absolute;left:14px;top:calc(206px + env(safe-area-inset-top));display:none;flex-direction:column;gap:4px;max-width:46vw}
#mChips div{font:800 11px Nunito,sans-serif;background:rgba(0,0,0,.32);color:#fff;border-radius:10px;padding:3px 8px;transition:all .4s}
#mChips div.ok{background:rgba(46,170,80,.85)}#mChips div b{color:#ffc93c}
#hud.racing.fade #mChips{opacity:.45}
#toast{position:fixed;left:50%;top:calc(30% + env(safe-area-inset-top));transform:translate(-50%,-10px);font:900 15px Nunito,sans-serif;color:#fff;background:rgba(30,140,70,.92);border-radius:16px;padding:8px 16px;opacity:0;transition:all .35s;z-index:4;pointer-events:none;white-space:nowrap;max-width:92vw;overflow:hidden;text-overflow:ellipsis}
#toast.show{opacity:1;transform:translate(-50%,0)}
`; document.head.appendChild(css);
const hud = $('hud');
hud.insertAdjacentHTML('beforeend', '<div id="scoreBox"><span id="scoreN">0</span><small>punti</small><div id="comboBox"><span id="comboN">Combo ×0</span><i id="comboT"></i></div></div><div id="ptPop"></div><div id="mChips"></div>');
document.body.insertAdjacentHTML('beforeend', '<div id="toast"></div><div id="objCard"></div>');
// start of a race: the name of the course and what one is about to see
export function showObjectives(on) { const c = $('objCard'); if (on && run) c.innerHTML = `<b>${document.querySelector('#dist button.sel b')?.textContent || ROUTE_NAME[run.key] || ''}</b><span>${DETTO[+(document.querySelector('#dist button.sel')?.dataset.sec)] || ''}</span>`; c.classList.toggle('show', !!on); }
let shownScore = 0;
function renderScore(reset) { if (!run) return; if (reset) shownScore = 0; $('scoreN').textContent = fmtN(run.score); renderCombo(); }
function renderCombo() { if (!run) return; const b = $('comboBox'), on = run.combo >= 2; b.classList.toggle('on', on); b.classList.toggle('big', run.combo >= 20); if (on) { $('comboN').textContent = 'Combo ' + run.combo + ' · ×' + comboMult().toFixed(2).replace(/\.?0+$/, '').replace('.', ','); $('comboT').style.width = (100 * run.comboT / comboWin()) + '%'; } }
function pop(t, c) { const e = $('ptPop'); e.textContent = t; e.style.color = c; e.classList.remove('go'); void e.offsetWidth; e.classList.add('go'); }
let toastT = 0; export function toast(t, col) { if (document.getElementById('hud').classList.contains('racing') && !/nido|rara|Piuma/.test(t)) return; const e = $('toast'); e.textContent = t; e.style.background = col || 'rgba(29,17,48,.86)'; e.classList.add('show'); clearTimeout(toastT); toastT = setTimeout(() => e.classList.remove('show'), 2200); }
function renderMissionChips() { if (!run) return; $('mChips').innerHTML = run.missions.map(m => { const d = mDef(m.id), v = d.pos || m.id === 'clean' ? null : Math.min(mVal(m), m.n); return `<div class="${m.done ? 'ok' : ''}">${mTxt(m)}${v !== null && m.n > 1 && !m.done ? ` <b>${d.k === 'score' ? Math.floor(100 * v / m.n) + '%' : v + '/' + m.n}</b>` : ''}</div>`; }).join(''); }

// ---------- menus: level and feathers, the chosen course, the workshop, the goals ----------
export function renderProfile() {
  const pb = $('profBar'); if (!pb) return;
  pb.innerHTML = `<span>Livello ${P.lvl}<i><u style="width:${Math.round(100 * P.xp / xpNeed(P.lvl))}%"></u></i></span><b aria-label="Piume">${PIUMA}${fmtN(P.piume)}</b>`;
  for (const id of ['streak3', 'streak7']) { const i = ACH.findIndex(a => a.id === id); if (i >= 0 && !P.ach[id]) ACH.splice(i, 1); } // the daily challenge is gone: its goals stay only for those who reached them
}
const DETTO = { 92: 'Tutti i mondi in una gara sola', 100: 'Scimmie, delfini, fenicotteri e un pavone gigante', 90: 'Dal Colosseo alla Carbonara gigante', 95: 'Grattacieli, metropolitana e un acquario da attraversare', 91: 'Di notte, a tempo di musica, fino alle stelle', 99: 'Dal Big Bang all’uomo in due minuti', 96: 'Sabbie mobili e una montagna che parla', 101: 'L’autore scrive, la favola prende vita', 102: 'Chi c’è sotto il lenzuolo? Sei invitati, cinque indizi', 103: 'Dal bosco delle briciole alla casa della strega', 104: 'Una città che si piega e uno specchio da attraversare', 97: 'Lago ghiacciato, pista da bob e caverna di ghiaccio', 98: 'Lava viva e colonne di basalto che si alzano', 93: 'In groppa alle balene, sotto gli aquiloni', 94: 'Coccodrilli, cascate e nuvole di zucchero filato', 30: 'Col deltaplano giù per la valle', 89: 'Tra le isole e in mezzo alle nuvole' };
export function renderRouteInfo(sec, track) {
  const el = $('routeInfo'), gi = GIOCHI[sec]; if (!el) return; const nome = document.querySelector(`#dist button[data-sec="${sec}"] b`)?.textContent; if (gi) { el.innerHTML = `<b>${nome || gi.nome}</b><span>${gi.cosa}</span>`; return; }
  const key = routeKey(sec, track), n = [0, 1, 2].filter(i => goldMask(key) >> i & 1).length, R = [];
  if (P.best[key]) R.push('Record ' + fmtN(P.best[key]) + ' punti'); if (n) R.push("Piume d'oro " + n + ' su 3');
  el.innerHTML = `<b>${nome || ROUTE_NAME[key]}</b><span>${DETTO[sec] || ''}</span>${R.length ? `<em>${R.join(' · ')}</em>` : ''}`;
}

// the workshop: one list that scrolls with the finger, kind after kind; the four buttons on top are its bookmarks. It is built once: afterwards only frames and prices change, so a touch costs nothing
const CAT = { chi: ['cos', 'cosm'], pelo: ['hair', 'hairm'], kart: ['kart', 'paint', 'buddy'], extra: ['glider', 'trail', 'hat'] }, DI = {}; for (const c in CAT) for (const t of CAT[c]) DI[t] = c;
const TIPO = { cos: 'Lei', cosm: 'Lui', hair: 'Capelli di lei', hairm: 'Capelli di lui', kart: 'Modelli', paint: 'Vernici', buddy: 'Vagoncino', glider: 'Deltaplani', trail: 'Scie', hat: 'Cappelli' };
const MIO = { id: 'mio', name: 'Colore a scelta' }, LISTE = { cos: COS, cosm: COSM, kart: KARTS, paint: PAINTS, buddy: BUDDIES, glider: GLIDERS, trail: TRAILS, hat: HATS, hair: [...HAIR, MIO], hairm: [...HAIR, MIO] };
const HAIR0 = { hair: '#120f1a', hairm: '#ffb92e' }, ARCO = 'conic-gradient(#ff5a5a,#ffe14a,#5ad66a,#4aa8ff,#c86aff,#ff5a5a)', hex6 = n => '#' + n.toString(16).padStart(6, '0'), chiaro = v => /^#/.test(v);
for (const [i, x] of P.owned.entries()) if (P.owned.indexOf(x) !== i) P.piume += LISTE[x.split(':')[0]]?.find(q => q.id === x.split(':')[1])?.cost || 0; P.owned = [...new Set(P.owned)]; // (for a while a thing could be paid twice: what was paid too much comes back)
let gTab = 'cos', prova = null; export const garageTab = () => gTab; // gTab: the kind one is choosing among. prova: something not yet unlocked that is only being tried on
const lista = t => t === 'buddy' && herKid() ? BUDDIES.slice(1) : LISTE[t], mia = (t, it) => !it.cost || P.owned.includes(t + ':' + it.id);
const scelto = t => t === 'buddy' ? buddyNow() : t === 'hair' || t === 'hairm' ? (v => chiaro(v) ? 'mio' : v)(t === 'hair' ? P.hair : P.hairM) : { cos: P.cos, cosm: P.cosM, kart: P.kart, paint: P.paint, glider: P.glider, trail: P.trail, hat: P.hat || 'nessuno' }[t];
const NIENTE = '<svg class="no" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.500"/><path d="M6 18 18 6"/></svg>';
function figura(t, it) { // the photo of the thing, or its colour
  const f = fotoDi(t, it.id); if (f) return `<i class="fo" style="${f}"></i>`;
  if (t === 'paint') return `<i class="tinta" style="background:${it.rainbow ? 'conic-gradient(#ff5a5a,#ffa83a,#ffe14a,#5ad66a,#4aa8ff,#9a6aff,#ff5a5a)' : it.own ? 'conic-gradient(#d8231c 0 33%,#fffaf1 0 66%,#ffc23d 0)' : `radial-gradient(circle at 34% 26%,rgba(255,255,255,.9),rgba(255,255,255,0) 44%),${hex6(it.col)}`}"></i>`;
  if (t === 'trail' && it.cols) return `<i class="scia">${[13, 11, 9, 7, 5, 4].map((d, k) => `<u style="left:${88 - k * 16}%;width:${d}px;height:${d}px;opacity:${1 - k * 0.12};background:${hex6(it.cols[k % it.cols.length])}"></u>`).join('')}</i>`;
  if (it === MIO) return `<i class="tinta"></i><input type="color" data-di="${t}" aria-label="Scegli il colore dei capelli" value="${HAIR0[t]}">`;
  if (t === 'hair' || t === 'hairm') return `<i class="tinta" style="background:${it.c ? `linear-gradient(150deg,${it.c[2]},${it.c[1]} 45%,${it.c[0]})` : HAIR0[t]}"></i>`;
  return NIENTE;
}
const dopo = (metti, cosa) => new Promise(ok => metti(si => { ok(); if (!si) toast(cosa + ' non caricato, riprova', '#c8443a'); }));
const addosso = (p, id) => new Promise(ok => { const m = MODEL_OF[id] || id, t0 = Date.now(), guarda = () => !p || p.noModel || p.model?.id === m || p.cosId !== id || Date.now() - t0 > 30000 ? ok() : setTimeout(guarda, 50); guarda(); });
function vesti(t, id) { // puts it on; the answer comes when one can see it
  if (t === 'cos') { P.cos = id; applyCostume(); applyHair(); applyBuddy(); pairKart(); return addosso(passenger, id); } if (t === 'cosm') { P.cosM = id; applyCostume(); pairKart(); return addosso(driver, id); }
  if (t === 'kart') { P.kart = id; P.kart0 = ''; return dopo(applyKart, 'Kart'); } if (t === 'buddy') { P.buddy = id; return dopo(applyBuddy, 'Vagoncino'); } if (t === 'glider') { P.glider = id; return dopo(applyGlider, 'Deltaplano'); }
  if (t === 'paint') { P.paint = id; applyPaint(); } else if (t === 'hat') { P.hat = id; applyHat(); } else if (t === 'hair') { P.hair = id; applyHair(); } else if (t === 'hairm') { P.hairM = id; applyHair(); } else P.trail = id;
}
function smetti() { if (!prova) return; const t = prova.tab; prova = null; if (t === 'paint') applyPaint(); if (t === 'hat') applyHat(); } // what was only tried on goes back
export const garageVia = smetti;
const rullo = $('gGrid'), pezzi = {}; // kind -> its stretch of the list and its tiles
function costruisci() { let n = 0;
  rullo.innerHTML = Object.keys(DI).map(t => `<section data-t="${t}"><h4>${TIPO[t]}</h4><div class="grid">${LISTE[t].map(it => `<button data-id="${it.id}" data-n="${n++}" class="tes" aria-label="${it.name}">${figura(t, it)}${it.cost ? '<small></small>' : ''}</button>`).join('')}</div></section>`).join('');
  for (const s of rullo.children) { const t = s.dataset.t; pezzi[t] = { s, tes: new Map([...s.querySelectorAll('.tes')].map(b => [b.dataset.id, b])) }; if (FILE[t]) for (const b of pezzi[t].tes.values()) occhi.observe(b); }
}
let acceso = ''; const segnala = c => { if (c === acceso) return; acceso = c; for (const b of $('gCat').children) b.classList.toggle('sel', b.dataset.cat === c); };
function aggiorna() { // frames, prices, who is there
  for (const t in pezzi) { const { s, tes } = pezzi[t], L = lista(t), sel = scelto(t); s.hidden = t === 'hair' && herKid(); // (Mirtilla keeps her own hair)
    for (const it of LISTE[t]) { const b = tes.get(it.id), q = b.querySelector('small'), si = it.id === sel, prezzo = mia(t, it) ? '' : P.lvl < it.lvl ? 'Livello ' + it.lvl : PIUMA + it.cost;
      b.hidden = !L.includes(it); b.classList.toggle('sel', si); b.setAttribute('aria-pressed', si); b.classList.toggle('vista', !!prova && prova.tab === t && prova.id === it.id);
      if (q && q.dataset.v !== prezzo) { q.dataset.v = prezzo; q.innerHTML = prezzo; q.hidden = !prezzo; } }
    const m = tes.get('mio'); if (m) { const v = P[t === 'hair' ? 'hair' : 'hairM']; m.firstChild.style.background = chiaro(v) ? v : ARCO; if (chiaro(v)) m.lastChild.value = v; } }
  segnala(DI[gTab]); renderNome(); renderProfile();
}
let inArrivo = null; function attendi(b, p) { inArrivo?.classList.remove('attende'); inArrivo = b; if (!p) return; const q = setTimeout(() => { if (inArrivo === b) b.classList.add('attende'); }, 160); p.then(() => { clearTimeout(q); b.classList.remove('attende'); }); } // while what one has touched is still travelling, its tile beats softly
function tocca(t, id) {
  const it = lista(t).find(x => x.id === id); if (!it) return; if (t !== gTab || it !== MIO) smetti(); gTab = t; let p = null;
  if (it !== MIO) { if (mia(t, it)) { p = vesti(t, id); save(); } else { prova = { tab: t, id }; if (t === 'paint' || t === 'hat') { const v = P[t]; vesti(t, id); P[t] = v; } } }
  aggiorna(); attendi(pezzi[t].tes.get(id), p);
}
function sblocca() {
  if (!prova) return; const { tab, id } = prova, it = lista(tab).find(x => x.id === id); if (P.lvl < it.lvl || P.piume < it.cost) return;
  P.piume -= it.cost; P.owned.push(tab + ':' + id); P.stats.buys++; checkAch(); prova = null; vesti(tab, id); save(); toast('Sbloccato: ' + it.name + '!'); aggiorna();
}
function renderNome() { // the name of what one is looking at, and what it does or costs
  const id = prova ? prova.id : scelto(gTab), it = lista(gTab).find(x => x.id === id) || lista(gTab)[0], A = gTab === 'glider' && abilita(id);
  $('gNome').innerHTML = `<b>${it.name}</b>` + (gTab === 'cosm' && PLATE[id] ? `<span>${PLATE[id]}</span>` : '') + (A ? `<div class="ab"><img src="${ICONE[A.oggetto]}" alt=""><p><b>${A.nome}</b>${A.testo}</p></div>` : '') +
    (gTab === 'cos' && herKid() ? `<button id="gDog" class="tenue">Biscotto nel vagoncino: ${buddyNow() === 'nessuno' ? 'no' : 'sì'}</button>` : '') +
    (!prova ? '' : P.lvl < it.lvl ? `<em>Si sblocca al livello ${it.lvl}</em>` : P.piume < it.cost ? `<em>Costa ${fmtN(it.cost)} piume, te ne mancano ${fmtN(it.cost - P.piume)}</em>` : `<div><button id="gOk" class="oro">Sblocca ${PIUMA}${fmtN(it.cost)}</button></div>`);
}
// which kind one is looking at: the line of sight goes down from the top of the list to its bottom as the list does, so the first and the last kind can be reached too. The camera follows when the list has rested there for a moment; never while something is being tried on
let fuoco = 'cos', riposo = 0, vola = false, mosso = -1e9;
function guardato() { const H = rullo.clientHeight, k = rullo.scrollTop / Math.max(1, rullo.scrollHeight - H), y = rullo.scrollTop + H * (0.14 + 0.72 * Math.min(1, Math.max(0, k))); let t = 'cos'; for (const q in pezzi) { const s = pezzi[q].s; if (!s.hidden && s.offsetTop <= y) t = q; } return t; }
rullo.addEventListener('scroll', () => { mosso = performance.now(); clearTimeout(riposo); if (vola) { riposo = setTimeout(posata, 170); return; } const t = guardato(); segnala(DI[!prova && t === fuoco ? gTab : t]); riposo = setTimeout(() => { if (t === fuoco) return; fuoco = t; if (!prova && gTab !== t) { gTab = t; renderNome(); } }, 140); }, { passive: true });
const posata = () => { vola = false; fuoco = guardato(); }; rullo.addEventListener('pointerdown', () => { if (vola) { clearTimeout(riposo); posata(); } }, { passive: true });
function vaiA(y) { vola = true; clearTimeout(riposo); riposo = setTimeout(posata, 700); rullo.scrollTo({ top: Math.max(0, y), behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }
export function renderGarage() { // at every opening: what one is wearing is in sight
  if (!rullo.firstChild) costruisci(); if (herKid() && gTab === 'hair') gTab = 'cos'; aggiorna();
  const b = pezzi[gTab].tes.get(scelto(gTab)), H = rullo.clientHeight, y = b ? b.offsetTop : 0; if (b && (y < rullo.scrollTop + 4 || y + b.offsetHeight > rullo.scrollTop + H - 16)) rullo.scrollTop = Math.max(0, y - H * 0.42); posata(); inAnticipo();
}
$('gCat').onclick = e => { const b = e.target.closest('button'); if (!b) return; const t = CAT[b.dataset.cat].find(q => !pezzi[q].s.hidden); smetti(); gTab = t; aggiorna(); vaiA(pezzi[t].s.offsetTop - 5); };
$('gNome').onclick = e => { if (e.target.closest('#gOk')) sblocca(); else if (e.target.closest('#gDog')) { P.buddy = buddyNow() === 'nessuno' ? 'mirtilla' : 'nessuno'; applyBuddy(); save(); aggiorna(); } };
rullo.addEventListener('click', e => { const b = e.target.closest('.tes'); if (b) tocca(b.closest('section').dataset.t, b.dataset.id); });
rullo.addEventListener('input', e => { const t = e.target.dataset.di; if (!t) return; P[t === 'hair' ? 'hair' : 'hairM'] = e.target.value; applyHair(); });
rullo.addEventListener('change', e => { if (e.target.dataset.di) { save(); aggiorna(); } });
// what one may touch next comes ahead of time: the files of the things in sight, one after the other, while the list rests. So it changes at once under the finger
const FILE = { cos: inArrivoModello, cosm: inArrivoModello, kart: id => AUTO.includes(id) ? null : soloFile('kart_' + id), glider: id => soloFile('deltaplano_' + id) }, vicini = new Set(), presi = new Set(); let porta = false;
const occhi = new IntersectionObserver(L => { for (const e of L) if (e.isIntersecting) vicini.add(e.target); else vicini.delete(e.target); inAnticipo(); }, { root: rullo, rootMargin: '100px 0px' });
async function inAnticipo() {
  if (porta) return; porta = true; const pausa = ms => new Promise(ok => setTimeout(ok, ms)); let b;
  try { for (await pausa(400); $('start').dataset.screen === 'garage';) { if (performance.now() - mosso < 260) { await pausa(140); continue; }
    b = [...vicini].filter(q => !presi.has(q)).sort((x, y) => x.dataset.n - y.dataset.n)[0]; if (!b) break; presi.add(b); await FILE[b.closest('section').dataset.t](b.dataset.id); await pausa(40); } } catch { presi.delete(b); } finally { porta = false; }
}

export function renderAch() { // the goals: the same kind of list, those still to reach come first
  $('achN').textContent = ACH.filter(a => P.ach[a.id]).length + ' raggiunti su ' + ACH.length;
  $('achL').innerHTML = [...ACH].sort((a, b) => !!P.ach[a.id] - !!P.ach[b.id]).map(a => `<div class="${P.ach[a.id] ? 'si' : ''}">${MEDAGLIA}<b>${a.name}</b><span>${a.txt}</span><em>${P.ach[a.id] ? 'Fatto' : PIUMA + a.r}</em></div>`).join(''); $('achL').scrollTop = 0;
}

// ---------- results ----------
// end of race: place, stars, the score counting up, the feathers and the record; everything else (where the points came from,
// challenges, levels, goals) waits in "Dettagli"
let xpFill = 0;
export function fillXp() { const i = $('rXpI'); if (i) { i.style.width = '0%'; requestAnimationFrame(() => requestAnimationFrame(() => { i.style.width = xpFill + '%'; })); } }
export function renderResults(R) {
  const el = $('rMeta'), dt = $('rDetail'); if (!el || !R) return;
  const rows = [];
  const L = R.run.log, grp = [['Spighe', ['millet']], ['Derapate', ['drift1', 'drift2', 'drift3']], ['Salti e planate', ['trick', 'jump', 'glide']], ['Duelli', ['hit', 'bump', 'coco', 'overtake']], ['Partenza', ['rocket1', 'rocket2', 'rocket3']], ['Anelli e correnti', ['coin', 'vortex', 'magic']], ['Altro', ['box', 'frenzy', 'gold', 'monument']]];
  for (const [n, ks] of grp) { const v = ks.reduce((a, k) => a + (L[k] || 0), 0); if (v) rows.push([n, v]); }
  rows.push([R.pos + '° posto', R.posBonus]); if (R.nestBonus) rows.push(['Atterrati nel nido', R.nestBonus]); rows.push(['Stelle ×' + R.stars, R.starBonus]); if (R.cleanBonus) rows.push(['Mai colpiti!', R.cleanBonus]);
  rows.push(['Combo massima', R.run.maxCombo]);
  const need = xpNeed(R.lvl0), gain = R.gain + R.ach.reduce((a, x) => a + x.r, 0), lvl = R.ups.length ? R.ups[R.ups.length - 1].lvl : 0, doneM = R.miss.filter(m => m.done).length;
  xpFill = R.ups.length ? 100 : Math.min(100, 100 * (R.xp0 + R.total) / need);
  el.innerHTML = `<div id="rScore"><span id="rScoreN">0</span><small>punti</small></div><span id="rPiu">+${fmtN(gain)}${PIUMA}</span>${lvl ? `<span id="rLiv">Livello ${lvl}!</span>` : ''}<span id="rRec" class="${R.newBest ? 'new' : ''}">${R.newBest ? 'Nuovo record!' : 'Record ' + fmtN(R.bestPrev)}</span>`;
  const novita = doneM + R.ach.length + R.ups.length; $('rMoreB').innerHTML = 'Dettagli' + (novita ? `<i>${novita}</i>` : '');
  dt.innerHTML = `<div class="rRows">${rows.map(([a, b]) => `<span>${a}</span><b>${fmtN(b)}</b>`).join('')}<span class="tot">Totale</span><b class="tot">${fmtN(R.total)}</b></div>
    ${R.daily ? `<div class="rLine">${R.daily.got ? (R.daily.first ? 'Sfida del giorno completata · serie ' + R.daily.streak : 'Sfida del giorno già completata') : 'Sfida del giorno: servono ' + fmtN(R.daily.target) + ' punti'}</div>` : ''}
    <h3>Sfide</h3><div class="rMiss">${R.miss.map(m => `<div class="in ${m.done ? 'ok' : ''}">${m.done ? m.txt + ' <b>+' + m.r + '</b><small>Nuova sfida: ' + m.next + '</small>' : m.txt + (m.n > 1 ? ' (' + m.have + '/' + m.n + ')' : '')}</div>`).join('')}</div>
    <div class="rXp">Livello ${R.lvl0}<div class="bar"><i id="rXpI"></i></div></div>
    ${R.ups.map(u => `<div class="rLine up">Livello ${u.lvl} · +${u.r} piume${u.unlock.length ? '<small>Sbloccati: ' + u.unlock.join(', ') + '</small>' : ''}</div>`).join('')}
    ${R.ach.length ? '<h3>Traguardi</h3>' + R.ach.map(a => `<div class="rLine up">${a.name} · +${a.r} piume</div>`).join('') : ''}
    <div class="rGain">+${fmtN(gain)} piume · totale ${fmtN(P.piume)}</div>`;
  $('rMore').classList.add('hide');
  const t0 = performance.now(), D = 1400;
  const step = now => { const k = Math.min(1, (now - t0) / D); $('rScoreN').textContent = fmtN(R.total * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); }; requestAnimationFrame(step);
}
applyPaint(); applyHat(); applyCostume(); applyHair(); applyKart();
