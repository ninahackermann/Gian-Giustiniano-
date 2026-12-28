// The laboratory from the future, the great experiment. A platform that flies ahead of the kart for the whole tunnel: the cockatiel doctor pulls the lever,
// lightning comes down from the vault, and Frankencip, a bird stitched together out of ten different ones, opens his eyes, gets up and dances.
// Models: art/blender/laboratorio_due.py. Everything follows the metres done by the kart since A (x), so nobody misses it at any speed.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, lerp, clamp, sstep } from './core.js';
import { build, cartoon } from './modelli.js';
import { semplifica } from './leggero.js';
import { tex } from './strade.js';

const V = THREE.Vector3, Y = 6.62, KM = 2.3, KP = 3.1, KT = 1.34, INCL = -24 * Math.PI / 180; let R = null;
// it waits 45 m ahead, then keeps 27 m ahead, and at the end it stops and lets the kart go underneath
const PARTE = 36, FINE = 223, FRENA = 30; export const PASSA = FINE + 27 + FRENA / 2;
const dove = x => x < 0 ? 45 : x < PARTE ? 45 + x * x / (2 * PARTE) : x < FINE ? x + 27 : x < FINE + FRENA ? x + 27 - (x - FINE) ** 2 / (2 * FRENA) : PASSA;
// in the half light of the tunnel the actors have a light of their own
const chiari = {}, chiaro = (own, rim) => chiari[own] ||= cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 }), own, rim);
const attore = (D, own, cella) => { const g = build(D, { shadow: false }); g.traverse(o => { if (!o.isMesh) return; if (!(o.userData.g.e > 0) && o.userData.g.a > 0.98) o.material = chiaro(own, 0.6); if (isMobile && cella) o.geometry = semplifica(o.geometry, cella, false, 0.9); }); return g; };
const nuvola = (a, b, c = '#12161f') => { const m = new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false, toneMapped: false, fog: false, map: tex(720, 260, (g, w, h) => { g.fillStyle = '#fffdf4'; g.strokeStyle = '#12161f'; g.lineWidth = 11; g.beginPath(); g.roundRect(12, 12, w - 24, h - 74, 54); g.fill(); g.stroke(); g.beginPath(); g.moveTo(w / 2 - 38, h - 64); g.lineTo(w / 2 - 6, h - 10); g.lineTo(w / 2 + 30, h - 64); g.fill(); g.stroke(); g.fillRect(w / 2 - 33, h - 78, 58, 16);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = c; const L = b ? [[a, 74], [b, 146]] : [[a, 104]]; for (const [t, y] of L) { let q = b ? 70 : 104; do g.font = `900 ${q}px Nunito, "Trebuchet MS", sans-serif`; while (g.measureText(t).width > w - 90 && --q > 20); g.fillText(t, w / 2, y); } }) }); const s = new THREE.Sprite(m); s.center.set(0.5, 0); s.renderOrder = 9; s.visible = false; return s; };
// the heart on the screen: a flat line, and then it beats
const cuoreM = () => new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 }, uV: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform float uT,uV; varying vec2 v; float o(float x){ x=fract(x); return .15*exp(-pow((x-.30)*20.,2.))-.25*exp(-pow((x-.43)*50.,2.))+exp(-pow((x-.48)*46.,2.))-.38*exp(-pow((x-.53)*46.,2.))+.26*exp(-pow((x-.72)*15.,2.)); }
  void main(){ float d=1.; for(int i=-3;i<=3;i++){ float x=v.x+float(i)*.006, y=.36+.50*uV*o(x*1.7-uT*1.5)+.012*sin(x*90.+uT*30.)*(1.-uV); d=min(d,abs(v.y-y)+abs(float(i))*.004); } vec2 g=abs(fract(v*vec2(10.,7.))-.5); vec3 c=vec3(.005,.05,.035)+vec3(.0,.10,.06)*step(.46,max(g.x,g.y)); vec3 k=mix(vec3(1.,.25,.15),vec3(.25,1.,.45),uV); c+=k*(smoothstep(.030,.008,d)+.35*exp(-d*22.)); gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}` });

export function rianimaPosa(G, D, A, fulmine) {
  const g = new THREE.Group(), att = new THREE.Group(), pedana = attore(D.lab_pedana, 0.30, 0.09), tavolo = attore(D.lab_tavolo, 0.30, 0.08), mostro = attore(D.lab_mostro, 0.40, 0.026), prof = attore(D.lab_prof, 0.52, 0.020);
  g.rotation.order = 'YXZ'; tavolo.position.set(2.7, Y, -0.95); tavolo.scale.setScalar(KT); mostro.scale.setScalar(KM); prof.scale.setScalar(KP); att.add(tavolo, mostro, prof); g.add(pedana, att);
  const m = new THREE.Mesh(new THREE.BoxGeometry(12.4, 1.55, 0.16), [0, 1, 2, 3].map(() => new THREE.MeshBasicMaterial({ color: 0x140a04 })).concat([4, 5].map(() => new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, map: tex(1536, 192, (c, w, h) => { c.fillStyle = '#0a0604'; c.fillRect(0, 0, w, h); c.strokeStyle = '#ffb02e'; c.lineWidth = 10; c.strokeRect(10, 10, w - 20, h - 20); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '900 108px Nunito, "Trebuchet MS", sans-serif'; c.shadowColor = '#ff7a1a'; c.shadowBlur = 18; c.fillStyle = '#ffd28a'; c.fillText('RIANIMAZIONE IN CORSO', w / 2, h / 2 + 6, w - 90); }) })))); m.position.set(0, 3.95, 3.92); g.add(m);
  const cuore = new THREE.Mesh(new THREE.PlaneGeometry(3.7, 2.7), cuoreM()); cuore.position.set(8.1, Y + 4.8, -1.62); g.add(cuore);
  const dice = [nuvola('Corrente', 'al massimo!'), nuvola('È VIVO!', 'È VIVOOO!', '#c02a1a'), nuvola('CIIIIIP!', '', '#1f7a4a')]; att.add(...dice); const ful = [0, 1, 2, 3].map(() => { const f = fulmine(); f.visible = false; G.add(f); return f; }); G.add(g); g.visible = false;
  R = { g, att, pedana, tavolo, mostro, prof, cuore, dice, ful, A, T: 0, scatto: 0, detto: 0, lampo: 0, dx: 0, u: 0, a: new V(), b: new V(), o: {}, B: A + 45 }; return R; }
export function rianimaVia() { R = null; }

// answers how strong the lightning is now (0..1), for the lamp of the tunnel
export function rianimaTick(dt, s, u, corre, fai, scocca) {
  if (!R) return 0; const x = s - R.A; R.g.visible = x > -190 && x < PASSA + 13; if (!R.g.visible) { for (const f of R.ful) f.visible = false; if (x < -190) R.detto = 0; return 0; } R.T += dt; const T = R.T, q = R.prof.userData.parts, m = R.mostro.userData.parts, B = R.B = R.A + dove(x);
  const leva = sstep(16, 32, x), scarica = sstep(32, 40, x) * (1 - sstep(84, 94, x)), occhi = sstep(76, 86, x), su = sstep(84, 116, x), ali = sstep(98, 124, x), avanti = sstep(FINE - 8, FINE + 26, x), viva = sstep(84, 93, x), corsa = sstep(0, PARTE, x) * (1 - sstep(FINE, FINE + FRENA, x));
  { const c = 1 - Math.exp(-dt * 2.6); R.u += (clamp(u * 0.3, -1.2, 1.2) * corsa - R.u) * c; R.dx += (-clamp(u * 0.3, -1.8, 1.8) * leva - R.dx) * c; const p = worldAt(B, R.u); pathAt(B, R.o); R.g.position.set(p.x, roadY(B) + 0.16 * Math.sin(T * 2.2), p.z); R.g.rotation.set(-0.035 * corsa + 0.01 * Math.sin(T * 1.7), R.o.h + Math.PI, 0.014 * Math.sin(T * 1.3)); R.att.position.x = R.dx; }
  R.cuore.material.uniforms.uT.value = T; R.cuore.material.uniforms.uV.value = occhi;
  // Frankencip: strapped down, shaken by the current, up on his feet; then he dances, and at the end he leans over the kart
  { const g = R.mostro, tr = scarica * 0.05 * Math.sin(T * 71), w = su * (1 - avanti), b = Math.sin(T * 5.4), bb = Math.abs(b); g.position.set(2.7 + 0.35 * b * w, Y + lerp(0.47, 0.04, su) + 0.6 * Math.sin(Math.PI * su) + 0.30 * bb * w, lerp(0.75, 2.05, su)); g.rotation.set(lerp(INCL, 0, su) + 0.46 * avanti + tr, 0.22 * Math.sin(T * 2.7) * w, tr * 0.7 + 0.13 * b * w, 'YXZ');
    m.palpebre.scale.y = 1 - 0.97 * occhi; m.palpebre.visible = occhi < 0.98; m.testa.rotation.set(0.35 * (1 - su) - 0.34 * avanti + 0.10 * Math.sin(T * 10.8) * w, 0.22 * Math.sin(T * 2.7 + 1) * w, -0.16 * b * w + tr); const f = 1.15 * ali, z = 0.55 * b * ali; m.ala_s.rotation.set(0, -f, -0.45 * (1 - ali) + 0.20 + z); m.ala_d.rotation.set(0, f, 0.45 * (1 - ali) - 0.20 + z); m.gamba_s.rotation.x = -0.75 * Math.max(0, b) * w; m.gamba_d.rotation.x = -0.75 * Math.max(0, -b) * w; }
  // the doctor: a last check, the lever, and then she cannot stand still
  { const g = R.prof, salto = viva * 1.25 * Math.abs(Math.sin(T * 7)), tira = leva * (1 - viva), lav = (1 - leva) * 0.35 * Math.sin(T * 9); g.position.set(-3.3 - 0.45 * tira, Y + salto, 1.3); g.rotation.set(0, lerp(lerp(0.75, -0.40, leva), 0.12 * Math.sin(T * 3.5), viva), 0.08 * Math.sin(T * 7) * viva);
    q.ala_s.rotation.set(-0.5 * (1 - viva), 0, lerp(0.1 + lav, 0.95 + 0.35 * Math.sin(T * 14), viva)); q.ala_d.rotation.set(-0.35 * tira, 0, lerp(lerp(-0.1 + lav, 0.55 - 0.95 * sstep(20, 32, x), tira), -0.95 - 0.35 * Math.sin(T * 14 + 0.6), viva)); R.pedana.userData.parts.leva.rotation.x = lerp(-0.7, 0.8, sstep(20, 32, x)); }
  const f = [x > 2 && x < 76, x >= 84 && x < 162, x >= 166 && x < PASSA - 6]; R.dice.forEach((o, i) => { o.visible = f[i]; if (!f[i]) return; const w = i === 2 ? R.mostro : R.prof, z = (i === 2 ? 1.05 : 1.12) * (1 + 0.05 * Math.sin(T * 12)); o.position.set(w.position.x + (i < 2 ? 0.4 : -0.6), Y + (i === 2 ? KM * 3.55 : KP * 2.32) + (i < 2 ? 0.4 : -1.1 * avanti), w.position.z + (i === 2 ? 1.6 : 0.5)); o.scale.set(9.6 * z, 3.47 * z, 1); });
  // from the vault to the antennas, from the copper arch to the head, from bolt to bolt; at the end from the platform to the kart
  if ((R.scatto -= dt) < 0) { R.scatto = 0.05; R.g.updateMatrixWorld(true); const forte = scarica > 0.05, saluto = x > PASSA - 13 && x < PASSA + 4, prova = x < 16 && Math.sin(T * 9) > 0.4; R.lampo = forte ? 0.35 + 0.65 * Math.random() : 0; R.ful.forEach((f, i) => { f.visible = (forte || saluto && i < 2 || prova && i === 2) && Math.random() > 0.12; if (!f.visible) return; const l = i & 1 ? 1 : -1;
    if (saluto) { const p = worldAt(s + 1, u); R.b.set(p.x, roadY(s) + 1.6, p.z); R.a.set(l * 8.3, Y - 2.3, 0); R.g.localToWorld(R.a); scocca(f, R.a, R.b, 0.12); return; }
    if (i < 2) { const p = worldAt(B - 2, l * -8.5); R.a.set(p.x, roadY(B) + 15.6, p.z); R.b.set(l * 0.36, 3.45, 0); R.mostro.localToWorld(R.b); } else if (i === 2) { R.a.set(-1.2 + 2.4 * Math.random(), 6.3, -2.6); R.tavolo.localToWorld(R.a); R.b.set(0, 3.2, 0.1); R.mostro.localToWorld(R.b); } else { R.a.set(-0.7, 2.0, 0.1); R.b.set(0.7, 2.0, 0.1); R.mostro.localToWorld(R.a); R.mostro.localToWorld(R.b); } scocca(f, R.a, R.b, i < 2 ? 0.15 : 0.08); }); }
  if (corre) { if (R.detto < 1 && x > 31) { R.detto = 1; fai.scossa?.(); } if (R.detto < 2 && x > 84) { R.detto = 2; fai.vivo?.(0); } if (R.detto < 3 && x > 166) { R.detto = 3; fai.vivo?.(1); } if (R.detto < 4 && x > PASSA - 6) { R.detto = 4; fai.passa?.(); } }
  return scarica > 0.05 ? R.lampo : 0; }
export const rianimaQui = () => R && R.g.visible && R.T > 0 ? R.B : null;
