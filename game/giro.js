// The Gran Tour is a journey by post. Where a landscape ends two great cockatiels come down from the sky and unroll across the road a letter as big as a palace; the picture of its stamp is the door of the next landscape:
// one drives into it as into a painting, and on the other side everything is already as it was in the picture, with its own light (luceMix in core.js). From far away the picture is printed on paper; from near it becomes a
// window, because it is a photograph of what will really be seen from there (art/giro_pacco.py, taken in the game). Everything depends on the metres, not on the seconds: who slows down finds the letter waiting.
import * as THREE from 'three';
import { scene, camera, worldAt, pathAt, roadY, clamp, lerp, TOUR, luceMix, rumoreU, RUMORE } from './core.js';
import { calopsitaVolo } from './calopsite.js'; import { timeU } from './strade.js'; import { figura, colonne, indici } from './batteria_forme.js'; import { testo, anticipa } from './rete.js'; import { allaScheda } from './mattoni.js'; import { segnaposto, semeDi, primaDi } from './lesto.js';

const PI = Math.PI;
// where the letters stand; the picture: from -15.5 to 15.5 metres across the road, from 0.15 to 21.25 above it; the envelope: from -38 to 38, from -6 to 38: beside it one already sees the new landscape coming. OCCHIO: how high above the road of the door the eye was, 24 metres before it
export const BUSTE = TOUR.slice(1).map(q => q[0]); const OCCHIO = [4.34, 9.1, 2.6, 8.94, 2.2], ALTO = 44, CIMA = 38, LARGO = 38;
// the light that falls on the paper in each landscape, and how much the picture shines on the paper round it
const CARTA = [[0.80, 0.75, 0.90, 0.55], [1, 0.985, 0.94, 0], [1, 0.99, 0.95, 0], [1, 0.92, 0.84, 0.10], [0.98, 0.84, 0.76, 0.30], [0.90, 0.92, 1, 0]], LUCE = [[0.86, 0.88, 0.90], [0.62, 0.86, 0.92], [0.80, 0.80, 0.92], [1, 0.76, 0.56], [0.76, 0.78, 1]];
const uL = { tF: { value: segnaposto }, uC: { value: new THREE.Vector2() }, uE: { value: new THREE.Vector4(0, 4, 400, 4) }, uS: { value: ALTO }, uH: { value: new THREE.Vector3() }, uO: { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, 0, 9, 0)) }, uTi: { value: new THREE.Vector4(1, 1, 1, 0) }, uMe: { value: new THREE.Vector3(1, 1, 1) }, uI: { value: 0 }, uM: { value: 0 } };
// uC: the cell of the picture; uE: the eye (to the right, above the road, metres before the door, how high it was for the picture); uM: how steep the road is beyond the door; uS: how much of the sheet is unrolled; uH: the hole that opens round whoever goes through (x, y, radius); uO: the rings of those who went through before (x, y, seconds, strength)
const letteraM = new THREE.ShaderMaterial({ fog: true, side: THREE.DoubleSide, uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), vertexShader: `uniform float uS, uT; varying vec2 vP; varying vec2 vB;
#include <fog_pars_vertex>
void main(){ vec3 q=position; vP=q.xy; vB=vec2(0.); float giu=${CIMA.toFixed(1)}-q.y, resto=giu-uS;
  if(resto>0.){ float R0=sqrt(max(${ALTO.toFixed(1)}-uS,0.)*.26/3.14159+1.1), R=sqrt(max(R0*R0-resto*.26/3.14159,.05)), f=(R0-R)*6.28319/.26; q.y=${CIMA.toFixed(1)}-uS-R*sin(f); q.z=R0-R*cos(f); vB=vec2(-.35*sin(f),1.); } // what is still rolled up
  else { float k=smoothstep(18.,31.,max(abs(q.x),(q.y-5.)*.95))*(1.-smoothstep(29.,38.,q.y)), a=q.x*.115+uT*1.35, b=q.x*.05-q.y*.10+uT*.95; q.z+=k*(.55*sin(a)+.80*sin(b)); vB.x=k*(.063*cos(a)+.072*cos(b)); } // the wind in the paper, never where the stamp is
  vec4 mvPosition=modelViewMatrix*vec4(q,1.); gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`, fragmentShader: `uniform sampler2D tF; uniform vec2 uC; uniform vec4 uE, uO[6], uTi; uniform vec3 uH, uMe; uniform float uT, uI, uM; varying vec2 vP; varying vec2 vB;
#include <fog_pars_fragment>
${RUMORE}
float sc(vec2 p, vec2 c, vec2 h){ vec2 d=abs(p-c)-h; return length(max(d,0.))+min(max(d.x,d.y),0.); }
void main(){ vec2 p=vP; float px=max(fwidth(p.x),fwidth(p.y)), lu=0.;
  // the hole with its wet edge, wherever somebody goes through
  if(uH.z>0.){ vec2 o=p-uH.xy; float r=length(o), a=atan(o.y,o.x), R=uH.z*(1.+.16*(vn(vec2(a*2.2+9.,uT*2.))-.5)+.05*sin(a*5.+uT*8.)); if(r<R) discard; lu=smoothstep(.55,.0,r-R); p+=o/max(r,.01)*.42*smoothstep(1.5,0.,r-R); }
  vec3 c; float neb=1.;
  if(!gl_FrontFacing){ // the inside of the envelope: the small blue pattern that hides what is written
    vec2 q=p*.62; float d=sin(q.x*3.1416+sin(q.y*2.1)*1.3)*sin(q.y*3.1416+sin(q.x*1.9)*1.1), w=smoothstep(.5,.12,px); c=mix(vec3(.56,.65,.80),vec3(.80,.85,.92),mix(.5,smoothstep(-.25,.25,d),w))*(.80+vB.x); }
  else { float sP=sc(p,vec2(0.,10.2),vec2(15.5,11.05)), sS=sc(p,vec2(0.,10.7),vec2(17.8,12.85));
    // the paper, its border of slanting stripes
    float fi=vn(p*vec2(2.6,.7))*.55+vn(p*vec2(.5,3.1)+7.)*.45; c=vec3(.945,.890,.780)*(.985+.03*fi);
    { float e=min(38.-abs(p.x),min(38.-p.y,p.y+6.)), t=fract((p.x+p.y*.85)/10.5), w=px/10.5; vec3 b=c; b=mix(b,vec3(.80,.19,.17),smoothstep(0.,w,t)*smoothstep(.27+w,.27,t)); b=mix(b,vec3(.17,.34,.63),smoothstep(.5-w,.5,t)*smoothstep(.77+w,.77,t)); c=mix(c,b,smoothstep(-px,px,2.7-e)); c*=1.-.10*smoothstep(1.,0.,abs(e-3.1))*step(2.7,e); }
    // what is written and printed: all from the same sheet, one reading for every dot
    vec2 uv=vec2(0.); float te=0., k=0., num=0.; 
    vec2 q=p-vec2(-2.9,30.1); if(abs(q.x)<13.4&&abs(q.y)<5.85){ uv=vec2(1344.,1532.)+vec2(q.x,-q.y)*23.9; te=23.9; k=1.; }
    q=p-vec2(20.4,25.6); q=vec2(q.x*.966+q.y*.259,q.y*.966-q.x*.259); if(length(q)<6.9){ uv=vec2(1860.,1572.)+vec2(q.x,-q.y)*25.7; te=25.7; k=1.; }
    q=p-vec2(-25.6,30.9); if(abs(q.x)<8.45&&abs(q.y)<2.7){ uv=vec2(1244.,1758.)+vec2(q.x,-q.y)*26.; te=26.; k=1.; }
    float st=smoothstep(px,-px,sS), onde=0.; { float x=p.x-27.4; if(x>0.&&x<7.2) for(int i=0;i<5;i++) onde=max(onde,smoothstep(.16+px,.16,abs(p.y-22.6-float(i)*1.5-.42*sin(p.x*1.25)))); }
    // the stamp: its shadow, its white border bitten by the holes
    c*=1.-.42*smoothstep(1.9,-.5,sc(p,vec2(.9,9.6),vec2(17.8,12.85)))*(1.-st); c+=uMe*uTi.w*.42*exp(-max(sS,0.)*.16)*(1.-st);
    { vec2 g=vec2(1.69524,1.71333), o=p-vec2(-17.8,-2.15), f=(fract(o/g+.5)-.5)*g; float h=min(length(vec2(f.x,min(abs(p.y+2.15),abs(p.y-23.55)))),length(vec2(f.y,min(abs(p.x+17.8),abs(p.x-17.8)))))-.50, m=st*smoothstep(-px,px,h); c=mix(c,vec3(1.,.990,.960)*(.985+.03*fi),m); st=m; }
    vec2 P=p; float li=0.; // the picture
    float pd=smoothstep(px,-px,sP);
    if(sP<px){ vec2 of=vec2(0.); for(int i=0;i<6;i++){ vec4 o=uO[i]; if(o.w>.002){ vec2 d=p-o.xy; float r=length(d)+.001, w=r-o.z*13.; float a=o.w*exp(-abs(w)*.42)*exp(-o.z*1.7); of+=d/r*sin(w*1.7)*a*.62; li+=cos(w*1.7)*a*.22; } }
      float d=uE.z, D=clamp(d,2.,24.); vec2 e=mix(vec2(0.,uE.w),uE.xy,smoothstep(40.,24.,d)); P=p+of; // from near it is a window: what is on the ground lies on the ground, the rest is far away and stays where it is
      if(P.y<e.y+D*uM-.02){ float z=D*max(P.y,0.)/max(e.y-P.y+D*uM,.01), k_=24./(24.+z); P=vec2((e.x+(P.x-e.x)*(D+z)/D)*k_,uE.w+(uM*z-uE.w)*k_); } else P=vec2(0.,uE.w)+(P-e)*(24./D);
      P.x=15.5-abs(mod(P.x+15.5,62.)-31.); P.y=clamp(P.y,.22,21.15);
      uv=uC+vec2((P.x+15.5)/31.*1008.,684.-(P.y-.15)/21.1*684.); te=32.5*24./clamp(d,2.,24.); k=2.; }
    vec3 t=te>0.?textureLod(tF,uv/2048.,max(log2(px*te),0.)).rgb:vec3(1.);
    vec3 car=c; if(k<1.5) car*=t; car*=1.-.62*onde; car*=uTi.rgb*(1.+vB.x*1.5);
    if(k>1.5){ float st_=smoothstep(34.,95.,uE.z); // printed from far, true from near
      vec3 s=t; float l=dot(s,vec3(.3,.59,.11)); s=mix(s,(floor(s*6.+.5)/6.)*.985+.012,.55*st_); s*=1.-.13*st_*smoothstep(.24,.10,px)*(.5+.5*sin(p.y*15.))*(1.1-l); s=mix(s,s*vec3(1.02,.995,.95)+vec3(.02,.016,.008),st_);
      { vec2 o=p-vec2(-12.9,17.6); if(abs(o.x)<2.2&&abs(o.y)<2.75&&st_>0.){ vec2 b=textureLod(tF,(vec2(1080.+uI*112.,1918.)+vec2(o.x,-o.y)*25.)/2048.,max(log2(px*25.),0.)).rg; s=mix(s,mix(vec3(.16,.10,.24),vec3(1.,.965,.88),b.r),max(b.g*.9,b.r)*st_); } }
      car=mix(car,s+li*.5,pd); neb=mix(1.,.55,pd); }
    c=car; }
  c=mix(c,min(c*1.25+vec3(.16,.15,.12),vec3(1.)),lu); gl_FragColor=vec4(c,1.);
#ifdef USE_FOG
  #ifdef FOG_EXP2
  float fo=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth);
  #else
  float fo=smoothstep(fogNear,fogFar,vFogDepth);
  #endif
  gl_FragColor.rgb=mix(gl_FragColor.rgb,fogColor,fo*neb);
#endif
}` }); Object.assign(letteraM.uniforms, uL, { uT: timeU, tNz: rumoreU });
const letteraG = (() => { const nx = 24, ny = 48, p = [], ix = []; for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) p.push(-LARGO + 2 * LARGO * i / nx, CIMA - ALTO * j / ny, 0); for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + nx + 1; ix.push(a, b, a + 1, a + 1, b, b + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 16, 0), 48); g.attributes.position.version = 1; return g; })();
semeDi(92, () => [letteraM]); primaDi(92, function* () { for (const v of ['lutino', 'pastello']) { calopsitaVolo(v); yield; } });

// the shapes made in Blender: points, normals, colours with their shade (written as square roots: the dark ones keep their steps)
const FORME = {}; export const forma = n => FORME[n];
function geo(q) { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), c = colonne(q.c, q.n, 3, Int8Array), C = new Float32Array(c.length); for (let i = 0; i < p.length; i++) { P[i] = q.lo[i % 3] + p[i] * q.s; C[i] = ((c[i] + 128) / 255) ** 2; } g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('color', new THREE.BufferAttribute(C, 3)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
let chiesto = null, pronto = false; export const giroLoad = () => chiesto ||= fetch(new URL('./modelli/giro.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('giro'); const d = JSON.parse(await testo(r, 'modelli/giro.json')), t = await figura(d.foto[0]); t.flipY = false; t.anisotropy = 1; t.needsUpdate = true; uL.tF.value = t; allaScheda(t); for (const k in d.forme || {}) { FORME[k] = geo(d.forme[k]); await new Promise(poi => setTimeout(poi, 0)); } pronto = true; }).catch(e => { chiesto = null; throw e; }); anticipa(92, giroLoad);

// ---------- the scene ----------
let G = null, X = null; const q = {}, K = 30;
function crea() { G = new THREE.Group(); G.name = 'busta'; G.rotation.order = 'YXZ'; const L = new THREE.Mesh(letteraG, letteraM); L.userData.keep = L.userData.vivo = true; G.add(L); const U = [-1, 1].map(l => { const o = calopsitaVolo(l < 0 ? 'lutino' : 'pastello'); o.scale.setScalar(K); o.rotation.order = 'YXZ'; o.traverse(f => { f.userData.keep = f.userData.vivo = true; if (f.isMesh) { f.castShadow = f.receiveShadow = false; if (f.geometry) f.geometry.attributes.position.version ||= 1; } }); G.add(o); return { o, l }; }); G.visible = false; scene.add(G); X = { L, U, i: -1, n: 0, s: new Map(), detto: 0 }; }
export function giroVia() { if (!G) return; scene.remove(G); G = X = null; }
// the middle of the stamp of the letter i, for whoever wants to do something there
export function posto(i) { const b = BUSTE[i], p = worldAt(b, 0), h = pathAt(b, q).h; return { x: p.x, y: roadY(b) + 10.7, z: p.z, h }; }
function metti(i) { const b = BUSTE[i], p = worldAt(b, 0), h = pathAt(b, q).h; X.i = i; X.h = h; X.y = roadY(b); X.detto = 0; X.s.clear(); G.position.set(p.x, X.y, p.z); G.rotation.set(0, h + PI, 0); uL.uC.value.set((i % 2) * 1024 + 8, (i >> 1) * 696 + 6); uL.uI.value = i; uL.uM.value = (roadY(b + 34) - roadY(b + 2)) / 32; uL.uMe.value.set(...LUCE[i]); for (const o of uL.uO.value) o.set(0, 0, 9, 0); }
const anello = (x, y, k) => { const o = uL.uO.value[X.n++ % 6]; o.set(x, y, 0, k); }, posa = t => t >= 1 ? 1 : 1 - Math.cos(t * PI * 2.5) * (1 - t) ** 2.2;
// attivo: this course, out of the menu; corre: the race is on. F: what the game does (sounds)
export function giroTick(dt, T, st, bots, attivo, corre, F) { if (!attivo || !pronto) { if (G) giroVia(); return; } if (!G) crea(); let i = 0; while (i < BUSTE.length && st.s > BUSTE[i] + 15) i++; if (i >= BUSTE.length) { G.visible = false; return; } if (i !== X.i) metti(i);
  const b = BUSTE[i], a = st.s - (b - 335); G.visible = a > 0; if (!G.visible) return; const k1 = clamp(a / 75, 0, 1), k2 = clamp((a - 62) / 84, 0, 1), giu = (1 - (1 - (1 - k1) ** 3)) * 105;
  if (corre && a > 4 && X.detto < 1) { X.detto = 1; F.arriva(i); } if (corre && k2 > 0.02 && X.detto < 2) { X.detto = 2; F.srotola(i); } if (corre && k2 > 0.40 && X.detto < 3) { X.detto = 3; F.tocca(i); }
  { const w = st.s >= b ? 1 : luceMix(st.s).w, A = CARTA[i], B = CARTA[i + 1]; uL.uTi.value.set(lerp(A[0], B[0], w), lerp(A[1], B[1], w), lerp(A[2], B[2], w), lerp(A[3], B[3], w)); } // the paper takes the light of the new landscape together with everything else
  G.position.y = X.y + giu; uL.uS.value = 0.4 + (ALTO - 0.4) * posa(k2); const co = Math.cos(X.h), si = Math.sin(X.h), dx = camera.position.x - G.position.x, dz = camera.position.z - G.position.z; uL.uE.value.set(-(dx * co - dz * si), camera.position.y - X.y, -(dx * si + dz * co), OCCHIO[i]);
  for (const { o, l } of X.U) { const f = 4.6 + 2.4 * (1 - k1), w = Math.sin(T * f + l * 0.5); o.position.set(l * 30, CIMA + 5.8 + 1.5 * Math.sin(T * f + l * 0.5 + 1.3), -0.8); o.rotation.set(-0.78 + 0.05 * w, -l * 0.20, -l * 0.10); for (const p of o.userData.wings) p.piv.rotation.z = p.sx * (0.16 + 0.62 * w); }
  for (const o of uL.uO.value) if (o.w > 0) { o.z += dt; if (o.z > 2.2) o.w = 0; }
  for (const r of bots) { const prima = X.s.get(r); if (prima !== undefined && prima < b && r.s >= b && r.s < b + 9) { anello(-r.u, 1.2, 1); if (corre) F.passa(i, r); } X.s.set(r, r.s); }
  { const d = st.s - (b - 3.2), su = 1.2 + (st.hopY || 0); uL.uH.value.set(-st.u, su, corre && d > 0 ? 1.15 * d : 0); if (corre && d > 0 && X.detto < 4) { X.detto = 4; anello(-st.u, su, 1.4); F.tuffo(i, st.u); } } }
