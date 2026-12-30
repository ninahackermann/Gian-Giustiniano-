// The Jazz course, what lies on the road itself: a record as wide as the street, with the arm of the gramophone that swings open when you come; an island
// with a bandstand in the middle of the road, to be driven round; the giant drum kit to bounce on (tamburi.js); and the piano keys along both edges,
// which light up beside the wheels. Models: art/blender/ritmo_jazz.py
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, lerp, clamp } from './core.js';
import { loadModel, build } from './modelli.js';
import { nota } from './note.js';
import { tamburiPosa, tamburiTick, tamburiVia } from './tamburi.js';

export const DISCO = { s: 585, R: 10.5 }, BRACCIO = { s: 590, u: 17.1 }, CHIOSCO = { s: 764, A: 20, B: 4.3 }, CORO = { s: 3486, A: 13, B: 4.3 }, TIP = { s: 1482, A: 8 }; // the disc, the arm, the bandstand on its island, the stage of the singers, the two who tap (incontri.js); the island is a lens: half as long, half as wide
const ARCO = { s: 138, u: 16.2, alto: 13.5 }; // two saxophones lean over the road like a gate
const H = 0.17, P2 = Math.PI * 2, V = THREE.Vector3;
const D = {}, tp = {}, uS = { value: -999 }, uG = { value: 0 }, uV = { value: new THREE.Vector2(0, 1) }; let chiesto = null, pronta = false, G = null, X = null, T = 0;
export const ritmoLoad = () => chiesto ||= Promise.all([...['braccio', 'chiosco', 'bassista', 'batteria', 'sassofono'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))]).then(() => { pronta = true; }).catch(e => { chiesto = null; throw e; });
export function ritmoVia(sc) { if (!G) return; tamburiVia(); sc.remove(G); G.traverse(o => { if (o.userData.mia) o.geometry.dispose(); if (o.isInstancedMesh) o.dispose(); }); G = X = null; }

// ---------- the keys: x = metres along, y = from the white end (.060) to the black one (.064) ----------
export const cordoloM = new THREE.MeshPhysicalMaterial({ roughness: 0.3, clearcoat: isMobile ? 0 : 0.6, clearcoatRoughness: 0.15, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4 });
cordoloM.onBeforeCompile = sh => { sh.uniforms.uS = uS; sh.vertexShader = 'varying vec2 vK;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vK=uv;');
  sh.fragmentShader = 'uniform float uS; varying vec2 vK; float lonta, nerot;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  { float s=vK.x/1.2, v=(vK.y-.06)*250., f=fract(s), w=fwidth(s), n=floor(s+.5), m=mod(n,7.); lonta=smoothstep(.30,.95,w);
    float riga=1.-smoothstep(.03,.03+w,min(f,1.-f)); nerot=(m<.5||abs(m-3.)<.5?0.:1.)*(1.-smoothstep(.29,.29+w,abs(s-n)))*smoothstep(.40,.43,v);
    diffuseColor.rgb=mix(mix(vec3(.90,.86,.75),vec3(.012,.012,.016),max(riga*.8,nerot)),vec3(.50,.47,.41),lonta); }`)
  .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  { float d=uS-vK.x, l=d>0.?exp(-d/7.):exp(-d*d*.05), q=mod(floor(vK.x/1.2),4.); vec3 c=q<1.?vec3(1.,.62,.16):q<2.?vec3(1.,.34,.24):q<3.?vec3(.30,.66,1.):vec3(1.,.84,.50); totalEmissiveRadiance+=c*l*(1.-nerot*.8)*.85; }`); }; cordoloM.customProgramCacheKey = () => 'cordolo';

// ---------- the record: a net that follows the road; it is the picture on it that turns ----------
function etichetta() { const c = document.createElement('canvas'), g = c.getContext('2d'), n = c.width = c.height = 512; const f = g.createRadialGradient(256, 256, 30, 256, 256, 256); f.addColorStop(0, '#b3202f'); f.addColorStop(1, '#7d0f22'); g.fillStyle = f; g.fillRect(0, 0, n, n);
  g.strokeStyle = '#f4e3b8'; g.lineWidth = 7; for (const r of [236, 222]) { g.beginPath(); g.arc(256, 256, r, 0, P2); g.stroke(); g.lineWidth = 2; } g.fillStyle = '#f8ecca'; g.textAlign = 'center'; g.font = '700 66px Georgia, serif'; g.fillText('CRESTA BLU', 256, 158); g.font = 'italic 400 42px Georgia, serif'; g.fillText('Swing della Calopsita', 256, 372); g.font = '700 32px Georgia, serif'; g.fillText('45 GIRI  ·  LATO A', 256, 424);
  g.fillStyle = '#e8b64a'; g.beginPath(); g.arc(256, 256, 34, 0, P2); g.fill(); g.fillStyle = '#1a1210'; g.beginPath(); g.arc(256, 256, 13, 0, P2); g.fill(); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
let vinileM = null; function disco() { const R = DISCO.R, nr = 9, na = 72, p = [], d = [], ix = []; for (let i = 0; i <= nr; i++) for (let j = 0; j <= na; j++) { const r = R * i / nr, a = j / na * P2, x = r * Math.sin(a), z = r * Math.cos(a), q = worldAt(DISCO.s + z, x); p.push(q.x, roadY(DISCO.s + z) + 0.05, q.z); d.push(x, z); if (i < nr && j < na) { const o = i * (na + 1) + j; ix.push(o, o + na + 1, o + 1, o + 1, o + na + 1, o + na + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(d, 2)); g.setIndex(ix); g.computeVertexNormals();
  if (!vinileM) { const uE = { value: etichetta() }; vinileM = new THREE.MeshStandardMaterial({ roughness: 0.34, metalness: 0.1, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -6 }); vinileM.onBeforeCompile = sh => { Object.assign(sh.uniforms, { uG, uV, uE }); sh.vertexShader = 'varying vec2 vD;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vD=uv;');
    sh.fragmentShader = 'uniform float uG; uniform vec2 uV; uniform sampler2D uE; varying vec2 vD;\n' + sh.fragmentShader.replace('#include <color_fragment>', `#include <color_fragment>
  float rD=length(vD), qD=rD/${R.toFixed(1)}; { float w=fwidth(rD), g=mix(.5+.5*sin(rD*30.),.5,smoothstep(.05,.18,w)), pa=0.; for(int i=0;i<3;i++) pa+=1.-smoothstep(.003,.009,abs(qD-.58-.13*float(i))); diffuseColor.rgb=mix(vec3(.010,.010,.013),vec3(.040,.038,.046),clamp(g*.6+pa,0.,1.)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.95,.66,.22),smoothstep(.968,.974,qD));
    if(qD<.46){ float c=cos(uG),s=sin(uG); vec2 e=mat2(c,s,-s,c)*vec2(-vD.x,vD.y)/(${(R * 0.46).toFixed(2)})*.5+.5; diffuseColor.rgb=texture2D(uE,e).rgb; } }`).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor=qD<.46?.92:.58;').replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
  if(qD>.46){ vec2 n=vD/max(rD,.01); float t=abs(dot(n,uV)), a=atan(vD.x,vD.y)+uG, b=pow(t,30.)*(.72+.28*sin(a*3.))+.5*pow(abs(dot(n,normalize(uV+vec2(.55,0.)))),60.); vec3 ar=.5+.5*cos(6.283*(qD*2.4+vec3(0.,.33,.67))); totalEmissiveRadiance+=mix(vec3(1.,.80,.48),ar,.42)*b*.30; }`); }; vinileM.customProgramCacheKey = () => 'vinile'; }
  const m = new THREE.Mesh(g, vinileM); m.receiveShadow = true; m.userData.mia = m.userData.keep = true; return m; }

// ---------- the island ----------
const lente = x => Math.max(0, CHIOSCO.B * (1 - (x / CHIOSCO.A) ** 2)), pratoM = new THREE.MeshStandardMaterial({ color: 0x2f5a2a, roughness: 1 }), pietraM = new THREE.MeshStandardMaterial({ color: 0xb9ab92, roughness: 0.85, side: THREE.DoubleSide }), fioriM = new THREE.MeshStandardMaterial({ roughness: 0.7 });
export function nastro(n, f, mat) { const p = [], uv = [], ix = []; for (let i = 0; i <= n; i++) { for (const [q, a, b] of f(i / n)) { p.push(q.x, q.y, q.z); uv.push(a, b); } if (i < n) { const o = i * 2; ix.push(o, o + 1, o + 2, o + 1, o + 3, o + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); g.computeVertexNormals(); if (g.attributes.normal.getY(n | 1) < 0) { g.setIndex(ix.map((_, i) => ix[i - i % 3 + 2 - i % 3])); g.computeVertexNormals(); } const m = new THREE.Mesh(g, mat); m.receiveShadow = true; m.userData.mia = m.userData.keep = true; return m; }
function isola() { const g = new THREE.Group(), { s: S, A } = CHIOSCO, n = 44, P = (x, u, y) => { const p = worldAt(S + x, u); p.y = roadY(S + x) + y; return p; };
  for (const sd of [1, -1]) { g.add(nastro(n, t => { const x = -A + 2 * A * t, u = lente(x); return [[P(x, sd * u, H), S + x, 0.060], [P(x, sd * Math.max(0, u - 1.25), H), S + x, 0.064]]; }, cordoloM), nastro(n, t => { const x = -A + 2 * A * t, u = lente(x); return [[P(x, sd * u, H), x, 0], [P(x, sd * u, -0.1), x, 1]]; }, pietraM)); }
  g.add(nastro(n, t => { const x = -A + 2 * A * t, u = Math.max(0, lente(x) - 1.25); return [[P(x, u, H + 0.02), x, 0], [P(x, -u, H + 0.02), x, 1]]; }, pratoM));
  const F = [], fg = new THREE.IcosahedronGeometry(0.17, 0), col = [0xd21f3a, 0xf6e7c4, 0xffb52e].map(c => new THREE.Color(c)); for (let i = 0; i < 90; i++) { const e = i & 1 ? 1 : -1, x = e * (4.4 + 9.6 * ((i * 0.618) % 1)), u = (lente(x) - 1.5) * (((i * 0.755) % 1) * 2 - 1); if (lente(x) > 1.7) F.push([P(x, u, H + 0.16 + 0.10 * ((i * 0.37) % 1)), 0.8 + 0.7 * ((i * 0.53) % 1), i % 3]); }
  const fi = new THREE.InstancedMesh(fg, fioriM, F.length), M = new THREE.Matrix4(); F.forEach(([p, k, c], i) => { fi.setMatrixAt(i, M.makeScale(k, k * 0.8, k).setPosition(p)); fi.setColorAt(i, col[c]); }); fi.userData.mia = true; g.add(fi); return g; }

function posa(g, s, u, y, ry = 0, pende = true) { const p = worldAt(s, u); pathAt(s, tp); g.position.set(p.x, roadY(s) + y, p.z); g.rotation.set(pende ? -Math.atan((roadY(s + 4) - roadY(s - 4)) / 8) : 0, tp.h + ry, 0, 'YXZ'); return g; }
export function ritmoPosa(sc) { ritmoVia(sc); if (!pronta) return false; G = new THREE.Group(); X = { urto: -9, sul: false, apre: 0, nota: 0 };
  X.br = posa(build(D.braccio), BRACCIO.s, BRACCIO.u, 0.1, 0, false); X.d = disco(); X.ry = X.br.rotation.y; X.is = isola(); X.ch = posa(build(D.chiosco), CHIOSCO.s, 0, H, 0, false);
  // two musicians on the bandstand, and an arch of two giant saxophones over the start
  X.cal = new THREE.Group(); X.m = [['batteria', -0.95, 0.75, 3.3, 0.25], ['bassista', 1.25, -0.55, 3.2, -0.30]].map(([id, x, z, alto, gira]) => { const c = build(D[id], { shadow: false }), bb = new THREE.Box3().setFromObject(c), g = new THREE.Group(), k = Math.min(alto / (bb.max.y - bb.min.y), 3.0 / (bb.max.x - bb.min.x)); c.scale.setScalar(k); c.position.set(-(bb.min.x + bb.max.x) / 2 * k, -bb.min.y * k, -(bb.min.z + bb.max.z) / 2 * k); g.add(c); g.position.set(x, 0, z); g.rotation.y = gira; X.cal.add(g); return { id, P: c.userData.parts, g }; }); posa(X.cal, CHIOSCO.s, 0, H + 0.86, Math.PI, false);
  X.arco = [1, -1].map(sd => { const c = build(D.sassofono), bb = new THREE.Box3().setFromObject(c), k = ARCO.alto / (bb.max.y - bb.min.y), g = new THREE.Group(); c.scale.setScalar(k); c.position.set(-(bb.min.x + bb.max.x) / 2 * k, -bb.min.y * k, -(bb.min.z + bb.max.z) / 2 * k); g.add(c); posa(g, ARCO.s, sd * ARCO.u, 0.1, Math.PI - sd * 0.5, false); G.add(g); return { g, sd, r: g.rotation.y }; });
  G.add(X.br, X.d, X.is, X.ch, X.cal); tamburiPosa(G); sc.add(G); return true; }

// where a rival must keep to pass beside the island (null: nothing in the way)
export function aggira(s, tu, k) { for (const C of [CHIOSCO, TIP, CORO]) { const d = C.s - s; if (d > 85 || d < -C.A) continue; const e = Math.abs(tu) > 0.8 ? Math.sign(tu) : k & 1 ? 1 : -1; return e * Math.max(Math.abs(tu), 7.2); } return null; }
// fai: giradischi(), cordolo() and what the drums need (tamburi.js); gives back 1 while it is the turn of the drums
export function ritmoTick(dt, st, bots, corre, fai, b) { if (!G) return; T += dt; const s = st.s; uS.value = corre || st.v > 3 ? s : -999; uG.value = (uG.value + dt * 2.6) % P2;
  { const v = X.d.visible = X.br.visible = s > DISCO.s - 480 && s < DISCO.s + 90; if (v) { uV.value.set(st.u - 0.001, s - 9 - DISCO.s).normalize(); const d = BRACCIO.s - s, q = d < 36 && d > -14 || bots.some(o => o.on && Math.abs(BRACCIO.s - o.s) < 16 && o.u > 0); X.apre += ((q ? 1 : 0) - X.apre) * (1 - Math.exp(-dt * (q ? 6 : 1.3))); X.br.rotation.y = X.ry + 1.02 * X.apre + 0.012 * Math.sin(T * 2.6) * (1 - X.apre); }
    const su = Math.hypot(s - DISCO.s, st.u) < DISCO.R && !st.air; if (su && !X.sul && corre) fai.giradischi(); X.sul = su; }
  { const d = s - CHIOSCO.s, v = X.is.visible = X.ch.visible = X.cal.visible = d > -480 && d < 90; if (v) { const l = Math.sin(b * Math.PI / 2), e = ((b % 1) + 1) % 1, r = Math.abs(Math.sin(b * Math.PI * 1.5)), q = Math.abs(Math.sin(b * Math.PI / 2)); for (const o of X.m) { const P = o.P; o.g.rotation.z = 0.05 * l; if (P.testa) P.testa.rotation.set(0.12 * Math.cos(2 * Math.PI * b), 0.25 * l, 0.09 * Math.sin(Math.PI * b)); if (o.id === 'batteria') { P.ala_d?.rotation.set(-0.62 * r, 0, -0.10 * r); P.ala_s?.rotation.set(-0.50 * q, 0, 0.12 * q); } else { P.ala_d?.rotation.set(0.05 * Math.sin(Math.PI * e), 0.13 * Math.exp(-e * 5) - 0.05, 0); if (P.ala_s) P.ala_s.rotation.x = 0.10 * Math.sin(b * 1.3); } } if (corre && d > -150 && d < 12 && Math.floor(b) !== X.nota) { X.nota = Math.floor(b); if (X.nota % 2) nota(CHIOSCO.s - 2.5, 0.6 * l, 3.6, { v: 7, verso: l > 0 ? 8 : -8, su: 6.5, k: 1.1, dura: 3 }); }
      const A = CHIOSCO.A + 1.4; if (corre && Math.abs(d) < A && (st.hopY || 0) + (st.rampY || 0) < 1.2 && !st.fly) { const m = (CHIOSCO.B + 1.25) * (1 - (d / A) ** 2); if (Math.abs(st.u) < m) { const e = Math.sign(st.u) || Math.sign(st.uv) || 1; st.u = e * m; st.uv = e * Math.max(3, Math.abs(st.uv || 0) * 0.5); if (T - X.urto > 0.7) { X.urto = T; fai.cordolo(); } } } } }
  for (const o of X.arco) { o.g.visible = s < ARCO.s + 40; if (o.g.visible) { const q = Math.sin(b * Math.PI / 2 + (o.sd > 0 ? 0 : 0.6)); o.g.rotation.set(0.03 * q, o.r, -o.sd * (0.58 + 0.035 * q), 'YXZ'); } } // they sway together
  if (corre && s < ARCO.s && s > 4 && Math.floor(b) !== X.nb) { X.nb = Math.floor(b); if (X.nb % 2) { const sd = X.nb & 2 ? 1 : -1; nota(ARCO.s - 3, sd * 9, 9, { v: 9, verso: -sd * 5, su: 5, k: 1.35, dura: 2.6 }); } }
  return tamburiTick(dt, T, st, bots, corre, fai, b); }
export const ritmoProva = () => X && { apre: X.apre, uS: uS.value };
