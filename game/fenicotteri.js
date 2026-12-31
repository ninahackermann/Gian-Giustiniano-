// The flamingos of the last lagoon of the coast, under the peach-coloured sky. The flock stands in the shallow water: some sleep on one leg, some fish with the head upside down, a company of them marches up
// and down turning their heads all together, as flamingos really do. When the kart comes they run on the water, open their wings and take off all round it, and fly along for a while before they turn
// out to sea. Among them there is a little grey one that has never flown: it runs in front of the kart and leaves its steps on the water, on a line that changes every race. Whoever drives over the steps
// gives it wind, and at every step the grey turns a little pinker; with enough of them it opens its real wings and leaves the water: its first flight. Shapes: art/blender/costa/fenicottero.py; the wing and the plumes: art/blender/costa/fenicottero_foto.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, clamp, lerp, sstep, scene, camera, libera, GFX, isMobile, SCENE, SOLO_OMBRA } from './core.js';
import { timeU, NOISE } from './strade.js';
import { semeDi, segnaposto } from './lesto.js';
import { anticipa } from './rete.js';

const PI = Math.PI, LOW = GFX === 'risparmio', DA = 3262, FINE = 3560, ORMA0 = 3286, PASSO = 7.4, ORME = 26, VOLA = 12, ESCE = 3462, NB = LOW ? 24 : 42, NM = LOW ? 6 : 11, VICINO = LOW ? 20 : isMobile ? 31 : 44;
const b64 = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); };
const veste = d => { const g = new THREE.BufferGeometry(), p = b64(d.p, Int16Array), n = b64(d.n, Int8Array), N = p.length / 3, A = new Float32Array(N * 3), Q = new Float32Array(N * 3); for (let i = 0; i < N; i++) for (let k = 0; k < 3; k++) { A[i * 3 + k] = p[i * 3 + k] / d.k; Q[i * 3 + k] = n[i * 4 + k] / 127; }
  g.setAttribute('position', new THREE.BufferAttribute(A, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 3)); g.setAttribute('aC', new THREE.BufferAttribute(b64(d.c, Uint8Array), 4, true)); g.setAttribute('aE', new THREE.BufferAttribute(b64(d.e, Uint8Array), 4, true)); g.setIndex(new THREE.BufferAttribute(b64(d.i, Uint16Array), 1)); return g; };
let MOD = null, foto = null, chiesta = null; export const fenicotteriLoad = () => chiesta ||= Promise.all([import('./modelli/costa_animali.js'), new THREE.TextureLoader().loadAsync('foto/fenicotteri.webp')]).then(([m, t]) => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; foto = t; MOD = { vicino: veste(m.fenicottero), lontano: veste(m.fenicottero_lontano), piccolo: veste(m.fenicottero_piccolo) }; }).catch(e => { console.error('fenicotteri', e); chiesta = null; });

// ---------- how a flamingo bends: aN the four angles of the neck, aH head (up, sideways), tint, its own number, aG hip and ankle of the two legs, aW wings (up, tip, swept back, how open) ----------
const POSA = `attribute vec4 aC,aE,aN,aH,aG,aW; uniform float uT; uniform vec4 uL; uniform vec3 uB,uS; uniform vec2 uV;
vec2 arco(float a,float b,float x){ float d=b-a; d=abs(d)<.002?.002:d; float c=a+d*x; return vec2(sin(c)-sin(a),cos(a)-cos(c))/d; }
vec2 gi(vec2 q,float a){ float c=cos(a),s=sin(a); return vec2(c*q.x-s*q.y,s*q.x+c*q.y); }
void posa(inout vec3 p,inout vec3 n){ float id=floor(aE.x*255.+.5), t=aE.y, w=aW.w;
 if(id>.5&&id<2.5){ float q=id<1.5?t*3.:3.; vec2 c=uB.zy+uL.x*(arco(aN.x,aN.y,min(q,1.))+arco(aN.y,aN.z,clamp(q-1.,0.,1.))+arco(aN.z,aN.w,clamp(q-2.,0.,1.)));
  if(id<1.5){ float th=q<1.?mix(aN.x,aN.y,q):q<2.?mix(aN.y,aN.z,q-1.):mix(aN.z,aN.w,q-2.); vec2 o=vec2(-sin(th),cos(th)); p=vec3(p.x,c.y+o.y*p.y,c.x+o.x*p.y); n=vec3(n.x,o.y*n.y,o.x*n.y); }
  else { float cy=cos(aH.y),sy=sin(aH.y); p.xz=vec2(cy*p.x+sy*p.z,cy*p.z-sy*p.x); n.xz=vec2(cy*n.x+sy*n.z,cy*n.z-sy*n.x); p.zy=gi(p.zy,aH.x)+c; n.zy=gi(n.zy,aH.x); } }
 else if(id>2.5&&id<5.5){ vec2 g=p.x>0.?aG.xy:aG.zw, o=vec2(0.,uL.w); float k=g.x+g.y;
  if(id<3.5){ p.zy=gi(p.zy,g.x); n.zy=gi(n.zy,g.x); }
  else { o+=uL.y*vec2(sin(g.x),-cos(g.x)); if(id>4.5){ float f=smoothstep(.55,1.35,abs(k))*(k-1.5708); p.zy=gi(p.zy,f); n.zy=gi(n.zy,f); o+=uL.z*vec2(sin(k),-cos(k)); } else { p.zy=gi(p.zy,k); n.zy=gi(n.zy,k); } }
  p.zy+=o; }
 else if(id>5.5&&id<6.5||id>8.5){ float l=sign(p.x), gr=id>8.5?uV.x*.80:1., a=mix(.10,1.,w)*gr, x=abs(p.x)*a, x1=(id>8.5?.345:uB.x)*a, xi=min(x,x1), xo=max(0.,x-x1), f1=aW.x, f2=aW.x+aW.y, f=mix(f1,f2,smoothstep(x1*.7,x1*1.25,x)), z=p.z*gr*mix(.4,1.,w)-xo*sin(aW.z), no=l*n.x; xo*=cos(aW.z);
  p=vec3(l*(uS.x+xi*cos(f1)+xo*cos(f2)-p.y*sin(f)),uS.y+xi*sin(f1)+xo*sin(f2)+p.y*cos(f),uS.z+z); n=vec3(l*(cos(f)*no-sin(f)*n.y),sin(f)*no+cos(f)*n.y,n.z);  vec3 ch=vec3(l*uS.x*.6,uS.y,uS.z); if(id<6.5) p=mix(p,ch,uV.x); if(w<.03||gr<.02) p=ch; }
 else if(id>7.5&&id<8.5){ float k=1.-smoothstep(.10,.60,w), l=sign(p.x); if(t>.5){ float u=aE.z*1.32; p.x+=l*u*u*.016*sin(uT*2.1+aH.w+p.z*9.); p.y+=u*u*.012*sin(uT*2.7+aH.w*1.7+p.x*20.); } p=mix(vec3(l*.055,.93,0.),p,k); }
}
`;
const MIS = { grande: { uL: { value: new THREE.Vector4(0.247, 0.325, 0.415, 0.745) }, uB: { value: new THREE.Vector3(0.345, 0.965, 0.150) }, uS: { value: new THREE.Vector3(0.070, 0.985, 0.075) }, uV: { value: new THREE.Vector2() } }, piccolo: { uL: { value: new THREE.Vector4(0.080, 0.155, 0.185, 0.345) }, uB: { value: new THREE.Vector3(0.090, 0.560, 0.095) }, uS: { value: new THREE.Vector3(0.098, 0.500, 0.045) }, uV: { value: new THREE.Vector2() } } };
const UV = ['#include <uv_vertex>', '#ifdef USE_MAP\n vMapUv=aE.zw;\n#endif'];
const penneM = (t, mis) => { const m = new THREE.MeshStandardMaterial({ map: t, roughness: 0.80, envMapIntensity: 0.62, alphaTest: 0.36, alphaToCoverage: !LOW, side: THREE.DoubleSide }); m.name = 'fenicotteri'; m.onBeforeCompile = s => { Object.assign(s.uniforms, mis, { uT: timeU });
  s.vertexShader = 'varying vec4 vC; varying vec3 vPo; varying float vTi,vId;\n' + POSA + s.vertexShader.replace(...UV).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n vec3 pOs=position; vC=vec4(pow(aC.rgb,vec3(2.2)),aC.a); vPo=position; vTi=aH.z; vId=floor(aE.x*255.+.5); posa(pOs,objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed=pOs;');
  s.fragmentShader = 'uniform vec2 uV; varying vec4 vC; varying vec3 vPo; varying float vTi,vId;\n' + NOISE + s.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { float ala=step(5.5,vId)*step(vId,6.5), pi=vC.a; vec2 q=vId>.5&&vId<1.5?vec2(vPo.x*70.+vPo.y*40.,vMapUv.x):vec2(vPo.x*46.+vPo.z*27.,vPo.y*30.); float n=vn(q)*.55+vn(q*2.7+5.)*.45; diffuseColor.rgb*=vC.rgb*mix(1.,.74+.52*n,pi); vec3 c=diffuseColor.rgb; float g=dot(c,vec3(.33)); diffuseColor.rgb=mix(c,g*vec3(1.62,.66,.53),uV.y*pi)*mix(1.,vTi,step(.02,g)); }`)
   .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*(step(5.5,vId)*.20+vC.a*.07);')
   .replace('#include <opaque_fragment>', '{ float nv=clamp(dot(normal,normalize(vViewPosition)),0.,1.); outgoingLight+=diffuseColor.rgb*vC.a*.42*pow(1.-nv,2.4); }\n#include <opaque_fragment>'); }; m.customProgramCacheKey = () => 'fenicotteri'; return m; };
const ombraP = (t, mis) => { const m = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, map: t, alphaTest: 0.4, side: THREE.DoubleSide }); m.name = 'fenicotteri_ombra'; m.onBeforeCompile = s => { Object.assign(s.uniforms, mis, { uT: timeU }); s.vertexShader = POSA + s.vertexShader.replace(...UV).replace('#include <begin_vertex>', 'vec3 transformed=position,n_=vec3(0.,1.,0.); posa(transformed,n_);'); }; m.customProgramCacheKey = () => 'fenicotteri_ombra'; return m; };
// what the calm water gives back: the same birds upside down, laid flat on the surface along the line of sight, so that whatever stands above the water still covers them
const specchioM = (t, mis) => { const m = new THREE.MeshBasicMaterial({ map: t, alphaTest: 0.3, transparent: true, opacity: 0.40, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }); m.name = 'fenicotteri_specchio'; m.onBeforeCompile = s => { Object.assign(s.uniforms, mis, { uT: timeU });
  s.vertexShader = 'varying vec4 vC; varying float vSu;\n' + POSA + s.vertexShader.replace(...UV).replace('#include <begin_vertex>', 'vec3 transformed=position,n_=normal; vC=vec4(pow(aC.rgb,vec3(2.2)),aC.a); posa(transformed,n_); vC.rgb*=.80+.20*n_.y;').replace('#include <project_vertex>', `
 vec4 wP=modelMatrix*instanceMatrix*vec4(transformed,1.); float su=max(0.,wP.y-.05); vSu=su; wP.xz+=su*.055*vec2(sin(uT*2.1+wP.z*1.1+su*3.1),sin(uT*1.7+wP.x*1.3+su*2.7)); wP.y=.05-su; vec3 W=cameraPosition+(wP.xyz-cameraPosition)*((cameraPosition.y-.05)/max(.02,cameraPosition.y-wP.y)); vec4 mvPosition=viewMatrix*vec4(W,1.); gl_Position=projectionMatrix*mvPosition;`);
  s.fragmentShader = 'uniform vec2 uV; varying vec4 vC; varying float vSu;\n' + s.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n diffuseColor.rgb*=mix(vC.rgb,dot(vC.rgb,vec3(.33))*vec3(1.62,.66,.53),uV.y*vC.a)*.82; diffuseColor.a*=1.-.55*smoothstep(.5,4.5,vSu);'); }; m.customProgramCacheKey = () => 'fenicotteri_specchio'; return m; };

// ---------- the steps on the water: rings that widen and fade (0), and those of the little one (1), that wait for the kart ----------
const orme = new THREE.ShaderMaterial({ name: 'fenicotteri_orme', transparent: true, depthWrite: false, uniforms: { uT: timeU }, vertexShader: `attribute vec4 aR; attribute float aQ; uniform float uT; varying vec2 vQ; varying float vA,vK,vH;
void main(){ float a=uT-aR.z, k=aR.w, h=max(0.,uT-aQ), r; vQ=position.xy; vK=k; vH=smoothstep(0.,.30,h);
 if(k<.5){ r=mix(.35,1.8,1.-exp(-a*1.7)); vA=.60*smoothstep(0.,.08,a)*(1.-smoothstep(.25,1.2,a)); }
 else { r=1.62*smoothstep(-.02,.22,a)*(1.+.05*sin(uT*6.+aR.x))+1.5*(1.-exp(-h*7.)); vA=smoothstep(0.,.16,a)*(1.-smoothstep(1.9,2.6,a))*(1.-smoothstep(.02,.34,h)); }
 if(vA<.01) r=0.; gl_Position=projectionMatrix*modelViewMatrix*vec4(aR.x+position.x*r,.07,aR.y+position.y*r,1.); }`, fragmentShader: `varying vec2 vQ; varying float vA,vK,vH; float an(float d,float r,float w){ float x=(d-r)/w; return exp(-x*x); }
void main(){ float d=length(vQ); if(d>1.) discard; float o=an(d,.80,.075)+.55*an(d,.48,.06), s=an(d,.92,.05)*.5+an(d,.64,.05)*.3; vec3 c=vec3(1.); float a=o*.9;
 if(vK>.5){ a=o*1.25+.34*exp(-d*d*4.5); c=mix(vec3(1.,.97,.92),vec3(1.,.80,.62),.45*exp(-d*d*2.)+.5*vH); } a=clamp(a,0.,1.); c=mix(vec3(.02,.20,.24),c,a/max(.001,max(a,s*.9))); gl_FragColor=vec4(c,max(a,s*.55)*vA);
#include <colorspace_fragment>
}` });
const NO = ORME + (LOW ? 40 : 96);

// ---------- the poses of the neck (four angles from where it starts to the head) with the head's own ----------
const RIPOSO = [1.12, 2.40, 1.80, 0.25, -0.18], ALLERTA = [1.22, 1.86, 1.62, 0.62, -0.06], PESCA = [0.05, -1.25, -1.78, -1.52, -2.55], DORME = [1.35, 2.95, 3.70, 3.20, 2.95], CORRE = [0.80, 1.02, 0.86, 0.22, -0.06], VOLA_ = [0.16, 0.08, 0.00, -0.04, -0.08], MARCIA = [1.32, 1.64, 1.58, 0.95, 0.03];
const passo = (p, A, B, st) => { p -= Math.floor(p); if (p < st) return [lerp(A, -A * 1.12, p / st), 0.08]; const q = (p - st) / (1 - st); return [lerp(-A * 1.12, A, q * q * (3 - 2 * q)), 0.08 + B * Math.sin(PI * q)]; };
const VIE = [s => 4.7 * Math.sin((s - ORMA0) / 30), s => 5.4 * Math.sin((s - ORMA0) / 46 + 0.4) - 2.1, s => (1.6 + 0.021 * (s - ORMA0)) * Math.sin((s - ORMA0) / 27)]; let ultima = -1;

let M = null, G = null, X = null; const mat = () => M ||= { g: penneM(foto || segnaposto, MIS.grande), p: penneM(foto || segnaposto, MIS.piccolo), sg: specchioM(foto || segnaposto, MIS.grande), sp: specchioM(foto || segnaposto, MIS.piccolo), og: ombraP(foto || segnaposto, MIS.grande), op: ombraP(foto || segnaposto, MIS.piccolo) };
semeDi(100, () => [...Object.values(mat()), orme]); anticipa(100, fenicotteriLoad);
const ATT = ['aN', 'aH', 'aG', 'aW'];
class Folla { // the same pose for a crowd: a mesh, and what goes with it (reflection and shadow share its numbers)
  constructor(geo, n, mats, ombra) { const g = this.g = new THREE.BufferGeometry(); for (const a in geo.attributes) g.setAttribute(a, geo.attributes[a]); g.setIndex(geo.index); for (const a of ATT) { const b = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute(a, b); } g.attributes.position.version = 1; this.n = n;
    this.M = mats.map((m, i) => { const q = new THREE.InstancedMesh(g, m, n); if (i) q.instanceMatrix = this.M0.instanceMatrix; else { this.M0 = q; q.instanceMatrix.setUsage(THREE.DynamicDrawUsage); } q.frustumCulled = false; q.count = 0; q.renderOrder = m.transparent ? 3 : 0; return q; });
    if (ombra) { const q = new THREE.InstancedMesh(g, this.M0.material, n); q.instanceMatrix = this.M0.instanceMatrix; q.customDepthMaterial = ombra; q.castShadow = true; q.frustumCulled = false; q.count = 0; q.layers.set(SOLO_OMBRA); this.M.push(q); } }
  via() { this.k = 0; }
  metti(mx, b) { const i = this.k; if (i >= this.n) return; this.k++; this.M0.setMatrixAt(i, mx); const a = this.g.attributes, q = b.q; a.aN.setXYZW(i, q[0], q[1], q[2], q[3]); a.aH.setXYZW(i, q[4], b.hy, b.tinta, b.ph); a.aG.setXYZW(i, b.g[0], b.g[1], b.g[2], b.g[3]); a.aW.setXYZW(i, b.w[0], b.w[1], b.w[2], b.w[3]); }
  fine() { for (const m of this.M) { m.count = this.k; m.visible = this.k > 0; } if (!this.k) return; this.M0.instanceMatrix.needsUpdate = true; for (const a of ATT) this.g.attributes[a].needsUpdate = true; } }

function crea() { mat(); for (const k in M) if (M[k].map !== foto) M[k].map = foto; G = new THREE.Group(); G.name = 'fenicotteri'; const rnd = (a = 0, b = 1) => a + (b - a) * Math.random(), B = [];
  let v; do v = Math.random() * VIE.length | 0; while (v === ultima); ultima = v; const lato = Math.random() < 0.5 ? -1 : 1, via = s => clamp(VIE[v](s) * lato, -7, 7);
  const nuovo = (s, u, o) => { const w = worldAt(s, u); B.push({ s, u, x: w.x, z: w.z, y: heightAt(s, u), k: rnd(2.2, 2.62), yaw: rnd(0, 2 * PI), tinta: rnd(0.84, 1.10), ph: rnd(0, 60), modo: 0, q: RIPOSO.slice(), hy: 0, g: [0, 0, 0, 0], w: [0, 0, 0, 0], t0: -1, v: 0, da: rnd(40, 60), corsa: rnd(1.05, 1.5), al: rnd(0, 6), pa: rnd(), ritmo: rnd(0.92, 1.1), roll: 0, pit: 0, vu: 0, ...o }); return B[B.length - 1]; };
  // the mother beside the little one, those in the lane, those on the two sides, the company that marches on the outer side of the bend
  nuovo(DA + 5, via(DA) + 3.2, { madre: 1, modo: 1, k: 2.62, yaw: pathAt(DA, {}).h + 2.6, da: 38 });
  const nc = LOW ? 5 : 9; for (let i = 0; i < nc; i++) nuovo(3276 + (3430 - 3276) * (i + rnd(0.2, 0.8)) / nc, (i & 1 ? 1 : -1) * rnd(2.8, 8.6), { modo: i % 3 ? 2 : 0 });
  const nl = NB - NM - nc - 1; for (let i = 0; i < nl; i++) nuovo(3254 + 178 * (i + rnd(0, 0.9)) / nl, (i & 1 ? 1 : -1) * rnd(11.6, i & 1 ? 25 : 20), { modo: [0, 2, 3, 0, 2, 1][i % 6] });
  for (let i = 0; i < NM; i++) nuovo(3358 + (i >> 1) * 2.5 + (i & 1) * 1.1, 17.6 + (i & 1) * 2.4 + rnd(-0.3, 0.3), { modo: 4, m: i, da: rnd(44, 56), k: rnd(2.35, 2.55) });
  B.forEach((b, i) => { const e = b.u > 0 ? 1 : -1; b.lato = b.modo === 4 ? (i % 3 ? 1 : -1) : e; const q = i % 3 ? 0 : 1; b.ds = q ? 9.5 + 9 * ((i * 0.618) % 1) : 17 + 29 * ((i * 0.618) % 1); b.du = b.lato * (q ? 4.5 + 3.2 * ((i * 0.414) % 1) : 4.4 + 9.5 * ((i * 0.414) % 1)); b.h = (q ? 3.0 + 2.8 * ((i * 0.732) % 1) : 3.6 + 5.2 * ((i * 0.732) % 1)); });
  const P = nuovo(DA + 7, via(DA), { modo: 9, k: 3.1, tinta: 1.04, yaw: pathAt(DA, {}).h + PI * 0.9 }); B.pop(); Object.assign(P, { st: 0, n: 0, L: 0, orma: 0 });
  const F = { vicini: new Folla(MOD.vicino, NB, [M.g]), lontani: new Folla(MOD.lontano, NB, [M.g]), bassi: new Folla(MOD.lontano, NB, [M.sg], M.og), piccolo: new Folla(MOD.piccolo, 1, [M.p, M.sp], M.op) };
  const og = new THREE.InstancedBufferGeometry(); og.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); og.setIndex([0, 2, 1, 0, 3, 2]); const aR = new THREE.InstancedBufferAttribute(new Float32Array(NO * 4).fill(-99), 4), aQ = new THREE.InstancedBufferAttribute(new Float32Array(NO).fill(1e6), 1); og.setAttribute('aR', aR); og.setAttribute('aQ', aQ); og.instanceCount = NO; const orm = new THREE.Mesh(og, orme); orm.frustumCulled = false; orm.renderOrder = 4;
  for (const f of Object.values(F)) G.add(...f.M); G.add(orm); G.traverse(o => { o.userData.keep = true; if (o.geometry) o.geometry.attributes.position.version = 1; }); scene.add(G); X = { B, P, F, via, aR, aQ, no: 0, O: [], partiti: 0, volo: -1, prima: 0, eP: 0 }; }
function anello(x, z, T, tipo) { const i = tipo ? X.O.length : ORME + X.no++ % (NO - ORME), a = X.aR; a.setXYZW(i, x, z, T, tipo); X.aQ.setX(i, 1e6); a.needsUpdate = X.aQ.needsUpdate = true; return i; }

const m4 = new THREE.Matrix4(), q4 = new THREE.Quaternion(), e4 = new THREE.Euler(0, 0, 0, 'YXZ'), V1 = new THREE.Vector3(), V2 = new THREE.Vector3(), pa = {}, vq = [0, 0, 0, 0, 0];
const verso = (b, v, dt, k) => { let d = v - b.yaw; d -= 2 * PI * Math.round(d / (2 * PI)); const e = d * (1 - Math.exp(-dt * k)); b.yaw += e; return dt > 0 ? e / dt : 0; }, livella = y => Math.max(0, y);
// where it goes, seen from the road: from there the point in the world and the way it looks
function muovi(b, dt, y) { const w = worldAt(b.s, b.u); if (dt > 0) { const vx = (w.x - b.x) / dt, vz = (w.z - b.z) / dt; if (Math.hypot(vx, vz) > 2) { const g = verso(b, Math.atan2(vx, vz), dt, 7); b.roll = lerp(b.roll, clamp(-g * 0.42, -0.7, 0.7), 1 - Math.exp(-dt * 4)); } } b.x = w.x; b.z = w.z; b.y = y; }
function posaCollo(b, a, dt, k) { const e = 1 - Math.exp(-dt * k); for (let i = 0; i < 5; i++) b.q[i] += (a[i] - b.q[i]) * e; }

export function fenicotteriTick(dt, T, st, attivo, corre, f) {
  if (!(attivo && MOD && st.s > DA - 430 && st.s < FINE + 90)) { if (G) { libera(G); G = X = null; } return; } if (!G) { crea(); SCENE.scopri(DA, G); }
  const { B, P, F, via, O } = X, v0 = Math.max(17, st.v || 0), esce = sstep(ESCE, ESCE + 60, st.s); let vivi = 0;
  F.vicini.via(); F.lontani.via(); F.bassi.via(); F.piccolo.via(); const cx = camera.position.x, cy = camera.position.y, cz = camera.position.z; camera.getWorldDirection(V2);
  const tocco = Math.floor(T / 7.5) & 1, gira = Math.sin(T * 2.5), bandiera = clamp(gira * 2.2, -1, 1) * 0.95; // the company: which way it marches, and the heads, all together
  for (const b of B) { const t = T + b.ph; let R = 0, Fv = 0;
    if (b.t0 < 0) { // ---- standing in the water ----
      if (corre && st.s > b.s - b.da && st.s < b.s + 20) { b.t0 = T; if (!X.partiti++) f.parte(); else if (X.partiti % 9 === 0) f.richiamo(0.5); }
      const vicino = corre && st.s > b.s - 125 ? 1 : 0; b.w[3] = Math.max(0, b.w[3] - dt * 3); let A = RIPOSO, g = [-0.04, 0.06, -0.04, 0.06], hy = 0.5 * Math.sin(t * 0.43) * Math.sin(t * 0.17);
      if (b.modo === 4) { A = MARCIA; hy = bandiera; const d = tocco ? 1 : -1; b.mv = lerp(b.mv ?? d, d, 1 - Math.exp(-dt * 6)); b.ms = clamp((b.ms || 0) + b.mv * 1.25 * dt, -5, 5); verso(b, pathAt(b.s, pa).h + (d > 0 ? 0 : PI), dt, 5); const w = worldAt(b.s + b.ms, b.u); b.x = w.x; b.z = w.z; b.y = heightAt(b.s + b.ms, b.u) + 0.03 * Math.abs(Math.sin(T * 5.0 + b.m)); b.pa += dt * 0.80 * Math.abs(b.mv); const l = passo(b.pa, 0.30, 0.9, 0.6), r = passo(b.pa + 0.5, 0.30, 0.9, 0.6); g = [l[0], l[1], r[0], r[1]]; }
      else if (b.modo === 1) A = ALLERTA; else if (b.modo === 2) { A = PESCA; for (let i = 0; i < 5; i++) vq[i] = PESCA[i]; vq[1] += 0.10 * Math.sin(t * 1.6); vq[4] += 0.12 * Math.sin(t * 3.1); A = vq; hy = 0.35 * Math.sin(t * 1.6); } else if (b.modo === 3) { A = DORME; g = [-0.04, 0.06, -0.55, 2.62]; hy = 0; } else if (Math.sin(t * 0.11) > 0.2) g = [-0.55, 2.62, -0.04, 0.06];
      if (vicino && b.modo !== 4 && st.s > b.s - 122 + 40 * ((b.ph * 7.3) % 1)) { A = ALLERTA; const d = Math.atan2(cx - b.x, cz - b.z) - b.yaw; hy = clamp(d - 2 * PI * Math.round(d / (2 * PI)), -2.2, 2.2); } // they hear the kart: one after the other the heads go up and turn
      posaCollo(b, A, dt, 4); b.hy = lerp(b.hy, hy, 1 - Math.exp(-dt * (b.modo === 4 ? 14 : 5))); for (let i = 0; i < 4; i++) b.g[i] = lerp(b.g[i], g[i], b.modo === 4 ? 1 : 1 - Math.exp(-dt * 5)); b.w[0] = 0.4; }
    else { const a = T - b.t0, c = b.corsa + (b.madre && P.st < 2 ? 9 : 0), su = sstep(c, c + 2.4, a); R = sstep(0, 0.25, a) * (1 - sstep(c, c + 0.5, a)); Fv = sstep(c - 0.05, c + 0.75, a); // ---- running, then in the air ----
      let ds = b.ds, du = b.du + 1.2 * Math.sin(t * 0.7), h = b.h + 0.5 * Math.sin(t * 0.9); if (b.madre) { ds = P.s - st.s + (P.st > 1 ? 7 : 1.5); du = P.u + (P.st > 1 ? 4.6 : 4.4) * (P.u > 1.5 ? -1 : 1); h = P.st > 1 ? 5.4 : 0; } const e = b.madre && P.st === 2 ? X.eP : esce; if (P.st === 2 && !b.madre) du += Math.sign(du) * 5 * sstep(0, 0.9, T - X.volo); if (e > 0) { ds += 26 * e; du = lerp(du, 46 + b.ds * 0.9, e * e); h += 13 * e; }
      const vt = Math.max(15, v0 + (st.s + ds - b.s) * 1.25), ac = (a < c ? 30 : 42) * dt; b.v += clamp(vt - b.v, -ac, ac); b.s += b.v * dt; const vl = clamp((du - b.u) * (1 + e), -9 - 26 * e, 9 + 26 * e); b.vu = lerp(b.vu, vl, 1 - Math.exp(-dt * 3.5)); b.u += b.vu * dt;
      b.al += dt * 2 * PI * lerp(3.0, 2.35, Fv) * b.ritmo; const sa = Math.sin(b.al), base = livella(roadY(b.s)); muovi(b, dt, lerp(lerp(b.y, base + 0.02, 1 - Math.exp(-dt * 5)), base + h - 0.10 * b.k * sa, su > 0 ? su : 0)); b.pit = lerp(b.pit, lerp(0.16 * R, 0.05 + 0.18 * su * (1 - su) * 4, Fv), 1 - Math.exp(-dt * 6));
      b.w[3] = Math.min(1, b.w[3] + dt * 4.5); b.w[0] = lerp(0.34 + 0.78 * sa, 0.12 + 0.60 * sa, Fv); b.w[1] = -0.22 + 0.46 * Math.sin(b.al - 1.0); b.w[2] = 0.18 + 0.26 * Math.max(0, Math.cos(b.al)); posaCollo(b, Fv > 0.5 ? VOLA_ : CORRE, dt, 6); b.hy = lerp(b.hy, 0, 1 - Math.exp(-dt * 5));
      const p0 = Math.floor(b.pa * 2); b.pa += dt * 2.7 * b.ritmo; const l = passo(b.pa, 0.62, 1.5, 0.5), r = passo(b.pa + 0.5, 0.62, 1.5, 0.5); [l[0], l[1], r[0], r[1]].forEach((g, i) => { b.g[i] = lerp(b.g[i], lerp(g, i & 1 ? 0.02 : -1.68 + 0.05 * sa, Fv), 1 - Math.exp(-dt * 22)); });
      if (Math.floor(b.pa * 2) !== p0 && a < c + 0.15 && b.s - st.s < 70 && b.y < 0.4) anello(b.x, b.z, T, 0); if (b.s - st.s > 210 || b.u > 150) continue; }
    vivi++; e4.set(-b.pit, b.yaw, b.roll); m4.compose(V1.set(b.x, b.y, b.z), q4.setFromEuler(e4), V2.set(b.k, b.k, b.k)); const d = Math.hypot(b.x - cx, b.y - cy, b.z - cz); (d < VICINO ? F.vicini : F.lontani).metti(m4, b); if (d < 95 && b.y < 6) F.bassi.metti(m4, b); }
  piccolo(dt, T, st, corre, f, P, via, esce); X.prima = st.s; for (const k in F) F[k].fine(); X.vivi = vivi; }

// ---------- the little grey one ----------
function piccolo(dt, T, st, corre, f, P, via, esce) { const v0 = Math.max(17, st.v || 0), t = T + P.ph; let Fv = 0;
  if (!P.st) { // it hops about beside its mother, and tries its wings
    const prova = sstep(0.1, 0.5, Math.sin(t * 0.9)); P.al += dt * 2 * PI * 4.4; P.w[3] = 1; P.w[0] = lerp(-0.95, 0.25 + 0.7 * Math.sin(P.al), prova); P.w[1] = -0.1; P.w[2] = 0.5 * (1 - prova); P.y = heightAt(P.s, P.u) + 0.35 * prova * Math.abs(Math.sin(t * 5)); posaCollo(P, [1.2, 1.5, 1.3, 0.5, 0.05], dt, 6); P.hy = 0.6 * Math.sin(t * 0.8); P.g = [-0.04, 0.06, -0.04, 0.06]; if (corre && st.s > P.s - 42) P.st = 1; }
  else { const a2 = P.st === 2 ? T - X.volo : 0; Fv = P.st === 2 ? sstep(0, 0.7, a2) : 0; let ds = 16.5 + 1.0 * Math.sin(t * 1.3), u = via(P.s), h = 0;
    if (P.st === 1) { const e = sstep(P.s0 ??= P.s, ORMA0 + 6, P.s); u = lerp(P.u0 ??= P.u, u, e); if (st.s > ESCE || P.s > ORMA0 + PASSO * ORME + 8) { P.st = 3; } }
    if (P.st === 2) { const e = X.eP = Math.max(sstep(2.1, 3.7, a2), sstep(3496, 3552, st.s)); ds = lerp(16.5, 7.6, sstep(0, 1.0, a2)); u = lerp(P.uv, clamp((st.u || 0) * 0.55, -4, 4), sstep(0, 1.1, a2)); h = 4.6 * sstep(0, 1.0, a2) + 0.22 * Math.sin(t * 3.1); if (e > 0) { ds += 34 * e; u += 48 * e * e; h += 13 * e; } } // it comes over the bonnet, to be seen, and then away with its mother
    if (P.st === 3) { P.ue = (P.ue ?? P.u) + 11 * dt; u = P.ue; ds += 6; }
    const vt = Math.max(15, v0 + (st.s + ds - P.s) * 2.6), ac = 62 * dt; P.v += clamp(vt - P.v, -ac, ac); P.s += P.v * dt; P.u = P.st === 1 || P.st === 3 ? u : lerp(P.u, u, 1 - Math.exp(-dt * 5)); const L = clamp(P.n / VOLA, 0, 1), sf = Math.floor(P.pa * 2); P.pa += dt * 3.3; const q = P.pa * 2 % 1, base = livella(roadY(P.s));
    muovi(P, dt, base + 0.02 + (P.st === 2 ? h : (0.10 + 0.95 * L * L) * 4 * q * (1 - q))); P.al += dt * 2 * PI * lerp(3.4 + 1.6 * L, 2.5, Fv); const sa = Math.sin(P.al); P.w[3] = 1; P.w[0] = lerp(0.25 + (0.6 + 0.45 * L) * sa, 0.16 + 0.62 * sa, Fv); P.w[1] = -0.2 + 0.4 * Math.sin(P.al - 0.9); P.w[2] = 0.1; P.pit = lerp(P.pit, lerp(0.10 + 0.18 * L, 0.34 - 0.22 * (X.eP || 0), Fv), 1 - Math.exp(-dt * 6)); posaCollo(P, Fv > 0.5 ? [0.55, 0.42, 0.30, 0.12, 0.02] : [1.0, 1.15, 1.0, 0.4, 0.06], dt, 7);
    const guarda = P.st === 2 ? sstep(0.7, 1.0, a2) * (1 - sstep(2.1, 2.5, a2)) : P.st === 1 && Math.sin(t * 1.7) > 0.86 ? 1 : 0; P.hy = lerp(P.hy, guarda * 2.5, 1 - Math.exp(-dt * 9)); // now and then it looks back: are they still there?
    const l = passo(P.pa, 0.75, 1.6, 0.5), r = passo(P.pa + 0.5, 0.75, 1.6, 0.5), z = 0.22 * Math.sin(t * 13) * Fv; P.g = [lerp(l[0], -1.35 + z, Fv), lerp(l[1], 0.15, Fv), lerp(r[0], -1.35 - z, Fv), lerp(r[1], 0.15, Fv)];
    if (P.st === 1) while (P.orma < ORME && P.s > ORMA0 + PASSO * P.orma) { const s = ORMA0 + PASSO * P.orma++, w = worldAt(s, via(s)); X.O.push({ s, u: via(s), i: anello(w.x, w.z, T, 1), preso: 0 }); }
    if (P.st === 3 && Math.floor(P.pa * 2) !== sf) anello(P.x, P.z, T, 0); }
  // the steps, under the wheels
  if (corre) for (const o of X.O) { if (o.preso || o.s > st.s + 1.2 || o.s < X.prima - 1.2) continue; o.preso = 1; if (Math.abs(st.u - o.u) > 2.35 || (st.hopY || 0) + (st.rampY || 0) > 1.4) { o.preso = -1; continue; } X.aQ.setX(o.i, T); X.aQ.needsUpdate = true; if (P.st !== 1) continue; P.n++; f.passo(P.n, st.u - o.u); if (P.n === VOLA) { P.st = 2; X.volo = T; P.uv = P.u; f.volo(P); } }
  const uV = MIS.piccolo.uV.value, ro = P.st === 2 ? 1 : 0.62 * Math.min(1, P.n / VOLA), ap = P.st === 2 ? sstep(0, 0.5, T - X.volo) : 0; uV.set(lerp(uV.x, ap, 1 - Math.exp(-dt * 14)), lerp(uV.y, ro, 1 - Math.exp(-dt * 6))); if (!P.st) uV.set(0, 0);
  e4.set(-P.pit, P.yaw, P.roll); m4.compose(V1.set(P.x, P.y, P.z), q4.setFromEuler(e4), V2.set(P.k, P.k, P.k)); X.F.piccolo.metti(m4, P); }
// the rivals leave the steps to whoever is playing
export const fenicotteriVerso = (s, k, tu) => X && X.P.st < 2 && s > 3182 && s < ORMA0 + PASSO * ORME ? (k & 1 ? 8.6 : -8.6) : null; // (along the edges)
export const fenicotteriStato = () => X && { n: X.P.n, st: X.P.st, s: X.P.s, u: X.P.u, vivi: X.vivi, partiti: X.partiti, orme: X.O.map(o => [o.s, o.u, o.preso]), via: s => X.via(s) };
