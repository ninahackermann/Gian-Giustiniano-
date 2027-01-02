// The Gran Tour is a journey by post. Where a landscape ends two great cockatiels come down from the sky and unroll across the road a letter as big as a palace; the picture of its stamp is the door of the next landscape:
// one drives into it as into a painting, and on the other side everything is already as it was in the picture, with its own light (luceMix in core.js). From far away the picture is printed on paper; from near it becomes a
// window, because it is a photograph of what will really be seen from there (art/giro_pacco.py, taken in the game). Everything depends on the metres, not on the seconds: who slows down finds the letter waiting.
import * as THREE from 'three';
import { scene, camera, renderer, worldAt, pathAt, roadY, heightAt, project, clamp, lerp, sstep, TOUR, BORGO, RICORDI, ARENARIA, BASALTO, ALBERO, FARO, ericaK, SOLO_OMBRA, luceMix, lavaY, rumoreU, RUMORE } from './core.js'; import { pietraU } from './roccia.js'; import { CALDO, botto, corde, cordaM, gocceM } from './lava.js'; import { peakAt } from './paesaggi.js'; import { golaR, RWS } from './manto.js'; import { sun, COLS } from './world.js';
import { calopsitaVolo, pettoM, piumaM } from './calopsite.js'; import { timeU, NOISE, haloMat } from './strade.js'; import { figura, colonne, indici } from './batteria_forme.js'; import { testo, anticipa } from './rete.js'; import { allaScheda } from './mattoni.js'; import { segnaposto, semeDi, primaDi } from './lesto.js'; import { MISURE, ghiaccioLastra, lastra as faiLastra, scheggia, lastreLoad } from './lastre.js';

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
semeDi(92, () => [letteraM, casaM, pozzaM, arenaM, basaltoM, colaM, ...BRACE, fiammeM, legnoM, fogliaM, terraM, stormoM, faroM, granitoM, ericaM, raggioM, tondoM, gobboM, scheggeM, chiaroM, ghiaccioLastra({ neve: 1, quadro: { t: uRi, q: new THREE.Vector4(), m: new THREE.Vector4(1, 1, 1, 0) } })]); primaDi(92, function* () { for (const v of ['lutino', 'pastello', 'fenice']) { calopsitaVolo(v); yield; } });

// the shapes made in Blender: points, normals, colours with their shade (written as square roots: the dark ones keep their steps)
const FORME = {}; export const forma = n => FORME[n];
function geo(q) { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), c = colonne(q.c, q.n, 3, Int8Array), C = new Float32Array(c.length); for (let i = 0; i < p.length; i++) { P[i] = q.lo[i % 3] + p[i] * q.s; C[i] = ((c[i] + 128) / 255) ** 2; } g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('color', new THREE.BufferAttribute(C, 3)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
let chiesto = null, pronto = false; export const giroLoad = () => chiesto ||= fetch(new URL('./modelli/giro.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('giro'); const d = JSON.parse(await testo(r, 'modelli/giro.json')), t = await figura(d.foto[0]); t.flipY = false; t.anisotropy = 1; t.needsUpdate = true; uL.tF.value = t; allaScheda(t); for (const k in d.forme || {}) { FORME[k] = geo(d.forme[k]); await new Promise(poi => setTimeout(poi, 0)); } uCa.tCa.value = await figura(d.foto[1], true); uCa.tDa.value = await figura(d.foto[2]); allaScheda(uCa.tCa.value); allaScheda(uCa.tDa.value); uFa.tCa.value = await figura(d.foto[3], true); uFa.tDa.value = await figura(d.foto[4]); allaScheda(uFa.tCa.value); allaScheda(uFa.tDa.value); uRi.value = await figura(d.foto[5], true); allaScheda(uRi.value); await lastreLoad(); RETTI_ = d.retti; for (const k in d.case) { CASE[k] = pezzo(d.case[k]); await new Promise(poi => setTimeout(poi, 0)); } { const T = d.fronde.terra, [x0, z0, k, w, h] = T.g, c = colonne(T.c, w * h, 2, Int8Array), t = new THREE.DataTexture(Uint8Array.from(c, x => x + 128), w, h, THREE.RGFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; allaScheda(t); FR = { chioma: chiomaG(CASE.cupola, d.fronde, d.retti, 1e4, 1), fili: filiG(d.fronde.fili), stormo: stormoG(d.fronde.posati), terra: t, dove: new THREE.Vector4(x0 - k / 2, z0 + k / 2, 1 / (k * w), 1 / (k * h)) }; uFo.value.set(...d.retti.fronda_a); } pronto = true; }).catch(e => { chiesto = null; throw e; }); anticipa(92, giroLoad);

// ---------- what has been built by hands along the journey (art/blender/giro_case.py) ----------
// One surface for everything: the sheet of the pictures (windows, boards, stones, branches: with their holes), how each dot is turned (R, G) and its own light (B). aC: colour with its shade (square roots); the fourth number: 0..99 a thing,
// 100..199 snow, 255 something that shines; the two last figures are how much warm light falls there from the windows and the lamps
const uCa = { tCa: { value: segnaposto }, tDa: { value: segnaposto } }, casaM = new THREE.MeshStandardMaterial({ roughness: 0.94 }); casaM.customProgramCacheKey = () => 'giro case'; casaM.onBeforeCompile = sh => vesteCasa(sh, uCa);
export function vesteCasa(sh, U, ombra) { Object.assign(sh.uniforms, U); if (ombra) sh.fragmentShader = sh.fragmentShader.replace('#include <aomap_fragment>', ombra); // (ombra: how the shade is there, for the sheets that want it warmer)
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; varying vec2 vQ; varying vec4 vC;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vQ=aQ; vC=aC;');
  sh.fragmentShader = `uniform sampler2D tCa, tDa; varying vec2 vQ; varying vec4 vC; vec3 daC;
vec3 pende(vec3 n,vec3 vP,vec2 uv,vec2 sl,float k){ vec3 q0=dFdx(vP),q1=dFdy(vP); vec2 a=dFdx(uv),b=dFdy(uv); vec3 r1=cross(q1,n),r2=cross(n,q0),T=r1*a.x+r2*b.x,B=r1*a.y+r2*b.y; float de=max(dot(T,T),dot(B,B)),q=de>0.?inversesqrt(de):0.; return normalize(n+(T*sl.x+B*sl.y)*q*k); }
` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 vec4 qC=texture2D(tCa,vQ); if(qC.a<.45) discard; daC=texture2D(tDa,vQ).rgb; float kC=vC.a*255., prC=step(230.,kC), neC=step(99.5,kC)*(1.-prC), caC=(kC-100.*neC)/99.*(1.-prC); diffuseColor.rgb=qC.rgb*vC.rgb*vC.rgb;`)
    .replace('#include <normal_fragment_maps>', 'normal=pende(normal,-vViewPosition,vQ,(daC.rg-.5)*2.,.9);')
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 totalEmissiveRadiance+=mix(vec3(1.,.46,.14),vec3(1.,.78,.42),daC.b)*daC.b*1.35*(1.-prC)+vC.rgb*vC.rgb*prC*1.45+diffuseColor.rgb*caC*vec3(1.05,.56,.22);`); }
const CASE = {}; export function pezzo(q) { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), u = colonne(q.u, q.n, 2, Uint16Array), U = new Float32Array(u.length), c = colonne(q.c, q.n, 4, Int8Array), C = new Uint8Array(c.length); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) U[i] = u[i] / 8192; for (let i = 0; i < c.length; i++) C[i] = c[i] + 128; g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(U, 2)); g.setAttribute('aC', new THREE.BufferAttribute(C, 4, true)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
// many of a kind: the near ones and the far ones in two drawings; only the near ones cast a shade
export class Fila { constructor(nome, L, vede, dove, mat = casaM, di = CASE, oltre = 460) { this.L = L; this.vede = vede; this.oltre = oltre; this.chi = ''; const fa = (g, om) => { const m = new THREE.InstancedMesh(g, mat, L.length); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = om; m.receiveShadow = true; m.userData.keep = true; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); dove.add(m); return m; }; this.V = fa(di[nome], true); this.F = fa(di[nome + '_l'] || di[nome], false); this.V.userData.subito = vede < oltre; /* what it shows was already there, drawn by F: it takes its place at once, no soft appearance (velo.js) */ }
  tick(s) { const v = [], f = []; let k = ''; this.L.forEach((o, i) => { const d = o.s - s; if (d < -(o.r || 32) || d > this.oltre) return; const qui = d < (o.vede || this.vede); (qui ? v : f).push(o); k += (qui ? 'v' : 'f') + i; }); if (k === this.chi) return; this.chi = k; for (const [m, l] of [[this.V, v], [this.F, f]]) { l.forEach((o, i) => m.setMatrixAt(i, o.m)); m.count = l.length; m.visible = l.length > 0; if (l.length) { m.instanceMatrix.clearUpdateRanges(); m.instanceMatrix.addUpdateRange(0, l.length * 16); m.instanceMatrix.needsUpdate = true; } } }
  via() { this.V.dispose(); this.F.dispose(); } }
// the warm light that lies on the snow under a lantern, before a door, under the arch of the post office
export const pozzaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, fog: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: { uC: { value: new THREE.Color(0.60, 0.43, 0.22) } }, vertexShader: `varying vec2 vU; varying float vK;
void main(){ vU=position.xz*2.; vec4 p=vec4(position,1.);
#ifdef USE_INSTANCING
  p=instanceMatrix*p;
#endif
  vec4 q=modelViewMatrix*p; vK=smoothstep(330.,120.,-q.z); gl_Position=projectionMatrix*q; }`, fragmentShader: `uniform vec3 uC; varying vec2 vU; varying float vK; void main(){ float r=dot(vU,vU), a=max(0.,1.-r); gl_FragColor=vec4(uC,.46)*(a*a*a*1.05*vK); }` });
export const pozzaG = (() => { const g = new THREE.PlaneGeometry(1, 1, 1, 1).rotateX(-PI / 2); g.attributes.position.version ||= 1; return g; })();
let B = null; const _o = new THREE.Object3D(), VEDE = { casaporta: 190, baita_a: 105, baita_b: 105, chiesa: 120, abete: 120, lanterna: 60 };
function borgoPosa() { const g = new THREE.Group(), D = {}; g.name = 'borgo'; const metti = (n, s, u, gira, k, giu = 0) => { const p = worldAt(s, u), h = pathAt(s, q).h; let y = u ? heightAt(s, u) : roadY(s); if (n.startsWith('baita')) { const r = h - Math.sign(u) * (PI / 2 + gira), a = (n === 'baita_a' ? 7.6 : 5) * k, d = 7 * k; y = 1e9; for (const x of [-a, 0, a]) { const o = project(p.x + Math.cos(r) * x + Math.sin(r) * d, p.z - Math.sin(r) * x + Math.cos(r) * d, s); y = Math.min(y, heightAt(o.s, o.u) + 0.35); } } /* the lowest corner of the front lies on the ground */ _o.position.set(p.x, y + giu, p.z); _o.rotation.set(0, u ? h - Math.sign(u) * (PI / 2 + gira) : h + PI, 0); _o.scale.setScalar(k); _o.updateMatrix(); (D[n] ||= []).push({ s, u, m: _o.matrix.clone() }); };
  for (const [n, s, u, gira, k] of BORGO) metti(n, s, u, gira, k); for (let i = 0; i < 14; i++) { const s = 3552 + i * 23.5; if (Math.abs(s - 3712) > 12) metti('lanterna', s, i % 2 ? 17.2 : -17.2, 0, 1); }
  const L = [], a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3(), su = new THREE.Vector3(), pt = (s, u, v) => { const p = worldAt(s, u); return v.set(p.x, Math.abs(u) < 15 ? roadY(s) : heightAt(s, u), p.z); }, pozza = (s, u, ls, lu, alto = 0.16) => { pt(s - ls / 4, u, a); pt(s + ls / 4, u, b); b.sub(a).multiplyScalar(2); pt(s, u - lu / 4, a); pt(s, u + lu / 4, c); c.sub(a).multiplyScalar(2); su.crossVectors(b, c).normalize(); pt(s, u, a).addScaledVector(su, alto); L.push(new THREE.Matrix4().makeBasis(c, su, b).setPosition(a)); };
  for (const o of D.lanterna) pozza(o.s, o.u - Math.sign(o.u) * 1.3, 10, 7.5); pozza(3704, 0, 26, 33, 0.3); pozza(3699, 19.5, 11, 9); pozza(3699, -19.5, 11, 9); for (const [n, s, u, gira, k] of BORGO) if (n.startsWith('baita')) { const d = (n === 'baita_a' ? 9.6 : 8.6) * k; pozza(s - Math.sin(gira) * d, u - Math.sign(u) * Math.cos(gira) * d, 11, 9, 0.5); }
  const P = new THREE.InstancedMesh(pozzaG, pozzaM, L.length); L.forEach((m, i) => P.setMatrixAt(i, m)); P.frustumCulled = false; P.userData.keep = true; P.renderOrder = 2; g.add(P);
  B = { g, P, file: Object.entries(D).map(([n, L]) => new Fila(n, L, VEDE[n], g)) }; scene.add(g); }
function borgoVia() { if (!B) return; scene.remove(B.g); for (const f of B.file) f.via(); B.P.dispose(); B = null; }

// ---------- the desert: a gorge of sandstone with its arch (art/blender/giro_rocce.py) ----------
// The layers are drawn here, with the same folds the sculpture was made with (piega, letti): cream where the stone is hard, rust in the thin soft ones, a groove between one and the next; the grain is the picture of the
// stone that the other landscapes use, laid from three sides
const arenaM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }); arenaM.customProgramCacheKey = () => 'giro arena'; arenaM.onBeforeCompile = sh => { sh.uniforms.tRo = pietraU;
  sh.vertexShader = 'varying vec3 vO, vNo, vAx;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vO=position; vNo=normal; { vec4 a_=vec4(1.,0.,0.,0.);
#ifdef USE_INSTANCING
 a_=instanceMatrix*a_;
#endif
 vAx=(modelViewMatrix*a_).xyz; }`);
  sh.fragmentShader = `varying vec3 vO, vNo, vAx; uniform sampler2D tRo; vec3 pS; float pF, sa;
float leA(float s){ return .5+.5*sin(s*.92+1.1*sin(s*.37+.6)); }
float leB(float s){ return .5+.5*sin(s*2.9+1.7*sin(s*.61+2.)); }
` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec3 nO=normalize(vNo), w=abs(nO); w*=w; w*=w; w/=w.x+w.y+w.z; vec3 q=vO*.060; vec3 a=texture2D(tRo,q.zy).rgb, b=texture2D(tRo,q.xy+vec2(.37,.0)).rgb, c=texture2D(tRo,q.xz+.71).rgb; float gr=a.b*w.x+b.b*w.z+c.b*w.y;
   float s=vO.y+1.35*sin(vO.x*.115+vO.z*.063)+.95*sin(vO.z*.141-vO.x*.052+1.7)+.5*(gr-.55), px=fwidth(s), vi=1.-smoothstep(.55,.85,nO.y), A=leA(s), D=leB(s), li=texture2D(tRo,vec2(vO.x*.0045+vO.z*.0052,s*.19)).b-.55, e=.09;
   sa=smoothstep(.22,.52,nO.y)*smoothstep(5.,2.4,vO.y); vi*=1.-sa; // sand lies at the foot: no layers there
   vec3 t=mix(vec3(1.),vec3(1.24,1.50,1.50),.66*smoothstep(.50,.82,A)*vi); t=mix(t,vec3(.70,.58,.58),.55*smoothstep(.56,.88,D)*(1.-smoothstep(.40,.72,A))*vi);
   t*=mix(vec3(1.),vec3(1.00,.80,.72),.80*smoothstep(-.1,.7,sin(s*.235+.9))*(1.-sa)); t=mix(t,t*vec3(1.05,1.10,1.06),smoothstep(-.1,-.8,sin(s*.235+.9))*vi); // some of the great layers are redder, some paler
   diffuseColor.rgb*=t*(1.+.42*li*smoothstep(.9,.2,px)*vi)*mix(.80+.36*gr,1.02,sa);
   vec3 ay=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz), ax=normalize(vAx), az=cross(ax,ay); a.xy=(a.xy-.5)*1.7; b.xy=(b.xy-.5)*1.7; c.xy=(c.xy-.5)*1.7; pS=w.x*(az*a.x+ay*a.y)+w.z*(ax*b.x+ay*b.y)+w.y*(ax*c.x+az*c.y);
   pF=(smoothstep(.08,.46,leB(s+e))-smoothstep(.08,.46,leB(s-e)))/(2.*e)*.20*vi*smoothstep(.8,.15,px)+(smoothstep(.10,.50,leA(s+e))-smoothstep(.10,.50,leA(s-e)))/(2.*e)*.34*vi*smoothstep(1.6,.4,px); pS=pS*(1.-.88*sa)*.85-ay*pF; }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 normal=normalize(normal+pS-normal*dot(normal,pS)*.6);`).replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.30,.55,.15)); a=mix(vec3(g),a,.20)*vec3(1.16,.98,.84); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*(1.12+.30*max(normal.z,0.)); reflectedLight.indirectSpecular*=.3; } // between two walls of sandstone the shade is warm: they light each other`); };
let R = null; const QUANDO = { arco: 210, pinna_a: 120, pinna_b: 120, pinna_c: 120, guglie: 150, mesa: 0 };
function roccePosa() { const g = new THREE.Group(), D = {}; g.name = 'rocce'; for (const [n, s, u, gira, k] of ARENARIA) { const p = worldAt(s, u), h = pathAt(s, q).h, r = u ? h - Math.sign(u) * (PI / 2 + gira) : h + PI; let y = u ? 1e9 : roadY(s) - 0.15; if (u) for (const x of [-16, 0, 16]) { const o = project(p.x + Math.cos(r) * x * k, p.z - Math.sin(r) * x * k, s); y = Math.min(y, heightAt(o.s, o.u) + 0.1); } _o.position.set(p.x, y, p.z); _o.rotation.set(0, r, 0); _o.scale.setScalar(k); _o.updateMatrix(); (D[n] ||= []).push({ s, u, m: _o.matrix.clone() }); }
  R = { g, file: Object.entries(D).map(([n, L]) => new Fila(n, L, QUANDO[n], g, arenaM, FORME, n === 'mesa' ? 900 : 460)) }; scene.add(g); }
function rocceVia() { if (!R) return; scene.remove(R.g); for (const f of R.file) f.via(); R = null; }

// ---------- the volcano: a gorge of basalt pipes, with the lava that falls between them (art/blender/giro_basalto.py) ----------
// aQ: across the face (0..1), how high above the road / 10 + 1; aC: how much sky, how much fire, the tone of its column, what it is (0 a side, .5 a head, 1 a broken end). The worn edges, the joints, the drums that are each turned a little
// are drawn here: every face of the shape is a plain rectangle
export const basaltoM = new THREE.MeshStandardMaterial({ roughness: 0.92 }); basaltoM.customProgramCacheKey = () => 'giro basalto'; basaltoM.onBeforeCompile = sh => { sh.uniforms.tRo = pietraU; sh.uniforms.uT = timeU;
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; varying vec2 vQ; varying vec4 vC; varying vec3 vTg, vOb;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=aQ; vC=aC; vOb=position; { vec4 t_=vec4(-normal.z,0.,normal.x,0.);
#ifdef USE_INSTANCING
 t_=instanceMatrix*t_;
#endif
 vTg=(modelViewMatrix*t_).xyz; }`);
  sh.fragmentShader = `varying vec2 vQ; varying vec4 vC; varying vec3 vTg, vOb; uniform sampler2D tRo; uniform float uT; vec3 bN, bC; float bK;
float hb(float n){ return fract(sin(n*12.9898)*43758.5453); }
` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { float e=vQ.x*2.-1., y=(vQ.y-1.)*10., to=vC.b, fi=1.-step(.25,vC.a), te=step(.25,vC.a)*(1.-step(.75,vC.a)), px=fwidth(y)+fwidth(e)*.5, vic=smoothstep(1.3,.3,px);
   float pa=5.2+4.6*hb(to*31.7+1.), j=y/pa+to*9.3, n=floor(j), f=j-n, di=min(f,1.-f)*pa, w=max(.040,px*.6), gi=(1.-smoothstep(w,w*2.1+.03,di))*fi*vic*(.45+.55*hb(n+to*17.)), h1=hb(n+to*57.), h2=hb(n*1.7+to*91.+3.), b=smoothstep(.74,1.,abs(e))*fi;
   vec3 g=texture2D(tRo,fi>.5?vec2(e*.060+to*7.3+h1*.5,y*.055+to*3.1):vOb.xz*.075).rgb, T=normalize(vTg), U=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);
   bC=mix(vec3(.098,.092,.100),vec3(.178,.163,.160),to*.75+.25*h1); bC=mix(bC,vec3(.300,.262,.235),te*(.75+.25*to)); bC=mix(bC,vec3(.090,.072,.070),step(.75,vC.a));
   bC*=(.66+.62*g.b)*(.92+.16*h2); bC*=1.+.70*smoothstep(.70,.93,abs(e))*fi*smoothstep(.30,.70,g.b); bC*=1.-.78*smoothstep(.955-px*.35,1.,abs(e))*fi; bC*=1.-.58*gi; diffuseColor.rgb=bC*(.16+.84*vC.r);
   bK=max(smoothstep(.88,1.,abs(e))*fi,gi*.8)*smoothstep(7.,1.2,y);
   bN=(T*(sign(e)*b*b*.95+(h2-.5)*.26)+U*((f<.5?-1.:1.)*(1.-smoothstep(w,w*2.+.16,di))*.45*vic+(h1-.5)*.10)+T*(g.x-.5)*1.1+U*(g.y-.5)*1.1)*fi; }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 normal=normalize(normal+bN);`).replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 { float q=vC.g*(.90+.10*sin(uT*1.6+vC.b*37.)+.05*sin(uT*4.1+vOb.x)); totalEmissiveRadiance+=bC*vec3(7.2,2.0,.40)*q*q*(.55+.45*q)+vec3(1.,.34,.05)*bK*smoothstep(.40,.85,q)*.95; }`)
    .replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.30,.55,.15)); a=mix(vec3(g),a,.50)*vec3(1.04,.99,1.02); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*1.25; reflectedLight.indirectSpecular*=.5*vC.r; }`); };
// the lava: aQ: across (0..1), how many seconds ago it came out / 10: what floats on it runs fast where it falls, slowly where it spreads; aC: how hot, how much it falls
export const colaM = new THREE.ShaderMaterial({ fog: true, side: THREE.DoubleSide, uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), vertexShader: `attribute vec2 aQ; attribute vec4 aC; varying vec2 vQ; varying vec4 vC;
#include <fog_pars_vertex>
void main(){ vQ=aQ; vC=aC; vec4 p=vec4(position,1.);
#ifdef USE_INSTANCING
  p=instanceMatrix*p;
#endif
  vec4 mvPosition=modelViewMatrix*p; gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`, fragmentShader: `uniform float uT; varying vec2 vQ; varying vec4 vC;
#include <fog_pars_fragment>
` + NOISE + CALDO + `void main(){ float x=vQ.x*2.-1., q=vQ.y*10.-uT, ca=vC.g, w=vn(vec2(x*1.3+3.,q*.55))-.5; vec2 p=vec2(x*(2.3+1.6*ca)+w*1.1,q*1.05);
  float a=vn(p), b=vn(p*vec2(2.3,2.1)+7.3), d=abs(vn(p*vec2(1.5,1.3)+21.)-.5)*2., m=a*.62+b*.38-.045*ca, cr=smoothstep(.56,.63,m), or=smoothstep(.46,.56,m)*(1.-cr);
  float h=.45+.42*(b-.5)+.30*smoothstep(.24,.0,d)+.26*or+.07*ca-.34*smoothstep(.62,1.,abs(x)+(b-.5)*.35);
  vec3 c=caldo(h*(.88+.26*vC.r)); c=mix(c,vec3(.040,.010,.009)+vec3(.52,.045,.0)*smoothstep(.71,.56,m),cr); gl_FragColor=vec4(c*1.05,1.);
#include <colorspace_fragment>
#include <fog_fragment>
}` }); colaM.uniforms.uT = timeU; colaM.uniforms.tNz = rumoreU;
const LAVA_DI = { organo: 'lava_o', canne_a: 'lava_a' }, RIVI = [[-1, 2161, 2402], [1, 2161, 2402]]; // which fall goes with which wall; the two streams beside the road: side, from metre, to metre
let V = null; function basaltoPosa() { const g = new THREE.Group(), D = {}, C = {}; g.name = 'basalto';
  for (const [n, s, u, gira, k] of BASALTO) { const p = worldAt(s, u), h = pathAt(s, q).h; _o.position.set(p.x, roadY(s), p.z); _o.rotation.set(0, u ? h - Math.sign(u) * (PI / 2 + gira) : h + PI, 0); _o.scale.setScalar(k); _o.updateMatrix(); const o = { s, u, r: u ? 42 : 132, m: _o.matrix.clone() }; (D[n] ||= []).push(o); if (LAVA_DI[n]) (C[LAVA_DI[n]] ||= []).push(o); }
  const P = [], Q = [], A = [], I = []; for (const [l, da, a] of RIVI) { const z = P.length / 3; let k = 0; for (let s = da; s <= a; s += 4, k++) { const t = sstep(da, da + 12, s) * sstep(a, a - 12, s); for (let j = 0; j < 4; j++) { const w = worldAt(s, l * (15.1 + 4.3 * t * j / 3)); P.push(w.x, roadY(s) - 0.06, w.z); Q.push(j / 3, -s / 8.5); A.push(0.72, 0, 0.5, 1); } if (k) for (let j = 0; j < 3; j++) { const e = z + k * 4 + j - 4; I.push(e, e + 1, e + 4, e + 1, e + 5, e + 4); } } }
  const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); r.setAttribute('aQ', new THREE.Float32BufferAttribute(Q, 2)); r.setAttribute('aC', new THREE.Float32BufferAttribute(A, 4)); r.setIndex(I); const R = new THREE.Mesh(r, colaM); R.userData.keep = R.userData.vivo = true; g.add(R);
  V = { g, R, file: [...Object.entries(D).map(([n, L]) => new Fila(n, L, 1e9, g, basaltoM)), ...Object.entries(C).map(([n, L]) => { const f = new Fila(n, L, 1e9, g, colaM); f.V.castShadow = f.V.receiveShadow = false; return f; })] }; golaR.value.set(RIVI[0][1], RIVI[0][2], RIVI[1][2]); scene.add(g); }
function basaltoVia() { if (!V) return; scene.remove(V.g); for (const f of V.file) f.via(); V.R.geometry.dispose(); golaR.value.setScalar(1e9); V = null; }

// ---------- the phoenix: a cockatiel of fire sleeps in the lake of lava. While the kart is in the air over the crest of basalt it comes out, opens its wings, flies ahead for a moment, then dives into the crater, and the mountain answers ----------
// its feathers are those of our cockatiels: embers that burn from inside, the fire runs along them towards the tail
const BRACE = [pettoM, piumaM].map((m, i) => { const f = new THREE.MeshStandardMaterial({ map: m.map, normalMap: m.normalMap, vertexColors: true, roughness: 0.9, alphaTest: m.alphaTest, side: m.side }); f.customProgramCacheKey = () => 'giro brace' + i; f.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU;
  sh.vertexShader = 'varying vec3 vPo;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vPo=position;'); sh.fragmentShader = 'varying vec3 vPo; uniform float uT;\n' + NOISE + sh.fragmentShader.replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n' + (i ? ' normal=normalize(vNormal);' : ''))
    .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
 { float n=vn(vec2(vPo.x*11.+vPo.y*6.,vPo.z*8.+uT*2.4))*.6+vn(vec2(vPo.x*27.-vPo.y*9.,vPo.z*21.+uT*4.6))*.4, w=smoothstep(.38,.74,n), lu=dot(diffuseColor.rgb,vec3(.34,.56,.10)); totalEmissiveRadiance+=diffuseColor.rgb*(.26+.70*w)+vec3(1.,.42,.06)*w*w*(.08+.50*lu); }`)
    .replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse*=vec3(1.,.62,.42);'); }; return f; });
// its flames: ribbons that always show their face to the eye. position: where they are born; aD: where they go, how long; aU: across (-1..1), along (0..1), half width (below 0: a long feather of the tail, with its barbs), its turn
export const fiammeM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, side: THREE.DoubleSide, uniforms: { uT: timeU, tNz: rumoreU, uF: { value: 1 } }, vertexShader: `attribute vec3 aD; attribute vec4 aU; uniform float uT,uF; varying vec3 vF; varying float vO;
void main(){ float t=aU.y, f=aU.w*6.28, W=abs(aU.z)*mix(.70,1.,smoothstep(0.,.22,t))*(aU.z>0.?1.-.45*t:1.-.80*t*t); vO=step(aU.z,0.); float m=1.-.38*vO; vec3 d=mat3(modelMatrix)*aD*uF; float L=length(d), K=length(modelMatrix[1].xyz); vec3 n=d/max(L,.001), a=normalize(cross(n,vec3(.02,1.,.01))), b=cross(a,n), c=(modelMatrix*vec4(position,1.)).xyz+d*t;
  c+=a*L*t*t*m*(.10*sin(t*5.2-uT*5.6+f)+.04*sin(t*11.-uT*9.3+f*2.)*(1.-vO))+b*L*t*t*(.09*m*sin(t*4.6-uT*4.9+f*1.7)-.10); vec3 s=normalize(cross(n+b*.10*cos(t*5.-uT*5.+f),cameraPosition-c)); c+=s*aU.x*W*K; vF=vec3(aU.x,t,aU.w); gl_Position=projectionMatrix*viewMatrix*vec4(c,1.); }`,
  fragmentShader: `uniform float uT; varying vec3 vF; varying float vO;
` + NOISE + `void main(){ float x=vF.x, t=vF.y, s=vF.z*31., y=abs(x), n=vO>.5?vn(vec2(y*2.1+s,t*12.-y*2.4-uT*3.2))*.62+vn(vec2(y*4.6-s,t*27.-y*5.-uT*6.))*.38:vn(vec2(x*1.5+s,t*4.2-uT*3.1))*.6+vn(vec2(x*3.4-s,t*9.5-uT*6.))*.4, b=1.-y, a=smoothstep(.02,.38,b*1.3-t*(.92-.72*vO)+(n-.5)*(1.25+.35*vO)+.10)*smoothstep(1.,.90-.08*(1.-vO),t), h=clamp(b*.85+(n-.5)*.85-t*(.62-.20*vO)+.16+.34*vO*smoothstep(.16,.03,y)*(1.-t),0.,1.);
  if(a<.01) discard; vec3 c=mix(vec3(.58,.020,.004),vec3(1.,.20,.012),smoothstep(.06,.42,h)); c=mix(c,vec3(1.,.58,.13),smoothstep(.48,.92,h)); gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
  gl_FragColor=vec4(gl_FragColor.rgb*a,a*.90); }` });
export const lingue = L => { const P = [], D = [], U = [], I = []; L.forEach(([x, y, z, dx, dy, dz, l, w], k) => { const M = w < 0 ? 22 : 8, m = l / Math.hypot(dx, dy, dz), a = P.length / 3; for (let j = 0; j <= M; j++) for (const e of [-1, 0, 1]) { P.push(x, y, z); D.push(dx * m, dy * m, dz * m); U.push(e, j / M, w, (k * 0.381) % 1); } for (let j = 0; j < M; j++) for (const e of [0, 1]) { const q = a + j * 3 + e; I.push(q, q + 1, q + 3, q + 1, q + 4, q + 3); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aD', new THREE.Float32BufferAttribute(D, 3)); g.setAttribute('aU', new THREE.Float32BufferAttribute(U, 4)); g.setIndex(I); return g; };
// the jets of lava it throws up when it comes out: those of the lake (lava.js), with a clock of their own
const uSp = { value: -1 }, SPRUZZO = new Map([cordaM, gocceM].map(m => { const k = m.clone(); k.uniforms.uT = timeU; if (k.uniforms.tNz) k.uniforms.tNz = rumoreU; k.uniforms.uQ = uSp; return [m, k]; }));
// da: where the kart is when it wakes up (the climb of the crest); s, u: where it comes out; via: when it leaves for the mountain; su: how long it takes. fenice, for who wants to add sounds or points: k = seconds since it came out (-1: it is not there)
const FEN = { da: 2428, s: 2558, u: -29, grande: 42, via: 3.0, su: 2.7 }; export const fenice = { k: -1, x: 0, y: 0, z: 0 };
let FE = null; function fenicePosa() { const g = new THREE.Group(), v = new THREE.Group(), o = calopsitaVolo('fenice'), vivo = m => { m.userData.keep = m.userData.vivo = true; m.castShadow = m.receiveShadow = m.frustumCulled = false; return m; }; g.name = 'fenice'; o.rotation.order = 'YXZ'; o.scale.setScalar(FEN.grande);
  o.traverse(f => { if (!f.isMesh) return; vivo(f); f.geometry.attributes.position.version ||= 1; f.material = f.material === pettoM ? BRACE[0] : f.material === piumaM ? BRACE[1] : f.material; });
  const F = (L, dove) => { const m = vivo(new THREE.Mesh(lingue(L), fiammeM)); m.renderOrder = 5; dove.add(m); };
  F([...[-0.40, -0.19, 0, 0.19, 0.40].map((a, i) => [a * 0.05, 0.010, -0.33, Math.sin(a), -0.05 + 0.05 * (i % 2), -Math.cos(a), [0.74, 1.02, 1.22, 1.02, 0.74][i], -0.050]), ...[-0.22, 0, 0.22].map((a, i) => [a * 0.05, 0.016, -0.25, Math.sin(a), 0.02, -Math.cos(a), 0.50 + 0.14 * (i === 1), 0.052]), ...[-0.3, 0, 0.3].map((a, i) => [a * 0.03, 0.082, 0.17 - 0.012 * i, a, 0.9, -0.8, 0.17 + 0.05 * (i === 1), 0.022])], o);
  for (const { piv, sx } of o.userData.wings) F([0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.345].map((x, i) => [sx * x, -0.005, [-0.085, -0.08, -0.072, -0.075, -0.08, -0.066, -0.045][i], sx * (0.15 + 0.11 * i), 0.02, -1, 0.12 + 0.030 * i, 0.030 + 0.002 * i]).concat([[sx * 0.365, -0.006, 0.0, sx, 0.05, -0.45, 0.24, 0.030]]), piv);
  const C = new THREE.Group(), al = new THREE.Sprite(new THREE.SpriteMaterial({ map: haloMat.map, color: 0xff5a14, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false, fog: false })), la = al.clone(); la.material = al.material.clone(); al.renderOrder = 4; la.renderOrder = 4; { const p = worldAt(FEN.s, FEN.u), y = lavaY(FEN.s), L = []; for (let i = 0; i < 12; i++) { const a = i * 2.399, r0 = 1.6 + 1.6 * ((i * 0.618) % 1), r1 = r0 + 6 + 11 * ((i * 0.382 + 0.2) % 1), H = 6 + 9 * ((i * 0.618 + 0.35) % 1); L.push([{ x: p.x + Math.cos(a) * r0, y: y - 1, z: p.z + Math.sin(a) * r0 }, { x: p.x + Math.cos(a) * r1, y: y + 0.1, z: p.z + Math.sin(a) * r1 }, H, 0.55 + 0.50 * ((i * 0.27) % 1), 0.27 * Math.sqrt(H) + 0.2, 0, 0.14 * ((i * 0.73) % 1), 0.26]); } corde(C, L); for (const m of C.children) m.material = SPRUZZO.get(m.material) || m.material; }
  v.visible = false; v.add(o, C, al, la); g.add(v); scene.add(g); fenice.k = -1; FE = { g, v, o, C, al, la, t: -1, S: 0, vs: 0, P: new THREE.Vector3(), R: new THREE.Vector3(), yaw: 0, pi: 1.3, ro: 0, da: null, detto: 0 }; }
function feniceVia() { if (!FE) return; scene.remove(FE.g); FE.g.traverse(m => { if (m.isMesh && m.material === fiammeM) m.geometry.dispose(); }); FE = null; botto.value = 0; fenice.k = -1; }
const giroA = (a, b) => Math.atan2(Math.sin(b - a), Math.cos(b - a)); // from one direction to another, by the short way
function feniceTick(dt, st, corre, F) { const f = FE, { o, v, C, al, la, P, R } = f, cam = camera.position; if (f.t < 0) { if (!corre || st.s < FEN.da || st.s > FEN.da + 40) return; f.t = 0; f.S = FEN.s; f.vs = 0; f.pi = 1.35; f.ro = 0; f.da = null; f.U = undefined; f.vl = 0; f.detto = 0; f.yaw = pathAt(FEN.s, q).h; const p = worldAt(f.S, FEN.u); P.set(p.x, lavaY(f.S) - 14, p.z); }
  const t = f.t += dt, fine = FEN.via + FEN.su; if (t > fine + 4) { v.visible = false; fenice.k = -1; botto.value = 0; return; } v.visible = true; fenice.k = t; const dico = k => { if (f.detto < k) { f.detto = k; F.fenice?.(k); } };
  dico(1); C.visible = t < 2.2; uSp.value = t; const apre = sstep(0.38, 0.95, t); if (t > 0.5) dico(2); let yaw, pi, lontano = 0;
  if (t < FEN.via) { // it leaps out like a dolphin, opens its wings at the top, comes over the road ahead of whoever drives
    const vuole = t < 0.28 ? 0 : st.v + clamp((st.s + 82 - f.S) * 1.5, -16, 30); f.vs += clamp(vuole - f.vs, -58 * dt, 58 * dt); f.S += f.vs * dt; const U = lerp(FEN.u, 1.5, sstep(0.45, 2.5, t)), H0 = lavaY(FEN.s) - roadY(FEN.s) - 14, k = clamp(t / 1.2, 0, 1), H = lerp(H0, 27, 1 - (1 - k) ** 2.1) - 8 * sstep(1.25, 2.8, t), p = worldAt(f.S, U), y = roadY(f.S) + H, vx = (p.x - P.x) / Math.max(dt, 0.004), vy = (y - P.y) / Math.max(dt, 0.004), vz = (p.z - P.z) / Math.max(dt, 0.004), vh = Math.hypot(vx, vz);
    P.set(p.x, y, p.z); yaw = vh > 6 ? Math.atan2(vx, vz) : f.yaw; pi = clamp(Math.atan2(vy, Math.max(vh, 5)) + 0.16, 0.02, 1.4); f.vl = (U - (f.U ?? U)) / Math.max(dt, 0.004); f.U = U; R.subVectors(P, cam); }
  else { dico(3); if (!f.da) { const d = Math.hypot(R.x, R.z); f.da = { a: Math.atan2(R.x, R.z), e: Math.atan2(R.y, d), d: R.length() }; } // then it goes straight into the crater: seen from the kart
    const k = clamp((t - FEN.via) / FEN.su, 0, 1), cx = peakAt.x - cam.x, cz = peakAt.z - cam.z, d1 = Math.hypot(cx, cz), a1 = Math.atan2(cx, cz), e1 = Math.atan2(404 - cam.y, d1), w = sstep(0, 0.62, k), a = f.da.a + giroA(f.da.a, a1) * w, e = lerp(f.da.e, e1, w) + 0.10 * Math.sin(Math.PI * Math.min(1, k * 1.15)) * (1 - k), d = f.da.d * (d1 / f.da.d) ** (k * k * 0.55 + k * 0.45 * k); R.set(Math.sin(a) * Math.cos(e), Math.sin(e), Math.cos(a) * Math.cos(e)).multiplyScalar(d); P.copy(cam).add(R); yaw = a; pi = e + 0.16 + 0.42 * sstep(0, 0.25, k) * (1 - sstep(0.45, 0.9, k)); lontano = k; if (k >= 1) dico(4); }
  const m = 1 - Math.exp(-dt * 7), dy = giroA(f.yaw, yaw); f.yaw += dy * m; f.pi += (pi - f.pi) * m; f.ro += ((t < FEN.via ? -clamp((f.vl || 0) * 0.036, -0.9, 0.9) * sstep(0.7, 1.1, t) : clamp(-dy * 2.2, -0.6, 0.6)) - f.ro) * (1 - Math.exp(-dt * 4.5)); o.visible = t < fine; o.position.copy(P); o.rotation.set(-f.pi, f.yaw, f.ro); const b = Math.sin((t - 0.75) * 5.6) * apre * (1 - 0.45 * sstep(1.9, 2.6, t) * (1 - sstep(0, 0.1, lontano)));
  for (const p of o.userData.wings) { p.piv.rotation.z = p.sx * (0.16 + 0.55 * b + 0.25 * (1 - apre)); p.piv.rotation.y = p.sx * (1.2 * (1 - apre) + 0.10 * b); } fiammeM.uniforms.uF.value = 0.35 + 0.65 * apre + 0.5 * sstep(0, 0.5, lontano);
  const di = R.length(); al.position.copy(P); al.scale.setScalar(Math.max(46 * apre + 12, di * 0.045)); al.material.opacity = o.visible ? 0.34 + 0.5 * sstep(0.2, 0.9, lontano) : 0; // from far away it is a star of fire
  const su = t - fine; botto.value = su < 0 ? 0 : clamp(su * 4, 0, 1) * Math.exp(-Math.max(0, su - 0.4) * 0.85); la.visible = su > 0; if (su > 0) { la.position.set(peakAt.x, 420, peakAt.z); la.scale.setScalar(420 + 420 * clamp(su * 2, 0, 1)); la.material.opacity = 0.85 * Math.exp(-su * 1.5); } fenice.x = P.x; fenice.y = P.y; fenice.z = P.z; }

// ---------- the island: a fig tree as old as the road, that has taken root on both its sides (art/blender/giro_albero.py): one drives between its roots as in a cathedral ----------
// The wood: every stem is a fold of its own; aQ: across it / 4, along it / 12 (metres), from 7 on a hanging root and how much the wind moves it; aC: colour with its shade (square roots), how much sun reaches it. The bark is drawn here.
// The sun that comes through the leaves (macchie) is the same everywhere: on the wood, on the leaves and, as holes in the shade of the crown, on the road and on whoever passes
export { OMBRA_VIVA };
const uSu = { value: new THREE.Vector2(0.087, 1.043) }, MACCHIE = 'uniform vec2 uSu; float macchie(vec3 p){ vec2 q=p.xz-p.y*uSu+vec2(.45*sin(uT*.50),.40*sin(uT*.37+1.)); return vn(q*.42+3.)*.66+vn(q*1.15+9.)*.34; }\n', OMBRA_VIVA = (k, gr, t) => `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.30,.55,.15)); a=mix(vec3(g),a,${gr})*vec3(${t}); reflectedLight.indirectDiffuse=diffuseColor.rgb*a*(${k}+.35*max(normal.z,0.)); reflectedLight.indirectSpecular*=.35; }`;
const legnoM = new THREE.MeshStandardMaterial({ roughness: 0.9 }); legnoM.shadowSide = THREE.DoubleSide; legnoM.customProgramCacheKey = () => 'giro legno'; legnoM.onBeforeCompile = sh => { sh.uniforms.uSu = uSu; sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU;
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; uniform float uT; varying vec2 vQ; varying vec4 vC; varying vec3 vOb;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=aQ; vC=aC; { float w=max(aQ.x-7.,0.)/.85; transformed.xz+=w*vec2(.42*sin(uT*1.05+position.x*.5+position.z*.3)+.14*sin(uT*2.3+position.x*1.7),.30*sin(uT*.9+position.x*.4+1.)); } vOb=transformed;`);
  sh.fragmentShader = 'uniform float uT; varying vec2 vQ; varying vec4 vC; varying vec3 vOb; float liA;\n' + NOISE + MACCHIE + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec2 q=vec2(vQ.x*4.,vQ.y*12.); float px=max(fwidth(q.x),.22*fwidth(q.y)), v1=smoothstep(.55,.12,px), v2=smoothstep(.20,.05,px), v3=smoothstep(.07,.02,px), f1=vn(vec2(q.x*2.3,q.y*.27)), f2=vn(vec2(q.x*6.5+f1*1.6,q.y*.75+11.)), f3=vn(vec2(q.x*19.+f2*2.,q.y*2.3+5.)), cr=smoothstep(.44,.22,f2)*v2;
   liA=((f1-.5)*.24*v1+(f2-.5)*.085*v2+(f3-.5)*.022*v3); vec3 c=vC.rgb*vC.rgb; c*=mix(1.,.72+.56*f1,v1); c*=1.-.46*cr; c=mix(c,c*vec3(.96,1.02,.90),.7*f3); c*=1.+.20*(f3-.5)*v3+.14*smoothstep(.70,.86,f2)*v2; diffuseColor.rgb=c; }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 { vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition),a=cross(Y,normal),b=cross(normal,X); float e=dot(X,a); if(abs(e)>1e-8) normal=normalize(abs(e)*normal-sign(e)*(dFdx(liA)*a+dFdy(liA)*b)); }`)
    .replace('#include <aomap_fragment>', `{ float so=vC.a; so=max(so,.85*smoothstep(.56,.66,macchie(vOb))*smoothstep(.02,.07,so)); reflectedLight.directDiffuse*=so; reflectedLight.directSpecular*=so*.5; }
` + OMBRA_VIVA('1.16', '.24', '1.12,1.,.86')); };
// the crown: a dark heart (aQ.x below 0) and the cards with the photographed leaves; aC: how each one is tinted, how much sun it takes. The leaves are thin: the light comes through them
const fogliaM = new THREE.MeshStandardMaterial({ roughness: 0.72, side: THREE.DoubleSide }); fogliaM.customProgramCacheKey = () => 'giro foglie'; const uFo = { value: new THREE.Vector4(0, 0, 1, 1) }; fogliaM.onBeforeCompile = sh => { Object.assign(sh.uniforms, uCa); sh.uniforms.uSu = uSu; sh.uniforms.uFo = uFo; sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU;
  sh.vertexShader = 'attribute vec2 aQ; attribute vec4 aC; uniform float uT; varying vec2 vQ; varying vec4 vC; varying vec3 vOb;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=aQ; vC=aC; vOb=position; transformed+=vec3(sin(uT*.70+position.x*.06+position.z*.04),.5*sin(uT*.90+position.x*.09),.6*sin(uT*.60+position.z*.05))*.30; if(aQ.x>0.) transformed+=normal*.13*sin(uT*3.1+position.x*2.1+position.y*1.7+position.z*1.3);`);
  sh.fragmentShader = 'uniform sampler2D tCa, tDa; uniform vec4 uFo; uniform float uT; varying vec2 vQ; varying vec4 vC; varying vec3 vOb; vec3 daC; vec2 qQ; float nuC, maC;\n' + NOISE + MACCHIE + `vec3 pende(vec3 n,vec3 vP,vec2 uv,vec2 sl,float k){ vec3 q0=dFdx(vP),q1=dFdy(vP); vec2 a=dFdx(uv),b=dFdy(uv); vec3 r1=cross(q1,n),r2=cross(n,q0),T=r1*a.x+r2*b.x,B=r1*a.y+r2*b.y; float de=max(dot(T,T),dot(B,B)),q=de>0.?inversesqrt(de):0.; return normalize(n+(T*sl.x+B*sl.y)*q*k); }
` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 nuC=step(vQ.x,0.); { vec2 h=vec2(vOb.x,vOb.y*.80-vOb.z*.60)/3.3+.22*sin(vOb.zx*.33); qQ=mix(vQ,uFo.xy+(1.-abs(fract(h*.5)*2.-1.))*(uFo.zw-uFo.xy),nuC); } // the heart of the crown is clothed with the same leaves, laid one beside the other and turned over like tiles
 vec4 qC=texture2D(tCa,qQ); if(nuC<.5&&qC.a<.40) discard; daC=texture2D(tDa,qQ).rgb; maC=smoothstep(.56,.66,macchie(vOb));
 { vec3 c=vC.rgb*vC.rgb; diffuseColor.rgb=mix(qC.rgb*c,mix(c*.26,qC.rgb*min(c.g*4.2,.85),smoothstep(.25,.55,qC.a)),nuC); }`)
    .replace('#include <normal_fragment_maps>', 'normal=pende(normalize(vNormal),-vViewPosition,qQ,(daC.rg-.5)*2.,.75);')
    .replace('#include <aomap_fragment>', `{ float so=vC.a; so=max(so,.85*maC*smoothstep(.02,.07,so)); reflectedLight.directDiffuse*=so; reflectedLight.directSpecular*=so*.45;
 #if NUM_DIR_LIGHTS > 0
  reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(1.35,1.25,.40)*directionalLights[0].color*.318*(.10+.34*max(dot(-normal,directionalLights[0].direction),0.))*(.35+.90*maC);
 #endif
 }
` + OMBRA_VIVA('1.18', '.34', '1.14,1.05,.70')); };
// the shade on the road: the sheet of leaves with its holes
const gobboM = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); gobboM.customProgramCacheKey = () => 'giro gobbo'; gobboM.onBeforeCompile = sh => { sh.uniforms.uSu = uSu; sh.uniforms.uT = timeU; sh.uniforms.tNz = rumoreU; sh.vertexShader = 'varying vec3 vOb;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vOb=position;'); sh.fragmentShader = 'uniform float uT; varying vec3 vOb;\n' + NOISE + MACCHIE + sh.fragmentShader.replace('#include <map_fragment>', '#include <map_fragment>\n if(macchie(vOb)>.60) discard;'); };
// the cards: where each one is, how it looks, how the crown bends there, its turn, its size, how much sky and sun it has, how fresh its green is, which of the two sprays
function chiomaG(cuore, D, retti, quante, k0) { const g = new THREE.BufferGeometry(), n0 = cuore.attributes.position.count, n = Math.min(quante, D.n), T = n0 + n * 5, P = new Float32Array(T * 3), N = new Float32Array(T * 3), Q = new Float32Array(T * 2), C = new Uint8Array(T * 4), I = new Uint16Array(cuore.index.count + n * 12), p = colonne(D.p, D.n, 3, Uint16Array), a = colonne(D.a, D.n, 12, Int8Array), X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3(), M = new THREE.Vector3(), V = new THREE.Vector3();
  P.set(cuore.attributes.position.array); C.set(cuore.attributes.aC.array); I.set(cuore.index.array); { const q = cuore.attributes.normal.array; for (let i = 0; i < n0 * 3; i++) N[i] = q[i] / 127; for (let i = 0; i < n0; i++) { Q[i * 2] = -1; Q[i * 2 + 1] = 0.5; } } let v = n0, w = cuore.index.count;
  for (let i = 0; i < n; i++) { const A = j => a[i * 12 + j], f = j => (A(j) + 128) / 255; Z.set(A(0), A(1), A(2)).normalize(); M.set(A(3), A(4), A(5)).normalize(); X.set(0, 1, 0).cross(Z); if (X.lengthSq() < 1e-4) X.set(1, 0, 0); X.normalize(); Y.crossVectors(Z, X); const gi = f(6) * 2 * PI, co = Math.cos(gi), si = Math.sin(gi), s = k0 * (1.55 + 0.75 * f(7)), R = retti[f(11) > 0.5 ? 'fronda_b' : 'fronda_a'], cie = 0.30 + 0.70 * f(8), ver = f(10), t = [lerp(0.62, 1.22, ver) * cie, lerp(0.84, 1.16, ver) * cie, lerp(0.86, 0.66, ver) * cie];
    for (let j = 0; j < 5; j++) { const x = j < 4 ? (j & 1 ? 1 : -1) * s : 0, y = j < 4 ? (j & 2 ? 1 : -1) * s : 0, u = x * co - y * si, r = x * si + y * co, giu = j < 4 ? -0.34 * s : 0.12 * s; for (let c = 0; c < 3; c++) P[v * 3 + c] = D.lo[c] + p[i * 3 + c] * D.s + X.getComponent(c) * u + Y.getComponent(c) * r + M.getComponent(c) * (0.45 + giu); V.copy(M).addScaledVector(X, 0.34 * u / s).addScaledVector(Y, 0.34 * r / s).normalize().toArray(N, v * 3);
      Q[v * 2] = j < 4 ? R[j & 1 ? 2 : 0] : (R[0] + R[2]) / 2; Q[v * 2 + 1] = j < 4 ? R[j & 2 ? 3 : 1] : (R[1] + R[3]) / 2; for (let c = 0; c < 3; c++) C[v * 4 + c] = Math.round(255 * Math.sqrt(clamp(t[c] * 0.82, 0, 1))); C[v * 4 + 3] = a[i * 12 + 9] + 128; v++; }
    const b = v - 5; for (const [e, h] of [[0, 1], [1, 3], [3, 2], [2, 0]]) { I[w++] = b + e; I[w++] = b + h; I[w++] = b + 4; } }
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('aQ', new THREE.BufferAttribute(Q, 2)); g.setAttribute('aC', new THREE.BufferAttribute(C, 4, true)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
function filiG(L) { const P = [], N = [], Q = [], C = [], I = [], m = 6; for (let k = 0; k < L.length; k += 10) { const [x, y0, z, y1, r, fa, te, a, b, c] = L.slice(k, k + 10), b0 = P.length / 3; // the roots that hang from the branches
  for (let j = 0; j < m; j++) { const v = j / (m - 1), w = te ? v * (1 - v) * 1.6 : v * v, so = v < 0.5 ? lerp(a, b, v * 2) : lerp(b, c, v * 2 - 1), rr = r * (1.5 - 0.9 * v) * (j === m - 1 && !te ? 0.25 : 1); for (let i = 0; i < 3; i++) { const t = 2 * PI / 3 * i + 0.5; P.push(x + 0.22 * Math.sin(v * 4 + fa) * v + rr * Math.cos(t), lerp(y0, y1, v), z + 0.22 * Math.cos(v * 3.3 + fa) * v + rr * Math.sin(t)); N.push(Math.cos(t), 0, Math.sin(t)); Q.push(7 + 0.85 * w, (y0 - y1) * v / 12); C.push(146 * (0.8 + 0.2 * so), 129 * (0.8 + 0.2 * so), 115 * (0.8 + 0.2 * so), 255 * so); } if (j) for (let i = 0; i < 3; i++) { const e = b0 + (j - 1) * 3 + i, f = b0 + (j - 1) * 3 + (i + 1) % 3; I.push(e, f, e + 3, f, f + 3, e + 3); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('aQ', new THREE.Float32BufferAttribute(Q, 2)); g.setAttribute('aC', new THREE.BufferAttribute(new Uint8Array(C), 4, true)); g.setIndex(I); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; }
// the shade of the crown on the road and on the grass: the kart carries the true shadows with it, for thirty metres round itself; farther away it is this sheet, woven like the ground it lies on, that darkens it, with the same spots of
// light. Everywhere it also keeps what the sky cannot reach, at the foot of the trunks (tTe: how much sky, how much sun)
const terraM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: true, blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.ZeroFactor, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, {}]), vertexShader: `uniform mat4 uSm; varying vec3 vOb, vSh;
#include <fog_pars_vertex>
void main(){ vOb=position; vec4 w=modelMatrix*vec4(position,1.); vSh=(uSm*w).xyz; vec4 mvPosition=viewMatrix*w; gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`, fragmentShader: `uniform float uT, uSo; uniform sampler2D tTe; uniform vec4 uTe; varying vec3 vOb, vSh;
#include <fog_pars_fragment>
` + NOISE + MACCHIE + `void main(){ vec2 t=texture2D(tTe,vec2((vOb.x-uTe.x)*uTe.z,(uTe.y-vOb.z)*uTe.w)).rg; float so=max(smoothstep(.12,.88,t.g),smoothstep(.57,.63,macchie(vOb))), q=step(0.,vSh.x)*step(vSh.x,1.)*step(0.,vSh.y)*step(vSh.y,1.)*uSo;
  vec3 m=mix(vec3(1.),vec3(.60,.65,.78),(1.-so)*(1.-q))*mix(vec3(.40,.38,.40),vec3(1.),smoothstep(.0,.72,t.r)); gl_FragColor=vec4(m,1.);
#ifdef USE_FOG
  #ifdef FOG_EXP2
  float fo=1.-exp(-fogDensity*fogDensity*vFogDepth*vFogDepth);
  #else
  float fo=smoothstep(fogNear,fogFar,vFogDepth);
  #endif
  gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(1.),fo);
#endif
}` }); Object.assign(terraM.uniforms, { uT: timeU, tNz: rumoreU, uSu, uSm: { value: sun.shadow.matrix }, uSo: { value: 1 }, tTe: { value: segnaposto }, uTe: { value: new THREE.Vector4() } });
let terraG_ = null; function terraG() { if (terraG_) return terraG_; const ry = pathAt(ALBERO - 4, q).h + PI, o = worldAt(ALBERO, 0), ox = o.x, oz = o.z, y0 = roadY(ALBERO), co = Math.cos(ry), si = Math.sin(ry), P = [], I = [], U = COLS.filter(u => Math.abs(u) < 72), n = U.length, v = (s, u, y) => { const p = worldAt(s, u), x = p.x - ox, z = p.z - oz; P.push(x * co - z * si, y - y0, x * si + z * co); };
  const tessi = (S, U, alto) => { const b = P.length / 3, n = U.length; for (const s of S) for (const u of U) v(s, u, alto(s, u)); for (let i = 0; i < S.length - 1; i++) for (let j = 0; j < n - 1; j++) { const a = b + i * n + j, c = a + n; I.push(a, a + 1, c, a + 1, c + 1, c); } }, S = Array.from({ length: 35 }, (_, i) => 1916 + i * 4); tessi(S, U, (s, u) => heightAt(s, u) + 0.05); tessi(S, [RWS, -RWS], s => roadY(s) + 0.06);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return terraG_ = g; }

// The cockatiels that live on it. From far away they are its white flowers; when somebody comes they let themselves fall, go under the arches before him and rise into the light on the other side. aP: where each one sits, which way
// it looks; aD: when it leaves, its own number, its size, its colour; aW: which wing, how far along it, whether its feathers take the colour
const VOLA = { da: 1866, via: 2076 }, uVo = { value: -1 };
const stormoM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide }); stormoM.customProgramCacheKey = () => 'giro stormo'; stormoM.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.uniforms.uVo = uVo; sh.vertexShader = `attribute vec4 aP, aD; attribute vec3 aW; uniform float uVo, uT;
vec3 her(vec3 a, vec3 va, vec3 b, vec3 vb, float T, float t){ float s=t/T, s2=s*s, s3=s2*s; return (2.*s3-3.*s2+1.)*a+(s3-2.*s2+s)*T*va+(3.*s2-2.*s3)*b+(s3-s2)*T*vb; }
vec3 rotta(float t){ float a=fract(aD.y*7.13), b=fract(aD.y*3.77), c=fract(aD.y*11.9); vec3 p0=aP.xyz, p1=vec3(clamp(aP.x*.36,-9.5,9.5)+(a-.5)*4.,7.4+3.6*b,11.), p2=vec3(p1.x*.7-1.5,9.8+3.4*b,-20.+(c-.5)*5.), p3=vec3(-5.-15.*a,25.+12.*b,-104.-20.*c), p4=vec3(-70.-60.*a,62.+20.*b,-300.), v1=(p2-p0)/1.62, v2=(p3-p1)/2.4, v3=(p4-p2)/6.4;
  return (t<1.?her(p0,vec3(0.,2.,9.),p1,v1,1.,t):t<1.62?her(p1,v1,p2,v2,.62,t-1.):t<3.4?her(p2,v2,p3,v3,1.78,t-1.62):p3+v3*(t-3.4))+vec3(sin(t*2.3+a*6.),.7*sin(t*3.1+b*6.),0.)*.6*smoothstep(0.,.7,t); }
` + sh.vertexShader.replace('#include <color_vertex>', `#include <color_vertex>
 vColor.rgb*=mix(vec3(1.),aD.w<.5?vec3(1.):aD.w<1.5?vec3(1.06,.98,.66):vec3(.56,.57,.60),aW.z);`).replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
 float t_=uVo<0.?0.:max(uVo-aD.x,0.), fo=1.-smoothstep(.0,.16,t_); vec3 o_=aP.xyz, f_=vec3(sin(aP.w)*.62,.78,cos(aP.w)*.62), p_=position, n_=normal; o_.y+=.24*aD.z*(1.-smoothstep(0.,.3,t_))+.05*sin(uT*1.4+aD.y*40.);
 if(t_>0.){ vec3 a_=rotta(t_); o_+=a_-aP.xyz; f_=normalize(mix(f_,normalize(rotta(t_+.05)-a_),smoothstep(0.,.22,t_))); }
 vec3 r_=normalize(cross(vec3(0.,1.,0.),f_)); mat3 M_=mat3(r_,cross(f_,r_),f_);
 if(abs(aW.x)>.5){ float fi=t_*22.+aD.y*6.28, A=.66*(1.-.75*smoothstep(.80,1.05,t_)*smoothstep(1.75,1.5,t_)), a1=A*sin(fi)+.14, a2=a1+.55*A*sin(fi-1.1)-.12, x1=min(p_.x-.07,.33), x2=max(p_.x-.40,0.);
  p_=mix(vec3(aW.x*(.07+cos(a1)*x1+cos(a2)*x2),.03+sin(a1)*x1+sin(a2)*x2,p_.z),vec3(aW.x*(.128-.075*aW.y),.05-.06*aW.y,.13-.60*aW.y+p_.z*.30),fo); n_=normalize(vec3(aW.x*(fo-sin(a1)*(1.-fo)),cos(a1),0.)); } else p_.xy*=1.+.30*fo;
 objectNormal=M_*n_;`).replace('#include <begin_vertex>', 'vec3 transformed=o_+M_*(p_*aD.z);');
  sh.fragmentShader = sh.fragmentShader.replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.30,.55,.15)); reflectedLight.indirectDiffuse=diffuseColor.rgb*mix(vec3(g),a,.22)*vec3(1.10,1.02,.92)*1.55;
 #if NUM_DIR_LIGHTS > 0
  reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*.318*max(dot(-normal,directionalLights[0].direction),0.)*.80; // the sun through the feathers of the wings
 #endif
 }`); };
function stormoG(L) { const P = [], N = [], C = [], W = [], I = [], bi = [0.80, 0.79, 0.74], cr = [0.86, 0.77, 0.38], gi = [0.90, 0.66, 0.08], be = [0.50, 0.45, 0.40], ar = [0.88, 0.27, 0.05], v = (x, y, z, n, c, w) => { P.push(x, y, z); N.push(...n); C.push(...c); W.push(...w); return P.length / 3 - 1; };
  [[-0.30, -0.02, 0.035, bi], [-0.17, -0.02, 0.095, bi], [0, -0.02, 0.135, bi], [0.15, 0, 0.125, bi], [0.255, 0.035, 0.088, cr], [0.33, 0.065, 0.093, gi], [0.40, 0.06, 0.062, gi], [0.465, 0.04, 0.010, be]].forEach(([z, y, r, c], k) => { for (let i = 0; i < 6; i++) { const a = i * PI / 3, b = (k - 1) * 6, j = (i + 1) % 6; v(Math.cos(a) * r, y + Math.sin(a) * r, z, [Math.cos(a), Math.sin(a), k < 2 ? -0.4 : k > 5 ? 0.6 : 0], k === 5 && i % 3 === 0 ? ar : c, [0, 0, k < 5 ? 1 : 0]); if (k) I.push(b + i, b + j, b + 6 + i, b + j, b + 6 + j, b + 6 + i); } });
  { const t = [[-0.07, -0.02, -0.22], [0.07, -0.02, -0.22], [-0.11, -0.03, -0.62], [0.11, -0.03, -0.62]].map(p => v(...p, [0, 1, 0], p[2] < -0.5 ? [0.46, 0.47, 0.50] : bi, [0, 0, 1])); I.push(t[0], t[1], t[2], t[1], t[3], t[2]); } // the long tail, the crest, the wings
  { const t = [[0, 0.150, 0.35], [0, 0.135, 0.26], [0, 0.31, 0.19], [-0.028, 0.14, 0.30], [0.028, 0.14, 0.30]].map(p => v(...p, [0, 0.7, 0.5], gi, [0, 0, 0])); I.push(t[0], t[1], t[2], t[3], t[4], t[2]); }
  for (const e of [1, -1]) { const t = [[0.07, 0.17, 0], [0.07, -0.10, 0], [0.40, 0.20, 0.45], [0.40, -0.13, 0.45], [0.78, 0.05, 1], [0.70, -0.14, 1]].map(([x, z, k]) => v(x, 0.03, z, [0, 1, 0], z < 0 || k > 0.9 ? [0.44, 0.46, 0.50] : bi, [e, k, 1])); I.push(t[0], t[1], t[2], t[1], t[3], t[2], t[2], t[3], t[4], t[3], t[5], t[4]); }
  const g = new THREE.BufferGeometry(), n = L.length / 5, A = [], D = []; for (const [k, a, c] of [['position', P, 3], ['normal', N, 3], ['color', C, 3], ['aW', W, 3]]) g.setAttribute(k, new THREE.Float32BufferAttribute(a, c)); g.setIndex(I);
  for (let i = 0; i < n; i++) { const [x, y, z, r] = L.slice(i * 5, i * 5 + 4), a = (i * 0.618034) % 1, b = (i * 0.754878 + 0.3) % 1; A.push(x, y, z, r); D.push(0.02 + Math.abs(x) * 0.011 + 0.34 * b, a, 1.85 + 0.4 * b, i % 7 === 3 ? 2 : i % 5 === 1 ? 1 : 0); } g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(A), 4)); g.setAttribute('aD', new THREE.InstancedBufferAttribute(new Float32Array(D), 4)); g.attributes.position.version ||= 1; return g; }

let FR = null, AL = null;
function alberoPosa() { const g = new THREE.Group(), h = new THREE.Group(), p = worldAt(ALBERO, 0), fa = (geo, mat, om = false, m = new THREE.Mesh(geo, mat)) => { m.userData.keep = m.userData.vivo = true; m.castShadow = om; m.receiveShadow = false; h.add(m); return m; }; g.name = 'albero'; g.add(h); h.position.set(p.x, roadY(ALBERO), p.z); h.rotation.y = pathAt(ALBERO - 4, q).h + PI;
  const o = fa(CASE.cupola_l, legnoM, true), T = fa(terraG(), terraM), n = FR.stormo.attributes.aP.count, U = fa(FR.stormo, stormoM, false, new THREE.InstancedMesh(FR.stormo, stormoM, n)); o.customDepthMaterial = gobboM; o.layers.set(SOLO_OMBRA); T.renderOrder = 1; U.frustumCulled = false; for (let i = 0; i < n; i++) U.setMatrixAt(i, h.matrix); terraM.uniforms.tTe.value = FR.terra; terraM.uniforms.uTe.value.copy(FR.dove); terraM.uniforms.uSo.value = renderer.shadowMap.enabled ? 1 : 0;
  AL = { g, h, L: fa(CASE.legno, legnoM, true), V: fa(FR.chioma, fogliaM), H: fa(FR.fili, legnoM, true), o, T, U, detto: 0 }; uVo.value = -1; scene.add(g); }
function alberoVia() { if (!AL) return; scene.remove(AL.g); AL = null; }
const _su = new THREE.Vector3(); // F.albero?.(1): the cockatiels leave; (2): they are going under the arches
function alberoTick(dt, st, corre, F) { const s = st.s, d = ALBERO - s, qui = d < 760 && d > -70, om = qui && d < 86; AL.h.visible = qui; if (!qui) return; AL.H.visible = d < 220; AL.T.visible = d < 480; AL.o.visible = AL.L.castShadow = om; AL.H.castShadow = d < 50;
  _su.subVectors(sun.position, sun.target.position).applyAxisAngle(THREE.Object3D.DEFAULT_UP, -AL.h.rotation.y); if (_su.y > 1) uSu.value.set(_su.x / _su.y, _su.z / _su.y);
  if (s < VOLA.da - 40) { uVo.value = -1; AL.detto = 0; } else if (uVo.value < 0 && corre && s > VOLA.da) { uVo.value = s < VOLA.da + 60 ? 0 : 99; if (!uVo.value) F.albero?.(1); AL.detto = 1; } else if (uVo.value >= 0) { uVo.value += dt; if (AL.detto < 2 && uVo.value > 1.15) { AL.detto = 2; if (uVo.value < 3) F.albero?.(2); } } AL.U.visible = d < 420 && s < VOLA.via && uVo.value < 7; }

// ---------- the coast: the lighthouse on the brow of the cliff (art/blender/giro_faro.py, its rock in giro_rocce.py) ----------
// The climb points straight at it: one sees it grow in front of the kart for two hundred metres. Its lamp turns; when somebody takes off from the ramp the light stops and opens on the road where he is going to land.
const uFa = { tCa: { value: segnaposto }, tDa: { value: segnaposto } }, faroM = new THREE.MeshStandardMaterial({ roughness: 0.94 }); faroM.customProgramCacheKey = () => 'giro faro'; faroM.onBeforeCompile = sh => vesteCasa(sh, uFa, OMBRA_VIVA('1.30', '.30', '1.07,1.01,.93'));
// its granite: the colours are in the shape; here only the grain of the stone, quieter than on the cliffs, and nothing of it where the grass grows
const granitoM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }); granitoM.customProgramCacheKey = () => 'giro granito'; granitoM.onBeforeCompile = sh => { sh.uniforms.tRo = pietraU;
  sh.vertexShader = 'varying vec3 vO, vNo, vAx;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vO=position; vNo=normal; { vec4 a_=vec4(1.,0.,0.,0.);
#ifdef USE_INSTANCING
 a_=instanceMatrix*a_;
#endif
 vAx=(modelViewMatrix*a_).xyz; }`);
  sh.fragmentShader = 'varying vec3 vO, vNo, vAx; uniform sampler2D tRo; vec3 pS;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
 { vec3 w=abs(normalize(vNo)); w*=w; w*=w; w/=w.x+w.y+w.z; vec3 q=vO*.11; vec3 a=texture2D(tRo,q.zy).rgb, b=texture2D(tRo,q.xy+vec2(.37,.0)).rgb, c=texture2D(tRo,q.xz+.71).rgb; float gr=a.b*w.x+b.b*w.z+c.b*w.y, er=smoothstep(.0,.05,diffuseColor.g-diffuseColor.r);
   diffuseColor.rgb*=mix(.66+.60*gr,.80+.34*gr,er); vec3 ay=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz), ax=normalize(vAx), az=cross(ax,ay); a.xy=(a.xy-.5)*1.9; b.xy=(b.xy-.5)*1.9; c.xy=(c.xy-.5)*1.9; pS=(w.x*(az*a.x+ay*a.y)+w.z*(ax*b.x+ay*b.y)+w.y*(ax*c.x+az*c.y))*(1.-.7*er); }`)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 normal=normalize(normal+pS);`).replace('#include <aomap_fragment>', OMBRA_VIVA('1.15', '.26', '1.12,1.02,.91')); };
// heather and gorse: cards that look at who arrives, lit as if they were the ground itself, moved by the wind from the sea. aR: which picture
const ericaM = new THREE.MeshStandardMaterial({ roughness: 1, side: THREE.DoubleSide }); ericaM.customProgramCacheKey = () => 'giro erica'; ericaM.onBeforeCompile = sh => { sh.uniforms.tCa = uFa.tCa; sh.uniforms.uT = timeU;
  sh.vertexShader = 'attribute vec4 aR; uniform float uT; varying vec2 vQ; varying float vA;\n' + sh.vertexShader.replace('#include <beginnormal_vertex>', 'vec3 objectNormal=vec3(0.,.86,.50);').replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=mix(aR.xy,aR.zw,vec2(position.x+.5,position.y)); vA=position.y; { float f=instanceMatrix[3].x*.21+instanceMatrix[3].z*.17; transformed.x+=position.y*position.y*(.030*sin(uT*1.9+f)+.018*sin(uT*3.7+f*2.3)); }`);
  sh.fragmentShader = 'uniform sampler2D tCa; varying vec2 vQ; varying float vA;\n' + sh.fragmentShader.replace('#include <map_fragment>', ' vec4 qC=texture2D(tCa,vQ); if(qC.a<.42) discard; diffuseColor.rgb*=qC.rgb*(.42+.66*smoothstep(0.,.75,vA));').replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal), nonPerturbedNormal=normal;')
    .replace('#include <aomap_fragment>', `{ vec3 a=reflectedLight.indirectDiffuse/max(diffuseColor.rgb,vec3(.004)); float g=dot(a,vec3(.30,.55,.15)); reflectedLight.indirectDiffuse=diffuseColor.rgb*mix(vec3(g),a,.4)*vec3(1.08,1.,.94)*1.25; reflectedLight.indirectSpecular*=.2;
 #if NUM_DIR_LIGHTS > 0
  reflectedLight.directDiffuse+=diffuseColor.rgb*directionalLights[0].color*.318*.22; // the sun through the small bells
 #endif
 }`); };
const ericaG = (D, L) => { const g = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0), A = new Float32Array(L.length * 4); L.forEach((o, i) => { const r = D[o.q]; A.set(o.g ? [r[2], r[1], r[0], r[3]] : r, i * 4); }); g.setAttribute('aR', new THREE.InstancedBufferAttribute(A, 4)); g.attributes.position.version ||= 1; return g; };
// the light of the lamp: two soft blades that always show their side to who looks, and the flash when one of them passes over him. uD: where they point, uK: how strong, how long; uF: how much the first has become a light that shines on the road; uB: the flash
const raggioM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, side: THREE.DoubleSide, uniforms: { uD: { value: [new THREE.Vector3(0, 0, 1), new THREE.Vector3(0, 0, -1)] }, uK: { value: new THREE.Vector4(0, 0, 230, 230) }, uF: { value: 0 }, uB: { value: new THREE.Vector2(0, 1) } }, vertexShader: `attribute vec3 aR; uniform vec3 uD[2]; uniform vec4 uK; uniform float uF; uniform vec2 uB; varying vec3 vR; varying float vI, vF;
void main(){ vec3 c=(modelMatrix*vec4(0.,0.,0.,1.)).xyz; vR=aR; vF=0.;
  if(aR.x>1.5){ vec4 p=viewMatrix*vec4(c,1.); p.xy+=aR.yz*uB.y; p.z+=3.; vI=uB.x; vF=2.; gl_Position=projectionMatrix*p; }
  else { bool a=aR.x<.5; vec3 d=a?uD[0]:uD[1]; float L=a?uK.z:uK.w, l=aR.y*L; vec3 p=c+d*l, v=cameraPosition-p, x=cross(d,v); float q=length(x), k=q/max(length(v),.01); x/=max(q,.001); if(a) vF=uF; p+=x*aR.z*(1.15+(a?mix(.085,.105,uF):.085)*l); vI=(a?uK.x:uK.y)*smoothstep(.02,.30,k); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); } }`, fragmentShader: `varying vec3 vR; varying float vI, vF; void main(){ float a; vec3 c=vec3(1.,.84,.50);
  if(vF>1.5){ float r=length(vR.yz), s=pow(abs(vR.y*vR.z)*4.,.5); a=exp(-r*r*9.)*.60+exp(-r*r*90.)*.9+max(0.,1.-s*5.-r)*.20; a*=smoothstep(1.,.7,r); c=mix(c,vec3(1.,.95,.80),smoothstep(.4,1.2,a)); }
  else { float y=vR.y, z=vR.z*vR.z; a=(exp(-z*3.4)-.0334)*mix(pow(1.-y,1.5),(.36+.50*(1.-y))*smoothstep(1.,.86,y),vF); a*=smoothstep(0.,.03,y); } // soft as the light in a dusty room: no hard edge, no white heart
  a=clamp(a*vI,0.,1.); gl_FragColor=vec4(c*a,a*.62); }` });
const raggiG = (() => { const A = [], I = [], m = 10; for (const b of [0, 1]) { const o = A.length / 3; for (let i = 0; i <= m; i++) for (const z of [-1, 1]) A.push(b, (i / m) ** 1.5, z); for (let i = 0; i < m; i++) { const a = o + i * 2; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } } { const o = A.length / 3; for (const [x, y] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) A.push(2, x, y); I.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(A.length), 3)); g.setAttribute('aR', new THREE.Float32BufferAttribute(A, 3)); g.setIndex(I); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 250); return g; })();
// where it lies on the road it is a round of gold, with the faint rings of the lens in it
const tondoM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, uniforms: { uF: { value: 0 } }, vertexShader: `varying vec2 vU;
void main(){ vU=position.xz*2.; vec4 p=vec4(position,1.);
#ifdef USE_INSTANCING
  p=instanceMatrix*p;
#endif
  gl_Position=projectionMatrix*modelViewMatrix*p; }`, fragmentShader: `uniform float uF; varying vec2 vU; void main(){ float r=length(vU), px=fwidth(r), a=smoothstep(1.,.66,r)*(.62+.38*exp(-r*r*3.))*(1.+.10*sin(r*34.)*smoothstep(.12,.03,px)); gl_FragColor=vec4(vec3(.50,.355,.13),.22)*(a*uF); }` });
// where the light lies on the road: k how much it has opened (0..1), s and u its middle, ls and lu half its length and half its width
export const luceFaro = { k: 0, s: 1246, u: 0, ls: 17, lu: 11 };
let RETTI_ = null, FA = null; const LAMPADA = 46.9, CIMA_F = 57.3, _m = new THREE.Matrix4(), _n = new THREE.Matrix4();
function faroPosa() { const g = new THREE.Group(), F = {}, p = worldAt(FARO.s, FARO.u), y = roadY(FARO.s) + FARO.su; g.name = 'faro'; const in_ = (n, s, u, ry, y, k = 1, r = 40) => { const p = worldAt(s, u); _o.position.set(p.x, y, p.z); _o.rotation.set(0, ry, 0); _o.scale.setScalar(k); _o.updateMatrix(); (F[n] ||= []).push({ s, u, r, m: _o.matrix.clone() }); };
  in_('faro', FARO.s, FARO.u, FARO.ry, y, 1, 60); in_('rupe', FARO.s, FARO.u, FARO.ry, y, 1, 60); for (const [s, u, gira, k, n] of FARO.barche) in_(n, s, u, pathAt(s, q).h - Math.sign(u) * (PI / 2 + gira), Math.min(heightAt(s - 3, u - 1), heightAt(s + 3, u + 1), heightAt(s - 2, u + 2)) + 0.04, k, 20);
  for (const [n, u] of [['fanale_r', 17], ['fanale_v', -17]]) in_(n, 1084, u, pathAt(1084, q).h + PI, roadY(1084) + 0.1, 1, 20);
  const uno = (nome, mat) => { const m = new THREE.InstancedMesh(CASE[nome], mat, 1); m.userData.keep = m.userData.vivo = true; m.frustumCulled = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); g.add(m); return m; }, L = uno('lampada', faroM), B = uno('banderuola', faroM); B.castShadow = true;
  const E = []; for (let s = 890; s < 1080; s += 2.1) for (const l of [-1, 1]) for (let a = 17.2; a < (l < 0 ? 47 : 30); a += 2.8) { const i = E.length, r = k => { const x = Math.sin((s * 12.9898 + a * l * 78.233 + k * 37.719)) * 43758.5453; return x - Math.floor(x); }, ss = s + (r(1) - 0.5) * 2.4, u = l * (a + (r(2) - 0.5) * 2.6), e = ericaK(ss, u); if (e < 0.14 + 0.34 * r(3)) continue; const gi = Math.sin(ss * 0.085 + 1.3) * Math.sin(u * 0.19 + ss * 0.021) > 0.30 && r(4) < 0.75, p = worldAt(ss, u), k = (0.72 + 0.62 * r(5)) * (0.72 + 0.4 * e); _o.position.set(p.x, heightAt(ss, u) - 0.16, p.z); _o.rotation.set(0, pathAt(ss, q).h + PI - l * (0.10 + 0.55 * r(6)), 0); _o.scale.set((gi ? 2.8 : 4.1) * (0.85 + 0.4 * r(7)) * (gi ? k : 1), (gi ? 1.8 : 1.25) * k, 1); _o.updateMatrix(); E.push({ s: ss, q: gi ? 'ginestra' : r(8) < 0.5 ? 'erica_a' : 'erica_b', g: r(9) < 0.5, m: _o.matrix.clone(), c: gi ? [1, 0.98, 0.9] : [[1, 1, 1], [1.12, 0.92, 1], [0.86, 0.84, 1.02], [1.05, 0.80, 0.84], [0.92, 0.98, 1]][r(10) * 5 | 0] }); }
  const H = new THREE.InstancedMesh(ericaG(RETTI_, E), ericaM, E.length); E.forEach((o, i) => { H.setMatrixAt(i, o.m); H.setColorAt(i, _c.setRGB(...o.c)); }); H.userData.keep = true; H.frustumCulled = false; H.receiveShadow = true; g.add(H);
  const R = new THREE.Mesh(raggiG, raggioM), P = new THREE.InstancedMesh(pozzaG, tondoM, 1); for (const m of [R, P]) { m.userData.keep = m.userData.vivo = true; m.frustumCulled = false; g.add(m); } R.renderOrder = 6; P.renderOrder = 2; R.position.set(p.x, y + LAMPADA, p.z); P.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
  const base = new THREE.Matrix4().makeRotationY(FARO.ry).setPosition(p.x, y, p.z), lu = luceFaro, a = worldAt(lu.s, lu.u), verso = new THREE.Vector3(a.x - p.x, roadY(lu.s) - y - LAMPADA, a.z - p.z), Z = new THREE.Vector3(), X = new THREE.Vector3(), c = worldAt(lu.s + 4, 0), d = worldAt(lu.s - 4, 0), t = pathAt(lu.s, q).h; Z.set(c.x - d.x, roadY(lu.s + 4) - roadY(lu.s - 4), c.z - d.z).normalize(); X.set(Math.cos(t), 0, -Math.sin(t)); const Y = new THREE.Vector3().crossVectors(Z, X).normalize();
  FA = { g, L, B, H, R, P, base, f: 0, f0: 0, su: 0, detto: 0, lungo: verso.length(), at: Math.atan2(verso.x, verso.z) - FARO.ry, verso: verso.clone().normalize(), Z, X, Y, centro: new THREE.Vector3(a.x, roadY(lu.s) + 0.14, a.z), file: Object.entries(F).map(([n, l]) => n === 'rupe' ? new Fila(n, l, 150, g, granitoM, FORME) : new Fila(n, l, n === 'faro' ? 175 : 70, g, faroM)) }; scene.add(g); }
function faroVia() { if (!FA) return; scene.remove(FA.g); for (const f of FA.file) f.via(); for (const m of [FA.L, FA.B, FA.H, FA.P]) m.dispose(); FA.H.geometry.dispose(); FA = null; luceFaro.k = 0; }
// F.faro?.(1): the lamp begins to be seen turning; (2): its light stops and opens on the road
function faroTick(dt, T, st, corre, F) { const s = st.s, qui = s > 690 && s < 1262, o = FA; for (const f of o.file) f.tick(s); o.g.visible = qui; if (!qui) { o.detto = 0; luceFaro.k = 0; return; } o.H.visible = s < 1092; const ferma = sstep(1016, 1090, s), k = ferma * ferma * (3 - 2 * ferma), su = sstep(820, 900, s);
  if (s < 1016) { o.f += dt * 0.78; o.f0 = o.f; } const n = Math.ceil((o.f0 + 0.35 - o.at) / PI), f = o.f = ferma > 0 ? lerp(o.f0, o.at + n * PI, k) : o.f, U = raggioM.uniforms, qual = n & 1 ? PI : 0; // (the blade that will reach the road first)
  const D = U.uD.value, a = f + qual + FARO.ry; D[0].set(Math.sin(a), 0, Math.cos(a)); D[1].copy(D[0]).negate(); D[0].lerp(o.verso, k).normalize(); U.uF.value = k; U.uK.value.set(su * lerp(0.55, 0.62, k), su * 0.55 * (1 - k), lerp(230, o.lungo, k), 230);
  _v.subVectors(camera.position, o.R.position).normalize(); const lampo = Math.max(D[0].dot(_v), D[1].dot(_v) * (1 - k), 0) ** 70; U.uB.value.set(su * (0.34 + 0.9 * lampo), 9 + 15 * lampo);
  _m.copy(o.base).multiply(_n.makeRotationY(f).setPosition(0, 44.7, 0)); o.L.setMatrixAt(0, _m); o.L.instanceMatrix.needsUpdate = true;
  _m.copy(o.base).multiply(_n.makeRotationY(PI / 2 - 0.12 + 0.20 * Math.sin(T * 0.7) + 0.07 * Math.sin(T * 2.3) + 4 * PI * sstep(1096, 1215, s)).setPosition(0, CIMA_F, 0)); o.B.setMatrixAt(0, _m); o.B.instanceMatrix.needsUpdate = true;
  const lu = luceFaro; lu.k = sstep(0.55, 1, k); o.P.visible = lu.k > 0.01; if (o.P.visible) { const e = 0.25 + 0.75 * lu.k; tondoM.uniforms.uF.value = lu.k; _m.makeBasis(_x.copy(o.X).multiplyScalar(lu.lu * 2.2 * e), _y.copy(o.Y), _z.copy(o.Z).multiplyScalar(lu.ls * 2.2 * e)).setPosition(o.centro); o.P.setMatrixAt(0, _m); o.P.instanceMatrix.needsUpdate = true; }
  if (corre) { if (o.detto < 1 && s > 905) { o.detto = 1; if (s < 960) F.faro?.(1); } if (o.detto < 2 && k > 0.6) { o.detto = 2; if (s < 1120) F.faro?.(2); } } }
const _v = new THREE.Vector3(), _x = new THREE.Vector3(), _y = new THREE.Vector3(), _z = new THREE.Vector3(), _c = new THREE.Color();

// ---------- the end of the snow: the avenue of the memories ----------
// six slabs of ice as tall as palaces, left and right, and inside each one a world of the journey as one saw it: they light up one after the other while one goes down towards the nest. F.ricordo?.(i): the slab i lights up
// lastra(i) -> { s, u, x, y, z, h, k, perno }: the middle of its picture, where the road points there, how much it is lit, an empty object in front of its lower corner near the road (turned as the ice is: +z towards who arrives)
const uRi = { value: segnaposto }, QUADRI = [[7.3, 10.9, 0.55, 0.45], [9.4, 14.1, 0.6, 0.6], [13, 19.5, 0.7, 0.9]], TINTE_R = [[1, 0.60, 0.34], [0.55, 0.78, 1], [0.46, 1, 0.55], [1, 0.40, 0.15], [1, 0.64, 0.28], [0.66, 0.66, 1]];
const scheggeM = ghiaccioLastra({ luce: 0.42, neve: 1, seme: 0.37 });
const chiaroM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -8, vertexShader: `attribute vec2 aQ2; attribute vec3 aK; varying vec2 vU; varying vec3 vC;
void main(){ vU=aQ2; vC=aK; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }`, fragmentShader: `varying vec2 vU; varying vec3 vC; void main(){ float a=max(0.,1.-dot(vU,vU)); a*=a; gl_FragColor=vec4(vC,max(vC.r,max(vC.g,vC.b))*.50)*a; }` });
const rA = new THREE.Vector3(), rB = new THREE.Vector3(), rD = new THREE.Vector3(), suolo = (s, u, v) => { const p = worldAt(s, u); return v.set(p.x, Math.abs(u) < 15 ? roadY(s) + 0.02 : heightAt(s, u), p.z); };
// the light of the pictures on the snow: one sheet that follows road and ground, a round patch for each [metre, sideways, half length, half width]
function chiariG(L) { const ns = 12, nu = 14, p = [], q = [], ix = []; for (const [s, u, ls, lu] of L) { const o = p.length / 3; for (let j = 0; j <= ns; j++) for (let i = 0; i <= nu; i++) { const a = 1 - 2 * i / nu, b = 2 * j / ns - 1; suolo(s + b * ls, u + a * lu, rA); p.push(rA.x, rA.y + 0.10, rA.z); q.push(a, b); if (i < nu && j < ns) { const k = o + j * (nu + 1) + i; ix.push(k, k + 1, k + nu + 1, k + 1, k + nu + 2, k + nu + 1); } } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('aQ2', new THREE.Float32BufferAttribute(q, 2)); g.setAttribute('aK', new THREE.Float32BufferAttribute(new Float32Array(p.length), 3).setUsage(THREE.DynamicDrawUsage)); g.setIndex(ix); g.userData.una = (ns + 1) * (nu + 1); g.computeBoundingSphere(); g.attributes.position.version ||= 1; return g; }
// a heap of snow, round and soft, 1 metre half wide and 1 high, in the same dress as the ice
const mucchioG = (() => { const na = 22, nr = 7, p = [], n = [], a = [], ix = []; const y = (x, z) => { const r2 = x * x + z * z, t = Math.atan2(z, x); return Math.max(0, 1 - r2) ** 1.6 * (1 + 0.16 * Math.sin(t * 3 + 1) + 0.10 * Math.sin(t * 5 + 4)); }; for (let j = 0; j <= nr; j++) for (let i = 0; i <= na; i++) { const t = i / na * PI * 2, r = j / nr, x = Math.cos(t) * r, z = Math.sin(t) * r, e = 0.02; p.push(x, y(x, z) - (j === nr ? 0.12 : 0), z); rA.set(-(y(x + e, z) - y(x - e, z)) / (2 * e), 1, -(y(x, z + e) - y(x, z - e)) / (2 * e)).normalize(); n.push(rA.x, rA.y, rA.z); a.push(0.1, 1, 0, 1); } for (let j = 0; j < nr; j++) for (let i = 0; i < na; i++) { const k = j * (na + 1) + i, l = k + na + 1; ix.push(k, k + 1, l, k + 1, l + 1, l); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('aG', new THREE.Float32BufferAttribute(a, 4)); g.setAttribute('aA', new THREE.Float32BufferAttribute(new Float32Array(p.length / 3), 1)); g.setIndex(ix); g.attributes.position.version ||= 1; g.computeBoundingSphere(); return g; })();
let RI = null;
function ricordiPosa() { const g = new THREE.Group(), L = [], mu = [], lu = [], sc = [[], [], []], r = n => { const x = Math.sin(n * 91.17) * 43758.5453; return x - Math.floor(x); }, e = new THREE.Euler(), m4 = new THREE.Matrix4(), v = new THREE.Vector3(); g.name = 'ricordi';
  RICORDI.forEach(([s, u, i, k, gira, piega, dietro, capo], n) => { const h = pathAt(s, q).h, l = Math.sign(u), c = Math.cos(h), d = Math.sin(h), cg = Math.cos(gira), sg = Math.sin(gira), N = new THREE.Vector3(-d * cg - l * c * sg, 0, -c * cg + l * d * sg), U = new THREE.Vector3(0, 1, 0), X = new THREE.Vector3().crossVectors(N, U), p = suolo(s, u, new THREE.Vector3()), mezza = MISURE[i] / 2 * k, verso = capo ? -1 : 1, Q = QUADRI[i];
    p.y += mezza * Math.cos(piega) - 2.6; const B = new THREE.Matrix4().makeBasis(X, N, U).setPosition(p).multiply(m4.makeRotationY(-l * piega)).multiply(_m.makeRotationX(-dietro)), mat = ghiaccioLastra({ luce: 0.42, neve: 1, seme: n * 0.171 + 0.05, quadro: { t: uRi, q: new THREE.Vector4((n % 3) / 3 + 0.002, n < 3 ? 0.502 : 0.002, 1 / 3 - 0.004, 0.496), m: new THREE.Vector4(Q[0] * verso, Q[1] * verso, Q[2], Q[3]) } }), o = faiLastra(i, mat);
    o.castShadow = false; /* ice lets the light through: what it throws on the snow is the colour of its picture */ o.matrixAutoUpdate = false; o.matrix.copy(B).multiply(_n.makeScale(k, k * (i ? 1.1 : 0.85), k)); if (capo) o.matrix.multiply(_n.makeRotationY(PI)); o.userData.vivo = 1; g.add(o);
    const perno = new THREE.Object3D(); perno.matrixAutoUpdate = false; perno.matrix.copy(B).multiply(_n.makeBasis(v.set(-1, 0, 0), rB.set(0, 0, 1), rD.set(0, 1, 0)).setPosition(-l * Q[0] * k * 0.5, 0.35, -Q[1] * k * 0.34)); g.add(perno); // x to the right of who looks, y up, z towards them
    v.set(0, 0, Q[3] * k).applyMatrix4(B); L.push({ s, u, k: 0, v: 0, lampo: 0, detto: false, m: mat.userData.u.uK, c: TINTE_R[n], perno, x: v.x, y: v.y, z: v.z, h });
    const ry = Math.atan2(X.x, X.z) - PI / 2, largo = [10.6, 13.8, 18][i] * k / 2; for (const [a, b, w, t] of [[0, 1.2, 1.25, 2.5], [-0.72, 0.9, 0.62, 3.1], [0.75, 0.6, 0.66, 2.7]]) { const x = p.x + X.x * a * largo + N.x * b, z = p.z + X.z * a * largo + N.z * b, j = project(x, z, s); mu.push(new THREE.Matrix4().compose(v.set(x, heightAt(j.s, j.u) - 0.25, z), new THREE.Quaternion().setFromEuler(e.set(0, ry, 0)), rB.set(largo * w, t, 4.6 + 1.4 * w))); }
    for (let j = 0; j < 4; j++) { const a = (r(n * 9 + j) - 0.5) * 2.3, b = 4.5 + 4.5 * r(n * 7 + j + 40), x = p.x + X.x * a * largo + N.x * b, z = p.z + X.z * a * largo + N.z * b, w = project(x, z, s), f = 0.26 + 0.30 * r(n * 5 + j + 80); if (Math.abs(w.u) < 17.2) continue; sc[(n + j) % 3].push(new THREE.Matrix4().compose(v.set(x, heightAt(w.s, w.u) + 0.35 * f, z), new THREE.Quaternion().setFromEuler(e.set((r(n + j * 3 + 11) - 0.5) * 1.1, r(n + j * 5 + 21) * 6.3, (r(n + j * 7 + 31) - 0.5) * 1.1)), rB.setScalar(f))); }
    lu.push([s - 15, l * 12.5, 20, 20]); });
  const folla = (geo, mat, M, om) => { const o = new THREE.InstancedMesh(geo, mat, M.length); M.forEach((x, i) => o.setMatrixAt(i, x)); o.userData.keep = o.userData.vivo = true; o.frustumCulled = false; o.castShadow = om; o.receiveShadow = om; g.add(o); return o; }, F = [folla(mucchioG, scheggeM, mu, false), ...sc.map((M, i) => folla(scheggia([1, 3, 5][i]), scheggeM, M, true))]; F[0].receiveShadow = true;
  const C = new THREE.Mesh(chiariG(lu), chiaroM); C.renderOrder = 2; C.userData.keep = C.userData.vivo = true; g.add(C); RI = { g, L, C, F }; scene.add(g); }
function ricordiVia() { if (!RI) return; scene.remove(RI.g); for (const f of RI.F) f.dispose(); RI.C.geometry.dispose(); RI = null; }
export const lastra = i => RI ? RI.L[i] : null;
function ricordiTick(dt, st, corre, F) { const s = st.s, qui = s > 3560; RI.g.visible = qui; if (!qui) { for (const o of RI.L) { o.k = o.v = o.lampo = 0; o.detto = false; } return; } let cambia = false;
  RI.L.forEach((o, i) => { const su = s > o.s - 66; if (su && !o.detto) { o.detto = true; if (corre && s < o.s) { o.lampo = 1; F.ricordo?.(i); } } const a = su ? 1 : 0.06 + 0.10 * sstep(o.s - 190, o.s - 66, s), k0 = o.k; o.k += (a - o.k) * Math.min(1, dt * 4.2); o.lampo = Math.max(0, o.lampo - dt * 1.3); o.m.value = o.k + 0.38 * o.lampo * o.lampo; if (Math.abs(o.k - k0) > 1e-4 || o.lampo > 0) { cambia = true; const w = 0.50 * (o.k + 0.5 * o.lampo * o.lampo); const A = RI.C.geometry.attributes.aK.array, n = RI.C.geometry.userData.una * 3; for (let j = i * n; j < (i + 1) * n; j += 3) { A[j] = o.c[0] * w; A[j + 1] = o.c[1] * w; A[j + 2] = o.c[2] * w; } } }); if (cambia) RI.C.geometry.attributes.aK.needsUpdate = true; }

// ---------- the scene ----------
let G = null, X = null; const q = {}, K = 30;
function crea() { G = new THREE.Group(); G.name = 'busta'; G.rotation.order = 'YXZ'; const L = new THREE.Mesh(letteraG, letteraM); L.userData.keep = L.userData.vivo = true; G.add(L); const U = [-1, 1].map(l => { const o = calopsitaVolo(l < 0 ? 'lutino' : 'pastello'); o.scale.setScalar(K); o.rotation.order = 'YXZ'; o.traverse(f => { f.userData.keep = f.userData.vivo = true; if (f.isMesh) { f.castShadow = f.receiveShadow = false; if (f.geometry) f.geometry.attributes.position.version ||= 1; } }); G.add(o); return { o, l }; }); G.visible = false; scene.add(G); X = { L, U, i: -1, n: 0, s: new Map(), detto: 0 }; }
export function giroVia() { borgoVia(); rocceVia(); basaltoVia(); feniceVia(); alberoVia(); faroVia(); ricordiVia(); if (!G) return; scene.remove(G); G = X = null; }
// the middle of the stamp of the letter i, for whoever wants to do something there
export function posto(i) { const b = BUSTE[i], p = worldAt(b, 0), h = pathAt(b, q).h; return { x: p.x, y: roadY(b) + 10.7, z: p.z, h }; }
function metti(i) { const b = BUSTE[i], p = worldAt(b, 0), h = pathAt(b, q).h; X.i = i; X.h = h; X.y = roadY(b); X.detto = 0; X.s.clear(); G.position.set(p.x, X.y, p.z); G.rotation.set(0, h + PI, 0); uL.uC.value.set((i % 2) * 1024 + 8, (i >> 1) * 696 + 6); uL.uI.value = i; uL.uM.value = (roadY(b + 34) - roadY(b + 2)) / 32; uL.uMe.value.set(...LUCE[i]); for (const o of uL.uO.value) o.set(0, 0, 9, 0); }
const anello = (x, y, k) => { const o = uL.uO.value[X.n++ % 6]; o.set(x, y, 0, k); }, posa = t => t >= 1 ? 1 : 1 - Math.cos(t * PI * 2.5) * (1 - t) ** 2.2;
// attivo: this course, out of the menu; corre: the race is on. F: what the game does (sounds)
export function giroTick(dt, T, st, bots, attivo, corre, F) { if (!attivo || !pronto) { if (G) giroVia(); return; } if (!G) crea(); if (!B) borgoPosa(); if (!R) roccePosa(); if (!V) basaltoPosa(); if (!FE) fenicePosa(); if (!AL) alberoPosa(); if (!FA) faroPosa(); if (!RI) ricordiPosa(); ricordiTick(dt, st, corre, F); faroTick(dt, T, st, corre, F); alberoTick(dt, st, corre, F); feniceTick(dt, st, corre, F); for (const f of V.file) f.tick(st.s); V.R.visible = st.s > 1760 && st.s < 2440; for (const f of B.file) f.tick(st.s); for (const f of R.file) f.tick(st.s); B.P.visible = st.s > 3330 && st.s < 3900; let i = 0; while (i < BUSTE.length && st.s > BUSTE[i] + 15) i++; if (i >= BUSTE.length) { G.visible = false; return; } if (i !== X.i) metti(i);
  const b = BUSTE[i], a = st.s - (b - 335); G.visible = a > 0; if (!G.visible) return; const k1 = clamp(a / 75, 0, 1), k2 = clamp((a - 62) / 84, 0, 1), giu = (1 - (1 - (1 - k1) ** 3)) * 105;
  if (corre && a > 4 && X.detto < 1) { X.detto = 1; F.arriva(i); } if (corre && k2 > 0.02 && X.detto < 2) { X.detto = 2; F.srotola(i); } if (corre && k2 > 0.40 && X.detto < 3) { X.detto = 3; F.tocca(i); }
  { const w = st.s >= b ? 1 : luceMix(st.s).w, A = CARTA[i], B = CARTA[i + 1]; uL.uTi.value.set(lerp(A[0], B[0], w), lerp(A[1], B[1], w), lerp(A[2], B[2], w), lerp(A[3], B[3], w)); } // the paper takes the light of the new landscape together with everything else
  G.position.y = X.y + giu; uL.uS.value = 0.4 + (ALTO - 0.4) * posa(k2); const co = Math.cos(X.h), si = Math.sin(X.h), dx = camera.position.x - G.position.x, dz = camera.position.z - G.position.z; uL.uE.value.set(-(dx * co - dz * si), camera.position.y - X.y, -(dx * si + dz * co), OCCHIO[i]);
  for (const { o, l } of X.U) { const f = 4.6 + 2.4 * (1 - k1), w = Math.sin(T * f + l * 0.5); o.position.set(l * 30, CIMA + 5.8 + 1.5 * Math.sin(T * f + l * 0.5 + 1.3), -0.8); o.rotation.set(-0.78 + 0.05 * w, -l * 0.20, -l * 0.10); for (const p of o.userData.wings) p.piv.rotation.z = p.sx * (0.16 + 0.62 * w); }
  for (const o of uL.uO.value) if (o.w > 0) { o.z += dt; if (o.z > 2.2) o.w = 0; }
  for (const r of bots) { const prima = X.s.get(r); if (prima !== undefined && prima < b && r.s >= b && r.s < b + 9) { anello(-r.u, 1.2, 1); if (corre) F.passa(i, r); } X.s.set(r, r.s); }
  { const d = st.s - (b - 3.2), su = 1.2 + (st.hopY || 0); uL.uH.value.set(-st.u, su, corre && d > 0 ? 1.15 * d : 0); if (corre && d > 0 && X.detto < 4) { X.detto = 4; anello(-st.u, su, 1.4); F.tuffo(i, st.u); } } }
