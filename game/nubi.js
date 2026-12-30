// The stretch of the island course among the clouds: the road ends at the top of the steepest hill and the kart bounces from cloud to cloud,
// high above the sea, up to the way down on the other side. The clouds are pictures of real volumes (art/blender/isola/nuvole.py), all in one
// piece for each stretch of road, already in order from the farthest to the nearest; they turn towards whoever looks and take the colour of the hour.
import * as THREE from 'three';
import { pietra, pietraLoad } from './roccia.js'; import { worldAt, roadY, pathAt, heightAt, vnoise, rng, lerp, sstep, isMobile, GFX, DS, rumoreU, scene } from './core.js'; import { NOISE, timeU } from './strade.js';
import { ALTRI } from './rimbalzi.js';
import { anticipa } from './rete.js';

export const tele = { value: null }; let chiesta = null;
export const nubiLoad = () => chiesta ||= import('./modelli/nuvole.js').then(m => new Promise((ok, no) => { const i = new Image(); i.onerror = no; i.onload = () => { const t = new THREE.Texture(i); t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 2; t.premultiplyAlpha = false; t.needsUpdate = true; tele.value = t; M.visible = true; ok(); }; i.src = m.default; })).catch(e => { chiesta = null; throw e; });
// left, top, width, height of each cloud in the picture (1024 x 820), and where its top is (0..1 from below)
const T = [[0, 0, 512, 208, 0.64], [512, 0, 512, 208, 0.64], [0, 212, 512, 400, 0.72], [512, 212, 512, 400, 0.72], [0, 616, 512, 200, 0.55], [512, 616, 512, 200, 0.6]];
export const luceNubi = { uS: { value: new THREE.Color(1, 0.97, 0.9) }, uO: { value: new THREE.Color(0.45, 0.58, 0.85) }, uP: { value: new Array(16).fill(0) }, uA: { value: new Array(16).fill(0) } }; // uP: how much each cloud goes up and down, uA: how much it has come open under the wheels (0..1)
const M = new THREE.ShaderMaterial({ fog: true, transparent: true, depthWrite: false, uniforms: Object.assign(THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), { tN: tele, tNz: rumoreU }, luceNubi),
  vertexShader: `uniform float uP[16],uA[16]; attribute vec4 qd; attribute vec4 dt; varying vec2 vU; varying float vF, vV, vA;
#include <fog_pars_vertex>
void main(){ vU=uv; vF=dt.y; vec3 r=normalize(vec3(viewMatrix[0][0],0.,viewMatrix[2][0])), u=normalize(vec3(viewMatrix[0][1]*.45,1.,viewMatrix[2][1]*.45)); float k=0.; vA=0.; if(dt.x>=0.){ k=uP[int(dt.x+.5)]; vA=uA[int(dt.x+.5)]; } vec3 p=position+r*qd.x*(1.-k*.10+vA*.16)+u*qd.y*(1.-vA*.10)+vec3(0.,k,0.); vec4 mvPosition=viewMatrix*vec4(p,1.); vV=smoothstep(2.5,9.,-mvPosition.z); gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
  fragmentShader: `uniform sampler2D tN; uniform vec3 uS,uO; varying vec2 vU; varying float vF, vV, vA;
${NOISE}
#include <fog_pars_fragment>
void main(){ vec4 t=texture2D(tN,vU); float a=t.a*vV; if(vA>0.){ vec2 q=vU*vec2(26.,21.); float n=vn(q)*.55+vn(q*2.7+9.)*.30+vn(q*6.1)*.15; a*=1.-smoothstep(n-.20,n+.16,vA*.86); } if(a<.012) discard; float l=clamp(t.r*1.06,0.,1.); l=pow(l,1.25); vec3 c=uS*l*1.10*min(vF,1.15)+uO*t.g*(1.-.55*l)*(vF>1.?.95:1.05); c=mix(c,c*vec3(.80,.90,1.10),clamp((1.-vF)*5.,0.,1.)); gl_FragColor=vec4(c,a);
#include <colorspace_fragment>
 float ff=(1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth))*.75; gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,ff);
}` });
// one cloud: s, u and y (over the road) of its top, how wide, which picture, turned round or not, brightness, the block it belongs to
function tela(L) { const p = [], qd = [], dt = [], uv = [], ix = [], w = new THREE.Vector3(); L.sort((a, b) => b.s - a.s); for (const { s, u, y, Y, l, t, g = false, f = 1, k = -1 } of L) { const [x0, y0, W, H, top] = T[t], h = l * H / W, b = p.length / 3, yy = (Y ?? roadY(s) + y) - top * h; worldAt(s, u, w);
    for (const [i, j] of [[-0.5, 0], [0.5, 0], [0.5, 1], [-0.5, 1]]) { p.push(w.x, yy, w.z); qd.push(i * l, j * h, 0, 0); dt.push(k, f, 0, 0); const q = (g ? -i : i) + 0.5; uv.push((x0 + 1 + q * (W - 2)) / 1024, 1 - (y0 + 1 + (1 - j) * (H - 2)) / 820); } ix.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('qd', new THREE.Float32BufferAttribute(qd, 4)); g.setAttribute('dt', new THREE.Float32BufferAttribute(dt, 4)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return g; }
// clouds anywhere in the sky (Y: how high the top is, in the world), all in one piece
export function nuvoleIn(L) { nubiLoad().catch(() => {}); const m = new THREE.Mesh(tela(L), M); m.frustumCulled = false; m.renderOrder = 6; return m; }
// the rainbow over the way
const arcoM = new THREE.ShaderMaterial({ fog: false, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'varying vec2 vU; void main(){ float x=vU.y; vec3 c=clamp(vec3(abs(x*5.-4.6)<1.5?1.-abs(x*5.-4.6)/1.6:max(0.,.42-abs(x*5.-.4)),1.-abs(x*5.-2.9)/1.5,1.-abs(x*5.-1.4)/1.4),0.,1.); float a=smoothstep(0.,.18,x)*smoothstep(1.,.82,x)*smoothstep(0.,.22,vU.x)*smoothstep(1.,.78,vU.x); gl_FragColor=vec4(c*a*.26,1.); }' });
export function arcobaleno(R, w) { const n = 48, p = [], uv = [], ix = []; for (let i = 0; i <= n; i++) { const a = Math.PI * i / n; for (const j of [0, 1]) { const r = R + (j - 0.5) * w; p.push(Math.cos(a) * r, Math.sin(a) * r, 0); uv.push(i / n, j); } if (i) ix.push(i * 2 - 2, i * 2 - 1, i * 2, i * 2, i * 2 - 1, i * 2 + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const m = new THREE.Mesh(g, arcoM); m.renderOrder = 1; return m; }

const QN = GFX === 'risparmio' ? 0.6 : isMobile ? 0.8 : 1;
// ---------- candy floss ----------
// where the wheels sink in, the cloud comes away in soft tufts: they go along with the kart for a while, slow down, swell, thin out and are gone
const NC = GFX === 'risparmio' ? 36 : 64; let ciuffi = null, prossimo = 0, vivo = -9;
const ciuffoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: Object.assign({ tN: tele, tNz: rumoreU, uT: timeU }, luceNubi),
  vertexShader: `uniform float uT; attribute vec4 aP,aV,aQ; varying vec2 vU,vL; varying float vA,vS,vE; void main(){ float t=uT-aP.w, e=t/aQ.z; vE=e; vS=aQ.y; vA=t<0.||e>1.?0.:smoothstep(0.,.10,t)*smoothstep(1.,.35,e);
    vec3 c=aP.xyz+aV.xyz*(1.-exp(-1.15*t))/1.15+vec3(0.,.55*t,0.); float g=aV.w*(.45+1.25*(1.-exp(-1.7*t))), an=(aQ.y-.5)*(1.2+.5*t), ca=cos(an), sa=sin(an); vec2 q=position.xy*vec2(1.,.62)*g; q=vec2(q.x*ca-q.y*sa,q.x*sa+q.y*ca); vL=position.xy; vU=vec2((position.x*.98+.5+aQ.x)*.5,(position.y+.5)*(200./820.)+4./820.);
    vec4 p=viewMatrix*vec4(c,1.); p.xy+=q; vA*=smoothstep(1.6,4.6,-p.z); gl_Position=vA<=0.?vec4(2.,2.,2.,1.):projectionMatrix*p; }`,
  fragmentShader: `uniform sampler2D tN; uniform vec3 uS,uO; varying vec2 vU,vL; varying float vA,vS,vE;\n${NOISE}
  void main(){ vec4 t=texture2D(tN,vU); vec2 q=vL*vec2(9.,5.)+vS*31.; q.x+=.8*vn(q*1.3); float n=vn(q)*.6+vn(q*vec2(2.3,3.1))*.4; float a=t.a*vA*(1.-smoothstep(n-.12,n+.22,vE*.95)); if(a<.01) discard; float l=pow(clamp(t.r*1.08,0.,1.),1.2); vec3 c=uS*(.10+l*1.12)*vec3(1.,.965,.98)+uO*t.g*(1.-.5*l)*vec3(1.12,.98,1.02); gl_FragColor=vec4(c,a*.92);
#include <colorspace_fragment>
}` });
// n tufts from a point; vx, vz: where the kart is going (metres a second)
export function sfiocca(x, y, z, vx, vz, n = 14, largo = 1) {
  if (!ciuffi) { const g = new THREE.PlaneGeometry(1, 1), q = new THREE.InstancedBufferGeometry(); q.index = g.index; q.attributes.position = g.attributes.position; q.instanceCount = NC; for (const k of ['aP', 'aV', 'aQ']) q.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(NC * 4).fill(k === 'aQ' ? 1 : -99), 4)); ciuffi = new THREE.Mesh(q, ciuffoM); ciuffi.frustumCulled = false; ciuffi.renderOrder = 61; }
  if (!ciuffi.parent) scene.add(ciuffi); const { aP, aV, aQ } = ciuffi.geometry.attributes, T = timeU.value, v = Math.hypot(vx, vz) || 1, fx = vx / v, fz = vz / v; vivo = T;
  for (let k = 0; k < n; k++) { const i = prossimo++ % NC, a = (k + Math.random() * 0.7) / n * 6.28, c = Math.cos(a), s = Math.sin(a), R = largo * (1.2 + Math.random() * 1.6), sp = largo * (2.2 + Math.random() * 3.4), av = v * (0.52 + 0.42 * Math.random());
    aP.setXYZW(i, x + (fz * c + fx * (s * 0.8 + 0.9)) * R, y - 0.1 + Math.random() * 0.7, z + (-fx * c + fz * (s * 0.8 + 0.9)) * R, T - Math.random() * 0.03); aV.setXYZW(i, fz * c * sp + fx * av, 0.7 + Math.random() * 2.2, -fx * c * sp + fz * av, largo * (1.5 + Math.pow(Math.random(), 2) * 2.6)); aQ.setXYZW(i, k & 1, Math.random(), 1.5 + Math.random() * 1.3, 0); }
  aP.needsUpdate = aV.needsUpdate = aQ.needsUpdate = true; }

ALTRI.nuvole = function* (grp, z, S0, vivi) {
  nubiLoad(); const dentro = s => s >= S0 && s < S0 + 160, r = rng(z.a * 3 + S0), L = [], add = o => { if (dentro(o.s)) L.push(o); }; let k = 0;
  // the ones to bounce on: a broad cloud, a higher one behind it, small ones in front where the wheels sink in
  for (const f of z.file) for (const p of f.p) { const i = k++; if (!dentro(f.s)) continue; const y = f.h, w = p.w; p.k = 0;
    const c = f.s + 5; // the middle of the stretch where the kart sinks in
    add({ s: c + 6.0, u: p.u + 0.6, y: y + 1.0, l: w * 1.20, t: i & 1 ? 0 : 1, g: true, k: i, f: 1.06 }); add({ s: c + 2.6, u: p.u - w * 0.12, y: y + 0.35, l: w * 1.38, t: i & 1, g: i % 3 === 0, k: i, f: 1.12 }); add({ s: c - 0.4, u: p.u + w * 0.10, y: y + 0.05, l: w * 1.24, t: 4 + (i & 1), k: i, f: 1.13 }); add({ s: c - 3.4, u: p.u - w * 0.22, y: y - 0.25, l: w * 0.94, t: 5 - (i & 1), k: i, f: 1.15 }); add({ s: c - 4.6, u: p.u + w * 0.25, y: y - 0.4, l: w * 0.82, t: 4 + (i & 1), g: true, k: i, f: 1.15 }); add({ s: c - 6.4, u: p.u, y: y - 1.0, l: w * 0.9, t: 5 - (i & 1), k: i, f: 1.13 });
    const q = { p, grp, y: 0, f: r() * 6, g: { position: { y: 0 } }, vola: T => { luceNubi.uP.value[i] = q.g.position.y * 0.8; if (p.k === 1 && p.t < 0.05 || p.k > 0 && p.T0 === undefined) p.T0 = T; const t = T - (p.T0 ?? -99); luceNubi.uA.value[i] = t < 0 || t > 6 ? 0 : 0.62 * sstep(0, 0.75, t) * sstep(6, 2.4, t); } }; vivi.push(q); }
  const a = Math.max(S0, z.a - 46), b = Math.min(S0 + 160, z.b + 46), n = Math.max(0, b - a) / 160;
  for (let i = 0; i < 12 * n * QN; i++) add({ s: a + (i + r()) / (12 * n * QN) * (b - a), u: (r() - 0.5) * 22, y: -9.5 - r() * 4, l: 24 + r() * 14, t: 4 + (i & 1), g: r() < 0.5, f: 0.80 }); // the soft floor far below, for whoever misses
  for (let i = 0; i < 12 * n * QN; i++) { const sd = i & 1 ? 1 : -1, l = 14 + r() * 18; add({ s: a + r() * (b - a), u: sd * (15 + l * 0.42 + r() * 16), y: -4 + r() * 6, l, t: [0, 1, 4, 5][r() * 4 | 0], g: r() < 0.5, f: 0.90 }); }
  for (let i = 0; i < 9 * n; i++) { const sd = i & 1 ? 1 : -1, l = 52 + r() * 52; add({ s: a + r() * (b - a), u: sd * (44 + l * 0.35 + r() * 60), y: 4 + r() * 26, l, t: 2 + (r() * 2 | 0), g: r() < 0.5, f: 0.96 }); }
  for (let i = 0; i < 9 * n * QN; i++) add({ s: a + r() * (b - a), u: (r() - 0.5) * 190, y: -20 - r() * 14, l: 46 + r() * 40, t: 4 + (r() * 2 | 0), g: r() < 0.5, f: 0.78 });
  yield; // the two edges of the ravine: real rock, green at the top, instead of the stretched ground
  for (const [s, k] of [[z.a - 0.4, 1], [z.b + 0.4, -1]]) if (dentro(s)) { pietraLoad().catch(() => {}); const nu = 44, nv = 16, p = [], c = [], ix = [], w = new THREE.Vector3(); for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = (i / nu - 0.5) * 2; const U = Math.sign(u) * (Math.abs(u) * 34 + u * u * 46), v = j / nv, su = Math.abs(U) < 11 ? roadY(s - k * 3) - 0.25 : lerp(roadY(s - k * 3) - 0.25, heightAt(s - k * 9, U) + 0.4, sstep(11, 17, Math.abs(U))), y = lerp(su, -5, v), n = vnoise(U * 0.11 + 5, y * 0.09), n2 = vnoise(U * 0.33, y * 0.27 + 7), st = Math.pow(Math.abs(((y * 0.11 + 0.3 * n) % 1 + 1) % 1 - 0.5) * 2, 2), d = 0.3 + sstep(0, 0.08, v) * (v * 7 + 3.4 * n + 1.5 * n2 + 1.3 * st + sstep(12, 24, Math.abs(U)) * 7 * vnoise(U * 0.05, 4)); worldAt(s + k * d, U, w); p.push(w.x, y, w.z);
        const g = Math.max(sstep(0.10, 0.0, v - 0.06 * n2), 0.8 * sstep(0.62, 0.8, n2 + 0.25 * st)), q = 0.60 + 0.24 * n; c.push(lerp(q, 0.23, g), lerp(q * 0.95, 0.31, g), lerp(q * 0.86, 0.13, g)); }
    for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, b = a + 1, d = a + nu + 1, e = d + 1; ix.push(a, b, d, b, e, d); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); if (k > 0) { const N = g.attributes.normal; for (let i = 0; i < N.count; i++) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i)); for (let i = 0; i < ix.length; i += 3) { const t = ix[i]; ix[i] = ix[i + 1]; ix[i + 1] = t; } g.setIndex(ix); } const m = new THREE.Mesh(g, pietra(15)); m.receiveShadow = true; grp.add(m); }
  yield; if (L.length) { const m = new THREE.Mesh(tela(L), M); m.frustumCulled = false; m.renderOrder = 60 - S0 / 160; grp.add(m); }
  const sa = z.b - 40; if (dentro(sa)) { const t = {}, g = arcobaleno(46, 6), w = worldAt(sa, 0); pathAt(sa, t); g.position.set(w.x, roadY(sa) - 12, w.z); g.rotation.y = t.h; grp.add(g); }
};
anticipa(94, nubiLoad); // asked for as soon as the course is chosen: nothing is left to download while one drives
