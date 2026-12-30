// The great view of the coast course: up on the headland the road ends at a cliff, and below there is another country, pale dunes and old lava
// between two seas, with more than a hundred hot-air balloons in the sky. The kart opens its wings and goes down among them; a few float right on
// its way, and the glider bounces on their crowns. Everything is drawn in code: one balloon, many colours and patterns painted by the graphics card.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, heightAt, rng, lerp, clamp, sstep, isMobile, GFX, scene, dirupo, dune, colata, shoreU, vnoise, PX, PZ, DS, ensure, THEME, GIRO } from './core.js';
import { timeU, M4, inst, basalt, ashStone, plainMat, merge } from './strade.js'; import { Set2, foam, QN } from './paesaggi.js'; import { tuftG, tuftMat } from './alberi.js';
import { luceNubi } from './nubi.js';
import { SCENE } from './core.js';

const PI = Math.PI, V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), LOW = GFX === 'risparmio', K = h => new THREE.Color(h);
// ---------- one balloon, one metre wide: the envelope, the basket on its ropes, two people, the flame; and a crest, only for the cockatiels ----------
const PRO = [[0, 0.105], [0.07, 0.165], [0.16, 0.245], [0.27, 0.335], [0.39, 0.415], [0.51, 0.470], [0.62, 0.497], [0.72, 0.495], [0.81, 0.460], [0.885, 0.395], [0.945, 0.295], [0.985, 0.165], [1, 0.0]], ALT = 1.10; // how far up, how wide
const palla = SG => { const p = [], n = [], a = [], ix = [], add = (P, N, A, F) => { const o = p.length / 3; for (const q of P) p.push(...q); for (const q of N) n.push(...q); for (const q of A) a.push(...q); for (const q of F) ix.push(o + q); };
  { const P = [], N = [], A = [], F = [], R = PRO.length; PRO.forEach(([v, r], j) => { const q = PRO[Math.max(0, j - 1)], w = PRO[Math.min(R - 1, j + 1)], dy = (w[0] - q[0]) * ALT, dr = w[1] - q[1], l = Math.hypot(dy, dr) || 1; for (let i = 0; i <= SG; i++) { const t = i / SG * 2 * PI, c = Math.sin(t), s = -Math.cos(t); P.push([c * r, v * ALT, s * r]); N.push(j === R - 1 ? [0, 1, 0] : [c * dy / l, -dr / l, s * dy / l]); A.push([i / SG, v]); } });
    for (let j = 0; j < R - 1; j++) for (let i = 0; i < SG; i++) { const b = j * (SG + 1) + i, c = b + SG + 1; F.push(b, c, b + 1); if (j < R - 2) F.push(b + 1, c, c + 1); } add(P, N, A, F); }
  const box = (x, y, z, w, h, d, k) => { const g = new THREE.BoxGeometry(w, h, d), P = g.attributes.position, N = g.attributes.normal, o = p.length / 3; for (let i = 0; i < P.count; i++) { p.push(P.getX(i) + x, P.getY(i) + y, P.getZ(i) + z); n.push(N.getX(i), N.getY(i), N.getZ(i)); a.push(P.getY(i) / h + 0.5, k); } for (const q of g.index.array) ix.push(o + q); };
  box(0, -0.155, 0, 0.095, 0.075, 0.095, -1); for (const [x, z] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { const o = p.length / 3, b = 0.044, t = 0.078, w = 0.0032; for (const [X, Y, Z] of [[x * b - w, -0.12, z * b], [x * b + w, -0.12, z * b], [x * t + w, 0.012, z * t], [x * t - w, 0.012, z * t]]) { p.push(X, Y, Z); n.push(0, 0, z); a.push(0, -2); } ix.push(o, o + 1, o + 2, o, o + 2, o + 3, o + 2, o + 1, o, o + 3, o + 2, o); }
  for (const [x, z, k] of [[-0.02, 0.012, -5], [0.022, -0.012, -6]]) { const g = new THREE.IcosahedronGeometry(0.0165, 0), P = g.attributes.position, o = p.length / 3; for (let i = 0; i < P.count; i++) { p.push(P.getX(i) + x, P.getY(i) - 0.092, P.getZ(i) + z); n.push(P.getX(i) * 60, P.getY(i) * 60, P.getZ(i) * 60); a.push(P.getY(i) * 60, k); ix.push(o + i); } }
  for (const [x, z] of [[1, 0], [0, 1]]) { const o = p.length / 3; for (const [q, y] of [[-0.022, -0.06], [0.022, -0.06], [0.014, 0.03], [0, 0.075], [-0.014, 0.03]]) { p.push(x * q, y, z * q); n.push(z, 0, x); a.push((y + 0.06) / 0.135, -3); } ix.push(o, o + 1, o + 2, o, o + 2, o + 3, o, o + 3, o + 4, o + 2, o + 1, o, o + 3, o + 2, o, o + 4, o + 3, o); }
  for (let i = 0; i < 5; i++) { const o = p.length / 3, l = [0.20, 0.30, 0.35, 0.30, 0.22][i], z0 = -0.13 + i * 0.055, inc = 0.15 + i * 0.16; for (const [q, t] of [[-1, 0], [1, 0], [0.8, 0.55], [0, 1], [-0.8, 0.55]]) { p.push(q * 0.034, ALT * 0.965 + t * l * Math.cos(inc), z0 + t * l * Math.sin(inc) + 0.07 * t * t); n.push(0, 0.5, -0.8); a.push(t, -4); } ix.push(o, o + 1, o + 2, o, o + 2, o + 3, o, o + 3, o + 4, o + 2, o + 1, o, o + 3, o + 2, o, o + 4, o + 3, o); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('aV', new THREE.Float32BufferAttribute(a, 2)); g.setIndex(ix); return g; };
// the cloth: pattern, puffed gores with their seams, the sun that shines through it, the burner that lights it from inside now and then
const telo = new THREE.MeshStandardMaterial({ roughness: 0.62, metalness: 0, envMapIntensity: 0.7 }); const soleU = { value: V3(0.4, 0.7, 0.5) };
telo.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.uniforms.uL = soleU; sh.uniforms.uS = luceNubi.uS;
  sh.vertexShader = 'uniform float uT; attribute vec2 aV; attribute vec3 c1,c2,c3; attribute vec4 aP; attribute float aF; varying vec2 vV; varying vec3 k1,k2,k3,vTa,vNw; varying vec4 vP; varying float vFl;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
    vV=aV; k1=c1; k2=c2; k3=c3; vP=aP; float f_=aP.y; vFl=max(smoothstep(.955,.995,sin(uT*.42+f_*41.)),(1.-smoothstep(.15,1.3,uT-aF))*step(0.,uT-aF));
    if(aV.y<-3.5&&aV.y>-4.5&&aP.x!=6.) transformed=vec3(0.,.9,0.); if(aV.y<-2.5&&aV.y>-3.5) transformed=vec3(0.,-.05,0.)+(transformed-vec3(0.,-.05,0.))*vFl*(.85+.3*sin(uT*31.+f_*9.));
    vTa=(modelViewMatrix*instanceMatrix*vec4(cos(aV.x*6.2832),0.,sin(aV.x*6.2832),0.)).xyz; vNw=mat3(modelMatrix)*mat3(instanceMatrix)*normal;`)
   .replace('#include <project_vertex>', 'vec4 mvPosition=instanceMatrix*vec4(transformed,1.); mvPosition.xyz+=aP.w*vec3(sin(uT*.11+f_*6.3)*2.6,sin(uT*.23+f_*11.)*1.7,cos(uT*.09+f_*5.1)*2.6); mvPosition=modelViewMatrix*mvPosition; gl_Position=projectionMatrix*mvPosition;');
  sh.fragmentShader = `uniform vec3 uL,uS; varying vec2 vV; varying vec3 k1,k2,k3,vTa,vNw; varying vec4 vP; varying float vFl;
   const vec3 IRI[6]=vec3[6](vec3(.70,.045,.035),vec3(.86,.24,.02),vec3(.90,.56,.03),vec3(.07,.36,.10),vec3(.03,.18,.52),vec3(.24,.06,.36));
   float bo(float x){ float w=max(fwidth(x),1e-4)*.75; return smoothstep(-w,w,x); } float ro(float d,float r){ float w=max(fwidth(d),1e-4)*.8; return smoothstep(r+w,r-w,d); }
   float al(float x){ float t=fract(x)-.5; float w=min(max(fwidth(x),1e-4)*.75,.5), k=smoothstep(-w,w,t)-smoothstep(.5-w,.5+w,abs(t))*sign(t)*.5; return mix(clamp(k,0.,1.),.5,smoothstep(.35,.9,fwidth(x))); } // stripes with soft edges that melt to a mean far away
   vec3 disegno(float a,float v,float n){ float t=vP.x, g=a*n; vec3 c=k1;
     if(t<.5) c=mix(k1,k2,al(g*.5));
     else if(t<1.5) c=IRI[int(mod(floor(g+.0001),6.))];
     else if(t<2.5){ float q=v*8.+abs(fract(g*.5)*2.-1.)*1.25; c=mix(k1,k2,al(q*.5)); c=mix(c,k3,al(q*.25+.125)*.0+step(.75,fract(q*.25))*(1.-smoothstep(.3,.8,fwidth(q)))); }
     else if(t<3.5) c=mix(mix(k1,k2,al(v*3.5+a*4.)),k3,al(v*3.5+a*4.+.25)*step(.5,fract(v*3.5+a*4.+.25))*.0);
     else if(t<4.5){ float q=al(g*.5), w=al(v*6.); c=mix(k1,k2,q+w-2.*q*w); }
     else if(t<5.5){ float b=bo(v-.40)*bo(.70-v), d=abs(fract(g*.5)*2.-1.)+abs((v-.55)/.15); c=mix(k1,k2,b); c=mix(c,k3,b*bo(.92-d)); c=mix(c,k3,bo(v-.385)*bo(.40-v)+bo(v-.70)*bo(.715-v)); c=mix(c,k2,bo(v-.90)); }
     else if(t<6.5){ float x=sin((a-.5)*6.2832), fr=step(cos((a-.5)*6.2832),1.)*step(.0,cos((a-.5)*6.2832)); vec2 q=vec2(x,(v-.60)*2.1); c=mix(vec3(.62,.62,.60),vec3(.93,.66,.07),bo(v-.30-.05*cos((a-.5)*6.2832))); // a yellow face, orange cheeks, grey below
       if(fr>.5){ c=mix(c,vec3(.86,.17,.02),ro(length((vec2(abs(q.x),q.y)-vec2(.56,-.10))*vec2(1.15,1.)),.185)); vec2 e=vec2(abs(q.x),q.y)-vec2(.36,.17); c=mix(c,vec3(.012),ro(length(e),.098)); c=mix(c,vec3(1.),ro(length(e-vec2(-.028*sign(q.x),.034)),.030));
         float b=length((q-vec2(0.,-.03+.10*q.x*q.x))*vec2(1.,.82)); c=mix(c,vec3(.36,.30,.25),ro(b,.118)); c=mix(c,vec3(.10,.08,.07),ro(length((abs(q-vec2(0.,.045))-vec2(.040,0.))),.016)); } }
     else { float r=1.-v; c=mix(k1,k2,al(g*.5)); c=mix(c,vec3(.93,.90,.84),bo(v-.80)); c=mix(c,vec3(.70,.045,.035),bo(v-.885)); c=mix(c,vec3(.93,.90,.84),bo(v-.945)); c=mix(c,vec3(.90,.56,.03),bo(v-.982)); } // the ones to bounce on: a target on the crown
     return c; }\n` + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
   float ve=vV.y, go=vP.z, gg=vV.x*go, det=1.-smoothstep(.22,.6,fwidth(gg)); vec3 lum=vec3(0.);
   if(ve>=-.5){ vec3 c=disegno(vV.x,clamp(ve,0.,1.),go); float cu=abs(fract(gg)-.5); c*=1.-.28*smoothstep(.44,.5,cu)*det; float an=abs(fract(ve*9.)-.5); c*=1.-.10*smoothstep(.46,.5,an)*det; c=mix(c,vec3(.05,.045,.05),step(ve,.045)*.8); diffuseColor.rgb=c;
     vec3 nw=normalize(vNw); lum=c*uS*(.05+.34*pow(max(0.,dot(-nw,uL)*.6+.4),1.5)); lum+=c*vec3(1.5,.70,.26)*vFl*(smoothstep(.85,.05,ve)*1.1+.12); if(!gl_FrontFacing) lum+=c*.10+vec3(1.2,.5,.12)*vFl*.6; }
   else if(ve>-1.5){ float w=sin(vV.x*46.)*sin(vNw.x*3.+vV.x*9.+1.); diffuseColor.rgb=mix(vec3(.24,.13,.06),vec3(.36,.21,.10),.5+.5*w)*(vV.x>.90?.55:1.); }
   else if(ve>-2.5) diffuseColor.rgb=vec3(.07,.065,.06);
   else if(ve>-3.5){ diffuseColor.rgb=vec3(0.); lum=mix(vec3(.5,.8,2.2),vec3(2.6,1.2,.32),smoothstep(0.,.35,vV.x)); }
   else if(ve>-4.5) diffuseColor.rgb=mix(vec3(.90,.60,.05),vec3(.97,.80,.24),vV.x);
   else diffuseColor.rgb=vV.x>.35?vec3(.09,.05,.03):ve>-5.5?vec3(.72,.42,.30):vec3(.58,.33,.22);`)
   .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n if(ve>=-.5) normal=normalize(normal+normalize(vTa)*sin(gg*6.2832)*.30*det*(gl_FrontFacing?1.:-1.));')
   .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=lum;'); };
telo.customProgramCacheKey = () => 'mongolfiere'; telo.side = THREE.DoubleSide;
// ---------- where they are ----------
const TINTE = [[0xd23a2c, 0xf6efe0, 0xf2b632], [0x2a5fb4, 0xf6efe0, 0xe8452f], [0xf08a22, 0xf7d648, 0xd2382c], [0x1f9a9c, 0xf6efe0, 0xf2a32c], [0x6f46a6, 0xf0a2c0, 0xf7d648], [0x3a9a55, 0xf7e06a, 0xf6efe0], [0xe4608e, 0xf6efe0, 0x6f46a6], [0x22335e, 0xf2b632, 0xe8452f], [0xf2b632, 0xd2382c, 0x22335e], [0x4fb3dc, 0xf6efe0, 0xf08a22], [0xb42f52, 0xf08a22, 0xf7d648], [0xf6efe0, 0xd2382c, 0x2a5fb4]].map(L => L.map(K));
let camp = null; const bersagli = [], BER = [[74, -5.4, 3.2], [116, 5.2, 5.2], [158, -3.4, 3.4], [200, 6.0, 5.0], [242, -5.6, 3.2], [280, 1.2, 2.7]]; // metres after the edge, side, how high over the line of the flight
export const strisceVolo = () => { const D = dirupo(), o = []; BER.forEach(([d, u, h], i) => { const n = BER[i + 1]; if (n) for (const k of [0.40, 0.58, 0.76]) o.push([D[0] + lerp(d, n[0], k), lerp(u, n[1], sstep(0.05, 0.85, k)), lerp(h, n[2], k) + 1.2 + 3.4 * 4 * k * (1 - k) * 0.9]); }); return o; };
const MZ = new THREE.Matrix4(), dove = V3();
function crea() { const D = dirupo(), N = LOW ? 70 : isMobile ? 124 : 170, r = rng(4242), via = []; ensure(1120); for (let i = 480; i < 1110; i += 2) via.push([PX[i], PZ[i], roadY(i * DS), i * DS]);
  const L = []; for (const [ds, u, h] of BER) { const s = D[0] + ds, w = worldAt(s, u), R = 15.5; L.push({ x: w.x, y: roadY(s) + h - R * ALT, z: w.z, R, f: 0, giu: 0, t: 7, s, u, h, ry: pathAt(s, {}).h + PI }); bersagli.push({ i: L.length - 1, s, u, h, R, t: -9 }); }
  const libero = (x, y, z, R) => { for (const [px, pz, py, s] of via) { const d = Math.hypot(x - px, z - pz); if (d < R * 0.5 + 21 && y - R * 0.2 < py + 26 && y + R * 1.12 > py - (s > D[0] && s < D[1] ? 9 : 40)) return false; } for (const q of L) if (Math.hypot(x - q.x, z - q.z, (y - q.y) * 0.8) < (R + q.R) * 0.72) return false; return true; };
  // three skies: in front of the cliff, over the sea to the left while one climbs, over the lagoon after the landing
  const campi = [[pathAt(D[0] + 30, {}), 176, 0.40, 46, 1050, 0.62], [pathAt(D[0] - 290, {}), 214, 0.36, 170, 980, 0.21], [pathAt(D[1] + 130, {}), 117, 0.42, 130, 900, 0.17]];
  for (const [A, gr, ap, da, a, q] of campi) { const n = Math.round((N - BER.length) * q), h = gr * PI / 180; let k = 0; for (let t = 0; t < n * 60 && k < n; t++) { const d = da + (a - da) * Math.pow(r(), 0.86), l = (r() - 0.5) * 2 * (16 + d * ap), R = 13.5 + r() * 7.5, x = A.x + Math.sin(h) * d + Math.cos(h) * l, z = A.z + Math.cos(h) * d - Math.sin(h) * l, y = 16 + Math.pow(r(), 1.15) * (104 + d * 0.27); if (!libero(x, y, z, R)) continue; const sc = r(); L.push({ x, y, z, R, f: r(), giu: 1, t: sc < 0.07 ? 6 : [0, 0, 1, 1, 2, 2, 3, 4, 5, 5][(r() * 10) | 0], ry: Math.atan2(A.x - x, A.z - z) + (r() - 0.5) * 0.7 }); k++; } }
  // the ones on the way are seen from very near: finer
  const G = new THREE.Group(); G.L = L; G.name = 'mongolfiere'; G.add(branco(L.slice(0, BER.length), 44, r, true), branco(L.slice(BER.length), LOW ? 14 : isMobile ? 16 : 22, r, false)); G.vicine = G.children[0]; scene.add(G); return G; }
function branco(L, SG, r, mia) { const base = palla(SG), g = new THREE.InstancedBufferGeometry(); for (const k in base.attributes) g.setAttribute(k, base.attributes[k]); g.setIndex(base.index); const n = L.length, c = [0, 1, 2].map(() => new Float32Array(n * 3)), P = new Float32Array(n * 4), F = new Float32Array(n).fill(-99), m = new THREE.InstancedMesh(g, telo, n); g.instanceCount = n;
  L.forEach((q, i) => { const T = TINTE[mia ? [0, 1, 3, 4, 6, 10][i] : (r() * TINTE.length) | 0], o = r() < 0.5 ? [0, 1, 2] : [0, 2, 1]; o.forEach((k, j) => T[k].toArray(c[j], i * 3)); P.set([q.t, mia ? i * 0.17 : q.f, q.t === 1 ? 24 : q.t === 4 ? 20 : q.t === 2 || q.t === 5 ? 16 : [16, 20, 24][(r() * 3) | 0], q.giu], i * 4); q.m = M4(q.x, q.y, q.z, 0, q.ry + PI, 0, q.R, q.R, q.R); m.setMatrixAt(i, q.m); });
  c.forEach((a, j) => g.setAttribute('c' + (j + 1), new THREE.InstancedBufferAttribute(a, 3))); g.setAttribute('aP', new THREE.InstancedBufferAttribute(P, 4)); g.setAttribute('aF', new THREE.InstancedBufferAttribute(F, 1)); m.frustumCulled = false; m.castShadow = false; m.receiveShadow = false; return m; }
// ---------- every frame. The glider against the balloons on its way: it lands on the crown, the cloth gives and throws it up again ----------
export function mongolfiereTick(dt, T, st, attivo, sole, suoni) {
  const D = attivo && dirupo(), qui = D && st.s > D[0] - 760 && st.s < D[1] + 480; if (!qui) { if (camp) { camp.visible = false; if (!D) { scene.remove(camp); for (const m of camp.children) { m.geometry.dispose(); m.dispose(); } camp = null; bersagli.length = 0; } } return; }
  if (!camp) { camp = crea(); SCENE.scopri(D[0], camp); } camp.visible = true; soleU.value.copy(sole);
  for (const b of bersagli) { const e = T - b.t, q = camp.L[b.i]; if (e < 3 || b.mosso) { const k = e < 3 ? Math.exp(-e * 2.1) * Math.sin(e * 8.5 + 0.0) : 0, y = 1 - 0.17 * k; MZ.compose(dove.set(q.x, q.y - 2.2 * k, q.z), new THREE.Quaternion().setFromAxisAngle(V3(0, 1, 0), q.ry + PI), V3(q.R * (1 + 0.075 * k), q.R * y, q.R * (1 + 0.075 * k))); camp.vicine.setMatrixAt(b.i, MZ); camp.vicine.instanceMatrix.needsUpdate = true; b.mosso = e < 3; }
    if (!st.glide || e < 1.4 || st.hopV > 3) continue; const ds = st.s - b.s, du = st.u - b.u, d = Math.hypot(ds, du), r = b.R * 0.49; if (d > r * 0.86) continue; const cima = b.h - r * 0.9 * (1 - Math.sqrt(1 - (d / r) ** 2)); // the crown is almost a ball
    if (st.hopY < cima + 0.35) { b.t = T; const centro = d < 2.6; st.hopY = Math.max(st.hopY, cima); st.hopV = centro ? 14.5 : 12.5; st.glideUp = false; st.flare = 0; { const F = camp.vicine.geometry.attributes.aF; F.setX(b.i, T); F.needsUpdate = true; } suoni.rimbalzo(centro); } } }
// for the rivals: how high over the line of the flight they keep, each in its own way
export function voloBot(s, k) { const D = dirupo(); if (!D) return 0; const d = (s - D[0] + 10) / (D[1] - D[0] + 34); return d > 0 && d < 1 ? sstep(0, 0.05, d) * sstep(1, 0.86, d) * (6.2 + [2.2, -1.4, 3.4, 0.4][k % 4] + 1.5 * Math.sin(s * 0.03 + k * 2)) : 0; }
// ---------- the country of the dunes ----------
const erbaM = tuftMat.clone(); erbaM.map = tuftMat.map; erbaM.color = new THREE.Color().setRGB(2.3, 1.85, 1.05); erbaM.onBeforeCompile = tuftMat.onBeforeCompile; erbaM.customProgramCacheKey = tuftMat.customProgramCacheKey;
const lavaG = [0, 1].map(k => { const g = basalt[k].clone(); return g; });
// a wind sock and the rail at the edge of the cliff
const manica = (() => { const L = [[new THREE.CylinderGeometry(0.07, 0.10, 6.4, 8), M4(0, 3.2, 0), 0xe9e4da]]; for (let i = 0; i < 5; i++) L.push([new THREE.CylinderGeometry(0.40 - i * 0.055, 0.34 - i * 0.055, 0.62, 10, 1, true).rotateZ(PI / 2), M4(0.42 + i * 0.60, 6.1 - i * i * 0.035, 0, 0, 0, -0.03 - i * 0.05), i % 2 ? 0xf6f0e4 : 0xe0542a]); return merge(L); })();
const palo = merge([[new THREE.CylinderGeometry(0.09, 0.11, 1.5, 7), M4(0, 0.6, 0), 0x8a6a46], [new THREE.SphereGeometry(0.13, 8, 6), M4(0, 1.36, 0), 0x9a7a52]]);
const cordaG = new THREE.CylinderGeometry(0.035, 0.035, 1, 5).rotateX(PI / 2), cordaM = new THREE.MeshStandardMaterial({ color: 0xcdb78c, roughness: 0.9 }), telaM = plainMat.clone(); telaM.side = THREE.DoubleSide;
export const inDune = ci => { const D = dirupo(); return !!D && ci * 160 >= D[0] - 20 && ci * 160 + 160 <= D[1] + 220; };
export function* duneChunk(ci, grp, foamMat) { const D = dirupo(), S = new Set2(grp, ci * 5077 + 3), r = S.r, S0 = ci * 160, i0 = ci * 40, giu = Math.max(S0, D[0] + 12), t = {};
  foam(grp, Math.max(i0, Math.ceil((D[0] + 12) / DS)), i0 + 40, 1, foamMat);
  // the edge: rocks, a rope between wooden posts, two wind socks beside the ramp
  if (S0 <= D[0] && S0 + 160 > D[0]) { const P = [], C = [], W = []; for (const sd of [-1, 1]) { let a = null; for (let u = 17; u < 66; u += 4) { const p = worldAt(D[0] - 3 + Math.sin(u) * 0.8, sd * u), y = heightAt(D[0] - 3, sd * u); P.push(M4(p.x, y, p.z)); if (a) { const m = p.clone().setY(y + 1.15), l = m.distanceTo(a); C.push(new THREE.Matrix4().compose(m.clone().add(a).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(V3(0, 0, 1), m.clone().sub(a).normalize()), V3(1, 1, l))); } a = p.clone().setY(y + 1.15); }
      const q = worldAt(D[0] - 6, sd * 15.8); pathAt(D[0], t); W.push(M4(q.x, roadY(D[0] - 6) - 0.1, q.z, 0, t.h + (sd > 0 ? 0.5 : 2.4), 0)); for (let i = 0; i < 14; i++) S.put([['ed' + i % 2, ashStone[i % 2]]], D[0] - 1.5 + r() * 2, sd * (17 + i * 3.4 + r() * 2), 0.8 + r() * 1.5, 0.6 + r() * 0.9, -0.4); }
    grp.add(inst(palo, plainMat, P), inst(cordaG, cordaM, C)); const w = inst(manica, telaM, W); w.castShadow = !isMobile; grp.add(w); }
  yield;
  for (let i = 0; i < 150 * QN; i++) { const s = giu + r() * (S0 + 160 - giu), u = (r() < 0.5 ? -1 : 1) * (17.5 + Math.pow(r(), 1.5) * 84), p = worldAt(s, u), k = colata(p.x, p.z); if (heightAt(s, u) < 0.3 || s < D[1] + 6 && Math.abs(u) < 26) continue; if (k > 0.35) { const z = r(); S.put(z < 0.72 ? [['la' + i % 2, ashStone[i % 2]]] : [['lb' + i % 2, lavaG[i % 2]]], s, u, z < 0.72 ? 0.7 + r() * r() * 3.4 : 0.35 + r() * 0.5, z < 0.72 ? 0.5 + r() * 1.7 : 0.3 + r() * 0.45, -0.35); } else if (r() < 0.45) continue; else if (r() < 0.8) for (let j = 0; j < 3; j++) S.put([['er', tuftG, erbaM, false]], s + (r() - 0.5) * 2.4, u + Math.sign(u) * r() * 2.4, 0.9 + r() * 0.7, 0.9 + r() * 1.1, -0.06); else S.plant('v_agave', s, u, 0.8 + r() * 0.7); }
  yield; for (let i = 0; i < 22 * QN; i++) { const s = giu + r() * (S0 + 160 - giu), u = shoreU(s, 1) - 6 + r() * 14; S.put([['la' + i % 2, ashStone[i % 2]]], s, u, 0.6 + r() * r() * 3, 0.5 + r() * 1.3, -0.4); }
  S.flush(); }
