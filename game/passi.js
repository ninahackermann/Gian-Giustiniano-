// The Jazz course, the steps on the road. While the two of them dance in the sky, the street under the wheels is the floor of a dancing school: on every beat of the song a pair of soles made of light
// is drawn on the stones a little ahead, joined to the one before by a row of dots, and the row swings from one side to the other. Who drives over them dances too: a ring opens under the wheels, like
// the rings under their shoes, the piano climbs one step of the chord of that moment, and eight in a row make the kart leap forward. Who only wants to look at the sky is left in peace: the steps go out.
// Everything is one drawing. What happens (notes, points, the push) is in game.js, PASSI.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp, sstep, scene, SCENE } from './core.js';

const P0 = 60 / 152, AVANTI = 5, N = 12, PUNTI = 4, TOCCA = 2.6, LARGO = 10, LUNGO = 17.5; // a beat; how many beats ahead they light up; how many pairs at once; dots between two; how near is near enough; the square a pair is drawn in (long, like every sign that is read from a car)
export const TRATTI = [{ da: 2106, a: 2560, tinta: 0 }, { da: 2570, a: 2796, tinta: 1 }]; // under the tap number (gold), under the waltz (the colour of the stars)
const passiM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, premultipliedAlpha: true, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, uniforms: { uT: { value: 0 }, uB: { value: 0 } },
  // aS: when it was born, when the wheels touched it (0 not yet), when it was missed (0 not), 0-1 the colour + 2 if it is a dot; aK: how the two feet stand (-1, 1), how many in a row so far
  vertexShader: 'attribute vec4 aS; attribute vec2 aK; varying vec2 vP; varying vec4 vS; varying vec2 vK; varying float vD; void main(){ vP=position.xy*vec2(10.,12.5); vS=aS; vK=aK; vec4 p=modelViewMatrix*instanceMatrix*vec4(position,1.); vD=-p.z; gl_Position=projectionMatrix*p; }',
  fragmentShader: `uniform float uT,uB; varying vec2 vP; varying vec4 vS; varying vec2 vK; varying float vD;
  float ell(vec2 p,vec2 r){ return (length(p/r)-1.)*min(r.x,r.y); }
  float suola(vec2 p,float e){ p.x-=.96*e; p.y-=.42*e*vK.x; float a=.13*e; p=mat2(cos(a),-sin(a),sin(a),cos(a))*p; p.x*=e; float punta=ell(p-vec2(-.03,.86+.10*p.x),vec2(.70-.10*smoothstep(.6,2.2,p.y),1.42)); vec2 q=abs(p-vec2(.02,-1.46))-vec2(.34,.28); float tacco=length(max(q,0.))+min(max(q.x,q.y),0.)-.20; return min(punta,tacco); }
  void main(){ float punto=step(1.5,vS.w), k=vS.w-2.*punto, nato=clamp((uT-vS.x)/.22,0.,1.), preso=vS.y>0.?(uT-vS.y):-1., perso=vS.z>0.?clamp((uT-vS.z)/.45,0.,1.):0., lon=smoothstep(92.,58.,vD), a=0., c=0.;
    vec3 col=mix(vec3(1.,.70,.26),vec3(.62,.74,1.),k); col=mix(col,vec3(1.,.86,.50),clamp(vK.y/8.,0.,1.)*.55);
    if(punto>.5){ float d=ell(vP/vec2(10.,12.5),vec2(.42)); float w=fwidth(d); a=smoothstep(w,-w,d)*(preso>0.?exp(-preso*3.):1.); c=.62*a; a*=.34; }
    else { float d=min(suola(vP,1.),suola(vP,-1.)), w=fwidth(d)+.012, pieno=smoothstep(w,-w,d), bordo=smoothstep(w*1.2+.05,.02,abs(d+.10)), alone=exp(-max(d,0.)*2.4)*step(-.02,d);
      float su=1.+.22*uB, giu=preso>0.?1.5*exp(-preso*3.4):1.; c=(pieno*.40+bordo*.42+alone*.13)*su*giu; a=(pieno*.46+alone*.06)*min(1.,giu);
      if(preso>0.&&preso<.95){ float e=preso/.95, r=length(vP*vec2(1.,.86)), q=.8+4.0*sqrt(e), z=1.-e, x=(r-q)/.20, y=(r-q*.62)/.22; c+=(exp(-x*x)*.62+exp(-y*y)*.24+.22*exp(-r*r*.5)*z)*z*z; } }
    float v=nato*(1.-perso)*lon; if(c*v<.004) discard; gl_FragColor=vec4(col*c,a)*v; /* (the colours are already those of the screen: light is laid over the picture as it is) */ }` }); passiM.name = 'passi';
let G = null, S, K, X = null; const M = new THREE.Matrix4(), O = new THREE.Vector3(), A = new THREE.Vector3(), B = new THREE.Vector3(), C = new THREE.Vector3(), tp = {}, QUANTI = N * (1 + PUNTI);
export function passiVia() { if (!G) return; G.removeFromParent(); G.geometry.dispose(); G.dispose(); G = X = null; }
function crea() { const g = new THREE.PlaneGeometry(1, 1), at = n => { const a = new THREE.InstancedBufferAttribute(new Float32Array(QUANTI * n), n); a.setUsage(THREE.DynamicDrawUsage); return a; }; g.attributes.position.needsUpdate = true; /* (vista.js leaves it alone) */ g.setAttribute('aS', S = at(4)); g.setAttribute('aK', K = at(2)); for (let i = 0; i < QUANTI; i++) S.setX(i, 1e6);
  G = new THREE.InstancedMesh(g, passiM, QUANTI); G.instanceMatrix.setUsage(THREE.DynamicDrawUsage); G.frustumCulled = false; G.renderOrder = 2; G.userData = { keep: true, vivo: true, mia: 1 }; G.name = 'passi'; for (let i = 0; i < QUANTI; i++) G.setMatrixAt(i, M.makeScale(0, 0, 0)); scene.add(G); SCENE.scopri?.(TRATTI[0].da, G);
  X = { L: [], j: 0, tr: null, i: 0, n0: null, serie: 0, presi: 0, detto: false, prima: 0 }; }
// lays one of the squares on the road: s, u, how wide, how long
function posa(i, s, u, w, l) { const p = worldAt(s, u, O), dy = (roadY(s + 4) - roadY(s - 4)) / 8; pathAt(s, tp); A.set(-Math.cos(tp.h), 0, Math.sin(tp.h)); B.set(Math.sin(tp.h), dy, Math.cos(tp.h)).normalize(); C.crossVectors(A, B); M.makeBasis(A, B, C).scale(A.set(w, l, 1)).setPosition(p.x, roadY(s) + 0.05, p.z); G.setMatrixAt(i, M); }
// where the i-th one is, across the road: it starts from under the wheels, and the swings are slow (a whole one in six seconds: a finger that sways one centimetre) and get a little wider
const dove = i => { const t = X.tr, a = lerp(2.0, t.tinta ? 2.8 : 3.8, sstep(4, 20, i)); return clamp(X.verso * a * Math.sin(i * Math.PI * 2 / X.giro) + X.u0 * Math.exp(-i / 3), -6.2, 6.2); };
export function passiTick(dt, T, st, corre, fai) {
  const s = st.s; if (!corre || s < TRATTI[0].da - 420 || s > TRATTI[1].a + 60) { if (G) passiVia(); return; } if (!G) crea();
  const b = fai.battito?.() ?? T / P0, n = Math.floor(b), P = P0 * (fai.battito?.() == null ? 1 : fai.passo()), e = b - n; passiM.uniforms.uT.value = T; passiM.uniforms.uB.value = Math.exp(-e * 4.5);
  const tr = TRATTI.find(t => s > t.da && s < t.a) || null; if (tr !== X.tr) { X.tr = tr; X.i = 0; X.L.length = 0; X.verso = Math.random() < 0.5 ? 1 : -1; X.giro = 14 + 3 * Math.random(); X.u0 = clamp(st.u, -4, 4); X.n = n; }
  // on every beat one more lights up
  if (tr && n !== X.n) { X.n = n; const z = X.L[X.L.length - 1], q = Math.max(s + Math.max(st.v, 24) * P * (AVANTI - e), z ? z.s + 8 : 0);
    if (q < tr.a) { const j = X.j = (X.j + 1) % N, o = { s: q, u: dove(X.i), j, k: X.i, fatto: false }; posa(j, o.s, o.u, LARGO, LUNGO); S.setXYZW(j, T, 0, 0, tr.tinta); K.setXY(j, X.i % 2 ? 1 : -1, X.serie);
      for (let d = 0; d < PUNTI; d++) { const c = N + j * PUNTI + d, f = (d + 1) / (PUNTI + 1); if (z && q - z.s < 40) { const m = 2.6 / (q - z.s), g = lerp(m, 1 - m, f); posa(c, lerp(z.s, q, g), lerp(z.u, o.u, g * g * (3 - 2 * g)), 0.62, 1.15); S.setXYZW(c, T, 0, 0, tr.tinta + 2); } else S.setX(c, 1e6); }
      X.L.push(o); X.i++; if (X.L.length > N) X.L.shift(); if (!X.detto && X.i > 4) { X.detto = true; fai.scritta('Segui i passi!', '#ffcf5a', 1500); } } }
  // the wheels
  for (const o of X.L) { if (o.fatto || s < o.s) continue; o.fatto = true; const si = Math.abs(st.u - o.u) < TOCCA && !st.fly && !st.glide && !(st.hopY > 0.9) && !(st.spin > 0) && s - o.s < 12;
    if (si) { X.serie++; X.presi++; S.setY(o.j, T); fai.preso(X.serie, (Math.ceil(b * 3 - 0.15) / 3 - b) * P0, tr ? tr.tinta : 0); if (X.serie % 8 === 0) fai.frase(X.serie / 8); } else { X.serie = 0; S.setZ(o.j, T); }
    for (const q of X.L) if (!q.fatto) K.setY(q.j, X.serie); for (let d = 0; d < PUNTI; d++) { const c = N + o.j * PUNTI + d; if (S.getX(c) < 1e5) S.setZ(c, T); } }
  G.instanceMatrix.needsUpdate = S.needsUpdate = K.needsUpdate = true; }
export const passiStato = () => X && { serie: X.serie, presi: X.presi, i: X.i, L: X.L.map(o => ({ s: o.s, u: o.u, fatto: o.fatto })) }; // (for the tests)
