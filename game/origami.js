// The cockatiel to cut out, on the white page of the "Fiabe di Carta": a model printed on the sheet, right on the road. When we arrive its pieces come off the page, fold themselves face by face as in a real
// model of card, join up, and the great paper bird looks at us, beats its wings, turns round and leads us over the white page. Shapes, folds and print: art/blender/calopsita_carta.py, packed by art/origami_pacco.py.
// Every face is stiff and turns round the crease it shares with the one before, as paper does: about ninety little matrices a picture, one single drawing.
import * as THREE from 'three';
import { pathAt, roadY, sstep, clamp, lerp } from './core.js';
import { figura } from './batteria_forme.js'; import { testo, anticipa } from './rete.js'; import { primaDi } from './lesto.js'; import { allaScheda } from './mattoni.js'; import { rumore as suona } from './rumori.js';

const PI = Math.PI, TAU = 2 * PI, POSTO = 1787, DA = 1700, AVANTI = 37, ESCE = [1990, 2085]; // where it is printed, where we are when it begins, how far ahead of us it flies, where it says goodbye
let D = null, chiesta = null, G = null; export const origamiLoad = () => chiesta ||= fetch(new URL('./modelli/origami.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('origami'); const d = JSON.parse(await testo(r, 'modelli/origami.json')); cartaM.map = cartaM.emissiveMap = await figura(d.foto, true); d.foto = null; allaScheda(cartaM.map); D = d; }).catch(e => { chiesta = null; throw e; });
anticipa(101, origamiLoad);
const cartaM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.9, metalness: 0, envMapIntensity: 0.6, emissive: 0xffffff, emissiveIntensity: 0.24 }), segno = new THREE.DataTexture(new Uint8Array([243, 240, 231, 255]), 1, 1); segno.colorSpace = THREE.SRGBColorSpace; segno.needsUpdate = true; cartaM.map = cartaM.emissiveMap = segno;
// paper held up to the light: the side in the shade is lit by the sun that comes through
cartaM.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n#if NUM_DIR_LIGHTS > 0\n { float q=-dot(normal,directionalLights[0].direction); totalEmissiveRadiance+=mix(vec3(dot(diffuseColor.rgb,vec3(.3,.59,.11))),diffuseColor.rgb,.8)*smoothstep(-.12,.75,q)*.42; }\n#endif\n'); }; cartaM.customProgramCacheKey = () => 'carta da ritagliare';
const ormaM = new THREE.MeshBasicMaterial({ color: 0xffffff, vertexColors: true, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }); primaDi(101, function* () { yield; return [cartaM, ormaM]; });

// how the pieces lie on the page: x to the left of whoever arrives, the head towards us
const H = {}, suStrada = (x, y, o) => { const s = POSTO - y; pathAt(s, H); const u = x; o.set(H.x + Math.cos(H.h) * u, roadY(s), H.z - Math.sin(H.h) * u); return o; };
function monta() {
  const V = [], U = [], I = [], pezzi = []; let n = 0;
  for (const p of D.pezzi) { const F = []; for (const f of p.F) { const m = f.v.length / 2; F.push({ ...f, b: n, m, M: new Float64Array(12) }); V.push(...f.v); U.push(...f.u, ...f.s); for (let i = 0; i < f.t.length; i += 3) { I.push(n + f.t[i], n + f.t[i + 1], n + f.t[i + 2]); I.push(n + m + f.t[i], n + m + f.t[i + 2], n + m + f.t[i + 1]); } n += 2 * m; }
    const c = p.c, R = new THREE.Matrix4().set(c[0], c[3], c[6], 0, c[1], c[4], c[7], 0, c[2], c[5], c[8], 0, 0, 0, 0, 1); pezzi.push({ n: p.n, F, x: p.f[0], y: p.f[1], t: new THREE.Vector3(c[9], c[10], c[11]), q: new THREE.Quaternion().setFromRotationMatrix(R), v: p.n === 'ala_d' ? 1 : p.n === 'ala_s' ? -1 : 0 }); }
  for (let i = 1; i < U.length; i += 2) U[i] = 1 - U[i]; const g = new THREE.BufferGeometry(), P = new THREE.BufferAttribute(new Float32Array(n * 3), 3), N = new THREE.BufferAttribute(new Float32Array(n * 3), 3); P.setUsage(THREE.DynamicDrawUsage); N.setUsage(THREE.DynamicDrawUsage); g.setAttribute('position', P); g.setAttribute('normal', N); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(U), 2)); g.setIndex(I);
  const o = new THREE.Mesh(g, cartaM); o.castShadow = true; o.frustumCulled = false; o.visible = false; o.userData.keep = true; o.userData.vivo = 1;
  // what stays on the sheet: a pale shape and the dashes one cuts along
  const W = [], C = [], J = [], a = new THREE.Vector3(), su = (x, y, c) => { suStrada(x, y, a); W.push(a.x, a.y + 0.035, a.z); C.push(...c); return W.length / 3 - 1; }, fondo = [0.33, 0.38, 0.52, 0.17], tratto = [0.07, 0.09, 0.19, 0.78];
  for (const p of pezzi) for (const f of p.F) { const b = W.length / 3; for (let i = 0; i < f.m; i++) su(p.x + f.v[2 * i], p.y + f.v[2 * i + 1], fondo); for (const i of f.t) J.push(b + i); }
  for (const [x0, y0, x1, y1] of D.orma) { const L = Math.hypot(x1 - x0, y1 - y0), k = Math.max(1, Math.round(L / 0.95)), dx = (x1 - x0) / L, dy = (y1 - y0) / L, w = 0.065; for (let i = 0; i < k; i++) { const a0 = L * (i + 0.2) / k, a1 = L * (i + 0.8) / k, q = [[a0, w], [a1, w], [a1, -w], [a0, -w]].map(([t, l]) => su(x0 + dx * t - dy * l, y0 + dy * t + dx * l, tratto)); J.push(q[0], q[2], q[1], q[0], q[3], q[2]); } }
  const go = new THREE.BufferGeometry(); go.setAttribute('position', new THREE.BufferAttribute(new Float32Array(W), 3)); go.setAttribute('color', new THREE.BufferAttribute(new Float32Array(C), 4)); go.setIndex(J); const orma = new THREE.Mesh(go, ormaM); orma.visible = false; orma.renderOrder = 1; orma.userData.keep = true; orma.userData.vivo = 1;
  return { o, orma, pezzi, P, N, V, t: 0, vo: 0, s0: null, ali: 0, parte: false };
}
export const origamiPosa = scene => { if (!D || G) return !!G; G = monta(); scene.add(G.o, G.orma); return true; }, origamiVia = scene => { if (!G) return; for (const m of [G.o, G.orma]) { scene.remove(m); m.geometry.dispose(); } G = null; };

// the matrices of the faces of a piece: each one turns round its crease for a part of its angle. extra: how much more the creases of the wings bend while they beat
function piega(p, k, e1 = 0, e2 = 0) { const W = 0.42; p.F.forEach((f, i) => { const M = f.M; if (f.p < 0) { M.fill(0); M[0] = M[4] = M[8] = 1; return; }
  const q = clamp((k - f.w * (1 - W)) / W, 0, 1), an = f.g * (q * q * (3 - 2 * q)) * (1 + 0.16 * Math.sin(PI * q)) + (i === 1 ? e1 : i === 2 ? e2 : 0), [ax, ay, bx, by] = f.a, L = Math.hypot(bx - ax, by - ay), x = (bx - ax) / L, y = (by - ay) / L, c = Math.cos(an), s = Math.sin(an), d = 1 - c;
  const r0 = c + x * x * d, r1 = x * y * d, r2 = y * s, r3 = r1, r4 = c + y * y * d, r5 = -x * s, r6 = -y * s, r7 = x * s, r8 = c, t0 = ax - r0 * ax - r1 * ay, t1 = ay - r3 * ax - r4 * ay, t2 = -r6 * ax - r7 * ay, A = p.F[f.p].M;
  M[0] = A[0] * r0 + A[1] * r3 + A[2] * r6; M[1] = A[0] * r1 + A[1] * r4 + A[2] * r7; M[2] = A[0] * r2 + A[1] * r5 + A[2] * r8; M[3] = A[3] * r0 + A[4] * r3 + A[5] * r6; M[4] = A[3] * r1 + A[4] * r4 + A[5] * r7; M[5] = A[3] * r2 + A[4] * r5 + A[5] * r8; M[6] = A[6] * r0 + A[7] * r3 + A[8] * r6; M[7] = A[6] * r1 + A[7] * r4 + A[8] * r7; M[8] = A[6] * r2 + A[7] * r5 + A[8] * r8;
  M[9] = A[0] * t0 + A[1] * t1 + A[2] * t2 + A[9]; M[10] = A[3] * t0 + A[4] * t1 + A[5] * t2 + A[10]; M[11] = A[6] * t0 + A[7] * t1 + A[8] * t2 + A[11]; }); }
const E = new THREE.Euler(0, 0, 0, 'YXZ'), QB = new THREE.Quaternion(), QM = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -PI / 2), QF = new THREE.Quaternion(), QP = new THREE.Quaternion(), QX = new THREE.Quaternion(), R = new THREE.Matrix4(), B = new THREE.Vector3(), T1 = new THREE.Vector3(), T2 = new THREE.Vector3(), AY = new THREE.Vector3(0, 1, 0), AX = new THREE.Vector3(1, 0, 0), K1 = {};
const liscio = (a, b, x) => sstep(a, b, x), onda = x => 0.5 - 0.5 * Math.cos(PI * clamp(x, 0, 1));
// when each piece leaves the page, when it arrives, when it folds (parts of the whole time)
const ORA = { corpo: [0.05, 0.60, 0.10, 0.74], ala_s: [0.26, 0.80, 0.42, 0.90], ala_d: [0.30, 0.84, 0.46, 0.94], coda: [0.22, 0.72, 0.30, 0.62], ciuffo: [0.34, 0.80, 0.26, 0.60] };

export function origamiTick(dt, s, gara, car) {
  if (!G) return; const ds = G.s0 === null || Math.abs(s - G.s0) > 30 ? 0 : Math.max(0, s - G.s0), { o, orma } = G; G.s0 = s; const vis = gara && s > DA - 170 && s < ESCE[1] + 6;
  orma.visible = gara && s > DA - 170 && s < POSTO + 30; if (!gara || s < DA - 30) { G.parte = false; G.t = G.vo = 0; } o.visible = vis; if (!vis) return;
  if (!G.parte && s > DA) { G.parte = true; if (s > DA + 110) { G.t = 1; G.vo = 3; } else suona('pagina', 0.85, 0.75); }
  if (G.parte) { const t0 = G.t, v0 = G.vo; G.t = Math.min(1, G.t + Math.max(dt / 2.5, ds / 84)); if (G.t >= 1) G.vo += Math.max(dt, ds / 46); for (const [q, n, v] of [[0.24, 'pagina', 1.5], [0.46, 'pagina', 1.9], [0.72, 'pagina', 2.2]]) if (t0 < q && G.t >= q) suona(n, 0.45, v); if (t0 < 1 && G.t >= 1) suona('ali_carta', 0.8, 0.8); }
  const t = G.t, vo = G.vo, gi = onda((vo - 0.25) / 1.35), via = sstep(ESCE[0], ESCE[1], s), x = s + AVANTI - 5 * sstep(1880, 1930, s) - POSTO, sB = POSTO + 9 * Math.log(1 + Math.exp(clamp(x / 9, -30, 60))) * (t > 0 ? 1 : 0) + 8 * Math.sin(PI * gi) + 80 * via * via;
  pathAt(sB, K1); const su = liscio(0.04, 0.72, t), arco = Math.exp(-(((sB - 1872) / 21) ** 2)), yB = Math.max(roadY(sB) + lerp(0.5, 9.2, su) + 1.3 * onda(vo) + 9.5 * arco, car.position.y + 3.4 * onda(vo) - 2) + 0.5 * Math.sin(vo * 1.9) + 46 * via * via, fi = sstep(1868, 1925, s), uB = 7.5 * Math.sin(PI * gi) + 1.4 * Math.sin(vo * 0.8) * onda(vo - 1.4) - 7.2 * fi - 12 * via;
  B.set(K1.x + Math.cos(K1.h) * uB, yB, K1.z - Math.sin(K1.h) * uB); const fase = vo * TAU * 1.12, bat = (vo > 0 ? 1 : 0) * (0.50 - 0.20 * onda((vo - 2) / 2) + 0.25 * via), rol = 0.62 * Math.sin(PI * gi) + 0.10 * Math.sin(vo * 0.8 + 1) - 0.34 * fi * (1 - via);
  if (vo > 0) { const n = Math.floor((fase + 1.2) / TAU); if (n > G.ali) { G.ali = n; suona('ali_carta', clamp(0.62 - 0.05 * vo, 0.16, 0.6), 0.72); } } else G.ali = 0;
  // which way it looks: at us while it folds itself, its back a little towards us; then it lifts its head, turns round and leads the way
  E.set(lerp(lerp(0.62, -0.30, liscio(0.62, 1, t)), 0.02 - 0.27 * fi + 0.05 * Math.sin(vo * 1.9 + 1) - 0.30 * via, onda(vo / 1.3)), K1.h + lerp(PI - 0.42 + 0.10 * Math.sin(t * 7), 0, gi), rol); QB.setFromEuler(E); o.position.copy(B); const P = G.P.array, N = G.N.array;
  for (const p of G.pezzi) { const [l0, l1, k0, k1] = ORA[p.n], e = liscio(l0, l1, t), ph = Math.sin(fase), al = p.v;
    piega(p, clamp((t - k0) / (k1 - k0), 0, 1), al ? -al * bat * 0.75 * Math.sin(fase - 0.9) : 0, al ? -al * bat * 0.85 * Math.sin(fase - 1.7) : 0);
    // its place in the bird
    QP.copy(p.q); T2.copy(p.t); if (al) QP.premultiply(QX.setFromAxisAngle(AY, -al * (0.10 + bat * ph) * liscio(0.85, 1, t))); else if (p.n === 'coda') QP.premultiply(QX.setFromAxisAngle(AX, 0.07 * Math.sin(fase - 0.6) * (vo > 0 ? 1 : 0))); else if (p.n === 'ciuffo') QP.premultiply(QX.setFromAxisAngle(AX, -0.75 * (1 - liscio(0.84, 0.97, t)) - 0.38 * onda((vo - 1.2) / 1.5))); T2.applyQuaternion(QM).applyQuaternion(QB); QP.premultiply(QM).premultiply(QB);
    if (e < 1) { // its place on the page, and the way between the two: it peels off from the near edge, swings a little, and sails into place
      const a = POSTO - p.y; pathAt(a, H); QF.setFromEuler(E.set(-PI / 2 + 0.9 * Math.sin(PI * liscio(l0, l0 + 0.5, t)) * 0.5, H.h, 0, 'YXZ')); E.order = 'YXZ'; T1.set(H.x + Math.cos(H.h) * p.x - B.x, roadY(a) + 0.07 + 2.4 * Math.sin(PI * e) - B.y, H.z - Math.sin(H.h) * p.x - B.z); T2.lerpVectors(T1, T2, e); QP.slerpQuaternions(QF, QP, e); }
    R.makeRotationFromQuaternion(QP); const r = R.elements;
    for (const f of p.F) { const M = f.M; let nx = M[2], ny = M[5], nz = M[8]; const Nx = r[0] * nx + r[4] * ny + r[8] * nz, Ny = r[1] * nx + r[5] * ny + r[9] * nz, Nz = r[2] * nx + r[6] * ny + r[10] * nz;
      for (let i = 0; i < f.m; i++) { const a = f.v[2 * i], b = f.v[2 * i + 1], X = M[0] * a + M[1] * b + M[9], Y = M[3] * a + M[4] * b + M[10], Z = M[6] * a + M[7] * b + M[11]; let j = (f.b + i) * 3; const wx = r[0] * X + r[4] * Y + r[8] * Z + T2.x, wy = r[1] * X + r[5] * Y + r[9] * Z + T2.y, wz = r[2] * X + r[6] * Y + r[10] * Z + T2.z; P[j] = wx; P[j + 1] = wy; P[j + 2] = wz; N[j] = Nx; N[j + 1] = Ny; N[j + 2] = Nz; j += f.m * 3; P[j] = wx - Nx * 0.03; P[j + 1] = wy - Ny * 0.03; P[j + 2] = wz - Nz * 0.03; N[j] = -Nx; N[j + 1] = -Ny; N[j + 2] = -Nz; } } }
  G.P.needsUpdate = G.N.needsUpdate = true;
}
