// "La piuma nera": at the end of a straight the houses become a cinema. A van of the thirties throws on them six seconds of a black and white mystery of the
// sixties that exists only here (the whole film was made in Blender: art/blender/film.py), while the band gives way to its music. And the giant metronome that
// stands in the middle of the road at the start: its arm beats the time of the band, whoever passes on the side where it leans is in time.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, clamp, lerp, sstep, isMobile, rumoreU } from './core.js';
import { PROIETTA } from './palazzi.js';
import { loadModel, build } from './modelli.js';
import { timeU, NOISE, haloMat, points } from './strade.js';
import { nota } from './note.js';

const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), tp = {}, hAt = s => { pathAt(s, tp); return tp.h; }, PI = Math.PI;
export const CINEMA = { s: 1020, u: -18.5, k: 1.5, schermo: [1150, 22.6, 13.2], largo: 0.205, meta: 1026, dura: 6.05 }, METRO = { s: 262, A: 4.4, B: 2.9, u: 12.9, k: 1.36 }; // the van, where on the houses it aims, half the width of the picture at one metre; the point of the road at the middle of the film
const FORMATO = 480 / 204, D = {}; let chiesto = null, pronto = false, G = null, X = null, T = 0, F = null;
async function pellicola() { const { film_giallo: d } = await import('./modelli/fogli.js'), im = new Image(); im.src = d.src; await im.decode(); const t = new THREE.Texture(im); t.format = THREE.RedFormat; t.generateMipmaps = false; t.minFilter = t.magFilter = THREE.LinearFilter; t.colorSpace = THREE.NoColorSpace; t.unpackAlignment = 1; t.needsUpdate = true; F = d; F.righe = Math.ceil(d.n / d.col); PROIETTA.uPt.value = t; }
export const cinemaLoad = () => chiesto ||= Promise.all([pellicola(), ...['proiettore', 'metro'].map(id => loadModel('jazz_' + id).then(d => { D[id] = d; }))]).then(() => { pronto = true; }).catch(e => { chiesto = null; throw e; });
export const cinemaPronto = () => pronto;

// the beam: a cone of light with the dust that crosses it, brighter near the lens
const fascioU = { uT: timeU, tNz: rumoreU, uK: { value: 0 }, uF: { value: 0 } };
const fascioM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: fascioU, vertexShader: 'varying vec3 vN,vV; varying vec2 vU; void main(){ vU=uv; vec4 m=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vV=-m.xyz; gl_Position=projectionMatrix*m; }',
  fragmentShader: 'uniform float uT,uK,uF; varying vec3 vN,vV; varying vec2 vU;\n' + NOISE + 'void main(){ float f=smoothstep(.02,.60,abs(dot(normalize(vN),normalize(vV)))), a=vU.x*30., d=vn(vec2(a*.8+uF*3.1,vU.y*.8))*.55+vn(vec2(a*2.3-uF*1.7,vU.y*2.-uT*.1))*.45, p=vn(vec2(a*3.+uT*.7,vU.y*38.-uT*.9)); float l=1.-vU.y; gl_FragColor=vec4(vec3(1.,.95,.84)*f*uK*(.35+.9*d)*(.16+.75*l*l*l*l+.16*smoothstep(.80,.95,p))*smoothstep(0.,.02,vU.y),1.); }' });

export function cinemaVia(sc) { if (!G) return; PROIETTA.uPk.value = 0; sc.remove(G); G.traverse(o => { if (o.userData.mia) o.geometry.dispose(); }); G = X = null; }
export function cinemaPosa(sc) { cinemaVia(sc); if (!pronto) return false; G = new THREE.Group(); X = { t: -1, fatto: 0, passato: 0, prima: 1e9, tic: 0, b: 0 };
  // the van and its projector, turned towards the screen
  const p = worldAt(CINEMA.s, CINEMA.u), [ss, su, sy] = CINEMA.schermo, q = worldAt(ss, su), y0 = roadY(CINEMA.s) + 0.16, m = X.van = build(D.proiettore, { shadow: true }); m.position.set(p.x, y0, p.z); m.scale.setScalar(CINEMA.k); m.rotation.y = Math.atan2(q.x - p.x, q.z - p.z); G.add(m);
  const lente = V(p.x, y0 + 3.85 * CINEMA.k, p.z), mira = V(q.x, roadY(ss) + sy, q.z), dir = mira.clone().sub(lente), L = dir.length(); dir.normalize(); lente.addScaledVector(dir, 1.62 * CINEMA.k);
  const cam = new THREE.PerspectiveCamera(2 * Math.atan(CINEMA.largo / FORMATO) * 180 / PI, FORMATO, 1, 400); cam.position.copy(lente); cam.lookAt(mira); cam.updateMatrixWorld(); cam.updateProjectionMatrix(); PROIETTA.uPm.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); PROIETTA.uPp.value.copy(lente);
  const c = new THREE.Mesh(new THREE.CylinderGeometry(CINEMA.largo * L * 0.97, 0.16, L * 0.97, 44, 1, true).translate(0, L * 0.485, 0).rotateX(PI / 2), fascioM); c.scale.set(1, 1 / FORMATO, 1); const w = new THREE.Group(); w.position.copy(lente); w.lookAt(mira); w.add(c); c.userData.mia = 1; c.renderOrder = 6; c.frustumCulled = false; X.fascio = w; G.add(w);
  X.alone = points([[lente, [2.2, 1.9, 1.4]]], haloMat); X.alone.userData.mia = 1; G.add(X.alone);
  // the metronome
  const a = worldAt(METRO.s, 0), n = X.met = build(D.metro, { shadow: true }); n.position.set(a.x, roadY(METRO.s) + 0.02, a.z); n.scale.setScalar(METRO.k); n.rotation.y = hAt(METRO.s) + PI; G.add(n); X.mm = { k: 0, da: 0, vola: false, b0: 0, b1: 1, e: 1, u: 0, sc: 1, sv: 0 };
  sc.add(G); return true; }

const ASSE = V(0.64, 0, -0.77).normalize(), ALA = V(0.783, 0, -0.622).normalize();
// how much of the evening falls while the film is on: 0…1
export const cinemaBuio = () => X && X.t >= 0 ? 0.86 * sstep(0, 0.45, X.t) * sstep(CINEMA.dura + 0.5, CINEMA.dura - 0.15, X.t) : 0;
// It stands in the middle of the road; when somebody comes it hops out of the way, twice, and always lands on a beat. When everybody has passed it hops back
function saltella(dt, st, bots, corre, b, fai) {
  const M = X.mm, n = X.met; let q = false; const vede = (s, v) => { const z = METRO.s - s; if (z > -24 && z < Math.max(26, v * 1.55 + 12)) q = true; }; if (corre) { vede(st.s, st.v); for (const o of bots) if (o.on) vede(o.s, o.v); } else if (st.s < METRO.s - 200) { M.k = M.da = 0; M.vola = false; }
  const meta = q ? 2 : 0; if (!M.vola && M.k !== meta) { if (!M.k) M.e = Math.abs(st.u) > 0.5 && st.s < METRO.s ? -Math.sign(st.u) : 1; M.da = M.k; M.k += Math.sign(meta - M.k); M.b0 = b; M.b1 = Math.ceil(b + 0.7); M.vola = true; M.sv += 3; }
  let t = 1; if (M.vola) { t = clamp((b - M.b0) / (M.b1 - M.b0), 0, 1); if (t >= 1) { M.vola = false; M.sv = -4.2; fai.toc(sstep(150, 20, Math.abs(st.s - METRO.s))); } }
  const l = M.k - M.da, w = t * t * (3 - 2 * t); M.u = M.e * METRO.u / 2 * (M.da + l * w); if (!M.vola) M.da = M.k; M.sv += (260 * (1 - M.sc) - 15 * M.sv) * dt; M.sc = clamp(M.sc + M.sv * dt, 0.8, 1.15);
  const a = worldAt(METRO.s, M.u), k = METRO.k, g = 1 / Math.sqrt(M.sc); n.position.set(a.x, roadY(METRO.s) + 0.02 + (M.vola ? 9.6 * t * (1 - t) : M.k ? 0.75 * Math.abs(Math.sin(PI * b)) : 0), a.z); n.scale.set(k * g, k * M.sc, k * g); n.rotation.z = M.vola ? M.e * l * 0.20 * Math.sin(PI * t) : M.k ? 0.05 * Math.sin(PI * b / 2) : 0; } // on the pavement it goes on dancing
// reale: real seconds in this frame (the film and its music run at their own pace whatever the class), vr: how fast we go in real metres per second; b: the beat of the band
export function cinemaTick(dt, reale, vr, st, corre, b, fai, bots) { if (!G) return; T += dt; const s = st.s, P = X.van.userData.parts, on = X.t >= 0;
  if (s < X.prima - 200) { X.t = -1; X.fatto = X.passato = 0; } X.prima = s;
  if (corre && !X.fatto && !on && s > CINEMA.meta - Math.max(18, vr) * CINEMA.dura * 0.52 && s < CINEMA.meta) { X.t = 0; X.tic = 0; fai.via(); }
  if (X.t >= 0) { X.t += reale; X.tic -= reale; if (X.tic < 0 && X.t < CINEMA.dura) { X.tic += 1 / 12; fai.tic(); } if (!X.fatto && X.t > CINEMA.dura) { X.fatto = 1; fai.fine(); } if (X.t > CINEMA.dura + 0.6) X.t = -1; }
  const t = Math.max(0, X.t), f = clamp(Math.floor(t * 12), 0, F.n - 1), k = X.t < 0 ? 0 : sstep(0, 0.18, t) * sstep(CINEMA.dura + 0.35, CINEMA.dura, t); PROIETTA.uPk.value = k; PROIETTA.uPi.value = f; PROIETTA.uPf.value.set((f % F.col) / F.col, 1 - (Math.floor(f / F.col) + 1) / F.righe, 1 / F.col, 1 / F.righe); fascioU.uK.value = k; fascioU.uF.value = f;
  X.van.visible = s > CINEMA.s - 420 && s < CINEMA.s + 60; X.fascio.visible = k > 0.01; X.alone.visible = X.van.visible && k > 0.01;
  if (X.van.visible) { const g = on ? 1 : 0.12; X.gira = (X.gira || 0) + dt * 5.2 * g; for (const id of ['bobina_a', 'bobina_b']) P[id]?.quaternion.setFromAxisAngle(ASSE, X.gira * (id === 'bobina_a' ? 1 : 0.8)); if (P.manovella) P.manovella.rotation.x = X.gira * 1.6; P.ala_s?.quaternion.setFromAxisAngle(ALA, -0.35 + 0.30 * Math.sin(X.gira * 1.6)); P.ala_d?.quaternion.setFromAxisAngle(ALA, 0.75 + 0.05 * Math.sin(T * 2)); }
  // the metronome: one swing every two beats; a note leaves the tip at every tick
  const d = s - METRO.s, vede = X.met.visible = d > -420 && d < 70; if (vede) { saltella(dt, st, bots, corre, b, fai); const mu = X.mm.u, o = Math.sin(b * PI / 2), as = X.met.userData.parts.asta; if (as) as.rotation.z = 0.46 * o; const n = Math.floor(b / 2 + 0.5); // at the end of each swing it ticks
    if (corre && n !== X.b && d > -170 && d < 6) { X.b = n; const e = o > 0 ? 1 : -1; fai.tac(e, sstep(-170, -20, d)); nota(METRO.s - 1, mu + e * 4.2, 10, { v: 8, verso: e * 5, su: 4, k: 1.4, dura: 2.4 }); }
    if (corre && !X.passato && d > 0 && d < 12) { X.passato = 1; if (Math.sign(st.u) === Math.sign(o) && !st.fly) fai.tempo(); } if (d < -100) X.passato = 0;
    const A = METRO.A; if (corre && Math.abs(d) < A && (st.hopY || 0) + (st.rampY || 0) < 3 && !st.fly && !st.glide) { const m = METRO.B + 1.1, z = st.u - mu; if (Math.abs(z) < m) { const e = -Math.sign(mu) || Math.sign(z) || 1; st.u += (mu + e * m - st.u) * Math.min(1, dt * 14); st.uv = e * Math.max(3, Math.abs(st.uv || 0) * 0.5); if (T - (X.urto || -9) > 0.7 && Math.abs(d) < 5) { X.urto = T; fai.urto(); } } } } }
export const cinemaProva = () => X && { t: X.t, fatto: X.fatto, passato: X.passato };
