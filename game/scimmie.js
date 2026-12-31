// The acrobat monkeys of the coast: small capuchins, all of them one model (art/blender/costa/scimmia.py) that bends in the shader. A pose is 16 numbers:
// left arm and right arm [how high it is raised, how far forward, elbow, palm turned], [hips, knees, legs apart, head down], [head turned, back bent, tail round the liana, joy].
import * as THREE from 'three';
import { GFX, isMobile, camera } from './core.js';
import { timeU, NOISE } from './strade.js';
import { maglia } from './fune.js'; import { semeDi } from './lesto.js';
import { anticipa } from './rete.js';

const guarda = new THREE.Vector3(), LOW = GFX === 'risparmio', PI = Math.PI, ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export const POSE = {
  testaGiu: [1.38, 0.10, 0.10, 1.3, 1.38, 0.10, 0.10, 1.3, 0.05, 0.10, -0.24, -0.42, 0, -0.10, 1, 0.35], // hanging by its feet, the arms stretched down to whoever arrives
  presa: [1.44, 0.02, 0.05, 1.5, 1.44, 0.02, 0.05, 1.5, 0.05, 0.10, -0.24, -0.48, 0, -0.08, 1, 0.8], // it holds a kart
  appesa: [1.40, 0.05, 0.12, 0.6, 1.40, 0.05, 0.12, 0.6, 0.15, 0.45, 0.05, -0.15, 0, 0.05, 0, 0.7], // hanging by its hands
  volo: [0.35, 0.10, 0.25, 0, 0.35, 0.10, 0.25, 0, -0.25, 0.55, 0.62, -0.25, 0, -0.18, 0, 1], // in the air, wide open
  palla: [-1.35, -0.85, 0.9, 0, -1.35, -0.85, 0.9, 0, 1.75, 1.95, 0.05, 0.35, 0, 0.45, 0, 0.6], // rolled up, for the somersault
  seduta: [-1.20, -0.55, 0.75, 0, 1.10, 0.20, 0.35, 0.9, 1.45, 1.25, 0.16, 0, 0, 0.10, 0, 0.6], // on board, one arm up
  seduta2: [1.10, 0.20, 0.35, 0.9, -1.20, -0.55, 0.75, 0, 1.45, 1.25, 0.16, 0, 0, 0.10, 0, 0.6],
  evviva: [1.12, 0.15, 0.25, 0.9, 1.12, 0.15, 0.25, 0.9, 1.45, 1.25, 0.18, -0.12, 0, -0.10, 0, 1], // on board, both arms up
  saluta: [1.15, 0.1, 0.3, 0.9, 1.15, 0.1, 0.3, 0.9, 0.05, 0.12, 0.16, -0.12, 0, -0.05, 0, 1] }; // standing at the side of the road
export const mescola = (out, a, b, k) => { for (let i = 0; i < 16; i++) out[i] = a[i] + (b[i] - a[i]) * k; return out; };

// ---------- the model ----------
const TAIL = 1.02, NT = LOW ? 9 : 20, NR = 6;
function veste(d, nt, nr) { const g0 = maglia(d), P = g0.attributes.position.array, N0 = P.length / 3, NC = (nt + 1) * nr, N = N0 + NC, p = new Float32Array(N * 3), n = new Float32Array(N * 3), c = new Float32Array(N * 4), r = new Float32Array(N * 3), ix = [...g0.index.array], C = g0.attributes.color.array, L = g0.attributes.aL.array; p.set(P); n.set(g0.attributes.normal.array);
  for (let i = 0; i < N0; i++) { const x = Math.abs(P[i * 3]), y = P[i * 3 + 1], e = P[i * 3] > 0 ? 1 : 2; c.set([C[i * 3], C[i * 3 + 1], C[i * 3 + 2], L[i]], i * 4); let q; // which limb, and how much of its two joints
    if (y > 0.915 && x < 0.42) q = [5, ss(0.88, 0.99, y), Math.abs(L[i] - 0.5) < 0.01 && Math.hypot(x - 0.086, y - 1.129) < 0.056 ? 1 : 0]; else if (x > 0.105 && y > 0.655) q = [e, ss(0.12, 0.225, x) * Math.max(ss(0.20, 0.26, x), ss(0.115, 0.06, Math.abs(y - 0.80))), ss(0.36, 0.48, x)]; else if (y < 0.47) q = [e + 2, ss(0.47, 0.34, y) * ss(0.005, 0.055, x), ss(0.285, 0.175, y)]; else q = [0, 0, 0]; r.set(q, i * 3); }
  let hy = 0.43, hz = -0.105, th = -2.0; const A = []; for (let i = 0; i <= nt; i++) { const t = i / nt; A.push([hy, hz, th]); const l = TAIL / nt; th += l * (t < 0.35 ? 1.4 : t < 0.62 ? -3.6 : -7.4 - 8 * (t - 0.62)); hy += Math.sin(th) * l; hz += -Math.abs(Math.cos(th)) * l * (th < -PI * 1.5 ? -1 : 1); } // the tail at rest: down, back and up, with a curl at the end
  for (let i = 0; i <= nt; i++) { const t = i / nt, [y, z] = A[i], a = A[Math.min(nt, i + 1)], b = A[Math.max(0, i - 1)], l = Math.hypot(a[0] - b[0], a[1] - b[1]) || 1, ty = (a[0] - b[0]) / l, tz = (a[1] - b[1]) / l, R = (0.034 - 0.012 * t) * (t > 0.97 ? 0.45 : 1); for (let j = 0; j < nr; j++) { const w = j / nr * 2 * PI, cs = Math.cos(w), sn = Math.sin(w), k = N0 + i * nr + j; n.set([cs, sn * -tz, sn * ty], k * 3); p.set([cs * R, y - sn * tz * R, z + sn * ty * R], k * 3); const s = 0.16 - 0.10 * t; c.set([s, s * 0.52, s * 0.28, 1], k * 4); r.set([6, t, j / nr], k * 3); if (i < nt) { const o = N0 + i * nr, j1 = (j + 1) % nr; ix.push(o + j, o + nr + j, o + j1, o + j1, o + nr + j, o + nr + j1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); g.setAttribute('color', new THREE.BufferAttribute(c, 4)); g.setAttribute('aR', new THREE.BufferAttribute(r, 3)); g.setIndex(ix); g.attributes.position.needsUpdate = true; return g; } // (needsUpdate: it moves in the shader, vista.js must leave it as it is)

const ossa = `attribute vec3 aR; attribute vec4 aA,aB,aC,aD; uniform float uT; varying vec3 vPo,vNo; varying float vGi,vOc;
void gx(inout vec3 p, float a){ float c=cos(a),s=sin(a); p.yz=vec2(c*p.y-s*p.z,s*p.y+c*p.z); }
void gy(inout vec3 p, float a){ float c=cos(a),s=sin(a); p.xz=vec2(c*p.x+s*p.z,c*p.z-s*p.x); }
void gz(inout vec3 p, float a){ float c=cos(a),s=sin(a); p.xy=vec2(c*p.x-s*p.y,s*p.x+c*p.y); }
void posa(inout vec3 p, inout vec3 n){ float id=aR.x, w1=aR.y, w2=aR.z, vita=smoothstep(.44,.78,p.y), fa=instanceMatrix[3].x*.7+instanceMatrix[3].z*.9;
  if(id>.5&&id<2.5){ float e=id<1.5?1.:-1.; vec4 q=id<1.5?aA:aB; vec3 S=vec3(.125,.80,0.), G=vec3(.42,.80,0.); p.x*=e; n.x*=e; p-=G; gx(p,q.w*w2); gx(n,q.w*w2); gy(p,-q.z*w2); gy(n,-q.z*w2); p+=G-S; gz(p,q.x*w1); gz(n,q.x*w1); gx(p,q.y*w1); gx(n,q.y*w1); p+=S; p.x*=e; n.x*=e; vita=1.; }
  else if(id>2.5&&id<4.5){ float e=id<3.5?1.:-1.; vec3 S=vec3(.085,.43,-.005), G=vec3(.108,.23,.01); p.x*=e; n.x*=e; p-=G; gx(p,aC.y*w2); gx(n,aC.y*w2); p+=G-S; gx(p,-aC.x*w1); gx(n,-aC.x*w1); gz(p,aC.z*w1); gz(n,aC.z*w1); p+=S; p.x*=e; n.x*=e; vita=0.; }
  else if(id>4.5&&id<5.5){ vec3 S=vec3(0.,.92,-.01); p-=S; gy(p,aD.x*w1); gy(n,aD.x*w1); gx(p,aC.w*w1); gx(n,aC.w*w1); p+=S; vita=1.; }
  else if(id>5.5){ float t=w1, a=w2*6.2832, k=aD.z; vec3 q=p; float o=(.16*sin(uT*1.9+fa)+.10*sin(uT*3.1+fa*2.))*t; q.x+=o; q.y+=.05*sin(uT*2.3+fa)*t; float w=t*13.5+.6, r=.030+.085*smoothstep(0.,.10,t), R=.032-.013*t; vec3 c=vec3(sin(w)*r,.42-t*.72,-.045-cos(w)*r+.03*t), u=vec3(sin(w),0.,-cos(w)), T=normalize(vec3(cos(w)*r*13.5,-.72,sin(w)*r*13.5)), v=cross(T,u), m=cos(a)*u+sin(a)*v; p=mix(q,c+m*R,k); n=normalize(mix(n,m,k)); vita=0.; }
  vec3 V=vec3(0.,.50,0.); p-=V; gx(p,aD.y*vita); gx(n,aD.y*vita); p+=V; }
`;
// what comes too close to the eye melts away: nothing left at a metres, whole again b metres further on
export const sciolto = (a, b) => ['#include <clipping_planes_fragment>', `#include <clipping_planes_fragment>\n { float d=length(vViewPosition); if(d<${(a + b).toFixed(2)} && fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00584))))>(d-${a.toFixed(2)})/${b.toFixed(2)}) discard; }`];
let mat = null; export const scimmiaM = () => mat ||= (() => { const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.86, envMapIntensity: 0.55 }); m.onBeforeCompile = sh => { sh.uniforms.uT = timeU;
  sh.vertexShader = ossa + sh.vertexShader.replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n vec3 pOs=position; vPo=position; vNo=normal; vGi=aD.w; vOc=aR.x>4.5&&aR.x<5.5?aR.z:0.; posa(pOs,objectNormal);').replace('#include <begin_vertex>', 'vec3 transformed=pOs;');
  sh.fragmentShader = 'varying vec3 vPo,vNo; varying float vGi,vOc;\n' + NOISE + sh.fragmentShader.replace(...sciolto(2.6, 2.4)).replace('#include <color_fragment>', `#include <color_fragment>
  diffuseColor.a=1.; float occhio=step(.5,vOc), pelo=smoothstep(.45,.85,vColor.a)*(1.-occhio);
  { vec2 lo=abs(vPo.x)>.2&&vPo.y>.6&&vPo.y<.95?vec2(vPo.x*9.,vPo.y*46.+vPo.z*31.):vec2(vPo.x*48.+vPo.z*29.,vPo.y*11.); float n=vn(lo)*.55+vn(lo*2.3+7.)*.45; diffuseColor.rgb*=mix(1.,.62+.78*n,pelo); }
  { vec3 q=vec3(vPo.x,.945+(vPo.y-.945)/1.13,vPo.z)/vec3(1.13,1.,1.13); if(q.z>.10&&occhio<.5){ float x=abs(q.x), so=.958+3.6*x*x, d=q.y-so, w=smoothstep(.074,.060,x), ap=(.010+.024*vGi)*sqrt(max(0.,1.-x*x/.0042)); float l=w*smoothstep(.0065,.0025,abs(d)); float bo=smoothstep(.062,.056,x)*step(d,0.)*smoothstep(ap+.002,ap-.002,-d)*step(.05,vGi);
      vec3 cb=mix(vec3(.20,.012,.015),vec3(.72,.16,.15),smoothstep(ap*.45,ap*.9,-d)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.035,.025),l*.85); diffuseColor.rgb=mix(diffuseColor.rgb,cb,bo); float na=smoothstep(.0085,.0045,length((vec2(x,q.y)-vec2(.0165,1.022))*vec2(1.,1.35))); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.10,.03,.025),na*.9);
      diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.30,.24),.34*smoothstep(.050,.012,length((vec2(x,q.y)-vec2(.112,1.028))*vec2(1.,1.2)))*(1.-pelo)); } } // the smile, the nostrils, the cheeks
  vec3 cOc=vec3(0.); if(occhio>.5){ float lato=sign(vPo.x), k=acos(clamp(dot(normalize(vNo),vec3(lato*.19,.0,.98)),-1.,1.)); diffuseColor.rgb=mix(vec3(.006,.005,.006),mix(vec3(.30,.125,.03),vec3(.10,.035,.01),smoothstep(-.4,.6,vNo.y)),smoothstep(.60,.66,k)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.012,.008,.006),smoothstep(.95,1.10,k)); }`)
    .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=mix(roughnessFactor,.14,occhio);').replace('#include <opaque_fragment>', `{ float nv=clamp(dot(normal,normalize(vViewPosition)),0.,1.); outgoingLight+=diffuseColor.rgb*(.10+pelo*.85*pow(1.-nv,2.6)); if(occhio>.5) outgoingLight+=smoothstep(.940,.965,dot(normal,normalize(vec3(-.34,.48,.81))))*vec3(.95)+smoothstep(.975,.99,dot(normal,normalize(vec3(.36,-.30,.88))))*vec3(.35); }
#include <opaque_fragment>`); }; m.customProgramCacheKey = () => 'acrobata'; return m; })();

let MOD = null, chiesta = null; export const scimmieLoad = () => chiesta ||= import('./modelli/costa_animali.js').then(m => { MOD = { vicina: veste(m.vicina, NT, NR), lontana: veste(m.lontana, 7, 4) }; return MOD; }); export const scimmiePronte = () => !!MOD;

// ---------- a troop: up to n monkeys, drawn near or far. begin(), metti(...) for each one, fine() ----------
export class Branco { constructor(n, padre, { ombra = !isMobile, vicino = isMobile ? 24 : 32, locale = false } = {}) { this.n = n; this.vicino = vicino; this.locale = locale; this.M = [MOD.vicina, MOD.lontana].map((g0, k) => { const g = new THREE.BufferGeometry(); for (const a in g0.attributes) g.setAttribute(a, g0.attributes[a]); g.setIndex(g0.index); for (const a of ['aA', 'aB', 'aC', 'aD']) { const b = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); b.setUsage(THREE.DynamicDrawUsage); g.setAttribute(a, b); }
    const m = new THREE.InstancedMesh(g, scimmiaM(), n); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.setColorAt(0, new THREE.Color(1, 1, 1)); m.instanceColor.setUsage(THREE.DynamicDrawUsage); m.frustumCulled = false; m.castShadow = ombra && !k; m.userData.keep = true; m.count = 0; padre.add(m); return m; }); }
  begin() { this.k = [0, 0]; camera.getWorldDirection(guarda); }
  metti(mx, q, col, d) { const e = mx.elements, c = camera.position; if (!this.locale && (e[12] - c.x) * guarda.x + (e[13] - c.y) * guarda.y + (e[14] - c.z) * guarda.z < -4 && !this.M[0].castShadow) return; const j = d > this.vicino || LOW ? 1 : 0, m = this.M[j], i = this.k[j]; if (i >= this.n) return; this.k[j]++; m.setMatrixAt(i, mx); const a = m.geometry.attributes; a.aA.setXYZW(i, q[0], q[1], q[2], q[3]); a.aB.setXYZW(i, q[4], q[5], q[6], q[7]); a.aC.setXYZW(i, q[8], q[9], q[10], q[11]); a.aD.setXYZW(i, q[12], q[13], q[14], q[15]); m.setColorAt(i, col); }
  fine() { this.M.forEach((m, j) => { const n = this.k[j]; m.count = n; m.visible = n > 0; if (!n) return; m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true; for (const a of ['aA', 'aB', 'aC', 'aD']) m.geometry.attributes[a].needsUpdate = true; }); }
  via() { for (const m of this.M) { m.removeFromParent(); m.dispose(); } } }
semeDi('100', () => [scimmiaM()]);
anticipa(100, scimmieLoad); // asked for as soon as the course is chosen: nothing is left to download while one drives
