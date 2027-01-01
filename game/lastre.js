// Slabs of ice, three sizes (14, 20, 28 metres long): whole, with the cracks that run through it, and in six pieces that fit together exactly. Standing, they are the six memories at the end of the Gran Tour; lying on
// the sea, the floes of a game. Shapes: art/blender/lastre.py; the veins inside: art/lastre_vene.py; packed by art/lastre_pacco.py in modelli/lastre.json.
//   lastreLoad() -> a promise; lastrePronte()
//   MISURE, SPESSE          the sizes, how thick they are
//   ghiaccioLastra(o)       -> a surface with its own numbers in .userData.u (the program is one for all): crepa {x: how cracked 0..1, y, z: where the blow fell, w: half the length}, luce (own light), neve (snow on what looks up), seme
//   lastra(i, m)            -> Mesh, the whole slab i = 0, 1, 2 lying flat: the top at y 0, long along z, the origin in the middle
//   pezzi(i, m)             -> six Groups standing where they were (position = the middle of the piece), to be moved and turned at will; userData.r = half width. With the same surface as the whole one nothing is seen to change
//   dentro(i, x, z)         -> metres from the rim, positive inside: who is still on the ice
import * as THREE from 'three';
import { rumoreU, RUMORE } from './core.js'; import { testo } from './rete.js'; import { colonne, indici, figura } from './batteria_forme.js'; import { allaScheda } from './mattoni.js'; import { segnaposto } from './lesto.js';

export const MISURE = [14, 20, 28], SPESSE = [1.9, 2.3, 2.8];
const uVe = { value: segnaposto }; let D = null, chiesta = null; const G = {};
export const lastreLoad = () => chiesta ||= fetch(new URL('./modelli/lastre.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('lastre'); const d = JSON.parse(await testo(r, 'modelli/lastre.json')), t = await figura(d.foto[0]); t.wrapS = t.wrapT = THREE.RepeatWrapping; uVe.value = t; allaScheda(t); d.foto = null; D = d; }).catch(e => { chiesta = null; throw e; });
export const lastrePronte = () => !!D;
function forma(i, k) { return G[i + '_' + k] ||= (() => { const M = D.misure[MISURE[i]], q = M.forme[k], g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), a = colonne(q.a, q.n, 1, Uint16Array), A = new Float32Array(a.length), b = colonne(q.g, q.n, 4, Int8Array), B = new Uint8Array(b.length); for (let j = 0; j < p.length; j++) P[j] = M.lo[j % 3] + p[j] * M.s; for (let j = 0; j < a.length; j++) A[j] = a[j] / 200; for (let j = 0; j < b.length; j++) B[j] = b[j] + 128;
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aA', new THREE.BufferAttribute(A, 1)); g.setAttribute('aG', new THREE.BufferAttribute(B, 4, true)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; })(); }

// aG: the light that goes through, how far the nearest break is (/2 m), what kind of face (0 top, 1/3 side, 2/3 broken, 1 underneath), how far the rim is (/3 m)
const VERT = `attribute float aA; attribute vec4 aG; varying vec4 vG; varying vec2 vV; varying vec3 vT; varying vec3 vO;
`, VERT2 = `#include <begin_vertex>
 { vG=aG; vO=position; float l=step(.17,aG.z)*step(aG.z,.84); vV=mix(position.xz,vec2(aA,position.y),l); vec3 T=mix(vec3(1.,0.,0.),normalize(vec3(-normal.z,1e-4,normal.x)),l), B=mix(vec3(0.,0.,1.),vec3(0.,1.,0.),l); mat4 m=modelMatrix;
#ifdef USE_INSTANCING
 m=m*instanceMatrix;
#endif
 mat3 k=mat3(m); vec3 v=cameraPosition-(m*vec4(position,1.)).xyz; vT=vec3(dot(v,normalize(k*T)),dot(v,normalize(k*B)),dot(v,normalize(k*normal))); }`;
const TESTA = `uniform sampler2D tVe; uniform vec4 uCr; uniform float uLu,uNe,uSe; varying vec4 vG; varying vec2 vV; varying vec3 vT; varying vec3 vO; vec3 gLu; float gRu, gPa;
${RUMORE}
#ifdef QUADRO
uniform sampler2D tQu; uniform vec4 uQu; uniform vec4 uQm; uniform float uK;
#endif
`, CORPO = `#include <color_fragment>
 { float la=step(.17,vG.z)*step(vG.z,.84), ro=step(.5,vG.z)*la, d=vG.y*2., aa=fwidth(d)+.004; vec3 vt=normalize(vT); vec2 pa=-vt.xy/max(.40,vt.z)*.74, q=vV*.08333+uSe; /* pa: metres aside for each metre down, bent as the light bends */
  float a0=texture2D(tVe,q*1.9+.3).g, a1=texture2D(tVe,q+pa*.045).g, a2=texture2D(tVe,vec2(-q.y,q.x)*.72+.41+vec2(-pa.y,pa.x)*.10,1.3).g, n1=vn(vV*.30+uSe*9.), n2=vn(vV*1.5+uSe*5.), n3=vn(vV*6.5), lu=clamp(vG.x*2.3,0.,1.);
  vec3 c=mix(mix(vec3(.006,.075,.130),vec3(.016,.190,.275),n1),vec3(.14,.60,.70),lu*lu); c+=vec3(.16,.44,.52)*a2*.42+vec3(.44,.72,.78)*a1*.62;
  c=mix(c,vec3(.30,.70,.80)*(.55+.5*n2),ro*.42);
  float su=inverseTransformDirection(normalize(vNormal),viewMatrix).y, br=max((1.-la)*smoothstep(.36,.03,vG.w+(n2-.5)*.20+(n3-.5)*.07),la*(1.-ro)*smoothstep(-.95,-.12,vO.y+(n2-.5)*.7)*.85); br=max(br,(1.-la)*smoothstep(.56,.74,n1*.72+n2*.28)*.80);
  float ne=smoothstep(.30,.56,su+(n2-.5)*.34)*uNe; br=max(br,ne);
  float R=uCr.x*uCr.w*1.4, va=smoothstep(0.,2.2,R-length(vO.xz-uCr.yz)+(n2-.5)*1.8)*step(.001,uCr.x), w=(.035+.085*uCr.x)*va, li=smoothstep(w+aa,w-aa*.5,d+(n3-.5)*.06)*va, cu=smoothstep(w*.5+aa,w*.5-aa*.5,d)*smoothstep(.55,.95,uCr.x)*va, ra=smoothstep(.25,.65,a0)*smoothstep(1.5*uCr.x+.05,.1,d)*va;
  c=mix(c,vec3(.50,.78,.86),.34*va*uCr.x*smoothstep(1.7,0.,d)); vec3 gelo=mix(vec3(.70,.84,.93),vec3(.84,.91,.98),n2*.6+n3*.4);
#ifdef QUADRO
  { vec2 o=vO.xz+pa*uQm.z; o=vec2(.5-o.x/uQm.x,.5+(o.y-uQm.w*sign(uQm.y))/uQm.y)+(vec2(n2,vn(vV*1.5+17.))-.5)*.016; vec2 e=min(o,1.-o)*abs(uQm.xy); float b=(1.-la)*step(vG.z,.1)*smoothstep(-.15,1.5,min(e.x,e.y)+(n2-.5)*1.5+(n3-.5)*.35); vec3 p=texture2D(tQu,uQu.xy+clamp(o,0.,1.)*uQu.zw).rgb; br*=1.-b*.92*(1.-ne); c=mix(c,c*.30,b); gPa=b*(1.-.55*a1)*(1.-.5*ne); gLu=p*gPa*mix(.34,1.,uK)*mix(vec3(.62,.92,1.06),vec3(1.06,1.,.94),uK); }
#else
  gPa=0.; gLu=vec3(0.);
#endif
  diffuseColor.rgb=mix(c,gelo,br); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.88,.96,1.),max(li,ra*.85)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.008,.05,.085),cu); float op=max(br,max(li,ra)); gRu=mix(.13+.10*a1,.82,op); gLu+=c*vec3(.55,1.,1.05)*uLu*(.30+1.25*lu)*(1.-op*.8)*(1.-.6*gPa); gLu+=vec3(.10,.42,.50)*uLu*lu*op*.35; }`;
export function ghiaccioLastra({ luce = 0.5, neve = 0, seme = 0, quadro = null } = {}) { const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.13, envMapIntensity: 1 }), u = m.userData.u = { uCr: { value: new THREE.Vector4(0, 0, 0, 14) }, uLu: { value: luce }, uNe: { value: neve }, uSe: { value: seme } }; if (quadro) Object.assign(u, { tQu: quadro.t, uQu: { value: quadro.q }, uQm: { value: quadro.m }, uK: { value: 0 } });
  m.customProgramCacheKey = () => quadro ? 'banchisa ricordo' : 'banchisa'; m.onBeforeCompile = sh => { Object.assign(sh.uniforms, u, { tVe: uVe, tNz: rumoreU }); sh.vertexShader = VERT + sh.vertexShader.replace('#include <begin_vertex>', VERT2); sh.fragmentShader = (quadro ? '#define QUADRO\n' : '') + TESTA + sh.fragmentShader.replace('#include <color_fragment>', CORPO).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=gRu;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=gLu;')
    .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
#if NUM_DIR_LIGHTS > 0
 { vec3 L=directionalLights[0].direction; float k=max(dot(-normal,L),0.)*.55+max(dot(normalize(vViewPosition),-L),0.)*.25; reflectedLight.directDiffuse+=vec3(.16,.62,.70)*directionalLights[0].color*.318*k*vG.x*(1.-gPa); }
#endif`); }; return m; }
let comune = null; const diTutti = () => comune ||= ghiaccioLastra();
export function lastra(i, m = diTutti()) { const o = new THREE.Mesh(forma(i, 0), m); o.castShadow = o.receiveShadow = true; o.userData.keep = true; return o; }
export function pezzi(i, m = diTutti()) { return D.misure[MISURE[i]].centri.map(([x, z, r], k) => { const g = new THREE.Group(), o = new THREE.Mesh(forma(i, k + 1), m); o.castShadow = o.receiveShadow = true; o.userData.keep = true; o.position.set(-x, 0, -z); g.position.set(x, 0, z); g.add(o); g.userData.r = r; return g; }); }
export const scheggia = k => forma(0, k); // one piece of the small slab, for blocks lying about
export const orlo = i => D.misure[MISURE[i]].orlo;
export function dentro(i, x, z) { const Q = orlo(i), n = Q.length / 2; let d = 1e9, si = false; for (let a = 0, b = n - 1; a < n; b = a++) { const ax = Q[a * 2], az = Q[a * 2 + 1], bx = Q[b * 2], bz = Q[b * 2 + 1], ex = bx - ax, ez = bz - az, t = Math.max(0, Math.min(1, ((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez))); d = Math.min(d, Math.hypot(x - ax - t * ex, z - az - t * ez)); if (az > z !== bz > z && x < ax + (z - az) * ex / ez) si = !si; } return si ? d : -d; }
