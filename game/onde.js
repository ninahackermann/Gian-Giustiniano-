// The waves of the island course. They are waves of the sea itself: world.js raises the water with the same shape that is written here (uOa: a point of the
// crest and the way the road goes; uOb: height, where along the crest it is highest, how long the side the kart climbs is, how steep the other side is).
// Two come towards the karts: one climbs them and leaps from the crest, further from where it is highest. The third, near the end, is hollow: one drives inside it.
import * as THREE from 'three';
import { worldAt, pathAt, clamp, lerp, sstep, trackNow, GFX, RUMORE, rumoreU } from './core.js';
import { aggiungi } from './salti_pista.js'; import { sbuffo } from './balene.js'; import { timeU } from './strade.js'; import { luceNubi } from './nubi.js'; import { SCHIUMA } from './geyser.js'; import { semeDi } from './lesto.js';

const ONDE = new Map(), tp = {}, LARGA = 6; let su = 0; // su: where the player is across the road
const cresta = (u, o) => o.k * o.H * (0.56 + 0.44 * Math.exp(-(((u - o.pk) / LARGA) ** 2))); // height along the crest
const nuova = (s0, q) => { let o = ONDE.get(s0); if (!o) ONDE.set(s0, o = { s0, k: 0, ...q }); Object.assign(o, { k: 0, stato: 0, t: 0, s: s0 + 45, sp: 0, pista: trackNow() }); return o; };
aggiungi('onda', 40, function* (grp, items, s0, v) { const o = nuova(s0, { H: 3.9, pk: v * 4.2, F: 11, B: 60 });
  items.push(o.it = { kind: 'ramp', tipo: 'onda', s: o.s - o.F, u: 0, L: o.F, H: 3.2, W: 30, o, get salto() { return 0.72 + 0.42 * Math.exp(-(((su - o.pk) / 4.5) ** 2)); }, prof: (z, T, x = 0) => cresta(x, o) * Math.pow(clamp(z / o.F, 0, 1), 1.7), vola: () => {} }); });
// ---------- the hollow wave ----------
// A wave that stands up out of the sea on the left, throws its lip over the road and lets it fall on the right: one drives inside it, with the low sun that comes through the water.
// It has four moments (across the road, up; + is left): a swell, a wall, the lip that flies, the tube. Along the road it goes through all of them, as true waves do; and in time, when somebody arrives.
const CV = { da: -26, a: 138, o: null }, LC = CV.a - CV.da, NI = 45, NF = 18, NS = 8, f1 = x => `(${x.toFixed(3)})`;
const MOMENTI = [
  [[-15, -.25], [-9, -.25], [-3, -.2], [4, 0], [10, .28], [14.5, .95], [17.5, 1.9], [19.2, 2.8], [20, 3.4], [20.3, 3.7], [20.4, 3.85], [20.3, 3.9], [20.1, 3.9], [19.9, 3.85], [19.7, 3.75], [19.5, 3.6]],
  [[-15, -.25], [-9, -.25], [-3, -.15], [3, .05], [8, .55], [12, 1.9], [14.8, 4.2], [16, 6.4], [16.2, 8], [15.6, 9], [14.7, 9.5], [13.6, 9.6], [12.5, 9.4], [11.6, 9], [10.9, 8.4], [10.4, 7.7]],
  [[-15, -.25], [-9, -.25], [-3, -.15], [2.4, .08], [7, .8], [10.8, 2.9], [13.2, 6], [13.6, 9], [12, 11.4], [9.2, 12.6], [6, 12.9], [2.9, 12.4], [.2, 11.3], [-1.9, 9.9], [-3.4, 8.4], [-4.6, 6.8]],
  [[-15, -.25], [-9, -.25], [-3, -.15], [2, .1], [6.4, .95], [10.2, 3.3], [12.4, 7], [12, 10.8], [9, 13.6], [4.2, 14.8], [-1.2, 14.2], [-6.2, 12], [-10, 8.6], [-12.2, 4.6], [-13.2, .6], [-13.5, -1.6]]];
const fila = (P, n) => { const out = [], g = i => P[clamp(i, 0, P.length - 1)]; for (let j = 0; j <= n; j++) { const t = j / n * (P.length - 1), i = Math.min(P.length - 2, Math.floor(t)), f = t - i, a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2); out.push([0, 1].map(q => 0.5 * (2 * b[q] + (c[q] - a[q]) * f + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * f * f + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * f ** 3))); } return out; };
const giri = C => { let p = 0; return C.map((_, i) => { const a = C[Math.max(0, i - 1)], b = C[Math.min(C.length - 1, i + 1)]; let w = Math.atan2(b[1] - a[1], b[0] - a[0]); while (w - p > Math.PI) w -= 2 * Math.PI; while (p - w > Math.PI) w += 2 * Math.PI; return p = w; }); };
const dorsoDi = (C, A) => { const out = [], n = C.length - 1; let c = 0; C.forEach((p, i) => { if (p[1] > C[c][1]) c = i; }); for (let j = 0; j <= NS; j++) { const q = n - (n - c) * j / NS, i = Math.min(n - 1, Math.floor(q)), f = q - i, a = lerp(A[i], A[i + 1], f), e = 0.20 + 0.75 * j / NS; out.push([lerp(C[i][0], C[i + 1][0], f) + Math.sin(a) * e, lerp(C[i][1], C[i + 1][1], f) - Math.cos(a) * e, q]); } // over the lip, from its tip back to the top
  const [x0, y0] = out[NS]; for (let j = 1; j <= NF - NS; j++) { const t = j / (NF - NS); out.push([lerp(x0, 52, t), y0 * (1 - t * t * (3 - 2 * t)) - 0.6 * t, c]); } return out; }; // and down its back, to the sea
let cavaG = null; function cavaForma() { if (cavaG) return cavaG; const K = MOMENTI.map(P => { const C = fila(P, NI), A = giri(C), D = dorsoDi(C, A); return { P: [...C, ...D], A: [...A, ...giri(D)] }; }), L = [0]; for (let i = 1; i <= NI; i++) { const a = K[3].P[i - 1], b = K[3].P[i]; L.push(L[i - 1] + Math.hypot(b[0] - a[0], b[1] - a[1])); }
  const schiuma = [0, 0.05, 0.35, 1].map(k => { const P = []; for (let j = 0; j <= 9; j++) { const a = Math.PI * (1 - j / 9); P.push([-13.6 + 3.4 * Math.cos(a), -0.5 + 2.5 * k * Math.sin(a)]); } return { P, A: giri(P) }; });
  const col = []; for (let i = 0; i <= NI; i++) col.push([K, i, L[i], i / NI, 1]); for (let j = 0; j <= NF; j++) { const q = K[3].P[NI + 1 + j][2], i = Math.min(NI - 1, Math.floor(q)); col.push([K, NI + 1 + j, j <= NS ? lerp(L[i], L[i + 1], q - i) : L[Math.round(q)] - (j - NS) * 4.2, 1 + j / NF, 1]); } for (let j = 0; j <= 9; j++) col.push([schiuma, j, j * 0.9, 3 + j / 9, j ? 1 : 0]);
  const A = [], B = [], T = [], I = [], ix = [], R = Math.round(LC / (GFX === 'risparmio' ? 4.2 : 2.8)), n = col.length; for (let r = 0; r <= R; r++) { const s = lerp(CV.da, CV.a, r / R); col.forEach(([Q, i, l, v, lega], c) => { const p = Q.map(q => q.P[i]); A.push(p[0][0], p[0][1], p[1][0], p[1][1]); B.push(p[2][0], p[2][1], p[3][0], p[3][1]); T.push(...Q.map(q => q.A[i])); I.push(s, l, v, 0); if (r && c && lega) { const a = (r - 1) * n + c - 1, b = a + n; ix.push(a, a + 1, b, b, a + 1, b + 1); } }); }
  const g = new THREE.BufferGeometry(); for (const [k, q] of [['aA', A], ['aB', B], ['aT', T], ['aI', I]]) g.setAttribute(k, new THREE.Float32BufferAttribute(q, 4)); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(I.length / 4 * 3), 3)); g.attributes.position.version ||= 1; g.setIndex(ix); return cavaG = g; }
const cavaK = (z, c) => { const k = clamp(c * 1.8 - 0.8 * (z - CV.da) / LC, 0, 1); return k * k * (3 - 2 * k) * sstep(CV.da, CV.da + 34, z) * sstep(CV.a, CV.a - 34, z); }; // (the same as in the shader: how far the wave has got, at metre z)
const parete = u => { const a = Math.max(0, u - 1.5); return a * a * (0.021 + 0.0023 * a); }; // how high the kart climbs on its wall
const quanta = s => { const o = CV.o; if (!o || o.pista !== trackNow()) return 0; const k = cavaK(s - o.s0, o.c); return k * k; };
export const ondaPiega = (s, u) => { const k = quanta(s); if (k < 0.01) return 0; const a = Math.max(0, u - 1.5); return k * Math.atan(a * (0.042 + 0.0069 * a)); }, ondaTira = (s, u) => -5 * ondaPiega(s, u); // how much it leans there, and how much its weight brings it down
const cavaU = { uT: timeU, tNz: rumoreU, uS: luceNubi.uS, uO: luceNubi.uO, uSc: SCHIUMA, uK: { value: 0 }, uP: { value: new THREE.Vector3() }, uA: { value: new THREE.Vector2(0, 1) }, uKa: { value: new THREE.Vector4() } };
const cavaM = new THREE.ShaderMaterial({ transparent: true, side: THREE.DoubleSide, forceSinglePass: true, uniforms: cavaU, vertexShader: `uniform float uT,uK; uniform vec3 uP; uniform vec2 uA; attribute vec4 aA,aB,aT,aI; varying vec3 vW,vN; varying vec4 vQ; varying float vH;\n` + RUMORE + `
  void main(){ float s=aI.x,v=aI.z; float k=smoothstep(0.,1.,clamp(uK*1.8-.8*(s-${f1(CV.da)})/${f1(LC)},0.,1.))*smoothstep(${f1(CV.da)},${f1(CV.da + 34)},s)*smoothstep(${f1(CV.a)},${f1(CV.a - 34)},s), q=k*4.;
   vec2 P=q<1.?mix(vec2(aA.x,-.3),aA.xy,q):q<2.?mix(aA.xy,aA.zw,q-1.):q<3.?mix(aA.zw,aB.xy,q-2.):mix(aB.xy,aB.zw,q-3.); float a=q<1.?aT.x*q:q<2.?mix(aT.x,aT.y,q-1.):q<3.?mix(aT.y,aT.z,q-2.):mix(aT.z,aT.w,q-3.), e=v<=1.?1.:-1.;
   vec2 N=vec2(-sin(a),cos(a)),G=vec2(cos(a),sin(a));
   if(v<2.5){ float w=(v<=1.?smoothstep(.12,.45,v):smoothstep(1.9,1.3,v))*smoothstep(0.,.3,k), n=vn(vec2(s*.15+uT*.5,aI.y*.20-uT*1.2)), n2=vn(vec2(s*.47,aI.y*.55-uT*2.3)); P+=N*e*((n-.5)*1.5+(n2-.5)*.5)*w; P+=G*e*(vn(vec2(s*.33+uT*.7,uT*.6))-.5)*3.2*(v<=1.?smoothstep(.72,1.,v):smoothstep(1.32,1.,v)); }
   else P+=N*((vn(vec2(s*.45-uT*.5,aI.y*.7+uT*1.3))-.35)*1.9+(vn(vec2(s*1.2,aI.y*1.9-uT*2.1))-.5)*.8)*smoothstep(.7,1.,k);
   vW=uP+vec3(uA.x,0.,uA.y)*s+vec3(uA.y,0.,-uA.x)*P.x+vec3(0.,P.y,0.); vN=vec3(uA.y*N.x,N.y,-uA.x*N.x); vQ=vec4(s,aI.y,v,k); vH=P.y; gl_Position=projectionMatrix*viewMatrix*vec4(vW,1.); if(k<.004) gl_Position=vec4(2.,2.,2.,1.); }`,
  fragmentShader: `uniform sampler2D uSc; uniform float uT; uniform vec3 uS,uO; uniform vec4 uKa; varying vec3 vW,vN; varying vec4 vQ; varying float vH;\n` + RUMORE + `
  void main(){ float s=vQ.x,l=vQ.y,v=vQ.z,k=vQ.w,lu=dot(uS,vec3(.3333)),al; vec3 N=normalize(vN),E=normalize(cameraPosition-vW),c;
   if(v>2.5){ float a=texture2D(uSc,vec2(s*.10-uT*.05,l*.14+uT*.10)).r,b=texture2D(uSc,vec2(s*.26,l*.36+uT*.22)).r,m=a*.55+b*.45; al=smoothstep(.10,.50,sin((v-3.)*3.1416)*.9-.25+m*.65)*smoothstep(.75,.97,k); c=vec3(.95,.99,1.)*(uO*(.70+.55*m)+lu*(.30+.60*m)); }
   else { bool dn=v<=1.; float vi=dn?v:1.-(v-1.)*.9, fa=texture2D(uSc,vec2(s*.060+.02*uT,l*.040-uT*.16)).r, fb=texture2D(uSc,vec2(s*.142-.03*uT,l*.105-uT*.34)).r, ri=vn(vec2(s*1.15+3.,l*.10-uT*.55)), r2=vn(vec2(s*.36,l*.16-uT*.45));
    // how much water the light has to cross: a great deal at the foot, hardly any at the lip. Red is lost first, then blue
    float th=dn?(9.5*exp(-v*4.6)+.10)*(.45+1.1*(ri*.45+r2*.55))/max(k,.25):mix(.25,9.,smoothstep(1.05,1.6,v)); vec3 T=exp(-vec3(.80,.105,.150)*th);
    c=T*uS*.95+vec3(.010,.105,.135)*(uO*1.5+lu*.25); if(!dn) c=mix(c,vec3(.02,.30,.34)*(uO+lu*.8),smoothstep(1.1,1.5,v));
    float cov=dn?.20+.30*smoothstep(.22,.05,v)+.34*smoothstep(.68,.95,v):.42, f=smoothstep(1.-cov,1.-cov+.17,fa*.60+fb*.40);
    if(uKa.z>0.){ float x=uKa.x-s; f=max(f,uKa.z*smoothstep(-.6,.9,x)*exp(-max(x,0.)*.09)*smoothstep(1.0+.07*max(x,0.),.15,abs(l-uKa.y+(fb-.5)*1.3))*smoothstep(.10,.45,fb*.6+fa*.4)); } // the line that the kart cuts on the wall
    c=mix(c,vec3(.92,.99,1.)*(uO*1.0+lu*(dn?.26+.40*T.g:.80)),f*.92); c+=uO*pow(1.-abs(dot(N,E)),4.)*.30;
    al=dn?mix(smoothstep(.03,.80,vH),1.,smoothstep(.24,.32,v)):smoothstep(-.3,.4,vH); float tr=smoothstep(.78,1.,vi); if(tr>0.) al*=smoothstep(tr*1.05-.22,tr*1.05-.04,texture2D(uSc,vec2(s*.21,l*.030-uT*.32)).r*.50+texture2D(uSc,vec2(s*.50,l*.080-uT*.60)).r*.50); }
   if(al<.14) discard; gl_FragColor=vec4(c,min(al,1.));
   #include <tonemapping_fragment>
   #include <colorspace_fragment>
  }` }); semeDi(94, () => cavaM);
aggiungi('surf', 190, function* (grp, items, s0) { const o = nuova(s0, { H: 3.6, pk: 0, F: 17, B: 13, surf: true, c: 0 }); o.c = 0; o.s = s0 + 126; CV.o = o; const p = worldAt(s0, 0), h = pathAt(s0, tp).h; cavaU.uP.value.set(p.x, 0, p.z); cavaU.uA.value.set(Math.sin(h), Math.cos(h)); cavaU.uK.value = 0; yield;
  const m = o.m = new THREE.Mesh(cavaForma(), cavaM); m.frustumCulled = false; m.renderOrder = 3; m.visible = false; m.userData.keep = m.userData.vivo = true; grp.add(m);
  items.push(o.it = { kind: 'ramp', tipo: 'surf', s: s0 - 26, u: 0, L: 152, H: 2.4, W: 30, viva: true, o, salto: 1.2, prof: (z, T, x = 0) => { const q = z - 26, k = cavaK(q, o.c); return Math.max(parete(x) * k * k, cresta(x, o) * Math.pow(clamp((q - 109) / 17, 0, 1), 1.35)); }, vola: () => {} }); }); // (at its end a swell throws the kart out of it, on to the beach)
export function ondeTick(dt, T, st, attivo, waterU, suoni) {
  const A = waterU.uOa.value, B = waterU.uOb.value; let n = 0; if (!attivo) { waterU.uOk.value = 0; return; } su = st.u;
  for (const o of ONDE.values()) { const da = o.s0 - st.s; if (o.stato === 9 || da > 175 || !o.it || o.pista !== trackNow()) continue; const v = Math.max(8, st.v || 0);
    if (!o.surf) { // towards the kart, so that they meet at s0
      if (o.stato === 0) { o.stato = 1; o.s = o.s0 + Math.max(0, da) * 0.30; suoni.arriva(0.6); } o.s -= Math.max(3.5, 0.30 * v) * dt; o.k += ((o.s - st.s < -26 ? 0 : 1) - o.k) * (1 - Math.exp(-dt * (o.s - st.s < -26 ? 1.6 : 1.9))); if (o.s - st.s < -70) o.stato = 9; }
    else { const z = st.s - o.s0, su = z > -180 && z < 178; if (o.stato === 0 && su) { o.stato = 1; suoni.arriva(1); } if (o.stato === 1 && z > 0) { o.stato = 2; suoni.surf(); } // it stands up when somebody comes near, and lies down again behind them
      o.c = clamp(o.c + (su ? dt / 2.6 : -dt / 1.8), 0, 1); o.k += ((su && z > -40 ? 1 : 0) - o.k) * (1 - Math.exp(-dt * 1.8)); cavaU.uK.value = o.c; o.m.visible = o.c > 0; if (z > 178 && o.c <= 0) { o.stato = 9; continue; }
      const q = quanta(st.s), a = Math.max(0, st.u - 1.5); if (q > 0.5 && !st.air && st.u > 4.2) suoni.corre(dt); cavaU.uKa.value.set(z - 1, 17 + a * 1.12, q > 0.1 && !st.air && st.u > 2.5 ? q : 0, 0); // on the wall one goes faster, and leaves a line on it
      if (o.c > 0.9 && z > -60 && z < 110 && (o.sp3 = (o.sp3 || 0) - dt) < 0) { o.sp3 = 0.06; const s = Math.max(o.s0 + 4, st.s + 6) + Math.random() * 50; if (s < o.s0 + 106) { const p = worldAt(s, -12.6 - 2 * Math.random()); sbuffo(p.x, 0.2, p.z, 2.2 + 2.4 * Math.random(), 1.0, 4.2); } } }
    if (!o.surf) o.it.s = o.s - o.F; if (n < 2 && o.k > 0.02) { const w = worldAt(o.s, 0), h = pathAt(o.s, tp).h; A[n].set(w.x, w.z, Math.sin(h), Math.cos(h)); B[n].set(o.H * o.k, o.pk, o.F, o.B); n++;
      if (Math.abs(o.s - st.s) < 130 && (o.sp2 = (o.sp2 || 0) - dt) < 0) { o.sp2 = 0.10; const u = o.pk + (Math.random() - 0.5) * 26, q = worldAt(o.s + 0.5, u); sbuffo(q.x, cresta(u, o) - 0.5, q.z, 0.9 + 0.9 * Math.random(), 0.65, 1.8); } } } // spray blown off the crest
  waterU.uOk.value = n; }
