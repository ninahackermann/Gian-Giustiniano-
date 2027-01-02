// The bay of the lighthouse course: the road ends on a quay and the karts cross by bouncing on the backs of humpback whales that come up from the
// sea just in time. Some lie across the way, some swim along it, two side by side; they sink a little under the weight and blow. Half way one
// leaps right over the road, from one side to the other, while the karts pass underneath. The whale is art/blender/faro/balena.py, the rest is code.
import * as THREE from 'three';
import { GFX, balzoDi, clamp, isMobile, lerp, pathAt, rng, roadY, rumoreU, scene, sstep, worldAt } from './core.js';
import { M4, NOISE, inst, timeU } from './strade.js';
import { pietra, pietraLoad } from './roccia.js';
import { ALTRI, MODO } from './rimbalzi.js';
import { luceNubi } from './nubi.js';
import { anticipa } from './rete.js';
import { usata } from './fluido.js';
// ---------- gocce.js ----------
// Water on the lens: after a waterfall or a dive the picture already drawn is taken back and seen again through real drops, each one a small
// lens that turns it upside down, with its bright spot and its dark rim. A sheet of water runs down first; then the drops dry up within two seconds.
export const { bagnaSchermo, gocceScena, asciuga, gocceDisegna } = (() => {
const N = isMobile ? 52 : 90, U = { tF: { value: null }, uR: { value: new THREE.Vector2(1, 1) }, uT: { value: 9 }, uK: { value: 0 } }; let sc = null, cam, foglio, gocce, fb = null, t0 = -1, forza = 0, giro = 0; const S = new THREE.Vector2();
const LENTE = `uniform sampler2D tF; uniform vec2 uR; uniform float uT,uK;`;
function prepara() { sc = new THREE.Scene(); cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  const base = { uniforms: U, depthTest: false, depthWrite: false, transparent: true, toneMapped: false };
  // the sheet of water: long folds that slide down and bend everything
  foglio = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ ...base, vertexShader: 'varying vec2 vU; void main(){ vU=uv; gl_Position=vec4(position.xy,0.,1.); }', fragmentShader: LENTE + `varying vec2 vU;
    float h(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y); }
    float H(vec2 p){ p.x+=.05*n(vec2(p.x*5.,p.y*3.+uT*2.)); return n(vec2(p.x*9.,p.y*2.2+uT*5.5))*.6+n(vec2(p.x*23.,p.y*4.6+uT*8.))*.3+n(vec2(p.x*52.,p.y*9.+uT*12.))*.12; }
    void main(){ float a=uR.x/uR.y; vec2 p=vec2(vU.x*a,vU.y); float k=uK*smoothstep(.62,.05,uT), e=.004, c=H(p); vec2 g=vec2(H(p+vec2(e,0.))-c,H(p+vec2(0.,e))-c)/e; vec2 q=clamp(vU+g*vec2(1./a,.6)*.012*k,.002,.998); vec3 o=texture2D(tF,q).rgb*.5+texture2D(tF,clamp(q+vec2(.006,.010)*k,.002,.998)).rgb*.5; float b=clamp(.34+.55*c+.05*(-g.x+g.y),0.,1.); o=mix(o,vec3(.93,.97,1.),k*k*b); gl_FragColor=vec4(o,min(1.,k*4.)); }` })); foglio.frustumCulled = false; foglio.renderOrder = 0; sc.add(foglio);
  // the drops. a: middle (0..1), radius (in heights of the screen), when it dries; b: seed, how fast it slides, how squashed, when it lands
  const g = new THREE.PlaneGeometry(2, 2), q = new THREE.InstancedBufferGeometry(); q.index = g.index; q.attributes.position = g.attributes.position; q.instanceCount = N; q.setAttribute('a', new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4)); q.setAttribute('b', new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4));
  gocce = new THREE.Mesh(q, new THREE.ShaderMaterial({ ...base, vertexShader: `attribute vec4 a,b; uniform vec2 uR; uniform float uT; varying vec2 vP,vC; varying float vR,vV,vS,vL; void main(){ float t=uT-b.w, l=a.w; vV=step(0.,t)*(1.-smoothstep(l*.45,l,t)); float r=a.z*(.55+.45*vV)*smoothstep(-.001,.05,t); float s=b.y*max(0.,t)*max(0.,t)*(.7+.3*sin(t*9.+b.x*6.)); vL=min(s*1.0,.22)/max(r,.001); vC=vec2(a.x,a.y-s); vR=r; vS=b.x; vec2 p=position.xy; vP=vec2(p.x*1.15,p.y>0.?p.y*(1.15+vL):p.y*1.15); vec2 c=vC*2.-1.+vP*r*2.*vec2(uR.y/uR.x*b.z,1.); gl_Position=vec4(vV>0.?c:vec2(9.),0.,1.); }`,
    fragmentShader: LENTE + `varying vec2 vP,vC; varying float vR,vV,vS,vL;
    void main(){ vec2 p=vP; float coda=0.; if(p.y>0.&&vL>.05){ float y=p.y/(1.+vL); coda=smoothstep(1.,.2,y); p.x/=mix(1.,.40,smoothstep(0.,.5,y)); p.y=max(0.,p.y-vL*.92*smoothstep(0.,1.,y)); }
      float an=atan(p.y,p.x), R=1.+.10*sin(an*2.+vS*17.)+.055*sin(an*3.+vS*41.)+.03*sin(an*5.+vS*73.); float d=length(p)/R; if(d>1.) discard; float bo=smoothstep(1.,.93-.004/vR,d);
      float z=sqrt(max(0.,1.-d*d)); vec2 n=p/R*(.35+.65*d); float pi=vV*.9+.1; vec2 asp=vec2(uR.y/uR.x,1.);
      vec2 q=vC-n*asp*(vR*.6+.085)*pi+vP*vR*asp*(1.-pi); vec3 c=texture2D(tF,clamp(q,.002,.998)).rgb; c=c*(1.12-.80*pow(d,4.)*pi); c+=vec3(.10)*pi*(1.-d);
      float l=dot(normalize(vec3(n,z+.25)),normalize(vec3(-.45,.62,.62))); c+=vec3(1.)*smoothstep(.93,.985,l)*.85*pi; c+=vec3(.85,.93,1.)*smoothstep(.55,1.,d)*smoothstep(.25,-.9,p.y)*smoothstep(.98,.80,d)*.40*pi; // the light that gathers at the bottom
      gl_FragColor=vec4(c,bo*smoothstep(0.,.22,vV)*(1.-.35*coda)); }` })); gocce.frustumCulled = false; gocce.renderOrder = 1; sc.add(gocce); }
// k: 1 = right through a waterfall, less = a few splashes
function bagnaSchermo(k = 1) { if (!sc) prepara(); const { a, b } = gocce.geometry.attributes, posti = []; let n = Math.round(N * Math.min(1, 0.12 + 0.88 * k)); gocce.geometry.instanceCount = n;
  for (let i = 0; i < n; i++) { let x, y, r, ok = 0; const big = i < n * 0.22; for (let t = 0; t < 14 && !ok; t++) { x = Math.random(); y = 0.02 + Math.random() * 0.98; r = big ? 0.015 + Math.pow(Math.random(), 1.6) * 0.026 : 0.0022 + Math.pow(Math.random(), 2.6) * 0.013; ok = posti.every(q => Math.hypot((q[0] - x) * 0.5, q[1] - y) > (q[2] + r) * 1.08); if (big && Math.abs(x - 0.5) < 0.2 && y < 0.55 && y > 0.18) ok = 0; } posti.push([x, y, r]);
    a.setXYZW(i, x, y, r, big ? 1.35 + Math.random() * 0.65 : 0.7 + Math.random() * 1.1); b.setXYZW(i, Math.random(), big && Math.random() < 0.6 ? 0.03 + Math.random() * 0.09 : 0, 0.86 + Math.random() * 0.2, k > 0.7 ? 0.10 + Math.random() * 0.30 : Math.random() * 0.10); }
  a.needsUpdate = b.needsUpdate = true; t0 = -2; forza = k; }
const gocceScena = () => { if (!sc) prepara(); return sc; };
const asciuga = () => { t0 = -1; giro = 0; };
// to be called right after the picture has been drawn
function gocceDisegna(renderer, T) { if (t0 === -1) return; if (t0 === -2) t0 = T; const t = T - t0; if (t > 2.45 || t < 0) { t0 = -1; giro = 0; return; }
  S.set(...usata()); if (!fb || fb.image.width !== S.x || fb.image.height !== S.y) { fb?.dispose(); fb = new THREE.FramebufferTexture(S.x, S.y); fb.minFilter = fb.magFilter = THREE.LinearFilter; U.tF.value = fb; giro = 0; } foglio.visible = forza > 0.7 && t < 0.62; if (foglio.visible || giro++ % 4 === 0) renderer.copyFramebufferToTexture(fb); /* (what the small drops show may be a few pictures old: taking the picture back is what costs) */ U.uR.value.copy(S); U.uT.value = t; U.uK.value = forza; const ac = renderer.autoClear, sh = renderer.shadowMap.autoUpdate; renderer.autoClear = false; renderer.shadowMap.autoUpdate = false; renderer.render(sc, cam); renderer.autoClear = ac; renderer.shadowMap.autoUpdate = sh; }
return { bagnaSchermo, gocceScena, asciuga, gocceDisegna }; })();

const PI = Math.PI, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
MODO.balene = { k: 0.16, max: 6.0, cima: 2.15, sosta: 6, affonda: 0.45, v: [27, 34], tuffo: 3.0, cade: 12 };
// ---------- the whale ----------
let G = null, chiesta = null, qui = -1e9; const vive = [];
const b64 = (s, T) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); };
export const baleneLoad = () => chiesta ||= import('./modelli/balena.js').then(({ default: d }) => { const p = b64(d.p, Int16Array), n = b64(d.n, Int8Array), c = b64(d.c, Uint8Array), N = p.length / 3, P = new Float32Array(N * 3), A = new Float32Array(N * 3), K = new Float32Array(N * 3); for (let i = 0; i < N; i++) for (let k = 0; k < 3; k++) { P[i * 3 + k] = p[i * 3 + k] / 4000; A[i * 3 + k] = n[i * 4 + k] / 127; K[i * 3 + k] = Math.pow(c[i * 4 + k] / 255, 2.2); }
  G = new THREE.BufferGeometry(); for (const [k, a] of [['position', P], ['normal', A], ['color', K]]) G.setAttribute(k, new THREE.BufferAttribute(a, 3)); G.setIndex(new THREE.BufferAttribute(b64(d.i, Uint16Array), 1)); G.computeBoundingSphere(); G.boundingSphere.radius *= 1.2; for (const m of vive) m.geometry = G; }).catch(e => { console.error('balene', e); chiesta = null; });
// wet skin: it shines, with the pleats under the throat, fine scars and white spots; the tail beats slowly up and down
const pelle = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.34, metalness: 0, envMapIntensity: 1.25 }); pelle.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU;
  sh.vertexShader = 'uniform float uT; varying vec3 vOb, vNo;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
   vOb=position; vNo=normal; { float f=modelMatrix[3].x*.31+modelMatrix[3].z*.17, b=clamp((-1.-position.z)/6.,0.,1.2), p=smoothstep(1.6,4.6,abs(position.x)); transformed.y+=b*b*(1.05+1.0*sin(uT*1.25+f-b*.9)); transformed.y+=p*.34*sin(uT*1.1+f+1.); }`);
  sh.fragmentShader = 'varying vec3 vOb, vNo; float mc_;\n' + NOISE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
   { float n=vn(vOb.zx*1.3+3.)*.6+vn(vOb.zx*4.1)*.4, su=smoothstep(-.35,.25,vNo.y); vec2 g=vOb.zx*vec2(2.7,3.1); float ch=vn(g*1.9+7.)*vn(g*.55+2.); float tuber=smoothstep(3.6,4.6,vOb.z)*step(-.2,vOb.y);
     float gr=smoothstep(.955,.985,vn(vec2(vOb.z*.8+vOb.x*3.,vOb.x*9.-vOb.z*2.)))*.55+smoothstep(.965,.99,vn(vec2(vOb.z*2.2-vOb.x*1.7,vOb.x*12.+vOb.z*4.)))*.4; float ba=smoothstep(.50,.62,ch)*(.35+.65*tuber);
     float sol=smoothstep(.62,.95,abs(sin(atan(vOb.x,-(vOb.y+.1))*13.)))*smoothstep(-.10,-.45,vNo.y)*smoothstep(-1.8,-.2,vOb.z)*smoothstep(6.2,5.4,vOb.z);
     diffuseColor.rgb*=.78+.44*n; diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.40,.43,.42),clamp(gr*.5+ba*.75,0.,1.)); diffuseColor.rgb*=1.-.55*sol; mc_=n-.5*ba; }`)
   .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=clamp(.24+.30*mc_,.16,.7);'); };
// ---------- the foam round a body in the water ----------
const FO = { uniforms: Object.assign({ uT: timeU, tNz: rumoreU, uK: { value: 1 }, uS: luceNubi.uS, uO: luceNubi.uO }), transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 };
const schiumaM = new THREE.ShaderMaterial({ ...FO, vertexShader: 'varying vec2 vP; varying float vZ; void main(){ vP=position.xz; vec4 p=modelViewMatrix*vec4(position,1.); vZ=-p.z; gl_Position=projectionMatrix*p; }',
  fragmentShader: 'uniform vec3 uS,uO; uniform float uT,uK; varying vec2 vP; varying float vZ;\n' + NOISE + `void main(){ vec2 q=vec2(vP.x/2.15,(vP.y-.55)/5.7); float e=length(q), d=(e-1.)*2.6; if(e<.55) discard; float a=atan(q.y,q.x);
    float on=vn(vec2(a*5.,d*1.6-uT*.9))*.55+vn(vP*1.9+vec2(uT*.25,-uT*.5))*.30+vn(vP*5.3-uT*.4)*.20; float bo=smoothstep(.75,.0,abs(d-.12)), sc=smoothstep(5.8,0.,d)*step(0.,d), co=smoothstep(3.2,.4,abs(vP.x))*smoothstep(-3.,-6.,vP.y)*smoothstep(-13.,-7.,vP.y);
    float k=max(bo*.95,max(sc*.46*uK,co*.5)); float al=smoothstep(1.-k,1.22-k*.75,on+.12)*smoothstep(2.,8.,vZ)*smoothstep(7.9,5.8,abs(vP.x))*smoothstep(12.8,10.,abs(vP.y+2.)); if(al<.01) discard; gl_FragColor=vec4((uS*(.60+.30*on)+uO*.50)*vec3(.95,.99,1.02),al*.92);
#include <colorspace_fragment>
}` });
const schiumaG = new THREE.PlaneGeometry(16, 26, 1, 1).rotateX(-PI / 2).translate(0, 0, -2);
// ---------- the blow: a column of breath and water that opens and drifts away ----------
const NS = 14; let soffi = null, prossimo = 0;
export const soffioM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: timeU, tNz: rumoreU, uS: luceNubi.uS, uO: luceNubi.uO }, vertexShader: 'uniform float uT; attribute vec4 aP; attribute vec4 aQ; varying vec2 vU; varying float vE,vA,vS; void main(){ float t=uT-aP.w; vE=t/aQ.y; vS=aQ.z; vU=uv; vec4 p=viewMatrix*vec4(aP.xyz,1.); float g=.55+.75*(1.-exp(-t*2.4)); p.xy+=vec2(position.x*aQ.x*.62*g*(1.+aQ.w),uv.y*aQ.x*g); vA=vE<0.||vE>1.?0.:smoothstep(3.,9.,-p.z); gl_Position=vA<=0.?vec4(2.,2.,2.,1.):projectionMatrix*p; }',
  fragmentShader: 'uniform vec3 uS,uO; uniform float uT; varying vec2 vU; varying float vE,vA,vS;\n' + NOISE + `void main(){ float y=vU.y, x=(vU.x-.5)*2., su=1.-exp(-vE*7.); float w=mix(.10,.80,pow(y,.8))*(.65+.5*vE); vec2 q=vec2(x*3.2,y*4.-vE*5.)+vS*19.; float n=vn(q)*.5+vn(q*2.6+vec2(0.,-vE*4.))*.32+vn(q*7.)*.22; float a=smoothstep(w,w*.25,abs(x)+(n-.5)*.42)*smoothstep(su+.04,su-.30,y+(n-.5)*.25)*smoothstep(0.,.05,y);
    a*=smoothstep(1.,.25,vE)*(.35+.9*n)*vA; if(a<.01) discard; gl_FragColor=vec4((uS*(.42+.62*n)+uO*.45)*vec3(.95,.99,1.03),min(1.,a));
#include <colorspace_fragment>
}` });
// y = the foot, h = how high, sec = how long it lasts, largo = how much wider than a blow (a splash)
export function sbuffo(x, y, z, h, sec = 2.2, largo = 0) { if (!soffi) { const g = new THREE.PlaneGeometry(1, 1), q = new THREE.InstancedBufferGeometry(); q.index = g.index; q.attributes.position = g.attributes.position; q.attributes.uv = g.attributes.uv; q.instanceCount = NS; for (const k of ['aP', 'aQ']) q.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(NS * 4).fill(-99), 4)); soffi = new THREE.Mesh(q, soffioM); soffi.frustumCulled = false; soffi.renderOrder = 7; } if (!soffi.parent) scene.add(soffi);
  const { aP, aQ } = soffi.geometry.attributes, i = prossimo++ % NS; aP.setXYZW(i, x, y, z, timeU.value); aQ.setXYZW(i, h, sec, Math.random(), largo); aP.needsUpdate = aQ.needsUpdate = true; }
// ---------- a stretch of the bay ----------
const vuotaG = new THREE.BufferGeometry(); let balzante = null, salto = null; const m0 = V3();
ALTRI.balene = function* (grp, z, S0, vivi) {
  baleneLoad(); pietraLoad().catch(() => {}); const dentro = s => s >= S0 && s < S0 + 160, r = rng(z.a + S0), t = {};
  let k = 0; for (const f of z.file) for (const p of f.p) { const i = k++; if (!dentro(f.s)) continue; const largo = p.w > 9.2, sc = largo ? (p.w > 12 ? 1.62 : 1.42) : p.w > 8 ? 1.72 : 1.5, c = f.s + 3, w = worldAt(c, p.u), g = new THREE.Group(), top = 1.62 * sc; pathAt(c, t); const gira = largo ? (i & 1 ? 1 : -1) * PI / 2 + (r() - 0.5) * 0.24 : (r() - 0.5) * 0.12, h = t.h + gira;
    const dx = largo ? 0 : -0.4 * sc; g.position.set(w.x + Math.sin(h) * dx, roadY(f.s) + f.h - top, w.z + Math.cos(h) * dx); g.rotation.y = h; const m = new THREE.Mesh(G || vuotaG, pelle); m.scale.setScalar(sc); m.castShadow = !isMobile; m.receiveShadow = true; m.userData.keep = true; g.add(m); vive.push(m); grp.add(g); p.k = 0;
    const s = new THREE.Mesh(schiumaG, schiumaM); s.userData.keep = true; s.position.set(g.position.x, 0.07, g.position.z); s.rotation.y = h; s.scale.setScalar(sc); s.renderOrder = 4; grp.add(s); let su = 0, forza = 1; s.onBeforeRender = () => { schiumaM.uniforms.uK.value = forza; schiumaM.uniformsNeedUpdate = true; };
    let sbuffa = r() * 3, prima = 0; const q = { p, grp, y: g.position.y, f: r() * 6, g, vola: T => { const d = f.s - qui, vuole = sstep(150, 84, d) * (d < -60 ? sstep(-110, -60, d) : 1), v0 = su; su += (vuole - su) * 0.10; if (v0 < 0.12 && su >= 0.12 && d > 0) { bocca(g, sc, 5.5); } // it comes up when the karts draw near, and blows
        g.position.y -= (1 - su) * (top + 3.4 - f.h); g.rotation.z = 0.05 * Math.sin(T * 0.7 + q.f) + (p.k > 0 ? 0.09 * Math.exp(-p.t * 2) * Math.sin(p.t * 7) : 0); g.rotation.x = (1 - su) * 0.35; s.visible = su > 0.04; forza = 0.55 + 1.2 * (1 - su) + 1.3 * p.k; if (p.k === 1 && !prima) { prima = 1; bocca(g, sc, 7); } else if (p.k < 0.5) prima = 0; if (T > sbuffa && d < 130 && d > 14) { sbuffa = T + 5 + 4 * Math.random(); bocca(g, sc, 4.6); } } }; vivi.push(q); }
  yield;
  // the two quays: blocks of granite tipped in front of the edge, a red light and a green one
  for (const [s, d] of [[z.a, 1], [z.b, -1]]) if (dentro(s - d * 2)) { const M = [], h = roadY(s); for (let j = 0; j < 3; j++) for (let u = -30; u <= 30; u += 2.5) { if (j < 2 && Math.abs(u) > 24) continue; const q = worldAt(s + d * (0.4 + j * 1.3 + r() * 0.5), u + (r() - 0.5) * 0.7), l = 1.5 + r() * 0.6; M.push(M4(q.x, Math.min(h - 0.95, h - 0.75 - j * 1.15 + (Math.abs(u) > 13 ? r() * 0.9 : 0)), q.z, (r() - 0.5) * 0.35 * j, pathAt(s, t).h + (r() - 0.5) * 0.5 * j, (r() - 0.5) * 0.4 * j, l * 1.5, l, l * 1.3)); }
    const b = inst(masso, pietra(9, 0.5), M); b.castShadow = !isMobile; b.receiveShadow = true; b.userData.keep = true; grp.add(b);
    for (const sd of [-1, 1]) { const q = worldAt(s - d * 1.6, sd * 12.6), f = new THREE.Group(); f.position.set(q.x, h - 0.2, q.z); const co = sd > 0 ? 0xd8352a : 0x2c9a5c; const torre = new THREE.Mesh(torreG, sd > 0 ? rossoM : verdeM), lu = new THREE.Mesh(luceG, sd > 0 ? rossoL : verdeL); lu.position.y = 4.05; f.add(torre, lu); for (const m of [torre, lu]) m.userData.keep = true; torre.castShadow = !isMobile; grp.add(f); } }
  // the one that leaps over the road
  const sm = z.file[Math.floor(z.file.length / 2)].s + 18; if (dentro(sm)) { salto = { s: sm, t: -1, z }; }
};
const masso = (() => { const g = new THREE.BoxGeometry(1, 1, 1, 3, 3, 3), P = g.attributes.position, v = V3(); for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i); const l = Math.pow(Math.pow(Math.abs(v.x) * 2, 7) + Math.pow(Math.abs(v.y) * 2, 7) + Math.pow(Math.abs(v.z) * 2, 7), 1 / 7) || 1, k = 1 / Math.max(1, l * 0.96) * (1 + 0.05 * Math.sin(v.x * 9 + v.y * 7) * Math.cos(v.z * 8)); P.setXYZ(i, v.x * k, v.y * k, v.z * k); } g.computeVertexNormals(); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(P.count * 3).fill(0.62), 3)); return g; })();
const torreG = new THREE.LatheGeometry([[0, 0], [0.95, 0], [0.95, 0.35], [0.62, 0.5], [0.50, 3.1], [0.74, 3.22], [0.74, 3.42], [0.42, 3.46], [0.42, 3.5]].map(([x, y]) => new THREE.Vector2(x, y)), 18), luceG = new THREE.SphereGeometry(0.40, 14, 10).scale(1, 1.25, 1);
const M_ = c => new THREE.MeshStandardMaterial({ color: c, roughness: 0.5 }), rossoM = M_(0xb92b22), verdeM = M_(0x23794a), L_ = c => new THREE.MeshStandardMaterial({ color: c, emissive: c, emissiveIntensity: 2.2, roughness: 0.3 }), rossoL = L_(0xff4a34), verdeL = L_(0x3dff9a);
const bocca = (g, sc, h) => { m0.set(0, 1.62 * sc, 3.05 * sc).applyEuler(g.rotation).add(g.position); sbuffo(m0.x, Math.max(0.3, m0.y - 0.2), m0.z, h, 2.3); suoni?.soffia(m0); };
export const balena = () => { const m = new THREE.Mesh(G || vuotaG, pelle); m.userData.keep = true; return m; }; // (one by itself, for whoever needs it: fuga_forme.js)
let suoni = null; const DUR = 2.7;
// every frame. s0: the sounds and the splashes (game.js)
export function baleneTick(dt, T, st, attivo, s0) { suoni = s0; qui = attivo ? st.s : -1e9; for (let i = vive.length - 1; i >= 0; i--) if (!vive[i].parent.parent?.parent) vive.splice(i, 1); if (!attivo) { if (balzante) balzante.visible = false; return; }
  const S = salto; if (!S || !G) return; if (!balzante) { balzante = new THREE.Mesh(G, pelle); balzante.scale.setScalar(1.55); balzante.castShadow = !isMobile; balzante.frustumCulled = false; } if (!balzante.parent) scene.add(balzante);
  const da = S.s - st.s; if (S.t < 0 && da > 10 && da < st.v * DUR * 0.52 + 4) { S.t = 0; S.f = 0; } if (S.t < 0) { balzante.visible = false; if (da < -300 || da > 600) S.f = 0; return; }
  S.t += dt; const x = S.t / DUR; balzante.visible = x < 1.12; if (x > 1.2 && da > 200) S.t = -1; if (x > 1.2) return; const u = lerp(-27, 27, x), y = -4.5 + 20.5 * 4 * x * (1 - x), vy = 20.5 * 4 * (1 - 2 * x) / 54, w = worldAt(S.s, u), h = pathAt(S.s, {}).h; balzante.position.set(w.x, y, w.z); balzante.rotation.set(-Math.atan(vy) * 0.95, h + PI / 2, 0.55 * Math.sin(PI * x), 'YXZ');
  const tuffa = (uu, k) => { const q = worldAt(S.s, uu); for (let i = 0; i < 4; i++) sbuffo(q.x + (Math.random() - 0.5) * 7, 0, q.z + (Math.random() - 0.5) * 7, 8 + Math.random() * 5 * k, 1.8 + Math.random() * 0.8); s0.tonfo(k); };
  if (x > 0.05 && S.f < 1) { S.f = 1; tuffa(-25, 0.6); } if (x > 0.46 && S.f < 2) { S.f = 2; if (Math.abs(da) < 40) bagnaSchermo(0.4); s0.canto(); } if (x > 0.94 && S.f < 3) { S.f = 3; tuffa(25, 1.3); } }
anticipa(93, baleneLoad); // asked for as soon as the course is chosen: nothing is left to download while one drives
