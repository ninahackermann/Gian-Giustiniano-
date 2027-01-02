// The Volcano, from the crest (852 m) down to the causeway of the emerald lake (1060 m). The road turns to the left and goes down along the shore; on its right a ledge of rock comes out of the
// ground and goes straight on. Whoever takes it flies: out over the water, then round in front of the falls, and down onto the road again where it crosses the lake. The finger brings the kart up, or
// down until it skims the water. A rainbow stands in the spray of the falls, every race on another side. Whoever keeps to the left has the bend to drift through, and the row of boxes.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, clamp, lerp, sstep, vnoise, rng, isMobile, rumoreU, SMERALDO } from './core.js';
import { aggiungi } from './salti_pista.js';
import { timeU, NOISE, stradaRoad } from './strade.js';
import { semeDi } from './lesto.js';
import { pianta, schiera } from './fiume.js';

// ---------- the way through the air: metres along the road, and how far from its middle (to the right: below zero), one number every four metres ----------
const S0 = 852, S1 = 1064, LEDGE = 839, L = S0 - LEDGE, H = 1.55, U0 = -4, W = 13, ALTO = 0.35;
const LATO = [-4, -4.08, -4.17, -4.33, -4.59, -4.97, -5.49, -6.13, -6.91, -7.83, -8.89, -10.11, -11.47, -13, -14.68, -16.52, -18.45, -20.41, -22.32, -24.1, -25.71, -27.13, -28.33, -29.34, -30.13, -30.71, -31.08, -31.24, -31.18, -30.91, -30.43, -29.73, -28.81, -27.66, -26.28, -24.65, -22.76, -20.61, -18.25, -15.75, -13.27, -10.93, -8.83, -7.01, -5.48, -4.22, -3.22, -2.42, -1.78, -1.27, -0.91, -0.71, -0.62, -0.6];
// how high it flies if nobody touches it (metres of the world, one number every twelve)
const ALTA = [77.4, 80.3, 81.7, 81.6, 80.2, 77.9, 75, 71.9, 69, 66.7, 65, 63.9, 63.2, 62.8, 62.4, 61.9, 60.9, 59.4, 57.8];
const curva = (T, t) => { const i = Math.floor(t), f = t - i, g = j => T[clamp(j, 0, T.length - 1)], a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2); return b + 0.5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a))); };
const U = s => s <= S0 ? U0 : curva(LATO, (s - S0) / 4), quota = s => curva(ALTA, (s - S0) / 12);
// measured once on the real road: which way it points (from the road), how fast the road goes by underneath, what lies below, how much it leans
const N0 = 834, NN = 240, TA = new Float32Array(NN), TK = new Float32Array(NN), TY = new Float32Array(NN), TB = new Float32Array(NN); let fatto = false;
const leggi = (T, s) => { const x = clamp(s - N0, 0, NN - 1.001), i = x | 0; return T[i] + (T[i + 1] - T[i]) * (x - i); };
function misura() { if (fatto) return; fatto = true; const p = {}, h = s => pathAt(s, p).h, y = [], w = [];
  for (let i = 0; i < NN; i++) { const s = N0 + i, hp = (h(s + 3) - h(s - 3)) / 6, u = U(s), up = (U(s + 1) - U(s - 1)) / 2, f = 1 - u * hp; TA[i] = Math.atan2(up, f); TK[i] = (1 / Math.hypot(f, up)) ** 0.42; w.push(h(s) + TA[i]);
    let m = -1e9; for (const d of [-7, -3.5, 0, 3.5, 7]) { const q = u + d; m = Math.max(m, Math.abs(q) < 15.6 ? roadY(s) + 0.02 : Math.max(heightAt(s, q) + 0.15, SMERALDO.y)); } y.push(m); }
  for (let n = 0; n < 3; n++) { const c = y.slice(); for (let i = 3; i < NN - 3; i++) { const s = N0 + i; if (s < S0 + 4 || s > S1 - 24) continue; let a = 0; for (let j = -3; j <= 3; j++) a += n ? c[i + j] / 7 : 0; y[i] = n ? a : Math.max(...c.slice(i - 3, i + 4)); } } TY.set(y);
  for (let i = 4; i < NN - 4; i++) TB[i] = -0.46 * clamp((w[i + 4] - w[i - 4]) / 8 * 62, -1, 1); }
const P0 = new THREE.Vector3(), v1 = new THREE.Vector3(), tp = {}, ry = s => pathAt(s, tp).h + leggi(TA, s);
// the track as game.js drives along it (like the whale of the Desert and the stairs of the witch's house)
export const VIA = { nome: 'verde', a: S0 - 1, b: S1 - 1, largo: 7.2, U, A: s => leggi(TA, s + 2), K: s => leggi(TK, s), Y: s => leggi(TY, s) - roadY(s) - 0.02, P: () => 0, piega: s => leggi(TB, s + 3), quota, fondo: s => s < 1040 ? ALTO : 0 };
export function verdeDentro(st, corre, dt) { const s = st.s; let w = st.tg === VIA ? VIA : 0; if (!vale() || !corre || st.fly || s < VIA.a - 2 || s > VIA.b) w = 0; else if (!w && st.glide && s < VIA.a + 14 && (st.gs ?? 0) > VIA.a - 5) w = VIA;
  st.tg = w; st.tgA = lerp(st.tgA || 0, w ? VIA.A(s) : 0, 1 - Math.exp(-dt * 9)); return w; }
// the finger: down, up to seven metres higher; up, down to the water. It always comes down on the road at the same place
export function verdeVolo(dt, st) { const s = st.s, p = st.glidePitch || 0, y = st.y + st.hopY, q = quota(s), su = 7.2 * sstep(868, 905, s) * sstep(1050, 990, s), t = p >= 0 ? q + p * su : lerp(q, Math.min(q, leggi(TY, s) + ALTO + 0.1 + 0.85 * sstep(978, 996, s) * sstep(1046, 1030, s)), -p); // (a little higher where the stones of the shore and of the road's edge pass by underneath)
  const v = (quota(s + 1) - quota(s - 1)) / 2 * st.v * leggi(TK, s) + clamp((t - y) * 2.5, -15, 11); st.hopV = lerp(st.hopV, v, 1 - Math.exp(-dt * 5.5)); st.v = p > 0 ? Math.max(32, st.v - p * 4 * dt) : Math.min(52, st.v - p * 10 * dt); }

// ---------- what one sees ----------
// the rainbow: half a ring of light standing in the spray. It is made of nothing: it fades where one comes close to it, and it opens like a curtain when somebody passes under it
const R0 = 11.4, R1 = 15.2, arcoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, side: THREE.DoubleSide, uniforms: { uT: timeU, tNz: rumoreU, uA: { value: 0 }, uF: { value: 0 } },
  vertexShader: `varying vec2 vU; varying float vD,vH; uniform float uF; void main(){ vU=uv; float r=mix(${R0.toFixed(2)},${R1.toFixed(2)},uv.y)*(1.+.55*uF), a=uv.x*3.14159; vec4 m=modelViewMatrix*vec4(cos(a)*r,sin(a)*r,0.,1.); vD=-m.z; vH=sin(a)*r-1.1; gl_Position=projectionMatrix*m; }`,
  fragmentShader: 'uniform float uT,uA,uF; varying vec2 vU; varying float vD,vH;\n' + NOISE + `void main(){ float t=vU.y, n=vn(vec2(vU.x*9.,uT*.13))*.6+vn(vec2(vU.x*23.-uT*.1,t*2.))*.4, a=uA*(1.-uF)*smoothstep(0.,.20,t)*smoothstep(1.,.80,t)*smoothstep(-.3,4.5,vH)*(.62+.55*n)*smoothstep(7.,38.,vD);
    vec3 c=vec3(smoothstep(.42,.72,t)+.42*smoothstep(.26,.06,t),smoothstep(.16,.46,t)*smoothstep(.94,.66,t),smoothstep(.56,.28,t)); c=mix(vec3(dot(c,vec3(.33))),c,.78)+.06; gl_FragColor=vec4(c*a*.40,a*.20);\n#include <colorspace_fragment>\n}` });
const arcoG = (() => { const g = new THREE.PlaneGeometry(1, 1, 48, 1); g.attributes.position.version = 1; return g; })();
// the water that the kart throws up on its two sides while it skims the lake
const baffiM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: timeU, tNz: rumoreU, uK: { value: 0 } },
  vertexShader: 'attribute vec3 aB; uniform float uT,uK; varying vec3 vB; void main(){ float s=aB.x,v=aB.y,w=aB.z, j=sin(v*19.-uT*23.+s*2.)*.5+.5; float c=sin(1.5708*w); vec3 p=vec3(s*(.95+v*1.9+(1.-cos(1.5708*w))*(.5+1.9*v)), c*(1.0+.5*j)*sin(3.1416*min(1.,v*.92+.12))*1.35*uK, 1.0-7.4*v-w*.5); vB=aB; gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.); }',
  fragmentShader: 'uniform float uT,uK; varying vec3 vB;\n' + NOISE + 'void main(){ float v=vB.y,w=vB.z, n=vn(vec2(v*7.+uT*8.,w*2.6+vB.x*7.))*.62+vn(vec2(v*19.+uT*17.,w*7.-uT*3.))*.38, a=uK*smoothstep(.34,.66,n+.26*(1.-w)-.26*v)*smoothstep(1.,.40,v)*smoothstep(0.,.10,v)*smoothstep(.0,.30,w+.25*n-.06)*smoothstep(1.,.62,w+.18*n); gl_FragColor=vec4(mix(vec3(.50,.90,.82),vec3(.97,1.,.99),smoothstep(.35,.7,n)),a*.92);\n#include <colorspace_fragment>\n}' });
const baffiG = (() => { const B = [], I = [], n = 12, m = 4; for (const s of [-1, 1]) for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const k = B.length / 3; B.push(s, i / n, j / m); if (i < n && j < m) I.push(k, k + 1, k + m + 1, k + 1, k + m + 2, k + m + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(B.length), 3)); g.setAttribute('aB', new THREE.Float32BufferAttribute(B, 3)); g.setIndex(I); g.attributes.position.version = 1; return g; })();
// its wake, which widens and melts away
const NW = 46, sciaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -4, uniforms: { uT: timeU, tNz: rumoreU },
  vertexShader: 'attribute vec4 aP; attribute vec3 aQ; uniform float uT; varying vec4 vQ; void main(){ float e=max(0.,uT-aQ.y), w=.8+2.7*(1.-exp(-e*1.25)); vec3 p=vec3(aP.x+aP.w*aQ.x*w,position.y,aP.y-aP.z*aQ.x*w); vQ=vec4(aQ.x,e,aQ.z,position.x); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }',
  fragmentShader: 'uniform float uT; varying vec4 vQ;\n' + NOISE + 'void main(){ float x=abs(vQ.x), n=vn(vec2(vQ.w*.9,vQ.x*2.2+3.))*.6+vn(vec2(vQ.w*2.7,vQ.x*6.))*.4, o=smoothstep(.50,.86,x)*smoothstep(1.,.93,x), a=vQ.z*exp(-vQ.y*.85)*smoothstep(0.,.09,vQ.y)*(o*(.45+.9*n)+.65*smoothstep(.48,.74,n)*smoothstep(.9,.2,x)); gl_FragColor=vec4(mix(vec3(.62,.95,.88),vec3(1.),n),clamp(a,0.,.9));\n#include <colorspace_fragment>\n}' });
// the drops
const NS = 4, ND = isMobile ? 18 : 26, uB = { value: Array.from({ length: NS }, () => new THREE.Vector4(0, -99, 0, -99)) }, uW = { value: Array.from({ length: NS }, () => new THREE.Vector4(0, 0, 1, 1)) };
const gocceM = new THREE.ShaderMaterial({ uniforms: { uT: timeU, uB, uW }, vertexShader: `attribute vec4 aP; attribute float aB; uniform float uT; uniform vec4 uB[${NS}],uW[${NS}]; varying float vK; varying vec3 vN,vV; void main(){ vec4 b=uB[int(aB+.5)],w=uW[int(aB+.5)]; float t=uT-b.w, f=w.z, D=(2.*aP.z*f)/18.+.10; vec3 d=vec3(cos(aP.x),0.,sin(aP.x)), v=d*aP.y*f+vec3(w.x,(aP.z*f-18.*t),w.y), c=b.xyz+d*w.w*.95+vec3(w.x,0.,w.y)*t+d*aP.y*f*t+vec3(0.,aP.z*f*t-9.*t*t,0.); vec3 y=normalize(v-vec3(w.x,0.,w.y)*.7),x=normalize(cross(y,vec3(.31,.17,.93))),k=cross(x,y); float s=aP.w*sqrt(f)*step(0.,t)*smoothstep(D,D*.55,t)*smoothstep(3.,11.,-(viewMatrix*vec4(c,1.)).z); vec3 p=position*s; p=x*p.x+y*p.y*(1.25+.035*length(v))+k*p.z; vK=t/D; vec4 m=viewMatrix*vec4(c+p,1.); vN=mat3(viewMatrix)*(x*position.x+y*position.y*.5+k*position.z); vV=-m.xyz; gl_Position=projectionMatrix*m; }`,
  fragmentShader: 'varying float vK; varying vec3 vN,vV; void main(){ vec3 n=normalize(vN); float f=max(0.,dot(n,normalize(vV))), l=dot(n,normalize(vec3(-.35,.80,.50))); vec3 c=mix(vec3(.06,.34,.32),mix(vec3(.28,.66,.60),vec3(.72,.95,.90),.5-.5*n.y),smoothstep(.10,.65,f)); c+=vec3(.95)*smoothstep(.86,.95,l)+vec3(.30,.40,.38)*smoothstep(.2,1.,n.y); gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}' });
const gocceG = (() => { const b = new THREE.IcosahedronGeometry(1, 1), g = new THREE.InstancedBufferGeometry(), P = [], I = [], r = rng(79); for (const k in b.attributes) g.setAttribute(k, b.attributes[k]); for (let j = 0; j < NS; j++) for (let i = 0; i < ND; i++) { const q = r(); P.push((i + r()) / ND * 6.283, 1.4 + 4.0 * q, 3.0 + 5.6 * r(), 0.035 + 0.12 * r() * r() * r() + 0.025 * (1 - q)); I.push(j); } g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(P), 4)); g.setAttribute('aB', new THREE.InstancedBufferAttribute(new Float32Array(I), 1)); g.instanceCount = NS * ND; return g; })(); let sB = 0;
function spruzza(x, z, h, v, k, R) { const i = sB++ % NS; uB.value[i].set(x, SMERALDO.y + 0.08, z, timeU.value); uW.value[i].set(Math.sin(h) * v, Math.cos(h) * v, k, R); }
semeDi(98, () => [arcoM, baffiM, sciaM, gocceM]);

// ---------- the ledge, the ears, the rainbow ----------
let X = null; const vale = () => X && X.G.parent?.parent;
const sale = z => H * clamp(z / L, 0, 1) ** 1.75, bordo = x => sstep(W / 2 + 0.75, W / 2 - 0.1, Math.abs(x));
aggiungi('smeraldo', L, function* (grp, items, s0, v, x) { misura(); const G = new THREE.Group(), r = rng(852); G.userData.vivo = G.userData.keep = true; X = { G, ps: 0, pelo: 0, tp: 0, np: 0, tot: 0, arco: 0, fuori: false, chi: [0, 1, 2, 3].sort(() => Math.random() - 0.5).slice(0, 2), lato: Math.random() < 0.5 ? 1 : -1, n: 0 };
  // the road itself rises and comes out as rock
  const XX = [-7.3, -6.9, -6.4, -5.2, -3.4, -1.2, 1.2, 3.4, 5.2, 6.4, 6.9, 7.3], p = [], uv = [], sk = [], rh = [], ix = [], dz = 0.72, n = Math.round((L + 1.6) / dz); for (let i = 0; i <= n; i++) { const z = -1.6 + (L + 1.6) * i / n, s = LEDGE + z, h = pathAt(s, tp).h; XX.forEach((q, j) => { const u = U0 + q, w = worldAt(s, u), k = bordo(q); p.push(w.x, roadY(s) + 0.035 + sale(z) * k - 0.10 * (1 - k) + 0.05 * (vnoise(s * 0.9, u * 0.9) - 0.5) * sstep(1, 5, z) * k, w.z); uv.push(0.5 - u / 29.8, s / 16); sk.push(sstep(0.5, 6, z) * (0.45 + 0.55 * k)); rh.push(h); if (i && j) { const a = i * XX.length + j; ix.push(a - XX.length - 1, a - 1, a - XX.length, a - XX.length, a - 1, a); } }); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('sandK', new THREE.Float32BufferAttribute(sk, 1)); g.setAttribute('rh', new THREE.Float32BufferAttribute(rh, 1)); g.setIndex(ix); g.computeVertexNormals(); const m = new THREE.Mesh(g, stradaRoad('vulcano')); m.receiveShadow = true; m.userData.keep = m.userData.vivo = true; G.add(m); yield;
  // columns of basalt hold it up: a row in front, a kerb on its two sides, and two taller ones where it ends
  const M = [], D = [], R = 0.58, dx = R * 1.5, dd = R * 1.7321; for (let k = 0; k < 2; k++) for (let q = -W / 2 - 0.2, c = 0; q <= W / 2 + 0.3; q += dx, c++) pianta(M, D, S0 + 0.25 + k * dd + (c & 1) * dd / 2, U0 + q, H - 0.06 - 0.22 * k - 0.16 * r(), H + 1.4, R, r());
  for (const sd of [-1, 1]) for (let z = 1.5, c = 0; z < L + 0.8; z += dd, c++) { pianta(M, D, LEDGE + z, U0 + sd * (W / 2 + 0.45), sale(z) + 0.10 + 0.20 * r(), H + 1.2, R, r()); if (z > 5) pianta(M, D, LEDGE + z + dd / 2, U0 + sd * (W / 2 + 0.45 + dx), sale(z) * 0.72 - 0.05 + 0.25 * r(), H + 1, R, r()); }
  for (const sd of [-1, 1]) for (const [z, q, y] of [[L - 0.4, 0.75, 2.9], [L - 1.4, 0.95, 2.2], [L + 0.55, 1.25, 2.1]]) pianta(M, D, LEDGE + z, U0 + sd * (W / 2 + q), y + 0.2 * r(), y + 1.5, R * 1.12, r());
  const o = schiera(M, D); o.castShadow = !isMobile; o.receiveShadow = true; G.add(o); yield;
  // the rainbow
  { const s = 984, u = U(s) + (X.lato > 0 ? 2.5 : -9), w = worldAt(s, u); X.as = s; X.au = u; const a = X.a = new THREE.Mesh(arcoG, arcoM); a.position.set(w.x, SMERALDO.y - 1.1, w.z); a.rotation.y = ry(s); a.renderOrder = 6; arcoM.uniforms.uF.value = 0; arcoM.uniforms.uA.value = 0; }
  { const b = X.b = new THREE.Mesh(baffiG, baffiM), e = new THREE.BufferGeometry(), I = []; for (let i = 0; i < NW - 1; i++) { const k = i * 2; I.push(k, k + 2, k + 1, k + 1, k + 2, k + 3); } const at = (n, k) => { const q = new THREE.BufferAttribute(new Float32Array(NW * 2 * k), k); q.setUsage(THREE.DynamicDrawUsage); e.setAttribute(n, q); return q; }; X.P = at('position', 3); X.aP = at('aP', 4); X.aQ = at('aQ', 3); e.setIndex(I); for (let i = 0; i < NW * 2; i++) { X.P.setY(i, SMERALDO.y + 0.07); X.aQ.setXYZ(i, i & 1 ? 1 : -1, -99, 0); } X.w = new THREE.Mesh(e, sciaM); X.g = new THREE.Mesh(gocceG, gocceM); b.renderOrder = 5; X.w.renderOrder = 4; baffiM.uniforms.uK.value = 0; }
  for (const q of [X.a, X.b, X.w, X.g]) { q.frustumCulled = false; q.userData.keep = q.userData.vivo = q.userData.subito = true; G.add(q); } grp.add(G); yield;
  items.push({ kind: 'ramp', tipo: 'smeraldo', s: LEDGE, u: U0, L, H, W, salto: 1, glide: true, prof: (z, T, q = 0) => sale(z) * bordo(q) });
  const spiga = (s, u, y) => { const w = worldAt(s, u), q = x.makeMillet(); q.position.set(w.x, y, w.z); grp.add(q); items.push({ kind: 'millet', m: q, s, u, air: y - roadY(s) }); };
  for (const z of [5, 11]) spiga(LEDGE + z, U0, roadY(LEDGE + z) + sale(z) + 1.05); // two on the ledge, which show where it leads; then high up, or low over the water; and one more on the way down
  for (const s of [863, 874]) spiga(s, U(s), quota(s) + 0.9); yield;
  for (const s of [918, 929, 940]) spiga(s, U(s) - X.lato * 2.5, quota(s) + 7.4); for (const [s, k] of [[962, 0.25], [973, 0.55], [984, 0.8]]) spiga(s, U(s) + k * clamp(X.au - U(X.as), -6.5, 6.5), SMERALDO.y + 1.25); spiga(1006, U(1006), quota(1006) + 0.9); });

// ---------- the others ----------
export function verdeRivale(b) { if (!vale() || b.s < 760 || b.s > VIA.b - 2) { b.tg = 0; return null; } const i = X.chi.indexOf(b.k); if (i < 0) { b.tg = 0; return b.s < S0 + 12 ? Math.max(4.4, Math.min(7.4, b.u)) : null; } const d = (i ? 1 : -1) * lerp(2.3, 4.6, sstep(870, 930, b.s)) * sstep(VIA.b, 1030, b.s);
  if (b.s < S0 - 0.5) { b.tg = 0; return U0 + d; } if (b.tg !== VIA) { if (b.s > S0 + 6 || Math.abs(b.u - U0) > W / 2 + 0.3) return null; b.tg = VIA; } return U(b.s) + d; }
export const verdeBot = b => b.tg === VIA ? Math.max(0, quota(b.s) + ((b.k & 1 ? 1.5 : -1.3) + 0.5 * Math.sin(b.s * 0.07 + b.k)) * sstep(868, 905, b.s) * sstep(1046, 1000, b.s) - roadY(b.s) - 0.02) : 0;
export const verdeAli = b => b.tg === VIA && b.s < 1050;

// ---------- what happens ----------
// E: what the race does with it (game.js)
export function verdeTick(dt, T, st, bots, corre, E) { if (!vale()) { if (X?.nato) X = null; /* (only when its stretch of road has gone) */ return; } const s = st.s, su = st.tg === VIA; X.nato = true; if (s < X.ps - 20) { X.pelo = X.tp = X.np = X.tot = X.arco = 0; X.fuori = false; arcoM.uniforms.uF.value = 0; } const p0 = X.ps; X.ps = s; const vis = s > 700 && s < 1120; X.a.visible = vis && s < X.as + 40; X.b.visible = baffiM.uniforms.uK.value > 0.01; X.w.visible = X.g.visible = vis && s > 880; if (!vis || dt <= 0) return;
  arcoM.uniforms.uA.value = sstep(820, 900, s); if (X.arco > 0) { X.arco += dt; arcoM.uniforms.uF.value = Math.min(1, X.arco / 1.1) ** 0.7; }
  if (su && !X.fuori) { X.fuori = true; E.vola(); }
  if (corre && p0 < X.as && s >= X.as && s - p0 < 8 && su) { const d = Math.hypot(st.u - X.au, st.y + st.hopY + 0.9 - (SMERALDO.y - 1.1)); if (d < R0 + 0.5) { X.arco = 0.001; E.arco(); } }
  // skimming the water
  const acqua = su && st.u < -16 && s > 924 && s < 1016, h = st.y + st.hopY - SMERALDO.y, k = acqua && h < 2.1 ? sstep(2.1, 0.75, h) : 0, K = X.pelo = lerp(X.pelo, k, 1 - Math.exp(-dt * (k > X.pelo ? 12 : 7))); baffiM.uniforms.uK.value = K; E.pelo(K, dt);
  X.b.position.set(st.x, SMERALDO.y + 0.03, st.z); X.b.rotation.y = st.h;
  if (k > 0.45) { if (!X.np) { X.np = 1; X.tp = 0; spruzza(st.x, st.z, st.h, st.v * 0.75, 1.0, 1.2); spruzza(st.x, st.z, st.h, st.v * 0.45, 0.8, 1.6); E.tocca(); } X.tp += dt; X.tot += dt; if (X.tp > 0.34) { X.tp -= 0.34; X.n++; if (corre) E.conta(X.n); } if (Math.random() < dt * 5) spruzza(st.x + 1.1 * Math.cos(st.h) * (Math.random() < 0.5 ? 1 : -1), st.z, st.h, st.v * 0.6, 0.55, 0.8); } else if (k < 0.1 && X.np) { X.np = 0; X.n = 0; }
  // the wake: its first pair of points goes with the kart, the others stay where they were born
  const { aP, aQ, P } = X, t = timeU.value, metti = i => { for (const q of [i * 2, i * 2 + 1]) { aP.setXYZW(q, st.x, st.z, Math.sin(st.h), Math.cos(st.h)); aQ.setXYZ(q, q & 1 ? 1 : -1, t, K); P.setX(q, X.m || 0); } }; X.m = (X.m || 0) + st.v * dt; if (X.m - (X.mu ?? -9) > 1.3) { X.mu = X.m; aP.array.copyWithin(8, 0, (NW - 1) * 8); aQ.array.copyWithin(6, 0, (NW - 1) * 6); P.array.copyWithin(6, 0, (NW - 1) * 6); } metti(0); aP.needsUpdate = aQ.needsUpdate = P.needsUpdate = true; }
export const verdePiega = st => st.tg === VIA ? VIA.piega(st.s) : 0;
// one of the three golden feathers of the course hangs high over the water, where the ears of the climb lead
export const verdePiuma = () => ({ s: 952, u: U(952), y: quota(952) + 7.2 });
export const verdeStato = () => X && { as: X.as, au: X.au, chi: X.chi, arco: X.arco, tot: X.tot, pelo: X.pelo, vale: !!vale(), U, quota, VIA };
