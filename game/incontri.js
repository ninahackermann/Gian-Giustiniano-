// The Jazz course, two meetings in the middle of the road. At a third of the way, where the giant guitar gives the road back, two people are practising
// their tap steps on the white line, each in the light of a lamp, as if the street were theirs. The rivals go round them; when they see your kart they jump,
// run away in front of you with the light behind them, dive one to each side, and go on dancing on the pavement, waving. And at the head of the
// traffic jam of the parade there is the reason why everybody has stopped: a round stage under a shell of bulbs, and three singers, "Le Ciuffette", around
// one microphone. They sing "du ba, du ba, du ua" in the harmony that the band is playing in that very moment. When somebody comes the stage opens like a
// curtain, half to each side with a singer on it, and the one in the middle, who has stayed on the road with the microphone, leaps over whoever passes under her.
// Models: art/blender/ballo_jazz.py (the dancers), cantanti_jazz.py (the singers, the stage); voices: art/blender/fiati_jazz.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, lerp, clamp, sstep } from './core.js';
import { loadModel, build } from './modelli.js';
import { pupazzo } from './attori.js';
import { VOCI, zero, tipTap, morbido, arco, TAU } from './coreografia.js';
import { indossa } from './sogno.js';
import { gradino } from './strumenti.js';
import { nota } from './note.js';
import { CORO, TIP, nastro } from './ritmo.js';

const BPS = 152 / 60, RAD = Math.PI / 180, K = 2, KT = 2.25; // how big people are beside the road, and those who dance on it
const NOMI = ['tap_lei', 'tap_lui', 'canto_mora', 'canto_bionda', 'canto_riccia', 'canto_palco'], D = {}; let chiesto = null, pronto = false, G = null, X = null, T = 0; const tp = {};
export const incontriLoad = () => chiesto ||= Promise.all(NOMI.map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export function incontriVia(sc) { if (!G) return; sc.remove(G); G.traverse(o => { if (o.isSkinnedMesh) o.skeleton.dispose(); }); G = X = null; }
// the light of a lamp that follows a dancer: a soft cone from up there, a round pool on the ground (one mesh, it only adds light)
const luceM = new THREE.ShaderMaterial({ uniforms: { uK: { value: 1 }, uC: { value: new THREE.Color(1, 0.80, 0.50) } }, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide,
  vertexShader: 'attribute float aL; varying float vL; varying vec3 vN, vP; void main(){ vL = aL; vec4 m = modelViewMatrix * vec4(position, 1.); vP = m.xyz; vN = normalMatrix * normal; gl_Position = projectionMatrix * m; }',
  fragmentShader: 'uniform float uK; uniform vec3 uC; varying float vL; varying vec3 vN, vP; void main(){ float f = vL < 0. ? -vL : vL * pow(abs(dot(normalize(vN), normalize(vP))), 1.7); gl_FragColor = vec4(uC * f * uK, 1.); }' }); let raggio = null;
function lampo() { if (raggio) return raggio; const p = [], n = [], l = [], ix = [], N = 28, F = [[17, 0.30, 0], [9, 1.25, 0.11], [0.3, 2.3, 0.21]]; F.forEach(([y, r, a], j) => { for (let i = 0; i <= N; i++) { const w = i / N * TAU; p.push(r * Math.cos(w), y, r * Math.sin(w)); n.push(Math.cos(w), 0.12, Math.sin(w)); l.push(a); if (j && i < N) { const o = j * (N + 1) + i, u = o - N - 1; ix.push(u, o, u + 1, u + 1, o, o + 1); } } });
  let o = p.length / 3; p.push(0, 0.06, 0); n.push(0, 1, 0); l.push(-0.34); [[1.7, -0.30], [2.35, -0.20], [2.6, -0.0001]].forEach(([r, a], j) => { for (let i = 0; i <= N; i++) { const w = i / N * TAU, c = p.length / 3; p.push(r * Math.cos(w), 0.06, r * Math.sin(w)); n.push(0, 1, 0); l.push(a); if (i < N) { if (!j) ix.push(o, c + 1, c); else { const u = c - N - 1; ix.push(u, u + 1, c, u + 1, c + 1, c); } } } });
  raggio = new THREE.BufferGeometry(); raggio.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); raggio.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); raggio.setAttribute('aL', new THREE.Float32BufferAttribute(l, 1)); raggio.setIndex(ix); return raggio; }
const giro = a => Math.atan2(Math.sin(a), Math.cos(a)), hA = s => { pathAt(s, tp); return tp.h; };

const TRIO = [['canto_bionda', -1.62, 0.30, 16, 0x2050b4, 0.33], ['canto_mora', 0, -0.25, 0, 0xc4122a, 0], ['canto_riccia', 1.62, 0.30, -16, 0xf0b810, 0.66]]; // where they stand on the stage, how they are turned, the dress, a different way to move
// red velvet with the fans of the theatres of the Twenties; its points carry metres along and across the road
const tappetoM = new THREE.MeshStandardMaterial({ roughness: 0.94 }); tappetoM.onBeforeCompile = sh => { sh.vertexShader = 'varying vec2 vD;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vD=uv;');
  sh.fragmentShader = 'varying vec2 vD;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { vec2 q=abs(vD)-vec2(${(CORO.A - 1.7).toFixed(2)},${(CORO.B - 2.3).toFixed(2)}); float d=length(max(q,0.))+min(max(q.x,q.y),0.)-1.7, w=fwidth(d)+.004, r=9.; vec2 g=vec2(vD.y,vD.x)/2.2;
    for(int i=0;i<4;i++){ float j=ceil((g.y-.5)*4.)+float(i), x=mod(g.x-.5*mod(j,2.)+.5,1.)-.5, l=length(vec2(x,g.y-j*.25)); if(l<.5){ r=l*2.; break; } }
    float f=fwidth(g.x)*2.+fwidth(g.y)*2.+.006, k=1.-smoothstep(.05,.22,f), o=1.-smoothstep(.035,.035+f,min(abs(r-.97),min(abs(r-.70),abs(r-.43)))); vec3 c=mix(vec3(.225,.006,.016),vec3(.330,.012,.026),mix(.55,smoothstep(.2,1.,r),k)); c=mix(c,vec3(.56,.30,.075),o*k*.62);
    float b=1.-smoothstep(-.95-w,-.95+w,d); c=mix(vec3(.17,.004,.012),c,b); c=mix(c,vec3(.72,.44,.12),(1.-smoothstep(.045,.045+w,abs(d+.95)))+.8*(1.-smoothstep(.02,.02+w,abs(d+.72)))); diffuseColor.rgb=c; }`); }; tappetoM.customProgramCacheKey = () => 'tappeto3';
const orloM = new THREE.MeshStandardMaterial({ color: 0xd8a03a, roughness: 0.5, metalness: 0.3 });
export function incontriPosa(sc) {
  incontriVia(sc); if (!pronto) return false; G = new THREE.Group(); X = { p: 0, via: 0, da: -9, colpo: -1, sil: null, urto: -9 };
  X.tip = [['tap_lei', 1, 0xff4f5e], ['tap_lui', -1, 0xffffff]].map(([id, sd, tinta]) => { const m = pupazzo(D[id], { tinta, cella: isMobile ? 0.014 : 0, own: 0.42, rim: 0.8, k: KT }), l = new THREE.Mesh(lampo(), luceM); m.visible = l.visible = false; m.rotation.order = 'YXZ'; l.frustumCulled = false; l.renderOrder = 3; G.add(m, l); return { m, l, sd, q: zero(), r: Math.PI, lp: null }; });
  // the stage, on a red carpet as long as two karts, turned towards who is coming
  const c = X.coro = new THREE.Group(), p = worldAt(CORO.s, 0); c.position.set(p.x, roadY(CORO.s) + 0.02, p.z); c.rotation.set(Math.atan((roadY(CORO.s + 4) - roadY(CORO.s - 4)) / 8), hA(CORO.s) + Math.PI, 0, 'YXZ'); const pa = build(D.canto_palco, { shadow: false }), P_ = X.pa = pa.userData.parts; c.add(pa); X.ap = 0; X.av = 0; X.sa = { y: 0, v: 0, t: 0, n: 0 }; for (const k of ['meta_s', 'meta_d']) P_[k].userData.x0 = P_[k].position.x; P_.microfono.userData.y0 = P_.microfono.position.y;
  X.trio = TRIO.map(([id, x, y, g, tinta, f], i) => { const m = pupazzo(D[id], { tinta, cella: isMobile ? 0.012 : 0, own: 0.46, rim: 0.8, k: K }); m.position.set(x, 0.57, -y); m.rotation.y = g * RAD; c.add(m); const lato = x < 0 ? P_.meta_s : x > 0 ? P_.meta_d : null; if (lato) { m.position.x -= lato.position.x; m.position.y -= lato.position.y; m.position.z -= lato.position.z; lato.add(m); } return { m, q: zero(), f, i: i - 1, x, r: g * RAD }; });
  const { A, B } = CORO, P = (x, u, y) => { const q = worldAt(CORO.s + x, u); q.y = roadY(CORO.s + x) + y; return q; }, L = x => { const e = Math.abs(x) - A + 1.7; return B - 0.6 - (e > 0 ? 1.7 - Math.sqrt(Math.max(0, 1.7 * 1.7 - e * e)) : 0); }, t = X.tap = new THREE.Group(); /* a long red carpet with round corners */ for (const [y, bordo, mat] of [[0.045, 0, orloM], [0.060, 0.22, tappetoM]]) t.add(nastro(52, k => { const q = A * Math.sin(Math.PI * (k - 0.5)), x = q * (1 - bordo / A), u = Math.max(0, L(q) - bordo); return [[P(x, u, y), x, u], [P(x, -u, y), x, -u]]; }, mat));
  G.add(c, t); c.visible = t.visible = false; sc.add(G); return true;
}

// ---------- the two who tap ----------
const pulita = q => { for (const v of VOCI) q[v] = 0; q.gira = 0; return q; };
function spavento(x, q) { pulita(q); const a = arco(x); q.su = 0.42 * a; q.bsz = 2.5 * a + 0.3; q.bdz = -2.5 * a - 0.3; q.as = q.ad = -0.35; q.csx = q.cdx = -0.45 * a; q.ks = q.kd = 0.9 * a; q.av = -0.16 * a; q.go = 0.6 * a; return q; }
function corsa(f, q) { pulita(q); const c = Math.sin(f), l = Math.cos(f); q.csx = -0.35 + 1.05 * c; q.cdx = -0.35 - 1.05 * c; q.ks = 0.45 + 0.85 * Math.max(0, l); q.kd = 0.45 + 0.85 * Math.max(0, -l); q.bsx = -1.0 * c - 0.2; q.bdx = 1.0 * c - 0.2; q.bsz = 0.25; q.bdz = -0.25; q.as = q.ad = -1.45; q.av = 0.34; q.su = 0.16 * Math.abs(l); q.go = 0.35 + 0.15 * l; return q; }
function saluta(b, lei, q) { tipTap(b, q); q.x *= 0.4; q.gira *= 0.4; const w = Math.sin(TAU * b); if (lei) { q.bdx = 0; q.bdz = -2.55 - 0.28 * w; q.ad = -0.15; } else { q.bsx = 0; q.bsz = 2.55 - 0.28 * w; q.as = -0.15; } return q; }
function ballerini(dt, st, bots, corre, b, fai) {
  const S = TIP.s, d = S - st.s, v = d < 330 && d > -60; for (const o of X.tip) o.m.visible = o.l.visible = v; if (!v) { X.p = 0; X.via = 0; return; }
  const via = corre && d > -6 && d < clamp(st.v * 1.32, 44, 80), sola = d > 135 && !bots.some(q => q.on && S - q.s > -8 && S - q.s < 75);
  if (via && !X.via) { X.via = 1; X.da = T; fai.ops(); } else if (!via && X.via && sola) { X.via = 0; X.da = T; } // nobody left: back to the middle, for who comes next
  const t = T - X.da, salto = X.via && X.p === 0 && t < 0.24; if (!salto) X.p = clamp(X.p + dt * (X.via ? 1 / 1.45 : -1 / 2.4), 0, 1); const corrono = X.p > 0 && X.p < 1, e = X.p * 0.7 + 0.3 * morbido(X.p), A = 1 - Math.exp(-dt * 22);
  for (const o of X.tip) { const { m, sd, l } = o, lei = sd > 0, q = o.q; if (salto) spavento(t / 0.24, q); else if (corrono) corsa(Math.PI * e * 11.5 + (lei ? 0 : 1), q); else if (X.p === 0) tipTap(b, q); else saluta(b + (lei ? 0 : 8), lei, q);
    const s = S + 22 * e, u = sd * lerp(1.9, 17.2, e ** 1.7), p = worldAt(s, u), y = roadY(s) + 0.03, su = Math.atan2(17.2 * 1.7 * e ** 0.7, 22) * sd, ry = corrono ? (X.via ? su : su + Math.PI) : X.p === 0 ? Math.PI : Math.PI + sd * 0.55; o.r += giro(ry - o.r) * (1 - Math.exp(-dt * 15)); indossa(m, q, A); m.position.set(p.x, y + 0.16 * sstep(14.3, 15.1, Math.abs(u)), p.z); m.rotation.y = hA(s) + o.r;
    // whoever moves the lamp needs a moment to find them again
    if (!o.lp || !corre) o.lp = p.clone(); else { const h = 1 - Math.exp(-dt * 4.2); o.lp.x += (p.x - o.lp.x) * h; o.lp.z += (p.z - o.lp.z) * h; } l.position.set(o.lp.x, y + (Math.abs(u) > 14 ? 0.17 : 0.02), o.lp.z); l.rotation.set(0.05 * Math.sin(T * 0.7 + sd), 0, 0.06 * sd); }
  luceM.uniforms.uK.value = clamp((330 - d) / 80, 0, 1);
  // the plates of their shoes, as long as they are dancing
  if (corre && !corrono && !salto && Math.abs(d) < 110) { const f = b - Math.floor(b), n = f >= 0.83 ? 4 : f >= 0.5 ? 3 : f >= 0.33 ? 2 : 1, id = Math.floor(b) * 8 + n; if (id !== X.colpo) { X.colpo = id; fai.tac(n, 0.85 * (1 - Math.abs(d) / 110)); } }
}

// ---------- the three who sing ----------
const SILL = [[0, 'du', 0.55], [0.66, 'ba', 0.30], [1, 'du', 0.55], [1.66, 'ba', 0.30], [2, 'du', 0.55], [2.66, 'ua', 1.95], [5, 'du', 0.50], [5.66, 'du', 0.28], [6, 'ba', 0.95]], bocca = { du: x => 0.34 * arco(x) ** 0.5, ba: x => x < 0.18 ? x / 0.18 : 1 - 0.75 * (x - 0.18) / 0.82, ua: x => x < 0.16 ? 0.30 : 0.30 + 0.70 * morbido((x - 0.16) / 0.16) * (1 - morbido((x - 0.82) / 0.18)) }; // beat, syllable, how long
const SPAZIO = 10.7; // how far each half goes: the whole road is free
function scena(dt, st, bots, corre, fai, d) {
  const S = CORO.s, P = X.pa, o = X.sa; let q = false; const vede = (s, v) => { const z = S - s; if (z > -20 && z < Math.max(34, v * 2.2 + 12)) q = true; }; if (corre) { vede(st.s, st.v); for (const w of bots) if (w.on) vede(w.s, w.v); }
  if (q && !X.av) { X.av = 1; if (Math.abs(d) < 160) fai.palco(1); } else if (!q && X.av) { X.av = 0; if (Math.abs(d) < 160) fai.palco(0); } const p0 = X.ap; X.ap = clamp(X.ap + (X.av ? dt / 1.15 : -dt / 1.9), 0, 1);
  const e = morbido(X.ap), va = (X.ap - p0) / Math.max(dt, 1e-3) * Math.sin(Math.PI * X.ap); for (const [k, l] of [['meta_s', -1], ['meta_d', 1]]) { const m = P[k]; m.position.x = m.userData.x0 + l * SPAZIO * e; m.rotation.z = l * va * 0.045; m.rotation.y = -l * 0.34 * e; } X.piega = va;
  // she stays in the middle: down from the stage with a hop, and up over the kart that is coming
  const a = X.ap; let y = a < 0.42 ? 0.57 * (1 - morbido(a / 0.42)) + 0.55 * arco(a / 0.42) : 0; if (o.y > 0 || o.v > 0) { o.v -= 31 * dt; o.y += o.v * dt; o.t += dt; if (o.y <= 0) { o.y = 0; o.v = 0; } }
  if (corre && a > 0.42 && !o.y && !st.fly && !st.air && Math.abs(st.u) < 3.8 && d > -2 && d < Math.max(5.5, st.v * 0.56)) { o.v = 19.4; o.y = 0.01; o.t = 0; o.n++; fai.salto(); }
  const f = o.y > 0 ? clamp(o.t / 1.25, 0, 1) : -1; X.trio[1].m.position.y = 0.02 * a + y + o.y; P.microfono.position.y = P.microfono.userData.y0 - 0.57 + y + o.y; P.microfono.rotation.set(f >= 0 ? -0.30 * arco(f) : 0, 0, f >= 0 ? 0.42 * arco(f) : 0);
  if (corre && Math.abs(d) < 4.6 && !st.fly && (st.hopY || 0) + (st.rampY || 0) < 1.2) { const m = SPAZIO * e - 0.4; if (e > 0.5 && Math.abs(st.u) > m) { st.u = Math.sign(st.u) * m; if (T - X.urto > 0.7) { X.urto = T; fai.cordolo(); } } }
  return f; }
function cantanti(dt, st, bots, corre, b, fai) {
  const S = CORO.s, d = S - st.s, v = d < 340 && d > -60; X.coro.visible = X.tap.visible = v; if (!v) { X.sil = null; return; } const b8 = ((b % 8) + 8) % 8, A = 1 - Math.exp(-dt * 16);
  // each syllable is asked for a moment before its time, so that it falls exactly on the beat of the band
  if (corre && d < 170 && d > -45) { const g = Math.floor(b / 8); if (X.sil === null) X.sil = g * 16 + SILL.findIndex(z => z[0] > b8); if (X.sil < g * 16) X.sil = Math.ceil(g) * 16; let i = X.sil % 16, z = SILL[i]; if (i < 0 || !z) { X.sil = (g + 1) * 16; } else { const q = Math.floor(X.sil / 16) * 8 + z[0] - b; if (q < -0.3 || q > 9) X.sil = null; else if (q < 0.13) { X.sil++; const tra = Math.max(0, q / BPS), ac = fai.accordo(), k = clamp((175 - Math.abs(d)) / 120, 0, 1) * 0.62, su = z[1] === 'ua' ? 1 : 0; for (let j = 0; j < 3; j++) fai.suona(z[1], gradino(j + su, 63, ac), k * (j === 1 ? 1 : 0.8), tra, z[2] / BPS); if (su && d < 90) { nota(S, -1.6, 4.4, { v: 10, verso: -9, su: 11, k: 1.3 }); nota(S, 1.6, 4.4, { v: 10, verso: 9, su: 12, k: 1.3 }); } } } }
  const sm = scena(dt, st, bots, corre, fai, d);
  let op = 0, tondo = 0; for (const [t, s, l] of SILL) if (b8 >= t && b8 < t + l) { op = bocca[s]((b8 - t) / l); tondo = s === 'du' ? 1 : 0; }
  const w = Math.sin(Math.PI * b / 2), ua = morbido((b8 - 2.5) / 0.7) * (1 - morbido((b8 - 4.3) / 0.8)), sch = Math.max(0, Math.cos(Math.PI * (b8 % 2 - 1))) ** 8, guarda = clamp((60 - Math.abs(d)) / 40, 0, 1) * clamp(st.u * -0.07, -0.6, 0.6); // they move together, and open their arms on the long note
  for (const o of X.trio) { const q = pulita(o.q), i = o.i; q.x = 0.09 * w; q.inc = 0.055 * w; q.gira = 0.16 * Math.sin(Math.PI * b / 4 + 0.4) + guarda * 0.5; q.av = -0.10 * ua + 0.05 * (1 - ua); q.go = 0.10 + 0.05 * Math.abs(w) + 0.10 * ua;
    q.bsx = lerp(-0.30 - 0.14 * w, -0.25, ua); q.bdx = lerp(-0.30 + 0.14 * w, -0.25, ua); q.bsz = lerp(0.40, 1.95 + 0.12 * Math.sin(b * 2 + o.f * 6), ua); q.bdz = -lerp(0.40, 1.95 + 0.12 * Math.sin(b * 2.2 + o.f * 6), ua); q.as = lerp(-1.55 - 0.30 * sch, -0.22, ua); q.ad = lerp(-1.55 - 0.30 * sch, -0.22, ua); if (!i) { q.bdx = lerp(-0.75, q.bdx, ua); q.ad = lerp(-1.95, q.ad, ua); }
    if (i) { q.inc -= i * clamp(X.piega * 0.10, -0.22, 0.22); if (sm >= 0) { const g = arco(sm * 1.2); q.bsz = lerp(q.bsz, 2.6, g); q.bdz = lerp(q.bdz, -2.6, g); } } // those on the two halves lean with the push, and throw their arms up when she leaps
    else if (sm >= 0) { const g = arco(Math.min(1, sm * 1.04)) ** 0.7; q.csx = lerp(q.csx, -1.42, g); q.cdx = lerp(q.cdx, 1.18, g); q.csz = 0; q.cdz = 0; q.ks = lerp(q.ks, 0.10, g); q.kd = lerp(q.kd, 0.42, g); q.bsz = lerp(q.bsz, 2.15, g); q.bsx = lerp(q.bsx, -0.2, g); q.as = lerp(q.as, -0.1, g); q.av = lerp(q.av, -0.16, g); q.go = 0.10 + 0.75 * g; q.gira = lerp(q.gira, 0.62, g); q.x = 0; } // the split in the air, the skirt wide open
    indossa(o.m, q, sm >= 0 && !i ? 1 - Math.exp(-dt * 26) : A); const B = o.m.userData.o; B.testa.rotation.set(-0.24 * ua - 0.05 * op, 0.16 * Math.sin(Math.PI * b / 4 + o.f * 5) + guarda * 0.6, 0.10 * w + 0.05 * i); B.bocca.scale.set(1.12 - 0.40 * op * tondo - 0.12 * op, 0.20 + 0.95 * op, 1); }
}
// fai: suona(instrument, note, how loud, in how long, for how long), accordo(), ops() they have seen us, tac(which foot, how loud), cordolo() we have touched the stage, palco(1 it opens, 0 it closes), salto() she leaps over us
export function incontriTick(dt, st, bots, corre, fai, b) { if (!G) return; T += dt; ballerini(dt, st, bots, corre, b, fai); cantanti(dt, st, bots, corre, b, fai); }
export const incontriProva = () => X && { p: X.p, via: X.via, sil: X.sil, ap: X.ap, salto: X.sa.n };
