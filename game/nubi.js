// The stretch of the island course among the clouds: the road ends at the top of the steepest hill and the kart bounces from cloud to cloud,
// high above the sea, up to the way down on the other side. The clouds are pictures of real volumes (art/blender/isola/nuvole.py), all in one
// piece for each stretch of road, already in order from the farthest to the nearest; they turn towards whoever looks and take the colour of the hour.
import * as THREE from 'three';
import { worldAt, roadY, pathAt, rng, lerp, isMobile, GFX, DS } from './core.js';
import { ALTRI } from './rimbalzi.js';

const tele = { value: null }; let chiesta = null;
export const nubiLoad = () => chiesta ||= import('./modelli/nuvole.js').then(m => new Promise((ok, no) => { const i = new Image(); i.onerror = no; i.onload = () => { const t = new THREE.Texture(i); t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 2; t.premultiplyAlpha = false; t.needsUpdate = true; tele.value = t; M.visible = true; ok(); }; i.src = m.default; })).catch(e => { chiesta = null; throw e; });
// left, top, width, height of each cloud in the picture (1024 x 820), and where its top is (0..1 from below)
const T = [[0, 0, 512, 208, 0.64], [512, 0, 512, 208, 0.64], [0, 212, 512, 400, 0.72], [512, 212, 512, 400, 0.72], [0, 616, 512, 200, 0.55], [512, 616, 512, 200, 0.6]];
export const luceNubi = { uS: { value: new THREE.Color(1, 0.97, 0.9) }, uO: { value: new THREE.Color(0.45, 0.58, 0.85) }, uP: { value: new Array(16).fill(0) } };
const M = new THREE.ShaderMaterial({ fog: true, transparent: true, depthWrite: false, uniforms: Object.assign(THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), { tN: tele }, luceNubi),
  vertexShader: `uniform float uP[16]; attribute vec4 qd; attribute vec4 dt; varying vec2 vU; varying float vF, vV;
#include <fog_pars_vertex>
void main(){ vU=uv; vF=dt.y; vec3 r=normalize(vec3(viewMatrix[0][0],0.,viewMatrix[2][0])), u=normalize(vec3(viewMatrix[0][1]*.45,1.,viewMatrix[2][1]*.45)); float k=0.; if(dt.x>=0.) k=uP[int(dt.x+.5)]; vec3 p=position+r*qd.x*(1.-k*.10)+u*qd.y+vec3(0.,k,0.); vec4 mvPosition=viewMatrix*vec4(p,1.); vV=smoothstep(2.5,9.,-mvPosition.z); gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
  fragmentShader: `uniform sampler2D tN; uniform vec3 uS,uO; varying vec2 vU; varying float vF, vV;
#include <fog_pars_fragment>
void main(){ vec4 t=texture2D(tN,vU); float a=t.a*vV; if(a<.012) discard; float l=clamp(t.r*1.06,0.,1.); l=pow(l,1.25); vec3 c=uS*l*1.10*min(vF,1.15)+uO*t.g*(1.-.55*l)*(vF>1.?.95:1.05); c=mix(c,c*vec3(.80,.90,1.10),clamp((1.-vF)*5.,0.,1.)); gl_FragColor=vec4(c,a);
#include <colorspace_fragment>
 float ff=(1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth))*.75; gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,ff);
}` });
// one cloud: s, u and y (over the road) of its top, how wide, which picture, turned round or not, brightness, the block it belongs to
function tela(L) { const p = [], qd = [], dt = [], uv = [], ix = [], w = new THREE.Vector3(); L.sort((a, b) => b.s - a.s); for (const { s, u, y, l, t, g = false, f = 1, k = -1 } of L) { const [x0, y0, W, H, top] = T[t], h = l * H / W, b = p.length / 3, yy = roadY(s) + y - top * h; worldAt(s, u, w);
    for (const [i, j] of [[-0.5, 0], [0.5, 0], [0.5, 1], [-0.5, 1]]) { p.push(w.x, yy, w.z); qd.push(i * l, j * h, 0, 0); dt.push(k, f, 0, 0); const q = (g ? -i : i) + 0.5; uv.push((x0 + 1 + q * (W - 2)) / 1024, 1 - (y0 + 1 + (1 - j) * (H - 2)) / 820); } ix.push(b, b + 1, b + 2, b, b + 2, b + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('qd', new THREE.Float32BufferAttribute(qd, 4)); g.setAttribute('dt', new THREE.Float32BufferAttribute(dt, 4)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return g; }
// the rainbow over the way
const arcoM = new THREE.ShaderMaterial({ fog: false, transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: 'varying vec2 vU; void main(){ float x=vU.y; vec3 c=clamp(vec3(abs(x*5.-4.6)<1.5?1.-abs(x*5.-4.6)/1.6:max(0.,.42-abs(x*5.-.4)),1.-abs(x*5.-2.9)/1.5,1.-abs(x*5.-1.4)/1.4),0.,1.); float a=smoothstep(0.,.18,x)*smoothstep(1.,.82,x)*smoothstep(0.,.22,vU.x)*smoothstep(1.,.78,vU.x); gl_FragColor=vec4(c*a*.26,1.); }' });
export function arcobaleno(R, w) { const n = 48, p = [], uv = [], ix = []; for (let i = 0; i <= n; i++) { const a = Math.PI * i / n; for (const j of [0, 1]) { const r = R + (j - 0.5) * w; p.push(Math.cos(a) * r, Math.sin(a) * r, 0); uv.push(i / n, j); } if (i) ix.push(i * 2 - 2, i * 2 - 1, i * 2, i * 2, i * 2 - 1, i * 2 + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); const m = new THREE.Mesh(g, arcoM); m.renderOrder = 1; return m; }

const QN = GFX === 'risparmio' ? 0.6 : isMobile ? 0.8 : 1;
ALTRI.nuvole = function* (grp, z, S0, vivi) {
  nubiLoad(); const dentro = s => s >= S0 && s < S0 + 160, r = rng(z.a * 3 + S0), L = [], add = o => { if (dentro(o.s)) L.push(o); }; let k = 0;
  // the ones to bounce on: a broad cloud, a higher one behind it, small ones in front where the wheels sink in
  for (const f of z.file) for (const p of f.p) { const i = k++; if (!dentro(f.s)) continue; const y = f.h, w = p.w; p.k = 0;
    add({ s: f.s + 3.2, u: p.u + 0.6, y: y + 0.9, l: w * 1.18, t: 4 + (i & 1), k: i, f: 1.08 }); add({ s: f.s, u: p.u, y: y + 0.45, l: w * 1.42, t: i & 1, g: i % 3 === 0, k: i, f: 1.13 }); add({ s: f.s - 3.0, u: p.u - w * 0.24, y: y + 0.12, l: w * 0.86, t: 5 - (i & 1), k: i, f: 1.15 }); add({ s: f.s - 3.6, u: p.u + w * 0.27, y: y - 0.05, l: w * 0.74, t: 4 + (i & 1), g: true, k: i, f: 1.15 });
    const q = { p, grp, y: 0, f: r() * 6, g: { position: { y: 0 } }, vola: () => { luceNubi.uP.value[i] = q.g.position.y * 1.15; } }; vivi.push(q); }
  const a = Math.max(S0, z.a - 46), b = Math.min(S0 + 160, z.b + 46), n = Math.max(0, b - a) / 160;
  for (let i = 0; i < 12 * n * QN; i++) add({ s: a + (i + r()) / (12 * n * QN) * (b - a), u: (r() - 0.5) * 22, y: -9.5 - r() * 4, l: 24 + r() * 14, t: 4 + (i & 1), g: r() < 0.5, f: 0.80 }); // the soft floor far below, for whoever misses
  for (let i = 0; i < 12 * n * QN; i++) { const sd = i & 1 ? 1 : -1, l = 14 + r() * 18; add({ s: a + r() * (b - a), u: sd * (15 + l * 0.42 + r() * 16), y: -4 + r() * 6, l, t: [0, 1, 4, 5][r() * 4 | 0], g: r() < 0.5, f: 0.90 }); }
  for (let i = 0; i < 9 * n; i++) { const sd = i & 1 ? 1 : -1, l = 52 + r() * 52; add({ s: a + r() * (b - a), u: sd * (44 + l * 0.35 + r() * 60), y: 4 + r() * 26, l, t: 2 + (r() * 2 | 0), g: r() < 0.5, f: 0.96 }); }
  for (let i = 0; i < 9 * n * QN; i++) add({ s: a + r() * (b - a), u: (r() - 0.5) * 190, y: -20 - r() * 14, l: 46 + r() * 40, t: 4 + (r() * 2 | 0), g: r() < 0.5, f: 0.78 });
  yield; if (L.length) { const m = new THREE.Mesh(tela(L), M); m.frustumCulled = false; m.renderOrder = 60 - S0 / 160; grp.add(m); }
  const sa = z.b - 40; if (dentro(sa)) { const t = {}, g = arcobaleno(46, 6), w = worldAt(sa, 0); pathAt(sa, t); g.position.set(w.x, roadY(sa) - 12, w.z); g.rotation.y = t.h; grp.add(g); }
};
