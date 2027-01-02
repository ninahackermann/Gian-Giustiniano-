// Evoluzione, inside the cell (1500-1876 m). Whoever drives is as small as a bacterium, so everything here is enormous: the skin of the cell is a dome seen from afar, with a gate of pearls; behind it
// mitochondria that glow like furnaces, and somebody who walks on a wire with a great bubble on the shoulders; then the nucleus, a cathedral with rose windows, and in it the DNA: a spiral gallery round the road,
// its steps of coloured glass closed in front of who comes and opening one after the other, like a zip. As in the true one, each pair is a wide piece with two rings (gold, green) and a narrow one with one (coral, blue).
// The shapes are sculpted and baked on one sheet: art/blender/cellula_forme.py, art/cellula_pacco.py. Every design is original.
import * as THREE from 'three';
import { rng, worldAt, roadY, pathAt, isMobile, sstep, lerp, clamp, rumoreU, RUMORE, CELLA, NUCLEO, nucleoK } from './core.js';
import { colonne, indici, figura } from './batteria_forme.js'; import { allaScheda } from './mattoni.js'; import { testo } from './rete.js'; import { segnaposto, semeDi } from './lesto.js'; import { V3, timeU } from './strade.js'; import { sunDir } from './world.js';

const PI = Math.PI, TAU = PI * 2, tp = {}, hAt = s => { pathAt(s, tp); return tp.h; }, M4 = () => new THREE.Matrix4(), EU = new THREE.Euler(0, 0, 0, 'YXZ'), QU = new THREE.Quaternion(), UNO = V3(1, 1, 1), _a = V3(), _b = V3(), _c = V3(), _m = M4(), _n = M4();
const lato = (s, u, y = 0, o = V3()) => { const p = worldAt(s, 0), h = hAt(s); return o.set(p.x + Math.cos(h) * u, roadY(s) + y, p.z - Math.sin(h) * u); }; // the true distance from the road, also on the inner side of a bend
const posa = (s, u, y, gira, k = 1, rx = 0, rz = 0) => M4().compose(lato(s, u, y), QU.setFromEuler(EU.set(rx, hAt(s) + gira, rz)), V3(k, k, k));

// ---------- the sculpted shapes: colour and normals from the one sheet ----------
const U = { uCo: { value: segnaposto }, uNo: { value: segnaposto }, uT: timeU, tNz: rumoreU, uFi: { value: 0 }, uK: { value: new Float32Array(5).fill(-1e4) }, uLu: { value: V3() } }, FO = {};
const RX = 17.2, RY = 15.5, CY = 6.2, PASSO = 5.33, GRADI = 35, DNA0 = NUCLEO[0] + 7; // the gallery: half width, half height, where its middle is above the road, how far one step is from the next, how many, where it begins
const ELICA = `uniform float uFi; uniform float uK[5]; attribute vec3 aI; varying vec3 vT; varying float vG;
vec3 catena(float q, float g, out vec3 N, out vec3 T){ float f=uFi+g*2.6179939+q*${(TAU / 10.5).toFixed(6)}, c=cos(f), s=sin(f); T=normalize(vec3(${(-RX * TAU / 10.5).toFixed(4)}*s,${(RY * TAU / 10.5).toFixed(4)}*c,${PASSO})); N=vec3(c/${RX},s/${RY},0.); N=normalize(N-T*dot(N,T)); return vec3(${RX}*c,${CY}+${RY}*s,q*${PASSO}); }
`, ANELLO = ` float v=aI.x>.5?-1.:1., q=aI.y+(aI.x>.5?.491:0.)+v*position.z/11.2; vec3 N,T,c=catena(q,aI.x,N,T),B=cross(T,N); float e=smoothstep(.50,.60,q)*smoothstep(${GRADI}.,${GRADI}.-.09,q); transformed=c+(N*position.x+B*position.y*v)*e; gB=mat3(N,B*v,T*v); vT=vec3(1.); vG=0.; `,
  GRADINO = ` vec3 N,T,F=vec3(0.,0.,1.); float q=aI.y+.2455, v=aI.x>.5?-1.:1.; vec3 a=catena(q,0.,N,T), b=catena(q,1.,N,T), d=normalize(b-a)*v, c=aI.x>.5?b:a, e=cross(F,d); float z=q*${PASSO}, ap=0.; for(int i=0;i<5;i++){ float k=z-uK[i]; ap=max(ap,smoothstep(74.,40.,k)*smoothstep(-34.,-18.,k)); }
  float th=ap*1.82; vec3 X=cos(th)*d+sin(th)*F, Z=cos(th)*F-sin(th)*d; transformed=c+X*position.x+e*position.y+Z*position.z; gB=mat3(X,e,Z); vG=ap*(1.-ap)*4.; vT=aI.z<.5?vec3(1.,.53,.055):aI.z<1.5?vec3(1.,.155,.20):aI.z<2.5?vec3(.03,.66,.42):vec3(.17,.19,1.); `;
const cotto = (chiave, testa, muove, luci, tinta = '') => { const m = new THREE.MeshStandardMaterial({ roughness: 0.5, metalness: 0 }); m.customProgramCacheKey = () => 'cellula ' + chiave; m.onBeforeCompile = sh => { Object.assign(sh.uniforms, U);
  sh.vertexShader = 'attribute vec2 aQ; varying vec2 vQ; varying vec3 vX, vY, vZ;\n' + testa + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vQ=aQ; { mat3 gB=mat3(1.);${muove}
#ifdef USE_INSTANCING
  gB=mat3(normalize(instanceMatrix[0].xyz),normalize(instanceMatrix[1].xyz),normalize(instanceMatrix[2].xyz))*gB;
#endif
  vX=normalMatrix*gB[0]; vY=normalMatrix*gB[1]; vZ=normalMatrix*gB[2]; }`);
  sh.fragmentShader = 'uniform sampler2D uCo, uNo; uniform float uT; varying vec2 vQ; varying vec3 vX, vY, vZ; vec3 nS;\n' + (testa.includes('varying vec3 vT;') ? 'varying vec3 vT; varying float vG; float gV;\n' : '') + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { diffuseColor.rgb=texture2D(uCo,vQ).rgb; nS=normalize(texture2D(uNo,vQ).rgb*2.-1.); ${tinta} }`)
   .replace('#include <normal_fragment_maps>', 'normal=normalize(vX*nS.x+vY*nS.y+vZ*nS.z);')
   .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  { float o=pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),2.6); totalEmissiveRadiance+=(diffuseColor.rgb*.75+.06)*o*.55; ${luci} }`); }; return m; };
const celM = cotto('forme', '', '', ''), // what stands still
  orlM = cotto('orlo', '', '', 'totalEmissiveRadiance+=diffuseColor.rgb*vec3(.38,.20,.09);'), // the edge of the skin: the sea-green light outside must not put out its amber
  petM = cotto('petalo', '', '', '{ float d=smoothstep(.10,.34,diffuseColor.g-diffuseColor.b); totalEmissiveRadiance+=diffuseColor.rgb*(.16+.30*d)*(.9+.1*sin(uT*1.1)); }'), // (made again just below: the light comes through it)
  rosM = cotto('rosone', 'varying vec2 vR; varying float vI;\n', ' vR=position.xy; vI=mod(float(gl_InstanceID),97.); ', 'totalEmissiveRadiance+=gT*gV*gC*(1.02+.10*sin(uT*.7+vI*1.9))+diffuseColor.rgb*vec3(.50,.36,.24)*(1.-gV);', `float hi=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b)), lo=min(diffuseColor.r,min(diffuseColor.g,diffuseColor.b)), r=length(vR), al=mod(floor(atan(vR.y,vR.x)*1.2732395),2.), q=mod(vI,3.); gC=diffuseColor.g; gV=smoothstep(.13,.06,(hi-lo)/max(hi,.02))*step(r,3.95);
  gT=q<.5?mix(vec3(1.,.50,.075),vec3(1.,.17,.13),al):q<1.5?mix(vec3(1.,.58,.12),vec3(.10,.34,1.),al):mix(vec3(1.,.26,.27),vec3(.36,.16,1.),al); if(r<1.02) gT=vec3(1.,.80,.40); diffuseColor.rgb=mix(diffuseColor.rgb,gT*.10,gV);`), // the glass of the windows: the light is outside
  forM = cotto('fornace', '', '', 'float w=smoothstep(.16,.62,diffuseColor.r-diffuseColor.b)*smoothstep(.10,.34,diffuseColor.r-diffuseColor.g); totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.86,.7)*w*(.95+.25*sin(uT*2.1+vQ.x*40.));'), // the mitochondria: their folds glow
  catM = cotto('catena', ELICA, ANELLO, 'totalEmissiveRadiance+=diffuseColor.rgb*.16;'),
  graM = cotto('gradino', ELICA, GRADINO, 'totalEmissiveRadiance+=diffuseColor.rgb*(mix(.16,.80,gV)+vG*mix(.3,.9,gV));', 'vec3 c=diffuseColor.rgb; if(vDi<0.) nS.z=-nS.z; float hi=max(c.r,max(c.g,c.b)), lo=min(c.r,min(c.g,c.b)); gV=smoothstep(.16,.07,(hi-lo)/max(hi,.02)); diffuseColor.rgb=mix(c,vT*(.10+.66*c.g),gV);'), // the panes are baked grey: each step has its colour. The two faces share the same picture
  corM = cotto('corda', 'attribute vec3 aX, aZ, aTi; varying vec3 vTi;\n', ' gB=mat3(aX,cross(aZ,aX),aZ); vTi=aTi; ', '', 'diffuseColor.rgb*=vTi;');
{ const f = petM.onBeforeCompile = cotto('petalo', '', '', 'totalEmissiveRadiance+=diffuseColor.rgb*(.15+.34*smoothstep(.12,.40,diffuseColor.g-diffuseColor.b));').onBeforeCompile; petM.customProgramCacheKey = () => 'cellula petalo'; petM.onBeforeCompile = sh => { f(sh); sh.fragmentShader = sh.fragmentShader.replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
#if NUM_DIR_LIGHTS > 0
 reflectedLight.directDiffuse+=diffuseColor.rgb*vec3(1.05,.86,.80)*directionalLights[0].color*.318*max(dot(-normal,directionalLights[0].direction),0.)*.78;
#endif`); }; } // petals are thin: the sun shines through
{ const f = graM.onBeforeCompile; graM.onBeforeCompile = sh => { f(sh); sh.vertexShader = 'varying float vDi;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vDi=normal.z;'); sh.fragmentShader = 'varying float vDi;\n' + sh.fragmentShader; }; }
{ const f = rosM.onBeforeCompile; rosM.onBeforeCompile = sh => { f(sh); sh.fragmentShader = 'varying vec2 vR; varying float vI; vec3 gT; float gV, gC;\n' + sh.fragmentShader; }; }
{ const f = corM.onBeforeCompile; corM.onBeforeCompile = sh => { f(sh); sh.fragmentShader = 'varying vec3 vTi;\n' + sh.fragmentShader; }; }
const forma = q => { const g = new THREE.BufferGeometry(), p = colonne(q.p, q.n, 3, Uint16Array), P = new Float32Array(p.length), u = colonne(q.u, q.n, 2, Uint16Array), W = new Float32Array(u.length); for (let i = 0; i < p.length; i++) P[i] = q.lo[i % 3] + p[i] * q.s; for (let i = 0; i < u.length; i++) W[i] = u[i] / 32768;
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(colonne(q.N, q.n, 3, Int8Array), 3, true)); g.setAttribute('aQ', new THREE.BufferAttribute(W, 2)); g.setIndex(new THREE.BufferAttribute(indici(q.i, q.t), 1)); g.attributes.position.version ||= 1; return g; };
let chiesta = null, pronta = false;
export const cellulaLoad = () => chiesta ||= fetch(new URL('./modelli/cellula.json', import.meta.url)).then(async r => { if (!r.ok) throw new Error('cellula'); const d = JSON.parse(await testo(r, 'modelli/cellula.json')), [a, b] = await Promise.all([figura(d.foto[0], true), figura(d.foto[1])]); U.uCo.value = a; U.uNo.value = b; allaScheda(a); allaScheda(b); for (const k in d.forme) FO[k] = forma(d.forme[k]); pronta = true; }).catch(e => { chiesta = null; throw e; });

// ---------- the two skins: a room that follows the road from one gate to the other. Each section: metre, half width, height, how high its middle is ----------
function guscio(S, n, giu) { const P = [], A = [], B = [], ix = [], R = S.length; let l = 0, prima = null;
  for (const [k, [s, w, a, c]] of S.entries()) { const Q = [], L = [0]; for (let j = 0; j <= n; j++) { const t = -giu + (PI + 2 * giu) * j / n; Q.push([Math.cos(t) * w, c + Math.sin(t) * a]); if (j) L.push(L[j - 1] + Math.hypot(Q[j][0] - Q[j - 1][0], Q[j][1] - Q[j - 1][1])); }
    const m = lato(s, w * 0.72, c + a * 0.69); if (prima) l += m.distanceTo(prima); prima = m; const su = k && k < R - 1 ? Math.abs(S[k + 1][1] - S[k - 1][1]) / (Math.abs(S[k + 1][1] - S[k - 1][1]) + Math.abs(S[k + 1][0] - S[k - 1][0])) : 1; // how much the skin looks along the road
    Q.forEach(([x, y], j) => { const p = lato(s, x, y); P.push(p.x, p.y, p.z); A.push(L[n] / 2 - L[j], l, su, s); B.push(x, y); }); if (k) for (let j = 0; j < n; j++) { const a0 = (k - 1) * (n + 1) + j, b0 = a0 + 1, c0 = a0 + n + 1; ix.push(a0, b0, c0, b0, c0 + 1, c0); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aA', new THREE.Float32BufferAttribute(A, 4)); g.setAttribute('aB', new THREE.Float32BufferAttribute(B, 2)); g.setIndex(ix); g.computeVertexNormals(); g.computeBoundingSphere(); g.attributes.position.version = 1; return g; }
// the ends are round: from the edge of the gate the skin opens sideways, then bends along the road
const stanza = (da, a, orlo, largo, alto, su, testa) => { const S = [], q = 9; for (let i = 0; i <= q; i++) { const f = i / q * PI / 2, k = Math.sin(f); S.push([da + testa * (1 - Math.cos(f)), lerp(orlo, largo, k), lerp(orlo, alto, k), lerp(su, 0, k)]); } const fine = S.map(([s, ...r]) => [a - (s - da), ...r]).reverse(), n = Math.round((a - da - 2 * testa) / 9); for (let i = 1; i < n; i++) S.push([da + testa + (a - da - 2 * testa) * i / n, largo, alto, 0]); return [...S, ...fine]; };
const PELLE_V = `attribute vec4 aA; attribute vec2 aB; varying vec4 vA; varying vec2 vB; varying vec3 vN, vW;
#include <fog_pars_vertex>
void main(){ vA=aA; vB=aB; vN=normal; vec4 mvPosition=modelViewMatrix*vec4(position,1.); vW=(modelMatrix*vec4(position,1.)).xyz; gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`, PELLE_F = `uniform vec3 uLu; uniform float uT; varying vec4 vA; varying vec2 vB; varying vec3 vN, vW;
${RUMORE}
#include <fog_pars_fragment>
vec3 perla(vec2 p){ const vec2 s=vec2(1.,1.7320508); vec2 a=mod(p,s)-s*.5, b=mod(p+s*.5,s)-s*.5; a=dot(a,a)<dot(b,b)?a:b; return vec3(a*2.,sqrt(max(0.,1.-4.*dot(a,a)))); } // pearls side by side: where we are on one, and how high
`;
const pelle = (nome, u, corpo) => { const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, fog: true, uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...u }, vertexShader: PELLE_V, fragmentShader: PELLE_F + corpo + `
#include <colorspace_fragment>
#include <fog_fragment>
}` }); m.customProgramCacheKey = () => 'cellula ' + nome; return m; };
const lin = h => new THREE.Color(h), cupM = pelle('cupola', { uLu: U.uLu, uT: timeU, tNz: rumoreU, uNu: { value: new THREE.Vector4() }, uMi: { value: [0, 1, 2].map(() => new THREE.Vector4()) }, uA: { value: lin(0xf9b67c) }, uB: { value: lin(0xf0838f) }, uC: { value: lin(0xffe6c4) }, uD: { value: lin(0xffb07a) }, uE: { value: lin(0xe0609c) }, uF: { value: lin(0x6a35a8) } }, `uniform vec3 uA, uB, uC, uD, uE, uF; uniform vec4 uNu, uMi[3];
float dietro(vec4 q, vec3 o, vec3 d, float m){ vec3 c=q.xyz-o; float t=dot(c,d); return t<0.?0.:smoothstep(1.+m,1.-m,length(c-d*t)/q.w); }
void main(){ vec3 v=vW-cameraPosition, c; float D=length(v); v/=D; float lar=vn(vA.xy*.045), mac=vn(vA.xy*.15+9.);
 if(gl_FrontFacing){ vec3 n=normalize(vN); float pi=smoothstep(.50,.66,vA.z); vec3 q=pi>.5?perla(vB/2.1):perla(vA.xy/2.1); float am=smoothstep(230.,70.,D)*abs(pi*2.-1.);
  c=mix(uA,uB,smoothstep(.30,.72,lar)); c=mix(c,uC,.35*smoothstep(.55,.85,mac));
  for(int i=0;i<3;i++) c=mix(c,vec3(1.,.36,.05),.45*dietro(uMi[i],cameraPosition,v,.35)); c=mix(c,vec3(.17,.07,.50),.62*dietro(uNu,cameraPosition,v,.12)); // what is inside is seen through it, like a shadow on a curtain
  float l=.60+.46*max(dot(n,uLu),0.)+.16*n.y; c*=l; c*=mix(1.,.66+.50*q.z-.16*q.y,am); c+=vec3(1.,.93,.80)*am*.30*smoothstep(.42,.12,length(q.xy-vec2(-.28,.34)));
  float o=pow(1.-abs(dot(n,v)),2.4); c=mix(c,uC*1.06,.72*o); }
 else { float e=clamp(vB.y/74.,0.,1.); vec3 q=perla(vA.xy/2.1); float am=smoothstep(150.,40.,D); c=mix(uD,uE,smoothstep(.02,.42,e+(lar-.5)*.16)); c=mix(c,uF,smoothstep(.34,1.,e+(lar-.5)*.22)); c*=.86+.34*smoothstep(.35,.75,vn(vA.xy*.030+vec2(uT*.10,-uT*.06))); c*=1.+am*(.24*q.z-.16); }
 gl_FragColor=vec4(c,1.);`);
// the skin of the nucleus; its windows stand in rows, one row every 17 m, each row shifted by half a window
const FIN = [15.7, 17, NUCLEO[0] + 31, 9]; // across, along, metre of the first row, how many rows
const nucM = pelle('nucleo', { uLu: U.uLu, uT: timeU, tNz: rumoreU, uA: { value: lin(0x5b3fc0) }, uB: { value: lin(0x8a5ad8) }, uC: { value: lin(0xffcf7a) }, uD: { value: lin(0x4a2f9c) }, uE: { value: lin(0x1d1450) } }, `uniform vec3 uA, uB, uC, uD, uE;
void main(){ vec3 v=vW-cameraPosition, c; float D=length(v); v/=D; float lar=vn(vA.xy*.07), mac=vn(vA.xy*.26+5.); vec3 n=normalize(vN);
 vec2 g=vec2(vA.x/${FIN[0]},(vA.w-${FIN[2]}.)/${FIN[1]}.); float ri=floor(g.y+.5); g.x+=.5*mod(ri,2.); vec2 k=vec2(floor(g.x+.5),ri), d=(g-k)*vec2(${FIN[0]},${FIN[1]}.); float r=length(d), si=step(-.5,ri)*step(ri,${FIN[3] - 1}.5)*step(abs(vA.x),62.); r=mix(99.,r,si);
 
 if(gl_FrontFacing){ c=mix(uA,uB,smoothstep(.3,.75,lar)); vec3 q=perla((vA.z>.55?vB:vA.xy)/2.4); c*=.62+.42*max(dot(n,uLu),0.)+.20*n.y; c*=1.+smoothstep(190.,50.,D)*(.30*q.z-.20); c=mix(c,uC,.90*smoothstep(4.3,3.6,r)+.30*exp(-max(r-4.3,0.)*.5)); c=mix(c,vec3(.72,.55,1.),.55*pow(1.-abs(dot(n,v)),2.6)); }
 else { float e=clamp(vB.y/46.,0.,1.); c=mix(uD,uE,smoothstep(.0,.62,e+(lar-.5)*.2)); c*=.84+.32*mac; c+=vec3(1.,.40,.46)*(.34*exp(-max(r-4.6,0.)*.55)+.10*exp(-max(r-4.6,0.)*.16)); }
 gl_FragColor=vec4(c,1.);`);

// ---------- cords: a path, how thick, its colour; the same piece of the sheet again and again along it (the chromatin, the wire) ----------
const TILE = [0.6875, 0.5, 0.25, 0.25], LC = 12.96;
function corda(L, lati, tra) { const P = [], N = [], Q = [], X = [], Z = [], T = [], ix = [], n = new THREE.Vector3(), t = V3(), e1 = V3(), e2 = V3(); for (const { c, R, tinta, chiusa, grosso } of L) { let v0 = 0, l = 0, p0 = null; const m = c.length, k = R / 1.72, per = LC * k; e1.set(0, 1, 0);
    for (let i = 0; i < m; i++) { const p = c[i]; t.copy(c[Math.min(m - 1, i + 1)]).sub(c[Math.max(0, i - 1)]).normalize(); e1.addScaledVector(t, -e1.dot(t)).normalize(); if (e1.lengthSq() < 0.5) e1.set(1, 0, 0).addScaledVector(t, -t.x).normalize(); e2.crossVectors(t, e1); if (p0) l += p.distanceTo(p0); p0 = p; const fine = grosso ? grosso(i / (m - 1)) : chiusa ? Math.min(1, 0.15 + Math.min(i, m - 1 - i) * 0.45) : 1;
      const giro = Math.floor(i / tra), capo = i && i % tra === 0, volte = capo ? 2 : 1; // at the end of each length of cord the points are doubled: one closes it, one begins the next
      for (let w = 0; w < volte; w++) { const u = capo && !w ? 1 : (i % tra) / tra, b = P.length / 3; for (let j = 0; j <= lati; j++) { const a = (j / lati - 0.5) * TAU; n.copy(e1).multiplyScalar(Math.cos(a)).addScaledVector(e2, Math.sin(a)); P.push(p.x + n.x * R * fine, p.y + n.y * R * fine, p.z + n.z * R * fine); N.push(n.x, n.y, n.z); Q.push(TILE[0] + TILE[2] * (0.012 + 0.976 * u), TILE[1] + TILE[3] * (0.012 + 0.976 * j / lati)); X.push(e1.x, e1.y, e1.z); Z.push(t.x, t.y, t.z); T.push(...tinta); }
        if (i && !(capo && w)) for (let j = 0; j < lati; j++) { const a = v0 + j, d = b + j; ix.push(a, a + 1, d, a + 1, d + 1, d); } v0 = b; } } }
  const g = new THREE.BufferGeometry(), A = (k, D, q) => g.setAttribute(k, new THREE.Float32BufferAttribute(D, q)); A('position', P, 3); A('normal', N, 3); A('aQ', Q, 2); A('aX', X, 3); A('aZ', Z, 3); A('aTi', T, 3); g.setIndex(ix); g.attributes.position.version = 1; g.computeBoundingSphere(); return g; }
// a heap of chromatin: a cord wound in lazy rounds, each one a little smaller and higher
function gomitolo(r, k) { const c = [], giri = 4.6, m = Math.round(150 * k), f = r() * 6.28; for (let i = 0; i <= m; i++) { const t = i / m, a = f + t * giri * TAU, R = (10.5 - 6.6 * t) * (1 + 0.16 * Math.sin(a * 1.7 + f) + 0.10 * Math.sin(a * 2.9)); c.push(V3(Math.cos(a) * R * 1.15, 1.0 + 9.2 * t + 1.5 * Math.sin(a * 2.3 + f * 2) * (1 - t * 0.5), Math.sin(a) * R * 0.8)); } return c; }

// ---------- bubbles with a skin: what the one on the wire carries, and a few that drift by ----------
const bolM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: true, uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), uT: timeU, uLu: U.uLu }, vertexShader: `attribute vec4 aC; uniform float uT; varying vec3 vN, vV; varying vec4 vC;
#include <fog_pars_vertex>
void main(){ vC=aC; float f=aC.w*17.; vec3 p=position*(1.+.035*sin(uT*2.1+f+position.y*2.6)+.025*sin(uT*3.3+position.x*3.1+f)); vec4 w=modelMatrix*instanceMatrix*vec4(p,1.); w.y+=step(.05,aC.w)*.9*sin(uT*.8+f); vN=normalize(mat3(modelMatrix)*mat3(instanceMatrix)*position); vV=cameraPosition-w.xyz; vec4 mvPosition=viewMatrix*w; gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`, fragmentShader: `uniform vec3 uLu; varying vec3 vN, vV; varying vec4 vC;
#include <fog_pars_fragment>
void main(){ vec3 n=normalize(vN), v=normalize(vV); float o=pow(1.-clamp(dot(n,v),0.,1.),2.2), l=.5+.5*dot(n,uLu), s=pow(max(dot(reflect(-uLu,n),v),0.),60.); vec3 c=mix(vC.rgb*(.62+.55*l),vec3(1.,.96,.90),o*.62); gl_FragColor=vec4(c+s*.9,clamp(.30+.62*o+s,0.,1.));
#include <colorspace_fragment>
#include <fog_fragment>
}` }); bolM.customProgramCacheKey = () => 'cellula bolle';

// ---------- where everything is ----------
const MITI = [[1548, -35, 9, 1.45, 0.75, 0.55], [1577, -39, 13, 1.75, 0.55, -0.45], [1607, -36, 8, 1.3, 0.35, 0.25], [1622, 44, 12, 1.5, 0.5, 0.4]], // the mitochondria: metre, side, height of the middle, size, how much they look at who comes, how much they lean
  RETI = [[1600, 33, 1.15, 0.35], [1629, 41, 1.3, 0.2], [1630, -38, 1.3, 0.3]], // the walls of the reticulum
  FILO_ = { s: 1562, a: [-50, 11], b: [50, 21] }, PORI = [NUCLEO[0], NUCLEO[1]], PETALI = [0, 1, 7, 2, 6], RA = 25, ORLI = [0, 1, 2, 3, 4, 5, 11, 12, 13, 14, 15];
const GAMBA = 3.45, CORALLO = [1.95, 1.06, 0.26]; // half a leg of the walker, and its colour on the violet of the cord
let X = null;
const metti = (G, g, m, L, o = {}) => { const q = new THREE.InstancedMesh(g, m, Array.isArray(L) ? L.length : L); if (Array.isArray(L)) L.forEach((x, i) => q.setMatrixAt(i, x)); q.userData.keep = true; q.userData.vivo = 1; q.castShadow = !!o.ombra; q.receiveShadow = false; if (o.libero) q.frustumCulled = false; else q.computeBoundingSphere(); G.add(q); return q; };
const sola = (G, g, m) => { const q = new THREE.Mesh(g, m); q.userData.keep = true; q.userData.vivo = 1; G.add(q); return q; };
export function cellulaPosa(G) { cellulaVia(); if (!pronta) return; const r = rng(1507), fuori = new THREE.Group(), cito = new THREE.Group(), nucleo = new THREE.Group(); for (const g of [fuori, cito, nucleo]) { g.userData.vivo = 1; G.add(g); } X = { fuori, cito, nucleo, da: [], poro: [1, 1], vp: [0, 0], filo: null, t0: -1 };
  // the dome and its two gates
  const S = stanza(CELLA[0], CELLA[1], 27.4, 66, 74, 7, 42); X.cup = sola(fuori, guscio(S, isMobile ? 26 : 32, 0.32), cupM); X.da.push(X.cup.geometry);
  const porta = (s, verso) => ORLI.map(k => posa(s, 0, 7, verso).multiply(M4().makeRotationZ(-k * TAU / 16))); X.orli = metti(fuori, FO.orlo, orlM, [...porta(CELLA[0], PI), ...porta(CELLA[1], 0)], { libero: 1 });
  // what floats in the cell
  X.miti = metti(cito, FO.mito, forM, MITI.map(([s, u, y, k, g, z]) => posa(s, u, y, -Math.sign(u) * (PI / 2 + g) , k, 0, z)), { libero: 1 }); X.rer = metti(cito, FO.rer, celM, RETI.map(([s, u, k, g]) => posa(s, u, -2, -Math.sign(u) * (PI / 2 + g), k)), { libero: 1 });
  { const A = lato(FILO_.s, FILO_.a[0], FILO_.a[1]), B = lato(FILO_.s + 6, FILO_.b[0], FILO_.b[1]), n = 48, c = Array.from({ length: n + 1 }, (_, i) => A.clone().lerp(B, i / n)); X.filo = { A, d: B.clone().sub(A).normalize(), L: A.distanceTo(B) }; X.cavo = sola(cito, corda([{ c, R: 1.5, tinta: [0.62, 1.5, 0.95] }], 10, 6), corM); X.da.push(X.cavo.geometry); }
  X.piedi = metti(cito, FO.piede, celM, 2, { libero: 1 }); { const osso = (L, a, b) => { const l = L + a + b, R = Math.max(a, b); return corda([{ c: Array.from({ length: 15 }, (_, i) => V3(0, l * i / 14 - a, 0)), R, tinta: CORALLO, grosso: t => { const y = l * t - a; return Math.max(0.02, (y < 0 ? Math.sqrt(a * a - y * y) : y > L ? Math.sqrt(Math.max(0, b * b - (y - L) ** 2)) : lerp(a, b, y / L)) / R); } }], 10, 7); }, treccia = f => Array.from({ length: 31 }, (_, i) => { const t = i / 30, a = f + t * 2.6 * TAU; return V3(Math.cos(a) * 0.52, 8.4 * t, Math.sin(a) * 0.52); });
    const gL = osso(GAMBA, 0.98, 0.74), gS = corda([{ c: treccia(0), R: 0.52, tinta: CORALLO }, { c: treccia(PI), R: 0.52, tinta: [2.1, 2.2, 0.72] }], 7, 6), gA = osso(1.5, 1.45, 1.2); X.gambe = metti(cito, gL, corM, 4, { libero: 1 }); X.gambo = metti(cito, gS, corM, 1, { libero: 1 }); X.anca = metti(cito, gA, corM, 1, { libero: 1 }); X.da.push(gL, gS, gA); }
  { const n = 7, g = new THREE.IcosahedronGeometry(1, 4), C = new Float32Array(n * 4), T = [[1, 0.52, 0.30], [0.36, 0.86, 0.80], [1, 0.66, 0.36], [0.95, 0.40, 0.60]]; X.bolle = metti(cito, g, bolM, n, { libero: 1 }); X.bolle.renderOrder = 3; C.set([...T[0], 0], 0); [[1522, 21, 15, 2.6], [1536, -18, 22, 2.0], [1552, 24, 9, 3.2], [1590, -20, 24, 2.4], [1604, 19, 20, 3.0], [1626, -17, 27, 2.2]].forEach(([s, u, y, k], i) => { X.bolle.setMatrixAt(i + 1, M4().compose(lato(s, u, y), QU.identity(), V3(k, k, k))); C.set([...T[1 + i % 3], 0.1 + i * 0.13], (i + 1) * 4); }); g.setAttribute('aC', new THREE.InstancedBufferAttribute(C, 4)); X.da.push(g); }
  // the nucleus: its skin, the windows, the two gates that open like flowers
  const SN = stanza(NUCLEO[0], NUCLEO[1], RA, 42, 46, 6.5, 15), NG = guscio(SN, 28, 0.18); X.nuc = sola(nucleo, NG, nucM); X.da.push(NG);
  { const L = [], c = []; for (let t = -0.18; t <= PI + 0.18; t += 0.004) c.push([Math.cos(t) * 42, Math.sin(t) * 46, t]); let l = 0; const H = c.map((p, i) => (l += i ? Math.hypot(p[0] - c[i - 1][0], p[1] - c[i - 1][1]) : 0)), m = l / 2; for (let ri = 0; ri < FIN[3]; ri++) for (let k = -4; k <= 4; k++) { const a = (k - 0.5 * (ri & 1)) * FIN[0]; if (Math.abs(a) > 60) continue; const i = H.findIndex(q => q >= m - a), [x, y, t] = c[i], s = FIN[2] + ri * FIN[1], n = lato(s, x / 42 / 42, y / 46 / 46).sub(lato(s, 0, 0)).normalize(), f = _b.set(Math.sin(hAt(s)), 0, Math.cos(hAt(s))), v = _c.crossVectors(n, f); L.push(M4().makeBasis(f.clone(), v.clone().negate(), n.clone().negate()).setPosition(lato(s, x, y).addScaledVector(n, -0.25))); } X.rosoni = metti(nucleo, FO.rosone, rosM, L, { libero: 1 }); }
  X.porta = PORI.map((s, i) => posa(s, 0, 6.5, i ? 0 : PI)); X.petali = metti(nucleo, FO.petalo, petM, PORI.length * PETALI.length, { libero: 1 }); X.anelli = metti(nucleo, FO.anello, orlM, X.porta.flatMap(m => PETALI.map(k => m.clone().multiply(_n.makeRotationZ(-k * TAU / 8)))), { libero: 1 }); poro(0, 0); poro(1, 0);
  // the DNA, in its own straight room: the road here neither bends nor changes slope
  X.dna = new THREE.Group(); { const a = lato(DNA0, 0), b = lato(DNA0 + GRADI * PASSO, 0); X.dna.position.copy(a); b.sub(a); X.dna.rotation.set(-Math.atan2(b.y, Math.hypot(b.x, b.z)), Math.atan2(b.x, b.z), 0, 'YXZ'); } nucleo.add(X.dna);
  const serie = (nome, mat, L) => { const g = new THREE.BufferGeometry(), q = FO[nome]; for (const k in q.attributes) g.setAttribute(k, q.attributes[k]); g.setIndex(q.index); g.setAttribute('aI', new THREE.InstancedBufferAttribute(new Float32Array(L.flat()), 3)); X.da.push(g); return metti(X.dna, g, mat, L.length, { libero: 1 }); }, Z = Array.from({ length: GRADI * 2 }, () => [0, 0, 0]), A = [], B = [];
  for (let i = 1; i < GRADI - 1; i += 2) { const t = [0, 2, 1, 3][((i - 1) / 2 + (r() * 2 | 0)) % 4], largo = t & 1, C = [[0, 1], [0, 1], [2, 3], [2, 3]][t]; A.push([largo, i, C[0]]); B.push([1 - largo, i, C[1]]); } X.catena = serie('zucchero', catM, Z); X.catena_l = serie('zucchero_l', catM, Z); X.qui = null; catena(0); X.ga = serie('basea', graM, A); X.gb = serie('baseb', graM, B);
  // the rest of the chromatin sleeps in heaps along the walls
  { const L = []; for (const [s, sd, k] of [[1672, 1, 1], [1690, -1, 0.9], [1722, 1, 0.85], [1744, -1, 1], [1778, 1, 1], [1800, -1, 0.85]]) { const m = posa(s, sd * 30.5, 1.2, r() * 6.28, k); L.push({ c: gomitolo(r, 1).map(p => p.applyMatrix4(m)), R: 1.72 * k, tinta: [1, 1, 1], chiusa: 1 }); } X.gomitoli = sola(nucleo, corda(L, isMobile ? 7 : 9, 6), corM); X.da.push(X.gomitoli.geometry); }
  { const q = lato((NUCLEO[0] + NUCLEO[1]) / 2, 0, 12); cupM.uniforms.uNu.value.set(q.x, q.y, q.z, 48); MITI.slice(0, 3).forEach(([s, u, y, k], i) => { const p = lato(s, u, y); cupM.uniforms.uMi.value[i].set(p.x, p.y, p.z, 11 * k); }); } }
export function cellulaVia() { if (!X) return; for (const g of X.da) g.dispose(); for (const g of [X.fuori, X.cito, X.nucleo]) { g.traverse(o => { if (o.isInstancedMesh) o.dispose(); }); g.removeFromParent(); } X = null; }

// the links of the chain: the smooth ones are near who looks, the light ones far away
function catena(z) { const q = clamp(Math.round(z / PASSO), -3, GRADI); if (q === X.qui) return; X.qui = q; const a = X.catena.geometry.attributes.aI, b = X.catena_l.geometry.attributes.aI; let n = 0, m = 0; for (let i = 0; i < GRADI; i++) for (const g of [0, 1]) if (i > q - 4 && i < q + 10) a.setXYZ(n++, g, i, 0); else b.setXYZ(m++, g, i, 0); a.needsUpdate = b.needsUpdate = true; X.catena.count = n; X.catena_l.count = m; }
// the gate of the nucleus is a flower: shut, its petals lean on each other like a bud; they open one after the other, and then they breathe
function poro(i, T) { const c = X.poro[i]; PETALI.forEach((k, j) => { const a = clamp((1 - c) * 1.34 - 0.085 * j, -0.06, 1.05), e = a + 0.022 * Math.sin(T * 1.25 + k * 1.7) * clamp(a, 0, 1); _m.copy(X.porta[i]).multiply(_n.makeRotationZ(PI - k * TAU / 8)); _a.set(0, -RA + 0.5, 0.4); EU.set(2.30 * e, 0.36 * (1 - clamp(a, 0, 1)), 0); _m.multiply(_n.compose(_a, QU.setFromEuler(EU.set(EU.x, EU.y, 0, 'XYZ')), UNO)); EU.order = 'YXZ'; X.petali.setMatrixAt(i * PETALI.length + j, _m); }); X.petali.instanceMatrix.needsUpdate = true; }
const _p = V3(), _q = V3(), _w = V3(), _su = V3(0, 1, 0);
// the one who walks on the wire: two boots that take turns, two legs, a stalk, and the bubble that swings on top
function cammina(T, s) { X.ora = T; const F = X.filo; if (X.t0 < 0 || s < 1400) X.t0 = T; const t = T - X.t0, v = 11, x0 = clamp(8 + v * t, 4, F.L - 4), giu = 1.35, lar = _w.crossVectors(F.d, _su).normalize(), su = _q.crossVectors(lar, F.d).normalize(), R = M4().makeBasis(lar.clone().negate(), su.clone(), F.d.clone()), ferma = x0 >= F.L - 4, P = [];
  for (const i of [0, 1]) { const f = (t * 0.95 + i * 0.5) % 1, a = f < 0.5 ? 1 - 4 * f : -1 + 4 * (f - 0.5), al = f < 0.5 ? 0 : Math.sin((f - 0.5) * TAU); const x = x0 + (ferma ? (i ? 1.6 : -1.6) : a * 2.9), p = F.A.clone().addScaledVector(F.d, x).addScaledVector(su, giu + (ferma ? 0 : al * 2.6)).addScaledVector(lar, (i ? 1 : -1) * (0.75 + 0.9 * al)); _m.copy(R).setPosition(p); if (!ferma && al > 0.01) _m.multiply(_n.makeRotationX(0.45 * al * (f < 0.75 ? 1 : -0.6))); X.piedi.setMatrixAt(i, _m); P.push(V3(0, 4.0, -0.75).applyMatrix4(_m)); } X.piedi.instanceMatrix.needsUpdate = true;
  const anca = F.A.clone().addScaledVector(F.d, x0 - 0.6).addScaledVector(su, 10.4 + 0.5 * Math.sin(t * 0.95 * TAU * 2)), cima = anca.clone().addScaledVector(su, 7.5).addScaledVector(F.d, -3.6 - 1.1 * Math.sin(t * 2.4)).addScaledVector(lar, 1.2 * Math.sin(t * 1.9)), verso = (q, i, a, b) => { q.setMatrixAt(i, _m.compose(a, QU.setFromUnitVectors(_su, _p.copy(b).sub(a).normalize()), UNO)); };
  for (const i of [0, 1]) { const A = anca.clone().addScaledVector(lar, i ? 0.8 : -0.8), d = P[i].distanceTo(A), g = A.clone().lerp(P[i], 0.5).addScaledVector(F.d, Math.sqrt(Math.max(0.05, GAMBA * GAMBA - d * d / 4))); verso(X.gambe, i * 2, A, g); verso(X.gambe, i * 2 + 1, g, P[i]); } verso(X.anca, 0, anca.clone().addScaledVector(su, -0.5), cima); verso(X.gambo, 0, anca.clone().addScaledVector(su, 1.0), cima); for (const q of [X.gambe, X.anca, X.gambo]) q.instanceMatrix.needsUpdate = true; X.bolle.setMatrixAt(0, _m.makeScale(6.6, 6.6, 6.6).setPosition(cima.addScaledVector(su, 6.0))); X.bolle.instanceMatrix.needsUpdate = true; }
export function cellulaTick(dt, st, T, bots, corre, cam) { if (!X) return; const s = st.s, cs = s - 11; X.fuori.visible = s > 940 && s < 1905; X.cito.visible = s > 1330 && s < NUCLEO[0] + 14; X.nucleo.visible = s > 1440 && s < NUCLEO[1] + 22; X.dna.visible = s > 1560; if (!X.fuori.visible) { if (s < 900) X.t0 = -1; return; } U.uLu.value.copy(sunDir);
  if (X.cito.visible) cammina(T, s); if (!X.nucleo.visible) return;
  U.uFi.value = (T * 0.12) % TAU; const z = U.uK.value, zs = DNA0; z[0] = s - zs; catena(s - zs - 11); for (let i = 0; i < 4; i++) { const b = bots[i]; z[i + 1] = b && b.on !== false && corre ? b.s - zs : -1e4; }
  for (const i of [0, 1]) { const g = PORI[i]; let ap = s > g - 112 && s < g + 30; if (corre) for (const b of bots) if (b.s > g - 70 && b.s < g + 12 && Math.abs(b.s - s) < 160) ap = true; const c = ap ? 0 : 1, v = X.poro[i]; if (Math.abs(c - v) > 0.0005) { const w = X.vp[i] += ((c - v) * 11 - X.vp[i] * 5.6) * Math.min(dt, 0.04); X.poro[i] = clamp(v + w * Math.min(dt, 0.04), -0.02, 1.02); } if (Math.abs(s - g) < 170) poro(i, T); } }
// for the ears (cellaCura in game.js): which step the one on the wire is at (-1: it stands still, or is not there) and on which side; how shut a gate is; the furnaces
export const cellulaPasso = () => !X || !X.cito.visible || X.t0 < 0 || 8 + 11 * (X.ora - X.t0) >= X.filo.L - 4 ? -1 : Math.floor((X.ora - X.t0) * 1.9), cellulaLato = n => clamp((50 - (8 + 11 * n / 1.9) * 100 / X.filo.L) / 60, -0.8, 0.8), cellulaPoro = i => X && X.nucleo.visible ? X.poro[i] : 1, CELLA_MITI = MITI, CELLA_FILO = FILO_.s, CELLA_SCALA = [DNA0 + 6.6 - 57, PASSO * 2, GRADI - 1 >> 1];
semeDi(99, () => [celM, orlM, petM, rosM, forM, catM, graM, corM, cupM, nucM, bolM]);
