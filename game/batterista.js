// The Jazz course, the giant drummer: a cockatiel in tails, with a red bow tie and two-tone shoes, who sits over the street on the sign of the theatre, his legs hanging from it, and
// plays the song one is hearing. He follows whoever arrives with his eyes; when a drum throws a kart up in the air he answers with both sticks, beak open and crest up; and he looks
// down between his knees at who passes under him. One body with twenty bones; shapes and pictures: art/blender/batterista.py. All that is here lives in his own measures: y = 0 is the
// seat, z towards who arrives, x to his left; one of his measures is K metres.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp, sstep } from './core.js';
import { colonne, formeLoad, formePronte, indici, lampadine, pezzo, uBt } from './batteria_forme.js'; import { tamburiLancio } from './tamburi.js';

export const INSEGNA = { s: 3950, y: 20.3 }, K = 11.5;
const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), Qn = () => new THREE.Quaternion(), PI = Math.PI, tp = {}, segui = (dt, k) => 1 - Math.exp(-dt * k);
let D = null, GE = null, MT = null, chiesto = null, G = null, X = null;
export const batteristaLoad = () => chiesto ||= formeLoad().then(({ pelle, rilievo, uomo }) => { MT = veste(pelle, rilievo); GE = corpo(uomo); D = uomo; }).catch(e => { chiesto = null; throw e; });

// the middle of the body, its left side, and the same side seen in the mirror: one shape
function corpo(d) { const L = [[d.forme.una, 1], [d.forme.doppia, 1], [d.forme.doppia, -1]], n = L.reduce((a, [q]) => a + q.n, 0), P = new Float32Array(n * 3), N = new Int8Array(n * 3), U = new Float32Array(n * 2), B = new Uint8Array(n * 4), W = new Uint8Array(n * 4), I = []; let o = 0;
  for (const [q, e] of L) { const p = colonne(q.p, q.n, 3, Uint16Array), u = colonne(q.u, q.n, 2, Uint16Array), m = colonne(q.N, q.n, 3, Int8Array), b = colonne(q.b, q.n, 4, Uint8Array), i = indici(q.i, q.t); W.set(colonne(q.w, q.n, 4, Uint8Array), o * 4);
    for (let k = 0; k < p.length; k++) { const a = k % 3, v = q.lo[a] + p[k] * q.s; P[o * 3 + k] = a ? v : v * e; N[o * 3 + k] = a ? m[k] : m[k] * e; } for (let k = 0; k < u.length; k++) U[o * 2 + k] = u[k] / 16384;
    for (let k = 0; k < b.length; k++) B[o * 4 + k] = e < 0 && b[k] > 5 ? b[k] + 1 : b[k]; for (let k = 0; k < i.length; k += 3) I.push(o + i[k], o + i[k + (e < 0 ? 2 : 1)], o + i[k + (e < 0 ? 1 : 2)]); o += q.n; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3, true)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('skinIndex', new THREE.BufferAttribute(B, 4)); g.setAttribute('skinWeight', new THREE.BufferAttribute(W, 4, true)); g.setIndex(new THREE.BufferAttribute(new Uint16Array(I), 1)); g.attributes.position.version ||= 1; g.boundingSphere = new THREE.Sphere(V(0, 1.1, 0.3), 2.6); return g; }

// ---------- the surface: the picture, its relief (and how much it shines), and the lights of the theatre: the bulbs of the sign from below, on the beat, and a spotlight from the front ----------
const uB = { value: 0 }, uF = { value: V(0, 0, 1) };
function veste(map, normalMap) { const m = new THREE.MeshStandardMaterial({ map, normalMap, roughness: 1, metalness: 0, envMapIntensity: 0.9 }); m.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uB, uF }); sh.vertexShader = 'varying float vAl;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vAl=position.y;');
    sh.fragmentShader = 'uniform float uB; uniform vec3 uF; varying float vAl; vec4 tn;\n' + sh.fragmentShader.replace('#include <roughnessmap_fragment>', 'tn=texture2D(normalMap,vNormalMapUv); float roughnessFactor=mix(.94,.13,tn.z);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=smoothstep(.95,.98,tn.z);')
      .replace('#include <normal_fragment_maps>', '{ vec2 q=(tn.xy*2.-1.)*1.05; normal=normalize(tbn*vec3(q,sqrt(max(.06,1.-dot(q,q))))); }')
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  { vec3 n=inverseTransformDirection(normal,viewMatrix), v=inverseTransformDirection(normalize(vViewPosition),viewMatrix), lato=vec3(uF.z,0.,-uF.x), a=normalize(uF*.62-vec3(0.,.78,0.)), b=normalize(uF*.80+vec3(0.,.42,0.)+lato*.42);
    float g=clamp(dot(n,a)*.65+.35,0.,1.), k=max(0.,dot(n,b)), r=pow(1.-max(0.,dot(n,v)),3.), l=tn.z, oc=smoothstep(.910,.922,l)*(1.-smoothstep(.945,.955,l)); vec3 g1=normalize(uF*.80+vec3(0.,.50,0.)+lato*.34), g2=normalize(uF*.88-vec3(0.,.30,0.)-lato*.36); g*=g*mix(1.,.30,smoothstep(-.6,2.3,vAl));
    totalEmissiveRadiance+=diffuseColor.rgb*(vec3(1.,.66,.34)*g*(.55+.35*uB)+vec3(1.,.93,.82)*k*.42+vec3(.62,.70,1.)*r*.35)+vec3(1.,.90,.74)*pow(max(0.,dot(n,normalize(b+v))),mix(6.,120.,l))*l*l*.55*(1.-oc)+vec3(1.,.72,.40)*pow(max(0.,dot(n,normalize(a+v))),mix(6.,60.,l))*l*l*.30*(1.-oc)+oc*(vec3(1.,.98,.94)*1.5*smoothstep(.966,.976,dot(n,g1))+vec3(1.,.86,.62)*.42*smoothstep(.978,.990,dot(n,g2))); }`); }; m.customProgramCacheKey = () => 'batterista'; return m; }

// ---------- his place ----------
export function batteristaVia() { if (!G) return; G.removeFromParent(); X.pelle.skeleton.dispose(); G = X = null; }
export function batteristaPosa(dove) { batteristaVia(); if (!D || !formePronte()) return false; G = new THREE.Group(); const A = new THREE.Group(), I = pezzo('insegna'), pi = new THREE.Group(), pz = pezzo('piatto'), p = worldAt(INSEGNA.s, 0); pathAt(INSEGNA.s, tp); G.position.set(p.x, roadY(INSEGNA.s) - 0.05, p.z); G.rotation.y = tp.h + PI; A.position.y = INSEGNA.y; A.scale.setScalar(K); pi.position.set(PIATTINO.x * K, INSEGNA.y + PIATTINO.y * K, PIATTINO.z * K); pi.add(pz); pz.scale.setScalar(PIATTINO.R * K / 11); G.add(I, pi, A, lampadine([['insegna', I]])); uF.value.set(Math.sin(tp.h + PI), 0, Math.cos(tp.h + PI));
  const B = D.ossa, O = {}, ossa = B.map(([n]) => O[n] = new THREE.Bone()), m = new THREE.SkinnedMesh(GE, MT); B.forEach(([, su, q], i) => { const a = su < 0 ? [0, 0, 0] : B[su][2]; ossa[i].position.set(q[0] - a[0], q[1] - a[1], q[2] - a[2]); (su < 0 ? m : ossa[su]).add(ossa[i]); }); m.updateMatrixWorld(true); m.bind(new THREE.Skeleton(ossa), new THREE.Matrix4()); m.frustumCulled = false; m.userData.keep = m.userData.vivo = true; A.add(m);
  X = { A, pi, suona: 9, pelle: m, O, P: Object.fromEntries(B.map(([n, , q]) => [n, V(...q)])), b0: O.bacino.position.clone(), yaw: 0, pit: 0, occX: 0, occY: 0, ciu: 0, ciuV: 0, bec: 0, pal: 0, bt: 2, bl: 0, colpo: 9, forte: 0, volo: 0, inCielo: false, guarda: 0, sul: 0 };
  X.br = [['S', 1], ['D', -1]].map(([l, e]) => ({ e, l, S: X.P['braccio' + l], E: X.P['avamb' + l], W: X.P['mano' + l], a: X.P['avamb' + l].distanceTo(X.P['braccio' + l]), b: X.P['mano' + l].distanceTo(X.P['avamb' + l]), presa: V(D.presa[0] * e, D.presa[1], D.presa[2]), dir: V(D.stecca[0] * e, D.stecca[1], D.stecca[2]), h: 0.6 }));
  for (const o of X.br) { const u = V().subVectors(o.E, o.S), w = V().subVectors(o.W, o.E), n = V().crossVectors(u, w).normalize(); o.n = n; o.Ru = base(u, n, Qn()).invert(); o.Rf = base(w, n, Qn()).invert(); o.Rh = base(o.dir, V(0, 1, 0), Qn()).invert(); o.off = V().subVectors(o.W, o.presa); }
  dove.add(G); return true; }
const M4 = new THREE.Matrix4(), ba = V(), bb = V(), bc = V(); const base = (d, n, q) => { ba.copy(d).normalize(); bb.copy(n).addScaledVector(ba, -n.dot(ba)).normalize(); bc.crossVectors(ba, bb); return q.setFromRotationMatrix(M4.makeBasis(ba, bb, bc)); };

// ---------- his arms: the hand goes where the stroke wants it, shoulder and elbow follow ----------
// for each hand: where the tip strikes, the way of the stick when it strikes and when it is raised, how far the hand rises, towards where the elbow points
const LUNGO = 0.76, TIRI = [{ T: V(1.16, 0.66, 1.00), giu: V(0.60, -0.26, 0.76), su: V(0.12, 0.88, 0.46), alza: V(0.10, 0.40, -0.16), polo: V(0.80, -0.55, -0.25) }, { T: V(-1.16, 1.30, 1.00), giu: V(-0.62, 0.26, 0.74), su: V(-0.20, 0.90, 0.38), alza: V(-0.08, 0.34, -0.14), polo: V(-0.80, -0.55, -0.25) }];
for (const t of TIRI) { t.giu.normalize(); t.su.normalize(); t.G = t.T.clone().addScaledVector(t.giu, -LUNGO); }
const gp = V(), gd = V(), w1 = V(), w2 = V(), w3 = V(), el = V(), qh = Qn(), qu = Qn(), qf = Qn(), qi = Qn(), qb = Qn(), su1 = V(0, 1, 0);
function braccio(o, t, h, B, b0) { // h: 0 on the skin, 1 up; B, b0: how the chest is turned, and round what
  gp.copy(t.G).addScaledVector(t.alza, h); gd.copy(t.giu).multiplyScalar(1 - h).addScaledVector(t.su, h).normalize(); qi.copy(B).invert(); gp.sub(b0).applyQuaternion(qi).add(b0); gd.applyQuaternion(qi);
  base(gd, su1, qh).multiply(o.Rh); w1.copy(o.off).applyQuaternion(qh).add(gp); w2.subVectors(w1, o.S); let d = w2.length(); const mx = (o.a + o.b) * 0.985; if (d > mx) { w2.multiplyScalar(mx / d); d = mx; w1.addVectors(o.S, w2); } w2.divideScalar(d);
  const x = (o.a * o.a - o.b * o.b + d * d) / (2 * d), y = Math.sqrt(Math.max(1e-4, o.a * o.a - x * x)); w3.copy(t.polo).addScaledVector(w2, -t.polo.dot(w2)).normalize(); el.copy(o.S).addScaledVector(w2, x).addScaledVector(w3, y);
  w2.subVectors(el, o.S); w3.subVectors(w1, el); ba.crossVectors(w2, w3).normalize(); if (ba.dot(o.n) < 0) ba.negate(); gp.copy(ba); base(w2, gp, qu).multiply(o.Ru); base(w3, gp, qf).multiply(o.Rf);
  const O = X.O; O['braccio' + o.l].quaternion.copy(qu); O['avamb' + o.l].quaternion.copy(qu).invert().multiply(qf); O['mano' + o.l].quaternion.copy(qf).invert().multiply(qh); }
// how high a hand is, between the stroke that has been and the one that comes (in beats): it leaps off the skin, waits up there, and comes down like a whip
const alto = (b, da, a) => { const x = clamp((b - da) / (a - da), 0, 1), q = 1 - x; return (1 - q * q * q) * (1 - Math.pow(x, 5)); };
const TEMPI = [[1, 3, 5, 6.5, 7], [0, 2, 4, 6, 7]]; // the strokes of the left and of the right hand in two bars
const vicino = (L, b) => { const q = ((b % 8) + 8) % 8; let da = L[L.length - 1] - 8, a = L[0] + 8; for (const t of L) { if (t <= q) da = t; else { a = t; break; } } return [q, da, a]; };

// a stroke with both sticks: how strong (0-1). For who throws the karts in the air
export function batteristaColpo(forte = 1) { if (X) { X.colpo = 0; X.forte = forte; } }
const PIATTINO = { x: -1.30, y: 1.25, z: 0.78, R: 0.66 }; // his cymbal, on the stand of the left tower
const tv = V(), Eu = new THREE.Euler(0, 0, 0, 'YXZ'), PA = V(1, 0, 0), PB = V(1, 0, 0);
export function batteristaTick(dt, T, st, b) { if (!G) return; const d = INSEGNA.s - st.s, v = G.visible = d > -45 && d < 440; if (!v) return; const O = X.O, e = ((b % 1) + 1) % 1, bat = Math.exp(-e * 4.2), la = tamburiLancio(); if (la > 0.5) X.inCielo = true; else if (X.inCielo && !la) { X.inCielo = false; batteristaColpo(1); } X.volo = lerp(X.volo, la, segui(dt, 7)); const vo = X.volo, c = (X.colpo += dt), F = X.forte, urlo = Math.max(F * sstep(0, 0.05, c) * (1 - sstep(0.8, 1.5, c)), 0.62 * vo), sale = F * (c < 0.16 ? 1 - sstep(0, 0.16, c) : 0); uB.value = Math.min(1.6, bat + urlo); uBt.value = ((b % 64) + 64) % 64;
  // the chest goes with the bar, the seat with every beat
  const l = Math.sin(b * PI / 2), ind = 0.10 * urlo; O.bacino.position.set(0, X.b0.y + 0.014 * Math.abs(Math.sin(b * PI)), 0); Eu.set(0.045 * Math.cos(2 * PI * b) - 0.05 - ind, 0.10 * l, 0.050 * l); qb.setFromEuler(Eu); O.busto.quaternion.copy(qb);
  X.br.forEach((o, i) => { const [q, da, a] = vicino(TEMPI[i], b); if (i) { X.suona = q - da < 0.12 || c < 0.06 && F > 0 ? 0 : X.suona + dt; const w = Math.exp(-X.suona * 1.6) * 0.16; X.pi.rotation.set(-0.30 + w * Math.cos(X.suona * 7), 0, 0.20 + w * Math.sin(X.suona * 7)); } let h = alto(q, da, a) * (a - da > 1.4 ? 1 : 0.62); if (c < 0.9 * F) h = Math.max(c < 0.05 ? 0 : 1.25 * sstep(0.05, 0.35, c) * (1 - sstep(0.62, 0.9, c)), 0); if (vo > 0.02) h = lerp(h, 1.28 + 0.10 * Math.sin(b * PI * 2 + i * 2), vo); o.h = lerp(o.h, h, segui(dt, 60)); braccio(o, TIRI[i], o.h, qb, X.P.busto); });
  // the head: it looks at who arrives, nods on the beat, bends down when one is about to pass under
  const p = worldAt(st.s, st.u); tv.set(p.x, roadY(st.s) + 1.5 + (st.hopY || 0), p.z).sub(G.position); tv.y -= INSEGNA.y; const sx = tv.x * uF.value.z - tv.z * uF.value.x, sz = tv.x * uF.value.x + tv.z * uF.value.z, sy = tv.y - 1.75 * K, ya = clamp(Math.atan2(sx, Math.max(sz, 4)), -0.7, 0.7), pi = clamp(Math.atan2(-sy, Math.max(4, Math.hypot(sx, sz))), -0.2, 0.95);
  X.yaw = lerp(X.yaw, ya * 0.7 + 0.16 * Math.sin(b * PI / 4) * (1 - sstep(110, 40, d)), segui(dt, 4)); X.pit = lerp(X.pit, pi * 0.62 - 0.12 * urlo, segui(dt, 5)); O.testa.rotation.set(X.pit + 0.055 * Math.cos(2 * PI * b), X.yaw, -0.09 * l, 'YXZ');
  X.occX = lerp(X.occX, clamp(pi - X.pit, -0.3, 0.45), segui(dt, 9)); X.occY = lerp(X.occY, clamp(ya - X.yaw, -0.35, 0.35), segui(dt, 9)); X.bt -= dt; if (X.bt < 0) { X.bt = 1.6 + 3 * Math.random(); X.bl = 1; } X.bl = Math.max(0, X.bl - dt * 6);
  for (const [n, s] of [['S', 1], ['D', -1]]) { O['occhio' + n].rotation.set(X.occX, X.occY - 0.20 * s, 0, 'YXZ'); O['palp' + n].quaternion.setFromAxisAngle(s > 0 ? PA : PB, lerp(-0.90 + 0.45 * X.occX - 0.25 * urlo, 0.75, Math.sin(PI * X.bl))); }
  const cr = 0.26 - 0.16 * bat - 0.52 * urlo; X.ciuV += ((-cr - X.ciu) * 190 - X.ciuV * 13) * Math.min(dt, 0.033); X.ciu += X.ciuV * Math.min(dt, 0.033); O.ciuffo.rotation.set(X.ciu + 0.10, 0, 0.05 * l); O.punte.rotation.set(X.ciu * 0.6 - X.ciuV * 0.012, 0, 0.06 * Math.sin(b * PI / 2 - 0.6));
  X.bec = lerp(X.bec, 0.02 + 0.10 * bat * (Math.floor(b / 4) % 2 ? 1 : 0) + 0.72 * urlo, segui(dt, 18)); O.becco.rotation.x = X.bec;
  // the feet keep time: one on every beat, the other on two and four
  const pd = [Math.exp(-e * 6), Math.exp(-((((b + 1) % 2) + 2) % 2) * 4)]; [['S', 1], ['D', 0]].forEach(([n, i]) => { O['tibia' + n].rotation.set(0.07 * Math.sin(b * PI / 2 + i * 1.4) + 0.10 * urlo, 0, (n === 'S' ? 1 : -1) * 0.02); O['piede' + n].rotation.x = -0.30 * (1 - pd[i]) + 0.10; }); }
export const batteristaProva = () => X && { G, X, TIRI };
