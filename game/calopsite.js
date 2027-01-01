// Realistic cockatiels, modelled in Blender feather by feather: soft contour feathers over a sculpted body, folded wings with the white
// patch, a long tail, a raised crest, a hooked beak with its cere, scaly feet and wet dark eyes. Every colour variety is kept.
import * as THREE from 'three';
import { rng, clamp, sstep, isMobile, renderer } from './core.js';
import { calopsite_penne as PENNE } from './modelli/fogli.js'; import MOD from './modelli/calopsite_vere.js';
import { seguiFoto } from './rete.js';

// ---------- small vector kit (plain arrays: thousands of feathers are laid when the game starts) ----------
const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k], sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
const mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k], len = a => Math.hypot(a[0], a[1], a[2]), nor = a => mul(a, 1 / (len(a) || 1)), cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
const col = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
const flow = (n, d) => nor(add(d, n, -dot(d, n))); // d laid on the surface

// ---------- the feather pictures: real feathers built barb by barb in Blender (blend/script/penne.py) ----------
const carica = (src, f) => { const im = new Image(); im.onload = () => f(im); seguiFoto(im); im.src = src; };
const atlas = (() => { // contour feather, flight feather, down, plain plumage; upper half = light, lower half = shape
  const W = 1024, H = 512, out = new Uint8Array(W * H * 4).fill(255), t = new THREE.DataTexture(out, W, H); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); t.needsUpdate = true;
  carica(PENNE.atlante, im => { const c = document.createElement('canvas'); c.width = W; c.height = H * 2; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(im, 0, 0); const d = g.getImageData(0, 0, W, H * 2).data; for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const o = (y * W + x) * 4, k = ((H - 1 - y) * W + x) * 4; out[o] = out[o + 1] = out[o + 2] = d[k]; out[o + 3] = d[k + W * H * 4]; } t.needsUpdate = true; });
  return t; })();
const manto = n => { const mk = (src, srgb) => { const t = new THREE.Texture(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = Math.min(8, renderer.capabilities.getMaxAnisotropy()); if (srgb) t.colorSpace = THREE.SRGBColorSpace; carica(src, im => { t.image = im; t.needsUpdate = true; }); return t; }; return { map: mk(PENNE[n], true), normalMap: mk(PENNE[n + '_n']) }; }, pettoT = manto('petto'), vellutoT = manto('capo'); // breast and head: overlapping feathers with their relief
export const luceNido = { value: 0 }; // a gentle light on the birds and the nest for the finish, when the sun is low (0 = none)
export const conLuce = sh => { sh.uniforms.uLu = luceNido; sh.fragmentShader = 'uniform float uLu;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', 'outgoingLight += diffuseColor.rgb * vec3(1.0, 0.93, 0.84) * uLu * (0.45 + 0.55 * max(0.0, dot(normal, normalize(vViewPosition))));\n#include <opaque_fragment>'); };
const morbido = m => { m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `{ float rk = 1.0 - clamp(dot(normal, normalize(vViewPosition)), 0.0, 1.0); outgoingLight += diffuseColor.rgb * (0.06 + 0.42 * rk * rk * rk); }\n#include <opaque_fragment>`); conLuce(sh); }; m.customProgramCacheKey = () => 'morbido'; return m; }; // a soft halo of light in the down at the edge of the body

// ---------- materials ----------
export const pettoM = morbido(new THREE.MeshStandardMaterial({ ...pettoT, vertexColors: true, roughness: 0.88, normalScale: new THREE.Vector2(0.34, 0.34) })), vellutoM = morbido(new THREE.MeshStandardMaterial({ ...vellutoT, vertexColors: true, roughness: 0.9, normalScale: new THREE.Vector2(0.36, 0.36) }));
export const piumaM = new THREE.MeshStandardMaterial({ map: atlas, vertexColors: true, roughness: 0.8, alphaTest: 0.42, side: THREE.DoubleSide });
piumaM.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader
  .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize(vNormal);') // plumage is lit as one soft volume, also where a feather shows its back
  .replace('#include <opaque_fragment>', `{ float rk = 1.0 - clamp(abs(dot(normal, normalize(vViewPosition))), 0.0, 1.0); outgoingLight += diffuseColor.rgb * (0.05 + 0.26 * rk * rk * rk); }\n#include <opaque_fragment>`); conLuce(sh); };
piumaM.customProgramCacheKey = () => 'piuma';
export const pelleM = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.35 }); // beak, cere, feet, claws
pelleM.onBeforeCompile = conLuce; pelleM.customProgramCacheKey = () => 'pelle';
const occhioM = new THREE.MeshPhysicalMaterial({ vertexColors: true, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.02 });
const luceM = new THREE.MeshBasicMaterial({ color: 0xffffff });

// ---------- geometry builder ----------
class Geo {
  constructor(off = [0, 0, 0]) { this.o = off; this.p = []; this.n = []; this.c = []; this.u = []; this.i = []; }
  v(p, n, c, u = 0, w = 0) { this.p.push(p[0] - this.o[0], p[1] - this.o[1], p[2] - this.o[2]); this.n.push(...n); this.c.push(...c); this.u.push(u, w); return this.p.length / 3 - 1; }
  // a feather along path(t) = [point, normal]; col(t, e) = colour along (t) and across (e = -1, 0, 1)
  feather(path, W, colr, { seg = 2, three = true, cup = 0.16, tile = 0, soft = 0.3, wf = null } = {}) {
    const E = three ? [-1, 0, 1] : [-1, 1], m = E.length, first = this.p.length / 3, pts = []; for (let i = 0; i <= seg; i++) pts.push(path(i / seg));
    for (let i = 0; i <= seg; i++) { const [q, n] = pts[i], d = nor(sub(pts[Math.min(seg, i + 1)][0], pts[Math.max(0, i - 1)][0])), s = nor(cross(d, n)); const w = wf ? W * wf(i / seg) : W; for (const e of E) { const a = Math.abs(e); this.v(add(add(q, s, e * w / 2), n, -a * cup * w / 2), nor(add(n, s, e * soft)), colr(i / seg, e), (tile + 0.5 + e * 0.485) / 4, i / seg); } }
    for (let i = 0; i < seg; i++) for (let j = 0; j < m - 1; j++) { const a = first + i * m + j; this.i.push(a, a + 1, a + m, a + 1, a + m + 1, a + m); }
  }
  grid(first, nu, nv) { for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = first + j * (nu + 1) + i, b = a + nu + 1; this.i.push(a, b, a + 1, a + 1, b, b + 1); } }
  ball(c, r, colr, nu = 12, nv = 8) { const first = this.p.length / 3; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const a = i / nu * 6.28318, b = j / nv * Math.PI, d = [Math.sin(b) * Math.sin(a), Math.cos(b), Math.sin(b) * Math.cos(a)]; this.v([c[0] + d[0] * r[0], c[1] + d[1] * r[1], c[2] + d[2] * r[2]], nor([d[0] / r[0], d[1] / r[1], d[2] / r[2]]), typeof colr === 'function' ? colr(d) : colr); } this.grid(first, nu, nv); }
  // a tube through points P with half widths / half heights R[i] = [w, h]
  tube(P, R, colr, up = [0, 1, 0], rad = 8, sub1 = 3) { const cu = new THREE.CatmullRomCurve3(P.map(q => new THREE.Vector3(...q))), N = (P.length - 1) * sub1, first = this.p.length / 3; for (let i = 0; i <= N; i++) { const t = i / N, q = cu.getPoint(t).toArray(), d = cu.getTangent(t).toArray(), k = t * (P.length - 1), a = Math.min(P.length - 2, Math.floor(k)), f = k - a, w = R[a][0] + (R[a + 1][0] - R[a][0]) * f, h = R[a][1] + (R[a + 1][1] - R[a][1]) * f, s = nor(cross(d, up)), n = nor(cross(s, d)); for (let j = 0; j <= rad; j++) { const b = j / rad * 6.28318, x = Math.cos(b), y = Math.sin(b); this.v(add(add(q, s, x * w), n, y * h), nor(add(mul(s, x / w), n, y / h)), typeof colr === 'function' ? colr(t, y) : colr); } } for (let i = 0; i < N; i++) for (let j = 0; j < rad; j++) { const a = first + i * (rad + 1) + j, b = a + rad + 1; this.i.push(a, b, a + 1, a + 1, b, b + 1); } }
  mirror() { const g = new Geo(); for (let i = 0; i < this.p.length; i += 3) { g.p.push(-this.p[i], this.p[i + 1], this.p[i + 2]); g.n.push(-this.n[i], this.n[i + 1], this.n[i + 2]); } g.c = this.c; g.u = this.u; g.i = this.i; return g; }
  build() { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.u, 2)); g.setIndex(this.i); g.computeBoundingSphere(); return g; }
}
// ---------- the colour varieties ----------
// body, belly, back · face, nape · cheek · wing, flight feathers, white patch · tail, bars · crest root, tip · beak, feet
const VAR = {
  '': { body: '#8b8d92', belly: '#a5a4a4', back: '#74767c', face: '#efdc80', nape: '#8f9195', cheek: '#ee6a24', wing: '#74767d', fly: '#55575f', patch: '#f3f1ea', tail: '#5f6168', bar: '#c9bb7c', c0: '#ecd766', c1: '#a39e80', beak: '#8f8781', feet: '#a88f88' },
  fenice: { body: '#dd6a24', belly: '#f2a23a', back: '#c24a1c', face: '#ffd04a', nape: '#ee8a24', cheek: '#e0200a', wing: '#d8481a', fly: '#8c170c', patch: '#ffc23c', tail: '#b0260c', bar: '#ffb02c', c0: '#ffe27a', c1: '#ff9a26', beak: '#4a1a12', feet: '#7a3018' }, // (the one of fire of the Gran Tour, giro.js)
  lutino: { body: '#f4ecd2', belly: '#f9f4e4', back: '#efe2b4', face: '#f1da74', nape: '#f3e5ae', cheek: '#f0702a', wing: '#f1e4b8', fly: '#ecdca6', patch: '#fbf7e8', tail: '#f0dd94', bar: '#e9cd62', c0: '#efd55c', c1: '#f1dd84', beak: '#d8b3a0', feet: '#d9a79b' },
  perla: { body: '#9a978f', belly: '#b9b2a0', back: '#85827c', face: '#efd661', nape: '#a59f8c', cheek: '#ee6d28', wing: '#7f7c78', fly: '#605e60', patch: '#f3eedd', tail: '#77736a', bar: '#e0cd86', c0: '#efd350', c1: '#b8ab78', beak: '#958b84', feet: '#ab918a', pearl: '#efdfa0' },
  bianco: { body: '#7f8288', belly: '#9c9ea2', back: '#676a71', face: '#eeeeec', nape: '#8d9095', cheek: '#e2e2e0', wing: '#686b72', fly: '#494c54', patch: '#f6f6f4', tail: '#53565d', bar: '#b9babb', c0: '#e4e4e0', c1: '#90939a', beak: '#77736f', feet: '#8f8481' },
  cannella: { body: '#ab9279', belly: '#c1ad96', back: '#947a62', face: '#f0d768', nape: '#b19a80', cheek: '#ee7230', wing: '#987e67', fly: '#7c6452', patch: '#f5eee0', tail: '#8c735d', bar: '#e2cd8c', c0: '#efd45a', c1: '#c0aa7c', beak: '#c3a391', feet: '#c79f92' },
  arlecchino: { body: '#8c8e93', belly: '#f1ead2', back: '#77797f', face: '#f3da5e', nape: '#e9dfb8', cheek: '#ef6d28', wing: '#7a7c83', fly: '#64666d', patch: '#f8f4e6', tail: '#e9dcae', bar: '#e5cf7c', c0: '#f0d548', c1: '#e2cf86', beak: '#c7a898', feet: '#c99f94', pied: '#f3ecd0' },
  pastello: { body: '#9799a0', belly: '#b3b3b6', back: '#80838b', face: '#f3e6b4', nape: '#a0a2a7', cheek: '#f0a874', wing: '#80838b', fly: '#646770', patch: '#f5f3ec', tail: '#70737b', bar: '#d6cfa8', c0: '#f0e2a6', c1: '#b8b498', beak: '#9a908a', feet: '#ae958e' },
  ancestrale: { body: '#8e6d4a', belly: '#b99a6e', back: '#6b4d33', face: '#d9a758', nape: '#80603f', cheek: '#c8371c', wing: '#6f5036', fly: '#4a3323', patch: '#d8bf94', tail: '#523925', bar: '#a47c4c', c0: '#d9481c', c1: '#8c2a14', beak: '#5b4c42', feet: '#80685a' },
};
const FISSE = { bianco: '#f7f3ea', scuro: '#1d1614', cera: '#c4aea4', unghia: '#2c2524', pY: '#f1d56c', pL: '#f8e9b0', pG: '#b9ae92', pO: '#f0a35e', pB: '#d9a08c', pF: '#dba394', pK: '#5b4540', pC: '#e3b3a2' }; // claws, cere, the down of the chick
const pal = v => { const q = { ...FISSE, ...(VAR[v] || VAR['']) }, o = {}; for (const k in q) o[k] = col(q[k]); return o; };
const NO = [0, 0, 0];

// ---------- eyes, shared by all: a wet dark ball, a brown iris just visible, a thin ring of bare skin ----------
const eyeCache = {};
export function eye(r, ring, iris = '#3a2015') {
  const key = [r, ring, iris].join(); const G = eyeCache[key] ||= (() => { const b = new Geo(), k = col(iris), dk = col('#070505'), rg = col(ring); b.ball(NO, [r, r, r], d => mix(dk, k, sstep(0.60, 0.74, Math.hypot(d[0], d[1])) * sstep(0.98, 0.80, Math.hypot(d[0], d[1])) * (d[2] > 0 ? 1 : 0)), 20, 14);
    const s = new Geo(); const n = 22, m = 6, f = 0; for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const a = i / n * 6.28318, t = j / m * 6.28318, R = r * (1.0 + 0.13 * Math.cos(t)); s.v([Math.cos(a) * R, Math.sin(a) * R * 0.97, r * 0.30 + r * 0.17 * Math.sin(t)], nor([Math.cos(a) * Math.cos(t), Math.sin(a) * Math.cos(t), Math.sin(t)]), rg); } s.grid(f, n, m); return { ball: b.build(), ring: s.build(), dot: new THREE.SphereGeometry(r * 0.17, 8, 6) }; })();
  const g = new THREE.Group(), a = new THREE.Mesh(G.ball, occhioM), c = new THREE.Mesh(G.ring, pelleM), d = new THREE.Mesh(G.dot, luceM), d2 = new THREE.Mesh(G.dot, luceM); d.position.set(-r * 0.30, r * 0.42, r * 0.82); d2.position.set(r * 0.34, -r * 0.30, r * 0.86); d2.scale.setScalar(0.45); g.add(a, c, d, d2); return g;
}

// ---------- the birds modelled in Blender (blend/script/calopsite_vere.py). Every vertex tells which tints of the variety it takes ----------
const { HEAD, WING, FW, PH, PW } = MOD.off, basi = {}, vesti = {};
const dati = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); };
const base = (lod, n) => basi[lod + n] ||= (() => { const q = MOD.m[lod].g[n], p = dati(q.p, Uint16Array), u = dati(q.u, Uint16Array), P = new Float32Array(q.n * 3), U = new Float32Array(q.n * 2); for (let i = 0; i < p.length; i++) { const a = i % 3; P[i] = q.lo[a] + (q.hi[a] - q.lo[a]) * p[i] / 65535; } for (let i = 0; i < u.length; i++) { const a = i % 2; U[i] = q.ul[a] + (q.uh[a] - q.ul[a]) * u[i] / 65535; }
  const at = { position: new THREE.BufferAttribute(P, 3), normal: new THREE.BufferAttribute(dati(q.N, Int8Array), 3, true), uv: new THREE.BufferAttribute(U, 2) }, i = new THREE.BufferAttribute(dati(q.i, q.n > 65535 ? Uint32Array : Uint16Array), 1); return { at, i, n: q.n, k: dati(q.k, Uint8Array), w: dati(q.w, Uint8Array), f: q.f ? dati(q.f, Uint8Array) : null }; })();
function vesti1(lod, v) { // the same shape for every variety, dressed in its colours
  const key = v + '|' + lod; if (vesti[key]) return vesti[key]; const P = pal(v), T = MOD.tinte.map(n => P[n]), o = {}; for (const n in MOD.m[lod].g) { const q = base(lod, n), C = new Float32Array(q.n * 3); for (let i = 0; i < q.n; i++) { let c = [0, 0, 0]; for (let j = 0; j < 4; j++) { const w = q.w[i * 4 + j] / 160; if (w) c = add(c, T[q.k[i * 4 + j]], w); } if (q.f) { if (P.pied && q.f[i * 2]) c = mix(c, P.pied, 0.92); if (P.pearl && q.f[i * 2 + 1]) c = mix(c, P.pearl, q.f[i * 2 + 1] / 255); } C.set(c, i * 3); }
    const g = new THREE.BufferGeometry(); for (const a in q.at) g.setAttribute(a, q.at[a]); g.setAttribute('color', new THREE.BufferAttribute(C, 3)); g.setIndex(q.i); g.computeBoundingSphere(); o[n] = g; }
  const { eyes, crestAt } = MOD.m[lod]; return vesti[key] = { ...o, eyes, crestAt, ring: v === 'lutino' || v === 'arlecchino' || v === 'cannella' ? '#d9b8ac' : v === 'ancestrale' ? '#5d4636' : '#a39a96', iris: v === 'lutino' ? '#6a1f18' : v === 'ancestrale' ? '#8a3c10' : '#3a2015' };
}
const mesh = (g, m, par, cast = true) => { const o = new THREE.Mesh(g, m); o.castShadow = cast; o.receiveShadow = true; o.userData.keep = true; par.add(o); return o; };
const eyesOn = (list, head, piv, ring, iris) => list.map(e => { const g = eye(e.r, ring, iris); g.position.set(e.p[0] - piv[0], e.p[1] - piv[1], e.p[2] - piv[2]); g.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), new THREE.Vector3(...e.d)); head.add(g); return g; });
// o.v = colour variety · o.lod = 'alta' for the mother in the nest, 'media' for the rivals
export function calopsita({ v = '', lod = 'media' } = {}) {
  const q = vesti1(lod === 'alta' ? 'alta' : 'media', v), g = new THREE.Group(), head = new THREE.Group(), crest = new THREE.Group(), R = new THREE.Group(), Lw = new THREE.Group();
  mesh(q.petto, pettoM, g); mesh(q.body, piumaM, g, false); mesh(q.skin, pelleM, g, false); head.position.set(...HEAD); g.add(head); mesh(q.head, vellutoM, head); if (q.fuzz) mesh(q.fuzz, piumaM, head, false); mesh(q.beak, pelleM, head, false); crest.position.set(q.crestAt[0] - HEAD[0], q.crestAt[1] - HEAD[1], q.crestAt[2] - HEAD[2]); head.add(crest); mesh(q.crest, piumaM, crest);
  Lw.position.set(...WING); R.position.set(-WING[0], WING[1], WING[2]); g.add(Lw, R); mesh(q.wingL, piumaM, Lw); mesh(q.wingR, piumaM, R); const eyes = eyesOn(q.eyes, head, HEAD, q.ring, q.iris);
  g.userData = { wings: [{ piv: R, sx: -1 }, { piv: Lw, sx: 1 }], head, crest, eyes }; return g;
}

// ---------- the flying cockatiel: open wings with fingered primaries ----------
export function calopsitaVolo(v = '') {
  const q = vesti1('volo', v), g = new THREE.Group(), R = new THREE.Group(), Lw = new THREE.Group(); mesh(q.petto, pettoM, g); mesh(q.body, piumaM, g, false); mesh(q.skin, pelleM, g, false); Lw.position.set(...FW); R.position.set(-FW[0], FW[1], FW[2]); g.add(Lw, R); mesh(q.wingL, piumaM, Lw); mesh(q.wingR, piumaM, R);
  g.userData = { wings: [{ piv: R, sx: -1 }, { piv: Lw, sx: 1 }] }; return g;
}

// ---------- the chick: a ball of yellow down with the first pin feathers of crest and wings ----------
export function pulcino() {
  const q = vesti1('pullo', ''), g = new THREE.Group(), head = new THREE.Group(), R = new THREE.Group(), Lw = new THREE.Group(); mesh(q.petto, pettoM, g); mesh(q.body, piumaM, g, false); mesh(q.skin, pelleM, g, false); head.position.set(...PH); g.add(head); mesh(q.viso, vellutoM, head); mesh(q.head, piumaM, head, false); mesh(q.beak, pelleM, head, false); Lw.position.set(...PW); R.position.set(-PW[0], PW[1], PW[2]); g.add(R, Lw); mesh(q.wingL, piumaM, Lw); mesh(q.wingR, piumaM, R); eyesOn(q.eyes, head, PH, '#d8b0a2', '#3a2015');
  [R, Lw].forEach((w, i) => { w.userData.wing = i ? 1 : -1; w.rotation.z = w.userData.wing * 0.12; }); g.userData = { head, wings: [R, Lw] }; return g;
}

// ---------- the nest: woven twigs, straw, moulted feathers and a few wild flowers; the bowl is about 3.9 wide at the rim ----------
const legnoM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }); legnoM.onBeforeCompile = conLuce; legnoM.customProgramCacheKey = () => 'legno'; const nidi = {};
export function nido(fiori = true) {
  const g = new THREE.Group(), nidoG = nidi[fiori] ||= (() => { const r = rng(23), G = new Geo(), F = new Geo(), low = isMobile, bark = ['#7a5f45', '#5f4833', '#8c7355', '#6d5a48', '#9a8265', '#4d3a2a', '#83765f'].map(col), hay = ['#c9ab6a', '#b89655', '#d8c084', '#a88848', '#cdb277'].map(col);
    const prof = [[0, 1.80], [1.6, 1.82], [2.5, 1.92], [3.1, 2.22], [3.42, 2.46], [3.62, 2.40], [3.66, 1.9], [3.45, 1.2], [2.95, 0.55], [2.3, 0.2]], N = 40, first = 0; prof.forEach(([R, y], j) => { for (let i = 0; i <= N; i++) { const a = i / N * 6.28318, k = 1 + 0.02 * Math.sin(a * 9 + j); G.v([Math.sin(a) * R * k, y, Math.cos(a) * R * k], nor([Math.sin(a) * (j > 4 ? 1 : -0.4), j > 6 ? -0.3 : 0.8, Math.cos(a) * (j > 4 ? 1 : -0.4)]), mul(mix(hay[1], bark[1], j > 4 ? 0.85 : 0.35), 0.42 + 0.12 * r())); } }); for (let j = 0; j < prof.length - 1; j++) for (let i = 0; i < N; i++) { const a = first + j * (N + 1) + i, b = a + N + 1; G.i.push(a, b, a + 1, a + 1, b, b + 1); }
    // twig(angle, radius, height, length, thickness): bent along the ring, slightly tilted, knotty
    const twig = (a, R, y, L, w, c, tilt, dr) => { const n = low ? 4 : 5, P = []; for (let i = 0; i <= n; i++) { const t = i / n - 0.5, b = a + t * L / R, k = R + dr * t * 2 + (r() - 0.5) * 0.10; P.push([Math.sin(b) * k, y + tilt * t + (r() - 0.5) * 0.07, Math.cos(b) * k]); } const j = 0.8 + 0.4 * r(); G.tube(P, P.map((_, i) => { const q = w * (1 - 0.55 * i / n) * (0.9 + 0.25 * r()); return [q, q]; }), (t, s) => mul(c, j * (0.72 + 0.22 * s + 0.12 * Math.sin(t * 37))), [0, 1, 0], low ? 4 : 5, 2); };
    const out = y => { const t = clamp((y - 0.2) / 2.2, 0, 1); return 2.35 + 1.40 * Math.pow(Math.sin(t * 1.45), 0.75); };
    for (let i = 0; i < (low ? 190 : 330); i++) { const y = 0.25 + 2.25 * Math.pow(r(), 0.8), a = r() * 6.283; twig(a, out(y) + r() * 0.12, y, 1.4 + r() * 2.4, 0.028 + 0.040 * r() * r() + 0.01, bark[r() * bark.length | 0], (r() - 0.5) * 0.7, (r() - 0.5) * 0.5); }
    for (let i = 0; i < (low ? 80 : 130); i++) twig(r() * 6.283, 3.15 + r() * 0.65, 2.36 + r() * 0.30, 1.5 + r() * 2, 0.026 + 0.03 * r(), bark[r() * bark.length | 0], (r() - 0.5) * 0.35, (r() - 0.5) * 0.7);
    for (let i = 0; i < (low ? 14 : 26); i++) { const a = r() * 6.283, y = 0.9 + r() * 1.6, R = out(y), b = a + (r() - 0.5) * 0.9, L = 0.5 + r() * 0.7; G.tube([[Math.sin(a) * (R - 0.2), y, Math.cos(a) * (R - 0.2)], [Math.sin(a) * R + Math.sin(b) * L * 0.5, y + 0.12, Math.cos(a) * R + Math.cos(b) * L * 0.5], [Math.sin(a) * R + Math.sin(b) * L, y + 0.1 + r() * 0.35, Math.cos(a) * R + Math.cos(b) * L]], [[0.035, 0.035], [0.024, 0.024], [0.008, 0.008]], mul(bark[r() * bark.length | 0], 0.95), [0, 1, 0], 5, 2); }
    // straw and grass lining the bowl
    for (let i = 0; i < (low ? 190 : 360); i++) { const a = r() * 6.283, R = 0.6 + 2.75 * Math.sqrt(r()), y = 1.84 + 0.62 * Math.pow(clamp((R - 1.9) / 1.5, 0, 1), 1.6), L = 0.7 + r() * 1.1, d = a + 1.57 + (r() - 0.5) * 1.6, o = [Math.sin(a) * R, y + 0.03 + r() * 0.06, Math.cos(a) * R], e = [Math.sin(d) * L / 2, 0, Math.cos(d) * L / 2]; const p0 = sub(o, e), p1 = add(o, e); for (const q of [p0, p1]) { const m = Math.hypot(q[0], q[2]); q[1] = 1.86 + 0.62 * Math.pow(clamp((m - 1.9) / 1.5, 0, 1), 1.6) + r() * 0.08; } G.tube([p0, add(o, [0, 0.03, 0]), p1], [[0.014, 0.012], [0.016, 0.013], [0.007, 0.006]], mul(hay[r() * hay.length | 0], 0.75 + 0.4 * r()), [0, 1, 0], 3, 1); }
    // soft feathers she has laid in the nest
    const FC = ['#f1eee4', '#a9aaae', '#efdf9c', '#8b8d92', '#f5f1e6'].map(col); for (let i = 0; i < (low ? 34 : 60); i++) { const a = r() * 6.283, R = 0.9 + 2.5 * Math.sqrt(r()), y = 1.93 + 0.62 * Math.pow(clamp((R - 1.9) / 1.5, 0, 1), 1.6), d = r() * 6.283, L = 0.34 + 0.32 * r(), c = FC[r() * FC.length | 0], dir = [Math.sin(d), 0, Math.cos(d)], cu = 0.25 + 0.5 * r(); F.feather(t => [add([Math.sin(a) * R, y, Math.cos(a) * R], [dir[0] * L * t, cu * L * t * t + 0.02, dir[2] * L * t]), nor([-dir[0] * cu * t, 1, -dir[2] * cu * t])], L * 0.42, t => mul(c, 0.86 + 0.16 * t), { seg: 3, cup: -0.3, tile: i % 4 === 0 ? 2 : 0 }); }
    // wild flowers and leaves tucked in the wall
    const PK = ['#e98fb4', '#f3c1d4', '#f0e2ea'].map(col), LF = ['#5f7d3a', '#72904a', '#4c682f'].map(col), YE = col('#d9a93a'); for (let i = 0; i < (fiori ? 9 : 0); i++) { const a = [0.35, 0.62, 2.0, 2.3, 3.6, 4.4, 4.7, 5.3, 5.9][i], y = 2.05 + 0.3 * Math.sin(i * 2.1), n = nor([Math.sin(a), 0.45, Math.cos(a)]), o = mul([Math.sin(a), 0, Math.cos(a)], out(y) + 0.16); o[1] = y; const u = flow(n, [0, 1, 0]), v = cross(n, u), c = PK[i % 3]; for (let k = 0; k < 3; k++) { const b = k * 2.1 + i, d = add(mul(u, Math.cos(b)), v, Math.sin(b)); F.feather(t => [add(add(o, d, 0.10 + 0.52 * t), n, -0.03 + 0.05 * t), n], 0.30, t => mul(LF[(i + k) % 3], 0.75 + 0.3 * t), { seg: 2, cup: 0.3, tile: 1 }); } for (let k = 0; k < 6; k++) { const b = k * 1.047, d = add(mul(u, Math.cos(b)), v, Math.sin(b)); F.feather(t => [add(add(o, d, 0.03 + 0.27 * t), n, 0.05 + 0.10 * t - 0.09 * t * t), n], 0.24, t => mul(c, 0.80 + 0.26 * t), { seg: 2, cup: -0.2 }); } G.ball(add(o, n, 0.07), [0.065, 0.065, 0.065], YE, 8, 6); }
    return { w: G.build(), f: F.build() }; })();
  mesh(nidoG.w, legnoM, g); mesh(nidoG.f, piumaM, g, false); return g;
}
// a real cockatiel egg: pointed at one end, almost white, matt, with faint pores. Two halves that open at the crack (radius 0.41 at the waist)
const uovoT = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 128; const g = c.getContext('2d'), r = rng(6); g.fillStyle = '#f6f0e4'; g.fillRect(0, 0, 256, 128); for (let i = 0; i < 60; i++) { const x = r() * 256, y = r() * 128, q = 8 + r() * 22, gr = g.createRadialGradient(x, y, 0, x, y, q); gr.addColorStop(0, i % 2 ? 'rgba(226,206,178,.20)' : 'rgba(255,255,255,.35)'); gr.addColorStop(1, 'rgba(240,230,215,0)'); g.fillStyle = gr; g.fillRect(x - q, y - q, q * 2, q * 2); } for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(150,125,95,${0.05 + 0.10 * r()})`; g.fillRect(r() * 256, r() * 128, 1, 1); } const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
export const uovoM = new THREE.MeshPhysicalMaterial({ map: uovoT, roughness: 0.52, clearcoat: 0.18, clearcoatRoughness: 0.5, side: THREE.DoubleSide }); uovoM.onBeforeCompile = conLuce; uovoM.customProgramCacheKey = () => 'uovo';
export const uovoG = (() => { const mk = (a, b) => { const g = new THREE.SphereGeometry(0.41, 26, 14, 0, Math.PI * 2, a, b), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) / 0.41, k = 1 - 0.13 * Math.max(0, y) - 0.02 * Math.min(0, y) * -1; p.setXYZ(i, p.getX(i) * k, p.getY(i) * (y > 0 ? 1.42 : 1.14), p.getZ(i) * k); } g.computeVertexNormals(); return g; }; return { top: mk(0, Math.PI / 2), bot: mk(Math.PI / 2, Math.PI / 2) }; })();

// the great cockatiel in her nest that stands beside the road on the coast (about ten metres tall)
export function calopsitaNelNido() { const g = new THREE.Group(), k = 1.35, b = calopsita({ lod: 'alta' }); b.scale.setScalar(10 * k); b.position.set(0, 3.5 * k, -0.3); g.add(b); const n = nido(); n.scale.setScalar(k); g.add(n); for (const [x, z] of [[-1.7, 2.1], [-0.55, 2.5], [0.65, 2.45], [1.7, 2.0]]) for (const h of ['top', 'bot']) { const e = new THREE.Mesh(uovoG[h], uovoM); e.scale.setScalar(1.45); e.position.set(x, 2.6 + 0.62, z); e.rotation.z = x * 0.12; e.castShadow = true; e.userData.keep = true; g.add(e); } return g; }
