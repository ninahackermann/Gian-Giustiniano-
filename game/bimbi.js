// Hansel and Gretel, of the course «Marzapane»: two skins with bones (art/blender/bimbi.py), moved by hand. A pose says where the hips, the hands and the feet want to be: arms and legs find
// their way by themselves. A scene (hansel.js) only says what each of them is doing: skipping, running, sitting, peeping, laughing, waving.
import * as THREE from 'three';
import { clamp, lerp, sstep } from './core.js';
import { sacco } from './sacco.js';
import { semeDi } from './lesto.js';

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Q = () => new THREE.Quaternion(), PI = Math.PI, U = 0.8; // (U: the poses are written for a body a quarter taller)
let DATI = null, chiesta = null;
const lin = Float32Array.from({ length: 256 }, (_, i) => { const c = i / 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; });
function forma(B, o, q) { const n = q.nv, p = new Uint16Array(B, o, n * 4), N = new Int8Array(B, o + n * 8, n * 4), c = new Uint8Array(B, o + n * 12, n * 4), P = new Float32Array(n * 3), C = new Uint8Array(n * 4), L = new Uint8Array(n), g = new THREE.BufferGeometry();
  for (let i = 0; i < n; i++) { for (let a = 0; a < 3; a++) { P[i * 3 + a] = q.lo[a] + (q.hi[a] - q.lo[a]) * p[i * 4 + a] / 65535; C[i * 4 + a] = c[i * 4 + a]; } L[i] = Math.max(0, N[i * 4 + 3]) * 2; }
  const col = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let a = 0; a < 3; a++) col[i * 3 + a] = lin[C[i * 4 + a]];
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.attributes.position.version = 1; g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); g.setAttribute('color', new THREE.BufferAttribute(col, 3)); g.setAttribute('aLu', new THREE.BufferAttribute(L, 1, true));
  g.setAttribute('skinIndex', new THREE.BufferAttribute(new Uint8Array(B, o + n * 16, n * 4), 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(new Uint8Array(B, o + n * 20, n * 4), 4, true)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(B, o + n * 24, q.ni), 1)); g.boundingSphere = new THREE.Sphere(V(0, 0.75, 0), 1.6); return g; }
export const bimbiLoad = () => chiesta ||= sacco('bimbi').then(B => { const n = new DataView(B).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(B, 4, n))); DATI = Object.fromEntries(h.pelli.map(q => [q.nome, { ossa: q.ossa, g: forma(B, 4 + n + q.da, q) }])); }).catch(e => { chiesta = null; throw e; });
export const bimbiPronti = () => !!DATI;

// ---------- the surface ----------
// every point says how glossy it is (the eyes a lot, wool and felt not at all). uBi: a little light of their own, so that in the wood at dusk one sees their faces
export const luceBimbi = { value: new THREE.Color(0.10, 0.09, 0.08) };
const pelleM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8 });
pelleM.onBeforeCompile = sh => { sh.uniforms.uBi = luceBimbi; sh.vertexShader = 'attribute float aLu; varying float vLu;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vLu = aLu;');
  sh.fragmentShader = 'uniform vec3 uBi; varying float vLu;\n' + sh.fragmentShader.replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor = mix(0.88, 0.14, clamp(vLu, 0.0, 1.0));')
    .replace('#include <opaque_fragment>', `{ float su = dot(normal, normalize((viewMatrix * vec4(0.0, 1.0, 0.0, 0.0)).xyz)) * 0.5 + 0.5, rk = 1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0); outgoingLight *= mix(0.78, 1.04, su); outgoingLight += diffuseColor.rgb * uBi * (0.75 + 0.5 * su + 2.2 * rk * rk * rk); }\n#include <opaque_fragment>`); };
pelleM.customProgramCacheKey = () => 'bimbi'; semeDi('103', () => [pelleM]);

// ---------- poses ----------
const BASE = { py: 0, by: 0.53, bz: 0, br: 0, bg: 0, bi: 0, s1: 0, s2: 0, sy: 0, sz: 0, n: 0, tx: 0, ty: 0, tz: 0, lx: 0.32, ly: 0.60, lz: 0.05, rx: -0.32, ry: 0.60, rz: 0.05, go: 0.7, gb: -0.4, gz: -0.6, fx: 0.10, fy: 0.10, fz: -0.016, fp: 0, ex: -0.10, ey: 0.10, ez: -0.016, ep: 0, ap: 0.25, pal: 0 };
const CHIAVI = Object.keys(BASE), sano = O => Object.assign(O, BASE), pi = (O, s, x, y, z, p) => { if (s > 0) { O.fx = x; O.fy = y; O.fz = z; O.fp = p; } else { O.ex = -x; O.ey = y; O.ez = z; O.ep = p; } }, ma = (O, s, x, y, z) => { if (s > 0) { O.lx = x; O.ly = y; O.lz = z; } else { O.rx = -x; O.ry = y; O.rz = z; } };
const FARE = {
  fermo(O, b, T) { const q = Math.sin(T * 2.1 + b.sfa); O.by = 0.525 + 0.006 * q; O.s2 = 0.02 * q; O.bi = 0.03 * Math.sin(T * 1.3 + b.sfa); ma(O, 1, 0.31, 0.60, 0.05); ma(O, -1, 0.31, 0.60, 0.05); },
  // from one foot to the other, a knee up in front, the arms that swing: a child who is happy
  salta(O, b) { const f = b.passo, s = Math.floor(f) & 1 ? -1 : 1, p = f - Math.floor(f), c = 0.34, a = Math.cos(PI * (f - 0.67)), H = b.alto;
    if (p < c) { const q = p / c; O.by = 0.53 - 0.085 * Math.sin(PI * q); pi(O, s, 0.075, 0.10 + 0.03 * sstep(0.6, 1, q), lerp(0.14, -0.20, q), lerp(-0.18, 0.55, sstep(0.45, 1, q))); pi(O, -s, 0.09, 0.30 + 0.05 * Math.sin(PI * q), lerp(-0.18, 0.10, q), lerp(0.8, 0.25, q)); }
    else { const q = (p - c) / (1 - c); O.py = H * 4 * q * (1 - q); O.by = 0.535; pi(O, s, 0.08, lerp(0.13, 0.31, sstep(0, 0.8, q)), lerp(-0.20, -0.18, q) - 0.07 * Math.sin(PI * q), 0.85); pi(O, -s, 0.09, lerp(0.30, 0.10, sstep(0.55, 1, q)) + 0.17 * Math.sin(PI * Math.min(1, q * 1.15)), lerp(0.10, 0.14, q) + 0.15 * Math.sin(PI * q), lerp(0.25, -0.18, q)); }
    O.br = 0.09; O.sy = -0.20 * a; O.bi = 0.05 * a; O.tz = -0.10 * a; O.tx = -0.05; ma(O, 1, 0.34, 0.68 + 0.20 * a, 0.30 * a - 0.02); ma(O, -1, 0.34, 0.68 - 0.20 * a, -0.30 * a - 0.02); },
  corre(O, b) { const f = b.passo * PI, c = Math.cos(f), n = Math.sin(f); O.by = 0.50 + 0.035 * Math.abs(n); O.py = 0.05 * Math.abs(n); O.br = 0.30; O.tx = -0.22; O.sy = -0.18 * c;
    for (const s of [1, -1]) { const z = c * s, su = Math.max(0, -n * s); pi(O, s, 0.075, 0.10 + 0.24 * su, 0.27 * z - 0.05, 0.9 * su * (z < 0.2 ? 1 : 0.4)); ma(O, s, 0.27, 0.80 + 0.10 * Math.max(0, -z), -0.24 * z + 0.10); } },
  siede(O, b, T) { const q = Math.sin(T * 3.1 + b.sfa); O.by = 0.13; O.br = -0.10 + 0.03 * q; O.s1 = 0.05; O.s2 = 0.05; pi(O, 1, 0.11, 0.13 + 0.03 * Math.sin(T * 7 + b.sfa), 0.37, -0.5); pi(O, -1, 0.11, 0.13 - 0.03 * Math.sin(T * 7 + b.sfa), 0.37, -0.5); ma(O, 1, 0.24, 0.10, 0.14); ma(O, -1, 0.24, 0.10, 0.14); O.sz = 0.05 * Math.sin(T * 1.7 + b.sfa); },
  panca(O, b, T) { const q = Math.sin(T * 3.3 + b.sfa), z = 0.07 * Math.sin(T * 5.2 + b.sfa); O.by = 0.13; O.br = -0.04 + 0.03 * q; O.s1 = 0.04; O.s2 = 0.04; pi(O, 1, 0.10, -0.21, 0.19 + z, 0.1); pi(O, -1, 0.10, -0.21, 0.19 - z, 0.1); ma(O, 1, 0.26, 0.12, 0.06); ma(O, -1, 0.26, 0.12, 0.06); O.sz = 0.05 * Math.sin(T * 1.7 + b.sfa); }, // on a bench, a rack, the boot of a kart: the legs dangle
  spia(O, b, T) { O.by = 0.36; O.br = 0.32; O.s2 = 0.12; O.tx = -0.42; O.fz = 0.05; O.ez = -0.12; O.ap = 0.6; O.tz = 0.10 * Math.sin(T * 2.2 + b.sfa); ma(O, 1, 0.22, 0.78, 0.36); ma(O, -1, 0.22, 0.78, 0.36); },
  vola(O, b, T) { O.by = 0.54; O.br = 0.10; O.tx = -0.18; pi(O, 1, 0.12, 0.26, 0.12, 0.3); pi(O, -1, 0.12, 0.22, -0.14, 0.8); ma(O, 1, 0.46, 1.02, 0.06); ma(O, -1, 0.46, 1.02, 0.06); },
  regge(O, b, T) { const q = Math.sin(T * 5 + b.sfa); O.by = 0.49 + 0.008 * q; O.br = 0.10; O.tx = -0.08; O.ap = 0.4; ma(O, 1, 0.20, 0.80, 0.36); ma(O, -1, 0.20, 0.80, 0.36); O.tz = 0.05 * Math.sin(T * 2.3 + b.sfa); },
};
const BRACCIA = {
  su(O, b, T) { const q = Math.sin(T * 6.3 + b.sfa), h = O.by - 0.53; ma(O, 1, 0.47, 1.12 + h + 0.03 * q, 0.05 + 0.04 * q); ma(O, -1, 0.47, 1.12 + h - 0.03 * q, 0.05 - 0.04 * q); O.go = 1; O.gb = 0; O.gz = -0.4; },
  ciao(O, b, T) { const s = b.mano; ma(O, s, 0.47 + 0.09 * Math.sin(T * 10 + b.sfa), 1.10 + O.by - 0.53, 0.12); O.go = 1; O.gb = -0.2; O.gz = -0.3; O.sz -= 0.10 * s; O.tz -= 0.08 * s; },
  bocca(O, b, T) { const h = O.by - 0.53; ma(O, b.mano, 0.05, 1.05 + h, 0.37); ma(O, -b.mano, 0.13, 0.70 + h, 0.21); O.s2 += 0.16; O.tx += 0.10; O.gb = -1; O.gz = 0.1; },
  // a crumb: from the loaf, up, and out to the side
  briciola(O, b) { const q = clamp(b.getta, 0, 1), k = sstep(0, 0.35, q), z = sstep(0.35, 0.8, q); ma(O, 1, 0.15, 0.76, 0.25); ma(O, -1, lerp(lerp(-0.06, 0.26, k), 0.47, z), lerp(lerp(0.80, 1.02, k), 0.74, z), lerp(lerp(0.27, 0.22, k), -0.10, z)); O.go = 0.8; O.gb = -0.8; O.gz = -0.2; O.sy -= 0.25 * z * (1 - sstep(0.85, 1, q)); },
  bordo(O) { ma(O, 1, 0.20, 0.84, 0.30); ma(O, -1, 0.20, 0.84, 0.30); },
};

export function bimbo(nome, par) {
  const D = DATI[nome], g = new THREE.Group(), B = {}, R = {}, ossa = D.ossa.map(([n, p, q]) => { const b = new THREE.Bone(); b.name = n; B[n] = b; R[n] = V(...q); if (p >= 0) { const d = D.ossa[p]; b.position.set(q[0] - d[2][0], q[1] - d[2][1], q[2] - d[2][2]); B[d[0]].add(b); } else b.position.set(...q); return b; });
  B.bacino.updateMatrixWorld(true); const m = new THREE.SkinnedMesh(D.g, pelleM); m.bind(new THREE.Skeleton(ossa), new THREE.Matrix4()); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.userData.keep = g.userData.keep = true; g.add(m, B.bacino); g.visible = false; g.rotation.order = 'YXZ'; par.add(g);
  const F = (a, b) => R[a].clone().sub(R[b]), d1 = F('schiena', 'bacino'), d2 = F('petto', 'schiena'), LATI = ['L', 'R'].map((l, i) => { const br = F('gomito_' + l, 'spalla_' + l), av = F('polso_' + l, 'gomito_' + l), co = F('ginocchio_' + l, 'anca_' + l), st = F('caviglia_' + l, 'ginocchio_' + l); return { i, s: i ? -1 : 1, sp: F('spalla_' + l, 'petto'), an: F('anca_' + l, 'bacino'), br: [br.clone().normalize(), av.clone().normalize(), br.length(), av.length()], ga: [co.clone().normalize(), st.clone().normalize(), co.length(), st.length()], b: ['spalla_', 'gomito_', 'polso_', 'anca_', 'ginocchio_', 'caviglia_', 'palp_', 'coda_'].map(n => B[n + l]) }; });
  const q1 = Q(), q2 = Q(), qb = Q(), qs = Q(), qp = Q(), qa = Q(), qi = Q(), e = new THREE.Euler(0, 0, 0, 'YXZ'), pb = V(), ps = V(), pp = V(), a = V(), w = V(), u = V(), v = V(), t1 = V(), h = V();
  // two bones from a to w, the joint bends towards h
  const arto = (qPar, L, A, Z) => { u.copy(w).sub(a); let d = u.length() || 1e-4; u.divideScalar(d); d = clamp(d, Math.abs(L[2] - L[3]) + 0.01, (L[2] + L[3]) * 0.996); v.copy(h).addScaledVector(u, -h.dot(u)); if (v.lengthSq() < 1e-6) v.set(0, 0, 1); v.normalize(); const c = clamp((L[2] * L[2] + d * d - L[3] * L[3]) / (2 * L[2] * d), -1, 1);
    t1.copy(u).multiplyScalar(c).addScaledVector(v, Math.sqrt(1 - c * c)); const g2 = u.multiplyScalar(d).addScaledVector(t1, -L[2]).normalize(); qi.copy(qPar).invert(); A.quaternion.setFromUnitVectors(L[0], t1.applyQuaternion(qi)); qa.copy(qPar).multiply(A.quaternion); qi.copy(qa).invert(); Z.quaternion.setFromUnitVectors(L[1], g2.applyQuaternion(qi)); qa.multiply(Z.quaternion); };
  const metti = p => { B.bacino.position.set(0, (p.by + p.py) * U, p.bz * U); B.bacino.quaternion.copy(qb.setFromEuler(e.set(p.br, p.bg, p.bi))); B.schiena.quaternion.copy(q1.setFromEuler(e.set(p.s1, p.sy * 0.45, p.sz * 0.5))); B.petto.quaternion.copy(q2.setFromEuler(e.set(p.s2, p.sy * 0.55, p.sz * 0.5))); B.collo.quaternion.setFromEuler(e.set(p.n, p.ty * 0.35, p.tz * 0.4)); B.testa.quaternion.setFromEuler(e.set(p.tx, p.ty * 0.65, p.tz * 0.6));
    pb.copy(B.bacino.position); ps.copy(d1).applyQuaternion(qb).add(pb); qs.copy(qb).multiply(q1); pp.copy(d2).applyQuaternion(qs).add(ps); qp.copy(qs).multiply(q2);
    for (const l of LATI) { const s = l.s, [A, Z, , N, G, C, P, T] = l.b; a.copy(l.sp).applyQuaternion(qp).add(pp); if (l.i) w.set(p.rx, p.ry + p.py, p.rz); else w.set(p.lx, p.ly + p.py, p.lz); w.multiplyScalar(U); h.set(s * p.go, p.gb, p.gz); arto(qp, l.br, A, Z);
      if (!l.i && B.cesto) B.cesto.quaternion.copy(qa).invert().multiply(q1.setFromEuler(e.set(S.cx, 0, S.cz))); /* the basket hangs down, whatever the arm does */
      a.copy(l.an).applyQuaternion(qb).add(pb); if (l.i) w.set(p.ex, p.ey + p.py, p.ez); else w.set(p.fx, p.fy + p.py, p.fz); w.multiplyScalar(U); h.set(s * p.ap, 0.12, 1); arto(qb, l.ga, N, G); C.quaternion.copy(qa).invert().multiply(q2.setFromEuler(e.set(l.i ? p.ep : p.fp, s * 0.16, 0)));
      const k = p.pal; P.scale.set(k < 0.02 ? 0.001 : 1, k < 0.02 ? 0.001 : k, k < 0.02 ? 0.001 : 1); T.quaternion.setFromEuler(e.set(S.tx, 0, S.tz * 1.0 + s * S.ta)); } };
  const O = sano({}), O2 = sano({}), S = { nome, g, m, B, x: 0, y: 0, z: 0, dir: 0, pit: 0, rol: 0, k: 1, fa: 'fermo', era: 'fermo', tf: 9, braccia: null, bera: null, tb: 9, mano: -1, passo: 0, ritmo: 2.53, alto: 0.34, getta: 0, ride: 0, mira: null, sfa: nome === 'gretel' ? 2.1 : 0.4, hy: 0, hp: 0, bt: 2, bl: 0, tx: 0, tz: 0, ta: 0, vx: 0, vz: 0, va: 0, cx: 0, cz: 0, wx: 0, wz: 0, oy: 0, ov: 0, ox: 0, od: 0 };
  S.va_ = (fa, br = null) => { if (fa !== S.fa) { S.era = S.fa; S.fa = fa; S.tf = 0; } if (br !== S.braccia) { S.bera = S.braccia; S.braccia = br; S.tb = 0; } return S; };
  const mira = V();
  S.tick = (dt, T) => { if (!g.visible) return; S.tf += dt; S.tb += dt; S.passo += dt * S.ritmo;
    sano(O); FARE[S.fa](O, S, T); const k = sstep(0, 0.28, S.tf); if (k < 1) { sano(O2); FARE[S.era](O2, S, T); for (const c of CHIAVI) O[c] = lerp(O2[c], O[c], k); }
    const kb = sstep(0, 0.26, S.tb); if (S.braccia || kb < 1) { for (const c of CHIAVI) O2[c] = O[c]; if (S.bera && kb < 1) BRACCIA[S.bera](O2, S, T); const A = {}; for (const c of CHIAVI) A[c] = O[c]; if (S.braccia) BRACCIA[S.braccia](A, S, T); for (const c of CHIAVI) O[c] = lerp(O2[c], A[c], kb); }
    if (S.nome === 'gretel' && S.fa !== 'siede' && S.fa !== 'panca' && S.braccia !== 'su') { const c = S.braccia === 'bocca' ? 0.5 : 0.75; O.lx = lerp(O.lx, 0.27, c); O.ly = lerp(O.ly, 0.80, c); O.lz = lerp(O.lz, 0.18, c); } /* she carries the basket */
    if (S.ride > 0.01) { const q = Math.sin(T * 31 + S.sfa); O.py += 0.014 * S.ride * q; O.s2 += 0.05 * S.ride * q; O.tx += 0.05 * S.ride * Math.sin(T * 15); O.pal = Math.max(O.pal, 0.86 * sstep(0.3, 0.7, S.ride)); }
    // blinks, and the head that follows what interests them
    S.bt -= dt; if (S.bt < 0) { S.bt = 1.4 + 2.6 * Math.random(); S.bl = 1; } S.bl = Math.max(0, S.bl - dt * 7); O.pal = Math.max(O.pal, Math.sin(PI * S.bl)); let y = 0, p = 0; if (S.mira) { mira.copy(S.mira).sub(g.position); const yy = Math.atan2(mira.x, mira.z) - S.dir - O.bg; y = clamp(Math.atan2(Math.sin(yy), Math.cos(yy)), -1.25, 1.25); p = clamp(-Math.atan2(mira.y - 1.0 * S.k, Math.hypot(mira.x, mira.z)), -0.7, 0.45) - O.br * 0.6; }
    const kk = 1 - Math.exp(-dt * 8); S.hy = lerp(S.hy, y, kk); S.hp = lerp(S.hp, p, kk); O.ty += S.hy; if (S.mira) O.tx = lerp(O.tx, S.hp, 0.8);
    // braids and basket: small weights on a string, they stay behind when the body goes up, comes down or turns
    if (dt > 0) { const Y = S.y / S.k + O.py * U, vy = clamp((Y - S.oy) / dt, -6, 6), ay = clamp((vy - S.ov) / dt, -60, 60), dd = Math.atan2(Math.sin(S.dir + O.ty - S.od), Math.cos(S.dir + O.ty - S.od)) / dt; S.oy = Y; S.ov = vy; S.od = S.dir + O.ty; const h_ = Math.min(dt, 0.034); S.va += (-S.ta * 130 - S.va * 9 - ay * 0.55) * h_; S.ta = clamp(S.ta + S.va * h_, -0.25, 1.1); S.vx += ((0.10 - O.br * 0.5 - S.tx) * 90 - S.vx * 8 + ay * 0.30) * h_; S.tx = clamp(S.tx + S.vx * h_, -0.7, 0.9); S.vz += (-S.tz * 80 - S.vz * 7 - clamp(dd, -8, 8) * 3.0) * h_; S.tz = clamp(S.tz + S.vz * h_, -0.6, 0.6); S.wx += (-S.cx * 60 - S.wx * 5 - ay * 0.18) * h_; S.cx = clamp(S.cx + S.wx * h_, -0.6, 0.6); S.wz += (-S.cz * 70 - S.wz * 6 - clamp(dd, -8, 8) * 1.6) * h_; S.cz = clamp(S.cz + S.wz * h_, -0.5, 0.5); }
    metti(O); g.position.set(S.x, S.y, S.z); g.rotation.set(S.pit, S.dir, S.rol); g.scale.setScalar(S.k); };
  S.metti = p => metti({ ...BASE, ...p }); return S; }
