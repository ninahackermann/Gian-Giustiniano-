// The Jazz course: for two hundred metres the road is a giant guitar lying in a small green valley. One sees the whole of it from above, gliding, and lands
// on the neck; every fret that goes by plays the string under the wheels, and every string that is crossed rings and shakes; then the strings carry the
// kart over the sound hole, open and lit from inside, and there the whole chord rings out. From the shaking strings a few little notes rise and vanish.
// Model: art/blender/chitarra_jazz.py: all but the strings, which are made here because they move, and the grain of the wood, drawn here so that it stays sharp
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, clamp, lerp, rng, CHITARRA as C } from './core.js';
import { loadModel } from './modelli.js';
import { vicina, gradino } from './strumenti.js';
import { nota } from './note.js';

const V = THREE.Vector3, tp = {}, SU = 0.035, SC = C.ponte - C.capo, UC = i => (i - 2.5) * 3.4, FRET = Array.from({ length: 21 }, (_, n) => C.capo + SC * (1 - 2 ** (-n / 12))); // the frets are where they are on a real guitar
const APERTE = [40, 45, 50, 52, 55, 59], GROSSE = [0.135, 0.12, 0.105, 0.09, 0.078, 0.07]; // the strings from right to left, as whoever arrives from the headstock sees them
let D = null, chiesto = null, G = null, X = null, T = 0;
export const chitarraLoad = () => chiesto ||= loadModel('jazz_chitarra').then(d => { D = d; }).catch(e => { chiesto = null; throw e; });
export function chitarraVia(sc) { if (!G) return; sc.remove(G); G.traverse(o => { if (o.isMesh) o.geometry.dispose(); }); G = X = null; }

// ---------- the wood: fine lines that run along the strings and wander a little; the drawing repeats without a seam ----------
function venature(scuro) { const W = 512, H = 1024, c = document.createElement('canvas'), r = rng(scuro ? 91 : 17), linea = new Float32Array(W + 1); c.width = W; c.height = H; const x2 = c.getContext('2d'), im = x2.createImageData(W, H), d = im.data;
  for (let x = 0; x < W;) { const l = scuro ? 9 + r() * 46 : 19 + r() * 21, f = scuro ? 0.10 + 0.42 * r() : 0.5 + 0.5 * r(); for (let k = 0; k < l && x < W; k++, x++) linea[x] = scuro ? f * Math.sin(Math.PI * k / l) : f * (k / l) ** 3.2; } linea[W] = linea[0]; // growth rings: slowly darker, then a clear edge
  const fib = Float32Array.from({ length: W * 17 }, () => r()), F = (x, y) => { const j = Math.floor(y), t = y - j, a = fib[(j % 16) * W + x], b = fib[((j + 1) % 16) * W + x]; return a + (b - a) * t * t * (3 - 2 * t); }, TAU = 6.28318;
  for (let y = 0; y < H; y++) { const v = y / H, on = 5 * Math.sin(TAU * v + 1) + 2.2 * Math.sin(TAU * v * 3 + 4), yf = v * 16; for (let x = 0; x < W; x++) { const xx = ((x + on) % W + W) % W, i = xx | 0, a = lerp(linea[i], linea[i + 1], xx - i), f = F(x, yf), l = 1 - (scuro ? 0.46 : 0.26) * a - (scuro ? 0.16 : 0.09) * f, k = (y * W + x) * 4; d[k] = 255 * l; d[k + 1] = 255 * l * (1 - 0.06 * a); d[k + 2] = 255 * l * (1 - 0.14 * a); d[k + 3] = 255; } }
  x2.putImageData(im, 0, 0); if (scuro) { x2.lineWidth = 1; for (let i = 0; i < 900; i++) { const x = r() * W, y = r() * H, l = 8 + r() * 34; x2.strokeStyle = `rgba(20,8,4,${0.14 + 0.26 * r()})`; x2.beginPath(); x2.moveTo(x, y); x2.lineTo(x + 0.6, y + l); x2.stroke(); } } // the pores of the dark wood
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }
let MAT = null; const uT = { value: 0 }, uV = { value: Array.from({ length: 6 }, () => new THREE.Vector4(-99, 0, 0, 0)) }, uK = { value: new THREE.Vector4(-999, 0, 0, 0) }; // uV: when it was plucked, from which metre, how much. uK: where the kart is (along, across), how much it weighs on the strings, is it over the hole?
function materiali() { const chiaro = venature(false), scuro = venature(true), M = (o, id, own = 0.10) => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, ...o }); m.onBeforeCompile = sh => { sh.uniforms.uK = uK; sh.vertexShader = 'attribute float aX; varying float vX;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vX=aX;'); sh.fragmentShader = 'uniform vec4 uK; varying float vX;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*(${own.toFixed(2)}${id === 'perla' ? '+.85*uK.z*exp(-pow((vX-uK.x-5.)/9.,2.))' : ''});`); }; m.customProgramCacheKey = () => 'chit' + id; return m; }; // the mother-of-pearl lights up where the kart is passing
  return { abete: M({ map: chiaro, roughness: 0.34, envMapIntensity: 0.55 }, 'legno', 0.26), palissandro: M({ map: scuro, roughness: 0.46, envMapIntensity: 0.5 }, 'legno', 0.26), mogano: M({ map: scuro, roughness: 0.36, envMapIntensity: 0.6 }, 'legno', 0.26), lucido: M({ roughness: 0.16, envMapIntensity: 0.8 }, 'liscio'), oro: M({ roughness: 0.28, metalness: 0.6 }, 'oro', 0.55), perla: M({ roughness: 0.26 }, 'perla', 0.16), interno: new THREE.MeshBasicMaterial({ vertexColors: true, map: chiaro, side: THREE.DoubleSide }) }; }

// the model is straight: here every point of it is laid along the road, with its bends and its slope; the grain follows the strings
function stendi(geo) { const P = geo.attributes.position, N = geo.attributes.normal, n = P.count, g = new THREE.BufferGeometry(), p = new Float32Array(n * 3), q = new Float32Array(n * 3), uv = new Float32Array(n * 2), a = new Float32Array(n), v = new V(); g.setAttribute('color', geo.attributes.color); g.setIndex(geo.index);
  for (let i = 0; i < n; i++) { const x = P.getX(i), u = -P.getZ(i), s = C.s + x, w = worldAt(s, u); pathAt(s, tp); p.set([w.x, roadY(s) + SU + P.getY(i), w.z], i * 3); a[i] = x; uv.set([(Math.abs(N.getY(i)) > 0.5 ? u : P.getY(i)) / 8, x / 34], i * 2);
    const pe = (roadY(s + 3) - roadY(s - 3)) / 6, e = N.getX(i) - N.getY(i) * pe, b = N.getZ(i), sh = Math.sin(tp.h), ch = Math.cos(tp.h); v.set(sh * e - ch * b, N.getY(i), ch * e + sh * b).normalize(); q.set([v.x, v.y, v.z], i * 3); }
  for (const [k, d, z] of [['position', p, 3], ['normal', q, 3], ['uv', uv, 2], ['aX', a, 1]]) g.setAttribute(k, new THREE.BufferAttribute(d, z)); g.computeBoundingSphere(); return g; }

// ---------- the strings ----------
const cordaM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.30, metalness: 0.55 }); cordaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uT, uV, uK });
  sh.vertexShader = 'attribute vec2 aC; attribute vec2 aL; uniform float uT; uniform vec4 uV[6]; uniform vec4 uK; varying float vL;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
    vec4 vb=uV[int(aC.y+.5)]; float e=uT-vb.x, on=step(0.,e)*vb.z, q=clamp((aC.x-vb.y)/(${C.ponte.toFixed(1)}-vb.y),0.,1.), w=36.+5.*aC.y, en=on*exp(-e*1.5);
    transformed.xz+=aL*.44*en*(sin(3.14159*q)*cos(w*e)+.32*sin(6.28318*q)*cos(w*2.*e+1.));
    float d=aC.x-uK.x, du=abs((aC.y-2.5)*3.4-uK.y); transformed.y-=uK.z*(.26*exp(-d*d/9.)*(1.-smoothstep(1.3,2.7,du))+.34*uK.w*exp(-d*d/70.)*(1.-smoothstep(3.,7.,du)));
    vL=en*(.32*sin(3.14159*q)+1.5*exp(-pow((aC.x-vb.y-e*125.)/5.,2.))*step(aC.x,${C.ponte.toFixed(1)}));`);
  sh.fragmentShader = 'varying float vL;\n' + sh.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.24+vec3(1.,.76,.36)*vL;'); };
function corde() { const P = [], N = [], K = [], A = [], L = [], I = [], R = 6, n = isMobile ? 72 : 110, bronzo = new THREE.Color(0xc98f4e), ferro = new THREE.Color(0xdfe2e8);
  for (let i = 0; i < 6; i++) { const u = UC(i), sd = Math.sign(u), e = Math.abs(u), [xm, um] = e > 8 ? [19.4, 13.4] : e > 5 ? [12, 13.4] : [4.6, 13.6], F = [[xm, sd * um, 0.98], [C.capo - 0.5, u, 0.30]]; for (let j = 1; j <= n; j++) F.push([C.capo + SC * j / n, u, 0.30 + 0.05 * j / n]); F.push([198.6, u, 0.10]); const k0 = P.length / 3, c = i < 4 ? bronzo : ferro; // each one goes to its peg without crossing the others
    F.forEach(([x, uu, y], j) => { const s = C.s + x, w = worldAt(s, uu); pathAt(s, tp); const lx = Math.cos(tp.h), lz = -Math.sin(tp.h), r = GROSSE[i]; for (let k = 0; k < R; k++) { const a = k / R * 6.28318, co = Math.cos(a), si = Math.sin(a); P.push(w.x + lx * co * r, roadY(s) + SU + y + si * r, w.z + lz * co * r); N.push(lx * co, si, lz * co); K.push(c.r, c.g, c.b); A.push(x, i); L.push(lx, lz); if (j) { const a0 = k0 + (j - 1) * R + k, a1 = k0 + (j - 1) * R + (k + 1) % R; I.push(a0, a1, a0 + R, a1, a1 + R, a0 + R); } } }); }
  const g = new THREE.BufferGeometry(); for (const [k, d, z] of [['position', P, 3], ['normal', N, 3], ['color', K, 3], ['aC', A, 2], ['aL', L, 2]]) g.setAttribute(k, new THREE.Float32BufferAttribute(d, z)); g.setIndex(I); g.computeBoundingSphere(); const m = new THREE.Mesh(g, cordaM); m.castShadow = !isMobile; return m; }
// over the hole: the sound itself holds the kart up, with thin rings of light under the wheels
const uB = { value: new THREE.Vector3() }, onde = new THREE.ShaderMaterial({ uniforms: { uT, uB }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 vP; void main(){ vP=position.xz; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }', fragmentShader: `uniform float uT; uniform vec3 uB; varying vec2 vP; void main(){ float d=length(vP-uB.xy), r=length(vP), a=uB.z*pow(.5+.5*sin(d*2.3-uT*13.),3.)*exp(-d*.17)*smoothstep(${C.rb.toFixed(1)},${(C.rb - 2).toFixed(1)},r); gl_FragColor=vec4(vec3(1.,.78,.40)*a*.55,1.);\n#include <colorspace_fragment>\n}` });

export function chitarraPosa(sc) { chitarraVia(sc); if (!D) return false; MAT ||= materiali(); G = new THREE.Group(); X = { u: 0, x: -999, n: 0, coda: [], bots: new Map(), colpo: -9 }; for (const v of uV.value) v.set(-99, 0, 0, 0);
  for (const q of D.groups) { const m = new THREE.Mesh(stendi(q.geo), MAT[q.part]); m.receiveShadow = q.part !== 'interno'; G.add(m); } X.c = corde(); G.add(X.c);
  const s = C.s + C.buca, p = worldAt(s, 0), o = X.o = new THREE.Mesh(new THREE.CircleGeometry(C.rb - 0.1, 40).rotateX(-Math.PI / 2), onde); pathAt(s, tp); o.position.set(p.x, roadY(s) + 0.06, p.z); o.rotation.set(-Math.atan((roadY(s + 6) - roadY(s - 6)) / 12), tp.h, 0, 'YXZ'); o.renderOrder = 4; o.visible = false; G.add(o); G.visible = false; sc.add(G); return true; }

// a string is plucked: i which one, x where it is stopped, a how much it shakes, tra in how many seconds
const pizzica = (i, x, a, tra = 0) => uV.value[i].set(T + tra, x, a, 0), sotto = u => clamp(Math.round(u / 3.4 + 2.5), 0, 5);
// fai: { accordo(), chitarra(note, how loud, in how many seconds), basso(...) }. It says whether the band has to play softly
export function chitarraTick(dt, st, bots, corre, fai) {
  if (!G) return false; T += dt; uT.value = T; const x = st.s - C.s, prima = X.x, u0 = X.u; X.x = x; X.u = st.u; G.visible = x > -640 && x < C.l + 70; if (!G.visible) return false;
  const terra = (st.hopY || 0) + (st.rampY || 0) < 0.6, su = corre && terra && x > C.capo && x < C.ponte, buca = Math.abs(x + 1 - C.buca) < C.rb, m = uK.value; m.set(x + 1, st.u, m.z + ((su ? 1 : 0) - m.z) * (1 - Math.exp(-dt * 14)), m.w + ((buca ? 1 : 0) - m.w) * (1 - Math.exp(-dt * 12)));
  uB.value.set(st.u, x + 1 - C.buca, m.w * (su ? 1 : 0)); X.o.visible = uB.value.z > 0.02; MAT.interno.color.setScalar(0.60 + 0.30 * Math.exp(-(T - X.colpo) * 2.2) * (T > X.colpo ? 1 : 0));
  // the rivals make the strings shake too, without a sound
  for (const b of bots) { if (!b.on || b.hy > 0.6) continue; const q = b.s - C.s; if (q < C.capo || q > FRET[20]) continue; let n = 0; while (n < 20 && FRET[n + 1] <= q) n++; if (X.bots.get(b) !== n) { X.bots.set(b, n); const i = sotto(b.u); if (T - uV.value[i].x > 0.25) pizzica(i, FRET[n], 0.55); } }
  if (su && x - prima < 30) { const ac = fai.accordo(), i = sotto(st.u); let n = 0; while (n < 20 && FRET[n + 1] <= x + 1) n++; const fermo = FRET[Math.min(n, 20)];
    // the frets: under the wheels the finger moves up the neck, and it plucks like a guitarist who plays with four fingers
    if (n !== X.n && x < FRET[20] + 3) { pizzica(i, fermo, 1); fai.chitarra(gradino((n >> 1) + (n & 1 ? 2 : 0), APERTE[i], ac), 0.80 + 0.12 * (n % 4 === 0), 0); if (n % 3 === 1) nota(st.s + 12, UC(i), 0.5, { v: st.v * 0.92, verso: UC(i) + (n & 1 ? 3 : -3), su: 5.2, k: 0.62, dura: 1.5 }); } X.n = n;
    // the strings that are crossed while steering
    for (let k = 0; k < 6; k++) { const a = u0 - UC(k), b = st.u - UC(k); if (a * b < 0 && !(k === i && T - uV.value[k].x < 0.12)) { pizzica(k, fermo, 1.15); fai.chitarra(gradino(2 + (n >> 1), APERTE[k], ac), 0.85, 0); nota(st.s + 9, UC(k), 0.5, { v: st.v * 0.92, verso: UC(k) + 3 * Math.sign(b), su: 5.6, k: 0.66, dura: 1.6 }); } }
    // the hole: all six, one after the other, and the notes come out from inside
    const orlo = C.buca - C.rb; if (prima < orlo && x >= orlo) { X.colpo = T; for (let k = 0; k < 6; k++) { pizzica(k, C.capo, 1.25, k * 0.045); fai.chitarra(vicina([41, 48, 53, 57, 60, 65][k], ac), 0.78, k * 0.045); X.coda.push([T + 0.10 + k * 0.10, k]); } fai.basso(vicina(36, ac), 0.9, 0); }
  }
  while (X.coda.length && X.coda[0][0] <= T) { const [, k] = X.coda.shift(); nota(C.s + C.buca + 4 + k * 2, [-6, 5, -2, 8, -9, 1][k], -1.5, { v: st.v * 0.86, verso: [-11, 9, -4, 13, -14, 3][k], su: 9 + 1.6 * (k & 1), k: 0.95, dura: 2.3 }); }
  if (corre && terra && prima < C.ponte && x >= C.ponte) { const ac = fai.accordo(); fai.chitarra(vicina(77, ac), 0.8, 0); fai.chitarra(vicina(84, ac), 0.5, 0.09); }
  return corre && terra && x > C.capo - 6 && x < C.ponte + 8; }
export const chitarraProva = () => ({ T, V: uV.value.map(v => v.toArray()), K: uK.value.toArray(), x: X && X.x });
