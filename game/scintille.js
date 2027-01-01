// The drift as one sees it: a wisp of smoke when the tail swings out, a burst and a ring of light on the road at every new colour, and then needles of light that fly off the rear wheels for as long as it lasts.
// It is one single drawing, always there: N little cards in the axes of the kart (so nothing is left behind at forty metres a second), moved by the graphics card from where, when and how fast they were thrown. Here only the throwing is done.
import * as THREE from 'three'; import { scene, isMobile, GFX } from './core.js';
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
