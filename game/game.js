import * as THREE from 'three';
import { isMobile, $, lerp, clamp, sstep, renderer, scene, camera, DS, pathAt, worldAt, project, roadY, heightAt, groundAt } from './core.js';
import { chunks, CH, buildChunk, boats, foamMat, water, floor, sky, clouds, sun, sunDir, waterU, swayU, applyTime, TIMES } from './world.js';
import { car, body, wheels, steeringWheel, flames, driver, passenger, poseArms, birds, dolphins, emit, updateParts, makeMillet, makePad, padTex } from './actors.js';

const showErr = m => { const e = $('err'); e.style.display = 'block'; e.textContent = 'Errore: ' + m; };
addEventListener('error', e => showErr(e.message));

// ---------- audio ----------
let AC = null, eng = null, soundOn = true;
function initAudio() {
  try {
    AC = new (window.AudioContext || window.webkitAudioContext)();
    const master = AC.createGain(); master.gain.value = 0.5; master.connect(AC.destination);
    const lp = AC.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 500; lp.connect(master);
    const eg = AC.createGain(); eg.gain.value = 0.07; eg.connect(lp);
    const o1 = AC.createOscillator(); o1.type = 'sawtooth'; const o2 = AC.createOscillator(); o2.type = 'square'; o1.connect(eg); o2.connect(eg); o1.start(); o2.start();
    const nb = AC.createBuffer(1, AC.sampleRate * 3, AC.sampleRate), d = nb.getChannelData(0); let l = 0; for (let i = 0; i < d.length; i++) { l = (l + 0.02 * (Math.random() * 2 - 1)) / 1.02; d[i] = l * 3.5; }
    const ns = AC.createBufferSource(); ns.buffer = nb; ns.loop = true; const ng = AC.createGain(); ng.gain.value = 0.22; ns.connect(ng); ng.connect(master); ns.start();
    const lfo = AC.createOscillator(); lfo.frequency.value = 0.12; const lg = AC.createGain(); lg.gain.value = 0.14; lfo.connect(lg); lg.connect(ng.gain); lfo.start();
    const wb = AC.createBuffer(1, AC.sampleRate, AC.sampleRate), wd = wb.getChannelData(0); for (let i = 0; i < wd.length; i++) wd[i] = Math.random() * 2 - 1;
    const ws = AC.createBufferSource(); ws.buffer = wb; ws.loop = true; const bp = AC.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 2400; bp.Q.value = 8; const sg = AC.createGain(); sg.gain.value = 0; ws.connect(bp); bp.connect(sg); sg.connect(master); ws.start();
    eng = { o1, o2, lp, master, sg };
  } catch (e) { AC = null; }
}
function beep(f0, f1, dur, vol = 0.06, type = 'sine') {
  if (!AC || !soundOn) return; const t = AC.currentTime, o = AC.createOscillator(), g = AC.createGain(); o.type = type;
  o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vol, t + 0.015); g.gain.linearRampToValueAtTime(0, t + dur); o.connect(g); g.connect(eng.master); o.start(t); o.stop(t + dur + 0.02);
}
const chirp = () => { const f = 2200 + Math.random() * 1400; beep(f, f * 1.35, 0.1); setTimeout(() => beep(f * 1.2, f * 0.9, 0.12), 120); };

// ---------- input ----------
const keys = {}, pad = {};
let timeIdx = 0, camMode = 0, started = false;
const CAMS = ['Dietro', 'Frontale', 'Laterale', 'Calopsita'];
const cycleCam = () => { camMode = (camMode + 1) % CAMS.length; $('bCam').textContent = 'Visuale: ' + CAMS[camMode]; };
const cycleTime = () => { timeIdx = (timeIdx + 1) % TIMES.length; $('bTime').textContent = applyTime(timeIdx); };
const toggleSound = () => { soundOn = !soundOn; $('bSnd').textContent = soundOn ? 'Audio sì' : 'Audio no'; if (eng) eng.master.gain.value = soundOn ? 0.5 : 0; };
addEventListener('keydown', e => {
  if (['ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'Space'].includes(e.code)) e.preventDefault();
  if (!keys[e.code]) { if (e.code === 'KeyC') cycleCam(); if (e.code === 'KeyT') cycleTime(); if (e.code === 'KeyM') toggleSound(); if (!started && e.code === 'Enter') $('go').click(); }
  keys[e.code] = true;
});
addEventListener('keyup', e => { keys[e.code] = false; });
addEventListener('blur', () => { for (const k in keys) keys[k] = false; for (const k in pad) pad[k] = false; });
for (const [id, k] of [['pL', 'L'], ['pR', 'R'], ['pD', 'D'], ['pD2', 'D2']]) {
  const el = $(id);
  const on = e => { e.preventDefault(); pad[k] = true; el.classList.add('on'); try { el.setPointerCapture(e.pointerId); } catch (_) { } };
  const off = e => { e.preventDefault(); pad[k] = false; el.classList.remove('on'); };
  el.addEventListener('pointerdown', on); el.addEventListener('pointerup', off); el.addEventListener('pointercancel', off); el.addEventListener('lostpointercapture', off);
}
$('bCam').onclick = cycleCam; $('bTime').onclick = cycleTime; $('bSnd').onclick = toggleSound;
// ---- kart-style start: 3, 2, 1, VIA! — hold during "2" for a rocket start ----
let phase = 'menu', countT = 0, holdFrom = -1, stall = 0, lastNum = -1;
const touches = new Set();
addEventListener('pointerdown', e => { if (phase === 'count') touches.add(e.pointerId); });
addEventListener('pointerup', e => touches.delete(e.pointerId));
addEventListener('pointercancel', e => touches.delete(e.pointerId));
const holdingStart = () => touches.size > 0 || keys.ArrowUp || keys.KeyW || keys.Space || keys.KeyX;
function showCount(t, col) { const c = $('count'); c.textContent = t; c.style.color = col; c.classList.remove('pop'); void c.offsetWidth; c.classList.add('pop'); }
$('go').onclick = () => {
  if (phase !== 'menu') return;
  phase = 'count'; countT = 0; lastNum = -1; holdFrom = -1;
  $('start').classList.add('hide'); $('countWrap').classList.add('show');
  if (!isMobile) $('countTip').textContent = 'Tieni premuto Spazio (o ↑) sul 2 per la partenza turbo!';
  initAudio(); if (AC && AC.state === 'suspended') AC.resume();
};
function updateCount(dt) {
  countT += dt;
  const h = holdingStart();
  if (h && holdFrom < 0) holdFrom = countT; if (!h) holdFrom = -1;
  const n = Math.floor(countT);
  if (n !== lastNum && n < 3) { lastNum = n; showCount(String(3 - n), ['#ff5a4a', '#ffc93a', '#7be36b'][n]); beep(440, 440, 0.18, 0.12, 'square'); }
  if (countT >= 3) {
    lastNum = 3; showCount('VIA!', '#ffffff'); beep(880, 880, 0.45, 0.14, 'square');
    setTimeout(() => $('countWrap').classList.remove('show'), 700);
    phase = 'race'; started = true;
    if (holdFrom >= 0 && holdFrom >= 0.85 && holdFrom <= 2.35) { st.boost = 1.6; st.v = 22; flash('Partenza turbo!', '#ffb347'); beep(300, 1000, 0.5, 0.1, 'sawtooth'); cheerT = 1.6; }
    else if (holdFrom >= 0 && holdFrom < 0.85) { stall = 1.1; flash('Troppo presto!', '#ff6b5a'); }
  }
}


// ---------- car state ----------
const P0 = pathAt(30, {});
const st = { x: P0.x - Math.cos(P0.h) * 2.2, z: P0.z + Math.sin(P0.h) * 2.2, y: P0.y, h: P0.h, v: 0, s: 30, u: -2.2, steer: 0, slip: 0, drift: 0, dDir: 0, charge: 0, boost: 0, hopY: 0, hopV: 0, seeds: 0, dist: 0, wheelA: 0 };
const tmp = {}, fwd = new THREE.Vector3(), left = new THREE.Vector3(), carW = new THREE.Vector3(), tv = new THREE.Vector3();
const extras = { foamMat, makeMillet, makePad, tmp: {} };
const DRIFT_COLS = [null, 0x4fb2ff, 0xff9a1f, 0xd45bff];
const driftLevel = c => c > 3.4 ? 3 : c > 2.0 ? 2 : c > 0.9 ? 1 : 0;
function flash(text, color) { const d = $('drift'); d.textContent = text; d.style.color = color; d.style.opacity = 1; clearTimeout(flash.t); flash.t = setTimeout(() => d.style.opacity = 0, 900); }

function updateChunks(buildAll) {
  const c0 = Math.floor(st.s / DS / CH); let built = 0;
  const AHEAD = isMobile ? 5 : 7;
  for (let c = c0 - 1; c <= c0 + AHEAD; c++) if (c >= 0 && !chunks.has(c) && (buildAll || built < 1 || Math.abs(c - c0) <= 1)) { chunks.set(c, buildChunk(c, extras)); built++; }
  for (const [c, g] of chunks) if (c < c0 - 2 || c > c0 + AHEAD + 1) {
    scene.remove(g); g.traverse(o => { if (o.geometry && !o.userData.keep && !o.isSprite) o.geometry.dispose(); }); chunks.delete(c);
    for (let i = boats.length - 1; i >= 0; i--) if (!boats[i].parent || !boats[i].parent.parent) boats.splice(i, 1);
  }
}

// ---------- dolphins ----------
function respawnPod(pod, s0) {
  const base = s0 + 120 + Math.random() * 260, u = 55 + Math.random() * 70;
  for (const d of dolphins) if (d.userData.st.pod === pod) { const q = d.userData.st; q.s = base + q.k * 3 + Math.random() * 2; q.u = u + (q.k - 1) * 3.5; q.t = -q.k * 0.35 - Math.random() * 0.3; q.period = 2.6 + Math.random() * 0.6; q.spd = 9 + Math.random() * 2; }
}
respawnPod(0, 0); respawnPod(1, 200);
function splash(p) { for (let i = 0; i < 12; i++) emit(tv.set(p.x + (Math.random() - .5), 0.2, p.z + (Math.random() - .5)), new THREE.Vector3((Math.random() - .5) * 2.5, 2 + Math.random() * 3.5, (Math.random() - .5) * 2.5), 0xffffff, 0.7, 1, false, 9.8); }

// ---------- loop ----------
let last = performance.now(), T = 0, turnTimer = 6, turnState = null, pTurnTimer = 11, pTurn = null, chirpT = 2, cheerT = 0;
const camPos = new THREE.Vector3(), camLook = new THREE.Vector3(), camTarget = new THREE.Vector3(), lookTarget = new THREE.Vector3();
let camYaw = st.h, firstCam = true;
$('bTime').textContent = applyTime(0);
updateChunks(true);

function frame(now) {
  requestAnimationFrame(frame);
  const dt = Math.min(0.05, (now - last) / 1000); last = now; T += dt;
  // ---- input ----
  if (phase === 'count') updateCount(dt);
  if (stall > 0) stall -= dt;
  const gas = started && stall <= 0; // once moving the car never stops
  const brake = false;
  const lf = keys.ArrowLeft || keys.KeyA || pad.L, rt = keys.ArrowRight || keys.KeyD || pad.R;
  const driftBtn = started && (keys.Space || keys.ShiftLeft || keys.ShiftRight || keys.KeyZ || pad.D || pad.D2);
  const steerIn = started ? (lf ? 1 : 0) - (rt ? 1 : 0) : 0;
  st.steer = lerp(st.steer, steerIn, 1 - Math.exp(-dt * 10));
  const offroad = Math.abs(st.u) > 4.9;
  // ---- drift: hop, then slide while held; release for a turbo ----
  if (driftBtn && !st.drift && !st.wasDrift && st.hopY <= 0.001 && st.v > 2) { st.hopV = 3.4; st.hopY = 0.001; }
  st.wasDrift = driftBtn;
  if (driftBtn && !st.drift && Math.abs(steerIn) > 0 && st.v > 11) { st.drift = 1; st.dDir = Math.sign(steerIn); st.charge = 0; }
  if (st.drift && (!driftBtn || st.v < 8)) {
    const lvl = driftLevel(st.charge);
    if (lvl && st.v >= 8) { st.boost = Math.max(st.boost, [0, 0.7, 1.25, 1.9][lvl]); flash(['', 'Turbo!', 'Super turbo!', 'Ultra turbo!'][lvl], ['', '#7cc8ff', '#ffb347', '#e08bff'][lvl]); beep(300, 900, 0.35, 0.08, 'sawtooth'); cheerT = 1.4; }
    st.drift = 0; st.dDir = 0; st.charge = 0;
  }
  // ---- speed ----
  let maxV = 38 * Math.min(1.12, 1 + st.seeds * 0.004);
  if (offroad) maxV *= 0.45;
  if (st.boost > 0) { maxV = 54; st.boost -= dt; }
  if (gas) st.v += (st.boost > 0 ? 40 : 15) * dt * clamp(1 - st.v / maxV, -1.5, 1);
  else if (st.boost > 0) st.v += 30 * dt * clamp(1 - st.v / maxV, -1, 1);
  else st.v -= Math.sign(st.v) * 5 * dt;
  if (brake) st.v -= (st.v > 0 ? 28 : 8) * dt;
  if (st.v > maxV) st.v = lerp(st.v, maxV, dt * 1.5);
  st.v = clamp(st.v, -9, 60);
  if (!started && Math.abs(st.v) < 0.3) st.v = 0;
  // ---- steering ----
  const vf = clamp(Math.abs(st.v) / 10, 0, 1) * (st.v < 0 ? -1 : 1);
  let yawRate;
  if (st.drift) {
    const into = st.steer * st.dDir;
    yawRate = st.dDir * (0.85 + 0.55 * into) * 1.15;
    st.charge += dt * (1 + 0.8 * Math.max(0, into));
    st.slip = lerp(st.slip, st.dDir * (0.38 + 0.12 * into), dt * 6);
  } else { yawRate = st.steer * 1.55 / (1 + Math.abs(st.v) / 70) * vf; st.slip = lerp(st.slip, 0, dt * 6); }
  st.h += yawRate * dt;
  // ---- move along heading ----
  fwd.set(Math.sin(st.h), 0, Math.cos(st.h));
  const mv = st.h - st.slip * 0.35;
  st.x += Math.sin(mv) * st.v * dt; st.z += Math.cos(mv) * st.v * dt;
  const pr = project(st.x, st.z, st.s); const dS = pr.s - st.s; st.s = pr.s; st.u = pr.u; st.dist += Math.max(0, dS);
  if (st.u > 10.5 || st.u < -8.8 || st.s < 4) {
    const cu = clamp(st.u, -8.8, 10.5), p = worldAt(Math.max(4, st.s), cu), sideSign = st.u > 0 ? 1 : -1; st.x = p.x; st.z = p.z; st.u = cu;
    const rel = st.h - pr.h;
    if (Math.sin(rel) * sideSign > 0) {
      st.h = pr.h - rel * 0.4; st.v *= 0.75;
      if (st.v > 6) { for (let i = 0; i < 6; i++) emit(tv.set(st.x, st.y + 0.5, st.z), new THREE.Vector3((Math.random() - .5) * 3, 2 + Math.random() * 2, (Math.random() - .5) * 3), 0xe8dcc0, 0.7, 0.8, false, 6); beep(120, 60, 0.15, 0.08, 'square'); }
    }
  }
  // ---- height, hop, attitude ----
  const gy = groundAt(st.s, st.u);
  st.hopV -= 22 * dt; st.hopY = Math.max(0, st.hopY + st.hopV * dt); if (st.hopY === 0) st.hopV = 0;
  st.y = lerp(st.y, gy, 1 - Math.exp(-dt * 18));
  carW.set(st.x, st.y + st.hopY, st.z); car.position.copy(carW);
  const gF = groundAt(st.s + 2, st.u), gB = groundAt(st.s - 2, st.u), gL = groundAt(st.s, st.u + 0.9), gR = groundAt(st.s, st.u - 0.9);
  const pitch = -Math.atan2(gF - gB, 4) * Math.cos(st.h - pr.h), roll = Math.atan2(gL - gR, 1.8) * 0.6;
  car.rotation.set(pitch, st.h + st.slip, 0, 'YXZ');
  body.rotation.z = lerp(body.rotation.z, roll - st.steer * 0.03 * Math.min(1, st.v / 20) - st.slip * 0.12, dt * 6);
  body.position.y = offroad && st.v > 5 ? (Math.random() - 0.5) * 0.03 : 0;
  for (const w of wheels) { w.w.rotation.x += st.v * dt / 0.36; if (w.front) w.piv.rotation.y = st.steer * 0.4 - st.slip * 0.6; }
  st.wheelA = lerp(st.wheelA, st.steer * 1.4 + st.slip * 1.2, dt * 10);
  steeringWheel.rotation.set(-0.5, 0, st.wheelA, 'XYZ');
  left.set(Math.cos(st.h), 0, -Math.sin(st.h));
  car.updateMatrixWorld();
  // ---- sparks, dust, flames ----
  const lvl = st.drift ? driftLevel(st.charge) : 0;
  for (const w of wheels) if (!w.front) {
    const wp = new THREE.Vector3(w.x, 0.05, w.z).applyMatrix4(car.matrixWorld);
    if (lvl) for (let k = 0; k < 2; k++) emit(wp, new THREE.Vector3((Math.random() - .5) * 2, 1 + Math.random() * 2.2, (Math.random() - .5) * 2).addScaledVector(fwd, -2), DRIFT_COLS[lvl], 0.28 + lvl * 0.05, 0.35, true, 9);
    if ((st.drift && Math.random() < 0.6) || (offroad && st.v > 8 && Math.random() < 0.5)) emit(wp, new THREE.Vector3(Math.random() - .5, 0.6 + Math.random(), Math.random() - .5).addScaledVector(fwd, -1), offroad ? 0xd9c9a0 : 0xdddddd, 0.9, 0.9, false, -0.5);
  }
  for (const f of flames) { const s = st.boost > 0 ? 1 + Math.random() * 0.4 : 0.001; f.scale.set(s, s, s * (1.2 + Math.random() * 0.6)); }
  // ---- items ----
  for (const [, g] of chunks) for (const it of g.userData.items || []) {
    if (it.taken) continue;
    if (it.kind === 'millet') { it.m.rotation.y = T * 2 + it.s; it.m.position.y = roadY(it.s) + 1.0 + Math.sin(T * 3 + it.s) * 0.12; }
    if (Math.abs(it.s - st.s) < 2.4 && Math.abs(it.u - st.u) < (it.kind === 'pad' ? 1.9 : 1.4) && st.hopY < 1.5) {
      if (it.kind === 'millet') { it.taken = true; it.m.visible = false; st.seeds++; $('seedN').textContent = st.seeds; chirp(); for (let i = 0; i < 10; i++) emit(it.m.position, new THREE.Vector3((Math.random() - .5) * 4, 2 + Math.random() * 3, (Math.random() - .5) * 4), 0xffd75a, 0.35, 0.6, true, 8); }
      else if (st.boost < 0.6) { st.boost = 1.3; st.v = Math.max(st.v, 40); flash('Turbo!', '#ffd23f'); beep(400, 1200, 0.3, 0.07, 'sawtooth'); cheerT = 1; }
    }
  }
  padTex.offset.y = (T * 1.6) % 1;
  // ---- characters ----
  turnTimer -= dt;
  if (!turnState && turnTimer < 0 && !st.drift) turnState = { t: 0, dur: 2.6 + Math.random() * 1.2 };
  if (turnState) { turnState.t += dt; const k = turnState.t / turnState.dur, e = Math.sin(Math.min(1, k) * Math.PI); driver.yaw = -2.3 * sstep(0, 0.25, k) * sstep(1, 0.75, k); driver.tw = -0.55 * e; driver.wave = sstep(0.1, 0.3, k) * sstep(0.95, 0.7, k); if (k >= 1) { turnState = null; turnTimer = 9 + Math.random() * 8; } }
  else { driver.yaw = 0.12 * Math.sin(T * 0.4) + st.steer * 0.25; driver.tw = 0; driver.wave = 0; }
  pTurnTimer -= dt;
  if (!pTurn && pTurnTimer < 0 && !turnState) pTurn = { t: 0, dur: 3 + Math.random() };
  if (pTurn) { pTurn.t += dt; const k = pTurn.t / pTurn.dur; passenger.yaw = 2.2 * sstep(0, 0.25, k) * sstep(1, 0.75, k); passenger.tw = 0.5 * Math.sin(Math.min(1, k) * Math.PI); passenger.wave = sstep(0.15, 0.35, k) * sstep(0.95, 0.7, k); if (k >= 1) { pTurn = null; pTurnTimer = 9 + Math.random() * 8; } }
  else { passenger.yaw = 0.45 * Math.sin(T * 0.23) * (0.5 + 0.5 * Math.sin(T * 0.11)) + st.steer * 0.2; passenger.tw = 0; passenger.wave = 0; }
  cheerT = Math.max(0, cheerT - dt);
  const cheer = sstep(0, 0.25, cheerT);
  for (const p of [driver, passenger]) {
    p.cheer = lerp(p.cheer, cheer, dt * 8);
    p.torso.rotation.y = p.tw; p.head.rotation.y = p.yaw - p.tw * 0.2; p.head.rotation.x = -0.05 + 0.04 * Math.sin(T * 2.1 + p.o.x) - p.cheer * 0.15;
    p.P.rotation.z = lerp(p.P.rotation.z, st.steer * 0.12 * Math.min(1, st.v / 15) + st.slip * 0.25, dt * 6);
    p.P.position.y = 0.68 + Math.sin(T * 11 + p.o.x) * 0.004 * st.v / 20 + (offroad ? (Math.random() - 0.5) * 0.02 : 0);
    for (const e of p.eyes) e.rotation.y = lerp(e.rotation.y, st.steer * 0.25, dt * 5);
    poseArms(p, T, p === driver ? st.wheelA : 0);
  }
  const hb = passenger.head.userData.back;
  if (hb) { hb.rotation.x = 0.15 + Math.min(0.55, Math.abs(st.v) * 0.013) + Math.sin(T * 9) * 0.05 * Math.min(1, st.v / 20); hb.rotation.z = Math.sin(T * 6.3) * 0.04 - st.slip * 0.2; }
  // ---- cockatiels ----
  const yawV = st.h + st.slip, bf = new THREE.Vector3(Math.sin(yawV), 0, Math.cos(yawV)), bl = new THREE.Vector3(Math.cos(yawV), 0, -Math.sin(yawV));
  for (const b of birds) {
    const p = b.userData.p, a = T * p.w * p.dir + p.ph;
    const np = carW.clone().addScaledVector(bl, Math.cos(a) * p.R).addScaledVector(bf, p.fz + Math.sin(a) * p.R * 0.7); np.y += p.hy + Math.sin(T * 0.9 + p.ph) * 0.8;
    const vel = np.clone().sub(b.position); b.position.copy(np); if (vel.lengthSq() > 1e-6) b.lookAt(np.clone().add(vel));
    for (const w of b.userData.wings) w.piv.rotation.z = w.sx * (Math.sin(T * p.fl + p.ph) * 0.9 + 0.2);
  }
  chirpT -= dt; if (chirpT < 0) { if (started) chirp(); chirpT = 2 + Math.random() * 5; }
  // ---- dolphins ----
  for (const pod of [0, 1]) if (dolphins.filter(d => d.userData.st.pod === pod).every(d => d.userData.st.s < st.s - 60 || d.userData.st.s > st.s + 900)) respawnPod(pod, st.s);
  for (const d of dolphins) {
    const q = d.userData.st; q.s += q.spd * dt; q.t += dt;
    const ph = ((q.t % q.period) + q.period) % q.period, jt = 1.25, p = worldAt(q.s, q.u); pathAt(q.s, tmp);
    let y, pit;
    if (q.t >= 0 && ph < jt) { const k = ph / jt; y = 9.2 * k * (1 - k) - 0.4; pit = Math.atan2((1 - 2 * k) * 9.2 / jt, q.spd); if (!q.inAir) { q.inAir = true; splash(p); } }
    else { if (q.inAir) { q.inAir = false; splash(p); } y = -1.4; pit = 0; }
    d.visible = y > -1.2 && q.t >= 0; d.position.set(p.x, y, p.z); d.rotation.set(-pit, tmp.h, 0, 'YXZ'); d.userData.tail.rotation.x = Math.sin(T * 8 + q.k) * 0.3;
  }
  updateParts(dt);
  for (const b of boats) { b.position.y = Math.sin(T * 1.2 + b.userData.ph) * 0.12; b.rotation.z = Math.sin(T * 0.9 + b.userData.ph) * 0.05; }
  updateChunks(false);
  // ---- camera ----
  const loc = (x, y, z, out) => out.copy(carW).addScaledVector(left, x).addScaledVector(fwd, z).add(tv.set(0, y, 0));
  let stiff = 6;
  camYaw = lerp(camYaw, st.h + st.slip * 0.45, 1 - Math.exp(-dt * 4));
  if (camMode === 0) {
    const look = clamp(-driver.yaw / 2.3, 0, 1) - clamp(passenger.yaw / 2.2, 0, 1);
    const cf = new THREE.Vector3(Math.sin(camYaw), 0, Math.cos(camYaw)), cl = new THREE.Vector3(Math.cos(camYaw), 0, -Math.sin(camYaw));
    const dist = 6.4 + Math.min(Math.abs(st.v), 50) * 0.03 + (st.boost > 0 ? 0.8 : 0);
    camTarget.copy(carW).addScaledVector(cf, -dist).addScaledVector(cl, -look * 1.4).add(tv.set(0, 2.35, 0));
    lookTarget.copy(carW).addScaledVector(cf, 3).add(tv.set(0, 1.15, 0)); stiff = 9;
  } else if (camMode === 1) { loc(-0.3 + Math.sin(T * 0.3) * 0.6, 1.65, 4.4, camTarget); loc(0, 1.35, -0.4, lookTarget); }
  else if (camMode === 2) { loc(-4.2, 1.5, 2 + Math.sin(T * 0.25) * 2, camTarget); loc(2, 1.1, -0.5, lookTarget); stiff = 5; }
  else { camTarget.copy(birds[0].position).addScaledVector(fwd, -1.6).add(tv.set(0, 0.5, 0)); loc(0, 1.0, 0, lookTarget); stiff = 3; }
  if (firstCam) { camPos.copy(camTarget); camLook.copy(lookTarget); firstCam = false; }
  camPos.lerp(camTarget, 1 - Math.exp(-dt * stiff)); camLook.lerp(lookTarget, 1 - Math.exp(-dt * 10));
  const cp = project(camPos.x, camPos.z, st.s); camPos.y = Math.max(camPos.y, heightAt(cp.s, cp.u) + 0.9, 0.8);
  camera.position.copy(camPos); camera.lookAt(camLook);
  camera.fov = lerp(camera.fov, 60 + Math.abs(st.v) * 0.2 + (st.boost > 0 ? 8 : 0), dt * 3); camera.updateProjectionMatrix();
  // ---- world followers ----
  sky.position.copy(camera.position);
  water.position.set(Math.round(camera.position.x / 50) * 50, 0, Math.round(camera.position.z / 50) * 50);
  floor.position.x = camera.position.x; floor.position.z = camera.position.z;
  for (const c of clouds) c.position.set(camera.position.x + c.userData.x, c.userData.y, camera.position.z + c.userData.z);
  sun.position.copy(carW).addScaledVector(sunDir, 150); sun.target.position.copy(carW).addScaledVector(fwd, 15); sun.target.updateMatrixWorld();
  waterU.uTime.value = T; waterU.uCam.value.copy(camera.position); swayU.uTime.value = T;
  if (eng && soundOn) { const f = 40 + Math.abs(st.v) * 2.6 + (st.boost > 0 ? 25 : 0) + (phase === 'count' && holdingStart() ? 55 + 15 * Math.sin(T * 30) : 0); eng.o1.frequency.value = f; eng.o2.frequency.value = f * 0.5; eng.lp.frequency.value = 300 + Math.abs(st.v) * 20; eng.sg.gain.value = lerp(eng.sg.gain.value, st.drift ? 0.05 : 0, dt * 8); }
  $('spd').firstChild.nodeValue = Math.round(Math.abs(st.v) * 3.6);
  $('km').textContent = (st.dist / 1000).toFixed(1).replace('.', ',') + ' km';
  renderer.render(scene, camera);
}
addEventListener('resize', () => { camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); });
requestAnimationFrame(frame);
window.__game = { st, keys, setCam: m => { camMode = m; }, start: () => $('go').click(), phase: () => phase, touches, turn: () => { turnTimer = 0; }, driver, passenger };
