// The Origini course, the dawn of people. Two very old trees lean over the road where the valley of people begins, under them two snakes are twisted like a strand of DNA, and a family
// of mammoths crosses with its little one. Then, past the Neanderthals and the crest of the hill, the sun comes up at the end of the road, and in front of it one great cell of light divides in two.
// In each half somebody is curled up: mitochondrial Eve on the left, Y-chromosome Adam on the right. They uncurl, stand up as tall as towers, step aside and let the road pass
// between them, while the strand of DNA that tied them together stretches from hand to hand above our heads. From those hands a mitochondrion (left lane) and a Y chromosome
// (right lane) come down to whoever wants them. (Every mitochondrion of today comes from one woman, every Y from one man: both lived in Africa, tens of thousands of years apart.)
// Models: art/blender/origini_due.py, teste_eden.py, mammut_corsa.py. Every design is original.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, isMobile, sstep, lerp, clamp, rng } from './core.js';
import { build, cartoon } from './modelli.js';
import { V3, tex, timeU } from './strade.js';
import { snella } from './leggero.js';
import { vesti } from './tempo.js';
import { scrivi, lungo } from './valle.js';
import { crown, cut, spray } from './alberi.js';

export const IDS7 = 'eden eva adamo cromo boa boa_coda boa_testa'.split(' '), EDEN = 4104, GIG = 4526;
const K = 22, INSIEME = 13.6, VIA = 27, DONO = GIG - 5, CORSIA = 5.7; // how big the two are, how far from the middle they are born and where they end up; where their gifts come down
// the mammoths: metre, size, from where to where (left is +) while we come near, step
const FAMIGLIA = [[4160, 2.25, -8, 20, 0], [4172, 2.05, -18, 4.4, 1.7], [4176.6, 1.0, -22, -0.2, 3], [4185, 1.95, -26, -14.2, 4.5]], INIZIO = 172, ARRIVO = 6;
export const pienoEden = (s, u) => Math.abs(s - EDEN) < 14 && Math.abs(u) < 36 || s > GIG - 150 && s < GIG + 26 && Math.abs(u) < (Math.abs(s - GIG) < 24 ? 48 : 30) || s > 4152 && s < 4194 && Math.abs(u) < 34;
const tp = {}, hAt = s => { pathAt(s, tp); return tp.h; };

// ==================== the two giants ====================
// Their legs bend in the graphics card (the models stand upright): hips, knees, and a step to the side. While they are born they are dark shapes with a golden edge; then they take their colours
const uG = { uSil: { value: 1 }, uOro: { value: new THREE.Color(1.0, 0.60, 0.22) } };
const GAMBE = `uniform vec4 uPo; mat3 pX(float a){ float c=cos(a), s=sin(a); return mat3(1.,0.,0., 0.,c,s, 0.,-s,c); }
void piega(inout vec3 p, inout vec3 n){ float l=p.x>0.?1.:-1., wk=smoothstep(.57,.39,p.y), wh=smoothstep(.99,.78,p.y), a=(l>0.?uPo.z:uPo.w)*wh*smoothstep(0.,.06,abs(p.x)), c=cos(a), s=sin(a); vec3 k=vec3(0.,.48,0.), h=vec3(0.,.90,0.); vec2 o=vec2(l*.087,.88);
 mat3 A=pX(uPo.y*wk), B=pX(-uPo.x*wh); mat2 R=mat2(c,s,-s,c); p.xy=R*(p.xy-o)+o; n.xy=R*n.xy; p=B*(A*(p-k)+k-h)+h; n=B*(A*n); }\n`;
const pelle = po => { const m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.62 }), 0.52, 0.6), f = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { f.call(m, sh, r); Object.assign(sh.uniforms, uG);
    if (po) { sh.uniforms.uPo = po; sh.vertexShader = GAMBE + sh.vertexShader.replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n vec3 pG=position; piega(pG,objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed=pG;'); }
    sh.fragmentShader = 'uniform float uSil; uniform vec3 uOro;\n' + sh.fragmentShader.replace('#include <opaque_fragment>', `{ float b=pow(1.-clamp(abs(dot(normal,normalize(vViewPosition))),0.,1.),2.4); outgoingLight=mix(outgoingLight+uOro*b*.30,vec3(.030,.013,.020)+uOro*b*1.05,uSil); }
#include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'gigante' + (po ? 1 : 0); return m; };
const PALMO = [[0.215, 1.20, 0.330], [-0.275, 1.30, 0.335]], CHI = [[1, 'd', 's'], [-1, 's', 'd']]; // where the palm that holds the strand is; side of the road, the arm that waves, the arm that holds
// the cell of light round each of them
const cellaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, fog: false, toneMapped: false, uniforms: { uA: { value: 0 }, uVi: timeU }, vertexShader: 'varying vec3 vN, vV, vP; uniform float uVi; void main(){ vec3 p=position*(1.+.030*sin(uVi*1.3+position.y*3.)+.022*sin(uVi*1.9+position.x*4.)); vec4 w=modelViewMatrix*vec4(p,1.); vN=normalize(normalMatrix*normal); vV=normalize(-w.xyz); vP=p; gl_Position=projectionMatrix*w; }',
  fragmentShader: 'varying vec3 vN, vV, vP; uniform float uA, uVi; void main(){ float f=1.-abs(dot(normalize(vN),normalize(vV))), b=pow(f,2.8), v=.5+.5*sin(vP.x*5.+uVi*.6+2.*sin(vP.y*4.-uVi*.4)); gl_FragColor=vec4(mix(vec3(1.,.50,.16),vec3(1.,.90,.66),b)*(.07+.05*v+.85*b)*uA,1.);\n#include <colorspace_fragment>\n}' });
// The strand from hand to hand: one drawing that the graphics card stretches between two points. One thread is hers and golden, the other is his and blue
const uF = { uA: { value: V3() }, uB: { value: V3() }, uGiu: { value: 4 }, uVi: timeU }, GIRI = 5.5;
const FILO = `attribute vec4 aD; attribute float aE; uniform vec3 uA, uB; uniform float uGiu, uVi;
vec3 asse(float t){ return mix(uA,uB,t)-vec3(0.,(uGiu+.35*sin(uVi*1.1+t*5.))*4.*t*(1.-t),0.); }
vec3 elica(float t,float g){ vec3 F=normalize(asse(t+.012)-asse(t-.012)), W=normalize(cross(F,vec3(0.,1.,0.))), N=cross(W,F); float a=t*${(GIRI * 6.2832).toFixed(3)}+uVi*.8+g*3.1416, r=2.05*min(1.,.04+min(t,1.-t)*15.); return asse(t)+r*(cos(a)*N+sin(a)*W); }\n`;
const FILO_N = `float t=aD.x; vec3 P, Z, S=elica(t,aD.y); vec3 C=asse(t), N1, B1; if(aD.w>5.){ P=S; Z=normalize(elica(t+.004,aD.y)-S); N1=S-C; N1=normalize(N1-dot(N1,Z)*Z); } else { Z=normalize(C-S+vec3(1e-4)); P=mix(S,C,aD.w); N1=asse(t+.01)-C; N1=normalize(N1-dot(N1,Z)*Z); }
 B1=cross(Z,N1); vec3 objectNormal=cos(aD.z)*N1+sin(aD.z)*B1; P+=objectNormal*aE;`;
const filoM = (() => { const m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.34 }), 0.55, 0.5), f = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { f.call(m, sh, r); Object.assign(sh.uniforms, uF); sh.vertexShader = FILO + sh.vertexShader.replace('#include <beginnormal_vertex>', FILO_N).replace('#include <begin_vertex>', 'vec3 transformed=P;'); }; m.customProgramCacheKey = () => 'filo dei giganti'; return m; })();
function filoGeo() { const D = [], E = [], C = [], I = [], N = isMobile ? 110 : 150, q = isMobile ? 7 : 9, c = new THREE.Color(), due = [new THREE.Color(0xffb03c), new THREE.Color(0x4f9dff)], BASI = [[0xffc93c, 0x49c76a], [0x49c76a, 0xffc93c], [0xff6a5c, 0x9a7aff], [0x9a7aff, 0xff6a5c]], r = rng(19);
  const anelli = (L, lati) => { const v0 = E.length; L.forEach(([t, g, w, e, k], i) => { for (let j = 0; j < lati; j++) { D.push(t, g, j / lati * 6.2832, w); E.push(e); C.push(k.r, k.g, k.b); if (i) { const a = v0 + (i - 1) * lati + j, b = v0 + (i - 1) * lati + (j + 1) % lati; I.push(a, b, a + lati, b, b + lati, a + lati); } } }); };
  for (const g of [0, 1]) anelli(Array.from({ length: N + 1 }, (_, i) => [i / N, g, 9, 0.44, c.copy(due[g]).multiplyScalar(0.88 + 0.14 * Math.sin(i * 0.9)).clone()]), q);
  for (let k = 2; k < 47; k++) { const b = BASI[r() * 4 | 0]; for (const g of [0, 1]) { const x = new THREE.Color(b[g]); anelli([[k / 48, g, 0, 0.21, x], [k / 48, g, 1, 0.21, x]], 5); } }
  const G = new THREE.BufferGeometry(), a = (n, L, k) => G.setAttribute(n, new THREE.BufferAttribute(new Float32Array(L), k)); a('position', new Array(E.length * 3).fill(0), 3); a('normal', new Array(E.length * 3).fill(0), 3); a('aD', D, 4); a('aE', E, 1); a('color', C, 3); G.setIndex(I); return G; }
// their names, painted in the air: always the same size on the screen, so that they can be read from afar
const LN = isMobile ? 0.315 : 0.36, nome = (a, b, seme) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false, toneMapped: false, fog: false, sizeAttenuation: false, map: tex(1024, 420, (g, w, h) => { for (const [t, y, z0] of [[a, 34, 210], [b, 292, 100]]) { let z = z0; while (lungo(t, z) > w - 60) z--; scrivi(g, t, w / 2, y, z, '#2c0d05', rng(seme), 0.38); scrivi(g, t, w / 2, y, z, '#ffeab6', rng(seme), 0.19); } }) })); s.scale.set(LN, LN * 420 / 1024, 1); s.center.set(0.5, 0); s.renderOrder = 9; return s; };
let aloneT = null; const alone = () => aloneT ||= tex(128, 128, (g, w) => { const q = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); q.addColorStop(0, 'rgba(255,255,255,.75)'); q.addColorStop(0.35, 'rgba(255,255,255,.28)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, w, w); });
const chiarore = (col, k) => { const a = new THREE.Sprite(new THREE.SpriteMaterial({ map: alone(), color: col, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false })); a.scale.setScalar(k); a.renderOrder = 4; return a; };
// what they hand over: it glows by itself
const lucente = (D, col) => { const g = build(D, { shadow: false }), m = cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.35 }), 0.95, 0.9), b = new THREE.Box3(), q = V3(), n = new THREE.Group(); g.traverse(o => { if (o.isMesh && !(o.userData.g?.a < 0.98)) o.material = m; }); b.setFromObject(g); b.getSize(q); const k = 1 / Math.max(q.x, q.y, q.z); b.getCenter(q); g.position.copy(q).multiplyScalar(-k); g.scale.setScalar(k); n.add(g, chiarore(col, 2.3)); return n; };

// the crowns of the two trees: cards of leaves over soft clumps, along the whole arch
const CHIOME = [-1, 1].flatMap(s => [[s * 20.6, 9.6, 2.8, 2.5, 1.9, 13], [s * 19.4, 12.6, -2.2, 3.1, 2.1, 19], [s * 17.2, 14.6, 2.0, 3.3, 2.2, 21], [s * 14.2, 16.4, -2.4, 3.3, 2.1, 21], [s * 11.4, 17.7, 1.8, 3.3, 2.1, 21], [s * 8.2, 18.8, -1.8, 3.2, 2.0, 19], [s * 5.0, 19.5, 1.4, 3.1, 1.9, 18], [s * 1.6, 19.9, -1.0, 2.9, 1.8, 16]]);
let chiomaM = null;

let G = null, X = null, T = 0;
export function edenPosa(radice, D) {
  G = new THREE.Group(); radice.add(G); X = { gig: [], doni: [], fam: [], detto: 0, passi: 0 };
  const sta = (o, s, u, y, ry, k = 1) => { const p = worldAt(s, u); o.position.set(p.x, y, p.z); o.rotation.y = hAt(s) + ry; o.scale.setScalar(k); G.add(o); return o; }, y0 = Math.min(heightAt(EDEN, 20.5), heightAt(EDEN, -20.5)) - 0.35;
  X.arco = sta(vesti(build(D.eden), 'corteccia'), EDEN, 0, y0, Math.PI); chiomaM ||= cut(spray(41, 92, 44, 31, 26, 8, 380, ['#d8302a', 0.02]), {}, 0.7); { const m = new THREE.Mesh(crown(61, CHIOME, 3.5), chiomaM); m.castShadow = true; X.arco.add(m); }
  // Eve and Adam: hips, knees and side steps are four numbers for each
  const sfera = new THREE.SphereGeometry(1, 40, 28); X.gig = ['eva', 'adamo'].map((id, i) => { const po = { value: new THREE.Vector4() }, g = sta(build(D[id], { mats: { '': pelle(null) } }), GIG, CHI[i][0] * VIA, roadY(GIG), Math.PI, K * (i ? 1.04 : 1)); for (const m of g.children) if (m.isMesh) { m.material = pelle(po); m.frustumCulled = false; }
    const c = new THREE.Mesh(sfera, cellaM); c.renderOrder = 5; const n = nome(...(i ? ['ADAMO', 'CROMOSOMICO', 23] : ['EVA', 'MITOCONDRIALE', 5])); G.add(c, n); return { g, po: po.value, c, n, k: K * (i ? 1.04 : 1), i }; });
  X.filo = new THREE.Mesh(filoGeo(), filoM); X.filo.frustumCulled = false; G.add(X.filo); X.alba = chiarore(0xff9a3a, 150); X.alba.renderOrder = 1; G.add(X.alba);
  X.doni = [[lucente(D.mitocondrio, 0xffa04a), 3.5], [lucente(D.cromo, 0x4aa8ff), 3.9]].map(([o, k], i) => { G.add(o); return { o, k, i, t: -1 }; });
  // the family of mammoths
  for (const [s, k, a, b, f] of FAMIGLIA) { const g = vesti(build(D.mammut_corsa), 'pelo'); g.scale.setScalar(k); const x = new THREE.Box3().setFromObject(g), lod = snella(g, ['proboscide', 'coda', 'gamba_as', 'gamba_ad', 'gamba_ps', 'gamba_pd'].map(n => g.userData.parts[n]), 0.07); G.add(g); X.fam.push({ g, lod, s, k, a, b, f, u: a, y: null, l: (x.max.z - x.min.z) / 2, c: (x.max.z + x.min.z) / 2, tocco: 0 }); }
  G.traverse(o => { if (o.isMesh) o.userData.keep = true; });
}
export function edenVia() { if (X) X.filo.geometry.dispose(); G = X = null; }
const va = V3(), vb = V3(), vc = V3();
export function edenTick(dt, st, bots, corre, fai, cam) {
  if (!X) return; T += dt; const s = st.s, qui = s > EDEN - 400 && s < GIG + 40; G.visible = qui; if (!qui) { if (s < EDEN - 400) { X.detto = X.passi = 0; for (const d of X.doni) d.t = -1; for (const m of X.fam) m.tocco = 0; } return; }
  const d = GIG - s, gig = d > -30, h = hAt(GIG), y0 = roadY(GIG); X.filo.visible = gig && d < 330; X.alba.visible = gig;
  uG.uSil.value = 1 - sstep(196, 142, d); cellaM.uniforms.uA.value = sstep(362, 318, d) * sstep(140, 196, d);
  if (gig) { const p = worldAt(GIG + 80, 0); X.alba.position.set(p.x, y0 + 30, p.z); X.alba.material.opacity = 0.62 * sstep(372, 300, d) * sstep(24, 110, d); }
  // the birth: one cell, two cells, the feet on the ground, two long steps to the side
  const c = 1 - sstep(238, 148, d), terra = sstep(226, 162, d), x = sstep(158, 62, d), via = x - Math.sin(x * 4 * Math.PI) / (4 * Math.PI) * 0.85, apre = Math.pow(Math.sin(Math.PI * ((x * 2) % 1)), 1.3), p = 0.66 * c, th = 2.18 * c, fi = 2.44 * c, saluta = sstep(128, 96, d);
  X.gig.forEach(o => { const { g, k, i } = o, [sd, alza, porge] = CHI[i], P = g.userData.parts, vede = gig && d < 372; g.visible = vede; o.c.visible = vede && d > 142; o.n.visible = vede && d < 308 && d > 118; if (!vede) return;
    const u = sd * lerp(INSIEME * sstep(326, 246, d), VIA, via), w = worldAt(GIG, u, va), r = Math.sin(T * 0.95 + i * 1.4), yc = y0 + 27 + 1.1 * Math.sin(T * 0.7 + i), terreno = lerp(y0, heightAt(GIG, u), sstep(15, 19, Math.abs(u))) - 0.3;
    const ys = terreno - k * (0.90 * Math.cos(p) - (0.42 * Math.cos(th) + 0.48 * Math.cos(th - fi)) * (1 - 0.034 * apre)), yf = yc - k * (1.02 * Math.cos(p) - 0.10 * Math.sin(p)), av = (1 - terra) * k * (1.02 * Math.sin(p) + 0.10 * Math.cos(p)), gira = h + Math.PI + sd * (0.06 + 0.36 * via + 0.22 * sstep(46, 8, d) + 1.45 * sstep(0.25, 0.95, c)); // curled up they face each other, as twins do; they turn to us as they stand up
    g.position.set(w.x - Math.sin(gira) * av, lerp(yf, ys, terra), w.z - Math.cos(gira) * av); g.rotation.set(p + 0.012 * r, gira, sd * -0.05 * apre + 0.010 * Math.sin(T * 0.7 + i), 'YXZ'); o.po.set(th + p, fi, 0.27 * apre, -0.27 * apre);
    P.testa.rotation.set(0.80 * c - 0.20 * sstep(178, 150, d) * sstep(112, 136, d) + 0.36 * sstep(118, 56, d) + 0.02 * r, clamp(Math.atan2(sd * VIA - st.u, Math.max(d, 12)) - 0.42, -0.4, 0.6) * sd * sstep(90, 40, d), 0.04 * r); P['avambraccio_' + alza].rotation.set(1.42 * c, 0, (alza === 'd' ? 1 : -1) * 0.36 * saluta * Math.sin(T * 3.1 + i * 1.3)); P['braccio_' + alza].rotation.set(0.30 * c, 0, (alza === 'd' ? 1 : -1) * 0.05 * Math.sin(T * 1.5 + i)); P['braccio_' + porge].rotation.x = 0.26 * c + 0.03 * r;
    o.c.position.set(w.x, lerp(yc, y0 + 21, terra), w.z); o.c.scale.setScalar(19.5 * sstep(366, 318, d) * (1 + 0.45 * sstep(196, 142, d)));
    g.updateMatrixWorld(true); g.localToWorld((i ? uF.uB : uF.uA).value.set(...PALMO[i]));
    if (o.n.visible) { const D0 = Math.max(20, d + (cam ? st.s - s + 9 : 9)), l = clamp(Math.abs(u), (LN / 2 + 0.012) * D0, isMobile ? Math.max((LN / 2 + 0.012) * D0, 0.205 * D0) : 1e3), q = worldAt(GIG, sd * l, vb), alto = g.position.y + k * lerp(1.52, 1.86, 1 - c) + 0.022 * D0; o.n.position.set(q.x, Math.min(alto, (cam ? cam.position.y : y0 + 5) + 0.25 * D0), q.z); o.n.material.opacity = sstep(308, 272, d) * sstep(118, 138, d); } });
  if (gig) { const L = lerp(52, 15, c), a = uF.uA.value.distanceTo(uF.uB.value); uF.uGiu.value = a < L ? Math.min(12.5, Math.sqrt(0.375 * a * (L - a))) + 0.5 : 0.5; } // the cord they were born with grows as they part
  if (corre && gig) { const n = x > 0.47 ? x > 0.97 ? 2 : 1 : 0; if (n > X.passi) { X.passi = n; const w = worldAt(GIG, VIA); vc.set(w.x, y0, w.z); fai.tonfo(Math.max(60, d), vc); } }
  // the gifts: they come down from the hands to the two lanes and wait there; whoever goes through one takes it
  X.doni.forEach(q => { const o = q.o, sd = q.i ? -1 : 1, e = sstep(124, 52, d); o.visible = gig && d < 150 && q.t < 1; if (!o.visible) return; va.copy((q.i ? uF.uB : uF.uA).value); va.y += 2.6; const w = worldAt(DONO, sd * CORSIA); vb.set(w.x, roadY(DONO) + 2.9 + 0.25 * Math.sin(T * 2.4 + q.i), w.z); va.lerp(vb, e); va.y += 5 * Math.sin(Math.PI * e);
    if (corre && q.t < 0 && Math.abs(DONO - s) < 2.6 && !st.fly && Math.abs(st.u - sd * CORSIA) < 4.3) q.t = 0;
    if (q.t >= 0) { q.t = Math.min(1, q.t + dt / 0.30); const w = worldAt(s + 0.6, st.u), z = q.t * q.t * (3 - 2 * q.t); va.lerp(vb.set(w.x, roadY(s) + 2.2 + (st.hopY || 0), w.z), z); va.y += 1.6 * Math.sin(Math.PI * q.t); if (q.t >= 1) fai.dono(q.i); }
    o.position.copy(va); o.rotation.set(0.25 * Math.sin(T * 1.3 + q.i), T * 1.3, 0.2 * Math.sin(T * 1.7)); o.scale.setScalar(q.k * sstep(150, 128, d) * (1 + 0.5 * (1 - e)) * (1 + 0.05 * Math.sin(T * 4 + q.i)) * (q.t > 0 ? 1 - 0.6 * q.t : 1)); });
  // the two old trees and their snakes
  { const A = X.arco.userData.parts, lin = (n, f) => { const l = A['lingua_' + n], w = Math.sin(T * 1.9 + f) > 0.35; l.scale.z = w ? 0.75 + 0.35 * Math.sin(T * 38) : 0.05; }; X.arco.visible = s < EDEN + 26;
    if (X.arco.visible) { A.testa_a.rotation.set(0.14 * Math.sin(T * 1.1), 0.30 * Math.sin(T * 0.7), 0.10 * Math.sin(T * 0.9)); A.testa_b.rotation.set(0.14 * Math.sin(T * 1.0 + 2), 0.30 * Math.sin(T * 0.63 + 1), 0.10 * Math.sin(T * 1.05 + 1)); lin('a', 0); lin('b', 2.2); } }
  // the mammoths: the leader is already on the road when they come into sight, the mother and the little one are in the middle when we get there, the last one waits and trumpets
  const vede = s > FAMIGLIA[0][0] - 170 && s < FAMIGLIA[3][0] + 24; X.fam.forEach((m, i) => { const g = m.g; g.visible = vede; if (!vede) return; const d = m.s - s; m.lod(d > (isMobile ? 62 : 110)); const k = clamp((INIZIO - d) / (INIZIO - ARRIVO), 0, 1.25), u1 = lerp(m.a, m.b, k), v = dt > 0 ? (u1 - m.u) / dt : 0; m.v = lerp(m.v || 0, clamp(v, 0, 9), 1 - Math.exp(-dt * 5)); m.u = Math.abs(u1 - m.u) > 12 ? u1 : lerp(m.u, u1, 1 - Math.exp(-dt * 9)); const w = clamp(m.v / 3.5, 0, 1), F = m.passo = (m.passo || m.f) + m.v * dt * 1.15 / Math.sqrt(m.k), u = m.u, y = (heightAt(m.s, u - m.l * 0.6) + heightAt(m.s, u + m.l * 0.6)) / 2; m.y = m.y == null ? y : lerp(m.y, y, 1 - Math.exp(-dt * 6)); const p = worldAt(m.s, u), P = g.userData.parts, z = 0.42 * w;
    g.position.set(p.x, m.y - 0.08 + 0.10 * m.k * w * Math.abs(Math.sin(F)), p.z); g.rotation.set(0.03 * w * Math.sin(F * 2), hAt(m.s) + Math.PI / 2 + (i === 3 ? 0.35 * sstep(70, 25, d) : 0), 0.035 * w * Math.sin(F), 'YXZ'); P.gamba_as.rotation.x = z * Math.sin(F); P.gamba_ad.rotation.x = z * Math.sin(F + Math.PI); P.gamba_ps.rotation.x = z * Math.sin(F + 4.2); P.gamba_pd.rotation.x = z * Math.sin(F + 1.06); P.coda.rotation.set(0.15 + 0.15 * Math.sin(T * 3 + i), 0, 0.35 * Math.sin(T * 4 + i)); const su = i === 3 ? sstep(60, 34, d) : i === 2 ? 0.75 : 0.12; P.proboscide.rotation.set(lerp(0.10 + 0.14 * Math.sin(T * 1.6 + i), -1.25 + 0.16 * Math.sin(T * 9), su), 0.18 * Math.sin(T * 1.2 + i * 2), 0);
    if (corre && i > 0 && i < 3 && !m.tocco && !st.air && !st.fly && Math.abs(d) < 1.4 + 0.55 * m.k && Math.abs(st.u - (u + m.c)) < m.l + 0.9) { m.tocco = 1; const lato = i === 1 && st.u > u + m.c ? 1 : -1; fai.mammut(u + m.c + lato * (m.l + 1.3)); } });
  if (corre && X.detto < 1 && s > FAMIGLIA[3][0] - 58) { X.detto = 1; fai.barrito(); }
}
// for the rivals: the free way nearest to where they want to go, round the mammoths on the road
export function edenVarco(s, u) { if (!X || s < FAMIGLIA[0][0] - 46 || s > FAMIGLIA[2][0] + 3) return null; const L = X.fam.filter(m => m.s > s - 3 && m.s < s + 50 && Math.abs(m.u) < 15); if (!L.length) return null; let b = null; for (let x = -8.6; x < 8.7; x += 1.72) { const libero = Math.min(...L.map(m => Math.abs(x - m.u - m.c) - m.l - 1.3)); if (libero > 0 && (b == null || Math.abs(x - u) < Math.abs(b - u))) b = x; } return b ?? -8.4; }
