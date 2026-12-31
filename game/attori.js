// Jointed figures (art/blender/ballo_jazz.py) drawn in one go. A figure has ten bones: a leading dancer is one mesh whose bones are moved by hand
// (pupazzo), a crowd is one mesh for everybody (folla): the graphics card itself works out the steps, the processor only says who is falling.
import * as THREE from 'three';
import { cartoon } from './modelli.js';
import { semplifica } from './leggero.js';

export const OSSA = ['corpo', 'braccio_s', 'braccio_d', 'avambraccio_s', 'avambraccio_d', 'coscia_s', 'coscia_d', 'stinco_s', 'stinco_d', 'gonna'];
const PADRE = { avambraccio_s: 'braccio_s', avambraccio_d: 'braccio_d', stinco_s: 'coscia_s', stinco_d: 'coscia_d', bocca: 'testa' }, OSSE = [...OSSA, 'testa', 'bocca'], fatte = {}; // who sings has a head that turns and a mouth as well (the crowd does not)
// one geometry for the whole figure: the bone of each point in skinIndex, in aRMC.x how much it takes the colour of the dress
function intera(D) { return fatte[D.id] ||= (() => {
  let n = 0, k = 0; for (const { geo } of D.groups) { n += geo.attributes.position.count; k += geo.index ? geo.index.count : geo.attributes.position.count; }
  const P = new Float32Array(n * 3), N = new Float32Array(n * 3), C = new Float32Array(n * 3), S = new Uint8Array(n * 3), X = new Float32Array(n * 4), W = new Float32Array(n * 4), I = new Uint32Array(k); let v = 0, i = 0;
  for (const gr of D.groups) { const A = gr.geo.attributes, c = A.position.count, p = D.piv[gr.part] || [0, 0, 0], b = Math.max(0, OSSE.indexOf(gr.part)), ix = gr.geo.index; for (let j = 0; j < c; j++) { const o = (v + j) * 3; for (let a = 0; a < 3; a++) { P[o + a] = A.position.array[j * 3 + a] + p[a]; N[o + a] = A.normal.array[j * 3 + a]; C[o + a] = A.color.array[j * 3 + a]; } S[o] = gr.k === 'veste' ? 255 : 0; X[(v + j) * 4] = b; W[(v + j) * 4] = 1; } for (let j = 0; j < (ix ? ix.count : c); j++) I[i++] = v + (ix ? ix.array[j] : j); v += c; }
  const g = new THREE.BufferGeometry(), F = (q, m, z) => new THREE.BufferAttribute(q, m, z); g.setAttribute('position', F(P, 3)); g.setAttribute('normal', F(N, 3)); g.setAttribute('color', F(C, 3)); g.setAttribute('aRMC', F(S, 3, true)); g.setAttribute('skinIndex', F(X, 4)); g.setAttribute('skinWeight', F(W, 4)); g.setIndex(F(I, 1)); g.computeBoundingSphere(); return g; })(); }
const poche = {}; export const figura = (D, cella) => !cella ? intera(D) : poche[D.id + cella] ||= semplifica(intera(D), cella, false, 1);
const pelle = (own, rim, r = 0.55) => cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: r }), own, rim);
const dopo = (m, f, nome) => { const prima = m.onBeforeCompile; m.onBeforeCompile = (sh, r) => { prima.call(m, sh, r); f(sh); }; m.customProgramCacheKey = () => nome; return m; };

// ---------- the leading dancers ----------
const tinte = {}; function pelleDi(own, rim) { return tinte[own + '_' + rim] ||= dopo(pelle(own, rim), sh => { sh.vertexShader = 'attribute vec3 aRMC; attribute vec3 aVe;\n' + sh.vertexShader.replace('#include <color_vertex>', '#include <color_vertex>\n vColor.rgb *= mix(vec3(1.), aVe, aRMC.x);'); }, 'pupazzo'); }
export function pupazzo(D, { tinta = 0xffffff, cella = 0, own = 0.34, rim = 0.5, k = 1 } = {}) {
  const base = figura(D, cella), g = new THREE.BufferGeometry(), c = new THREE.Color(tinta), n = base.attributes.position.count, V = new Float32Array(n * 3); for (const q in base.attributes) g.setAttribute(q, base.attributes[q]); g.setIndex(base.index); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 0.95, 0), 1.6); for (let i = 0; i < n; i++) V.set([c.r, c.g, c.b], i * 3); g.setAttribute('aVe', new THREE.BufferAttribute(V, 3));
  const o = {}, L = OSSE.map(q => { const b = o[q] = new THREE.Bone(); b.name = q; return b; }), piv = q => D.piv[q] || [0, 0, 0]; for (const q of OSSE) { const p = piv(q), a = PADRE[q] || (q === 'corpo' ? null : 'corpo'), w = a ? piv(a) : [0, 0, 0]; o[q].position.set(p[0] - w[0], p[1] - w[1], p[2] - w[2]); if (a) o[a].add(o[q]); }
  const m = new THREE.SkinnedMesh(g, pelleDi(own, rim)); m.add(o.corpo); m.updateMatrixWorld(true); m.bind(new THREE.Skeleton(L)); m.boundingSphere = g.boundingSphere; m.castShadow = true; m.receiveShadow = false; m.userData.keep = true; m.scale.setScalar(k); m.userData.o = o; m.userData.y0 = o.corpo.position.y; return m; }

// ---------- the crowd ----------
// iF = phase, energy of the dance (0 still, 1 wild), angle of the fall, arms in the air. The steps follow uB, the beat of the band
export const battitoU = { value: 0 };
const MOSSE = `attribute vec4 skinIndex; attribute vec3 aRMC; attribute vec4 iF; uniform float uB; uniform vec3 uPv[10];
  vec3 rx(vec3 p, float a){ float c=cos(a), s=sin(a); return vec3(p.x, c*p.y-s*p.z, s*p.y+c*p.z); } vec3 rz(vec3 p, float a){ float c=cos(a), s=sin(a); return vec3(c*p.x-s*p.y, s*p.x+c*p.y, p.z); } vec3 ry(vec3 p, float a){ float c=cos(a), s=sin(a); return vec3(c*p.x+s*p.z, p.y, -s*p.x+c*p.z); }
  vec3 mossa(vec3 p, float k){ float b=skinIndex.x+.1, t=(uB+iF.x)*3.14159265, e=iF.y, su=iF.w; float batte=abs(sin(t)), lento=sin(t*.5), q=sin(t*.25); // k = 1 for points, 0 for directions
    if(b>1. && b<5.){ float l=(b<2.||(b>3.&&b<4.))?1.:-1.; vec3 o=l>0.?uPv[1]:uPv[2]; p-=o*k; if(b>3.){ vec3 g=(l>0.?uPv[3]:uPv[4])-o; p-=g*k; p=rx(p,-(.35+.75*(.5+.5*sin(t+l)))*e); p+=g*k; } float apri=mix(.12,1.35+.85*sin(t*.5+l*1.2)*sign(q+.2),e); apri=mix(apri,2.75+.22*sin(t*2.+l),su); p=rx(p,-.35*e*sin(t+l*1.57)); p=rz(p,l*apri); p+=o*k; }
    else if(b>5. && b<9.){ float l=(b<6.||(b>7.&&b<8.))?1.:-1.; vec3 o=l>0.?uPv[5]:uPv[6]; float al=max(0.,l*sin(t))*e*(1.-su); p-=o*k; if(b>7.){ vec3 g=(l>0.?uPv[7]:uPv[8])-o; p-=g*k; p=rx(p,al*(.55+.35*lento)); p+=g*k; } p=rx(p,-al*1.05); p=rz(p,l*al*.18); p+=o*k; }
    else if(b>9.){ p-=uPv[9]*k; float gi=max(0.,uPv[9].y*0.+(-p.y)); p=ry(p,.35*sin(t*.5)*e); p.xz*=1.+(.16+.16*batte)*e*smoothstep(0.,.45,gi); p+=uPv[9]*k; }
    p=ry(p,.40*sin(t*.5)*e); p=rz(p,.10*lento*e); p.y+=.13*batte*e*k; p=rx(p,-iF.z); return p; }`;
const follaM = {}; function pelleFolla(D) { return follaM[D.id] ||= dopo(pelle(0.40, 0.55), sh => { sh.uniforms.uB = battitoU; sh.uniforms.uPv = { value: OSSA.map(q => new THREE.Vector3(...(D.piv[q] || [0, 0, 0]))) }; sh.vertexShader = MOSSE + '\n' + sh.vertexShader.replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n objectNormal=mossa(objectNormal,0.);').replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed=mossa(transformed,1.);')
  .replace('#include <color_vertex>', 'vColor.rgb = color.rgb;\n#ifdef USE_INSTANCING_COLOR\n vColor.rgb *= mix(vec3(1.), instanceColor.xyz, aRMC.x);\n#endif'); }, 'folla' + D.id); }
// a long line of things: fine models for the few that are close, coarse ones for the rest, nothing behind the camera. Two draws for each surface, however many they are.
// L = [{ s, m: Matrix4, c: Color, f: phase }]; pezzi = [{ fine, rada, mat, tinto }]; vicino, dietro = metres ahead and behind drawn with the fine model
export function schiera(sc, L, pezzi, { vicino = 58, dietro = 12, balla = false, ombra = false } = {}) {
  L.sort((x, y) => y.s - x.s); L.forEach((o, i) => { o.i = i; }); const n = L.length; let mx = 1; for (let a = 0, b = 0; a < n; a++) { while (b < n && L[a].s - L[b].s < vicino + dietro) b++; mx = Math.max(mx, b - a); }
  const buf = (k, q) => new THREE.InstancedBufferAttribute(new Float32Array(k * q), q), VM = buf(mx, 16), VC = buf(mx, 3), LM = buf(n, 16), LC = buf(n, 3), VF = balla && buf(mx, 4), LF = balla && buf(n, 4), vic = [], lon = [];
  L.forEach((o, i) => { o.m.toArray(LM.array, i * 16); if (o.c) o.c.toArray(LC.array, i * 3); if (balla) LF.setXYZW(i, o.f, 1, 0, 0); }); for (const q of [VM, VC, VF, LF]) q && q.setUsage(THREE.DynamicDrawUsage);
  const fai = (geo, mat, tinto, M, C, F, k) => { let g = geo; if (F) { g = new THREE.BufferGeometry(); for (const q of ['position', 'normal', 'color', 'aRMC', 'skinIndex']) g.setAttribute(q, geo.attributes[q]); g.setIndex(geo.index); g.setAttribute('iF', F); } const m = new THREE.InstancedMesh(g, mat, 1); m.instanceMatrix = M; if (tinto) m.instanceColor = C; m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = ombra && k; m.userData.keep = true; m.userData.nome = 'schiera'; sc.add(m); return m; };
  for (const p of pezzi) { vic.push(fai(p.fine, p.mat, p.tinto, VM, VC, VF, 1)); if (p.rada) lon.push(fai(p.rada, p.mat, p.tinto, LM, LC, LF, 0)); }
  let i0 = 0, i1 = 0; return { L,
    vedi(s) { let a = 0; while (a < n && L[a].s > s + vicino) a++; let b = a; while (b < n && L[b].s > s - dietro) b++; for (const m of lon) { m.count = a; m.visible = a > 0; } for (const m of vic) { m.count = b - a; m.visible = b > a; } if (a === i0 && b === i1) return; i0 = a; i1 = b;
      VM.array.set(LM.array.subarray(a * 16, b * 16)); VC.array.set(LC.array.subarray(a * 3, b * 3)); VM.needsUpdate = VC.needsUpdate = true; if (balla) { VF.array.set(LF.array.subarray(a * 4, b * 4)); VF.needsUpdate = true; } },
    stato(i, x, y, z, w) { LF.setXYZW(i, x, y, z, w); LF.needsUpdate = true; if (i >= i0 && i < i1) { VF.setXYZW(i - i0, x, y, z, w); VF.needsUpdate = true; } },
    sposta(i, m) { m.toArray(LM.array, i * 16); LM.needsUpdate = true; if (i >= i0 && i < i1) { m.toArray(VM.array, (i - i0) * 16); VM.needsUpdate = true; } }, // one of them is no longer where it was
    nascondi() { for (const m of vic) m.visible = false; for (const m of lon) m.visible = false; } }; }
export const danzatori = (D, fine, rada) => [{ fine: figura(D, fine), rada: figura(D, rada), mat: pelleFolla(D), tinto: true }];
