// What lives in Rome besides the pasta: the little white car with the cockatiel dressed in white who greets everybody on her way to the Pantheon,
// the two striped guards who wait for her, and the houses that close the view wherever the street has no front of its own.
// Models: art/blender/roma_due.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, sstep, lerp, clamp, rng, isMobile, GFX, camera, scene, SOLO_OMBRA, RUMORE, rumoreU } from './core.js';
import { floor } from './world.js';
import { build } from './modelli.js';
import { vivi, PAPPA } from './pasta.js';
import { foglioLoad, palazzo, ornamento } from './facciate.js';
import { colonne, indici, figura } from './batteria_forme.js';
import { testo } from './rete.js';
import { allaScheda } from './mattoni.js';
import { segnaposto } from './lesto.js';
import { grana } from './vero.js';

const PI = Math.PI, tp = {}, SC = 2.25, DA = 3500, A = 3596, U = -10.6, MEZZO = -5.4, GUARDIE = [[3588, -13.6], [3588, 13.6]];
const intere = g => { g.traverse(o => { if (o.isMesh) { o.geometry.attributes.position.version ||= 1; o.castShadow = true; } }); return g; };

export function pappamobile(K, mats, alza) {
  const g = new THREE.Group(), m = intere(build(K.pappamobile, { mats })), saluta = m.userData.parts.saluta, G = GUARDIE.map(([s, u]) => { const q = intere(build(K.guardia, { mats })), p = worldAt(s, u); pathAt(s, tp); q.position.set(p.x, heightAt(s, u) + 0.02 + alza(s, u), p.z); q.rotation.y = tp.h + PI - Math.sign(u) * 0.35; q.scale.setScalar(1.75); q.userData.y = q.position.y; g.add(q); return q; });
  m.scale.setScalar(SC); g.add(m); PAPPA.s = DA; let v = 0, urto = -9, ult = 0;
  return vivi(g, (T, st, dt, corre, fai) => {
    const d = PAPPA.s - st.s; if (st.s < DA - 700) { PAPPA.s = DA; v = 0; }
    PAPPA.on = Math.abs(d) < 400; const vuole = st.s > DA - 132 && PAPPA.s < A - 1 ? 8 * sstep(A, A - 26, PAPPA.s) + 0.5 : 0; v += (vuole - v) * Math.min(1, dt * 1.6); PAPPA.s += v * dt;
    /* in the middle of her lane while you are far, then she draws aside to let you pass */ const u0 = PAPPA.u; PAPPA.u = lerp(U, MEZZO, sstep(44, 104, d)); const gira = Math.max(-0.35, Math.min(0.35, (PAPPA.u - u0) / Math.max(dt, 0.004) / 16));
    const s = PAPPA.s, p = worldAt(s, PAPPA.u); pathAt(s, tp); m.position.set(p.x, roadY(s) + 0.03 + 0.02 * Math.sin(T * 17) * Math.min(1, v), p.z); m.rotation.set(-Math.atan((roadY(s + 3) - roadY(s - 3)) / 6), tp.h + gira, 0.018 * Math.sin(T * 2.1) * Math.min(1, v), 'YXZ');
    if (saluta) saluta.rotation.set(0, 0.10 * Math.sin(T * 2.3), 0.30 * Math.sin(T * 5.2) - 0.05);
    for (const [i, q] of G.entries()) { const k = sstep(70, 30, GUARDIE[i][0] - st.s) * sstep(-8, 4, GUARDIE[i][0] - st.s); q.position.y = q.userData.y + 0.35 * k * Math.abs(Math.sin(T * 6 + i)); q.rotation.z = 0.03 * Math.sin(T * 1.3 + i * 2); }
    // she is never driven through: whoever touches her is sent gently aside, with a little toot
    if (corre && Math.abs(d) < 7.4 && Math.abs(st.u - PAPPA.u) < 3.9 && (st.hopY || 0) < 3 && T - urto > 0.9) { urto = T; fai.pappamobile(Math.sign(st.u - PAPPA.u) || 1); }
    if (corre && d < 46 && d > 0 && T - ult > 20) { ult = T; fai.campane(); } });
}

// ---------- the great houses ----------
// Six fronts four and five floors high, modelled in Blender (art/blender/roma_case.py, facciate.js). They stand shoulder to shoulder along both sides of the road, corner against corner, and
// with the same shapes they close the view all round. One crowd for the whole lap: whole near you, light from a hundred metres on, and only those in front of you
const TIPI = [['nobile', 20], ['trastevere', 16], ['rosso', 20], ['umbertino', 20], ['aria', 16], ['torre', 12]], VIA = 17, VICINO = GFX === 'risparmio' ? 78 : 108, LONTANO = isMobile ? 440 : 600, sera = { value: 0 }, GEO = {}, M4 = THREE.Matrix4;
let foglio = null, chiesto = null; export const caseLoad = () => chiesto ||= foglioLoad('roma_case', sera).then(f => { foglio = f; }).catch(e => { chiesto = null; throw e; });
export const caseSera = n => { sera.value = n; }, caseTipi = TIPI.length, caseVesti = () => foglio ? foglio.mat : [];
const forma = (n, l) => GEO[n + (l ? '_l' : '')] ||= TIPI.some(t => t[0] === n) ? palazzo(foglio, n, { lontana: l }) : ornamento(foglio, n), TUTTE = [...TIPI.flatMap(([n]) => [[n, 0], [n, 1]]), ['altana', 0], ['rampicante', 0]];
export function* casePronte() { for (const [n, l] of TUTTE) { if (foglio) forma(n, l); yield; } }
// the plan: tipo(s, side) says how far from the middle of the road the front stands at a metre (0: no houses there). Each: { s, side, u, y, w, i (which front), k (how wide), h (how tall), x, z, a, c }
export function pianta(lungo, tipo, scale, alza) { const L = [], r = rng(907), p = new THREE.Vector3(), q = new THREE.Vector3();
  const fila = (a, b, u, side) => { const P = (s, o) => worldAt(s, side * u, o), salita = s => scale(s, 6); let len = 0; P(a, p); for (let s = a; s < b;) { s = Math.min(b, s + 3); P(s, q); len += Math.hypot(q.x - p.x, q.z - p.z); p.copy(q); } if (len < 11) return;
    // which houses, one after the other: among many draws the one that fills the front best, never two alike in a row
    let meglio = null; for (let t = 0; t < 60; t++) { const T = []; let w = 0; while (w < len - 6) { let i = r() * 6 | 0; while (i === T[T.length - 1] || i === T[T.length - 2] || len < 40 && len - w < 17 && TIPI[i][1] > 16) i = (i + 1) % 6; T.push(i); w += TIPI[i][1]; } const e = Math.abs(len / w - 1); if (!meglio || e < meglio.e) meglio = { e, T, k: len / w }; if (e < 0.012) break; }
    const k = clamp(meglio.k, 0.88, 1.14); let s0 = a; P(s0, p); for (let n = 0; n < meglio.T.length; n++) { let i = meglio.T[n]; const w = TIPI[i][1] * k; let lo = s0, hi = s0 + w * 1.9; for (let j = 0; j < 16; j++) { const m = (lo + hi) / 2; P(m, q); if (Math.hypot(q.x - p.x, q.z - p.z) < w) lo = m; else hi = m; } const s1 = (lo + hi) / 2; P(s1, q); if (s1 > b + 4) break;
      const y0 = heightAt(s0, side * (u - 0.6)) + alza(s0, u - 0.6), y1 = heightAt(s1, side * (u - 0.6)) + alza(s1, u - 0.6), dx = (q.x - p.x) / w, dz = (q.z - p.z) / w; L.push({ s: (s0 + s1) / 2, side, u, y: (y0 + y1) / 2 + Math.abs(y1 - y0) * 0.12, pende: Math.abs(y1 - y0), w, i, k, h: 0.95 + 0.12 * r(), x: (p.x + q.x) / 2, z: (p.z + q.z) / 2, a: Math.atan2(-side * dz, side * dx), c: r() * 12 | 0, capo: +(n === 0), coda: +(n === meglio.T.length - 1), scala: salita((s0 + s1) / 2), d: r() }); s0 = s1; p.copy(q); } };
  for (const side of [-1, 1]) { let a = 0, c = tipo(0, side); for (let s = 2; s <= lungo; s += 2) { const q = s >= lungo ? -1 : tipo(s, side); if (q === c) continue; if (c > 0) fila(a, s, c, side); a = s; c = q; } }
  return L; }
// the crowd. F: the plan; fuori: the houses that close the view [x, y, z, turn, how tall, which front, colour]
export function strade(F, fuori) {
  const fuoriG = new THREE.Group(), G = new THREE.Group(), C = new THREE.Color(), m4 = new M4(), q = new THREE.Quaternion(), e = new THREE.Euler(), V = (x, y, z) => new THREE.Vector3(x, y, z), D = TUTTE.map(() => []); fuoriG.add(G); // (two groups, one inside the other: velo.js looks at the first two floors for what switches itself on)
  const posa = (x, y, z, a, kx, ky, kz = 1) => m4.compose(V(x, y, z), q.setFromEuler(e.set(0, a, 0)), V(kx, ky, kz)).toArray(), colore = (i, c) => { const T = foglio.case[TIPI[i][0]].tinte || [[1, 1, 1]], t = T[c % T.length], l = 0.97 + 0.06 * ((c * 0.618) % 1); return [t[0] * l, t[1] * l, t[2] * l]; }, metti = (n, m, x, z, R, c, vero) => D[n].push({ m, x, z, R, c, vero });
  const ombre = []; for (const f of F) { const n = TIPI[f.i][0], Q = foglio.case[n], m = posa(f.x, f.y, f.z, f.a, f.k, f.h), c = colore(f.i, f.c), sa = Math.sin(f.a), ca = Math.cos(f.a), dove = (x, z) => [f.x + ca * x + sa * z, f.z - sa * x + ca * z]; metti(f.i * 2, m, f.x, f.z, 15, c, true); metti(f.i * 2 + 1, m, f.x, f.z, 15, c, true); ombre.push({ x: f.x, z: f.z, h: Q.tetto.y * f.h, m: posa(f.x, f.y - 2, f.z, f.a, f.w, Q.tetto.y * f.h + 2, Q.fondo) });
    if (Q.tetto.tipo === 'falde' && f.w > 15 && f.d < 0.42) { const [x, z] = dove((f.d < 0.21 ? -1 : 1) * (f.w / 2 - 5.2), -0.15); metti(TIPI.length * 2, posa(x, f.y + (Q.tetto.y + 0.1) * f.h, z, f.a, 0.94, 0.95 + 0.25 * f.d), x, z, 8, [1, 1, 1], false); }
    const su = (x, z, a, kx, ky) => { const [X, Z] = dove(x, z); metti(TIPI.length * 2 + 1, posa(X, f.y - 0.3, Z, a, kx, ky), X, Z, 8, [1, 1, 1], false); }; if (!f.coda && !f.scala && (f.d * 7.3) % 1 < 0.24) su(f.side * f.w / 2, 0.05, f.a, 0.42, 1.25 + (f.d * 3.1) % 1); if (f.capo || f.coda) for (const [si, l] of [[f.capo, -1], [f.coda, 1]]) if (si) { const l2 = l * f.side; su(l2 * (f.w / 2 + 0.05), -2.6, f.a + l2 * Math.PI / 2, 0.95, 1.5 + (f.d * 5.7) % 1 * 0.9); } }
  for (const [x, y, z, a, h, i, c] of fuori) metti(i * 2 + 1, posa(x, y, z, a, 1, h), x, z, 15, colore(i, c), false);
  const K = TUTTE.map(([n, l], j) => { const d = D[j], N = Math.max(1, j < TIPI.length * 2 && !l ? Math.min(d.length, 40) : d.length), g = forma(n, l), me = new THREE.InstancedMesh(g, foglio.mat, N); me.instanceMatrix.setUsage(THREE.DynamicDrawUsage); me.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(N * 3), 3).setUsage(THREE.DynamicDrawUsage); me.frustumCulled = false; me.receiveShadow = !l && j < TIPI.length * 2; me.castShadow = false; me.userData.keep = true; me.userData.vivo = 1; G.add(me); return { me, d, N, l, casa: j < TIPI.length * 2 }; });
  // for the shadows a house is a box: one order for all of them
  const B = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1).translate(0, 0.5, -0.5), new THREE.MeshStandardMaterial(), 48); B.castShadow = true; B.frustumCulled = false; B.layers.set(SOLO_OMBRA); B.instanceMatrix.setUsage(THREE.DynamicDrawUsage); B.userData.keep = true; B.userData.vivo = 1; G.add(B);
  let ultimo = null; const dir = new THREE.Vector3(), X = new THREE.Vector3(); let sole = null;
  const guarda = forte => { const p = camera.position; camera.getWorldDirection(dir); const l = Math.hypot(dir.x, dir.z) || 1, fx = dir.x / l, fz = dir.z / l; if (!forte && ultimo && (p.x - ultimo[0]) ** 2 + (p.z - ultimo[1]) ** 2 < 16 && fx * ultimo[2] + fz * ultimo[3] > 0.9985 && ultimo[4] === camera.aspect) return; ultimo = [p.x, p.z, fx, fz, camera.aspect]; X.set(-fz, 0, fx);
    const a = Math.min(1.35, Math.atan(Math.tan(camera.fov * Math.PI / 360) * camera.aspect) + 0.16), sa = Math.sin(a), ca = Math.cos(a), V2 = VICINO * VICINO, L2 = LONTANO * LONTANO;
    for (const { me, d, N, l, casa } of K) { const A = me.instanceMatrix.array, T = me.instanceColor.array; let n = 0; for (const o of d) { const x = o.x - p.x, z = o.z - p.z, r2 = x * x + z * z; if (r2 > L2 || casa && o.vero && (l ? r2 < V2 : r2 >= V2) || !casa && r2 > 78400) continue; if (r2 > 1600) { const f = x * fx + z * fz; if (f < -o.R || Math.abs(x * X.x + z * X.z) * ca > Math.max(0, f) * sa + o.R + 6) continue; } if (n >= N) break; A.set(o.m, n * 16); T.set(o.c, n * 3); n++; }
      me.count = n; me.visible = n > 0; if (n) for (const [b, k] of [[me.instanceMatrix, 16], [me.instanceColor, 3]]) { b.clearUpdateRanges(); b.addUpdateRange(0, n * k); b.needsUpdate = true; } }
    sole ||= scene.children.find(o => o.isDirectionalLight); { const t = sole.target.position, s = sole.position, sx = s.x - t.x, sz = s.z - t.z, sl = Math.hypot(sx, sz) || 1, ux = sx / sl, uz = sz / sl, al = Math.max(0.12, (s.y - t.y) / sl), A = B.instanceMatrix.array; let n = 0; for (const o of ombre) { const x = o.x - t.x, z = o.z - t.z, su = x * ux + z * uz; if (su < -62 || su > 62 + o.h / al || Math.abs(x * uz - z * ux) > 66 || n >= 48) continue; A.set(o.m, n++ * 16); } B.count = n; B.visible = n > 0; B.instanceMatrix.needsUpdate = true; } };
  guarda(true); return { g: fuoriG, guarda, conta: () => K.map(k => k.me.visible ? k.me.count : 0).concat(B.count) };
}

// ---------- the ground of the city, as far as one can see ----------
// The road carries its own strip of land along, a few hundred metres at a time: without this sheet every house further away would hang over the plain. It follows the same hills, and it is put away
// where the real ground is. In front of Saint Peter's it becomes a square: the avenue with its lamps, the oval with the lines of travertine, the lawns with their paths and their hedges
const PZ = [202, 95]; export const VIALE = { z: PZ[1], da: 54, passo: 14, n: 8 }; let terraMat = null;
function terraM() { if (terraMat) return terraMat; const m = terraMat = new THREE.MeshStandardMaterial({ roughness: 0.94 }); m.onBeforeCompile = sh => { sh.uniforms.tNz = rumoreU; sh.uniforms.uSeT = sera; sh.uniforms.uPr = { value: floor.material.color };
    sh.vertexShader = 'attribute float lungi; varying vec3 vTr;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vTr=vec3((modelMatrix*vec4(position,1.)).xz,lungi);');
    sh.fragmentShader = 'uniform float uSeT; uniform vec3 uPr; varying vec3 vTr; vec3 luceT; float caR(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); } float riga(float d,float l,float w){ return 1.-smoothstep(l,l+w,abs(d)); }\n' + RUMORE + sh.fragmentShader.replace('#include <color_fragment>', `{ vec2 p=vTr.xy; float fw=clamp(max(length(dFdx(p)),length(dFdy(p))),.05,8.), n1=vn(p*.043+11.), n2=vn(p*.29+7.), n3=vn(p*1.7+3.), po;
 vec3 sel=vec3(.235,.215,.222)*(.80+.40*n2)*(.90+.2*n3), tra=vec3(.66,.58,.47)*(.84+.30*n3), pra=mix(vec3(.115,.175,.060),vec3(.205,.250,.095),n2)*(.84+.32*n3), gh=vec3(.50,.42,.32)*(.86+.28*n3);
 float verde=smoothstep(0.,16.,min(min(p.x-10.,372.-p.x),min(p.y+150.,300.-p.y))); vec3 k=mix(sel*vec3(1.35,1.25,1.15),pra*mix(1.,.90+.2*n2,verde),max(verde,smoothstep(.50,.58,n1))); { vec2 g=p/30., c=floor(g), o=(g-c-.5)*30.-(vec2(caR(c),caR(c+9.))-.5)*16.; po=exp(-dot(o,o)/42.)*.85*(1.-.72*verde); } /* the town: streets, gardens here and there, a lamp every thirty metres */
 vec2 q=p-vec2(${PZ[0].toFixed(1)},${PZ[1].toFixed(1)}); float z=abs(q.y), e=length(q/vec2(50.6,46.)), zona=smoothstep(0.,6.,min(min(p.x-30.,322.-p.x),min(p.y+46.,236.-p.y)));
 if (zona>0.) { po*=1.-zona; float xs=(fract((p.x-61.)/28.+.5)-.5)*28., pa=max(riga(z-25.,1.5,fw),riga(xs,1.3,fw)*step(15.,z)), si=max(riga(abs(z-25.)-2.3,.45,fw),riga(abs(xs)-2.1,.45,fw)*step(27.5,z));
  vec3 g=mix(pra*(.92+.16*step(.5,fract(p.x/7.))),gh,pa); g=mix(g,vec3(.060,.115,.042)*(.7+.6*n3),si*(1.-pa)); po+=.9*exp(-(xs*xs+(z-25.)*(z-25.))/46.)*step(18.,z); /* (a lamp where two paths meet) */
  float xl=(fract((p.x-${VIALE.da}.)/${VIALE.passo}.+.5)-.5)*${VIALE.passo}., via=step(z,15.)*step(p.x,166.); vec3 v=mix(sel*1.05,tra,max(max(riga(z-14.5,.5,fw),riga(z-9.,.22,fw)),max(riga(z,.55,fw),riga(xl,.25,fw)*step(z,9.)))); g=mix(g,v,via); po+=via*1.25*exp(-(xl*xl+(z-11.8)*(z-11.8))/30.)*step(47.,p.x)*step(p.x,159.);
  if (e<1.42) { float a=atan(q.y/46.,q.x/50.6), r=abs(fract(a*16./6.2831853+.5)-.5)*6.2831853/16.*e*48., li=max(riga(r,.42,fw)*step(.10,e),max(max(riga((e-.30)*48.,.45,fw),riga((e-.62)*48.,.45,fw)),riga((e-.94)*48.,.7,fw)));
   vec3 o=mix(sel*.98,tra,max(li,step(e,.10))); o=mix(o,tra*.78,smoothstep(.965,.975,e)*smoothstep(1.20,1.19,e)); g=mix(g,o,smoothstep(1.34,1.33,e)); po+=.55*exp(-pow((e-1.06)*48.,2.)/90.)+.40*exp(-e*e*14.4); }
  if (p.x>222.&&p.x<266.&&z<46.) { g=mix(g,mix(sel,tra,.55+.45*step(.5,fract((p.x-222.)/2.6))),smoothstep(1.,1.02,e)); po=max(po,.5); }
  k=mix(k,g,zona); }
 float f=smoothstep(185.,250.,vTr.z); diffuseColor.rgb=k*(1.-f); luceT=diffuseColor.rgb*uSeT*(vec3(1.,.60,.27)*po*1.5+vec3(.15,.14,.13))+uPr*f; }`).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=luceT;'); }; m.customProgramCacheKey = () => 'terra roma'; return m; }
// punti: the points of the road, [x, z, direction, metre], every twelve metres
export function terra(punti, [x0, x1, z0, z1]) { const P = 16, R = 262, G = new THREE.Group(), nx = Math.ceil((x1 - x0) / P), nz = Math.ceil((z1 - z0) / P), N = nx + 1, n = N * (nz + 1), D = new Float32Array(n).fill(1e9), I = new Int16Array(n), Y = new Float32Array(n).fill(18.7), M = terraM();
  punti.forEach(([x, z], k) => { const a = Math.max(0, Math.ceil((x - R - x0) / P)), b = Math.min(nx, Math.floor((x + R - x0) / P)), c = Math.max(0, Math.ceil((z - R - z0) / P)), d = Math.min(nz, Math.floor((z + R - z0) / P)); for (let j = c; j <= d; j++) for (let i = a; i <= b; i++) { const q = (x0 + i * P - x) ** 2 + (z0 + j * P - z) ** 2, w = j * N + i; if (q < D[w]) { D[w] = q; I[w] = k; } } });
  const piano = (x, z) => x < 20 ? 0 : sstep(-70, -36, z) * sstep(290, 240, z) * sstep(390, 326, x); // (the square is flat, whatever the hill behind it does)
  for (let w = 0; w < n; w++) { const d = D[w] = Math.sqrt(D[w]); if (d > R) continue; const x = x0 + (w % N) * P, z = z0 + Math.floor(w / N) * P, [px, pz, h, s] = punti[I[w]], l = (x - px) * Math.cos(h) - (z - pz) * Math.sin(h); Y[w] = lerp(heightAt(s, Math.sign(l) * d), 18.9, sstep(205, R, d)); }
  for (let t = 0; t < 3; t++) { const A = Y.slice(); for (let j = 1; j < nz; j++) for (let i = 1; i < nx; i++) { const w = j * N + i, k = D[w] > R ? 0 : sstep(75, 125, D[w]); if (k) Y[w] = lerp(A[w], (A[w - 1] + A[w + 1] + A[w - N] + A[w + N]) / 4, k); } } // (where two roads of different height meet, a slope and not a step)
  const p = new Float32Array(n * 3), L = new Float32Array(n), T = {}; for (let w = 0; w < n; w++) { const x = x0 + (w % N) * P, z = z0 + Math.floor(w / N) * P; p.set([x, lerp(Y[w], 20.08, piano(x, z)) - 0.25, z], w * 3); L[w] = D[w]; }
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * N + i, b = a + 1, c = a + N, d = c + 1, m = Math.min(D[a], D[b], D[c], D[d]); if (m > R - 8) continue; const k = m < 104 ? Math.floor(punti[I[a]][3] / 160) : 'f' + Math.floor(i * 3 / nx) + Math.floor(j * 3 / nz); (T[k] ||= []).push(a, c, b, b, c, d); }
  const g0 = new THREE.BufferGeometry(); g0.setAttribute('position', new THREE.BufferAttribute(p, 3)); g0.setAttribute('lungi', new THREE.BufferAttribute(L, 1)); g0.setIndex(Object.values(T).flat()); g0.computeVertexNormals(); const qui = [];
  for (const k in T) { const g = new THREE.BufferGeometry(), b = new THREE.Box3(), v = new THREE.Vector3(); for (const a in g0.attributes) g.setAttribute(a, g0.attributes[a]); g.setIndex(T[k]); for (const w of T[k]) b.expandByPoint(v.fromArray(p, w * 3)); g.boundingBox = b; g.boundingSphere = b.getBoundingSphere(new THREE.Sphere()); const m = new THREE.Mesh(g, M); m.userData.keep = true; G.add(m); if (k[0] !== 'f') qui.push([+k, m]); }
  // near the nest the square lies on the ground of the road itself, one step higher
  { const X = [44, 44.01, 60, 78, 96, 120], Z = [-46, -20, 6, 32, 58, 79.9, 80.1, 109.9, 110.1, 140, 172, 204, 236], q = [], ix = []; Z.forEach((z, j) => X.forEach((x, i) => { q.push(x, i ? 20.0 : 19.8, z); if (i && j) { const a = (j - 1) * X.length + i - 1, b = a + 1, c = a + X.length, d = c + 1; ix.push(a, c, b, b, c, d); } })); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(q, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(q.map((_, i) => i % 3 === 1 ? 1 : 0), 3)); g.setAttribute('lungi', new THREE.Float32BufferAttribute(new Float32Array(q.length / 3), 1)); g.setIndex(ix); const m = new THREE.Mesh(g, M); m.receiveShadow = true; m.userData.keep = true; G.add(m); }
  const quota = (x, z) => { const a = clamp((x - x0) / P, 0, nx - 1.001), b = clamp((z - z0) / P, 0, nz - 1.001), i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, h = (k, l) => p[((j + l) * N + i + k) * 3 + 1]; return lerp(lerp(h(0, 0), h(1, 0), u), lerp(h(0, 1), h(1, 1), u), v); };
  let t0 = -9; return { g: G, quota, guarda(T) { if (T >= t0 && T - t0 < 0.25) return; t0 = T; const vivi = new Set(); for (const o of scene.children) if (o.userData.ciR !== undefined) vivi.add(o.userData.ciR); for (const [c, m] of qui) m.visible = !vivi.has(c); } }; }

// two rows of houses, the second one taller, as if it stood on its hill: [x, z, turn, height, which palazzo]
export function corona({ lungo, cleared, parco, dentro, vicino }) {
  const F = [], r = i => (i * 0.61803) % 1; let n = 0;
  for (let s = 6; s < lungo; s += isMobile ? 21 : 18) for (const sd of [-1, 1]) {
    if (!cleared(s, sd) || sd > 0 && s < 215) continue; const pk = parco(s);
    for (const [d0, k] of pk ? [[113, 0.95], [142, 1.25]] : [[49, 0.86], [79, 1.12]]) { n++; const d = d0 + 9 * r(n), q = s + 7 * r(n * 3 + 1), p = worldAt(q, sd * d); if (vicino(p.x, p.z) < d0 - 3 || dentro(p.x, p.z) || F.some(o => Math.hypot(o[0] - p.x, o[1] - p.z) < 19)) continue; pathAt(q, tp); F.push([p.x, p.z, Math.atan2(Math.sin(tp.h) * sd, Math.cos(tp.h) * sd) + (r(n * 7) - 0.5) * 0.3, k * (0.92 + 0.22 * r(n * 5)), n % 6]); } }
  return F;
}

// ---------- the two giants astride the road (art/blender/roma_giganti.py, art/giganti_pacco.py) ----------
// «La Lupa»: the bronze she-wolf of the Capitol, forty metres high, and the road passes under her belly. In place of the twins two chicks ask for food: in Latin «pulli» means just that. She follows the kart with her head.
// «La Bocca della Verità»: the marble mask at the top of the last climb. The road goes in at its mouth, which opens when somebody comes; in the evening two lamps light it from below.
// da, a: from where to where the houses stand back and make a square.
export const GIGANTI = { lupa: { s: 1010, da: 926, a: 1036 }, bocca: { s: 3862, da: 3798, a: 3886 } };
const uGi = { uCo: { value: segnaposto }, uNo: { value: segnaposto }, uGr: { value: grana }, uSe: sera, uTe: { value: new THREE.Vector3() }, uCd: { value: new THREE.Vector2() }, uAl: { value: new THREE.Vector4() }, uBo: { value: 0.8 }, uOc: { value: 0 } }, GI = {};
// what moves: the neck and the head of the wolf, her tail, the wings and the heads of the two chicks (aT says which part a point belongs to; the places of the chicks are those of the packer)
const PIEGA = `attribute float aT; uniform vec3 uTe; uniform vec2 uCd; uniform vec4 uAl;
mat3 rX(float a){ float s=sin(a), c=cos(a); return mat3(1.,0.,0., 0.,c,s, 0.,-s,c); }
mat3 rY(float a){ float s=sin(a), c=cos(a); return mat3(c,0.,-s, 0.,1.,0., s,0.,c); }
mat3 rZ(float a){ float s=sin(a), c=cos(a); return mat3(c,s,0., -s,c,0., 0.,0.,1.); }
mat3 lupa(inout vec3 p){ mat3 B=mat3(1.);
  if(aT>110.){ bool z=aT<120.5; vec3 o=z?vec3(-14.3,2.3,2.3):vec3(14.,2.3,2.3); mat3 Y=rY(z?-.35:.40); vec3 l=((p-o)*Y)/.9; float e=sign(l.x), k=smoothstep(1.55,2.4,abs(l.x)), t=smoothstep(3.6,4.9,l.y)*(1.-k), a=z?uAl.x:uAl.y, b=z?uAl.z:uAl.w;
    mat3 W=rZ(e*k*a)*rX(t*b); vec3 h=k>.001?vec3(e*1.5,3.2,0.):vec3(0.,4.4,.1); l=h+W*(l-h); l.y*=1.+.12*b; B=Y*W*transpose(Y); p=o+Y*l*.9; }
  else if(aT>.5){ float t=aT*.01; B=rY(uTe.x*t)*rX(uTe.y*t)*rZ(uTe.z*t); vec3 o=vec3(-17.5,24.5,1.); p=o+B*(p-o); }
  else if(aT<-.5){ float t=-aT*.01; B=rZ(uCd.x*t)*rX(uCd.y*t); vec3 o=vec3(21.5,26.,.6); p=o+B*(p-o); }
  return B; }
`, MASCHERA = 'uniform float uBo;\nvec3 parla(vec3 p){ float a=abs(p.x); p.y-=3.3*uBo*smoothstep(24.5,13.,p.y)*smoothstep(0.,10.5,p.y)*smoothstep(17.5,7.,a); p.y+=.9*(1.-uBo)*smoothstep(23.8,26.8,p.y)*smoothstep(32.5,29.,p.y)*smoothstep(16.5,11.,a); return p; }\n'; // (the upper lip comes down and goes up again, and the brows with it)
const scolpito = (chiave, testa, muove, luci) => { const m = new THREE.MeshStandardMaterial({ roughness: 0.9, metalness: 0, shadowSide: THREE.DoubleSide }); m.customProgramCacheKey = () => chiave; m.onBeforeCompile = sh => { Object.assign(sh.uniforms, uGi);
  sh.vertexShader = testa + 'attribute vec2 aQ; varying vec2 vQ; varying vec3 vP, vX, vY, vZ;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vQ=aQ; vP=position; { mat3 gB=mat3(1.); ' + muove + ' vX=normalMatrix*gB[0]; vY=normalMatrix*gB[1]; vZ=normalMatrix*gB[2]; }');
  sh.fragmentShader = 'uniform sampler2D uCo, uNo, uGr; uniform float uSe, uOc; varying vec2 vQ; varying vec3 vP, vX, vY, vZ; vec3 nS; float mB, gF;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { diffuseColor.rgb=texture2D(uCo,vQ).rgb; nS=normalize(texture2D(uNo,vQ).rgb*2.-1.); { float q=(diffuseColor.r-diffuseColor.g)/max(diffuseColor.r,.02); mB=max(max(step(.5,vQ.y),step(.75,vQ.x)*step(.25,vQ.y))*smoothstep(-.06,.10,q),smoothstep(.20,.30,q)); } // (on the sheet the upper half is the wolf, a square under it the chicks: bronze wherever it is not green; on the stone only the letters)
    vec3 w=abs(nS); w*=w; w/=w.x+w.y+w.z; vec4 g=texture2D(uGr,vP.zy*.17)*w.x+texture2D(uGr,vP.xz*.17)*w.y+texture2D(uGr,vP.xy*.17)*w.z, f=texture2D(uGr,vP.zy*.63+.3)*w.x+texture2D(uGr,vP.xz*.63+.3)*w.y+texture2D(uGr,vP.xy*.63+.3)*w.z; gF=g.r*.5+f.g*.5;
    diffuseColor.rgb*=mix(1.,.62+.76*gF,smoothstep(95.,24.,length(vViewPosition))*mix(.85,.5,mB)); }`)
   .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(.90,.40+.28*gF,mB);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=.78*mB;')
   .replace('#include <normal_fragment_maps>', 'normal=normalize(vX*nS.x+vY*nS.y+vZ*nS.z);')
   .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + luci)
   .replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb*(1.-metalnessFactor),vec3(.004)); float q=dot(a,vec3(.25,.60,.15)); a=mix(vec3(q),a,.34)*vec3(1.10,1.,.90); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*(1.+.45*max(normal.z,0.))*mix(1.,.55,mB); }`); }; return m; };
const bronzoM = scolpito('roma lupa', PIEGA, 'gB=lupa(transformed);', ''), marmoM = scolpito('roma bocca', MASCHERA, 'transformed=parla(transformed);', `{ vec3 a=vec3(-17.,1.,16.)-vP, b=vec3(17.,1.,16.)-vP, c=vec3(0.,7.,-2.4)-vP; float da=dot(a,a), db=dot(b,b), dc=dot(c,c);
  vec3 l=vec3(1.,.64,.28)*1.25*(max(dot(nS,a),0.)/sqrt(da)/(1.+da*.0034)+max(dot(nS,b),0.)/sqrt(db)/(1.+db*.0034))+vec3(1.,.46,.14)*1.7*max(dot(nS,c),0.)/sqrt(dc)/(1.+dc*.016); totalEmissiveRadiance+=diffuseColor.rgb*l*uSe;
  vec2 e=(vec2(abs(vP.x),vP.y)-vec2(8.,23.15))/vec2(3.7,2.2); totalEmissiveRadiance+=vec3(1.,.50,.12)*uOc*smoothstep(1.06,.5,length(e))*smoothstep(3.4,-2.4,vP.z)*1.5; }`); // (two lamps on the ground, one inside the mouth, the eyes)
const lupaO = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); lupaO.onBeforeCompile = sh => { Object.assign(sh.uniforms, uGi); sh.vertexShader = PIEGA + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n lupa(transformed);'); }; lupaO.customProgramCacheKey = () => 'roma lupa ombra';
const scolpita = q => { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), u = colonne(q.u, q.n, 2, Uint16Array), U = new Float32Array(u.length); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) U[i] = u[i] / 32768;
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(U, 2)); if (q.c) g.setAttribute('aT', new THREE.BufferAttribute(Float32Array.from(colonne(q.c, q.n, 1, Int8Array)), 1)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); g.boundingSphere.radius += 3; return g; };
let giganti = null; export const gigantiVesti = () => [bronzoM, marmoM], gigantiLoad = () => giganti ||= fetch(new URL('./modelli/roma_giganti.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('giganti'); const d = JSON.parse(await testo(r, 'modelli/roma_giganti.json')), [a, b] = await Promise.all([figura(d.foto[0], true), figura(d.foto[1])]); a.anisotropy = b.anisotropy = 4; uGi.uCo.value = a; uGi.uNo.value = b; allaScheda(a); allaScheda(b); for (const k in d.forme) GI[k] = scolpita(d.forme[k]); }).catch(e => { giganti = null; throw e; });
export function gigante(m) { const g = new THREE.Group(), L = m.id === 'lupa', o = new THREE.Mesh(GI[m.id], L ? bronzoM : marmoM); o.rotation.y = PI; /* it looks at who arrives */ o.castShadow = o.receiveShadow = true; o.userData.keep = true; o.userData.vivo = 1; if (L) o.customDepthMaterial = lupaO; g.add(o); const te = uGi.uTe.value, al = uGi.uAl.value;
  return vivi(g, (T, st, dt) => { const d = m.s - st.s, q = Math.min(1, dt * 2.4); o.visible = d > -46 && d < (L ? 330 : 250); if (!o.visible) return;
    if (L) { const X = 23.8 - st.u, Z = Math.max(10, d - 2.6), k = sstep(175, 100, d), giu = clamp(Math.atan2(31, Math.hypot(X, Z)) - 0.265, 0, 0.42); te.x += (k * clamp(Math.atan2(X, Z) - 0.167, -0.1, 0.5) + 0.05 * Math.sin(T * 0.7) - te.x) * q; te.y += (k * giu + 0.03 * Math.sin(T * 0.9 + 1) - te.y) * q; te.z = 0.03 * Math.sin(T * 0.53);
      uGi.uCd.value.set(0.10 * Math.sin(T * 1.6) + 0.05 * Math.sin(T * 2.7 + 1), 0.06 * Math.sin(T * 1.1)); const f = i => sstep(-0.1, 0.5, Math.sin(T * 1.3 + i * 2.1)); al.set(0.12 * Math.sin(T * 2) + 0.42 * f(0) * Math.sin(T * 14), 0.12 * Math.sin(T * 2 + 2) + 0.42 * f(1) * Math.sin(T * 15 + 1), 0.13 * f(0.4) * Math.sin(T * 7), 0.13 * f(1.4) * Math.sin(T * 7.7 + 2)); }
    else { const viene = d < 86 && d > -16; uGi.uBo.value += ((viene ? 0 : 0.80 + 0.12 * Math.sin(T * 0.9)) - uGi.uBo.value) * Math.min(1, dt * (viene ? 3.2 : 1.1)); uGi.uOc.value += ((d < 125 && d > -16 ? 1 : 0.15) - uGi.uOc.value) * q; } }); }
