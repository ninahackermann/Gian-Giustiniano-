// Meta game: what brings a player back.
//  - score with combo during each race (kart-tour style: every action scores, chaining actions raises the multiplier)
//  - three challenges per route that stay until done, then get harder (rewards: feathers 🪶)
//  - driver level (XP = race score), feathers to spend in the garage (paints and trails)
//  - daily challenge with a streak, achievements, golden feathers hidden on each route, best score per route
import * as THREE from 'three';
import { paint, driver, passenger, wearCostume, toonAll, setBuddy, setPilot, setKart, setGlider, setHair } from './actors.js';
import { HAIR } from './personaggi.js';
import { tileBg, plateIcon } from './garage_art.js';
const C3 = c => new THREE.Color(c);
const $ = id => document.getElementById(id);
const KEY = 'pulli_profile';
const today = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
const P = Object.assign({ xp: 0, lvl: 1, piume: 0, owned: ['platino', 'nessuna'], paint: 'originale', trail: 'nessuna', hat: 'nessuno', cos: 'calopsita', cosM: 'base', hair: 'originale', hairM: 'originale', kart: 'spider', glider: 'classico', buddy: 'mirtilla', pilota: 'coppia', ach: {}, miss: {}, best: {}, gold: {}, rare: {}, daily: {}, streak: 0, lastDaily: '',
  stats: { races: 0, wins: 0, millet: 0, drifts: 0, ultra: 0, hits: 0, tricks: 0, glides: 0, perfect: 0, five: 0, roma: 0, marathon: 0, buys: 0, clean: 0 } }, JSON.parse(localStorage.getItem(KEY) || '{}'));
if (P.cos === 'yor' || P.cos === 'mezzanotte') P.cos = 'abito_nero'; if (P.cosM === 'agente') P.cosM = 'laguna'; // looks replaced by new designs
P.stats = Object.assign({ races: 0, wins: 0, millet: 0, drifts: 0, ultra: 0, hits: 0, tricks: 0, glides: 0, perfect: 0, five: 0, roma: 0, marathon: 0, buys: 0, clean: 0 }, P.stats);
if (!P.v3d) { P.v3d = 1; if (P.paint === 'platino') P.paint = 'originale'; } // the karts now have colours of their own
const save = () => localStorage.setItem(KEY, JSON.stringify(P));
export const profile = P;
export const routeKey = (sec, track) => sec === 89 ? 's89' : ['roma', 'citta', 'deserto', 'neve', 'vulcano', 'faro', 'isola', 'giro', 'jazz', 'vita', 'libro'].includes(track) ? track : 's' + sec;
const ROUTE_NAME = { s30: 'Sfida in volo', s89: 'In aereo', s60: 'Costa', s100: 'Costa', roma: 'Roma', citta: 'Città', deserto: 'Deserto', neve: 'Neve', vulcano: 'Vulcano', faro: 'Faro', isola: 'Isola', giro: 'Gran Tour', jazz: 'Jazz', vita: 'Origini', libro: 'Claudy' };
export const xpNeed = l => 4000 + 3000 * (l - 1);
const fmtN = n => Math.round(n).toLocaleString('it-IT');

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
];
const VOLI = ['s30', 's89'], fOf = key => ({ s30: 0.4, s89: 0.6 })[key] || 0.85;
function newMission(key, tier, avoid) {
  const VOK = ['score', 'rocket', 'vortex', 'nest', 'coins', 'magic', 'pos', 'millet', 'hits'];
  const pool = MT.filter(m => !avoid.includes(m.id) && (VOLI.includes(key) ? VOK.includes(m.id) && !(key === 's89' && m.id === 'vortex') : !m.only)); const m = pool[Math.floor(Math.random() * pool.length)];
  return { id: m.id, t: tier, n: m.n(fOf(key), tier) };
}
function missionsFor(key) {
  let L = P.miss[key]; if (key === 's30' && L && L.some(m => !mDef(m.id))) L = null; // old saves: some challenges of the first flight are gone
  if (!L || L.length !== 3) { L = []; const first = VOLI.includes(key) ? ['nest', 'coins', 'pos'] : ['millet', 'drift', 'pos']; for (const id of first) { const m = MT.find(x => x.id === id); L.push({ id, t: 0, n: m.n(fOf(key), 0) }); } P.miss[key] = L; save(); }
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
  { id: 'first', icon: '🏁', name: 'Primo viaggio', txt: 'Arriva al nido per la prima volta', ok: (s) => s.races >= 1, r: 50 },
  { id: 'win', icon: '🏆', name: 'Campione', txt: 'Arriva primo in una gara', ok: s => s.wins >= 1, r: 80 },
  { id: 'win10', icon: '👑', name: 'Re della costa', txt: 'Vinci 10 gare', ok: s => s.wins >= 10, r: 250 },
  { id: 'five', icon: '⭐', name: 'Mamma felice', txt: 'Fai nascere i pulli con 5 stelle', ok: s => s.five >= 1, r: 80 },
  { id: 'perfect', icon: '🚀', name: 'Razzo perfetto', txt: 'Fai una partenza a razzo perfetta', ok: s => s.perfect >= 1, r: 60 },
  { id: 'ultra', icon: '💜', name: 'Scintille viola', txt: 'Fai un ultra turbo viola', ok: s => s.ultra >= 1, r: 60 },
  { id: 'combo20', icon: '🔥', name: 'In serie', txt: 'Fai una combo da 20', ok: (s, r) => r && r.maxCombo >= 20, r: 100 },
  { id: 'combo40', icon: '🌋', name: 'Inarrestabile', txt: 'Fai una combo da 40', ok: (s, r) => r && r.maxCombo >= 40, r: 200 },
  { id: 'pts10', icon: '💯', name: 'Diecimila', txt: 'Fai 10.000 punti in una gara', ok: (s, r) => r && r.total >= 10000, r: 80 },
  { id: 'pts30', icon: '💎', name: 'Trentamila', txt: 'Fai 30.000 punti in una gara', ok: (s, r) => r && r.total >= 30000, r: 250 },
  { id: 'millet1k', icon: '🌾', name: 'Granaio', txt: 'Raccogli 1.000 spighe in tutto', ok: s => s.millet >= 1000, r: 150 },
  { id: 'hits50', icon: '🥚', name: 'Lanciatore', txt: 'Colpisci 50 avversarie in tutto', ok: s => s.hits >= 50, r: 150 },
  { id: 'gold3', icon: '🪶', name: 'Cercatore', txt: "Trova le 3 piume d'oro di un percorso", ok: () => Object.values(P.gold).some(m => m === 7), r: 150 },
  { id: 'goldAll', icon: '🌟', name: 'Collezionista', txt: "Trova le piume d'oro di Costa, Roma e Gran Tour", ok: () => ['s100', 'roma', 'giro'].every(k => P.gold[k] === 7), r: 500 },
  { id: 'roma', icon: '🏛️', name: 'Turista a Roma', txt: 'Completa la Visita Roma', ok: s => s.roma >= 1, r: 60 },
  { id: 'clean', icon: '🛡️', name: 'Senza un graffio', txt: 'Vinci senza farti colpire', ok: s => s.clean >= 1, r: 120 },
  { id: 'lvl5', icon: '🎖️', name: 'Pilota esperto', txt: 'Raggiungi il livello 5', ok: () => P.lvl >= 5, r: 150 },
  { id: 'lvl10', icon: '🥇', name: 'Pilota leggendario', txt: 'Raggiungi il livello 10', ok: () => P.lvl >= 10, r: 400 },
  { id: 'streak3', icon: '📅', name: 'Tre giorni di fila', txt: 'Completa la sfida del giorno 3 giorni di fila', ok: () => P.streak >= 3, r: 150 },
  { id: 'streak7', icon: '🗓️', name: 'Una settimana', txt: 'Completa la sfida del giorno 7 giorni di fila', ok: () => P.streak >= 7, r: 400 },
  { id: 'buy', icon: '🎨', name: 'Nuovo look', txt: "Compra qualcosa in officina", ok: s => s.buys >= 1, r: 40 },
];
function checkAch(run) { const out = []; for (const a of ACH) if (!P.ach[a.id] && a.ok(P.stats, run)) { P.ach[a.id] = 1; P.piume += a.r; out.push(a); } return out; }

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
  { id: 'nessuna', name: 'Nessuna scia', icon: '➖', cost: 0, lvl: 1 },
  { id: 'petali', name: 'Petali di ibisco', icon: '🌺', cost: 200, lvl: 1, cols: [0xff5a7a, 0xff8fb0, 0xfff0f5] },
  { id: 'stelle', name: 'Stelline', icon: '✨', cost: 300, lvl: 2, cols: [0xfff3a0, 0xffffff, 0xffd23f], star: true },
  { id: 'bolle', name: 'Bolle di mare', icon: '🫧', cost: 300, lvl: 3, cols: [0xbff4ff, 0x8fe3ff, 0xffffff] },
  { id: 'piume', name: 'Piume di calopsita', icon: '🪶', cost: 400, lvl: 4, cols: [0xffe680, 0xf4f1ea, 0xff9a5a] },
  { id: 'fuoco', name: 'Fiamme', icon: '🔥', cost: 500, lvl: 5, cols: [0xff4d1a, 0xffa31a, 0xffe14d] },
  { id: 'arcobaleno', name: 'Arcobaleno', icon: '🌈', cost: 900, lvl: 7, cols: [0xff4d4d, 0xffa31a, 0xffe14d, 0x4dd36b, 0x4da6ff, 0x9b5bff], star: true },
];
// hats and accessories for both travellers (built from simple rounded shapes, sitting on top of the head)
export const HATS = [
  { id: 'nessuno', name: 'Nessuno', icon: '➖', cost: 0, lvl: 1 },
  { id: 'fiori', name: 'Corona di fiori', icon: '🌼', cost: 250, lvl: 2 },
  { id: 'lei', name: 'Collana hawaiana', icon: '🌺', cost: 250, lvl: 2 },
  { id: 'paglia', name: 'Cappello di paglia', icon: '👒', cost: 350, lvl: 3 },
  { id: 'elmetto', name: 'Casco da corsa', icon: '⛑️', cost: 450, lvl: 4 },
  { id: 'corona', name: 'Corona d\'oro', icon: '👑', cost: 1000, lvl: 6 },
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
  { id: 'calopsita', name: 'Calopsita (il suo)', icon: '🐦', cost: 0, lvl: 1 },
  { id: 'maga', name: 'Maghetta delle stelle', icon: '🔮', cost: 0, lvl: 1 },
  { id: 'gattina', name: 'Gattina arancione', icon: '🐱', cost: 0, lvl: 1 },
  { id: 'piratessa', name: 'Piratessa', icon: '🏴‍☠️', cost: 0, lvl: 1 },
  { id: 'kimono', name: 'Kimono dei fiori', icon: '🌸', cost: 0, lvl: 1 },
  { id: 'fata', name: 'Fata del bosco', icon: '🧚', cost: 0, lvl: 1 },
  { id: 'astronauta', name: 'Astronauta', icon: '🚀', cost: 0, lvl: 1 },
  { id: 'guerriera', name: 'Guerriera con sciarpa rossa', icon: '🧣', cost: 0, lvl: 1 },
  { id: 'monaca', name: 'Monaca stregona', icon: '📿', cost: 0, lvl: 1 },
  { id: 'felina', name: 'Ladra felina', icon: '🐈‍⬛', cost: 0, lvl: 1 },
  { id: 'diavoletta', name: 'Diavoletta in vernice', icon: '😈', cost: 0, lvl: 1 },
  { id: 'dama', name: 'Dama in nero', icon: '🌹', cost: 0, lvl: 1 },
  { id: 'abito_nero', name: 'Rosa di Mezzanotte', cost: 0, lvl: 1 },
  { id: 'mirtilla', name: 'Mirtilla', cost: 0, lvl: 1 }, // she sits beside Gabri; Biscotto in the wagon can come along or not (no effect on points)
];
// cosplay for him (Gabri)
export const COSM = [
  { id: 'base', name: 'Maglietta (il suo)', icon: '👕', cost: 0, lvl: 1 },
  { id: 'comandante', name: 'Comandante col mantello', icon: '🪽', cost: 0, lvl: 1 },
  { id: 'impiegato', name: 'Capitan Brina', icon: '👔', cost: 0, lvl: 1 },
  { id: 'stregone', name: 'Stregone bendato', icon: '🕶️', cost: 0, lvl: 1 },
  { id: 'elfo', name: 'Arciere elfico', icon: '🏹', cost: 0, lvl: 1 },
  { id: 'laguna', name: 'Agente Laguna', cost: 0, lvl: 1 },
];
// karts: original designs modelled in Blender (free for now, to try them out)
export const KARTS = [
  { id: 'spider', name: 'PULLI Spider', icon: '🚗', cost: 0, lvl: 1 },
  { id: 'cometa', name: 'Cometa Volante', cost: 0, lvl: 1 },
  { id: 'acciaio', name: "Saetta d'Acciaio", cost: 0, lvl: 1 },
  { id: 'panzer', name: 'Carro Armato', cost: 0, lvl: 1 },
  { id: 'aereo', name: 'Finto Aereo', cost: 0, lvl: 1 },
  { id: 'notturna', name: 'Roadster Notturna', cost: 0, lvl: 1 },
  { id: 'aurora', name: 'Cabrio Aurora', cost: 0, lvl: 1 },
  { id: 'freccia', name: 'Freccia Laguna', icon: '🏎️', cost: 0, lvl: 1 },
  { id: 'cocco', name: 'Cocco Buggy', icon: '🥥', cost: 0, lvl: 1 },
  { id: 'gelato', name: 'Gelato Retrò', icon: '🍦', cost: 0, lvl: 1 },
  { id: 'banana', name: 'Banana Sbucciata', icon: '🍌', cost: 0, lvl: 1 },
  { id: 'torta', name: 'Torta di Compleanno', icon: '🎂', cost: 0, lvl: 1 },
  { id: 'luna', name: 'Luna e Pianeti', icon: '🌙', cost: 0, lvl: 1 },
  { id: 'glitter', name: 'Glitterato', icon: '✨', cost: 0, lvl: 1 },
  { id: 'ombra', name: 'Ombra Laguna', cost: 0, lvl: 1 },
  { id: 'ufficio', name: 'Ufficio Volante', cost: 0, lvl: 1 },
  { id: 'nocciolina', name: 'Nocciolina Turbo', cost: 0, lvl: 1 },
  { id: 'delorean', name: 'DeLorean', cost: 0, lvl: 1 },
  { id: 'slitta', name: 'Slitta di Babbo Natale', cost: 0, lvl: 1 },
];
// some looks come with a kart of their own: picking the look picks the kart, leaving it brings the old kart back.
// Any kart can still be chosen by hand in the Kart tab, and then it stays.
const LOOK_KART = { laguna: 'ombra', impiegato: 'ufficio', mirtilla: 'nocciolina' };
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
// name plate of the look being worn (tabs Lei and Lui)
const PLATE = { impiegato: 'Gli Straordinari li Faccio Dopo il Turno' };
function renderPlate() { const el = $('namePlate'), her = gTab === 'cos', L = her ? COS : gTab === 'cosm' ? COSM : gTab === 'pilota' ? PILOTS : null; el.hidden = !L; if (!L) return;
  const c = L.find(x => x.id === (her ? P.cos : gTab === 'pilota' ? P.pilota : P.cosM)) || L[0]; el.innerHTML = `<div class="pl"><i>${plateIcon(gTab, c.id)}</i><b>${PLATE[c.id] || c.name}</b><u></u></div><div class="st">${'<svg viewBox="0 0 24 24"><path d="M12 2l3 6.600 7 .8-5.200 4.800 1.400 7L12 17.700 5.800 21.200l1.400-7L2 9.400l7-.8z"/></svg>'.repeat(3)}</div>`; }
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
const SAY = { base: 'Gabri', comandante: 'il Comandante col mantello', impiegato: 'Capitan Brina', stregone: 'lo Stregone bendato', elfo: "l'Arciere elfico", laguna: "l'Agente Laguna",
  calopsita: 'la Calopsita', maga: 'la Maghetta delle stelle', gattina: 'la Gattina arancione', piratessa: 'la Piratessa', kimono: 'la ragazza del Kimono dei fiori', fata: 'la Fata del bosco', astronauta: "l'Astronauta",
  guerriera: 'la Guerriera con sciarpa rossa', monaca: 'la Monaca stregona', felina: 'la Ladra felina', diavoletta: 'la Diavoletta in vernice', dama: 'la Dama in nero', abito_nero: 'Rosa di Mezzanotte', mirtilla: 'Mirtilla' };
// the race music follows the looks in the car: the agents get spy jazz, the others a song of their own world
const THEME_HER = { piratessa: 'pirate', maga: 'magic', fata: 'magic', kimono: 'kimono', dama: 'tango', astronauta: 'space', guerriera: 'hero', monaca: 'mystic', gattina: 'cute', mirtilla: 'cute', felina: 'spy', diavoletta: 'funky', abito_nero: 'spy', mezzanotte: 'spy' };
const THEME_HIM = { laguna: 'spy', comandante: 'hero', stregone: 'mystic', elfo: 'celtic', impiegato: 'lounge' };
export function musicTheme() { if (P.cosM === 'laguna' || P.cos === 'abito_nero') return 'spy'; return THEME_HER[P.cos] || THEME_HIM[P.cosM] || ''; }
export function greetings() { return ['Ciao, sono ' + (SAY[P.cosM] || 'Gabri') + '!', 'Ciao, sono ' + (SAY[P.cos] || 'la Calopsita') + '!']; }
export function applyCostume() { setPilot(kidDrives()); if (passenger && passenger.outfitG) wearCostume(passenger, COS.some(c => c.id === P.cos) ? P.cos : 'calopsita'); if (driver && driver.outfitG) wearCostume(driver, kidDrives() ? 'mirtilla' : COSM.some(c => c.id === P.cosM) ? P.cosM : 'base'); applyHat(); }
// Gabri's own hair is narrower than the costumes' and has a tall quiff: hats to his measure [width, height, depth, how much higher]
const SU_GABRI = { elmetto: [0.78, 0.78, 0.8, 0], fiori: [0.9, 1, 0.85, 0], paglia: [1, 1.5, 1, 0], corona: [1, 1, 1, 0.07] };
const worn = [];
export function applyHat() {
  for (const w of worn) w.parent && w.parent.remove(w); worn.length = 0;
  if (!P.hat || P.hat === 'nessuno') return;
  for (const p of [driver, passenger]) { if (!p || !p.head || (p === passenger && ['maga', 'piratessa', 'mirtilla'].includes(P.cos))) continue; const h = buildHat(P.hat, 0.275); const s = p === driver && P.cosM === 'base' && !kidDrives() && SU_GABRI[P.hat]; if (s) { h.scale.set(h.scale.x * s[0], h.scale.y * s[1], h.scale.z * s[2]); h.position.y += s[3]; } (h.userData.onTorso ? (p.body || p.torso) : p.head).add(h); toonAll(h); worn.push(h); }
}
export function applyPaint() {
  const p = PAINTS.find(x => x.id === P.paint) || PAINTS[0]; paint.color.setHex(p.col); paint.metalness = p.m; paint.roughness = p.r; paint.userData.rainbow = !!p.rainbow; paint.userData.own = !!p.own;
}
export const trailOf = () => { const t = TRAILS.find(x => x.id === P.trail); return t && t.cols ? t : null; };

// ---------- the race in progress ----------
export let run = null;
export function startRun(ctx) {
  const key = routeKey(ctx.sec, ctx.track);
  run = { ...ctx, key, vortex: 0, nested: 0, coin: 0, magic: 0, score: 0, combo: 0, comboT: 0, maxCombo: 0, millet: 0, drift: 0, ultra: 0, hits: 0, bumps: 0, tricks: 0, glides: 0, boxes: 0, frenzy: 0, gold: 0, overtake: 0, hurt: 0, rocket3: 0,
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
  if (counters[type]) run[counters[type]] += n;
  if (type.startsWith('drift')) { run.drift++; if (type === 'drift3') run.ultra++; }
  if (type === 'rocket3') run.rocket3 = 1;
  let base = (PTS[type] || 0) * n; if (type === 'millet' && mod('spighe')) base *= 3;
  if (!base) return 0;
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
export const GIOCHI = { 201: { nome: 'Pallavolo', cosa: 'Due deltaplani, una rete e sempre più uova: rimandale di là col tappeto elastico. Perde chi ne spiaccica 15!' }, 202: { nome: 'Battaglia', cosa: 'Tuorli contro Albumi nella padella gigante: tre uova a testa. Rompi quelle degli altri!' } };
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
#objCard{position:fixed;left:50%;bottom:calc(120px + env(safe-area-inset-bottom));transform:translate(-50%,30px) skewX(-10deg);display:flex;align-items:center;gap:10px;padding:8px 20px;background:linear-gradient(90deg,#ff7a4a,#ffc93c);border:3px solid #3b1f4f;border-radius:12px;box-shadow:0 5px 0 #3b1f4f;opacity:0;transition:all .45s cubic-bezier(.2,1.4,.4,1);z-index:5;pointer-events:none;white-space:nowrap}
#objCard.show{opacity:1;transform:translate(-50%,0) skewX(-10deg)}#objCard b{font:italic 900 24px Nunito,sans-serif;color:#fff;-webkit-text-stroke:1.5px #3b1f4f;paint-order:stroke fill;text-transform:uppercase;letter-spacing:.04em}#objCard small{font:900 12px Nunito,sans-serif;color:#3b1f4f;background:#fff4de;border-radius:8px;padding:2px 8px;text-transform:uppercase}
#mChips div{font:800 11px Nunito,sans-serif;background:rgba(0,0,0,.32);color:#fff;border-radius:10px;padding:3px 8px;transition:all .4s}
#mChips div.ok{background:rgba(46,170,80,.85)}#mChips div b{color:#ffc93c}
#hud.racing.fade #mChips{opacity:.45}
#toast{position:fixed;left:50%;top:calc(30% + env(safe-area-inset-top));transform:translate(-50%,-10px);font:900 15px Nunito,sans-serif;color:#fff;background:rgba(30,140,70,.92);border-radius:16px;padding:8px 16px;opacity:0;transition:all .35s;z-index:4;pointer-events:none;white-space:nowrap;max-width:92vw;overflow:hidden;text-overflow:ellipsis}
#toast.show{opacity:1;transform:translate(-50%,0)}
#profBar{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin:0 auto 14px}
#profBar>span{background:rgba(59,31,79,.55);border:2px solid rgba(255,244,222,.55);border-radius:12px;padding:5px 12px;font:italic 900 13px Nunito,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#fff4de;display:inline-flex;align-items:center;gap:8px;transform:skewX(-8deg)}
#profBar>span b{color:#ffc93c;font-size:15px}
#lvlBar{width:70px;height:8px;background:rgba(255,255,255,.25);border-radius:4px;overflow:hidden;display:inline-block;border:1px solid rgba(255,255,255,.4)}#lvlBar i{display:block;height:100%;background:linear-gradient(90deg,#ff9f43,#ffc93c)}
/* home menu: chunky slanted racing plates with a 3D edge, gently bobbing like boats on the water */
#homeBtns{display:flex;justify-content:center;gap:10px;margin-top:18px;padding:0 6px}#homeBtns button{flex:0 1 auto;white-space:nowrap}
#homeBtns button,#toModes{position:relative;isolation:isolate;background:none!important;border:0!important;box-shadow:none!important;font:italic 900 clamp(9.5px,2.75vw,12px)/1 Nunito,sans-serif!important;letter-spacing:.03em;text-transform:uppercase;color:#3b1f4f!important;padding:0 clamp(9px,3vw,15px);min-height:44px;border-radius:0;animation:mbob 3.4s ease-in-out infinite}
#homeBtns button::before,#toModes::before{content:'';position:absolute;inset:0;z-index:-1;border:2px solid #3b1f4f;border-radius:12px;transform:skewX(-11deg);background:var(--bg);box-shadow:0 3px 0 #3b1f4f,0 8px 14px rgba(30,12,50,.25),inset 0 -4px 0 rgba(0,0,0,.12),inset 0 3px 0 rgba(255,255,255,.6);transition:transform .12s,box-shadow .12s}
#homeBtns button:active::before,#toModes:active::before{transform:skewX(-11deg) translateY(5px);box-shadow:0 1px 0 #3b1f4f,0 4px 10px rgba(30,12,50,.3),inset 0 -7px 0 rgba(0,0,0,.13),inset 0 5px 0 rgba(255,255,255,.6)}
#homeBtns button:active,#toModes:active{transform:translateY(5px)!important;animation-play-state:paused}
#bDaily{--bg:linear-gradient(180deg,#f0fffc 0%,#8fe3d7 45%,#2ec4b6 100%);animation-delay:-1.1s!important}
#bGarage{--bg:linear-gradient(180deg,#fff7fa 0%,#ffc2d1 45%,#ff7f9f 100%);animation-delay:-2.2s!important}
#bAch{--bg:linear-gradient(180deg,#f5f9ff 0%,#bcd6ff 45%,#7ea8f7 100%);animation-delay:-0.4s!important}
#toModes{--bg:linear-gradient(180deg,#fff7e2 0%,#ffd35a 38%,#ff9f43 72%,#f2734f 100%);font-size:21px!important;letter-spacing:.1em;min-height:50px;padding:0 30px;width:min(50vw,180px);color:#fff!important;-webkit-text-stroke:2px #3b1f4f;paint-order:stroke fill;text-shadow:0 3px 0 #3b1f4f;animation:mbobBig 2.6s ease-in-out infinite;margin-top:4px}
#toModes::before{border-width:3px;border-radius:15px;box-shadow:0 5px 0 #3b1f4f,0 11px 18px rgba(30,12,50,.3),inset 0 -6px 0 rgba(200,60,40,.35),inset 0 4px 0 rgba(255,255,255,.7)}
#toModes::after{content:'';position:absolute;z-index:-1;inset:7px 16px auto 16px;height:8px;border-radius:10px;transform:skewX(-11deg);background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.75),rgba(255,255,255,0));background-size:200% 100%;animation:mshine 2.8s ease-in-out infinite}
@keyframes mbob{0%,100%{transform:translateY(0) rotate(-1.2deg)}50%{transform:translateY(-7px) rotate(1.2deg)}}
@keyframes mbobBig{0%,100%{transform:translateY(0) scale(1) rotate(-1deg)}50%{transform:translateY(-8px) scale(1.04) rotate(1deg)}}
@keyframes mshine{0%{background-position:150% 0}60%,100%{background-position:-50% 0}}
@media (prefers-reduced-motion:reduce){#homeBtns button,#toModes,#toModes::after{animation:none}}
#bDaily.done::after{content:'';position:absolute;top:-9px;right:-6px;width:24px;height:24px;border-radius:50%;border:3px solid #3b1f4f;background:#2eaa50 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M5 12.5l4.5 4.5L19 7.5' fill='none' stroke='%23fff' stroke-width='3.5' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/16px no-repeat}
#start:not([data-screen=garage]) #s4,#start:not([data-screen=ach]) #s5,#start:not([data-screen=daily]) #s6{display:none}
#start[data-screen=garage]{background:transparent}#start[data-screen=garage] #homeBg{display:none}#start[data-screen=garage] #card{align-self:end;padding:0;max-width:none}
/* garage: a low strip at the bottom, so the top of the screen shows who or what is being changed */
#start[data-screen=garage] #s4 .glass{padding:8px 0 calc(8px + env(safe-area-inset-bottom));border-radius:22px 22px 0 0;border-width:1px 0 0;background:rgba(40,22,58,.55);backdrop-filter:none;-webkit-backdrop-filter:none}
#start[data-screen=garage] #s4 .glass{position:relative}
#namePlate{position:absolute;left:18px;bottom:calc(100% + 24px);z-index:2;pointer-events:none;max-width:min(70vw,330px)}#namePlate[hidden]{display:none}
#namePlate .pl{display:flex;align-items:stretch;min-height:44px;background:linear-gradient(#fffaf0,#ffe9c2);border:3px solid #e0a52a;border-radius:12px;box-shadow:0 0 0 2px #3b1f4f,0 6px 0 2px #3b1f4f;overflow:hidden;transform:skewX(-9deg)}
#namePlate i{flex:none;width:46px;display:grid;place-items:center;background:#3b1f4f}#namePlate i svg{width:34px;height:34px;transform:skewX(9deg)}
#namePlate b{flex:1;align-self:center;padding:5px 12px;font:italic 900 16px/1.150 Nunito,sans-serif;color:#3b1f4f;text-align:left}#namePlate u{flex:none;width:20px;background:conic-gradient(#3b1f4f 25%,transparent 0 50%,#3b1f4f 0 75%,transparent 0) 0 0/20px 20px}
#namePlate .st{position:absolute;left:0;right:0;bottom:-17px;display:flex;justify-content:center;gap:2px}#namePlate .st svg{width:22px;height:22px;fill:#ffc93c;stroke:#3b1f4f;stroke-width:2.200;stroke-linejoin:round;paint-order:stroke}
#start[data-screen=garage] #s4 h2{display:none}#start[data-screen=garage] #s4{animation:none}
#start[data-screen=garage] #gPiume{position:fixed;top:calc(14px + env(safe-area-inset-top));left:0;right:0;margin:0 auto;width:fit-content;font:900 14px Nunito,sans-serif;background:rgba(40,22,58,.55);padding:5px 14px;border-radius:999px;color:#fff}
#start[data-screen=garage] #s4 .toTitle{position:fixed;top:calc(10px + env(safe-area-inset-top));left:12px;margin:0;min-height:38px;padding:4px 14px;font-size:14px}
#start[data-screen=garage] .tabs{flex-wrap:nowrap;overflow-x:auto;justify-content:flex-start;padding:4px 14px 8px;margin:0;scrollbar-width:none}#start[data-screen=garage] .tabs::-webkit-scrollbar,#start[data-screen=garage] .grid::-webkit-scrollbar{display:none}
#start[data-screen=garage] .tabs button{flex:none}
#start[data-screen=garage] .grid{display:flex;gap:8px;overflow-x:auto;overflow-y:hidden;max-height:none;max-width:none;margin:0;padding:4px 14px 6px;scroll-snap-type:x proximity;scrollbar-width:none}
#start[data-screen=garage] .grid button{flex:none;width:108px;min-height:92px;scroll-snap-align:start}
#start[data-screen=garage] .grid button.tile span{font-size:12px}#s4 .foot{display:none}body:has(#start[data-screen=garage]) #hud{visibility:hidden}
#s4,#s5,#s6{animation:fadeUp .45s ease-out both}#s4 h2,#s5 h2,#s6 h2{font:900 26px Nunito,sans-serif;margin:0 0 4px;text-shadow:0 2px 8px rgba(0,0,0,.35)}
.tabs{display:flex;flex-wrap:wrap;gap:7px;justify-content:center;margin:8px 0 12px}.tabs button{min-height:34px;font:italic 900 12.5px Nunito,sans-serif;text-transform:uppercase;letter-spacing:.05em;padding:4px 12px;white-space:nowrap;color:#3b1f4f;background:#fff4de;border:2px solid #3b1f4f;border-radius:10px;transform:skewX(-8deg);box-shadow:0 3px 0 #3b1f4f}.tabs button.sel{background:linear-gradient(180deg,#ffe08a,#ffb43c);transform:skewX(-8deg) translateY(-1px)}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;max-width:460px;margin:0 auto 14px;max-height:52vh;overflow-y:auto;padding:4px}
.grid button{min-width:0;overflow:hidden;display:flex;flex-direction:column;align-items:center;gap:3px;padding:8px 6px;min-height:96px;border-radius:16px;background:#fff4de;color:#4a3010;border:2px solid #ebd3a6;font-size:13px;line-height:1.15}
.grid button.sel{border-color:#e8553f;background:#fff1b8}.grid button.lock{opacity:.6}
.grid button.tile{justify-content:flex-end;padding:10px 8px 9px;min-height:104px;border:3px solid rgba(59,31,79,.18);border-radius:18px;box-shadow:0 4px 0 rgba(59,31,79,.18),inset 0 2px 0 rgba(255,255,255,.7);color:#3b1f4f;transition:transform .15s,box-shadow .15s}
.grid button.tile span{font:italic 900 13.5px/1.12 Nunito,sans-serif;text-transform:uppercase;letter-spacing:.03em;background:rgba(255,250,240,.86);border-radius:9px;padding:4px 7px;box-shadow:0 2px 0 rgba(59,31,79,.12)}
.grid button.tile small{font-weight:900;opacity:.85;margin-top:3px;text-shadow:0 1px 0 rgba(255,255,255,.8)}
.grid button.tile.dark small{color:#fff;text-shadow:0 1px 2px rgba(0,0,0,.6)}
.grid button.tile.sel{border-color:#3b1f4f;box-shadow:0 5px 0 #3b1f4f,inset 0 2px 0 rgba(255,255,255,.7);transform:translateY(-2px)}
.grid button.tile.sel small{color:#c8443a}.grid button.tile.lock{filter:grayscale(.85);opacity:.7}
.grid button.tile:active{transform:translateY(2px)}
.grid button i{font-style:normal;font-size:30px;line-height:1}.grid button small{font-size:11px;font-weight:800;opacity:.8}
.sw{width:42px;height:26px;border-radius:9px;border:2px solid rgba(0,0,0,.25);box-shadow:inset 0 6px 8px rgba(255,255,255,.55),inset 0 -6px 8px rgba(0,0,0,.25)}
.sw.hr{width:44px;height:30px;border-radius:15px 15px 8px 8px}#hairPick{width:46px;height:32px;padding:0;border:2px solid rgba(0,0,0,.25);border-radius:9px;background:none;cursor:pointer}
.achL{max-width:460px;margin:0 auto 14px;max-height:56vh;overflow-y:auto;display:grid;gap:6px;text-align:left}
.achL div{background:#fff4de;color:#4a3010;border-radius:14px;padding:8px 10px;display:flex;gap:10px;align-items:center;font-size:13px;font-weight:700}
.achL div.no{opacity:.55;filter:grayscale(1)}.achL div i{font-style:normal;font-size:26px}.achL b{display:block;font-size:14px}.achL em{margin-left:auto;font-style:normal;font-weight:900;color:#b06a00;white-space:nowrap}
#routeInfo{max-width:420px;margin:-6px auto 14px;background:rgba(0,0,0,.22);border-radius:16px;padding:8px 12px;text-align:left;font-size:13px;font-weight:800;color:#fff}
#routeInfo .row{display:flex;justify-content:space-between;gap:8px;margin-bottom:4px}#routeInfo ul{margin:0;padding:0;list-style:none}#routeInfo li{margin:2px 0}#routeInfo li em{font-style:normal;color:#ffc93c}
#dailyCard{max-width:420px;margin:0 auto 14px;background:#fff4de;color:#4a2b1a;border-radius:20px;padding:14px;font-weight:700}
#dailyCard h3{margin:0 0 6px;font:900 20px Nunito,sans-serif;color:#1a7fb5}#dailyCard p{margin:4px 0;font-size:14px;color:#4a2b1a;text-shadow:none}
#rCard{max-height:92vh;overflow-y:auto}
#rMeta{text-align:left;margin:10px 0 4px;font-size:14px}
#rScore{text-align:center;font:italic 900 56px/1 Nunito,sans-serif;color:#fff;-webkit-text-stroke:3px #3b1f4f;paint-order:stroke fill;text-shadow:0 5px 0 #3b1f4f;font-variant-numeric:tabular-nums;margin-top:6px}#rScore small{display:block;font:900 13px Nunito,sans-serif;-webkit-text-stroke:0;text-shadow:none;color:#7a5a20;text-transform:uppercase;letter-spacing:.2em;margin-top:6px}
#rPos{font:italic 900 84px/0.95 Nunito,sans-serif;color:#ffc93c;-webkit-text-stroke:4px #3b1f4f;paint-order:stroke fill;text-shadow:0 6px 0 #3b1f4f;animation:posPop .7s cubic-bezier(.2,1.6,.4,1) both}#rPos.p1{color:#ffd23f}#rPos.p2{color:#dfe6f2}#rPos.p3{color:#f0a46a}#rPos.p4,#rPos.p5{color:#b8c4d8;font-size:64px}
@keyframes posPop{from{transform:scale(.3) rotate(-12deg);opacity:0}}
#rRec{display:table;margin:8px auto 2px;padding:4px 14px;border-radius:10px;font:italic 900 14px Nunito,sans-serif;text-transform:uppercase;letter-spacing:.06em;background:#efe4cc;color:#5a4220;transform:skewX(-8deg);opacity:0;transition:opacity .3s,transform .3s}#rRec.in{opacity:1}
#rRec.new{background:linear-gradient(90deg,#ff7a4a,#ffc93c);color:#fff;box-shadow:0 3px 0 #3b1f4f;animation:recPulse 1s ease-in-out infinite alternate}@keyframes recPulse{to{transform:skewX(-8deg) scale(1.07)}}
.rPills{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:8px 0 0}.rPills span{background:#fff;border:2px solid #3b1f4f;border-radius:999px;padding:3px 12px;font:900 13px Nunito,sans-serif;color:#3b1f4f}.rPills span.up{background:#ffe08a}
#rMoreB{margin-top:10px;background:none;border:0;box-shadow:none;font:800 13px Nunito,sans-serif;color:#7a5a20;text-decoration:underline;min-height:30px}
#rMore{position:fixed;inset:0;display:grid;place-items:center;background:rgba(6,40,60,.5);z-index:8;transition:opacity .3s}#rMore.hide{opacity:0;pointer-events:none}
#rMore .glass{background:#fff7ea;color:#4a2b1a;border-radius:22px;padding:18px 20px;width:min(90vw,400px);max-height:86vh;overflow-y:auto;text-align:left}#rMore h2{margin:0 0 6px;text-align:center;font:900 22px Nunito,sans-serif;color:#e8553f}#rMore h3{margin:10px 0 4px;font:900 14px Nunito,sans-serif;color:#5a4220;text-transform:uppercase;letter-spacing:.06em}#rMore p{margin:3px 0;font-weight:700;font-size:14px;text-align:center}#rMoreX{display:block;margin:12px auto 0}
.rLine{margin:5px 0;padding:6px 9px;border-radius:10px;background:#f3ead6;font-weight:800;font-size:13px;color:#5a4220}.rLine.up{background:#ffefb8}.rLine small{display:block;font-weight:700;opacity:.8}
.rRows{display:grid;grid-template-columns:1fr auto;gap:1px 10px;font-size:13px;font-weight:700;margin:6px 0;color:#5a4220}.rRows b{text-align:right}
.rMiss{margin:8px 0;display:grid;gap:4px}.rMiss div{background:#f3ead6;border-radius:10px;padding:5px 8px;font-size:13px;font-weight:800;color:#5a4220;opacity:0;transform:translateX(-10px);transition:all .4s}
.rMiss div.in{opacity:1;transform:none}.rMiss div.ok{background:#d9f5df;color:#1c6b30}.rMiss small{display:block;font-weight:700;opacity:.75}
.rXp{margin:8px 0 2px;font-size:13px;font-weight:900;color:#5a4220}.rXp .bar{height:10px;background:#eadfc4;border-radius:6px;overflow:hidden;margin-top:3px}.rXp .bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#ff9f43,#ffc93c);transition:width 1.2s ease-out}
.rUp{margin:6px 0;padding:8px;border-radius:12px;background:linear-gradient(90deg,#ffe9a0,#ffc93c);font-weight:900;text-align:center;color:#4a2b1a;animation:fadeUp .5s both}
.rGain{text-align:center;font:900 18px Nunito,sans-serif;color:#b06a00;margin:6px 0}
#rBtns{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:10px}
`; document.head.appendChild(css);
const hud = $('hud');
hud.insertAdjacentHTML('beforeend', '<div id="scoreBox"><span id="scoreN">0</span><small>punti</small><div id="comboBox"><span id="comboN">Combo ×0</span><i id="comboT"></i></div></div><div id="ptPop"></div><div id="mChips"></div>');
document.body.insertAdjacentHTML('beforeend', '<div id="toast"></div><div id="objCard"></div>');
// start of a race: only the name of the route on a slanted banner (the challenges are listed on the route screen)
export function showObjectives(on) { const c = $('objCard'); if (on && run) c.innerHTML = `<b>${ROUTE_NAME[run.key] || ''}</b><small>${run.missions.length} sfide</small>`; c.classList.toggle('show', !!on); }
let shownScore = 0;
function renderScore(reset) { if (!run) return; if (reset) shownScore = 0; $('scoreN').textContent = fmtN(run.score); renderCombo(); }
function renderCombo() { if (!run) return; const b = $('comboBox'), on = run.combo >= 2; b.classList.toggle('on', on); b.classList.toggle('big', run.combo >= 20); if (on) { $('comboN').textContent = 'Combo ' + run.combo + ' · ×' + comboMult().toFixed(2).replace(/\.?0+$/, '').replace('.', ','); $('comboT').style.width = (100 * run.comboT / comboWin()) + '%'; } }
function pop(t, c) { const e = $('ptPop'); e.textContent = t; e.style.color = c; e.classList.remove('go'); void e.offsetWidth; e.classList.add('go'); }
let toastT = 0; export function toast(t, col) { if (document.getElementById('hud').classList.contains('racing') && !/nido|rara|Piuma/.test(t)) return; const e = $('toast'); e.textContent = t; e.style.background = col || 'rgba(30,140,70,.92)'; e.classList.add('show'); clearTimeout(toastT); toastT = setTimeout(() => e.classList.remove('show'), 2200); }
function renderMissionChips() { if (!run) return; $('mChips').innerHTML = run.missions.map(m => { const d = mDef(m.id), v = d.pos || m.id === 'clean' ? null : Math.min(mVal(m), m.n); return `<div class="${m.done ? 'ok' : ''}">${m.done ? '✅' : '🎯'} ${mTxt(m)}${v !== null && m.n > 1 && !m.done ? ` <b>${d.k === 'score' ? Math.floor(100 * v / m.n) + '%' : v + '/' + m.n}</b>` : ''}</div>`; }).join(''); }

// ---------- menus: profile bar, route info, garage, achievements, daily ----------
export function renderProfile() {
  const pb = $('profBar'); if (!pb) return;
  pb.innerHTML = `<span>Livello <b>${P.lvl}</b> <span id="lvlBar"><i style="width:${Math.round(100 * P.xp / xpNeed(P.lvl))}%"></i></span></span><span>Piume <b>${fmtN(P.piume)}</b></span>`;

  for (const id of ['streak3', 'streak7']) { const i = ACH.findIndex(a => a.id === id); if (i >= 0 && !P.ach[id]) ACH.splice(i, 1); } // the daily challenge is gone: its goals stay only for those who reached them
  const na = ACH.filter(a => P.ach[a.id]).length; $('bAch').textContent = `Traguardi ${na}/${ACH.length}`;
}
export function renderRouteInfo(sec, track) {
  if (GIOCHI[sec]) { $('routeInfo').innerHTML = `<p class="gioco">${GIOCHI[sec].cosa}</p>`; return; }
  const el = $('routeInfo'); if (!el) return; const key = routeKey(sec, track), L = missionsFor(key), g = goldMask(key);
  const gs = [0, 1, 2].map(i => g >> i & 1 ? '🪶' : '▫️').join('');
  el.innerHTML = `<div class="row"><span>${ROUTE_NAME[key]} · record punti: ${P.best[key] ? fmtN(P.best[key]) : '—'}</span><span>${VOLI.includes(key) ? '🥚 Calopsite rare ' + Object.keys(P.rare).length + '/6' : "Piume d'oro " + gs}</span></div><ul>${L.map(m => `<li>🎯 ${mTxt(m)} <em>+${mReward(m)}🪶</em></li>`).join('')}</ul>`;
}
let gTab = 'cos'; export const garageTab = () => gTab;
const HAIR0 = { hair: '#120f1a', hairm: '#ffb92e' }, cssTones = h => h.c ? 'linear-gradient(180deg,' + [h.c[2], h.c[1], h.c[0]].join(',') + ')' : '';
function renderHair() {
  const key = gTab === 'hair' ? 'hair' : 'hairM', cur = P[key], own = /^#/.test(cur), set = v => { P[key] = v; applyHair(); };
  $('gGrid').innerHTML = HAIR.map(h => `<button data-id="${h.id}" class="${h.id === cur ? 'sel' : ''}"><span class="sw hr" style="background:${h.c ? cssTones(h.fade ? { c: [h.c[2], h.c[1], h.c[0]] } : h) : HAIR0[gTab]}"></span><span>${h.name}</span><small>${h.id === cur ? 'In uso' : 'Tocca per usare'}</small></button>`).join('') +
    `<button data-id="mio" class="${own ? 'sel' : ''}"><input type="color" id="hairPick" aria-label="Scegli il colore dei capelli" value="${own ? cur : HAIR0[gTab]}"><span>Colore a scelta</span><small>${own ? 'In uso' : 'Tocca per scegliere'}</small></button>`;
  const pick = $('hairPick'); pick.oninput = () => set(pick.value); pick.onchange = () => { set(pick.value); save(); renderGarage(); }; pick.onclick = e => e.stopPropagation();
  for (const b of $('gGrid').querySelectorAll('button')) b.onclick = () => { if (b.dataset.id === 'mio') { pick.click(); return; } set(b.dataset.id); save(); const y = $('gGrid').scrollTop; renderGarage(); $('gGrid').scrollTop = y; };
}
export function renderGarage() {
  { const b = document.querySelector('#s4 .tabs button[data-tab="hair"]'); if (b) b.hidden = herKid(); if (herKid() && gTab === 'hair') gTab = 'cos'; } // looks of the couple: only when they drive
  const items = gTab === 'pilota' ? PILOTS : gTab === 'buddy' ? (herKid() ? BUDDIES.slice(1) : BUDDIES) : gTab === 'glider' ? GLIDERS : gTab === 'kart' ? KARTS : gTab === 'paint' ? PAINTS : gTab === 'hat' ? HATS : gTab === 'cos' ? COS : gTab === 'cosm' ? COSM : TRAILS, sel = gTab === 'pilota' ? P.pilota : gTab === 'buddy' ? buddyNow() : gTab === 'glider' ? P.glider : gTab === 'kart' ? P.kart : gTab === 'paint' ? P.paint : gTab === 'hat' ? P.hat : gTab === 'cos' ? P.cos : gTab === 'cosm' ? P.cosM : P.trail;
  $('gPiume').textContent = 'Piume ' + fmtN(P.piume) + ' · Livello ' + P.lvl;
  for (const b of document.querySelectorAll('#s4 .tabs button')) b.classList.toggle('sel', b.dataset.tab === gTab);
  renderPlate();
  if (gTab === 'hair' || gTab === 'hairm') { renderHair(); return; }
  const dog = gTab === 'cos' && herKid() ? `<button data-dog="biscotto" class="tile dogT ${buddyNow() !== 'nessuno' ? 'sel' : ''}" style="background:${tileBg('buddy', 'biscotto')}"><span>Con Biscotto</span><small>${buddyNow() !== 'nessuno' ? 'In uso' : 'Tocca per usare'}</small></button>` +
    `<button data-dog="nessuno" class="tile dogT ${buddyNow() === 'nessuno' ? 'sel' : ''}" style="background:${tileBg('buddy', 'nessuno')}"><span>Senza Biscotto</span><small>${buddyNow() === 'nessuno' ? 'In uso' : 'Tocca per usare'}</small></button>` : '';
  $('gGrid').innerHTML = dog + items.map(it => { const own = P.owned.includes(gTab + ':' + it.id) || it.cost === 0, lock = P.lvl < it.lvl;
    // no emoji: the name over a themed pattern; paints show the glossy colour itself
    const hex = gTab === 'paint' && !it.rainbow && !it.own ? '#' + it.col.toString(16).padStart(6, '0') : '', dark = hex && C3(hex).getHSL({}).l < 0.42;
    const bg = gTab === 'paint' && !it.own ? (it.rainbow ? 'linear-gradient(135deg,#ff5a5a,#ffa83a,#ffe14a,#5ad66a,#4aa8ff,#9a6aff)' : `radial-gradient(120% 80% at 30% 10%, rgba(255,255,255,.75), rgba(255,255,255,0) 45%), linear-gradient(160deg, ${hex}, ${hex})`) : tileBg(gTab, it.id);
    return `<button data-id="${it.id}" class="tile ${it.id === sel ? 'sel' : ''} ${!own ? 'lock' : ''} ${dark ? 'dark' : ''}" style="background:${bg}"><span>${it.name}</span><small>${own ? (it.id === sel ? 'In uso' : 'Tocca per usare') : lock ? 'Livello ' + it.lvl : it.cost + ' piume'}</small></button>`; }).join('');
  for (const b of $('gGrid').querySelectorAll('button[data-dog]')) b.onclick = () => { P.buddy = b.dataset.dog; applyBuddy(); save(); renderGarage(); garageHook && garageHook('buddy'); };
  for (const b of $('gGrid').querySelectorAll('button[data-id]')) b.onclick = () => {
    const it = items.find(x => x.id === b.dataset.id), tag = gTab + ':' + it.id, own = P.owned.includes(tag) || it.cost === 0;
    if (!own) { if (P.lvl < it.lvl) { toast('Si sblocca al livello ' + it.lvl, '#c8443a'); return; } if (P.piume < it.cost) { toast('Servono ancora ' + (it.cost - P.piume) + ' 🪶', '#c8443a'); return; }
      P.piume -= it.cost; P.owned.push(tag); P.stats.buys++; checkAch(); toast('Sbloccato: ' + it.name + '!'); }
    if (gTab === 'pilota') { P.pilota = it.id; applyPilot(); } else if (gTab === 'buddy') { P.buddy = it.id; applyBuddy(ok => { if (!ok) toast('Vagoncino non caricato, riprova', '#c8443a'); }); } else if (gTab === 'glider') { P.glider = it.id; applyGlider(ok => { if (!ok) toast('Deltaplano non caricato, riprova', '#c8443a'); }); } else if (gTab === 'kart') { P.kart = it.id; P.kart0 = ''; applyKart(ok => { if (!ok) toast('Kart non caricato, riprova', '#c8443a'); }); } else if (gTab === 'paint') { P.paint = it.id; applyPaint(); } else if (gTab === 'hat') { P.hat = it.id; applyHat(); } else if (gTab === 'cos') { P.cos = it.id; applyCostume(); applyHair(); applyBuddy(); pairKart(); } else if (gTab === 'cosm') { P.cosM = it.id; applyCostume(); pairKart(); } else P.trail = it.id;
    save(); renderGarage(); garageHook && garageHook(gTab);
  };
}
let garageHook = null; export const onGarage = f => { garageHook = f; };
export function renderAch() {
  $('achL').innerHTML = ACH.map(a => `<div class="${P.ach[a.id] ? '' : 'no'}"><i>${a.icon}</i><span><b>${a.name}</b>${a.txt}</span><em>${P.ach[a.id] ? '✓' : '+' + a.r + '🪶'}</em></div>`).join('');
}
export function renderDaily() {
  const d = dailyInfo(), names = ROUTE_NAME;
  $('dailyCard').innerHTML = `<h3>${d.mod.name}</h3><p>${d.mod.txt}.</p><p>Percorso di oggi: <b>${names[routeKey(d.sec, d.track)]}</b></p><p>Obiettivo: <b>${fmtN(d.target)} punti</b></p>` +
    (d.done ? `<p>✅ Completata oggi! Torna domani per allungare la serie 🔥</p>` : d.best ? `<p>Il tuo migliore oggi: ${fmtN(d.best)} punti</p>` : '') +
    `<p>Premio: <b>${120 + 20 * Math.min(P.streak + 1, 7)} 🪶</b> e serie di giorni: <b>🔥 ${P.streak}</b></p>`;
}
for (const b of document.querySelectorAll('#s4 .tabs button')) b.onclick = () => { gTab = b.dataset.tab; renderGarage(); };

// ---------- results ----------
// end of race, in the style of kart racers on phones: big position, stars, the score counting up and the record; everything
// else (score breakdown, challenges, levels, achievements) waits in "Dettagli della gara"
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
  el.innerHTML = `<div id="rScore"><span id="rScoreN">0</span><small>punti</small></div>
    <div id="rRec" class="${R.newBest ? 'new' : ''}">${R.newBest ? 'Nuovo record!' : 'Record ' + fmtN(R.bestPrev)}</div>
    <div class="rPills"><span>+${fmtN(gain)} piume</span>${lvl ? `<span class="up">Livello ${lvl}!</span>` : ''}${R.daily && R.daily.got && R.daily.first ? '<span class="up">Sfida del giorno fatta</span>' : ''}</div>`;
  $('rMoreB').textContent = 'Dettagli della gara' + (doneM || R.ach.length || R.ups.length ? ' · novità ' + (doneM + R.ach.length + R.ups.length) : '');
  dt.innerHTML = `<div class="rRows">${rows.map(([a, b]) => `<span>${a}</span><b>${fmtN(b)}</b>`).join('')}<span><b>Totale</b></span><b>${fmtN(R.total)}</b></div>
    ${R.daily ? `<div class="rLine">${R.daily.got ? (R.daily.first ? 'Sfida del giorno completata · serie ' + R.daily.streak : 'Sfida del giorno già completata') : 'Sfida del giorno: servono ' + fmtN(R.daily.target) + ' punti'}</div>` : ''}
    <h3>Sfide</h3><div class="rMiss">${R.miss.map(m => `<div class="in ${m.done ? 'ok' : ''}">${m.done ? m.txt + ' <b>+' + m.r + '</b><small>Nuova sfida: ' + m.next + '</small>' : m.txt + (m.n > 1 ? ' (' + m.have + '/' + m.n + ')' : '')}</div>`).join('')}</div>
    <div class="rXp">Livello ${R.lvl0}<div class="bar"><i id="rXpI"></i></div></div>
    ${R.ups.map(u => `<div class="rLine up">Livello ${u.lvl} · +${u.r} piume${u.unlock.length ? '<small>Sbloccati: ' + u.unlock.join(', ') + '</small>' : ''}</div>`).join('')}
    ${R.ach.length ? '<h3>Traguardi</h3>' + R.ach.map(a => `<div class="rLine up">${a.name} · +${a.r} piume</div>`).join('') : ''}
    <div class="rGain">+${fmtN(gain)} piume · totale ${fmtN(P.piume)}</div>`;
  $('rMore').classList.add('hide');
  const t0 = performance.now(), D = 1400;
  const step = now => { const k = Math.min(1, (now - t0) / D); $('rScoreN').textContent = fmtN(R.total * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); else $('rRec').classList.add('in'); }; requestAnimationFrame(step);
}
applyPaint(); applyHat(); applyCostume(); applyHair(); applyKart();
