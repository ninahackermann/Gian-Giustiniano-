// What lives in the villa ("Cena con delitto"): it is a course to be driven, nobody has to find out anything; but the house is full. The suspects wait in the hall, the table is full of guests, a night train runs
// behind the windows of the dining room and everything shakes for three seconds, then a flash, the candles go out, a scream, and when the light comes back the Count has his beak in the soup.
// Each room gets its people when it arrives (vitaStanza), and vitaTick moves them: they look at the karts, raise their glasses, jump when somebody passes too close.
import * as THREE from 'three';
import { CU } from './villa_casa.js';
import { Gente, genteLoad, guarda, quantoBuio } from './villa_gente.js';
import { sstep, lerp, clamp, project, roadY, worldAt } from './core.js';
import { rumore } from './rumori.js';
const PI = Math.PI, ROSSO = [0.86, 0.20, 0.24], BLU = [0.24, 0.42, 0.80], VERDE = [0.28, 0.62, 0.44], VIOLA = [0.56, 0.30, 0.70], ORO = [0.92, 0.70, 0.28], ROSA = [0.95, 0.56, 0.66], AVORIO = [0.95, 0.90, 0.80], ACQUA = [0.36, 0.74, 0.78];
const P = (t, x, y, z, h, k = 40, o = {}) => ({ t, x, y, z, h, k, ...o });
// ---------- who is where. h: 0 looks towards +z, PI/2 towards +x ----------
const A_TAVOLA = [ // the seats, two by two along the table: [left of the karts, right of the karts]
  ['dama', 'signore'], ['signore', 'dama'], ['', 'capitano'], ['pittrice', 'signore'], ['dama', ''], ['signore', 'dama'], ['mago', 'signore'], ['', 'dama'], ['dama', 'signore'], ['signore', ''], ['cantante', 'dama'], ['dama', 'signore'], ['signore', 'giardiniera'], ['', 'dama'], ['conte', 'signore'], ['dama', 'dama'], ['signore', ''], ['dama', 'signore']];
const TINTE = [ROSSO, BLU, VERDE, ORO, VIOLA, ACQUA, ROSA, AVORIO];
const CHI = {
  salone: () => [P('maggiordomo', 20, 80, 250, PI + 0.35, 40, { fa: 'inchino' }), P('mago', -38, 80, 416, PI - 0.10), P('pittrice', -19, 80, 421, PI - 0.04), P('cantante', 0, 80, 418, PI, 42, { fa: 'canta' }), P('capitano', 19, 80, 421, PI + 0.04), P('giardiniera', 38, 80, 416, PI + 0.10), P('dama', -24, 80, 286, PI - 0.5, 38, { c: ACQUA }), P('signore', -26, 80, 302, PI - 0.9, 40, { c: ACQUA }), P('maggiordomo', -157, 80, 412, PI / 2 + 0.35, 40, { fa: 'inchino' }), P('maggiordomo', -157, 80, 350, PI / 2 - 0.35, 40, { fa: 'inchino' })],
  sala: X => { const L = [], Q = X.h.dati?.posti || []; A_TAVOLA.forEach((c, j) => c.forEach((t, i) => { const q = Q[j * 2 + i]; if (!t || !q) return; const e = q[3]; L.push(P(t, q[0] + e * (t === 'conte' ? 4.5 : 0.6), q[1], q[2], -e * (PI / 2 + 0.62), 33 + 3 * ((j * 0.618 + i * 0.4) % 1), { c: TINTE[(j * 3 + i * 5) % 8], fa: t === 'conte' ? 'conte' : 'tavola', senza: true })); })); L.push(P('maggiordomo', -236, 80, 470, PI, 42, { fa: 'inchino' }), P('maggiordomo', -308, 80, 600, PI / 2 + 0.7, 42)); return L; },
  cucina: () => [P('cuoco', 66, 88, 902, -PI / 2 - 0.15, 46, { fa: 'cuoco' }), P('giardiniera', -66, 86, 958, PI + 0.6, 44)],
  cantina: () => [P('mago', 452, 8, 1071, -PI / 2 - 0.5, 36, { fa: 'trama', con: 1 }), P('capitano', 462, 8, 1086, -PI / 2 + 0.2, 36, { fa: 'trama', con: -1 })],
  passaggio: () => [],
  biblioteca: () => [P('detective', 334, 80, 672, 0.35, 40, { fa: 'cerca' }), P('signore', 372, 80, 628, 0.4, 38, { c: VERDE }), P('dama', 333, 80, 560, 0.2, 38, { c: VIOLA }), P('baffi', 371, 80, 520, 0.1, 40, { fa: 'pensa' })],
  soffitta: () => [[262, 98], [212, 34], [176, 100], [128, 36], [96, 92], [300, 104]].map(([x, z], i) => P('fantasma', x, 186, z, PI / 2 + (z > 65 ? 0.5 : -0.5) + 0.4, 40 + 6 * (i % 3), { fa: 'fantasma' })),
  salone2: () => [P('dama', -30, 80, 392, -0.3, 38, { c: ROSSO }), P('signore', 30, 80, 392, 0.3, 40, { c: BLU }), P('maggiordomo', -22, 80, 424, PI, 40), P('maggiordomo', 22, 80, 424, PI, 40)],
  ballo: () => { const L = [], T = ['dama', 'signore', 'pittrice', 'dama', 'capitano', 'signore', 'mago', 'dama', 'giardiniera', 'signore', 'dama', 'maggiordomo', 'signore', 'dama', 'cantante', 'signore', 'dama', 'signore']; for (let i = 0; i < 9; i++) for (const e of [-1, 1]) L.push(P(T[(i * 2 + (e > 0 ? 1 : 0)) % T.length], e * 23 - 1, 80, 481 + 38 * i, e > 0 ? -PI / 2 - 0.75 : PI / 2 + 0.75, 38, { c: TINTE[(i * 3 + (e > 0 ? 4 : 0)) % 8], fa: 'applaude' }));
    for (const [x, z, c] of [[-42, 508, ROSSO], [40, 566, ORO], [-41, 622, BLU], [40, 700, ROSA], [-42, 736, VERDE]]) L.push(P('signore', x, 80, z, 0, 38, { c, fa: 'valzer', gx: x, gz: z, lato: 1 }), P('dama', x, 80, z, 0, 37, { c, fa: 'valzer', gx: x, gz: z, lato: -1 }));
    L.push(P('conte', -21, 80, 846, PI - 0.25, 42, { fa: 'sveglio' }), P('detective', -27, 80, 872, PI - 0.4, 42, { fa: 'applaude' }), P('baffi', -21, 80, 898, PI - 0.45, 42, { fa: 'applaude' })); return L; } };
// ---------- what goes on: the train, the three seconds, the dark ----------
const E = { terr: -1, treno: -1, buio: -1, urlo: 0, cadde: 0, luce: 1, brivido: 0, T: 0, scossa: 0, sx: 0, sy: 0, sr: 0 }; export const scossa = () => E;
const S0 = { treno: 452, terr: 500, buio: 726 }; let G = {}, lamp = null, treno = null;
export const vitaLoad = () => genteLoad();
export function vitaVia() { G = {}; lamp = null; treno = null; Object.assign(E, { terr: -1, treno: -1, buio: -1, urlo: 0, cadde: 0, luce: 1, brivido: 0, scossa: 0, sx: 0, sy: 0, sr: 0 }); quantoBuio(0); CU.uW.value = 1; }
export function vitaStanza(id, giro, X) { const k = id === 'salone' && giro ? 'salone2' : id; if (!CHI[k]) return; try { const L = CHI[k](X); if (L.length) { for (const p of L) { p.s = 0; p.x0 = p.x; p.z0 = p.z; p.y0 = p.y; p.h0 = p.h; const q = project(p.x, p.z, X.s); p.s = q ? q.s : X.s; } const g = new Gente(L); X.G.add(g.G); G[k] = g; g.X = X; } if (id === 'sala') { lampadari(X); trenoDi(X); } } catch (e) { console.warn('Villa vita', k, e); } }
export function vitaToglie(id, giro) { delete G[id === 'salone' && giro ? 'salone2' : id]; if (id === 'sala') lamp = treno = null; }
// the chandeliers of the dining room hang from the ceiling: when the house shakes each one swings on its hook, with the flames of its candles
const M = new THREE.Matrix4(), M2 = new THREE.Matrix4(), V = new THREE.Vector3(), R = new THREE.Euler();
function lampadari(X) { const I = X.rip.lampadario || [], D = X.h.dati?.lampadari || []; if (!I.length) return; const Y = X.h.box[4], n = I[0].count, base = I.map(m => Array.from({ length: n }, (_, i) => { const q = new THREE.Matrix4(); m.getMatrixAt(i, q); return q; })), perni = base[0].map(q => new THREE.Vector3().setFromMatrixPosition(q).setY(Y)); const al = X.al?.geometry.attributes.position, F = []; if (al) { const a = al.array.slice(); for (let i = 0; i < al.count; i++) for (let j = 0; j < n; j++) if (Math.hypot(a[i * 3] - perni[j].x, a[i * 3 + 2] - perni[j].z) < 17 && a[i * 3 + 1] > 112) F.push([i, j, a[i * 3], a[i * 3 + 1], a[i * 3 + 2]]); } lamp = { I, base, perni, n, al, F, a: Array(n).fill(0), b: Array(n).fill(0), w: Array(n).fill(0), u: Array(n).fill(0), fermo: true }; }
function dondola(dt, forza, T) { const L = lamp; if (!L) return; let moto = forza > 0; for (let j = 0; j < L.n; j++) { const f = 2.3 + 0.25 * ((j * 0.618) % 1); L.w[j] += (-f * f * L.a[j] - 0.34 * L.w[j] + forza * 2.6 * Math.sin(T * f * 1.02 + j * 1.9)) * dt; L.a[j] += L.w[j] * dt; L.u[j] += (-f * f * L.b[j] - 0.34 * L.u[j] + forza * 1.5 * Math.sin(T * f * 0.97 + j * 2.7 + 1)) * dt; L.b[j] += L.u[j] * dt; if (Math.abs(L.a[j]) + Math.abs(L.b[j]) + Math.abs(L.w[j]) > 0.004) moto = true; }
  if (!moto && L.fermo) return; L.fermo = !moto; const K = []; for (let j = 0; j < L.n; j++) { const p = L.perni[j]; M.makeRotationFromEuler(R.set(moto ? L.a[j] : 0, 0, moto ? L.b[j] : 0)); M.setPosition(p); M2.makeTranslation(-p.x, -p.y, -p.z); K.push(M.clone().multiply(M2)); } L.I.forEach((m, k) => { for (let j = 0; j < L.n; j++) m.setMatrixAt(j, M.copy(K[j]).multiply(L.base[k][j])); m.instanceMatrix.needsUpdate = true; }); if (L.al) { for (const [i, j, x, y, z] of L.F) { V.set(x, y, z).applyMatrix4(K[j]); L.al.setXYZ(i, V.x, V.y, V.z); } L.al.needsUpdate = true; } }
// the night train: it is painted on the panes of the windows, each point where the eye sees it far outside; carriages with their lit windows, and somebody in a hat behind each of them
function trenoDi(X) { const F = (X.rip.finestra || []).filter(m => /notte/.test(m.material.name)); if (!F.length) return; const u = { uZ: { value: -1e5 }, uL: { value: 0 }, uT: CU.uT };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2, vertexShader: 'varying vec3 vW; void main(){ vec4 p=vec4(position,1.);\n#ifdef USE_INSTANCING\n p=instanceMatrix*p;\n#endif\n p=modelMatrix*p; vW=p.xyz; gl_Position=projectionMatrix*viewMatrix*p; }',
    fragmentShader: `varying vec3 vW; uniform float uZ, uL, uT; float h1(float n){ return fract(sin(n*127.1)*43758.5453); }
void main(){ vec3 D=vW-cameraPosition; float t=(-452.-cameraPosition.x)/min(-.001,D.x); vec2 p=(cameraPosition+D*t).zy; float q=uZ-p.x; if(q<0.||q>1500.||p.y>176.||p.y<76.) discard;
 float car=floor(q/500.), a=mod(q,500.), giunto=smoothstep(0.,6.,a)*smoothstep(500.,494.,a); vec3 c=vec3(.030,.018,.040); float al=.96;
 float tetto=smoothstep(172.,150.,p.y); c*=.5+.5*tetto; if(p.y>168.-(abs(a-250.)*abs(a-250.))*.00006) al=0.;
 c+=vec3(.50,.30,.10)*(smoothstep(1.2,.4,abs(p.y-108.))+smoothstep(1.2,.4,abs(p.y-146.)))*.55; // two golden lines
 float i=floor((a-18.)/46.), x=mod(a-18.,46.)-23., k=h1(i+car*17.); vec2 d=abs(vec2(x,p.y-128.))-vec2(13.,12.5); float fin=1.-smoothstep(-.6,1.4,length(max(d,0.))+min(max(d.x,d.y),0.)-1.5); if(a<18.||a>478.) fin=0.;
 vec3 luce=mix(vec3(1.45,.86,.36),vec3(1.25,.60,.24),k)*(.85+.15*sin(uT*23.+i*3.)); luce*=.75+.35*smoothstep(112.,140.,p.y);
 // the traveller: head, shoulders and one of three hats
 vec2 b=vec2(x-(k-.5)*10.,p.y-117.); float om=max(1.-smoothstep(3.4,3.9,length(b-vec2(0.,5.2))),1.-smoothstep(0.,.8,abs(b.x)-mix(6.5,3.,smoothstep(-6.,2.,b.y))-step(2.,b.y)*20.)); float ca=k<.33?max(step(abs(b.x),6.2)*step(abs(b.y-8.6),.6),step(abs(b.x),3.6)*step(abs(b.y-11.),2.8)):k<.66?1.-smoothstep(3.6,4.1,length((b-vec2(0.,9.))*vec2(1.,1.4))):step(abs(b.x-.4*(b.y-9.)),.9)*step(abs(b.y-11.),3.); om=max(om,ca); if(k>.86) om=0.; luce=mix(luce,vec3(.03,.015,.012),clamp(om,0.,1.)*.93);
 luce=mix(luce,luce*vec3(.75,.16,.12),smoothstep(9.6,10.4,abs(x))*.8); c=mix(c,luce*1.35,fin); c*=giunto; if(p.y<92.) al*=step(.35,fract(a/38.))*.9;
 gl_FragColor=vec4(c*uL,al*uL);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}` }); m.name = 'villa_treno'; const L = F.map(f => { const g = new THREE.BufferGeometry(); g.setAttribute('position', f.geometry.attributes.position); g.setIndex(f.geometry.index); const o = new THREE.InstancedMesh(g, m, f.count); o.instanceMatrix = f.instanceMatrix; o.frustumCulled = false; o.renderOrder = 2; o.userData.keep = o.userData.vivo = o.userData.mia = true; o.visible = true; X.G.add(o); return o; }); treno = { u, L }; }
// ---------- how each one behaves ----------
const FA = {
  inchino(p, C) { const d = p.s - C.s, k = sstep(95, 60, d) * sstep(-20, 10, d); p.lean = 0.42 * k; p.pit += (0.35 * k - p.pit) * 0.2; },
  canta(p, C) { p.pit = -0.32 + 0.10 * Math.sin(C.T * 2.1); p.ad = 0.5 + 0.35 * Math.sin(C.T * 1.05); p.as = 0.25 + 0.2 * Math.sin(C.T * 1.05 + 1); p.sq = 1 + 0.03 * Math.sin(C.T * 4.2); p.yaw = 0.25 * Math.sin(C.T * 0.7); },
  tavola(p, C) { const d = p.s - C.s, k = sstep(120, 70, d) * sstep(-8, 12, d) * (1 - C.paura); p.as = Math.max(p.as, 0.52 * k * (0.8 + 0.2 * Math.sin(C.T * 3 + p.f * 9))); p.lean = -0.06 * k; },
  conte(p, C) { const k = C.cadde; p.lean = 0.98 * k; p.yaw *= 1 - k; p.pit = lerp(p.pit, 0.42, k); p.sq = 1 + (k ? 0.02 * Math.sin(C.T * 1.6) : 0); if (k > 0 && k < 1) p.hop = 0; },
  cuoco(p, C) { p.as = 0.25 + 0.35 * Math.sin(C.T * 5.2); p.hop += 0.6 * Math.abs(Math.sin(C.T * 5.2)); },
  trama(p, C) { const d = p.s - C.s, k = d > 74 ? 0 : 1; p.x = p.x0; p.v_ = lerp(p.v_ || 0, k, 1 - Math.exp(-C.dt * 7)); if (p.v_ < 0.5) { p.yaw = lerp(p.yaw, p.con * 1.1, 0.12); p.pit = 0.2; p.lean = 0.10 + 0.04 * Math.sin(C.T * 3 + p.con); } p.sq = 1 - 0.38 * p.v_; },
  cerca(p, C) { const k = 0.5 + 0.5 * Math.sin(C.T * 0.8); p.lean = 0.34 + 0.12 * k; p.as = 0.30 + 0.2 * k; p.x = p.x0 + 2.4 * Math.sin(C.T * 0.5); p.z = p.z0 + 5 * Math.sin(C.T * 0.33); p.hop += 0.5 * Math.abs(Math.sin(C.T * 4)); },
  pensa(p, C) { p.sway = 0.05 * Math.sin(C.T * 0.8); p.pit += 0.10 * Math.sin(C.T * 0.6); },
  fantasma(p, C) { const d = p.s - C.s, k = sstep(115, 60, d); p.hop = k * (9 + 3 * Math.sin(C.T * 1.7 + p.f * 9)) + sstep(26, -10, d) * 34; p.sway = 0.10 * Math.sin(C.T * 1.3 + p.f * 7); p.sq = 1 + 0.10 * k * Math.sin(C.T * 2.1 + p.f * 5); p.yaw = 0; p.h = p.h0 + 0.35 * Math.sin(C.T * 0.6 + p.f * 8); p.senza = p.hop > 3; },
  applaude(p, C) { const d = p.s - C.s, k = sstep(150, 90, d) * sstep(-30, 0, d); p.ad = Math.max(p.ad, k * (0.75 + 0.45 * Math.sin(C.T * 11 + p.f * 20))); p.as = Math.max(p.as, k * 0.4 * (1 + Math.sin(C.T * 11 + p.f * 20))); p.hop += k * 2.2 * Math.abs(Math.sin(C.T * 5.5 + p.f * 11)); },
  valzer(p, C) { const a = C.T * 1.9 + p.gx, b = C.T * 0.42 + p.gz; const cx = p.gx + 9 * Math.sin(b), cz = p.gz + 14 * Math.cos(b * 0.8), r = 5.2 * p.lato; p.x = cx + r * Math.sin(a); p.z = cz + r * Math.cos(a); p.h = a + (p.lato > 0 ? PI : 0); p.yaw = 0.5; p.pit = -0.05; p.ad = 0.55; p.as = 0.35; p.sway = 0.10 * Math.sin(C.T * 5.7); p.hop = 1.1 * Math.abs(Math.sin(C.T * 5.7)); },
  sveglio(p, C) { FA.applaude(p, C); p.sway = 0.08 * Math.sin(C.T * 2); } };
function muovi(k, dt, T, st, C) { const g = G[k]; if (!g) return; const K = C.K; for (const p of g.L) { // what everybody does: breathes, looks at the kart that comes, jumps if it passes near
    p.sq = 1 + 0.012 * Math.sin(T * 1.8 + p.f * 6.3); p.sway = 0.022 * Math.sin(T * 0.9 + p.f * 9); p.lean = 0; const q = 1 - Math.exp(-dt * 6); p.ad += (0 - p.ad) * q; p.as += (0 - p.as) * q; p.hop = 0; const d = p.s - st.s;
    if (C.paura > 0.02 && p.fa !== 'conte' && C.conte) guarda(p, C.conte.x, C.conte.y, C.conte.z, dt, 7); else if (d > -40 && d < 170) guarda(p, K.x, K.y, K.z, dt, 5); else { p.yaw += (0.55 * Math.sin(T * 0.4 + p.f * 20) - p.yaw) * 0.04; p.pit += (0.05 - p.pit) * 0.05; }
    if (!p.w && Math.abs(d) < 12) p.w = T; if (p.w) { const t = T - p.w, e = t < 1.1 ? Math.sin(Math.min(1, t / 1.1) * PI) : 0; p.ad = Math.max(p.ad, 1.15 * e); p.hop += 3.2 * e * Math.abs(Math.sin(t * 9)); if (Math.abs(d) > 90) p.w = 0; }
    if (C.paura > 0.02) { const e = C.paura * (0.7 + 0.3 * Math.sin(T * 13 + p.f * 30)); p.ad = Math.max(p.ad, 1.3 * e); p.hop += 3 * C.paura * Math.abs(Math.sin(T * 8 + p.f * 9)); } if (C.scossa > 0) p.sway += 0.05 * C.scossa * Math.sin(T * 21 + p.f * 40);
    if (p.fa) FA[p.fa](p, C); }
  g.tick(dt, T, st.s - 24, st.s + (k === 'sala' ? 330 : 300)); }
const KP = new THREE.Vector3(), qui = st => { worldAt(st.s, st.u, KP); KP.y = roadY(st.s) + 3 + (st.hopY || 0); return KP; }; // where the kart is
export function vitaTick(dt, T, st, visibile) { const s = st.s, e = E; e.T = T; if (!dt) return;
  // the train and the three seconds
  if (e.treno < 0 && s > S0.treno && s < 640) { e.treno = 0; rumore('treno', 0.55, 0.9); } if (e.treno >= 0) { e.treno += dt; if (treno) { const t = e.treno, k = sstep(0, 0.5, t) * sstep(9.5, 8.6, t); treno.u.uZ.value = 180 + t * 300; treno.u.uL.value = k; for (const o of treno.L) o.visible = k > 0.001; } }
  if (e.terr < 0 && s > S0.terr && s < 700) { e.terr = 0; rumore('vetri', 0.6); rumore('stoviglie', 0.5); } let sc = 0; if (e.terr >= 0 && e.terr < 3.2) { e.terr += dt; sc = sstep(0, 0.4, e.terr) * sstep(3.2, 2.3, e.terr); } e.scossa = sc; dondola(dt, sc, T); e.sx = sc * 0.10 * Math.sin(T * 31); e.sy = sc * 0.07 * Math.sin(T * 37 + 1); e.sr = sc * 0.006 * Math.sin(T * 17);
  // the dark: a flash, the candles go out, a scream, the light again; and the Count is no longer awake
  if (e.buio < 0 && s > S0.buio && s < 900) { e.buio = 0; rumore('tuono_vicino', 0.8); } let w = 1; if (e.buio >= 0) { const t0 = e.buio, t = e.buio += dt; w = t < 0.28 ? 1 : t < 0.40 ? lerp(1, 0.05, (t - 0.28) / 0.12) : t < 1.75 ? 0.05 : lerp(0.05, 1, sstep(1.75, 2.35, t)); if (t0 < 0.85 && t >= 0.85) rumore('strillo', 0.75); if (t0 < 1.35 && t >= 1.35) rumore('stoviglie', 0.7, 0.8); e.cadde = sstep(1.0, 1.35, t); e.paura = sstep(1.7, 1.9, t) * sstep(4.6, 3.4, t); } else e.paura = 0;
  if (sc) w *= 1 - 0.38 * sc * (0.5 + 0.5 * Math.sin(T * 27) * Math.sin(T * 11.3)); e.luce = w; CU.uW.value = w; quantoBuio(sstep(0.35, 0.10, w));
  const C = { dt, T, s, K: qui(st), paura: e.paura || 0, cadde: e.cadde, scossa: sc, conte: null }; if (G.sala) { const c = G.sala.conte ||= G.sala.L.find(p => p.t === 'conte'); if (c) C.conte = { x: c.x, y: c.y + 4, z: c.z }; } for (const k in G) if (visibile(k)) muovi(k, dt, T, st, C); }
