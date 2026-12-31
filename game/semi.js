// The seeds of a course. A surface that is met for the first time while you race has to be worked out by the graphics card there and then, and the picture stops: a cave, a castle, a jungle
// were ten or twenty of them, one after the other. semi_tavola.js knows which surfaces each course uses from the start to the nest (it is written by a test that drives through all of it):
// here a speck of each is made while the course is being chosen, worked out in the background and drawn once on a single point. By the time the race starts there is nothing left to do.
import * as THREE from 'three';
import { scene } from './core.js';
import { tutte, fatture, prima } from './lesto.js';
import { daVedereUno, nuova } from './occhiata.js';
import { TAVOLA, ELENCO, FORME } from './semi_tavola.js';

// what tells one surface from another: how it is drawn and the words of its program
const breve = s => { let a = 5381, b = 52711; for (let i = 0; i < s.length; i++) { const c = s.charCodeAt(i); a = Math.imul(a, 33) ^ c; b = Math.imul(b, 31) + c | 0; } return (a >>> 0).toString(36) + (b >>> 0).toString(36); };
const SI = 'transparent vertexColors flatShading map normalMap roughnessMap metalnessMap emissiveMap aoMap alphaMap bumpMap lightMap clearcoat sheen transmission iridescence alphaToCoverage premultipliedAlpha alphaTest wireframe'.split(' ');
export const firma = (m, intera) => (intera ? L => L : L => breve(L.join('|')))([m.type, m.side, m.blending, m.fog !== false, m.toneMapped !== false, ...SI.map(k => m[k] ? 1 : 0), JSON.stringify(m.defines || ''), ...[m.customProgramCacheKey(), m.vertexShader || '', m.fragmentShader || ''].map(t => String(t).replace(/\r/g, ''))]); // (without the line endings: they change from a copy of the files to another)
// the kind of its points, in a word: position3f,normal3bn,aEi1f (i: one for each of the crowd)
export const forma = g => { const L = []; for (const n in g.attributes) { const a = g.attributes[n], t = a.array || a.data?.array; if (!t) return ''; L.push(n + (a.isInstancedBufferAttribute ? 'i' : '') + '.' + a.itemSize + t.constructor.name[0] + t.BYTES_PER_ELEMENT + (a.normalized ? 'n' : '')); } return L.join(','); };
const TIPI = { F4: Float32Array, U1: Uint8Array, I1: Int8Array, U2: Uint16Array, I2: Int16Array, U4: Uint32Array, I4: Int32Array };
const granello = f => { if (!f) return null; const g = new THREE.BufferGeometry(); for (const q of f.split(',')) { const [n, t] = q.split('.'), i = n.endsWith('i') && n !== 'i', T = TIPI[t.slice(1, 3)]; if (!T) return null; const d = new T(+t[0] * 3); g.setAttribute(i ? n.slice(0, -1) : n, i ? new THREE.InstancedBufferAttribute(d, +t[0], t.endsWith('n')) : new THREE.BufferAttribute(d, +t[0], t.endsWith('n'))); } g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e-3); return g; };

let nomi = null; // the surfaces of the page by name (they are some hundreds: a few milliseconds at a time)
function* nomina() { if (nomi) return; tutte.chiusa = true; const N = new Map(); let t0 = performance.now(); for (const m of tutte) { let q; try { q = firma(m); } catch { continue; } if (!N.has(q)) N.set(q, m); if (performance.now() - t0 > 4) { yield; t0 = performance.now(); } } nomi = N; }
export function nomiSemi(k) { for (const _ of nomina()); const N = new Map(nomi); for (const m of chiedi(k)) if (!N.has(firma(m))) N.set(firma(m), m); return N; }
// the surfaces that a scene makes by itself, asked for before their time
const chiedi = k => { const L = []; for (const f of fatture[k] || []) try { L.push(...[].concat(f() || [])); } catch (e) { console.warn('Semi', k, e); } return L; };

// one speck: a surface on the kind of thing it will be seen on (m one thing, f a crowd, fc a coloured crowd, p points, l lines; d in front: the material of its shadow)
const nudaM = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }); function speck([, tipo, f], m) { const g = granello(FORME[+f]); if (!g) return null; const ombra = tipo[0] === 'd', q = ombra ? tipo.slice(1) : tipo, s = ombra ? nudaM : m;
  const o = q[0] === 'p' ? new THREE.Points(g, s) : q[0] === 'l' ? new THREE.LineSegments(g, s) : q[0] === 'f' ? new THREE.InstancedMesh(g, s, 1) : new THREE.Mesh(g, s); if (q[0] === 'f') { o.instanceMatrix.array.fill(0); o.boundingSphere = g.boundingSphere; if (q[1] === 'c') o.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(3), 3); }
  if (ombra) { o.customDepthMaterial = m; o.castShadow = true; } else o.receiveShadow = true; o.frustumCulled = false; o.layers.set(28); return o; }

// ---------- the work, a little in every frame of the menu ----------
const X = { k: null, t: 0, G: null, it: null, poi: null, pianta: null, fatto: false };
function* semina(C, scopri) { yield* nomina(); const mie = new Map(), G = C.G = new THREE.Group(); G.name = 'semi'; G.visible = false; let manca = (TAVOLA[C.k] || '').split(' ').filter(Boolean).map(i => ELENCO[parseInt(i, 36)].split(' '));
  const pianta = L => { for (const m of L) { const q = firma(m); if (!mie.has(q)) mie.set(q, m); } const N = []; manca = manca.filter(r => { const m = nomi.get(r[0]) || mie.get(r[0]), o = m && speck(r, m); if (o) N.push(o); return !o; }); return N; };
  const metti = N => { if (!N.length) return; const g = new THREE.Group(); g.name = 'semi'; g.add(...N); G.add(g); if (!G.parent) scene.add(G); scopri(g, G); };
  const L = chiedi(C.k); C.pianta = L => metti(pianta(L)); yield; metti(pianta(L)); yield;
  // what is better painted or loaded before the start; then whoever was still missing is asked for once more
  C.poi ||= (prima[C.k] || []).map(f => f()); while (C.poi.length) { let r; try { r = C.poi[0].next(); } catch (e) { console.warn('Semi', C.k, e); r = { done: true }; } if (r.done) { C.poi.shift(); if (r.value?.isMaterial) metti(pianta([r.value])); } yield; }
  if (manca.length && prima[C.k]) { for (let i = 0; i < 90; i++) yield; metti(pianta(chiedi(C.k))); } C.manca = manca;
  // somebody whose program was not ready yet has been passed over: once more
  for (let i = 0; i < 60; i++) { const F = []; G.traverse(o => { if (o.geometry && o.layers.mask === 1 << 28 && nuova(o.geometry)) F.push(o); }); if (!F.length && i > 3) break; for (const o of F) daVedereUno(o); for (let j = 0; j < 12; j++) yield; } C.fatto = true; }
// another course: what was made for the one before is given back (butta: game.js knows how)
export function semiVia(butta) { const G = X.G; X.k = X.G = X.it = X.poi = X.pianta = null; X.fatto = false; if (G) { G.removeFromParent(); butta(G); } }
// k: the course being looked at; pronta: its own scenes are already standing (with their lamps); scopri: the guard of game.js, who works the surfaces out in the background
export function semiTick(k, pronta, scopri, butta) { const t = performance.now(); if (X.k !== k) { semiVia(butta); X.k = k; X.t = t; } if (X.fatto || !pronta || t - X.t < 900) return; X.it ||= semina(X, scopri); X.it.next(); }
// the button has been pressed: the specks that are still missing are made at once, and are worked out together with the rest behind the words
export function semiOra(k, butta) { if (X.k !== k) { semiVia(butta); X.k = k; } if (X.fatto) return; X.it ||= semina(X, () => {}); for (let i = 0; i < 4000 && !(X.G?.parent && X.G.children.length); i++) if (X.it.next().done) break; }
// and what is better painted or put together before the start, if whoever plays was quicker than us: game.js has it done behind the words «Si parte…», so that nobody has to do it on the road
export function* semiResto() { X.poi ||= (prima[X.k] || []).map(f => f()); const L = X.poi; while (L.length) { let r; try { r = L[0].next(); } catch (e) { console.warn('Semi', X.k, e); r = { done: true }; } if (r.done) { L.shift(); if (r.value?.isMaterial) X.pianta?.([r.value]); } yield; } }
export const semiVivi = () => !!X.G && !X.fatto;
export const semiStato = tutto => ({ righe: tutto ? X.manca : undefined, k: X.k, fatto: X.fatto, tutti: X.G ? X.G.children.reduce((n, g) => n + g.children.length, 0) : 0, manca: X.manca?.length, poi: X.poi?.length });
