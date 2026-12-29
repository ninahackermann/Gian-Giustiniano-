// Two simple, realistic open cars drawn entirely in code (no Blender): original designs, not copies of any real car.
// makeAuto(id) answers the same decoded data as modelli.js loadModel, so the garage treats them like any other kart.
import * as THREE from 'three';

const C = h => new THREE.Color(h), clamp = (x, a, b) => Math.max(a, Math.min(b, x)), mix = (a, b, t) => a + (b - a) * t;
const ss = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const bell = (x, c, r) => Math.exp(-(((x - c) / r) ** 2));
// smooth curve through [z, value] points
function curve(P) { return z => { if (z <= P[0][0]) return P[0][1]; for (let i = 0; i < P.length - 1; i++) if (z <= P[i + 1][0]) { const [z0, v0] = P[i], [z1, v1] = P[i + 1], d = (a, b) => (b[1] - a[1]) / (b[0] - a[0]);
  const s = d(P[i], P[i + 1]), m = (x, y) => x * y <= 0 ? 0 : 2 * x * y / (x + y), m0 = i ? m(d(P[i - 1], P[i]), s) : s, m1 = i < P.length - 2 ? m(s, d(P[i + 1], P[i + 2])) : s, h = z1 - z0, t = (z - z0) / h, t2 = t * t, t3 = t2 * t;
  return (2 * t3 - 3 * t2 + 1) * v0 + (t3 - 2 * t2 + t) * h * m0 + (3 * t2 - 2 * t3) * v1 + (t3 - t2) * h * m1; } return P[P.length - 1][1]; }; }

const WR = 0.40, WX = 0.83, WZ = 1.4, AR = 0.455, CK = { z0: -0.98, z1: 0.66, x: 0.73 };
const DESIGNS = {
  // a low, clean roadster with thin light strips
  notturna: { paint: 0xa50f24, L: 2.34, nose: 0.42, pow: 2.7, eUp: 0.42, eLo: 0.4, bottom: 0.2,
    W: curve([[-2.34, 0.84], [-1.5, 0.98], [-0.5, 0.92], [0.4, 0.91], [1.4, 0.96], [2.0, 0.88], [2.34, 0.78]]),
    T: curve([[-2.34, 0.8], [-1.9, 0.87], [-1.2, 0.86], [-0.6, 0.82], [0.7, 0.83], [1.3, 0.76], [1.9, 0.64], [2.34, 0.52]]),
    M: curve([[-2.34, 0.55], [-1.3, 0.56], [0, 0.5], [1.4, 0.5], [2.34, 0.4]]), fender: 0.25, wheel: 'razze', leather: 0x24262c, rim: 0x33363d, interior: 0x15161a },
  // a small rounded cabriolet with chrome and round lamps
  aurora: { paint: 0x2f7f86, L: 2.22, nose: 0.62, pow: 2.2, eUp: 0.56, eLo: 0.5, bottom: 0.24,
    W: curve([[-2.22, 0.72], [-1.5, 0.96], [-0.5, 0.88], [0.4, 0.86], [1.4, 0.96], [1.9, 0.82], [2.22, 0.7]]),
    T: curve([[-2.22, 0.7], [-1.8, 0.86], [-1.2, 0.93], [-0.6, 0.86], [0.7, 0.88], [1.2, 0.87], [1.8, 0.77], [2.22, 0.6]]),
    M: curve([[-2.22, 0.5], [-1.3, 0.58], [0, 0.52], [1.4, 0.56], [2.22, 0.48]]), fender: 0.19, wheel: 'coppa', leather: 0xb9875a, rim: 0xe8e4d8, interior: 0x5a3a26 },
};

// (added to DESIGNS below)
Object.assign(DESIGNS, {
  // the flying one: a low wedge in brushed metal, with a light bar and two turbines
  cometa: { paint: 0xb9c0c8, metal: true, L: 2.4, nose: 0.3, pow: 4.2, eUp: 0.3, eLo: 0.32, bottom: 0.22,
    W: curve([[-2.4, 0.9], [-1.5, 0.98], [-0.5, 0.95], [0.4, 0.93], [1.4, 0.95], [2.0, 0.9], [2.4, 0.84]]),
    T: curve([[-2.4, 0.86], [-1.8, 0.93], [-1.1, 0.92], [-0.6, 0.86], [0.7, 0.82], [1.4, 0.68], [2.0, 0.54], [2.4, 0.44]]),
    M: curve([[-2.4, 0.58], [-1.3, 0.56], [0, 0.5], [1.4, 0.46], [2.4, 0.34]]), fender: 0.2, wheel: 'razze', leather: 0x2a3148, rim: 0x7c8794, interior: 0x14171f } });
Object.assign(DESIGNS, {
  // a flat eighties wedge in bare steel, with three sunset stripes and small wings that slide out in flight (own design)
  acciaio: { paint: 0xc2c7cc, metal: true, L: 2.36, nose: 0.14, pow: 6, eUp: 0.15, eLo: 0.2, bottom: 0.24,
    W: curve([[-2.36, 0.94], [-1.5, 0.96], [-0.5, 0.95], [0.6, 0.94], [1.4, 0.94], [2.36, 0.9]]),
    T: curve([[-2.36, 0.93], [-1.7, 0.97], [-1.1, 0.96], [-0.6, 0.88], [0.7, 0.86], [1.4, 0.79], [2.36, 0.5]]),
    M: curve([[-2.36, 0.6], [-1.3, 0.58], [0, 0.54], [1.4, 0.48], [2.36, 0.38]]), fender: 0.15, wheel: 'turbina', leather: 0x34363c, rim: 0x9aa1aa, interior: 0x17181c },
  // a wind-up toy aeroplane on four wheels
  aereo: { paint: 0x4fa3d6, L: 2.2, nose: 0.5, pow: 2.3, eUp: 0.55, eLo: 0.55, bottom: 0.24,
    W: curve([[-2.2, 0.56], [-1.85, 0.8], [-1.4, 0.96], [-0.5, 0.92], [0.5, 0.91], [1.4, 0.95], [1.9, 0.86], [2.2, 0.76]]),
    T: curve([[-2.2, 0.74], [-1.8, 0.9], [-1.1, 0.95], [-0.6, 0.88], [0.7, 0.9], [1.4, 0.95], [1.9, 0.95], [2.2, 0.88]]),
    M: curve([[-2.2, 0.58], [-1.3, 0.56], [0, 0.52], [1.4, 0.55], [2.2, 0.56]]), fender: 0.12, wheel: 'coppa', leather: 0xb9713c, rim: 0xf0ead8, interior: 0x6a4428 },
  // a little cartoon tank: rubber tracks, an open round turret
  panzer: { custom: true, paint: 0x8aa35c, leather: 0x6a4a2e, rim: 0x55584c, interior: 0x2a2c22 },
  // the mail plane of the course with the aeroplanes (aerei.js): not in the garage, everybody gets one there
  postale: { custom: true, paint: 0xd3202a, leather: 0x7a4a2c, rim: 0xe9e2d2, interior: 0x2a2420 } });
export const AUTO = Object.keys(DESIGNS);
export function makeAuto(id) {
  const D = DESIGNS[id], groups = {}, V = new THREE.Vector3(), N = new THREE.Vector3();
  // collects geometry by surface: one mesh for each material and moving part, as the Blender models do
  const SURF = { paint: { k: 'vernice', r: 0.22, m: 0.1, c: 1, e: 0, a: 1 }, chrome: { k: '', r: 0.1, m: 1, c: 0, e: 0, a: 1 }, black: { k: '', r: 0.4, m: 0, c: 0, e: 0, a: 1 }, soft: { k: '', r: 0.6, m: 0, c: 0, e: 0, a: 1 },
    gloss: { k: '', r: 0.18, m: 0, c: 1, e: 0, a: 1 }, light: { k: '', r: 0.2, m: 0, c: 0, e: 3, a: 1 }, glass: { k: '', r: 0.03, m: 0, c: 1, e: 0, a: 0.2 } };
  if (D.metal) Object.assign(SURF.paint, { r: 0.34, m: 0.82, c: 0.4 });
  const put = (geo, surf, color, part = '', m = null) => { const g = geo.index ? geo.toNonIndexed() : geo, P = g.attributes.position, Q = g.attributes.normal, key = surf + '|' + part, G = groups[key] ||= { surf, part, p: [], n: [], c: [] }, c = C(color), nm = m && new THREE.Matrix3().getNormalMatrix(m);
    const flip = m && m.determinant() < 0; for (let i = 0; i < P.count; i++) { const j = flip ? i - i % 3 + [0, 2, 1][i % 3] : i; V.fromBufferAttribute(P, j); N.fromBufferAttribute(Q, j); if (m) { V.applyMatrix4(m); N.applyMatrix3(nm).normalize(); } G.p.push(V.x, V.y, V.z); G.n.push(N.x, N.y, N.z); G.c.push(c.r, c.g, c.b); } };
  const at = (x, y, z, rx = 0, ry = 0, rz = 0, sx = 1, sy = 1, sz = 1) => new THREE.Matrix4().compose(new THREE.Vector3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz, 'YXZ')), new THREE.Vector3(sx, sy, sz));
  // soft-edged block (superellipsoid), for seats, mirrors and trim
  const pill = (w, h, d, e = 0.35) => { const g = new THREE.SphereGeometry(1, 28, 18), p = g.attributes.position, f = (v, q) => Math.sign(v) * Math.pow(Math.abs(v), q); for (let i = 0; i < p.count; i++) p.setXYZ(i, f(p.getX(i), e) * w / 2, f(p.getY(i), e) * h / 2, f(p.getZ(i), e) * d / 2); g.computeVertexNormals(); return g; };
  const tube = (pts, r, closed = false, seg = 48) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), closed, 'catmullrom', 0.5), seg, r, 8, closed);

  if (!D.custom) {
  // ---- the body as one smooth surface: S(z, a) with a = +1 top centre, 0 the widest line, -1 the bottom ----
  const end = z => { const q = Math.max(0, (Math.abs(z) - (D.L - D.nose)) / D.nose); return Math.pow(Math.max(0, 1 - Math.pow(Math.min(1, q), D.pow)), 1 / D.pow); };
  const S = (z, a, side, off = 0) => { const k = end(z), M = D.M(z), top = M + (D.T(z) - M) * mix(k, 1, 0.12), bot = M - (M - D.bottom) * mix(k, 1, 0.12), th = Math.abs(a) * Math.PI / 2, up = a >= 0, e = up ? D.eUp : D.eLo;
    const fl = D.fender * (bell(z, WZ, 0.42) + bell(z, -WZ, 0.46)), c = Math.pow(Math.max(0, Math.cos(th)), e), s = Math.pow(Math.sin(th), up ? 0.8 : 0.7), W = (D.W(z) + fl * 0.35) * mix(k, 1, 0.1);
    let x = W * c, y = up ? M + (top - M) * s : M - (M - bot) * s; if (up) y += fl * Math.exp(-(((x - 0.84) / 0.2) ** 2)) * k; // the shoulders rise over the wheels
    if (up && x < 0.6) y += 0.02 * bell(x, 0, 0.35) * k * ss(0.7, 1.2, z); // a gentle bonnet dome
    return [side * (x + off * c), y + off * (up ? s : -s), z + off * 0.6 * Math.sign(z) * (1 - k)]; };
  const zs = []; { const inner = D.L - D.nose; for (let i = 0; i <= 13; i++) zs.push(-(inner + D.nose * Math.sin((1 - i / 13) * Math.PI / 2))); for (let z = -inner + 0.045; z < inner; z += 0.045) zs.push(z); for (let i = 0; i <= 13; i++) zs.push(inner + D.nose * Math.sin(i / 13 * Math.PI / 2)); for (const z of [CK.z0, CK.z1]) { let b = 0; zs.forEach((q, i) => { if (Math.abs(q - z) < Math.abs(zs[b] - z)) b = i; }); zs[b] = z; } }
  // columns: NA of them on top as far as the cockpit side, the others down the flank
  const NA = 10, NB = 22, aOf = z => { let lo = 0, hi = 1; for (let i = 0; i < 24; i++) { const m = (lo + hi) / 2; if (S(z, m, 1)[0] > CK.x) lo = m; else hi = m; } return Math.min(0.96, lo); };
  for (const sd of [1, -1]) { const p = [], ix = [], NC = NA + NB + 1;
    for (const z of zs) { const ac = aOf(z); for (let j = 0; j < NC; j++) { const a = j <= NA ? mix(1, ac, j / NA) : mix(ac, -1, Math.pow((j - NA) / NB, 0.85)); let [x, y, zz] = S(z, a, sd);
      for (const wz of [WZ, -WZ]) { const dy = y - WR, dz = zz - wz, d = Math.hypot(dy, dz); if (Math.abs(x) > 0.5 && x * sd > 0.6 && y < D.T(z) + 0.1 && Math.abs(d - AR) < 0.035 && d > 0) { y = WR + dy / d * AR; zz = wz + dz / d * AR; } }
      p.push(x, y, zz); } }
    const hole = (t, flank) => { let x = 0, y = 0, z = 0; for (const i of t) { x += Math.abs(p[i * 3]) / 3; y += p[i * 3 + 1] / 3; z += p[i * 3 + 2] / 3; } if (x < CK.x && y > D.M(z) && z > CK.z0 && z < CK.z1) return true; if (flank) for (const wz of [WZ, -WZ]) if (x > 0.5 && y < WR + AR && Math.hypot(y - WR, z - wz) < AR - 0.004) return true; return false; };
    for (let i = 0; i < zs.length - 1; i++) for (let j = 0; j < NC - 1; j++) { const a = i * NC + j, b = a + 1, c = a + NC, d = c + 1; for (const t of sd > 0 ? [[a, c, b], [b, c, d]] : [[a, b, c], [b, d, c]]) if (!hole(t, j >= NA)) ix.push(...t); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals();
    { const q = g.attributes.normal; for (let i = 0; i < zs.length; i++) { const v = i * NC; N.set(0, q.getY(v), q.getZ(v)).normalize(); q.setXYZ(v, N.x, N.y, N.z); } } // no seam along the middle
    put(g, 'paint', D.paint);
    // wheel arches: a dark liner that ends where the belly of the body does, so nothing hangs beside the wheels
    const belly = (x, z) => { let lo = -1, hi = 0; for (let i = 0; i < 18; i++) { const m = (lo + hi) / 2; if (S(z, m, 1)[0] > x) hi = m; else lo = m; } return S(z, lo, 1)[1]; };
    for (const wz of [WZ, -WZ]) { const q = [], tri = (a, b, c) => { for (const v of sd > 0 ? [a, b, c] : [a, c, b]) q.push(sd * v[0], v[1], v[2]); };
      const down = (x, v) => { let a = 0; while (a < 1.3 && WR - AR * Math.sin(a) > belly(x, wz + v * AR * Math.cos(a))) a += 0.02; return a; };
      const X = [0.46, 0.56, 0.66, 0.76, 0.86], F = X.map(x => [-down(x, 1), Math.PI + down(x, -1)]), n = 28, A = (j, i, x = X[j]) => { const a = mix(F[j][0], F[j][1], i / n); return [x, WR + AR * Math.sin(a), wz + AR * Math.cos(a)]; }, O = [0.47, WR, wz], W0 = i => A(0, i, 0.47);
      for (let i = 0; i < n; i++) { tri(O, W0(i + 1), W0(i)); for (let j = 0; j < 4; j++) { tri(A(j, i), A(j, i + 1), A(j + 1, i)); tri(A(j + 1, i), A(j, i + 1), A(j + 1, i + 1)); } } tri(O, W0(0), W0(n));
      const l = new THREE.BufferGeometry(); l.setAttribute('position', new THREE.Float32BufferAttribute(q, 3)); l.computeVertexNormals(); put(l, 'soft', 0x0b0b0d); }
  }
  // a piece of the skin lifted a little: lamps, grilles, stripes and panel lines follow the body exactly
  const patch = (z0, z1, a0, a1, side, off, surf, color, nz = 10, na = 6) => { const p = [], ix = []; for (let i = 0; i <= nz; i++) for (let j = 0; j <= na; j++) p.push(...S(mix(z0, z1, i / nz), mix(a0, a1, j / na), side, off)); for (let i = 0; i < nz; i++) for (let j = 0; j < na; j++) { const a = i * (na + 1) + j, b = a + 1, c = a + na + 1, d = c + 1; const w = (side > 0) === (a0 > a1); ix.push(...(w ? [a, c, b, b, c, d] : [a, b, c, b, d, c])); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); put(g, surf, color); };
  const L = D.L, seam = (z, a0, a1, w = 0.012) => { for (const sd of [1, -1]) patch(z - w / 2, z + w / 2, a0, a1, sd, 0.003, 'soft', 0x0a0a0c, 1, 16); };
  seam(0.62, 0.3, -0.8); seam(-0.66, 0.3, -0.8); seam(1.98, 1, 0.12); seam(-1.12, 1, 0.45); // doors, bonnet, boot
  for (const sd of [1, -1]) patch(-0.9, 0.9, -0.62, -0.98, sd, 0.02, 'black', 0x111215, 12, 3); // sills

  if (id === 'notturna') {
    for (const sd of [1, -1]) {
      patch(L - 0.2, L - 0.055, 0.44, 0.28, sd, 0.006, 'gloss', 0x0c0d10, 8, 4); patch(L - 0.19, L - 0.06, 0.41, 0.36, sd, 0.012, 'light', 0xf4f8ff, 8, 2); // slim headlights
      patch(L - 0.05, L - 0.0025, -0.15, -0.85, sd, 0.006, 'soft', 0x08090b, 8, 6); // the wide lower intake
      patch(-L + 0.0015, -L + 0.07, 0.36, 0.2, sd, 0.008, 'light', 0xff1420, 10, 2); // one thin red bar across the tail
      patch(-L + 0.003, -L + 0.06, -0.3, -0.9, sd, 0.006, 'black', 0x111215, 8, 5);
      patch(0.72, 1.05, -0.12, -0.3, sd, 0.008, 'black', 0x111215, 6, 3); // side gill
      put(pill(0.1, 0.1, 0.16), 'gloss', 0x15161a, '', at(sd * 0.3, 0.3, -L + 0.06)); put(new THREE.CylinderGeometry(0.052, 0.052, 0.12, 20).rotateX(Math.PI / 2), 'chrome', 0xc9ccd2, '', at(sd * 0.3, 0.3, -L - 0.02));
    }
    put(pill(1.5, 0.035, 0.24, 0.5), 'paint', D.paint, '', at(0, D.T(-2.1) + 0.045, -2.08, 0.16)); // small ducktail
  } else if (id === 'cometa') {
    for (const sd of [1, -1]) {
      patch(L - 0.16, L - 0.05, 0.5, 0.18, sd, 0.006, 'gloss', 0x0b0d12, 8, 5); patch(L - 0.12, L - 0.07, 0.99, 0.22, sd, 0.012, 'light', 0xd8f6ff, 4, 20); // one bar of light across the nose
      patch(-L + 0.002, -L + 0.12, 0.34, -0.1, sd, 0.006, 'black', 0x101319, 8, 5); patch(-L + 0.0015, -L + 0.05, 0.36, 0.24, sd, 0.012, 'light', 0xff3a5c, 8, 2);
      patch(-0.95, 1.05, 0.1, 0.02, sd, 0.01, 'light', 0x3fe0ff, 20, 1); // a thin blue line along the flank
      put(new THREE.CylinderGeometry(0.2, 0.24, 0.42, 28, 1, true).rotateX(Math.PI / 2), 'chrome', 0x8a929c, '', at(sd * 0.42, 0.52, -L - 0.02)); put(new THREE.TorusGeometry(0.21, 0.03, 10, 30), 'chrome', 0xd4dae0, '', at(sd * 0.42, 0.52, -L - 0.22)); put(new THREE.CircleGeometry(0.19, 26).rotateY(Math.PI), 'light', 0x46d8ff, '', at(sd * 0.42, 0.52, -L - 0.1)); for (let i = 0; i < 6; i++) put(new THREE.BoxGeometry(0.36, 0.018, 0.02), 'black', 0x11141a, '', at(sd * 0.42, 0.52, -L - 0.13, 0, 0, i * Math.PI / 6)); // turbines
      put(pill(0.05, 0.4, 0.62, 0.4), 'paint', D.paint, '', at(sd * 0.86, 1.05, -2.02, 0.42, 0, sd * -0.22)); // fins
    }
    for (let i = 0; i < 5; i++) put(pill(1.05, 0.025, 0.09, 0.4), 'black', 0x14171d, '', at(0, D.T(-1.45 - i * 0.14) + 0.015, -1.45 - i * 0.14, -0.35));
  } else if (id === 'acciaio') {
    for (const sd of [1, -1]) {
      for (const [z0, z1, n] of [[-L + 0.1, -WZ - AR, 6], [-WZ + AR, WZ - AR, 28], [WZ + AR, L - 0.1, 6]]) patch(z0, z1, 0.06, -0.05, sd, 0.006, 'black', 0x111215, n, 1); // the groove along the flank, not across the wheels, then the stripes
      [[-0.1, -0.17, 0xff4f86], [-0.19, -0.26, 0xff9a34], [-0.28, -0.35, 0x36c2dc]].forEach(([a, b, c]) => patch(-0.9, 0.92, a, b, sd, 0.006, 'gloss', c, 20, 1));
      put(new THREE.BoxGeometry(0.86, 0.17, 0.04), 'black', 0x0c0d10, '', at(sd * 0.44, 0.42, L - 0.01)); for (const x of [0.36, 0.63]) { put(pill(0.25, 0.125, 0.05, 0.15), 'chrome', 0xd9dde2, '', at(sd * x, 0.42, L + 0.005)); put(pill(0.215, 0.09, 0.05, 0.12), 'light', 0xfff6e0, '', at(sd * x, 0.42, L + 0.016)); } // two square lamps
      put(pill(0.12, 0.05, 0.03, 0.2), 'light', 0xffa030, '', at(sd * 0.82, 0.42, L + 0.012));
      put(new THREE.BoxGeometry(0.9, 0.24, 0.04), 'black', 0x0c0d10, '', at(sd * 0.45, 0.66, -L + 0.005)); for (let j = 0; j < 3; j++) put(pill(0.62 - j * 0.12, 0.04, 0.03, 0.2), 'light', j ? 0xff1f2c : 0xffa030, '', at(sd * (0.52 + j * 0.06), 0.585 + j * 0.075, -L - 0.016)); // three thin bars of light
      put(pill(0.42, 0.17, 0.42, 0.2), 'chrome', 0xaab0b8, '', at(sd * 0.46, 0.4, -L - 0.03)); put(pill(0.36, 0.115, 0.03, 0.15), 'light', 0x5fe0ff, '', at(sd * 0.46, 0.4, -L - 0.235)); // flat nozzles
      put(pill(0.05, 0.2, 0.46, 0.2), 'black', 0x121318, '', at(sd * 0.955, 0.77, -0.82, 0, 0, 0)); // air intakes behind the seats
      const sh = new THREE.Shape(); sh.moveTo(0, -0.42); sh.lineTo(0, 0.5); sh.lineTo(0.98, -0.12); sh.lineTo(0.98, -0.42); const w = new THREE.ExtrudeGeometry(sh, { depth: 0.035, bevelEnabled: true, bevelSize: 0.015, bevelThickness: 0.015, bevelSegments: 2 }).rotateX(Math.PI / 2), pt = sd > 0 ? 'ali_L' : 'ali_R', M = at(0, 0, 0, 0, 0, 0, sd, 1, 1);
      put(w, 'paint', D.paint, pt, M); put(pill(0.05, 0.05, 0.4, 0.4), 'light', 0x5fe0ff, pt, at(sd * 1.0, -0.02, -0.27)); put(new THREE.BoxGeometry(0.8, 0.012, 0.06), 'gloss', 0xff4f86, pt, at(sd * 0.5, 0.012, -0.36)); }
    put(pill(1.16, 0.1, 1.0, 0.16), 'paint', D.paint, '', at(0, D.T(-1.72) + 0.02, -1.74, 0.02)); for (let i = 0; i < 6; i++) put(pill(1.02, 0.03, 0.1, 0.3), 'black', 0x14161b, '', at(0, D.T(-1.72) + 0.085, -1.36 - i * 0.15, -0.4)); // slats over the engine
    put(pill(1.62, 0.04, 0.2, 0.2), 'black', 0x15171c, '', at(0, D.T(-2.2) + 0.13, -2.24, 0.1)); for (const sd of [1, -1]) put(new THREE.BoxGeometry(0.05, 0.13, 0.12), 'black', 0x15171c, '', at(sd * 0.68, D.T(-2.2) + 0.065, -2.24));
  } else if (id === 'aereo') {
    const cream = 0xf6ecd6, red = 0xd8452f, sun = 0xf4b32e;
    put(new THREE.TorusGeometry(0.44, 0.075, 14, 40), 'gloss', sun, '', at(0, 0.6, L - 0.1)); put(new THREE.CircleGeometry(0.44, 32), 'soft', 0x1a1714, '', at(0, 0.6, L - 0.07)); for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; put(pill(0.1, 0.2, 0.1, 0.6), 'chrome', 0xb8b0a0, '', at(Math.sin(a) * 0.3, 0.6 + Math.cos(a) * 0.3, L - 0.05, 0, 0, -a)); } // the round engine
    for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; put(pill(0.17, 0.5, 0.045, 0.6), 'gloss', 0xb9713c, 'elica', at(Math.sin(a) * 0.29, Math.cos(a) * 0.29, 0, 0, 0.35, -a)); put(pill(0.172, 0.12, 0.047, 0.6), 'gloss', sun, 'elica', at(Math.sin(a) * 0.49, Math.cos(a) * 0.49, 0, 0, 0.35, -a)); } put(new THREE.SphereGeometry(0.13, 22, 14).scale(1, 1, 1.5), 'gloss', red, 'elica', at(0, 0, 0.04));
    const half = (x1, c0, c1, sweep) => { const sh = new THREE.Shape(); sh.moveTo(0, -c0 / 2); sh.lineTo(0, c0 / 2); sh.lineTo(x1 - 0.22, c1 / 2 - sweep); sh.quadraticCurveTo(x1, c1 / 2 - sweep, x1, -sweep); sh.quadraticCurveTo(x1, -c1 / 2 - sweep, x1 - 0.22, -c1 / 2 - sweep); return new THREE.ExtrudeGeometry(sh, { depth: 0.05, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 3, curveSegments: 10 }).rotateX(Math.PI / 2); };
    for (const sd of [1, -1]) { const y = 1.12, z = 1.56; put(half(1.1, 0.8, 0.6, 0.0), 'paint', D.paint, '', at(sd * 0.78, y, z, 0, 0, sd * 0.05, sd, 1, 1)); // the wings pass above the front wheels
      for (const [x, c] of [[1.34, cream], [1.6, cream]]) put(new THREE.BoxGeometry(0.1, 0.125, 0.71), 'gloss', c, '', at(sd * x, y - 0.03 + (x - 0.78) * 0.05, z, 0, 0, sd * 0.05)); put(pill(0.13, 0.5, 0.5, 0.5), 'paint', D.paint, '', at(sd * 0.78, 0.98, z - 0.06));
      put(half(0.86, 0.5, 0.36, 0.06), 'paint', D.paint, '', at(sd * 0.1, 0.99, -1.98, 0, 0, 0, sd, 1, 1)); put(new THREE.CylinderGeometry(0.2, 0.2, 0.012, 30), 'gloss', cream, '', at(sd * 1.02, y + 0.045, z, 0, 0, sd * 0.05)); put(new THREE.CylinderGeometry(0.12, 0.12, 0.014, 26), 'gloss', 0xf08a3a, '', at(sd * 1.02, y + 0.048, z, 0, 0, sd * 0.05)); // the orange cheek of a cockatiel
      patch(-0.9, 0.92, 0.12, -0.04, sd, 0.008, 'gloss', cream, 24, 2); put(new THREE.SphereGeometry(0.055, 14, 10), 'light', sd > 0 ? 0xff3a30 : 0x36e070, '', at(sd * 1.9, y + 0.02, z - 0.08)); put(new THREE.CylinderGeometry(0.035, 0.04, 0.2, 14).rotateX(Math.PI / 2), 'chrome', 0x8d8678, '', at(sd * 0.25, 0.42, -L + 0.04)); }
    { const sh = new THREE.Shape(); sh.moveTo(-0.34, 0); sh.quadraticCurveTo(-0.44, 0.62, -0.2, 0.68); sh.quadraticCurveTo(0.1, 0.62, 0.36, 0); put(new THREE.ExtrudeGeometry(sh, { depth: 0.05, bevelEnabled: true, bevelSize: 0.025, bevelThickness: 0.025, bevelSegments: 3, curveSegments: 12 }).translate(0, 0, -0.025).rotateY(-Math.PI / 2), 'paint', D.paint, '', at(0, 0.86, -1.9)); put(new THREE.BoxGeometry(0.115, 0.13, 0.5), 'gloss', cream, '', at(0, 1.28, -1.98)); }
    put(new THREE.CylinderGeometry(0.035, 0.035, 0.4, 14), 'chrome', 0xe6c25a, 'chiave', at(0, 0, 0)); for (const e of [-1, 1]) put(new THREE.TorusGeometry(0.13, 0.036, 10, 26), 'chrome', 0xe6c25a, 'chiave', at(e * 0.15, 0.3, 0)); put(new THREE.CylinderGeometry(0.09, 0.11, 0.08, 18), 'chrome', 0xc9a040, '', at(0, 0.97, -1.42)); // the key that winds it up
  } else {
    for (const sd of [1, -1]) {
      const [hx, hy, hz] = [sd * 0.6, 0.68, 1.99]; put(new THREE.SphereGeometry(0.165, 26, 18), 'paint', D.paint, '', at(hx, hy, hz - 0.03, 0, 0, 0, 1, 1, 1.15)); put(new THREE.TorusGeometry(0.135, 0.02, 10, 32), 'chrome', 0xe6e8ec, '', at(hx, hy, hz + 0.1)); put(new THREE.SphereGeometry(0.13, 24, 14), 'light', 0xfff3d8, '', at(hx, hy, hz + 0.085, 0, 0, 0, 1, 1, 0.45));
      put(new THREE.SphereGeometry(0.075, 18, 12), 'light', 0xff2222, '', at(sd * 0.62, 0.62, -2.05, 0, 0, 0, 0.8, 1.25, 0.8)); put(new THREE.TorusGeometry(0.07, 0.014, 8, 24), 'chrome', 0xe6e8ec, '', at(sd * 0.62, 0.62, -2.07, 0, 0, 0, 0.85, 1.35, 1));
      patch(-1.0, 1.0, -0.02, -0.07, sd, 0.012, 'chrome', 0xe6e8ec, 16, 1);
    }
    for (const [z, k] of [[2.19, 1], [-2.17, -1]]) put(tube([[-0.82, 0.4, z - k * 0.3], [-0.68, 0.4, z - k * 0.06], [-0.35, 0.4, z + k * 0.05], [0.35, 0.4, z + k * 0.05], [0.68, 0.4, z - k * 0.06], [0.82, 0.4, z - k * 0.3]], 0.042), 'chrome', 0xe6e8ec);
    put(pill(0.62, 0.15, 0.06, 0.6), 'soft', 0x0c0c0e, '', at(0, 0.545, 2.17)); for (let i = -3; i <= 3; i++) put(new THREE.CylinderGeometry(0.008, 0.008, 0.13, 6), 'chrome', 0xe6e8ec, '', at(i * 0.08, 0.545, 2.2));
    put(new THREE.CylinderGeometry(0.035, 0.035, 0.14, 16).rotateX(Math.PI / 2), 'chrome', 0xc9ccd2, '', at(0.35, 0.28, -2.18));
  }
  put(pill(1.5, 0.05, 2.0, 0.2), 'soft', 0x0b0b0d, '', at(0, D.bottom + 0.05, 0)); // underside
  // ---- cockpit ----
  put(pill(1.5, 0.05, 1.7, 0.2), 'soft', 0x0d0d10, '', at(0, 0.42, -0.16)); // floor
  const wall = (x0, z0, x1, z1) => { const w = Math.hypot(x1 - x0, z1 - z0), g = new THREE.PlaneGeometry(w, 0.5); put(g, 'soft', D.interior, '', at((x0 + x1) / 2, 0.64, (z0 + z1) / 2, 0, Math.atan2(-(z1 - z0), x1 - x0), 0)); };
  { const x = CK.x + 0.005, a = CK.z0, b = CK.z1; wall(x, a, x, b); wall(-x, b, -x, a); wall(-x, a, x, a); wall(x, b, -x, b); for (const q of [[x, b, x, a], [-x, a, -x, b], [x, a, -x, a], [-x, b, x, b]]) wall(...q); }
  { const rim = [], x = CK.x, y = z => S(z, aOf(z), 1)[1] + 0.012; for (const [px, pz] of [[0, CK.z1], [x * 0.55, CK.z1], [x * 0.93, CK.z1 - 0.04], [x, CK.z1 - 0.18], [x, 0.1], [x, -0.4], [x, CK.z0 + 0.18], [x * 0.93, CK.z0 + 0.04], [x * 0.55, CK.z0]]) rim.push([px, pz]); const all = [...rim, [0, CK.z0], ...rim.slice(1).reverse().map(([a, b]) => [-a, b])];
    put(tube(all.map(([a, b]) => [a, Math.max(y(b), S(b, Math.abs(a) < 0.5 ? 0.98 : aOf(b), 1)[1]) + 0.006, b]), 0.026, true, 110), 'soft', id === 'aurora' ? D.leather : 0x101114); }
  put(pill(1.42, 0.2, 0.34, 0.45), 'soft', D.interior, '', at(0, 0.77, 0.56)); for (const x of [0.34, 0.5]) { put(new THREE.CylinderGeometry(0.055, 0.055, 0.03, 20).rotateX(Math.PI / 2 - 0.3), 'chrome', 0xbfc3ca, '', at(x, 0.84, 0.4)); put(new THREE.CylinderGeometry(0.045, 0.045, 0.034, 20).rotateX(Math.PI / 2 - 0.3), 'light', 0x9fc8ff, '', at(x, 0.84, 0.398)); }
  for (const x of [-0.42, 0.42]) { put(pill(0.5, 0.17, 0.56, 0.4), 'soft', D.leather, '', at(x, 0.6, -0.34)); put(pill(0.5, 0.62, 0.17, 0.45), 'soft', D.leather, '', at(x, 0.84, -0.69, -0.2)); put(pill(0.28, 0.17, 0.12, 0.6), 'soft', D.leather, '', at(x, 1.2, -0.78, -0.2)); for (const e of [-1, 1]) put(pill(0.09, 0.2, 0.5, 0.6), 'soft', C(D.leather).multiplyScalar(0.7), '', at(x + e * 0.23, 0.66, -0.36)); }
  put(pill(0.16, 0.14, 0.9, 0.4), 'soft', D.interior, '', at(0, 0.62, -0.1)); put(new THREE.CylinderGeometry(0.012, 0.012, 0.16, 8), 'chrome', 0xd0d3d8, '', at(0, 0.75, 0.05, -0.15)); put(new THREE.SphereGeometry(0.032, 14, 10), 'gloss', 0x16171b, '', at(0, 0.84, 0.04));
  if (id === 'notturna') for (const x of [-0.42, 0.42]) put(tube([[x - 0.17, 0.82, -1.02], [x - 0.15, 1.1, -1.0], [x, 1.16, -1.0], [x + 0.15, 1.1, -1.0], [x + 0.17, 0.82, -1.02]], 0.024, false, 30), 'gloss', 0x1a1c21); // roll hoops
  else put(pill(1.36, 0.17, 0.32, 0.55), 'soft', 0x3a2a20, '', at(0, 0.95, -1.1)); // the folded hood
  // windscreen: a curved pane in a slim frame
  { const p = [], ix = [], fr = [], n = 16, zb = 0.72, h = 0.36, yb = D.T(zb) - 0.02; for (let i = 0; i <= n; i++) { const t = i / n * 2 - 1, x = t * 0.77, zz = zb - 0.16 * t * t; for (let j = 0; j <= 1; j++) { const q = [x * (1 - 0.07 * j), yb + h * j - 0.02 * t * t, zz - 0.27 * j]; p.push(...q); if (j) fr.push(q); } if (i < n) { const a = i * 2; ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); put(g, 'glass', 0xcfe4f2);
    const f = id === 'aurora' ? ['chrome', 0xe6e8ec] : ['gloss', 0x101114]; put(tube([[-0.78, yb - 0.04, zb - 0.15], ...fr.filter((_, i) => i % 2 === 0), [0.78, yb - 0.04, zb - 0.15]], 0.017, false, 60), ...f); }
  for (const sd of [1, -1]) { put(pill(0.17, 0.105, 0.09, 0.6), 'paint', D.paint, '', at(sd * 0.98, 0.97, 0.5)); put(new THREE.PlaneGeometry(0.14, 0.08), 'chrome', 0xd8e2ea, '', at(sd * 0.98, 0.97, 0.452, 0, Math.PI, 0)); put(new THREE.CylinderGeometry(0.014, 0.014, 0.16, 8), 'gloss', 0x15161a, '', at(sd * 0.9, 0.9, 0.51, 0, 0, sd * -0.9)); }
  } else ({ panzer, postale })[id](put, at, pill, tube, D);
  // ---- wheels: +x is the outer side ----
  const tyre = new THREE.LatheGeometry([[0.275, -0.12], [0.33, -0.135], [0.375, -0.13], [0.397, -0.105], [0.4, -0.05], [0.4, 0.05], [0.397, 0.105], [0.375, 0.13], [0.33, 0.135], [0.275, 0.12]].map(p => new THREE.Vector2(...p)), 40).rotateZ(-Math.PI / 2);
  if (id === 'panzer') { for (const part of ['ruota_ant_L', 'ruota_post_L']) { for (const x of [-0.1, 0.1]) { put(new THREE.CylinderGeometry(0.31, 0.31, 0.05, 30).rotateZ(Math.PI / 2), 'paint', D.paint, part, at(x, 0, 0)); put(new THREE.TorusGeometry(0.3, 0.03, 8, 34).rotateY(Math.PI / 2), 'soft', 0x1b1c18, part, at(x, 0, 0)); } for (let k = 0; k < 6; k++) { const a = k / 6 * Math.PI * 2; put(new THREE.CylinderGeometry(0.058, 0.058, 0.02, 16).rotateZ(Math.PI / 2), 'soft', 0x20221b, part, at(0.122, Math.cos(a) * 0.19, Math.sin(a) * 0.19)); } put(new THREE.SphereGeometry(0.09, 18, 12).scale(0.6, 1, 1), 'chrome', 0xc9ccc0, part, at(0.13, 0, 0)); } }
  else for (const part of ['ruota_ant_L', 'ruota_post_L']) {
    put(tyre, 'soft', 0x16171a, part); const X = 0.1;
    put(new THREE.CylinderGeometry(0.285, 0.285, 0.23, 36, 1, true).rotateZ(Math.PI / 2), 'chrome', D.rim, part); put(new THREE.TorusGeometry(0.28, 0.014, 10, 44).rotateY(Math.PI / 2), 'chrome', id === 'aurora' ? 0xe8eaee : 0x8d929b, part, at(0.12, 0, 0));
    put(new THREE.CylinderGeometry(0.21, 0.21, 0.02, 30).rotateZ(Math.PI / 2), 'chrome', 0x8b8f96, part, at(0.02, 0, 0)); put(pill(0.06, 0.15, 0.1), 'gloss', 0xc8102a, part, at(0.03, 0.15, 0.08, 0.5));
    if (D.wheel === 'turbina') { put(new THREE.CylinderGeometry(0.255, 0.27, 0.03, 36).rotateZ(-Math.PI / 2), 'chrome', 0xc4c9cf, part, at(X, 0, 0)); for (let k = 0; k < 12; k++) { const a = k / 12 * Math.PI * 2; put(new THREE.BoxGeometry(0.014, 0.13, 0.03), 'black', 0x101216, part, at(X + 0.012, Math.cos(a) * 0.17, Math.sin(a) * 0.17, a + 0.35)); } put(new THREE.CylinderGeometry(0.075, 0.085, 0.03, 24).rotateZ(-Math.PI / 2), 'black', 0x17191e, part, at(X + 0.02, 0, 0)); put(new THREE.CylinderGeometry(0.04, 0.04, 0.02, 20).rotateZ(-Math.PI / 2), 'gloss', 0xff4f86, part, at(X + 0.038, 0, 0)); }
    else if (D.wheel === 'razze') { for (let k = 0; k < 5; k++) for (const e of [-1, 1]) { const a = k / 5 * Math.PI * 2 + e * 0.13; put(pill(0.035, 0.27, 0.036, 0.6), 'chrome', 0x5a5f69, part, at(X, Math.cos(a) * 0.15, Math.sin(a) * 0.15, a)); } put(new THREE.CylinderGeometry(0.05, 0.06, 0.05, 20).rotateZ(-Math.PI / 2), 'chrome', 0x40444c, part, at(X + 0.01, 0, 0)); }
    else { put(new THREE.SphereGeometry(0.2, 30, 14, 0, Math.PI * 2, 0, Math.PI / 2).rotateZ(-Math.PI / 2), 'chrome', 0xe8eaee, part, at(0.06, 0, 0, 0, 0, 0, 0.42, 1, 1)); put(new THREE.RingGeometry(0.29, 0.345, 40).rotateY(Math.PI / 2), 'soft', 0xe9e4d6, part, at(0.1375, 0, 0)); put(new THREE.RingGeometry(0.2, 0.285, 40).rotateY(Math.PI / 2), 'gloss', D.paint, part, at(0.1, 0, 0)); }
  }
  // ---- steering wheel (already tilted, like the Blender ones) ----
  { const T = at(0, 0, 0, -0.5); const add = (g, s, c, m) => put(g, s, c, 'volante', T.clone().multiply(m)); add(new THREE.TorusGeometry(0.17, 0.019, 10, 40), 'soft', id === 'aurora' ? 0xe9dfc8 : 0x121316, at(0, 0, 0)); for (const a of [0, Math.PI, -Math.PI / 2]) add(new THREE.BoxGeometry(0.15, 0.024, 0.01), 'chrome', 0xb8bcc4, at(Math.cos(a) * 0.09, Math.sin(a) * 0.09, 0, 0, 0, a)); add(new THREE.CylinderGeometry(0.04, 0.04, 0.03, 20).rotateX(Math.PI / 2), 'soft', 0x17181c, at(0, 0, 0)); }
  const out = Object.values(groups).map(G => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(G.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(G.n, 3)); const col = new THREE.Float32BufferAttribute(G.c, 3); g.setAttribute('color', col); g.computeBoundingSphere();
    const m = SURF[G.surf]; return { part: G.part, k: m.k, g: { ...m, p: G.part }, geo: g, cols: [col], byVar: {} }; });
  return { id, var: [], groups: out, piv: { volante: [0.42, 0.98, 0.24], ruota_ant_L: [id === 'panzer' ? 0.88 : id === 'postale' ? 1.0 : WX, 0.3426, WZ], ruota_post_L: [id === 'panzer' ? 0.88 : id === 'postale' ? 0.34 : WX, 0.3426, -WZ], elica: id === 'postale' ? [0, 0.69, 2.66] : [0, 0.6, 2.32], chiave: [0, 1.14, -1.42], ali_L: [0.9, 0.8, -1.78], ali_R: [-0.9, 0.8, -1.78] } };
}

// ---------- the tank ----------
// the mail plane: an open cockpit for two, a round engine, one low wing with the name on it
function postale(put, at, pill, tube, D) {
  const cream = 0xfff6e4, red = D.paint, dark = 0x26211e, CY = 0.74, NZ = 2.62;
  // the body: rings from tail to nose; where the two sit the top of each ring sinks to the seats and leaves a padded rim
  const F = [[-3.35, 0.05, 0.94, 0.80], [-3.2, 0.10, 1.0, 0.74], [-2.7, 0.24, 1.05, 0.60], [-2.1, 0.46, 1.08, 0.44], [-1.55, 0.70, 1.09, 0.32], [-1.12, 0.86, 1.08, 0.25], [-1.0, 0.89, 1.06, 0.24], [-0.94, 0.90, 1.05, 0.235], [-0.5, 0.95, 1.0, 0.21], [0, 0.96, 0.99, 0.20], [0.3, 0.95, 1.0, 0.20], [0.52, 0.94, 1.02, 0.205], [0.58, 0.93, 1.03, 0.21], [0.75, 0.90, 1.05, 0.22], [1.2, 0.80, 1.07, 0.24], [1.7, 0.69, 1.09, 0.26], [2.1, 0.62, 1.10, 0.28]], NS = 56, p = [], ix = [], P2 = [], I2 = [], fondo = z => z > -0.97 && z < 0.55;
  for (const [z, w, t, b] of F) { const m = (t + b) / 2, h = (t - b) / 2; for (let k = 0; k < NS; k++) { const a = k / NS * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a), e = 0.72; p.push(Math.sign(ca) * Math.pow(Math.abs(ca), e) * w, m + Math.sign(sa) * Math.pow(Math.abs(sa), e) * h, z); } }
  const buco = (i, k) => { const x = p[(i * NS + k) * 3], y = p[(i * NS + k) * 3 + 1]; return fondo(F[i][0]) && y > 0.6 && Math.abs(x) < F[i][1] - 0.13; };
  for (let i = 0; i < F.length - 1; i++) for (let k = 0; k < NS; k++) { const n = (k + 1) % NS, a = i * NS + k, b = i * NS + n; if ([buco(i, k), buco(i, n), buco(i + 1, k), buco(i + 1, n)].filter(Boolean).length > 2) continue; ix.push(a, b, a + NS, b, b + NS, a + NS); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); put(g, 'paint', red); // the hull
  put(new THREE.BoxGeometry(1.66, 0.04, 1.5), 'soft', D.interior, '', at(0, 0.5, -0.2)); for (const s of [1, -1]) { put(new THREE.BoxGeometry(0.03, 0.5, 1.5), 'soft', D.leather, '', at(s * 0.81, 0.74, -0.2)); put(pill(0.66, 0.16, 0.62, 0.4), 'soft', D.leather, '', at(s * 0.42, 0.56, -0.42)); put(pill(0.62, 0.56, 0.15, 0.4), 'soft', D.leather, '', at(s * 0.42, 0.92, -0.86, -0.16)); }
  put(new THREE.BoxGeometry(1.62, 0.5, 0.03), 'soft', D.leather, '', at(0, 0.74, 0.55)); put(new THREE.BoxGeometry(1.62, 0.5, 0.03), 'soft', D.interior, '', at(0, 0.74, -0.95)); put(tube([[0.84, 1.03, -0.9], [0.87, 1.0, -0.4], [0.87, 1.0, 0.2], [0.82, 1.03, 0.55], [0.4, 1.09, 0.64], [-0.4, 1.09, 0.64], [-0.82, 1.03, 0.55], [-0.87, 1.0, 0.2], [-0.87, 1.0, -0.4], [-0.84, 1.03, -0.9], [-0.4, 1.09, -1.02], [0.4, 1.09, -1.02]], 0.045, true, 90), 'soft', D.leather);
  put(new THREE.BoxGeometry(1.5, 0.2, 0.1), 'gloss', 0x5a3420, '', at(0, 0.9, 0.5, -0.2)); for (const x of [-0.5, -0.16, 0.2]) { put(new THREE.CylinderGeometry(0.075, 0.075, 0.02, 22).rotateX(Math.PI / 2), 'soft', cream, '', at(x, 0.92, 0.44, -0.2)); put(new THREE.TorusGeometry(0.078, 0.01, 8, 22), 'chrome', 0xd8c48a, '', at(x, 0.92, 0.435, -0.2)); }
  // a low curved windscreen with its frame
  { const w = new THREE.CylinderGeometry(0.72, 0.86, 0.36, 26, 1, true, -1.05, 2.1); put(w, 'glass', 0xdff4ff, '', at(0, 1.24, 0.06, -0.16)); put(w.clone().scale(-1, 1, 1), 'glass', 0xdff4ff, '', at(0, 1.24, 0.06, -0.16)); const q = []; for (let i = 0; i <= 14; i++) { const a = -1.05 + 2.1 * i / 14; q.push([Math.sin(a) * 0.70, 1.415 - 0.028 * Math.cos(a) * 4, 0.03 + Math.cos(a) * 0.70]); } put(tube(q, 0.017, false, 40), 'chrome', 0xd9dde2); }
  // nose: cowling, round engine, spinner, three blades and the shimmer they leave when they spin
  put(new THREE.CylinderGeometry(0.60, 0.655, 0.5, 44, 1, true).rotateX(Math.PI / 2), 'gloss', cream, '', at(0, CY - 0.05, 2.26)); put(new THREE.TorusGeometry(0.545, 0.075, 14, 48), 'gloss', cream, '', at(0, CY - 0.05, 2.5)); put(new THREE.CircleGeometry(0.55, 40), 'soft', 0x171412, '', at(0, CY - 0.05, 2.44)); for (let i = 0; i < 9; i++) { const a = i / 9 * Math.PI * 2; put(pill(0.13, 0.26, 0.12, 0.6), 'chrome', 0xb3ab9c, '', at(Math.sin(a) * 0.36, CY - 0.05 + Math.cos(a) * 0.36, 2.47, 0, 0, -a)); } put(new THREE.TorusGeometry(0.642, 0.022, 8, 48), 'chrome', 0xe2c46a, '', at(0, CY - 0.05, 2.04));
  put(new THREE.SphereGeometry(0.17, 26, 16).scale(1, 1, 1.7), 'gloss', red, 'elica', at(0, 0, 0.06)); for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2; put(pill(0.17, 0.86, 0.04, 0.7), 'gloss', 0x3a2a20, 'elica', at(Math.sin(a) * 0.52, Math.cos(a) * 0.52, 0, 0, 0.35, -a)); put(pill(0.155, 0.13, 0.043, 0.7), 'gloss', 0xf4c23a, 'elica', at(Math.sin(a) * 0.88, Math.cos(a) * 0.88, 0, 0, 0.35, -a)); } put(new THREE.CircleGeometry(0.98, 44), 'glass', 0xffffff, 'elica', at(0, 0, 0.0)); put(new THREE.CircleGeometry(0.98, 44).rotateY(Math.PI), 'glass', 0xffffff, 'elica', at(0, 0, 0.0));
  // the wing: one plank with round tips under the two, cream with red tips; PULLI in big letters
  const ala = (L, a, b, sw, h, bev = 0.045) => { const s = new THREE.Shape(); s.moveTo(0, a / 2); s.lineTo(L - 0.3, b / 2 - sw); s.quadraticCurveTo(L, b / 2 - sw - 0.05, L, -sw); s.quadraticCurveTo(L, -b / 2 - sw + 0.05, L - 0.3, -b / 2 - sw); s.lineTo(0, -a / 2); return new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: true, bevelSize: bev, bevelThickness: bev, bevelSegments: 4, curveSegments: 12 }).rotateX(Math.PI / 2); }, DI = 0.07, WY = 0.47, ZA = 0.30, PEN = { P: [[0, 0, 0, 1], [0, 1, 0.55, 1], [0.55, 1, 0.55, 0.5], [0.55, 0.5, 0, 0.5]], U: [[0, 1, 0, 0], [0, 0, 0.55, 0], [0.55, 0, 0.55, 1]], L: [[0, 1, 0, 0], [0, 0, 0.5, 0]], I: [[0, 0, 0, 1]] };
  for (const s of [1, -1]) { const M = at(s * 0.7, WY, ZA, 0, 0, s * DI, s, 1, 1), su = q => M.clone().multiply(q); put(ala(2.25, 1.5, 1.12, 0.04, 0.11), 'gloss', cream, '', M); put(ala(0.44, 1.17, 0.98, 0.0, 0.125, 0.05), 'paint', red, '', su(at(1.84, 0.005, -0.045))); put(new THREE.BoxGeometry(0.05, 0.225, 1.28), 'gloss', 0xe2b84a, '', su(at(1.79, -0.055, -0.035)));
    put(new THREE.BoxGeometry(1.5, 0.012, 0.03), 'soft', 0xc9bfa8, '', su(at(0.95, 0.048, -0.36))); put(pill(0.7, 0.4, 1.7, 0.5), 'paint', red, '', at(s * 0.66, 0.46, ZA)); // the seam of the flap, the root
    { const T = [...'PULLI'], W = { P: 0.55, U: 0.55, L: 0.5, I: 0 }, H = 0.52, K2 = 0.40, tot = T.reduce((a, c) => a + W[c] * K2 + 0.13, -0.13); let x = s > 0 ? 1.07 + tot / 2 : -(1.07 - tot / 2); for (const c of T) { for (const [a, b, e, f] of PEN[c]) { const X0 = x - a * K2, X1 = x - e * K2, Z0 = (b - 0.5) * H, Z1 = (f - 0.5) * H, len = Math.hypot(X1 - X0, Z1 - Z0) + 0.085, Q = at((X0 + X1) / 2, 0.052, (Z0 + Z1) / 2 + 0.08, 0, Math.atan2(X1 - X0, Z1 - Z0), 0); put(new THREE.BoxGeometry(0.085, 0.014, len), 'gloss', red, '', at(s * 0.7, WY, ZA, 0, 0, s * DI).multiply(Q)); } x -= W[c] * K2 + 0.13; } }
    put(new THREE.SphereGeometry(0.05, 14, 10), 'light', s > 0 ? 0xff3a30 : 0x36e070, '', su(at(2.27, -0.03, 0.02))); put(pill(0.12, 0.42, 0.34, 0.5), 'paint', red, '', at(s * 1.0, 0.33, WZ - 0.75, 0.5)); put(tube([[s * 1.0, 0.42, 0.95], [s * 1.0, 0.36, 1.2], [s * 0.98, 0.34, WZ]], 0.045, false, 14), 'chrome', 0xc9ccd2);
    put(ala(1.12, 0.62, 0.42, 0.08, 0.05, 0.03), 'gloss', cream, '', at(s * 0.12, 0.93, -2.88, 0, 0, 0, s, 1, 1)); put(ala(0.26, 0.42, 0.34, 0.0, 0.055, 0.034), 'paint', red, '', at(s * 1.0, 0.934, -2.955, 0, 0, 0, s, 1, 1)); put(new THREE.CylinderGeometry(0.04, 0.045, 0.55, 14).rotateX(Math.PI / 2), 'chrome', 0x9a9488, '', at(s * 0.52, 0.36, 1.75, 0.05)); }
  // the fin, with the orange cheek of a cockatiel
  { const s = new THREE.Shape(); s.moveTo(-0.42, 0); s.quadraticCurveTo(-0.6, 0.98, -0.28, 1.08); s.quadraticCurveTo(0.02, 1.08, 0.2, 0.55); s.quadraticCurveTo(0.34, 0.2, 0.85, 0); put(new THREE.ExtrudeGeometry(s, { depth: 0.05, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.03, bevelSegments: 4, curveSegments: 14 }).translate(0, 0, -0.025).rotateY(-Math.PI / 2), 'paint', red, '', at(0, 0.94, -2.86)); for (const s2 of [1, -1]) { put(new THREE.CylinderGeometry(0.235, 0.235, 0.012, 30).rotateZ(Math.PI / 2), 'gloss', cream, '', at(s2 * 0.062, 1.5, -2.98)); put(new THREE.CylinderGeometry(0.14, 0.14, 0.014, 26).rotateZ(Math.PI / 2), 'gloss', 0xf08a3a, '', at(s2 * 0.066, 1.48, -2.96)); } }
  for (const s of [1, -1]) put(tube([[s * 0.915, 0.70, -1.0], [s * 0.965, 0.70, -0.4], [s * 0.97, 0.70, 0.3], [s * 0.87, 0.71, 1.0], [s * 0.67, 0.72, 1.9]], 0.022, false, 40), 'gloss', cream); // the line along the flank
}
function panzer(put, at, pill, tube, D) {
  const rr = (w, d, r) => { const s = new THREE.Shape(), x = w / 2, z = d / 2; s.moveTo(-x + r, -z); s.lineTo(x - r, -z); s.quadraticCurveTo(x, -z, x, -z + r); s.lineTo(x, z - r); s.quadraticCurveTo(x, z, x - r, z); s.lineTo(-x + r, z); s.quadraticCurveTo(-x, z, -x, z - r); s.lineTo(-x, -z + r); s.quadraticCurveTo(-x, -z, -x + r, -z); return s; }, ZT = -0.2, dark = 0x23251c, pale = 0xf2ead2;
  const plate = (sh, h, y, z = 0) => put(new THREE.ExtrudeGeometry(sh, { depth: h - 0.05, bevelEnabled: true, bevelSize: 0.025, bevelThickness: 0.025, bevelSegments: 3, curveSegments: 40 }).rotateX(Math.PI / 2), 'paint', D.paint, '', at(0, y - 0.025, z));
  const deck = rr(2.06, 4.0, 0.28), hole = new THREE.Path(); hole.absarc(0, -ZT, 0.88, 0, Math.PI * 2, true); deck.holes.push(hole); plate(deck, 0.12, 0.97); // the deck covers the tracks; the crew sits in the round hole
  { const p = [[-1.95, 0.5], [-1.72, 0.24], [1.6, 0.24], [2.02, 0.56], [1.86, 0.86], [-1.9, 0.86]], sh = new THREE.Shape(); p.forEach(([z, y], i) => i ? sh.lineTo(z, y) : sh.moveTo(z, y)); const g = new THREE.ExtrudeGeometry(sh, { depth: 0.1, bevelEnabled: false }); for (const sd of [1, -1]) put(g, 'paint', D.paint, '', at(sd * 0.66 + 0.05, 0, 0, 0, -Math.PI / 2, 0)); const strip = (a, b) => { const w = Math.hypot(b[0] - a[0], b[1] - a[1]); put(new THREE.BoxGeometry(1.34, 0.05, w + 0.03), 'paint', D.paint, '', at(0, (a[1] + b[1]) / 2, (a[0] + b[0]) / 2, -Math.atan2(b[1] - a[1], b[0] - a[0]))); }; for (let i = 0; i < 4; i++) strip(p[i], p[i + 1]); strip(p[5], p[0]); }
  put(new THREE.LatheGeometry([[0.87, 0.42], [0.87, 1.1], [0.9, 1.15], [0.96, 1.15], [1.0, 1.1], [1.03, 0.94]].reverse().map(q => new THREE.Vector2(...q)), 56), 'paint', D.paint, '', at(0, 0, ZT)); put(new THREE.TorusGeometry(0.93, 0.045, 10, 60).rotateX(Math.PI / 2), 'soft', D.leather, '', at(0, 1.155, ZT)); put(new THREE.CircleGeometry(0.88, 40).rotateX(-Math.PI / 2), 'soft', D.interior, '', at(0, 0.43, ZT));
  for (let i = 0; i < 16; i++) { const a = i / 16 * Math.PI * 2; put(new THREE.SphereGeometry(0.028, 10, 6), 'chrome', 0xb9bca8, '', at(Math.sin(a) * 1.025, 1.0, ZT + Math.cos(a) * 1.025)); }
  // the gun: short, round and friendly, with a cockatiel's orange cheek on its muzzle ring
  put(pill(0.62, 0.36, 0.42, 0.55), 'paint', D.paint, '', at(0, 1.03, 0.86)); put(new THREE.CylinderGeometry(0.12, 0.145, 1.2, 28).rotateX(Math.PI / 2 - 0.09), 'paint', D.paint, '', at(0, 1.1, 1.55)); put(new THREE.CylinderGeometry(0.18, 0.18, 0.3, 28).rotateX(Math.PI / 2 - 0.09), 'paint', D.paint, '', at(0, 1.165, 2.2)); for (const z of [2.08, 2.32]) put(new THREE.TorusGeometry(0.18, 0.028, 10, 32).rotateX(-0.09), 'gloss', 0xf08a3a, '', at(0, 1.1 + (z - 1.55) * 0.09, z)); put(new THREE.CircleGeometry(0.13, 24), 'soft', 0x0c0c0a, '', at(0, 1.18, 2.356, -0.09));
  for (const sd of [1, -1]) { put(pill(0.26, 0.5, 2.9, 0.5), 'soft', dark, '', at(sd * 0.86, 0.42, 0)); for (const z of [-0.9, -0.45, 0, 0.45, 0.9]) { put(new THREE.CylinderGeometry(0.19, 0.19, 0.3, 26).rotateZ(Math.PI / 2), 'paint', D.paint, '', at(sd * 0.87, 0.255, z)); put(new THREE.TorusGeometry(0.185, 0.022, 8, 28).rotateY(Math.PI / 2), 'soft', dark, '', at(sd * 1.02, 0.255, z)); put(new THREE.SphereGeometry(0.055, 12, 8), 'chrome', 0xc9ccc0, '', at(sd * 1.02, 0.255, z)); }
    put(new THREE.CylinderGeometry(0.115, 0.1, 0.1, 22).rotateX(Math.PI / 2), 'gloss', 0x2a2c24, '', at(sd * 0.74, 1.04, 1.78)); put(new THREE.SphereGeometry(0.095, 20, 12).scale(1, 1, 0.5), 'light', 0xfff0c8, '', at(sd * 0.74, 1.04, 1.82)); put(new THREE.BoxGeometry(0.16, 0.1, 0.04), 'light', 0xff2a22, '', at(sd * 0.78, 0.92, -2.03));
    put(new THREE.CylinderGeometry(0.17, 0.17, 0.62, 26).rotateZ(Math.PI / 2), 'gloss', 0x6f8448, '', at(sd * 0.42, 1.14, -1.72)); for (const x of [0.18, 0.42, 0.66]) put(new THREE.TorusGeometry(0.173, 0.016, 8, 28).rotateY(Math.PI / 2), 'chrome', 0x9c9f8c, '', at(sd * x, 1.14, -1.72)); // drums
    put(tube([[sd * 0.6, 0.7, -1.92], [sd * 0.62, 0.7, -2.12], [sd * 0.62, 0.82, -2.18]], 0.06, false, 16), 'chrome', 0x6a6c62); put(new THREE.CylinderGeometry(0.17, 0.17, 0.02, 30), 'gloss', pale, '', at(sd * 0.7, 0.98, 1.2)); put(new THREE.CylinderGeometry(0.1, 0.1, 0.024, 26), 'gloss', 0xf08a3a, '', at(sd * 0.7, 0.98, 1.2)); }
  for (let i = 0; i < 6; i++) put(pill(0.95, 0.03, 0.05, 0.4), 'soft', dark, '', at(0, 0.985, -1.32 + i * -0.045 + 0.02)); put(new THREE.CylinderGeometry(0.012, 0.016, 1.5, 8), 'chrome', 0x5a5c50, '', at(-0.85, 1.7, -1.55)); { const sh = new THREE.Shape(); sh.moveTo(0, 0); sh.lineTo(0, 0.3); sh.lineTo(-0.5, 0.15); put(new THREE.ExtrudeGeometry(sh, { depth: 0.012, bevelEnabled: false }).rotateY(-Math.PI / 2), 'gloss', 0xd8452f, '', at(-0.85, 2.12, -1.56)); }
  for (const x of [-0.4, 0.4]) { put(pill(0.5, 0.17, 0.52, 0.4), 'soft', D.leather, '', at(x, 0.6, -0.34)); put(pill(0.5, 0.6, 0.16, 0.45), 'soft', D.leather, '', at(x, 0.84, -0.68, -0.15)); } put(pill(1.1, 0.2, 0.2, 0.45), 'soft', D.interior, '', at(0, 0.86, 0.5)); for (const x of [0.32, 0.5]) put(new THREE.CylinderGeometry(0.05, 0.05, 0.03, 18).rotateX(Math.PI / 2 - 0.3), 'light', 0xffe2a0, '', at(x, 0.92, 0.41));
}
// one link of the track, and where link i is after the tank has rolled a distance d: along the bottom, round the front, back on top
export const cingoloG = () => { const a = new THREE.BoxGeometry(0.32, 0.045, 0.17), b = new THREE.BoxGeometry(0.32, 0.035, 0.05).translate(0, -0.035, 0); const g = new THREE.BufferGeometry(), P = [], N = []; for (const q of [a, b]) { const t = q.toNonIndexed(); P.push(...t.attributes.position.array); N.push(...t.attributes.normal.array); } g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); return g; };
export const CING = { n: 40, R: 0.355, y: 0.41, z: 1.4 };
export function maglia(i, d, o) { const { n, R, y, z } = CING, arc = Math.PI * R, len = 4 * z + 2 * arc; let t = ((i / n * len - d) % len + len) % len; if (t < 2 * z) { o.z = -z + t; o.y = y - R; o.a = 0; } else if ((t -= 2 * z) < arc) { const q = t / R; o.z = z + Math.sin(q) * R; o.y = y - Math.cos(q) * R; o.a = -q; } else if ((t -= arc) < 2 * z) { o.z = z - t; o.y = y + R; o.a = Math.PI; } else { const q = (t - 2 * z) / R; o.z = -z - Math.sin(q) * R; o.y = y + Math.cos(q) * R; o.a = Math.PI - q; } return o; }
