// The drift as one sees it: a wisp of smoke when the tail swings out, a burst and a ring of light on the road at every new colour, and then needles of light that fly off the rear wheels for as long as it lasts.
// It is one single drawing, always there: N little cards in the axes of the kart (so nothing is left behind at forty metres a second), moved by the graphics card from where, when and how fast they were thrown. Here only the throwing is done.
import * as THREE from 'three';
import { GFX, clamp, isMobile, lerp, roadY, scene, worldAt } from './core.js';
import { cartoon } from './modelli.js';
// ---------- stelline.js ----------
// Little stars that fall from the clouds where the dancers dance: they come down like comets, bounce on the road and wait there, turning. Whoever drives
// over them takes them; each is worth three ears of millet and at the end it goes up to the nest with the rest.
// Two draws for all of them: the golden bodies, and the light around them with the tail of those that are still falling.
export const { VALE, stellineVia, stellineSpegni, cade, dona, stellineTick, stellineProva } = (() => {
const VALE = 5; const N = 40, GR = 0.66, V = THREE.Vector3, TAU = Math.PI * 2;
// a soft five-pointed star, plump in the middle
const corpoG = (() => { const p = [], ix = [], S = isMobile ? 20 : 30, C = isMobile ? 3 : 4, R = a => { const k = Math.abs(((a / TAU * 5 % 1) + 1) % 1 - 0.5) * 2; return lerp(0.50, 1, Math.pow(k, 1.25)) * (1 - 0.06 * Math.pow(k, 8)); };
  for (const z of [1, -1]) { const o = p.length / 3; p.push(0, 0, 0.36 * z); for (let c = 1; c <= C; c++) for (let j = 0; j < S; j++) { const a = j / S * TAU, k = c / C, r = R(a) * k; p.push(Math.sin(a) * r, Math.cos(a) * r, z * 0.36 * Math.sqrt(Math.max(0, 1 - Math.pow(k, 2.2)))); }
    const t = (a, b, c) => z > 0 ? ix.push(a, c, b) : ix.push(a, b, c); for (let j = 0; j < S; j++) { const n = (j + 1) % S; t(o, o + 1 + j, o + 1 + n); for (let c = 0; c < C - 1; c++) { const a = o + 1 + c * S; t(a + j, a + S + j, a + S + n); t(a + j, a + S + n, a + n); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); return g; })();
const corpoM = cartoon(new THREE.MeshStandardMaterial({ color: 0xffd640, roughness: 0.28, metalness: 0.15, emissive: 0xffa412, emissiveIntensity: 0.12 }), 0.42, 0.7);
// the light: a glow with four long rays that twinkles (k = 0) and the tail (k = 1), both always turned towards the camera
const luceM = new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 } }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  vertexShader: `attribute vec3 aQ; attribute vec4 aP; attribute vec4 aD; uniform float uT; varying vec2 vU; varying float vK, vA; void main(){ vK=aQ.z; vU=aQ.xy; vec4 m=viewMatrix*vec4(aP.xyz,1.); float z=aP.w; vA=aD.w;
    if(vK<.5) m.xy+=aQ.xy*z*(1.62+.22*sin(uT*7.+aP.x+aP.z)); else { vec2 d=(viewMatrix*vec4(aD.xyz,0.)).xy; float l=length(d); d=l>.001?d/l:vec2(0.,1.); m.xy+=vec2(d.y,-d.x)*aQ.x*z*.62*(1.-.75*max(0.,aQ.y))+d*max(0.,aQ.y)*l; vA*=smoothstep(.05,1.,l); }
    gl_Position=projectionMatrix*m; float w=gl_Position.w,e=max(w-min(6.,w*.45),.5); gl_Position.z=(projectionMatrix[3][2]-projectionMatrix[2][2]*e)/e*w; if(z<=0.) gl_Position=vec4(2.,2.,2.,1.); }`,
  fragmentShader: `varying vec2 vU; varying float vK, vA; void main(){ float a; vec3 c; if(vK<.5){ float r=dot(vU,vU); if(r>1.) discard; float x=exp(-abs(vU.x)*15.)*(1.-abs(vU.y))+exp(-abs(vU.y)*15.)*(1.-abs(vU.x)); a=.07*exp(-r*5.)+.12*x*x*(1.-r); c=mix(vec3(1.,.78,.25),vec3(1.,.97,.85),x*.6); } else { a=(1.-abs(vU.x))*(1.-vU.y)*(1.-vU.y)*.20*step(0.,vU.y); c=mix(vec3(1.,.93,.7),vec3(1.,.55,.25),vU.y); }
    gl_FragColor=vec4(c*a*vA,1.);\n#include <colorspace_fragment>\n}` });
const luceG = () => { const q = [], ix = []; for (const k of [0, 1]) { for (const [x, y] of k ? [[-1, 0], [1, 0], [1, 1], [-1, 1]] : [[-1, -1], [1, -1], [1, 1], [-1, 1]]) q.push(x, y, k); const o = k * 4; ix.push(o, o + 1, o + 2, o, o + 2, o + 3); } const g = new THREE.InstancedBufferGeometry(), b = n => { const a = new THREE.InstancedBufferAttribute(new Float32Array(N * n), n); a.setUsage(THREE.DynamicDrawUsage); return a; };
  g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(24), 3)); g.setAttribute('aQ', new THREE.Float32BufferAttribute(q, 3)); g.setAttribute('aP', b(4)); g.setAttribute('aD', b(4)); g.setIndex(ix); g.instanceCount = N; return g; };
const M4 = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(0, 0, 0, 'YXZ'), Z = new V(), vuoto = new THREE.Matrix4().makeScale(0, 0, 0);

let G = null, L = [], T = 0;
function stellineVia(sc) { if (!G) return; sc.remove(G); G.children[0].dispose(); G.children[1].geometry.dispose(); G = null; L = []; }
const stellineSpegni = () => { for (const o of L) o.on = 0; };
function pronta(sc) { if (G) return; G = new THREE.Group(); const m = new THREE.InstancedMesh(corpoG, corpoM, N), l = new THREE.Mesh(luceG(), luceM); m.frustumCulled = l.frustumCulled = false; m.userData.keep = l.userData.keep = true; m.castShadow = !isMobile; l.renderOrder = 5; for (let i = 0; i < N; i++) m.setMatrixAt(i, vuoto); G.add(m, l); G.visible = false; sc.add(G); L = Array.from({ length: N }, () => ({ on: 0, p: new V(), da: new V(), a: new V(), v: new V() })); }
const libera = () => L.find(o => !o.on) || null;
// one star from the point da down to the road at (s, u); ritardo: seconds before it leaves; aria: it stays in the air at that height and sinks slowly, for who is flying
function cade(sc, da, s, u, ritardo = 0, dura = 0.95, aria = 0) { pronta(sc); const o = libera(); if (!o) return; o.on = 1; o.t = -ritardo; o.dura = dura; o.s = s; o.u = u; o.aria = aria; o.f = Math.random() * 6; o.k = 1; o.via = 0; o.da.copy(da); const w = worldAt(s, u); o.a.set(w.x, roadY(s) + (aria || 1.05), w.z); o.p.copy(da); }
// at the finish: from the kart up into the crown that turns above the nest
function dona(sc, da, centro, i, n) { pronta(sc); const o = libera(); if (!o) return; o.on = 2; o.t = 0; o.da.copy(da); o.a.copy(centro); o.i = i; o.n = n; o.f = i; o.k = 1; o.p.copy(da); }

// chi: { s, u, p: where the kart is, tira: metres from which they fly to it (magnet), presa(p): one has been taken } or null
function stellineTick(dt, chi) {
  if (!G) return; T += dt; const m = G.children[0], l = G.children[1], aP = l.geometry.attributes.aP, aD = l.geometry.attributes.aD; let vive = 0; luceM.uniforms.uT.value = T;
  L.forEach((o, i) => {
    if (!o.on) { if (o.era) { o.era = 0; m.setMatrixAt(i, vuoto); aP.setXYZW(i, 0, 0, 0, 0); } return; } vive++; o.era = 1; o.t += dt; let z = GR, luce = 1, code = 0; o.v.set(0, 0, 0);
    if (o.on === 2) { const k = clamp(o.t / 1.1, 0, 1), a = o.i / o.n * TAU + T * 0.9, R = 3.4; Z.set(o.a.x + Math.cos(a) * R, o.a.y + 0.35 * Math.sin(T * 2.2 + o.i), o.a.z + Math.sin(a) * R); const x = o.p.x, y = o.p.y, w = o.p.z; o.p.lerpVectors(o.da, Z, k * k * (3 - 2 * k)); o.p.y += Math.sin(Math.PI * k) * 4.5; if (k < 1) o.v.set(x - o.p.x, y - o.p.y, w - o.p.z).multiplyScalar(0.16 / Math.max(dt, 0.004)); z = lerp(0.9, 0.7, k); luce = lerp(1, 0.45, k); }
    else if (o.t < 0) { z = 0; luce = 0; }
    else if (o.via) { o.via += dt; o.p.lerp(chi ? Z.copy(chi.p).setY(chi.p.y + 1.2) : o.p, 1 - Math.exp(-dt * 16)); z = GR * Math.max(0, 1 - o.via / 0.24); luce = 0.35; if (o.via > 0.24) { o.on = 0; return; } }
    else { const k = Math.min(1, o.t / o.dura); // the fall: thrown a little up, then faster and faster
      if (k < 1) { const x = lerp(o.da.x, o.a.x, k), w = lerp(o.da.z, o.a.z, k), h = o.a.y + (o.da.y - o.a.y) * (1 - k * k) + 1.6 * Math.sin(Math.PI * k) * (1 - k); o.v.set(o.p.x - x, o.p.y - h, o.p.z - w).multiplyScalar(0.13 / Math.max(dt, 0.004)); if (o.v.length() > 7) o.v.setLength(7); o.p.set(x, h, w); z = GR * Math.min(1, 0.35 + o.t * 2.6); }
      else if (o.aria) { const e = o.t - o.dura; o.p.set(o.a.x + 0.5 * Math.sin(e * 1.7 + o.f), o.a.y - 1.5 * e, o.a.z); if (o.p.y < roadY(o.s) + 1) o.p.y = roadY(o.s) + 1; }
      else { const e = o.t - o.dura, b = e < 0.42 ? 1.5 * Math.sin(Math.PI * e / 0.42) : e < 0.68 ? 0.5 * Math.sin(Math.PI * (e - 0.42) / 0.26) : 0; o.p.copy(o.a); o.p.y += b + 0.12 * Math.sin(T * 3 + o.f); if (!o.toc) { o.toc = 1; } }
      if (chi) { const ds = o.s - chi.s; if (ds < -14) { o.on = 0; return; } const d = o.p.distanceTo(Z.copy(chi.p).setY(chi.p.y + 0.9)); // a wide hand: it is a present
        if (o.t > 0.25 && (o.aria ? d < 3.3 : Math.abs(ds) < 2.5 && Math.abs(o.u - chi.u) < 2.05 && Math.abs(o.p.y - chi.p.y - 1) < 2.6)) { o.via = 0.001; o.toc = 0; chi.presa(o.p); }
        else if (chi.tira && d < chi.tira && k >= 1) { o.via = 0.001; o.toc = 0; chi.presa(o.p); } } }
    E.set(0.18 * Math.sin(T * 1.9 + o.f), T * (o.t > o.dura || o.on === 2 ? 2.4 : 5) + o.f, 0.12 * Math.sin(T * 2.6 + o.f)); m.setMatrixAt(i, M4.compose(o.p, Q.setFromEuler(E), Z.setScalar(Math.max(0.0001, z)))); aP.setXYZW(i, o.p.x, o.p.y, o.p.z, z); aD.setXYZW(i, o.v.x, o.v.y, o.v.z, luce); });
  G.visible = vive > 0; if (vive || G.userData.era) { m.instanceMatrix.needsUpdate = true; aP.needsUpdate = aD.needsUpdate = true; } G.userData.era = vive; }
const stellineProva = () => L.filter(o => o.on).map(o => ({ s: o.s, u: o.u, t: o.t, y: o.p.y, aria: o.aria, via: o.via }));
return { VALE, stellineVia, stellineSpegni, cade, dona, stellineTick, stellineProva }; })();

const N = GFX === 'risparmio' ? 26 : isMobile ? 44 : 64, K = N / 44, AGO = 0, ANELLO = 1, LUME = 2, FUMO = 3, CERCHIO = 4; // needle, ring on the road, glow, smoke, ring of light around the kart
const M = new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 } }, transparent: true, depthWrite: false, premultipliedAlpha: true, side: THREE.DoubleSide,
  vertexShader: `attribute vec2 aQ; attribute vec4 aP, aV, aC; attribute vec2 aS; uniform float uT; varying vec2 vU; varying vec3 vC; varying float vK, vQ;
  void main(){ float t=uT-aP.w, q=t/max(aV.w,.001); vU=aQ; vK=aC.w; vQ=q; vC=aC.rgb; vec3 p=aP.xyz; vec4 m;
    if(t<0.||q>=1.){ gl_Position=vec4(2.,2.,2.,1.); return; }
    if(vK<.5){ vec3 w=aV.xyz; p+=w*t; p.y-=5.*t*t; w.y-=10.*t; if(p.y<.04){ p.y=.04; w.y=0.; } m=modelViewMatrix*vec4(p,1.); vec2 d=(modelViewMatrix*vec4(w,0.)).xy; float l=length(d); d=l>.01?d/l:vec2(0.,1.); float L=aS.y*(.4+.6*min(1.,l/5.))*(1.-.45*q); m.xy+=d*aQ.y*L+vec2(d.y,-d.x)*aQ.x*aS.x*(1.-.5*q); }
    else if(vK<1.5){ float e=1.-(1.-q)*(1.-q); p.xz+=aQ*mix(.5,aS.x,e); m=modelViewMatrix*vec4(p,1.); }
    else { p+=aV.xyz*t*(1.-.35*q); m=modelViewMatrix*vec4(p,1.); m.xy+=aQ*aS.x*(vK>3.5?1.-.5*(1.-q)*(1.-q)*(1.-q)*(1.-q):vK>2.5?.45+1.05*sqrt(q):1.); }
    gl_Position=projectionMatrix*m; }`,
  fragmentShader: `varying vec2 vU; varying vec3 vC; varying float vK, vQ;
  void main(){ float s=1.-vQ;
    if(vK<.5){ float h=.5+.5*vU.y, b=mix(.16,1.,h)*(1.-smoothstep(.72,1.,h)*.999), x=1.-abs(vU.x)/max(b,.001); if(x<=0.) discard; float a=smoothstep(0.,.35,x)*smoothstep(0.,.25,h)*min(1.,s*2.2), w=smoothstep(.35,.95,x)*(.35+.65*h); gl_FragColor=vec4(mix(vC,vec3(1.),w*.8)*a,a*.9); }
    else if(vK<1.5){ float r=length(vU), a=smoothstep(.60,.88,r)*smoothstep(1.,.92,r)*s*sqrt(s); if(a<=.002) discard; gl_FragColor=vec4(mix(vC,vec3(1.),.45*smoothstep(.8,.9,r))*a,a*.45); }
    else if(vK>3.5){ float r=length(vU), a=smoothstep(.80,.93,r)*smoothstep(1.,.955,r)*min(1.,s*1.7); if(a<=.003) discard; vec3 c=mix(vec3(1.),.72+.28*cos(atan(vU.y,vU.x)*2.+vec3(0.,2.1,4.2)+vQ*5.),.75); gl_FragColor=vec4(c*a*.85,a*.3); } // (mother of pearl)
    else { float r=dot(vU,vU); if(r>=1.) discard; if(vK<2.5){ float a=exp(-r*4.5)*(1.-r)*min(1.,s*1.6); gl_FragColor=vec4(mix(vC,vec3(1.),.75*exp(-r*16.))*a*.9,a*.25); } else { float a=(1.-r)*(1.-r)*.34*s*min(1.,vQ*9.)*(.8+.2*sin(vU.x*5.+vC.r*9.)*cos(vU.y*6.)); gl_FragColor=vec4(vec3(.96,.95,.93)*a,a); } } }` });
const A = (n, v = 0) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(N * n).fill(v), n); a.setUsage(THREE.DynamicDrawUsage); return a; }, G = new THREE.InstancedBufferGeometry(), aP = A(4, -99), aV = A(4), aC = A(4), aS = A(2);
G.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(12), 3)); G.attributes.position.version = 1; /* (vista.js: it has no far copy) */ G.setAttribute('aQ', new THREE.Float32BufferAttribute([-1, -1, 1, -1, 1, 1, -1, 1], 2)); G.setIndex([0, 1, 2, 0, 2, 3]); for (const [n, a] of [['aP', aP], ['aV', aV], ['aC', aC], ['aS', aS]]) G.setAttribute(n, a); G.instanceCount = N;
const O = new THREE.Mesh(G, M); O.frustumCulled = false; O.matrixAutoUpdate = false; O.renderOrder = 6; O.userData.keep = true; O.userData.mia = 1; O.visible = false; scene.add(O);
let i = 0, T = 0, resto = 0, fumo = 0, lume = 0, prima = 0, livello = 0, volo = 0; const R = Math.random, C = new THREE.Color(), COL = [0xffe9b8, 0x3fa9ff, 0xff8a1a, 0xc64dff].map(c => { const k = new THREE.Color().setHex(c, THREE.LinearSRGBColorSpace); return [k.r, k.g, k.b]; }); // (the colours go to the screen as they are)
function getta(k, x, y, z, vx, vy, vz, vita, c, largo, lungo = 0) { aP.setXYZW(i, x, y, z, T); aV.setXYZW(i, vx, vy, vz, vita); aC.setXYZW(i, c[0], c[1], c[2], k); aS.setXY(i, largo, lungo); aP.needsUpdate = aV.needsUpdate = aC.needsUpdate = aS.needsUpdate = true; i = (i + 1) % N; }
// a needle from a rear wheel. d, l: where the kart is going and its left, in its own axes; D: the side it faces; f: how hard it is thrown
const ago = (w, d, l, D, c, f = 1, largo = 0.08) => { const b = (4 + 6 * R()) * f, o = (0.8 + 4.2 * R()) * f, a = (R() - 0.35) * 2.2; getta(AGO, w.x + (R() - 0.5) * 0.25, 0.08, w.z - 0.15, -d[0] * b - l[0] * (D * o) + a * l[0], 1.6 + 4.6 * R() * f, -d[1] * b - l[1] * (D * o) + a * l[1], 0.24 + 0.18 * R(), c, largo * (0.7 + 0.7 * R()), (0.36 + 0.34 * R()) * (0.8 + 0.3 * f)); };
// In a jump they go on, a little fewer, and the touch-down throws a handful of them; where the drift waits (attesa: its colour) the light stays at the wheels.
// q: { st, car, ruote: [the two rear wheels], liv: 0..3, attesa: 0..3, colpo: a stroke of the thumb has just ended, fuma: there is a dry road under the wheels, su: the race is on }
export function scintilleTick(dt, tempo, q) {
  T = tempo; M.uniforms.uT.value = T; O.visible = q.su; if (!q.su) { prima = livello = 0; return; } O.matrix.copy(q.car.matrixWorld); O.matrixWorldNeedsUpdate = true;
  const { st, ruote, liv } = q, s = -st.slip, d = [Math.sin(s), Math.cos(s)], l = [Math.cos(s), -Math.sin(s)], D = st.dDir || 1, terra = !st.air && !(st.hopY > 0.35);
  if (st.drift) { if (!prima) { fumo = 0.34; resto = 0; } const suolo = terra ? 1 : 0.16; /* (nothing to rub against up there: only the glow stays at the wheels) */
    if (terra && volo > 0.3) { fumo = 0.26; for (let n = Math.round((liv ? 9 : 5) * K); n--;) ago(ruote[n & 1], d, l, n % 3 ? D : -D, COL[liv], 1.15, 0.09); }
    if (liv > livello) { const z = (ruote[0].z + ruote[1].z) / 2; if (terra) getta(ANELLO, 0, 0.07, z, 0, 0, 0, 0.45, COL[liv], 3.1); getta(LUME, 0, 0.35, z, 0, 0, 0, 0.26, COL[liv], 1.5); for (let n = Math.round(13 * K); n--;) ago(ruote[n & 1], d, l, n % 3 ? D : -D, COL[liv], 1.35, 0.11); }
    if (q.colpo) for (let n = liv ? 3 : 4; n--;) ago(ruote[n & 1], d, l, D, COL[liv], 1, 0.075); // every stroke of the thumb is seen at the wheels
    if (liv) { resto += dt * (26 + 7 * liv) * K * suolo; while (resto >= 1) { resto -= 1; ago(ruote[i & 1], d, l, D, COL[liv], 0.9 + 0.08 * liv, 0.078 + 0.01 * liv); } if ((lume -= dt) <= 0) { lume = 0.1; for (const w of ruote) getta(LUME, w.x, 0.12, w.z - 0.1, 0, 0, 0, 0.17, COL[liv], 0.5 + 0.1 * liv); } }
    if (terra && q.fuma && (fumo > 0 ? R() < dt * 26 * K : R() < dt * 5 * K)) { const w = ruote[R() < 0.5 ? 0 : 1], v = 5 + 5 * R(); getta(FUMO, w.x, 0.3, w.z - 0.3, -d[0] * v - l[0] * D * 1.5, 0.5 + 0.5 * R(), -d[1] * v - l[1] * D * 1.5, 0.45 + 0.2 * R(), [R(), 0, 0], 0.75); } fumo -= dt; }
  else if (q.attesa && (lume -= dt) <= 0) { lume = 0.1; for (const w of ruote) getta(LUME, w.x, 0.12, w.z - 0.1, 0, 0, 0, 0.17, COL[q.attesa], 0.42 + 0.08 * q.attesa); }
  volo = terra ? 0 : volo + dt; prima = st.drift; livello = st.drift ? liv : 0; }
// a trick in the air, or the wings that open: a thin ring of light around the kart, for half a second
export const cerchio = (R_ = 2.3, y = 0.95) => getta(CERCHIO, 0, y, 0, 0, 0, 0, 0.55, COL[0], R_);
// the finger is lifted: what was in the tyres goes off behind the kart
export function scintilleVia(liv, st, ruote) { const s = -st.slip, d = [Math.sin(s), Math.cos(s)], l = [Math.cos(s), -Math.sin(s)]; for (let n = Math.round((10 + 3 * liv) * K); n--;) ago(ruote[n & 1], d, l, n & 2 ? 1 : -1, COL[liv], 1.5, 0.1); getta(ANELLO, 0, 0.07, ruote[0].z, 0, 0, 0, 0.4, COL[liv], 2.6); }
