// The laboratory from the future, the great experiment. Here time almost stops: the kart goes through a film as thin as soap and slows from 150 to 50,
// and above the road, on a gallery between the walls, the cockatiel doctor pulls the lever, lightning comes down from the vault and Frankencip, a bird
// stitched together out of ten different ones, opens his eyes, gets up and leans out to say hello. Then time starts again with a push.
// Models: art/blender/laboratorio_due.py. Everything follows the metres still to go (d), so nobody misses it at any speed.
import * as THREE from 'three';
import { worldAt, pathAt, roadY, isMobile, lerp, clamp, sstep, LAB } from './core.js';
import { build, cartoon } from './modelli.js';
import { semplifica } from './leggero.js';
import { tex, timeU } from './strade.js';
import { V as P3, barra, cubo, filo, mx, traliccio, unisci } from './mattoni.js';

const V = THREE.Vector3, Y = 6.62, ALZA = 0.95, KM = 2.3, KP = 3.1, KT = 1.34, INCL = -24 * Math.PI / 180; let R = null;
export const SCENA = LAB[0] + 128, CAMPO = [SCENA - 57, SCENA + 3]; // where the gallery is; from where to where time is slow
// how strongly time is held back at this metre (0 = not at all), and what it does to a speed; the same for the player and for the rivals
export const campoTempo = s => s > CAMPO[0] && s < CAMPO[1] ? Math.min(1, (s - CAMPO[0]) / 4, (CAMPO[1] - s) / 3) : 0;
export const rallenta = (s, v, dt, q = 3.4) => { const k = campoTempo(s); return k > 0 && v > 9.6 ? lerp(v, 9.6, 1 - Math.exp(-dt * q * k)) : v; };
export const sottoScena = s => sstep(SCENA - 24, SCENA - 7, s) * sstep(SCENA + 9, SCENA + 4, s); // the camera stoops to go under it
// in the half light of the tunnel the actors have a light of their own
const chiari = {}, chiaro = (own, rim) => chiari[own] ||= cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6 }), own, rim);
const attore = (D, own, cella, intero = false) => { const g = build(D, { shadow: false }); g.traverse(o => { if (!o.isMesh) return; if (!(o.userData.g.e > 0) && o.userData.g.a > 0.98) o.material = chiaro(own, 0.6); if (isMobile && cella && !intero) o.geometry = semplifica(o.geometry, cella, false, 0.9); if (intero) o.geometry.attributes.position.version ||= 1; /* (vista.js leaves it whole: a coarser shape would tear the stitches and the buttons) */ }); return g; };
export const nuvola = (a, b, c = '#12161f') => { const m = new THREE.SpriteMaterial({ transparent: true, depthWrite: false, depthTest: false, toneMapped: false, fog: false, map: tex(720, 260, (g, w, h) => { g.fillStyle = '#fffdf4'; g.strokeStyle = '#12161f'; g.lineWidth = 11; g.beginPath(); g.roundRect(12, 12, w - 24, h - 74, 54); g.fill(); g.stroke(); g.beginPath(); g.moveTo(w / 2 - 38, h - 64); g.lineTo(w / 2 - 6, h - 10); g.lineTo(w / 2 + 30, h - 64); g.fill(); g.stroke(); g.fillRect(w / 2 - 33, h - 78, 58, 16);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = c; const L = b ? [[a, 74], [b, 146]] : [[a, 104]]; for (const [t, y] of L) { let q = b ? 70 : 104; do g.font = `900 ${q}px Nunito, "Trebuchet MS", sans-serif`; while (g.measureText(t).width > w - 90 && --q > 20); g.fillText(t, w / 2, y); } }) }); const s = new THREE.Sprite(m); s.center.set(0.5, 0); s.renderOrder = 9; s.visible = false; return s; };
// the heart on the screen: a flat line, and then it beats
const cuoreM = () => new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 }, uV: { value: 0 } }, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform float uT,uV; varying vec2 v; float o(float x){ x=fract(x); return .15*exp(-pow((x-.30)*20.,2.))-.25*exp(-pow((x-.43)*50.,2.))+exp(-pow((x-.48)*46.,2.))-.38*exp(-pow((x-.53)*46.,2.))+.26*exp(-pow((x-.72)*15.,2.)); }
  void main(){ float d=1.; for(int i=-3;i<=3;i++){ float x=v.x+float(i)*.006, y=.36+.50*uV*o(x*1.7-uT*1.5)+.012*sin(x*90.+uT*30.)*(1.-uV); d=min(d,abs(v.y-y)+abs(float(i))*.004); } vec2 g=abs(fract(v*vec2(10.,7.))-.5); vec3 c=vec3(.005,.05,.035)+vec3(.0,.10,.06)*step(.46,max(g.x,g.y)); vec3 k=mix(vec3(1.,.25,.15),vec3(.25,1.,.45),uV); c+=k*(smoothstep(.030,.008,d)+.35*exp(-d*22.)); gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}` });

// the film between normal time and slow time: soap colours, rings that close in on the middle, and a splash of rings where the kart went through
const pellicola = () => new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, fog: false, toneMapped: false, uniforms: { uT: timeU, uO: { value: new V(0, 1.6, 9) }, uA: { value: 1 } }, vertexShader: 'varying vec2 p; uniform vec3 uO; void main(){ p=position.xy*vec2(22.1,16.9); vec3 q=position; float d=length(p-uO.xy); q.z+=1.1*sin(d*1.1-uO.z*11.)*exp(-d*.10-uO.z*1.5); gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.); }',
  fragmentShader: `uniform float uT,uA; uniform vec3 uO; varying vec2 p; void main(){ float d=length(p-vec2(0.,5.)), b=length(p/vec2(22.1,16.9)), e=length(p-uO.xy);
  float sp=.55*sin(p.x*.21+uT*.5)+.45*sin(p.y*.33-uT*.37+p.x*.09)+d*.05; vec3 c=.62+.38*cos(6.2832*(sp+vec3(0.,.33,.62)));
  float an=smoothstep(.90,1.,sin(d*.95+uT*2.4)), on=sin(e*1.5-uO.z*12.)*exp(-e*.09-uO.z*1.4), bo=smoothstep(.72,1.,b);
  float a=.11+.26*bo+.15*an+.55*max(0.,on); gl_FragColor=vec4(mix(c,vec3(.75,.97,1.),.35+.4*an),a*uA);\n#include <colorspace_fragment>\n}` });

export function rianimaPosa(G, D, fulmine) {
  const g = new THREE.Group(), att = new THREE.Group(), pedana = attore(D.lab_pedana, 0.30, 0.09), tavolo = attore(D.lab_tavolo, 0.30, 0.08), mostro = attore(D.lab_mostro, 0.40, 0.026, true), prof = attore(D.lab_prof, 0.52, 0.020, true), o = {};
  tavolo.position.set(2.7, Y, -0.95); tavolo.scale.setScalar(KT); mostro.scale.setScalar(KM); prof.scale.setScalar(KP); att.add(tavolo, mostro, prof); g.add(pedana, att);
  { const p = worldAt(SCENA, 0); pathAt(SCENA, o); g.position.set(p.x, roadY(SCENA) + ALZA, p.z); g.rotation.y = o.h + Math.PI; }
  // the gallery: two walkways from the walls, their posts and rails, and four cables up to the vault
  { const L = [], A = [], ferro = 0x4a5568, scuro = 0x232b38; for (const d of [1, -1]) { L.push([cubo, mx(d * 13.9, Y - 0.32, 0, 11.6, 0.5, 4.4), ferro], [cubo, mx(d * 13.9, Y - 0.72, 0, 11.6, 0.35, 1.2), scuro]); A.push([cubo, mx(d * 13.9, Y - 0.32, 2.24, 11.4, 0.17, 0.08), 0x7fe8ff]); for (const z of [2.0, -2.0]) { L.push(barra(P3(d * 8.4, Y + 1.35, z), P3(d * 19.6, Y + 1.35, z), 0.075, 0xffb52e), barra(P3(d * 8.4, Y + 0.75, z), P3(d * 19.6, Y + 0.75, z), 0.045, ferro)); for (let i = 0; i < 5; i++) L.push(barra(P3(d * (8.4 + i * 2.8), Y - 0.1, z), P3(d * (8.4 + i * 2.8), Y + 1.35, z), 0.06, ferro)); }
      L.push(...traliccio(P3(d * 15.4, -ALZA - 0.4, 0), P3(d * 15.4, Y - 0.6, 0), 1.25, 1.5, 0.10, ferro), [cubo, mx(d * 15.4, -ALZA + 0.35, 0, 2.3, 1.3, 2.3), scuro], barra(P3(d * 14.9, Y - 2.6, 0), P3(d * 10.6, Y - 0.6, 0), 0.13, ferro)); for (const z of [2.9, -2.9]) L.push(barra(P3(d * 7.9, Y - 0.2, z), P3(d * 8.7, 15.0, z), 0.055, 0x9aa6b8, 0, filo)); }
    const m = new THREE.Mesh(unisci(L), cartoon(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.45 }), 0.30, 0.5)), l = new THREE.Mesh(unisci(A), new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false, fog: false })); g.add(m, l); }
  const m = new THREE.Mesh(new THREE.BoxGeometry(12.4, 1.55, 0.16), [0, 1, 2, 3].map(() => new THREE.MeshBasicMaterial({ color: 0x140a04 })).concat([4, 5].map(() => new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, map: tex(1536, 192, (c, w, h) => { c.fillStyle = '#0a0604'; c.fillRect(0, 0, w, h); c.strokeStyle = '#ffb02e'; c.lineWidth = 10; c.strokeRect(10, 10, w - 20, h - 20); c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = '900 108px Nunito, "Trebuchet MS", sans-serif'; c.shadowColor = '#ff7a1a'; c.shadowBlur = 18; c.fillStyle = '#ffd28a'; c.fillText('RIANIMAZIONE IN CORSO', w / 2, h / 2 + 6, w - 90); }) })))); m.position.set(0, 3.95, 3.92); g.add(m);
  const cuore = new THREE.Mesh(new THREE.PlaneGeometry(3.7, 2.7), cuoreM()); cuore.position.set(8.1, Y + 4.8, -1.62); g.add(cuore);
  const dice = [nuvola('È VIVO!', '', '#c02a1a'), nuvola('CIIIIIP!', '', '#1f7a4a')]; att.add(...dice); const ful = [0, 1, 2, 3].map(() => { const f = fulmine(); f.visible = false; G.add(f); return f; }); G.add(g); g.visible = false;
  // the two films
  const mezza = new THREE.CircleGeometry(1, 40, 0, Math.PI), veli = CAMPO.map(s => { const v = new THREE.Mesh(mezza, pellicola()), p = worldAt(s, 0); pathAt(s, o); v.position.set(p.x, roadY(s) + 0.05, p.z); v.rotation.y = o.h + Math.PI; v.scale.set(22.1, 16.9, 1); v.renderOrder = 7; G.add(v); return v; });
  R = { g, att, pedana, tavolo, mostro, prof, cuore, dice, ful, veli, T: 0, scatto: 0, detto: 0, lampo: 0, s0: 0, a: new V(), b: new V() }; return R; }
export function rianimaVia() { R = null; }

// answers how strong the lightning is now (0..1), for the lamp of the tunnel
export function rianimaTick(dt, s, u, corre, fai, scocca) {
  if (!R) return 0; const d = SCENA - s, qui = d < 190 && d > -16; R.g.visible = qui; R.veli.forEach((v, i) => { v.visible = d < 190 && s < CAMPO[i] + 12; const o = v.material.uniforms.uO.value; o.z = Math.min(9, o.z + dt); if (R.s0 < CAMPO[i] && s >= CAMPO[i] && s - R.s0 < 8) { o.set(-u, 1.5, 0); if (corre) fai.film?.(i); } }); R.s0 = s; fai.campo?.(corre ? campoTempo(s) : 0);
  if (!qui) { for (const f of R.ful) f.visible = false; if (d > 190) R.detto = 0; return 0; } R.T += dt; const T = R.T, q = R.prof.userData.parts, m = R.mostro.userData.parts;
  const leva = sstep(58, 51, d), scarica = sstep(51, 48, d) * sstep(33, 36, d), occhi = sstep(38, 34, d), su = sstep(35, 26, d), ali = sstep(30, 22, d), avanti = sstep(22, 12, d), viva = sstep(35, 32, d);
  R.cuore.material.uniforms.uT.value = T; R.cuore.material.uniforms.uV.value = occhi;
  // Frankencip: strapped down, shaken by the current, up on his feet; then he dances, looks at who is coming and leans over the kart
  { const g = R.mostro, tr = scarica * 0.05 * Math.sin(T * 71), w = su * (1 - avanti), b = Math.sin(T * 5.4), bb = Math.abs(b), gu = clamp(Math.atan2(-u - 2.7, Math.max(d, 5)), -0.6, 0.6) * su; g.position.set(2.7 + 0.35 * b * w, Y + lerp(0.47, 0.04, su) + 0.6 * Math.sin(Math.PI * su) + 0.30 * bb * w, lerp(0.75, 2.05, su)); g.rotation.set(lerp(INCL, 0, su) + 0.46 * avanti + tr, 0.22 * Math.sin(T * 2.7) * w + 0.5 * gu, tr * 0.7 + 0.13 * b * w, 'YXZ');
    m.palpebre.scale.y = 1 - 0.97 * occhi; m.palpebre.visible = occhi < 0.98; m.testa.rotation.set(0.35 * (1 - su) - 0.30 * avanti + 0.10 * Math.sin(T * 10.8) * w, 0.22 * Math.sin(T * 2.7 + 1) * w + 0.5 * gu, -0.16 * b * w + tr); const f = 1.15 * ali, z = 0.55 * b * ali; m.ala_s.rotation.set(0, -f, -0.45 * (1 - ali) + 0.20 + z); m.ala_d.rotation.set(0, f, 0.45 * (1 - ali) - 0.20 + z); m.gamba_s.rotation.x = -0.75 * Math.max(0, b) * w; m.gamba_d.rotation.x = -0.75 * Math.max(0, -b) * w; }
  // the doctor: a last check, the lever, and then she cannot stand still
  { const g = R.prof, salto = viva * 1.25 * Math.abs(Math.sin(T * 7)), tira = leva * (1 - viva), lav = (1 - leva) * 0.35 * Math.sin(T * 9); g.position.set(-3.3 - 0.45 * tira, Y + salto, 1.3); g.rotation.set(0, lerp(lerp(0.75, -0.40, leva), 0.12 * Math.sin(T * 3.5), viva), 0.08 * Math.sin(T * 7) * viva);
    q.ala_s.rotation.set(-0.5 * (1 - viva), 0, lerp(0.1 + lav, 0.95 + 0.35 * Math.sin(T * 14), viva)); q.ala_d.rotation.set(-0.35 * tira, 0, lerp(lerp(-0.1 + lav, 0.55 - 0.95 * sstep(57, 51, d), tira), -0.95 - 0.35 * Math.sin(T * 14 + 0.6), viva)); R.pedana.userData.parts.leva.rotation.x = lerp(-0.7, 0.8, sstep(57, 51, d)); }
  const f = [d <= 34 && d > 21, d <= 21 && d > 6]; R.dice.forEach((o, i) => { o.visible = f[i]; if (!f[i]) return; const w = R.prof, z = (i ? 0.80 : 0.92) * (1 + 0.05 * Math.sin(T * 12)); if (i) o.position.set(6.3, Y + 3.7, 3.4); else o.position.set(w.position.x + 1.5, Y + KP * 2.32 + 0.4, w.position.z + 0.5); o.scale.set(9.6 * z, 3.47 * z, 1); });
  // from the vault to the antennas, from the copper arch to the head, from bolt to bolt; at the end from the gallery to the kart
  if ((R.scatto -= dt) < 0) { R.scatto = 0.05; R.g.updateMatrixWorld(true); const forte = scarica > 0.05, saluto = d < 6 && d > -4, prova = d > 54 && d < 120 && Math.sin(T * 9) > 0.4; R.lampo = forte ? 0.35 + 0.65 * Math.random() : 0; R.ful.forEach((f, i) => { f.visible = (forte || saluto && i < 2 || prova && i === 2) && Math.random() > 0.12; if (!f.visible) return; const l = i & 1 ? 1 : -1;
    if (saluto) { const p = worldAt(s + 1, u); R.b.set(p.x, roadY(s) + 1.6, p.z); R.a.set(l * 8.3, Y - 2.3, 0); R.g.localToWorld(R.a); scocca(f, R.a, R.b, 0.12); return; }
    if (i < 2) { const p = worldAt(SCENA - 2, l * -8.5); R.a.set(p.x, roadY(SCENA) + 15.6, p.z); R.b.set(l * 0.36, 3.45, 0); R.mostro.localToWorld(R.b); } else if (i === 2) { R.a.set(-1.2 + 2.4 * Math.random(), 6.3, -2.6); R.tavolo.localToWorld(R.a); R.b.set(0, 3.2, 0.1); R.mostro.localToWorld(R.b); } else { R.a.set(-0.7, 2.0, 0.1); R.b.set(0.7, 2.0, 0.1); R.mostro.localToWorld(R.a); R.mostro.localToWorld(R.b); } scocca(f, R.a, R.b, i < 2 ? 0.15 : 0.08); }); }
  if (corre) { if (R.detto < 1 && d < 51) { R.detto = 1; fai.scossa?.(); } if (R.detto < 2 && d < 34) { R.detto = 2; fai.vivo?.(0); } if (R.detto < 3 && d < 21) { R.detto = 3; fai.vivo?.(1); } if (R.detto < 4 && s > CAMPO[1]) { R.detto = 4; fai.passa?.(); } }
  return scarica > 0.05 ? R.lampo : 0; }
export const rianimaQui = () => R && R.g.visible && R.T > 0 ? SCENA : null;
