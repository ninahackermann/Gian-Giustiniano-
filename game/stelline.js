// Little stars that fall from the clouds where the dancers dance: they come down like comets, bounce on the road and wait there, turning. Whoever drives
// over them takes them; each is worth three ears of millet and at the end it goes up to the nest with the rest.
// Two draws for all of them: the golden bodies, and the light around them with the tail of those that are still falling.
import * as THREE from 'three';
import { worldAt, roadY, clamp, lerp, isMobile } from './core.js';
import { cartoon } from './modelli.js';

export const VALE = 5; const N = 40, GR = 0.66, V = THREE.Vector3, TAU = Math.PI * 2;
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
export function stellineVia(sc) { if (!G) return; sc.remove(G); G.children[0].dispose(); G.children[1].geometry.dispose(); G = null; L = []; }
export const stellineSpegni = () => { for (const o of L) o.on = 0; };
function pronta(sc) { if (G) return; G = new THREE.Group(); const m = new THREE.InstancedMesh(corpoG, corpoM, N), l = new THREE.Mesh(luceG(), luceM); m.frustumCulled = l.frustumCulled = false; m.userData.keep = l.userData.keep = true; m.castShadow = !isMobile; l.renderOrder = 5; for (let i = 0; i < N; i++) m.setMatrixAt(i, vuoto); G.add(m, l); G.visible = false; sc.add(G); L = Array.from({ length: N }, () => ({ on: 0, p: new V(), da: new V(), a: new V(), v: new V() })); }
const libera = () => L.find(o => !o.on) || null;
// one star from the point da down to the road at (s, u); ritardo: seconds before it leaves; aria: it stays in the air at that height and sinks slowly, for who is flying
export function cade(sc, da, s, u, ritardo = 0, dura = 0.95, aria = 0) { pronta(sc); const o = libera(); if (!o) return; o.on = 1; o.t = -ritardo; o.dura = dura; o.s = s; o.u = u; o.aria = aria; o.f = Math.random() * 6; o.k = 1; o.via = 0; o.da.copy(da); const w = worldAt(s, u); o.a.set(w.x, roadY(s) + (aria || 1.05), w.z); o.p.copy(da); }
// at the finish: from the kart up into the crown that turns above the nest
export function dona(sc, da, centro, i, n) { pronta(sc); const o = libera(); if (!o) return; o.on = 2; o.t = 0; o.da.copy(da); o.a.copy(centro); o.i = i; o.n = n; o.f = i; o.k = 1; o.p.copy(da); }

// chi: { s, u, p: where the kart is, tira: metres from which they fly to it (magnet), presa(p): one has been taken } or null
export function stellineTick(dt, chi) {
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
export const stellineProva = () => L.filter(o => o.on).map(o => ({ s: o.s, u: o.u, t: o.t, y: o.p.y, aria: o.aria, via: o.via }));
