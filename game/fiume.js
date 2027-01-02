// The river of lava of the Volcano course. The road goes down into it: one leaps off its shore, and a slab of basalt comes up from below just in time to catch the kart. It floats: it sinks under
// the weight, leans to the side where the kart stands, runs over the waves and flies over the falls. Every kart has one of its own. Through the dark skin of the river runs a vein of open lava, and
// that one is faster: whoever stays on it gains ground. At the end the raft runs aground, goes to pieces and throws the kart ashore.







// ---------- the bed: metres along the road ----------
import * as THREE from 'three';
import { SMERALDO, clamp, heightAt, isMobile, lerp, pathAt, rng, roadY, rumoreU, sstep, vnoise, worldAt } from './core.js';
import { aggiungi } from './salti_pista.js';
import { NOISE, stradaRoad, timeU } from './strade.js';
import { CALDO } from './lava.js';
import { semeDi } from './lesto.js';
// ---------- smeraldo.js ----------
// The Volcano, from the crest (852 m) down to the causeway of the emerald lake (1060 m). The road turns to the left and goes down along the shore; on its right a ledge of rock comes out of the
// ground and goes straight on. Whoever takes it flies: out over the water, then round in front of the falls, and down onto the road again where it crosses the lake. The finger brings the kart up, or
// down until it skims the water. A rainbow stands in the spray of the falls, every race on another side. Whoever keeps to the left has the bend to drift through, and the row of boxes.







// ---------- the way through the air: metres along the road, and how far from its middle (to the right: below zero), one number every four metres ----------
export const { VIA, verdeDentro, verdeVolo, verdeRivale, verdeBot, verdeAli, verdeTick, verdePiega, verdePiuma, verdeStato } = (() => {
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
const VIA = { nome: 'verde', a: S0 - 1, b: S1 - 1, largo: 7.2, U, A: s => leggi(TA, s + 2), K: s => leggi(TK, s), Y: s => leggi(TY, s) - roadY(s) - 0.02, P: () => 0, piega: s => leggi(TB, s + 3), quota, fondo: s => s < 1040 ? ALTO : 0 };
function verdeDentro(st, corre, dt) { const s = st.s; let w = st.tg === VIA ? VIA : 0; if (!vale() || !corre || st.fly || s < VIA.a - 2 || s > VIA.b) w = 0; else if (!w && st.glide && s < VIA.a + 14 && (st.gs ?? 0) > VIA.a - 5) w = VIA;
  st.tg = w; st.tgA = lerp(st.tgA || 0, w ? VIA.A(s) : 0, 1 - Math.exp(-dt * 9)); return w; }
// the finger: down, up to seven metres higher; up, down to the water. It always comes down on the road at the same place
function verdeVolo(dt, st) { const s = st.s, p = st.glidePitch || 0, y = st.y + st.hopY, q = quota(s), su = 7.2 * sstep(868, 905, s) * sstep(1050, 990, s), t = p >= 0 ? q + p * su : lerp(q, Math.min(q, leggi(TY, s) + ALTO + 0.1 + 0.85 * sstep(978, 996, s) * sstep(1046, 1030, s)), -p); // (a little higher where the stones of the shore and of the road's edge pass by underneath)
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
function verdeRivale(b) { if (!vale() || b.s < 760 || b.s > VIA.b - 2) { b.tg = 0; return null; } const i = X.chi.indexOf(b.k); if (i < 0) { b.tg = 0; return b.s < S0 + 12 ? Math.max(4.4, Math.min(7.4, b.u)) : null; } const d = (i ? 1 : -1) * lerp(2.3, 4.6, sstep(870, 930, b.s)) * sstep(VIA.b, 1030, b.s);
  if (b.s < S0 - 0.5) { b.tg = 0; return U0 + d; } if (b.tg !== VIA) { if (b.s > S0 + 6 || Math.abs(b.u - U0) > W / 2 + 0.3) return null; b.tg = VIA; } return U(b.s) + d; }
const verdeBot = b => b.tg === VIA ? Math.max(0, quota(b.s) + ((b.k & 1 ? 1.5 : -1.3) + 0.5 * Math.sin(b.s * 0.07 + b.k)) * sstep(868, 905, b.s) * sstep(1046, 1000, b.s) - roadY(b.s) - 0.02) : 0;
const verdeAli = b => b.tg === VIA && b.s < 1050;

// ---------- what happens ----------
// E: what the race does with it (game.js)
function verdeTick(dt, T, st, bots, corre, E) { if (!vale()) { if (X?.nato) X = null; /* (only when its stretch of road has gone) */ return; } const s = st.s, su = st.tg === VIA; X.nato = true; if (s < X.ps - 20) { X.pelo = X.tp = X.np = X.tot = X.arco = 0; X.fuori = false; arcoM.uniforms.uF.value = 0; } const p0 = X.ps; X.ps = s; const vis = s > 700 && s < 1120; X.a.visible = vis && s < X.as + 40; X.b.visible = baffiM.uniforms.uK.value > 0.01; X.w.visible = X.g.visible = vis && s > 880; if (!vis || dt <= 0) return;
  arcoM.uniforms.uA.value = sstep(820, 900, s); if (X.arco > 0) { X.arco += dt; arcoM.uniforms.uF.value = Math.min(1, X.arco / 1.1) ** 0.7; }
  if (su && !X.fuori) { X.fuori = true; E.vola(); }
  if (corre && p0 < X.as && s >= X.as && s - p0 < 8 && su) { const d = Math.hypot(st.u - X.au, st.y + st.hopY + 0.9 - (SMERALDO.y - 1.1)); if (d < R0 + 0.5) { X.arco = 0.001; E.arco(); } }
  // skimming the water
  const acqua = su && st.u < -16 && s > 924 && s < 1016, h = st.y + st.hopY - SMERALDO.y, k = acqua && h < 2.1 ? sstep(2.1, 0.75, h) : 0, K = X.pelo = lerp(X.pelo, k, 1 - Math.exp(-dt * (k > X.pelo ? 12 : 7))); baffiM.uniforms.uK.value = K; E.pelo(K, dt);
  X.b.position.set(st.x, SMERALDO.y + 0.03, st.z); X.b.rotation.y = st.h;
  if (k > 0.45) { if (!X.np) { X.np = 1; X.tp = 0; spruzza(st.x, st.z, st.h, st.v * 0.75, 1.0, 1.2); spruzza(st.x, st.z, st.h, st.v * 0.45, 0.8, 1.6); E.tocca(); } X.tp += dt; X.tot += dt; if (X.tp > 0.34) { X.tp -= 0.34; X.n++; if (corre) E.conta(X.n); } if (Math.random() < dt * 5) spruzza(st.x + 1.1 * Math.cos(st.h) * (Math.random() < 0.5 ? 1 : -1), st.z, st.h, st.v * 0.6, 0.55, 0.8); } else if (k < 0.1 && X.np) { X.np = 0; X.n = 0; }
  // the wake: its first pair of points goes with the kart, the others stay where they were born
  const { aP, aQ, P } = X, t = timeU.value, metti = i => { for (const q of [i * 2, i * 2 + 1]) { aP.setXYZW(q, st.x, st.z, Math.sin(st.h), Math.cos(st.h)); aQ.setXYZ(q, q & 1 ? 1 : -1, t, K); P.setX(q, X.m || 0); } }; X.m = (X.m || 0) + st.v * dt; if (X.m - (X.mu ?? -9) > 1.3) { X.mu = X.m; aP.array.copyWithin(8, 0, (NW - 1) * 8); aQ.array.copyWithin(6, 0, (NW - 1) * 6); P.array.copyWithin(6, 0, (NW - 1) * 6); } metti(0); aP.needsUpdate = aQ.needsUpdate = P.needsUpdate = true; }
const verdePiega = st => st.tg === VIA ? VIA.piega(st.s) : 0;
// one of the three golden feathers of the course hangs high over the water, where the ears of the climb lead
const verdePiuma = () => ({ s: 952, u: U(952), y: quota(952) + 7.2 });
const verdeStato = () => X && { as: X.as, au: X.au, chi: X.chi, arco: X.arco, tot: X.tot, pelo: X.pelo, vale: !!vale(), U, quota, VIA };
return { VIA, verdeDentro, verdeVolo, verdeRivale, verdeBot, verdeAli, verdeTick, verdePiega, verdePiuma, verdeStato }; })();

export const FIUME = { da: 1211, riva: 1226, a: 1497, fine: 1509 }; const { da: DA, riva: A, a: B, fine: C } = FIUME, H0 = 1.75, H1 = 2.0, LARGO = 9.25;
// three basins one below the other, each with its fall: [where it begins, where it falls, how much it has filled by then, the lip, how long the fall is, how high it throws]
const CADE = [[1230, 1303, 1.15, 0.35, 5, 6.5], [1309, 1388, 1.6, 0.5, 6.5, 8], [1395, 1471, 2.3, 0.7, 8, 10.5]], f2 = x => { const q = String(+x.toFixed(4)); return /[.e]/.test(q) ? q : q + '.'; };
const SC = [0, 1, 2, 3, 4].map(() => new THREE.Vector3(0, 0, 1)), uV = { value: new THREE.Vector2(1, 0) }; // the stacks of basalt (s, u, radius); the vein: which way it winds, and how
// how high the lava stands over the road
const livello = s => { let y = 0.62; for (const [p, e, h, l, d] of CADE) y += (h * clamp((s - p) / (e - p), 0, 1) + l * sstep(e - 9, e, s)) * (1 - sstep(e, e + d, s)); return y; };
const vena = s => uV.value.x * (3.5 * Math.sin((s - 1236) * 0.031 + 0.3) + 0.7 * Math.sin((s - 1236) * 0.06 + uV.value.y));
const lavaA = (s, u, t) => { const b = sstep(A - 2, A + 14, s) * sstep(B + 4, B - 10, s) * sstep(14, 9, Math.abs(u)); let y = livello(s) + b * (0.15 * Math.sin(s * 0.165 - t * 1.5 + u * 0.25) + 0.09 * Math.sin(s * 0.37 - t * 2.6 - u * 0.42 + 1.3) + 0.05 * Math.sin(s * 0.8 - t * 5.1 + u * 0.9));
  for (const R of SC) { const x = (s - R.x) / R.z, q = (u - R.y) / R.z; if (x * x < 16 && q * q < 9) y += 0.55 * Math.exp(-1.4 * ((x + 1.15) ** 2 + 0.7 * q * q)) - 0.35 * Math.exp(-1.4 * (0.5 * (x - 1.5) ** 2 + q * q)); } return y; };
// (the same, for the card)
const GLAVA = `uniform float uT; uniform vec3 uR[5]; uniform vec2 uV;
 float livello(float s){ float y=.62; ${CADE.map(([p, e, h, l, d]) => `y+=(${f2(h)}*clamp((s-${f2(p)})/${f2(e - p)},0.,1.)+${f2(l)}*smoothstep(${f2(e - 9)},${f2(e)},s))*(1.-smoothstep(${f2(e)},${f2(e + d)},s));`).join(' ')} return y; }
 float vena(float s){ return uV.x*(3.5*sin((s-1236.)*.031+.3)+.7*sin((s-1236.)*.06+uV.y)); }
 float lavaA(float s,float u){ float b=smoothstep(${f2(A - 2)},${f2(A + 14)},s)*smoothstep(${f2(B + 4)},${f2(B - 10)},s)*smoothstep(14.,9.,abs(u)), y=livello(s)+b*(.15*sin(s*.165-uT*1.5+u*.25)+.09*sin(s*.37-uT*2.6-u*.42+1.3)+.05*sin(s*.8-uT*5.1+u*.9));
  for(int i=0;i<5;i++){ float x=(s-uR[i].x)/uR[i].z,q=(u-uR[i].y)/uR[i].z; y+=.55*exp(-1.4*((x+1.15)*(x+1.15)+.7*q*q))-.35*exp(-1.4*(.5*(x-1.5)*(x-1.5)+q*q)); } return y; }\n`;

// ---------- its skin ----------
// plates of cold lava, drawn once: how far one is from the nearest crack, which plate it is, which way its surface leans. It joins up with itself on all sides
const NT = 512, NC = 8, pelleU = { value: (() => { const t = new THREE.DataTexture(new Uint8Array([200, 128, 128, 128]), 1, 1); t.needsUpdate = true; return t; })() }; let pelle = false;
function* pelleFai() { if (pelle) return; pelle = true; const r = rng(2207), P = [], I = []; for (let i = 0; i < NC * NC; i++) { P.push(0.1 + 0.8 * r(), 0.1 + 0.8 * r()); I.push(r()); }
  const on = (x, y, k, f) => Math.sin(6.28319 * (x * k[0] + y * k[1]) / NC + f), A_ = new Float32Array(NT * NT), D = new Uint8Array(NT * NT * 4), m = NT - 1;
  for (let j = 0; j < NT; j++) { for (let i = 0; i < NT; i++) { let x = i / NT * NC, y = j / NT * NC; x += 0.16 * on(x, y, [1, 2], 1) + 0.10 * on(x, y, [3, -2], 4) + 0.05 * on(x, y, [-7, 5], 2); y += 0.16 * on(x, y, [2, -1], 3) + 0.10 * on(x, y, [-2, 3], 0) + 0.05 * on(x, y, [6, 7], 5); const gx = Math.floor(x), gy = Math.floor(y); let a = 9, b = 9, c = 0, ox = 0, oy = 0;
      for (let v = -1; v <= 1; v++) for (let u = -1; u <= 1; u++) { const k = ((gy + v) % NC + NC) % NC * NC + ((gx + u) % NC + NC) % NC, dx = gx + u + P[k * 2] - x, dy = gy + v + P[k * 2 + 1] - y, d = dx * dx + dy * dy; if (d < a) { b = a; a = d; c = k; ox = dx; oy = dy; } else if (d < b) b = d; }
      const f1 = Math.sqrt(a), cr = Math.sqrt(b) - f1, id = I[c], q = j * NT + i, rope = id > 0.55 ? 0.17 * Math.abs(Math.sin(13 * Math.hypot(ox + 1.5 * Math.cos(id * 50), oy + 0.9 * Math.sin(id * 50) + 0.8) + 1.2 * on(x, y, [2, 3], id * 9))) * Math.min(1, cr * 3) : 0.09 * (on(x, y, [17, 9], 0) * on(x, y, [-11, 19], 2)); // some of them wrinkled like a cloth that somebody pushes
      A_[q] = Math.min(1, cr * 4.2) * 0.75 + rope + 0.10 * id; D[q * 4] = Math.min(255, cr * 420); D[q * 4 + 1] = id * 255; } if (j % 40 === 39) yield; }
  for (let j = 0; j < NT; j++) for (let i = 0; i < NT; i++) { const q = (j * NT + i) * 4; D[q + 2] = clamp(128 + 300 * (A_[j * NT + (i + 1 & m)] - A_[j * NT + (i - 1 & m)]), 0, 255); D[q + 3] = clamp(128 + 300 * (A_[(j + 1 & m) * NT + i] - A_[(j - 1 & m) * NT + i]), 0, 255); } yield;
  const t = new THREE.DataTexture(D, NT, NT, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; pelleU.value = t; }
const uZ = { value: [0, 1, 2, 3, 4].map(() => new THREE.Vector4(-1e4, 0, 1, 0)) }; // the rafts: s, u, radius, how much they weigh on the lava
const fiumeM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.6, envMapIntensity: 0.8 }); fiumeM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uT: timeU, tNz: rumoreU, uR: { value: SC }, uV, uZ, uP: pelleU });
  sh.vertexShader = 'attribute vec2 aS; attribute vec3 aD; varying vec4 vL; varying vec2 vD;\n' + GLAVA + sh.vertexShader.replace('#include <beginnormal_vertex>', `float h0=lavaA(aS.x,aS.y),hs=(lavaA(aS.x+.7,aS.y)-h0)/.7,hu=(lavaA(aS.x,aS.y+.7)-h0)/.7; vec3 objectNormal=normalize(cross(vec3(aD.x,aD.y+hs,aD.z),vec3(aD.z,hu,-aD.x)));`)
    .replace('#include <begin_vertex>', 'vec3 transformed=position; transformed.y+=h0; vL=vec4(aS,vena(aS.x),hs); vD=aD.xz;');
  sh.fragmentShader = 'uniform float uT; uniform vec3 uR[5]; uniform vec4 uZ[5]; uniform sampler2D uP; varying vec4 vL; varying vec2 vD; float cRo,cH;\n' + NOISE + CALDO + sh.fragmentShader.replace('#include <color_fragment>', `
   float s=vL.x,u=vL.y,au=abs(u),x=u-vL.z,far=smoothstep(35.,140.,length(vViewPosition)),we=smoothstep(3.5,10.,au),n1=vn(vec2(u*.23,s*.11-uT*.9)),n2=vn(vec2(u*.31+7.,s*.17-uT*1.2));
   vec2 q=vec2(u,s)+(vec2(n1,n2)-.5)*1.4; vec4 k=mix(texture2D(uP,(q-vec2(0.,uT*11.))/12.8),texture2D(uP,(q*1.13+vec2(5.3,2.1)-vec2(0.,uT*5.5))/12.8),we);
   float te=smoothstep(.34,.76,vn(vec2(u*.13+3.,s*.045-uT*.42))*.62+n2*.38), ap=.05+.20*te, cr=mix(smoothstep(ap+.07,ap*.25,k.r),.10+.34*te,far), h=cr*(.56+.42*te);
   float fl=vn(vec2(x*1.5+n1,s*.085-uT*1.55))*.55+vn(vec2(x*3.7,s*.26-uT*4.1))*.45, sk=smoothstep(.58,.74,vn(vec2(x*1.2+9.,s*.16-uT*2.3))), bx=abs(x)+(vn(vec2(s*.21-uT*1.9,u*.5))-.5)*1.7;
   float ve=smoothstep(3.0,1.5,bx)*smoothstep(${f2(A + 2)},${f2(A + 16)},s)*smoothstep(${f2(B)},${f2(B - 14)},s), fa=${CADE.map(([, e, , , d]) => `smoothstep(${f2(e - 2.5)},${f2(e + 0.5)},s)*smoothstep(${f2(e + d + 7)},${f2(e + d - 1)},s)`).join('+')};
   h=mix(h,.76+(fl-.5)*1.05-.44*sk-.035*bx*bx,ve); h=mix(h,.66+(vn(vec2(u*1.9+n1,s*.11-uT*3.))*.6+vn(vec2(u*5.1,s*.31-uT*6.5))*.4-.5)*1.4,fa*.85); h=max(h,smoothstep(11.6,14.,au+n1)*(.45+.55*fl));
   for(int i=0;i<5;i++){ vec2 d=vec2(s,u)-uR[i].xy; float l=length(d)-uR[i].z; h=max(h,(exp(-max(l,0.)*1.9)*.9+.62*smoothstep(0.,2.,d.x)*exp(-max(d.x,0.)*.10)*smoothstep(uR[i].z*1.15+.04*d.x,.3,abs(d.y)+(n1-.5)))*(.62+.5*fl)); }
   for(int i=0;i<5;i++){ vec2 d=vec2(s-uZ[i].x,u-uZ[i].y); if(abs(d.y)>9.||d.x>7.||d.x<-60.) continue; float R=uZ[i].z,l=length(d)-R,b=max(-d.x,0.); h=max(h,uZ[i].w*max(exp(-max(l+.25,0.)*1.9)*(.52+.35*fl),exp(-b*.060)*step(d.x,0.)*smoothstep(R*(1.05+.02*b),R*.35,abs(d.y)+(n2-.5)*1.8)*(.46+.85*(fl-.5)))); }
   cH=clamp(h,0.,.96); float gr=vn(vec2(u*5.3,s*5.3-uT*40.))*(1.-far); diffuseColor.rgb=mix(vec3(.020,.017,.019),vec3(.092,.076,.072),k.g*.55+gr*.45); cRo=mix(.42,.80,gr*.7+k.g*.3);`).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(cRo,1.,smoothstep(.1,.5,cH));')
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n { vec2 g=(k.ba-.5)*1.5*(1.-far)*smoothstep(.5,.1,cH); normal=normalize(normal-mat3(viewMatrix)*(vec3(vD.x,0.,vD.y)*g.y+vec3(vD.y,0.,-vD.x)*g.x)); }')
    .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=caldo(cH)*smoothstep(.04,.34,cH)*(.80+.28*cH);'); }; fiumeM.customProgramCacheKey = () => 'fiumelava';
function nastro(passo, U) { const p = [], sD = [], d = [], ix = [], tp = {}, n = Math.round((B + 5 - A + 2) / passo), w = U.length; for (let i = 0; i <= n; i++) { const s = A - 2 + i * passo, y = roadY(s), sl = (roadY(s + 1) - roadY(s - 1)) / 2, h = pathAt(s, tp).h; for (const u of U) { const q = worldAt(s, u); p.push(q.x, y, q.z); sD.push(s, u); d.push(Math.sin(h), sl, Math.cos(h)); } if (i) for (let j = 0; j < w - 1; j++) { const k = (i - 1) * w + j; ix.push(k, k + w, k + 1, k + 1, k + w, k + w + 1); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(new Float32Array(p.length).map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(sD, 2)); g.setAttribute('aD', new THREE.Float32BufferAttribute(d, 3)); g.setIndex(ix); return g; }

// ---------- the columns of basalt: the banks, the two shores, the stacks, the rafts ----------
// a hexagon with a worn rim. Its top is at 0, its foot at -1
const colonnaG = (() => { const p = [], ix = [], q = [[0, 0], [0.86, 0], [1, -0.05], [1, -1]]; for (const [r, y] of q) for (let i = 0; i < 6; i++) { const a = i / 6 * 6.28319; p.push(Math.cos(a) * r, y, Math.sin(a) * r); } for (let j = 0; j < 3; j++) for (let i = 0; i < 6; i++) { const a = j * 6 + i, b = j * 6 + (i + 1) % 6; if (j) ix.push(a, b, a + 6); ix.push(b, b + 6, a + 6); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); const f = g.toNonIndexed(); f.computeVertexNormals(); return f; })();
// iA: a number of its own, how long it is, how far its top stands over the lava, how hot it still is
const pietraM = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.82 }); pietraM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uT: timeU, tNz: rumoreU }); sh.vertexShader = 'attribute vec4 iA; varying vec4 vI; varying vec3 vPo;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPo=position; vI=iA;');
  sh.fragmentShader = 'uniform float uT; varying vec4 vI; varying vec3 vPo;\n' + NOISE + CALDO + sh.fragmentShader.replace('#include <color_fragment>', `
   float su=step(-.06,vPo.y), y=vPo.y*vI.y, or=length(vPo.xz); vec2 q=mix(vec2(atan(vPo.z,vPo.x)*1.9+vI.x*31.,y*1.3),vPo.xz*1.5+vI.x*23.,su); float n=vn(q*1.5)*.6+vn(q*5.3)*.4, gi=(1.-su)*smoothstep(.10,.0,abs(fract(y*.55+vI.x*7.)-.5));
   diffuseColor.rgb=mix(vec3(.074,.066,.068),vec3(.205,.182,.172),n*.75+vI.x*.35)*(1.-.45*gi); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.31,.27,.235),su*smoothstep(.66,.86,or)*.5*n);`)
   .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
   { float h=vI.z+y, gi=exp(-max(h,0.)*2.3)*(1.-su)*.80+su*smoothstep(-.10,-.55,vI.z)*.62, w=vI.w*(.30+.95*n)+vI.w*su*smoothstep(.70,.86,or)*.25; totalEmissiveRadiance+=caldo(gi)*smoothstep(.06,.4,gi)*.95+caldo(w)*smoothstep(.12,.50,w)*.85; }`); }; pietraM.customProgramCacheKey = () => 'pietrafiume';
semeDi(98, () => [fiumeM, pietraM]);
const M1 = new THREE.Matrix4(), M2 = new THREE.Matrix4(), M3 = new THREE.Matrix4(), v1 = new THREE.Vector3(), p1 = {};
export const schiera = (L, D, n = L.length) => { const g = colonnaG.clone(); g.setAttribute('iA', new THREE.InstancedBufferAttribute(new Float32Array(D), 4)); const o = new THREE.InstancedMesh(g, pietraM, n); L.forEach((m, i) => o.setMatrixAt(i, m)); o.frustumCulled = false; o.userData.keep = o.userData.vivo = true; return o; };
// one of those that stay where they are: where it is, how high over the road its top is, how long and how wide it is
export const pianta = (L, D, s, u, y, h, R, rn) => { const w = worldAt(s, u); L.push(new THREE.Matrix4().makeRotationY(pathAt(s, p1).h + Math.floor(rn * 6) * Math.PI / 3).multiply(M2.makeScale(R * 0.965, h, R * 0.965)).setPosition(w.x, roadY(s) + y, w.z)); D.push(rn, h, s < A - 0.4 ? 2.5 : y - livello(s), 0); };
const rivaY = z => H0 * Math.pow(clamp(z / (A - DA), 0, 1), 1.5), spiaggiaY = z => lerp(0.45, H1, Math.pow(clamp(z / (C - B), 0, 1), 1.25));
function* piazza(L, D, s0, s1, y, h) { const R = 1.27, dx = R * 1.5, dz = R * 1.7321, r = rng(s0 | 0); let c = 0; for (let x = -14.6 + R; x < 14.6; x += dx, c++) for (let s = s0 + (c & 1) * dz / 2 + 0.3; s < s1 - 0.4; s += dz) pianta(L, D, s, x, y(s) - 0.03 * r(), h, R, r()); yield; }

// ---------- the rafts ----------
const G = 20, MU = 0.5, D0 = 0.5, FB = 0.80, K0 = G / D0, CS = 3.4, NZ = 5, NCOL = 22, RZ = 0.84; let F = null;
class Zattera { constructor(i) { this.i = i; this.sc = i ? 0.74 : 1; this.stato = 0; this.R = RZ * this.sc; this.H = [0, 0, 0, 0]; this.col = []; for (let j = 0; j < NCOL; j++) this.col.push({ x: 0, z: 0, l: new THREE.Matrix4(), rn: Math.random(), c: 0 }); this.ds = this.vd = this.u = this.vu = this.y = this.vy = this.f = this.vf = this.r = this.vr = this.g = this.vg = this.t = this.pv = this.pu = 0; this.caldo = 0; }
  // every raft has its own outline: two rings of columns, here and there one more or one less
  forma() { const P = []; for (let q = -3; q <= 3; q++) for (let k = -3; k <= 3; k++) { const d = (Math.abs(q) + Math.abs(k) + Math.abs(q + k)) / 2; if (d < 3) P.push([q, k, d + Math.random() * 0.5]); else if (d === 3 && Math.abs(1.5 * q) < 2) P.push([q, k, 2.6 + Math.random()]); } P.sort((a, b) => a[2] - b[2]); const n = 19 + Math.floor(Math.random() * 3);
    this.col.forEach((c, j) => { const p = P[j]; c.x = 1.5 * this.R * p[0]; c.z = 1.7321 * this.R * (p[1] + p[0] / 2); c.h = 1.25 + 0.5 * Math.random(); c.c = j < n ? 1 : 0; c.o = c.ov = c.giu = 0; c.al = 0.05 * (Math.random() - 0.5); c.l.makeRotationY(Math.floor(Math.random() * 6) * Math.PI / 3).multiply(M2.makeScale(this.R * 0.955, c.h * this.sc, this.R * 0.955)).setPosition(c.x, 0, c.z); }); this.n0 = this.n = n; }
  nasce(K, T, sotto) { this.forma(); this.stato = 1; this.ds = this.vd = 0; this.u = K.u; this.vu = 0; this.pu = K.u; this.pv = K.v; this.f = this.vf = this.r = this.vr = this.g = this.vg = 0; const h = lavaA(K.s, K.u, T); this.y = h + (sotto ? -2.0 : FB - MU * D0); this.vy = sotto ? 2 : 0; this.caldo = sotto ? 1 : 0.15; this.t = 0; this.aria = false; this.su = !sotto; this.H.fill(h); }
  // its top, over the road, at metre s and u across
  alto(s, u, sK) { return this.y + this.f * (s - sK - this.ds) + this.r * (u - this.u); }
  muovi(dt, T, K, E) { this.t += dt; const a = 2.2 * this.sc, I = 3 * this.sc * this.sc, acc = clamp((K.v - this.pv) / dt, -30, 30), ku = clamp((K.u - this.pu) / dt, -16, 16), lim = 1.75 * this.sc; this.pv = K.v; this.pu = K.u;
    this.vd += (-26 * this.ds - 7 * this.vd - 0.3 * acc) * dt; this.ds = clamp(this.ds + this.vd * dt, -1.1, 1.1); // it is left a little behind when the kart pushes, and slides ahead of it when it brakes
    this.vu += (26 * (K.u - this.u) + 6 * (ku - this.vu)) * dt; this.u += this.vu * dt; if (Math.abs(K.u - this.u) > lim) { this.u = K.u - Math.sign(K.u - this.u) * lim; this.vu = ku; }
    this.vg += (20 * (K.g * 0.75 + 0.02 * this.vu - this.g) - 4.5 * this.vg) * dt; this.g += this.vg * dt; // and in a drift it swings round late
    const S = K.s + this.ds, su = this.su = !K.aria, ex = K.u - this.u, W = [[a, 0], [-a, 0], [0, a], [0, -a]], O = this.H, N = W.map(([z, x]) => lavaA(S + z, this.u + x, T)), n = Math.max(1, Math.ceil(dt * 120)), q = dt / n; let bagna = 0;
    if (su && this.ariaK && K.vy < -2) { const c = MU * 0.8 * (K.vy - this.vy); if (c < 0) { this.vy += c; E?.posa(this, K, clamp(-K.vy / 12, 0.3, 1.2)); } } this.ariaK = !su; // the kart comes down on it
    for (let j = 0; j < n; j++) { let ay = -G, tf = 0, tr = 0; bagna = 0; for (let i = 0; i < 4; i++) { const [z, x] = W[i], w = lerp(O[i], N[i], (j + 1) / n), vw = clamp((N[i] - O[i]) / dt, -9, 9), d = clamp(w + FB + D0 - (this.y + this.f * z + this.r * x), 0, 1.3); if (d > 0) { const p = Math.max(-5, K0 * d - CS * (this.vy + this.vf * z + this.vr * x - vw)) / 4; ay += p; tf += p * z; tr += p * x; bagna += d; } }
      if (su) { ay -= MU * G; tf -= MU * G * -this.ds; tr -= MU * G * ex * 1.25; } this.vy += ay * q; this.vf += (tf / I - 1.3 * this.vf) * q; this.vr += (tr / I - 1.3 * this.vr) * q; this.y += this.vy * q; this.f = clamp(this.f + this.vf * q, -0.26, 0.26); this.r = clamp(this.r + this.vr * q, -0.25, 0.25); }
    const h = (N[0] + N[1] + N[2] + N[3]) / 4; this.H = N; this.h = h; if (this.y < h + 0.05 && this.t > 0.5) { this.y = h + 0.05; if (this.vy < 0) this.vy *= 0.5; } // (never with the wheels in the lava)
    if (su && this.t > 0.5) { const b = lavaA(K.s, K.u, T) + 0.08 - (this.y - this.f * this.ds + this.r * ex - 0.9 * Math.abs(this.r)); if (b > 0) { this.y += b; if (this.vy < 0) this.vy *= 0.5; this.vr *= 0.9; } }
    if (!bagna) this.aria = true; else if (this.aria) { this.aria = false; if (this.vy < -2.5) E?.tuffo(this, K, clamp(-this.vy / 9, 0.3, 1.2)); } if (this.t < 0.02 + dt && this.caldo > 0.9) E?.nasce(this, K); this.caldo = Math.max(0, this.caldo - dt * (this.caldo > 0.5 ? 0.55 : 0.30)); }
  // it loses n columns, those nearest to (z, x) of its own surface
  perde(n, z, x, K, forza = 1) { const L = this.col.filter(c => c.c === 1).sort((p, q) => Math.hypot(p.x - x, p.z - z) - Math.hypot(q.x - x, q.z - z)).slice(0, Math.min(n, this.n - 7)); for (const c of L) { this.stacca(c, K, forza, x); this.n--; } return L.length; }
  stacca(c, K, forza, x = 0) { c.c = 2; c.s = K.s + this.ds + c.z; c.u = this.u + c.x; c.y = this.y + this.f * c.z + this.r * c.x; c.vs = K.v * (0.55 + 0.35 * Math.random()); c.vu = (c.x * 1.6 + (Math.random() - 0.5) * 5) * forza; c.vy = this.vy + (3 + 5 * Math.random()) * forza; c.ax = [Math.random() - 0.5, Math.random() - 0.5, Math.random() - 0.5]; c.an = 0; c.va = (2 + 5 * Math.random()) * forza; c.t = 0; } }

// what has come off: it flies, falls, sinks into the lava or rolls on the shore
function cadono(Z, dt, T) { for (const c of Z.col) { if (c.c !== 2) continue; c.t += dt; c.vy -= 19 * dt; c.s += c.vs * dt; c.u += c.vu * dt; c.y += c.vy * dt; c.an += c.va * dt; const fuori = c.s > B - 1, g = fuori ? (c.s < C ? spiaggiaY(c.s - B) : 0) + 0.45 * Z.sc : lavaA(c.s, c.u, T);
  if (fuori) { if (c.y < g) { c.y = g; if (c.vy < 0) c.vy *= -0.30; const k = Math.exp(-dt * 2.6); c.vs *= k; c.vu *= k; c.va *= k; } if (c.t > 1.5) { c.y = g - (c.t - 1.5) * 2.2; if (c.t > 2.1) c.c = 0; } } else if (c.y < g - 0.1) { c.vy = Math.max(c.vy, -1.4); c.vs = lerp(c.vs, 9, 1 - Math.exp(-dt * 5)); c.vu *= Math.exp(-dt * 4); c.va *= Math.exp(-dt * 3); if (c.y < g - 1.3) c.c = 0; } } }

// ---------- what is thrown up when a slab falls back into the lava ----------
const NS = 4, ND = isMobile ? 26 : 36, uB = { value: Array.from({ length: NS }, () => new THREE.Vector4(0, -99, 0, -99)) }, uW = { value: Array.from({ length: NS }, () => new THREE.Vector4(0, 0, 1, 1)) };
const spruzziM = new THREE.ShaderMaterial({ uniforms: { uT: timeU, uB, uW }, vertexShader: `attribute vec4 aP; attribute float aB; uniform float uT; uniform vec4 uB[${NS}],uW[${NS}]; varying float vK; varying vec3 vN,vV; void main(){ vec4 b=uB[int(aB+.5)],w=uW[int(aB+.5)]; float t=uT-b.w, f=w.z, D=(2.*aP.z*f)/18.+.12; vec3 d=vec3(cos(aP.x),0.,sin(aP.x)), v=d*aP.y*f+vec3(w.x,(aP.z*f-18.*t),w.y), c=b.xyz+d*w.w*.95+vec3(w.x,0.,w.y)*t+d*aP.y*f*t+vec3(0.,aP.z*f*t-9.*t*t,0.); vec3 y=normalize(v-vec3(w.x,0.,w.y)*.7),x=normalize(cross(y,vec3(.31,.17,.93))),k=cross(x,y); float s=aP.w*sqrt(f)*step(0.,t)*smoothstep(D,D*.55,t); vec3 p=position*s; p=x*p.x+y*p.y*(1.05+.022*length(v))+k*p.z; vK=t/D; vec4 m=viewMatrix*vec4(c+p,1.); vN=mat3(viewMatrix)*(x*position.x+y*position.y*.5+k*position.z); vV=-m.xyz; gl_Position=projectionMatrix*m; }`,
  fragmentShader: 'varying float vK; varying vec3 vN,vV;\n' + CALDO + 'void main(){ float f=max(0.,dot(normalize(vN),normalize(vV))); gl_FragColor=vec4(caldo(.74-.46*vK+.10*f)*(.58+.55*f*f),1.);\n#include <colorspace_fragment>\n}' }); semeDi(98, () => [spruzziM]);
const spruzziG = (() => { const b = new THREE.IcosahedronGeometry(1, 1), g = new THREE.InstancedBufferGeometry(), P = [], I = [], r = rng(77); for (const k in b.attributes) g.setAttribute(k, b.attributes[k]); for (let j = 0; j < NS; j++) for (let i = 0; i < ND; i++) { const q = r(); P.push((i + r()) / ND * 6.283, 1.6 + 4.6 * q, 3.2 + 6.2 * r(), 0.05 + 0.24 * r() * r() * r() + 0.04 * (1 - q)); I.push(j); } g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(P), 4)); g.setAttribute('aB', new THREE.InstancedBufferAttribute(new Float32Array(I), 1)); g.instanceCount = NS * ND; return g; })(); let sB = 0;
function spruzza(Z, K, k) { const i = sB++ % NS, S = K.s + Z.ds, w = worldAt(S, Z.u), h = pathAt(S, p1).h; uB.value[i].set(w.x, roadY(S) + (Z.h ?? livello(S)) + 0.1, w.z, timeU.value); uW.value[i].set(Math.sin(h) * K.v * 0.62, Math.cos(h) * K.v * 0.62, k, 3.1 * Z.sc); }

// ---------- the whole scene, a piece at a time ----------
aggiungi('fiume', C - DA, function* (grp, items, s0, v, x) { const X = F = { G: new THREE.Group(), Z: Array.from({ length: NZ }, (_, i) => new Zattera(i)), K: Array.from({ length: NZ }, () => ({ s: -1e9, u: 0, v: 0, g: 0, y: 0, vy: 0, aria: true })), preso: new Set(), n: 0, tv: 0, dentro: 0, tot: 0, corr: 0, caduta: 0, ps: -1e9, finito: false }; X.G.userData.vivo = X.G.userData.keep = true;
  // drawn by lot: on which side it winds, and where the stacks stand: always beside the vein, never on it
  uV.value.set(Math.random() < 0.5 ? 1 : -1, Math.random() * 6.28); [[1282, 1.9], [1336, 2.2], [1363, 1.8], [1421, 2.3], [1446, 2.0]].forEach(([s, r], i) => { s += (Math.random() - 0.5) * 8; const c = vena(s); let sd = Math.random() < 0.72 ? -Math.sign(c) : Math.sign(c); if (Math.abs(c + sd * (r + 3.7)) > 9.4) sd = -sd; SC[i].set(s, c + sd * (r + 3.3 + Math.random() * 0.8), r); });
  const U = [-15, -13, -10.5, -8, -5.5, -3, -1, 1, 3, 5.5, 8, 10.5, 13, 15], m = new THREE.Mesh(nastro(isMobile ? 1.7 : 1.3, U), fiumeM); m.frustumCulled = false; m.receiveShadow = true; m.userData.keep = m.userData.vivo = true; X.G.add(m); yield; yield* pelleFai();
  const L = [], D = [], r = rng(61); yield* piazza(L, D, DA, A, s => rivaY(s - DA), 4.5); yield* piazza(L, D, B + 1, C, s => spiaggiaY(s - B), 3.4);
  // the banks: two or three files of columns, now low and now heaped up in towers
  { const R = isMobile ? 1.22 : 1.06, n = isMobile ? 2 : 3, dz = R * 1.7321; for (let i = 0; DA + 4 + i * dz < C - 2; i++) { const s = DA + 4 + i * dz; for (const sd of [-1, 1]) for (let k = 0; k < n; k++) { const q = s + (k & 1) * dz / 2, u = sd * (13.9 + k * R * 1.5), t = sstep(0.56, 0.86, vnoise(q * 0.06, sd * 5 + 2)), y = Math.max(livello(q), q < A ? rivaY(q - DA) : 0) + 0.25 + 0.30 * k + 1.1 * vnoise(q * 0.21, sd * 3 + k * 7) + t * (1.2 + 3.1 * r()) * (k ? 1 : 0.35) + 0.35 * r(); pianta(L, D, q, u, y, y + 1.6, R, r()); } if (i % 24 === 23) yield; } }
  // the stacks
  for (const Q of SC) { const R = 0.86, hm = 2.1 + 1.6 * r(); for (let q = -2; q <= 2; q++) for (let k = -2; k <= 2; k++) { const px = 1.5 * R * q, pz = 1.7321 * R * (k + q / 2), d = Math.hypot(px, pz) / Q.z; if (d > 0.95) continue; const s = Q.x + pz, y = livello(s) + hm * (1.15 - 0.75 * d * d) * (0.72 + 0.5 * r()); pianta(L, D, s, Q.y + px, y, y + 1.2, R, r()); } }
  const fermi = schiera(L, D); fermi.receiveShadow = true; fermi.castShadow = !isMobile; X.G.add(fermi); yield;
  const z = X.zat = schiera([], new Array(NZ * NCOL * 4).fill(0), NZ * NCOL); z.castShadow = z.receiveShadow = true; z.userData.subito = true; z.instanceMatrix.setUsage(THREE.DynamicDrawUsage); z.geometry.attributes.iA.setUsage(THREE.DynamicDrawUsage); for (let i = 0; i < NZ * NCOL; i++) z.setMatrixAt(i, M1.makeScale(0, 0, 0)); X.G.add(z);
  const sp = new THREE.Mesh(spruzziG, spruzziM); sp.frustumCulled = false; sp.userData.keep = sp.userData.vivo = sp.userData.subito = true; X.G.add(sp); grp.add(X.G); yield;
  // what carries the karts: the shore that throws them, the rafts, the beach that throws them again
  const su = { kind: 'ramp', u: 0, W: 31, viva: true, oltre: 330, vola: () => {} };
  items.push({ ...su, tipo: 'riva', s: DA, L: A - DA, H: H0, salto: 0.95, prof: z => rivaY(z) }, { ...su, tipo: 'fiume', s: A, L: B - A, H: 1, used: true, salto: 0.01, prof: (z, T, q = 0) => sopra(A + z, q) }, { ...su, tipo: 'approdo', s: B, L: C - B, H: H1, salto: 1.15, prof: z => spiaggiaY(z) });
  // the ears lead along the vein, and over the falls
  const spiga = (s, h) => { if (s > B - 8) return; const u = vena(s), q = worldAt(s, u), m = x.makeMillet(); m.position.set(q.x, roadY(s) + h, q.z); grp.add(m); items.push({ kind: 'millet', m, s, u, air: h }); };
  for (const s of [1262, 1272, 1282, 1292, 1334, 1344, 1354, 1364, 1420, 1430, 1440, 1450]) spiga(s, livello(s) + 1.45); CADE.forEach(([, e, , , , v0], i) => { for (const t of i ? [0.28, 0.5, 0.72] : [0.3, 0.55]) spiga(e + 44 * t, livello(e - 0.5) + 1.5 + v0 * t - 11 * t * t); }); });

// how high the raft stands under whoever is at (s, u); where there is none, the lava
function sopra(s, u) { if (!F) return 0.6; let m = 1e9, o = null; for (let i = 0; i < NZ; i++) { const Z = F.Z[i], K = F.K[i]; if (Z.stato !== 1) continue; const d = Math.hypot(K.s + Z.ds - s, (Z.u - u) * 1.2) / Z.sc; if (d < m) { m = d; o = Z; o.sK = K.s; } } return o && m < 5.2 ? o.alto(s, u, o.sK) + 0.03 : Math.max(0.4, livello(s) - 0.5); }
const vale = () => F && F.G.parent?.parent, qui = s => s > A - 1 && s < B;
export const fiumeQuota = (s, u) => vale() && s > DA && s < C ? s < A ? rivaY(s - DA) : s > B ? spiaggiaY(s - B) : livello(s) + 0.1 : 0; // (for what rolls or flies low over it)
export const fiumeSu = () => vale() && F.Z[0].stato === 1 ? 1 : 0; // the player is on a raft
export const fiumePiega = i => vale() && F.Z[i].stato === 1 && F.Z[i].su ? Math.atan(F.Z[i].r) : 0; // how much it leans, and the kart with it
export const fiumeCorre = () => vale() ? 8 * F.corr : 0;
// the rivals: along the vein, each on its own side of it, and round the stacks
export function fiumeVerso(s, k, tu) { if (!vale() || s < A - 30 || s > B - 6) return null; let v = vena(s + 9) + (k % 3 - 1) * 1.7 * (k & 1 ? 1 : -1); for (const R of SC) { const d = R.x - s; if (d > -5 && d < 46 && Math.abs(v - R.y) < R.z + 2.5) v = R.y + (v >= R.y ? 1 : -1) * (R.z + 2.5); } return clamp(v, -9, 9); }
export const fiumeBot = s => vale() && s > A && s < B ? 4 : 0;

// E: what one hears and feels (game.js). First the rafts move, then (fiumePosa) they are drawn where the karts are
export function fiumeTick(dt, T, st, bots, corre, E) { if (!vale()) { if (F?.nato) F = null; /* (only when its stretch of road has gone, never while it is still being built) */ return; } const X = F, s = st.s; X.nato = true; if (dt <= 0 || s < DA - 340 || s > C + 260) return; T = timeU.value; /* (the same clock as the card's) */
  for (let i = 0; i < NZ; i++) { const K = X.K[i], Z = X.Z[i], b = i ? bots[i - 1] : null; if (b && !b.on || i && !b) { Z.stato = 0; continue; } if (b) { const y = b.hy || 0; K.vy = (y - K.y) / dt; K.s = b.s; K.u = b.u; K.v = b.v; K.g = 0; K.aria = !(b.ryP !== undefined && y <= b.ryP + 0.06); K.y = y; } else { K.s = s; K.u = st.u; K.v = st.v; K.g = st.slip || 0; K.aria = !!(st.air || st.glide); if (st.air) K.vy = st.hopV; K.y = st.hopY + st.rampY; }
    if (Z.stato !== 1 && K.s > A + 0.5 && K.s < B - 6) { Z.nasce(K, T, K.s < A + 34); if (!i && K.s > A + 34) for (const R of SC) if (Math.abs(R.x - K.s) < 14) X.preso.add(R); } else if (Z.stato === 1 && (K.s >= B - 1.5 || K.s < A - 20)) { if (K.s >= B - 1.5) { Z.stato = 3; Z.t = 0; for (const c of Z.col) if (c.c === 1) { Z.stacca(c, K, 1.1); c.vs = K.v * (0.25 + 0.55 * Math.random()); c.vy = 3 + 7 * Math.random(); c.vu = Math.sign(c.x + (Math.random() - 0.5) * 0.6) * (4 + 9 * Math.random()); } if (Math.abs(K.s - s) < 130) E.sfascia(i, K, Math.abs(K.s - s)); } else Z.stato = 0; }
    if (Z.stato === 1) Z.muovi(dt, T, K, !i ? { posa: (z, k, f) => { spruzza(z, k, f); E.posa(f); }, tuffo: (z, k, f) => { spruzza(z, k, f); E.tuffo(f); }, nasce: (z, k) => { spruzza(z, k, 0.8); E.nasce(); } } : Math.abs(K.s - s) < 90 ? { posa() {}, tuffo: spruzza, nasce: (z, k) => spruzza(z, k, 0.7) } : null); else if (Z.stato === 3) { Z.t += dt; if (Z.t > 7) Z.stato = 0; }
    if (Z.stato) cadono(Z, dt, T); }
  if (corre) gioca(dt, T, st, E); X.ps = s; }

// what the player can do there
function gioca(dt, T, st, E) { const X = F, s = st.s, Z = X.Z[0], K = X.K[0]; if (!qui(s)) { X.corr = Math.max(0, X.corr - dt * 2); if (s > B && !X.finito && X.ps > A && X.ps < B + 30 && Z.n0) { X.finito = true; E.fine(X.tot > 2 ? X.dentro / X.tot : 0, Z.n === Z.n0); } return; }
  // the vein
  const c = vena(s), dentro = s > A + 12 && Math.abs(st.u - c) < 2.5; if (s > A + 12) { X.tot += dt; if (dentro) X.dentro += dt; } X.corr = clamp(X.corr + (dentro ? 2.6 : -1.6) * dt, 0, 1); if (dentro) { X.fuori = 0; X.tv += dt; if (X.tv > 0.62) { X.tv -= 0.62; E.vena(++X.n); } } else { X.fuori = (X.fuori || 0) + dt; if (X.fuori > 0.45) { X.n = 0; X.tv = 0.25; } }
  // the falls
  for (let i = 0; i < 3; i++) { const e = CADE[i][1]; if (X.ps < e && s >= e && s - X.ps < 12 && !st.air) E.cade(i, CADE[i][5] + Math.max(0, Z.vy) * 0.35); }
  // the stacks: whoever runs into one leaves a piece of the raft there
  for (const R of SC) { const d = s - R.x, x = st.u - R.y; if (X.preso.has(R) || Math.abs(d) > R.z + 2.4 || st.hopY > 3.4) continue; if (Math.abs(x) < R.z + 1.9) { X.preso.add(R); const v = Math.sign(x) || 1; Z.vr += -v * 1.4; Z.vf -= 0.9; Z.vu += v * 7; const n = Z.perde(4, 2, -v * 2.6, K, 1.2); E.urto(v, n); spruzza(Z, K, 0.9); } else if (d > 0 && Math.abs(x) < R.z + 3.1) { X.preso.add(R); E.sfiora(); } }
  const l = LARGO; if (Math.abs(st.u) > l) { st.u += (Math.sign(st.u) * l - st.u) * (1 - Math.exp(-dt * 9)); E.striscia(dt); } }

// where everything is, once the karts have moved
export function fiumePosa(dt, T, st, bots) { if (!vale()) return; const X = F, s = st.s, z = X.zat, on = s > DA - 330 && s < C + 200; let n = 0; if (on) for (let i = 0; i < NZ; i++) { const Z = X.Z[i], K = X.K[i], b = i ? bots[i - 1] : st; if (Z.stato && b) { if (Z.stato === 1) { K.s = b.s; K.u = b.u; } n++; } }
  for (let i = 0; i < NZ; i++) uZ.value[i].w = 0; if (!n && !X.era) return; X.era = n > 0; /* (once more when the last one is gone) */ const A_ = z.geometry.attributes.iA.array;
  for (let i = 0; i < NZ; i++) { const Z = X.Z[i], K = X.K[i], S = K.s + Z.ds; if (Z.stato === 1) { uZ.value[i].set(S, Z.u, 3.2 * Z.sc, Z.aria ? 0.25 : sstep(0, 0.35, Z.t)); pathAt(S, p1); const w = worldAt(S, Z.u); M1.makeRotationY(p1.h).multiply(M2.makeRotationX(-Math.atan((roadY(S + 1.5) - roadY(S - 1.5)) / 3 + Z.f))).multiply(M2.makeRotationZ(Math.atan(Z.r))).multiply(M2.makeRotationY(Z.g)).setPosition(w.x, roadY(S) + Z.y, w.z); }
    const cg = Math.cos(Z.g), sg = Math.sin(Z.g); for (let j = 0; j < NCOL; j++) { const c = Z.col[j], q = i * NCOL + j; let a = 0;
      if (Z.stato === 1 && c.c === 1) { // the columns under the wheels give way a little; where another raft is nearer than this one, they stay below
        const rx = c.x * cg + c.z * sg, rz = c.z * cg - c.x * sg; let p = 0; if (Z.su) for (const [wx, wz] of RUOTE) { const dx = rx - (K.u - Z.u) - wx * Z.sc, dz = rz + Z.ds - wz * Z.sc; p += Math.exp(-(dx * dx + dz * dz) / (0.55 * Z.sc * Z.sc)); } let giu = -0.075 * Math.min(1, p); for (let k = 0; k < NZ; k++) if (k !== i && X.Z[k].stato === 1) { const Y = X.Z[k], ds = X.K[k].s + Y.ds - S, du = Y.u - Z.u; if (Math.abs(ds) < 8 && Math.abs(du) < 8) { const o = (Math.hypot(rx - du, rz - ds) / Y.sc) - Math.hypot(rx, rz) / Z.sc; if (o < 0) giu = -1.6; } }
        c.o += (giu - c.o) * (1 - Math.exp(-dt * (giu < -1 ? 6 : 20))); const y = c.o + c.al; M3.copy(c.l); M3.elements[13] = y; M3.premultiply(M1); a = 1; A_[q * 4 + 2] = Z.y + Z.f * rz + Z.r * rx + y - (Z.h ?? 0); A_[q * 4 + 3] = Z.caldo; }
      else if (Z.stato && c.c === 2) { const w = worldAt(c.s, c.u), lv = c.s < B - 1 ? livello(c.s) : -9; M3.makeRotationAxis(v1.set(...c.ax).normalize(), c.an).multiply(M2.copy(c.l).setPosition(0, 0.5 * c.h * Z.sc, 0)); M3.elements[12] += w.x; M3.elements[13] += roadY(c.s) + c.y - 0.5 * c.h * Z.sc; M3.elements[14] += w.z; a = 1; A_[q * 4 + 2] = c.y - lv; A_[q * 4 + 3] = Math.max(Z.caldo, c.s < B - 1 ? sstep(0.5, -0.8, c.y - lv) : 0.35 * Math.max(0, 1 - c.t)); }
      if (!a) M3.makeScale(0, 0, 0); else { A_[q * 4] = c.rn; A_[q * 4 + 1] = c.h * Z.sc; } z.setMatrixAt(q, M3); } }
  z.instanceMatrix.needsUpdate = z.geometry.attributes.iA.needsUpdate = true; }
const RUOTE = [[0.95, 1.25], [-0.95, 1.25], [0.95, -1.2], [-0.95, -1.2], [-1.75, -0.2]];
export const fiumeStato = () => F && { Z: F.Z.map((z, i) => ({ st: z.stato, s: +(F.K[i].s + z.ds).toFixed(1), u: +z.u.toFixed(2), y: +z.y.toFixed(2), h: +(z.h || 0).toFixed(2), f: +z.f.toFixed(3), r: +z.r.toFixed(3), n: z.n, aria: z.aria, su: z.su })), corr: F.corr, n: F.n, vena, SC, preso: F.preso.size, dentro: F.dentro, tot: F.tot };
