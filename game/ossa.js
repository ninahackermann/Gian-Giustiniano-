// The bone yard of the Desert: long ago this was a sea, and in a bend of the second climb the sand has given back a whale. A track leaves the road on the left, enters the mouth, passes under the ribs and joins the
// road again: it is shorter than the bend, but between the ribs the sand is soft, so it pays only for whoever has a turbo. The skull lifts when somebody comes near, and falls shut behind him; every rib rings like a
// key of a marimba. In each race one rival goes in, to show that one can. Models: art/blender/balena_deserto.py. The design is original.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, project, sstep, lerp, clamp, vnoise, rumoreU, OSSA, ossaU } from './core.js';
import { loadModel, build } from './modelli.js';
import { V3, NOISE } from './strade.js';
import { orloM } from './sabbia.js';
import { aggiungi } from './salti_pista.js';
import { makeMillet } from './actors.js';
import { nube } from './deserto_due.js';

const IDS = 'costole costole_rotte vertebra cranio mandibole pinna'.split(' '), D = {}; let chiesto = null, pronta = false;
export const ossaLoad = () => chiesto ||= Promise.all(IDS.map(k => loadModel('sab_' + k).then(d => { D[k] = d; }))).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export const ossaPronte = () => pronta;
const PI = Math.PI, tp = {}, M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), P = V3(), S = V3(), W = V3(), COL = new THREE.Color();
const comp = (x, y, z, rx, ry, rz, sx, sy = sx, sz = sx, m = M) => m.compose(P.set(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), S.set(sx, sy, sz));

// old bone: pores, cracks along the grain; in the shade it keeps its own pale colour, the red of the sand under it only warms it
const ossoM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.80, envMapIntensity: 0.55 });
ossoM.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.vertexShader = 'varying vec3 vO;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vO=position;');
  sh.fragmentShader = 'varying vec3 vO;\n' + NOISE + '\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { float vic=smoothstep(30.,5.,length(vViewPosition)); vec3 an=abs(normalize(cross(dFdx(vO),dFdy(vO)))); vec2 q=an.y>.62?vO.xz:an.x>an.z?vO.zy:vO.xy; float n=vn(q*vec2(7.,1.3)), m=vn(q*.8+3.), p=vn(q*24.); float cr=smoothstep(.055,.0,abs(n-.5))*smoothstep(.46,.66,m);
    diffuseColor.rgb=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.5,.2))),diffuseColor.rgb,.72)*vec3(1.05,1.03,1.); diffuseColor.rgb=pow(diffuseColor.rgb,vec3(.74)); diffuseColor.rgb*=(.90+.20*m)*(1.-.42*cr*vic)*(1.-.17*smoothstep(.60,.84,p)*vic); }`)
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
  { vec3 a=reflectedLight.indirectDiffuse; float l=dot(a,vec3(.28,.52,.20)); reflectedLight.indirectDiffuse=mix(l*vec3(1.05,1.,.92),a,.34)*1.30; }`); }; ossoM.customProgramCacheKey = () => 'osso';

// ---------- the track ----------
// every two metres of road: where the track passes, how much it turns away from the road (a), how long it is from its start (q), how many metres of road each of its metres is worth (k)
const N = (OSSA.b - OSSA.a) / 2, tab = [];
function misura() { tab.length = 0; let q = 0, o = null; for (let i = 0; i <= N; i++) { const s = OSSA.a + i * 2, p = worldAt(s, ossaU(s), V3()); if (o) q += Math.hypot(p.x - o.x, p.z - o.z); tab.push({ s, q, x: p.x, z: p.z, a: 0, k: 1 }); o = p; }
  for (let i = 0; i <= N; i++) { const A = tab[Math.max(0, i - 1)], B = tab[Math.min(N, i + 1)], h = Math.atan2(B.x - A.x, B.z - A.z); pathAt(tab[i].s, tp); tab[i].a = Math.atan2(Math.sin(h - tp.h), Math.cos(h - tp.h)); tab[i].k = (B.s - A.s) / Math.max(0.1, B.q - A.q); } }
const leggi = (s, k) => { const i = clamp((s - OSSA.a) / 2, 0, N - 1e-6), j = i | 0; return lerp(tab[j][k], tab[j + 1][k], i - j); };
const metro = q => { let a = 0, b = N; while (b - a > 1) { const m = (a + b) >> 1; tab[m].q <= q ? a = m : b = m; } return lerp(tab[a].s, tab[b].s, clamp((q - tab[a].q) / (tab[b].q - tab[a].q), 0, 1)); };
const verso = s => { pathAt(s, tp); return tp.h + leggi(s, 'a'); }, pende = s => Math.atan((roadY(s + 3) - roadY(s - 3)) / 6 * leggi(s, 'k'));
// a place on the track: q metres after its start, x to the RIGHT of whoever drives it
function luogo(q, x = 0) { const s = metro(q), h = verso(s); worldAt(s, ossaU(s), W); return { s, h, t: pende(s), x: W.x - Math.cos(h) * x, z: W.z + Math.sin(h) * x, y: roadY(s) - 0.08 }; }
const terra = (l, x) => { if (Math.abs(x) < 7) return l.y; const p = project(l.x, l.z, l.s), d = p.u - 16; return heightAt(p.s, d > 0 && p.s > OSSA.curva[0] && p.s < OSSA.curva[1] ? 16 + d / (1 - Math.min(0.8, d / 93.6)) : p.u); };
export const ossaA = s => tab.length && s > OSSA.a && s < OSSA.b ? leggi(s, 'a') : 0, ossaK = s => tab.length ? leggi(s, 'k') : 1;

// its sand: two ruts, a little bank on each side; where it leaves the road it comes out of the asphalt little by little
const XS = [-5.6, -4.5, -3.8, -3.2, -2.4, -1.65, -1.1, -0.55, 0, 0.55, 1.1, 1.65, 2.4, 3.2, 3.8, 4.5, 5.6];
function pista() { const p = [], c = [], ix = [], chi = new THREE.Color('#e6b475'), med = new THREE.Color('#c98a4c'), scu = new THREE.Color('#a66c3a'), n = Math.round((OSSA.b - OSSA.a) / 1.6), K = XS.length;
  for (let j = 0; j <= n; j++) { const s = OSSA.a + (OSSA.b - OSSA.a) * j / n, h = verso(s), u = ossaU(s), ce = sstep(OSSA.a + 1, OSSA.a + 30, s) * sstep(OSSA.b - 1, OSSA.b - 34, s), mo = sstep(MOLLE[0] - 8, MOLLE[0] + 4, s) * sstep(MOLLE[1] + 8, MOLLE[1] - 4, s); worldAt(s, u, W); const ox = W.x, oz = W.z;
    for (let i = 0; i < K; i++) { const x = XS[i] + 0.35 * vnoise(s * 0.21, i * 0.9) * (Math.abs(XS[i]) > 3 ? 1 : 0.3), a = Math.abs(x), banco = Math.exp(-(((a - 3.7) / 0.5) ** 2)), solco = Math.exp(-(((a - 1.12) / 0.34) ** 2));
      const y = 0.080 + 0.030 * ce + 0.17 * banco * ce * (0.8 + 0.5 * vnoise(s * 0.33, x)) - 0.045 * solco * (1 - 0.5 * mo) * ce + mo * (0.05 * vnoise(s * 0.5, x * 0.8) + 0.035 * Math.sin(s * 2.3 + 0.8 * x + 2 * vnoise(s * 0.11, x * 0.3)));
      const px = ox - Math.cos(h) * x, pz = oz + Math.sin(h) * x; p.push(px, roadY(project(px, pz, s).s) + y, pz); /* (it crosses the slope at an angle) */ COL.copy(med).lerp(chi, clamp(0.45 + 0.45 * banco + 0.4 * mo + 0.18 * vnoise(s * 0.4, x), 0, 1)).lerp(scu, 0.75 * solco * (1 - 0.65 * mo)); c.push(COL.r, COL.g, COL.b, ce * sstep(5.5, 4.0, a) * (0.86 + 0.14 * sstep(3.4, 1.2, a)));
      if (i && j) { const q = j * K + i; ix.push(q - K - 1, q - K, q - 1, q - K, q, q - 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 4)); g.setIndex(ix); g.computeVertexNormals(); return g; }

// ---------- the whale ----------
// y: metres after the joint of the neck. The spine runs level over the ribs, then turns away to the left and goes back under the sand
const COLLO = 97, PASSO = 2.45, NC = 13, NV = 33, sm = t => { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }, yV = i => 0.9 + i * PASSO * (i < 4 ? 0.6 : 1) - (i >= 4 ? 3.92 : 0), yC = i => 4.5 + i * PASSO;
const altaV = y => 8.4 + 0.45 * Math.sin(Math.min(1, y / 36) * PI) - 9.7 * sm((y - 40) / 34), latoV = y => -15 * sm((y - 27) / 52), kC = i => 1 - 0.10 * (1 - Math.min(1, i / 2)) - 0.16 * Math.max(0, (i - 8) / 5);
const MOLLE = [0, 0], NOTE = [262, 294, 330, 392, 440, 523, 587, 659, 784, 880, 1047, 1175, 1319];
let O = null, T = 0;
export function ossaPosa(sc) { ossaVia(sc); if (!pronta) return false; misura(); MOLLE[0] = metro(COLLO + 2); MOLLE[1] = metro(COLLO + 41);
  const g = new THREE.Group(), pezzi = d => { const L = []; build(d).traverse(o => { if (o.isMesh) { o.material = ossoM; L.push(o); } }); return L; }; O = { g, s: metro(COLLO), prima: 0, a: 0.27, v: 0, ap: 0, furbo: -1, cs: [], q: [], cade: 0, pol: 0 };
  { const m = new THREE.Mesh(pista(), orloM); m.receiveShadow = true; m.renderOrder = -1; g.add(m); O.pista = m; }
  const l0 = luogo(COLLO), testa = new THREE.Group(); testa.position.set(l0.x, l0.y, l0.z); testa.rotation.set(l0.t, l0.h + PI, 0, 'YXZ'); O.perno = new THREE.Group(); O.perno.position.y = 8.4; testa.add(O.perno); for (const o of pezzi(D.cranio)) { const m = new THREE.Mesh(o.geometry, o.material); m.position.y = -8.4; m.castShadow = m.receiveShadow = true; O.perno.add(m); } for (const o of pezzi(D.mandibole)) { const m = new THREE.Mesh(o.geometry, o.material); m.castShadow = m.receiveShadow = true; testa.add(m); } g.add(testa); O.testa = testa; O.l0 = l0;
  const folla = (d, L) => pezzi(d).map(o => { const m = new THREE.InstancedMesh(o.geometry, o.material, L.length); L.forEach((q, i) => m.setMatrixAt(i, q)); m.castShadow = m.receiveShadow = true; m.computeBoundingSphere(); g.add(m); return m; });
  const V = []; for (let i = 0; i < NV; i++) { const y = yV(i), x = latoV(y), l = luogo(COLLO + y, x), dx = (latoV(y + 0.5) - latoV(y - 0.5)), dy = altaV(y + 0.5) - altaV(y - 0.5), k = (i < 26 ? 1 : Math.max(0.35, 1 - (i - 26) * 0.08)) * (i < 4 ? 0.72 : 1); V.push(comp(l.x, terra(l, x) + altaV(y), l.z, l.t + Math.atan(dy), l.h + PI - Math.asin(clamp(dx, -0.9, 0.9)), -0.05 * Math.sin(i * 2.7), k, k, k, new THREE.Matrix4())); }
  // more of them lie about, half buried, along the track before the mouth
  for (const [q, x, k, r] of [[33, -5.9, 0.5, 1.1], [47, -5.5, 0.42, 2.3], [57, -7.2, 0.62, 0.4], [66, -9.4, 0.75, 2.9], [92, 7.4, 0.5, 1.4], [167, -6.0, 0.55, 1.9], [160, 6.0, 0.44, 0.2], [186, -5.8, 0.5, 2.6]]) { const l = luogo(q, x); if (x > 0 && ossaU(l.s) - x < 17.5) continue; /* never on the road */ V.push(comp(l.x, terra(l, x) - 0.12 * k, l.z, 0.5 * Math.sin(q), r, 0.6 + 0.5 * Math.cos(q), k, k, k, new THREE.Matrix4())); }
  folla(D.vertebra, V);
  // the ribs
  const sane = [], rotte = []; for (let i = 0; i < NC; i++) { const y = yC(i), k = kC(i), l = luogo(COLLO + y, latoV(y)), c = { l, k, kz: (0.90 + 0.10 * k) * (1 + 0.02 * Math.sin(i * 2.1)), rx: 0.03 * Math.sin(i * 1.9), t: 9 }; const L = i === 4 || i === 9 ? rotte : sane; c.dove = L; c.n = L.length; L.push(costola(c, 0, new THREE.Matrix4())); O.cs.push(c); }
  const A = folla(D.costole, sane), B = folla(D.costole_rotte, rotte); for (const c of O.cs) c.m = c.dove === sane ? A : B;
  for (const [y, x, ry, sx] of [[4, -9.6, 0.45, 1], [6, 9.4, -0.55, -1]]) { const l = luogo(COLLO + y, x); for (const o of pezzi(D.pinna)) { const m = new THREE.Mesh(o.geometry, o.material); m.position.set(l.x, terra(l, x) - 0.05, l.z); m.rotation.set(l.t, l.h + PI + ry, 0, 'YXZ'); m.scale.set(sx, 1, 1); m.castShadow = m.receiveShadow = true; g.add(m); } }
  g.traverse(o => { if (o.isMesh) o.userData.keep = true; }); g.visible = false; sc.add(g); return true; }
export function ossaVia(sc) { if (!O) return; sc.remove(O.g); O.g.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); O.pista.geometry.dispose(); O = null; }
const costola = (c, giro, m = M2) => comp(c.l.x, c.l.y, c.l.z, c.l.t + c.rx, c.l.h + PI, giro, c.k, c.kz, 1, m);
// a line of millet leads through it
aggiungi('ossa', 8, function* (grp, items) { if (!tab.length) misura(); for (const [q, x] of [[46, 0], [70, 0.4], [104, -1.2], [113, 0.6], [122, 1.4], [131, 0], [152, -1], [176, 0]]) { const s = metro(q), u = ossaU(s) + x, m = makeMillet(), w = worldAt(s, u); m.position.set(w.x, roadY(s) + 1.05, w.z); grp.add(m); items.push({ kind: 'millet', m, s, u }); } });

// ---------- driving through it ----------
// Whoever keeps to the very edge of the road where the track begins goes in; until the gate one can still steer back. While on it the kart is led by the track instead of the road
export const BALENA = { nome: 'balena', a: OSSA.a + 14, b: OSSA.b - 2, largo: OSSA.largo, U: ossaU, A: ossaA, K: ossaK }; // the track as game.js drives along it (the ways of the witch's house are made the same: dolci_vie.js)
export function taglio(st, corre, dt) { if (!O) return 0; const s = st.s, qui = corre && !st.fly && s > OSSA.a + 8 && s < OSSA.b - 1, c = qui ? ossaU(s) : 0;
  if (!qui) st.tg = 0; else if (!st.tg) { if (!st.glide && !st.air && s < OSSA.a + 58 && st.u > Math.max(7.6, c - 2.4)) st.tg = BALENA; } else if (s < OSSA.a + 36 && (st.steer || 0) < -0.35 && st.u < c - 2.6 && st.u < 9.3) st.tg = 0;
  st.tgA = lerp(st.tgA || 0, st.tg ? leggi(s, 'a') : 0, 1 - Math.exp(-dt * 8)); return st.tg; }
// the soft sand between the ribs: whoever has no turbo sinks a little and slows down
export function frenaOssa(st, v, forte) { st.molle = !!st.tg && !st.air && st.s > MOLLE[0] && st.s < MOLLE[1] && !forte; return st.molle ? Math.min(v, 15.5) : v; }
// the rival that goes in: the first one to get there a little ahead of you (or whoever comes first, if they are all behind)
export function ossaRivale(b, gap) { if (!O) return null; const s = b.s; if (O.furbo < 0 && s > OSSA.a - 14 && s < OSSA.a + 6 && (gap > 7 && gap < 95 || gap < -4 && gap > -30)) O.furbo = b.k; return b.k === O.furbo && s > OSSA.a - 16 && s < OSSA.b - 3 ? lerp(8, ossaU(s), sstep(OSSA.a - 16, OSSA.a + 24, s)) : null; }

export function ossaTick(dt, st, bots, corre, fai) { if (!O) return; T += dt; const s = st.s, vis = s > OSSA.a - 420 && s < OSSA.b + 100; O.g.visible = vis; if (s < O.prima - 200) { O.furbo = -1; O.dentro = 0; } const p0 = O.prima; O.prima = s; if (!vis) return;
  // the skull: it lifts for whoever comes, and drops when he is through
  const d = O.s - s, su = d < 84 && d > -17 ? 1 : 0; if (su !== O.ap) { O.ap = su; if (su) fai.apre(O.l0.x, O.l0.y, O.l0.z); else O.cade = 1; }
  { const n = Math.max(1, Math.ceil(dt / 0.012)), h = dt / n; for (let i = 0; i < n; i++) { if (su) O.v += ((-0.06 - O.a) * 15 - O.v * 5.2) * h; else O.v += 3.4 * h; O.a += O.v * h; if (O.a > 0.27) { O.a = 0.27; if (O.cade && O.v > 0.4) { O.cade = 0; for (const [x, z] of [[-4, 14], [4, 15], [0, 19]]) { const l = luogo(COLLO - z, x); nube(l.x, l.y + 0.7, l.z, 2.4, 1.3, 0, 1.5, 0, 0.75); } fai.chiude(O.l0.x, O.l0.y, O.l0.z, Math.abs(d)); } O.v *= -0.22; } } } O.perno.rotation.x = O.a;
  // the ribs ring as one passes
  if (corre) { const suona = (a, b, k) => { for (let i = 0; i < NC; i++) { const c = O.cs[i]; if (a < c.l.s && b >= c.l.s) { c.t = 0; c.f = k; fai.nota(NOTE[i], k); } } }; if (st.tg && s - p0 < 8) suona(p0, s, 1); const b = bots.find(q => q.k === O.furbo && q.on); if (b) { if (b.s - (O.b0 ?? b.s) < 8 && Math.abs(b.s - s) < 90) suona(O.b0 ?? b.s, b.s, 0.35 * clamp(1 - Math.abs(b.s - s) / 90, 0, 1)); O.b0 = b.s; }
    if (st.tg && !O.dentro && s > O.s - 14) { O.dentro = 1; fai.entra(); }
    if (st.tg && st.s > MOLLE[0] && st.s < MOLLE[1] && T > O.pol) { O.pol = T + 0.11; const l = luogo(leggi(s, 'q') - 1.6, (Math.random() - 0.5) * 2 - (st.u - ossaU(s))); nube(l.x, l.y + 0.5, l.z, 1.1 + 0.5 * Math.random(), 0.8, 0, 1.6, 0, st.molle ? 0.55 : 0.38); } }
  let mossi = 0; for (const c of O.cs) if (c.t < 1.6) { c.t += dt; const g = c.t >= 1.6 ? 0 : 0.05 * c.f * Math.exp(-3.2 * c.t) * Math.sin(27 * c.t); costola(c, g); for (const m of c.m) { m.setMatrixAt(c.n, M2); m.instanceMatrix.needsUpdate = true; } mossi++; } }
