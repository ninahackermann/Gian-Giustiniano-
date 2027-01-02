// Sfida in volo: a wild mountain valley. Terrain sculpted with water erosion in Blender (blend/script/planata), a decimated mesh
// plus a picture of its fine normals and one of its materials; rock, meadow and soil are photographs of surfaces modelled in Blender.
import * as THREE from 'three';
import { scene, renderer, rng, clamp, lerp, sstep, isMobile, GFX, worldAt, pathAt, setPlan } from './core.js'; import { dipinta } from './core.js';
import { cut, PLANTS } from './alberi.js';
import { timeU } from './strade.js';
import { ricorda } from './core.js'; import { figuraDi } from './album.js';

const LOW = GFX === 'risparmio', V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), ANISO = Math.min(isMobile && GFX !== 'hd' ? 4 : 8, renderer.capabilities.getMaxAnisotropy());
export const bytes = s => { const a = atob(s), u = new Uint8Array(a.length); for (let i = 0; i < a.length; i++) u[i] = a.charCodeAt(i); return u.buffer; };
let G = null, D = null, HT = null, load = null, near = [], far = [], leaves = null, soffi = [];
export const planataPronta = () => !!G;

// the line the valley was modelled along (art/blender/planata/percorso.json: one point every 12 m, from metre 1100): the river, the two dirt
// tracks and the falls lie on it, whatever course is flown today
const LV = [[759.2,621.7],[760.5,633.6],[761.4,645.6],[761.8,657.6],[761.8,669.6],[761.6,681.6],[761.5,693.6],[761.9,705.6],[763.3,717.5],[765.9,729.2],[770.0,740.5],[775.7,751.0],[782.9,760.6],[791.3,769.1],[800.6,776.8],[810.4,783.7],[820.5,790.1],[830.5,796.7],[840.3,803.7],[849.6,811.2],[858.3,819.6],[866.1,828.7],[872.8,838.6],[878.2,849.3],[882.3,860.6],[885.0,872.3],[886.4,884.2],[887.1,896.2],[887.4,908.2],[887.8,920.2],[888.2,932.1],[888.8,944.1],[889.5,956.1],[890.2,968.1],[890.8,980.1],[891.1,992.1],[890.9,1004.1],[889.9,1016.0],[888.1,1027.9],[885.4,1039.6],[882.1,1051.1],[878.3,1062.5],[874.3,1073.8],[870.4,1085.2],[866.8,1096.6],[863.8,1108.2],[861.5,1120.0],[860.1,1131.9],[859.8,1143.9],[860.7,1155.9],[863.0,1167.6],[866.8,1179.0],[872.1,1189.7],[879.0,1199.6],[887.3,1208.3],[896.7,1215.7],[906.9,1221.9],[917.7,1227.1],[928.9,1231.4],[940.3,1235.2],[951.8,1238.7],[963.3,1242.1],[974.8,1245.4],[986.4,1248.8],[997.9,1252.1],[1009.5,1255.3],[1021.1,1258.3],[1032.8,1261.0],[1044.5,1263.4],[1056.3,1265.6],[1068.2,1267.5],[1080.1,1269.2],[1092.0,1270.5],[1103.9,1271.6],[1115.9,1272.2],[1127.9,1272.4],[1139.9,1272.2],[1151.9,1271.6],[1163.9,1271.0],[1175.9,1270.4],[1187.9,1270.4],[1199.8,1271.0],[1211.7,1272.7],[1223.4,1275.5],[1234.7,1279.5],[1245.5,1284.6],[1255.9,1290.7],[1265.8,1297.5],[1275.2,1304.9],[1284.4,1312.6],[1293.3,1320.6],[1302.1,1328.8],[1310.9,1337.0],[1319.8,1345.1],[1328.8,1352.9],[1338.2,1360.4],[1348.0,1367.4],[1358.3,1373.6],[1369.1,1378.8],[1380.3,1383.1],[1391.8,1386.4],[1403.5,1389.0],[1415.3,1390.9],[1427.2,1392.6],[1439.1,1394.3],[1451.0,1396.2],[1462.7,1398.5],[1474.4,1401.2],[1486.0,1404.3],[1497.5,1407.8],[1508.9,1411.6],[1520.2,1415.7],[1531.4,1420.0],[1542.5,1424.5],[1553.5,1429.2],[1564.4,1434.2],[1575.3,1439.3],[1586.1,1444.5],[1596.9,1449.8],[1607.7,1455.0],[1618.5,1460.1],[1629.4,1465.2],[1640.3,1470.2],[1651.4,1474.7],[1662.7,1478.9],[1674.0,1482.9]];
const lungo = (s, u) => { const f = clamp((s - 1100) / 12, 0, LV.length - 1.001), i = f | 0, t = f - i, a = LV[i], b = LV[i + 1], P = LV[Math.max(0, i - 1)], Q = LV[Math.min(LV.length - 1, i + 2)], d1 = [b[0] - P[0], b[1] - P[1]], d2 = [Q[0] - a[0], Q[1] - a[1]], dx = lerp(d1[0], d2[0], t), dz = lerp(d1[1], d2[1], t), l = Math.hypot(dx, dz) || 1; return { x: lerp(a[0], b[0], t) + dz / l * u, z: lerp(a[1], b[1], t) - dx / l * u }; };

// height of the ground in world coordinates
export function quota(x, z) { const n = D.h.n, f = clamp((x - D.x0) / D.lato * (n - 1), 0, n - 1.001), g = clamp((z - D.z0) / D.lato * (n - 1), 0, n - 1.001), i = f | 0, j = g | 0, k = j * n + i, a = f - i, b = g - j; return D.h.lo + (D.h.hi - D.h.lo) / 65535 * lerp(lerp(HT[k], HT[k + 1], a), lerp(HT[k + n], HT[k + n + 1], a), b); }

const pic = async (src, srgb, rep = true) => { const t = new THREE.Texture(await figuraDi(src)); if (srgb) t.colorSpace = THREE.SRGBColorSpace; if (rep) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = ANISO; t.needsUpdate = true; return t; }; // (src: an address, or the name of a picture of an album)
const geom = d => { const q = new Uint16Array(bytes(d.p)), p = new Float32Array(d.nv * 3); for (let i = 0; i < p.length; i++) p[i] = d.min[i % 3] + (d.max[i % 3] - d.min[i % 3]) * q[i] / 65535; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setIndex(new THREE.BufferAttribute(d.w ? new Uint32Array(bytes(d.i)) : new Uint16Array(bytes(d.i)), 1)); g.computeVertexNormals(); return g; };
// the ground away from the river, straight from the map of the heights: cells of 5 m near the course, of 10 m further off; where the modelled ground lies (salta) there is none.
// On the edge of a fine block the odd points follow the coarse block beside it, so there are no cracks. It joins the modelled ground in one geometry
function griglia(d, base) { const n = d.h.n, nb = (n - 1 + 7) >> 3, st = d.lato / (n - 1), S = new Uint8Array(bytes(d.g.salta)), F = new Uint8Array(bytes(d.g.fine)), bit = (A, i) => A[i >> 3] >> (i & 7) & 1, fine = (a, b) => a < 0 || b < 0 || a >= nb || b >= nb || bit(F, b * nb + a), H = (i, j) => d.h.lo + (d.h.hi - d.h.lo) / 65535 * HT[j * n + i];
  const p = Array.from(base.attributes.position.array), ix = Array.from(base.index.array); let id = new Map();
  for (let b = 0; b < nb; b++) for (let a = 0; a < nb; a++) { const i0 = a * 8, j0 = b * 8, fi = fine(a, b), k = fi ? 1 : 2, W = !fine(a - 1, b), E = !fine(a + 1, b), N = !fine(a, b - 1), Z = !fine(a, b + 1); id.clear();
    const v = (i, j) => { const q = j * n + i; let o = id.get(q); if (o === undefined) { let y = H(i, j); if (fi) { if ((j - j0) % 2 && (W && i === i0 || E && i === i0 + 8)) y = (H(i, j - 1) + H(i, j + 1)) / 2; if ((i - i0) % 2 && (N && j === j0 || Z && j === j0 + 8)) y = (H(i - 1, j) + H(i + 1, j)) / 2; } o = p.length / 3; p.push(d.x0 + i * st, y, d.z0 + j * st); id.set(q, o); } return o; };
    for (let j = j0; j < Math.min(j0 + 8, n - 1); j += k) for (let i = i0; i < Math.min(i0 + 8, n - 1); i += k) { if (fi && bit(S, j * (n - 1) + i)) continue; const A = v(i, j), B = v(i + k, j), C = v(i, j + k), D = v(i + k, j + k); if (Math.abs(p[A * 3 + 1] - p[D * 3 + 1]) <= Math.abs(p[B * 3 + 1] - p[C * 3 + 1])) ix.push(A, C, D, A, D, B); else ix.push(A, C, B, B, C, D); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(ix), 1)); g.computeVertexNormals(); return g; }
// the same ground for the squares far from the camera: only the cells of 10 m, one row wider than the square, so that no crack shows
function lontano(d, lato, key) { const n = d.h.n, st = d.lato / (n - 1), H = (i, j) => d.h.lo + (d.h.hi - d.h.lo) / 65535 * HT[j * n + i], [kx, kz] = key.split('|').map(Number), da = (k, o) => clamp(Math.floor((k * lato - o) / st / 2) * 2 - 2, 0, n - 2), a = (k, o) => clamp(Math.ceil(((k + 1) * lato - o) / st / 2) * 2 + 2, 0, n - 1), i0 = da(kx, d.x0), i1 = a(kx, d.x0), j0 = da(kz, d.z0), j1 = a(kz, d.z0), I = [], J = [], p = [], ix = [];
  for (let i = i0; i < i1; i += 2) I.push(i); I.push(i1); for (let j = j0; j < j1; j += 2) J.push(j); J.push(j1); for (const j of J) for (const i of I) p.push(d.x0 + i * st, H(i, j), d.z0 + j * st);
  const w = I.length; for (let j = 0; j < J.length - 1; j++) for (let i = 0; i < w - 1; i++) { const A = j * w + i, B = A + 1, C = A + w, D = C + 1; if (Math.abs(p[A * 3 + 1] - p[D * 3 + 1]) <= Math.abs(p[B * 3 + 1] - p[C * 3 + 1])) ix.push(A, C, D, A, D, B); else ix.push(A, C, B, B, C, D); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setIndex(ix); g.computeVertexNormals(); g.computeBoundingSphere(); return g; }
const small = d => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(d.p, 3)); g.setIndex(d.i); g.computeVertexNormals(); return g; };

export const NOI = 'float ph(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*7.31+p.y*3.17); } float pn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(ph(i),ph(i+vec2(1,0)),f.x),mix(ph(i+vec2(0,1)),ph(i+vec2(1,1)),f.x),f.y); }\n';
// kind 0: the valley (with its two pictures); 1: loose rocks and spires; 2: the far mountains
function terreno(T, kind) {
  const m = new THREE.MeshStandardMaterial({ roughness: 0.94, metalness: 0 });
  m.onBeforeCompile = sh => {
    Object.assign(sh.uniforms, { tN: { value: T.normali }, tM: { value: T.materiali }, tR: { value: T.roccia }, tRn: { value: T.roccia_n }, tG: { value: T.prato }, tGn: { value: T.prato_n }, tD: { value: T.terra }, tDn: { value: T.terra_n }, uO: { value: new THREE.Vector3(D.x0, D.z0, D.lato) } });
    sh.vertexShader = 'varying vec3 vP, vG;\n' + sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
      vec4 wp0 = vec4(transformed, 1.); vec3 wn0 = objectNormal;
      #ifdef USE_INSTANCING
        wp0 = instanceMatrix * wp0; wn0 = mat3(instanceMatrix) * wn0;
      #endif
      vP = (modelMatrix * wp0).xyz; vG = normalize(mat3(modelMatrix) * wn0);`);
    sh.fragmentShader = 'uniform sampler2D tN,tM,tR,tRn,tG,tGn,tD,tDn; uniform vec3 uO; varying vec3 vP, vG;\n' + NOI + 'vec3 pN; float pAO;\n' + sh.fragmentShader.replace('#include <map_fragment>', `
      vec3 N = normalize(vG); float ao = 1., rock, dirt = 0., wood = 0., dist = length(vViewPosition), far1 = smoothstep(60., 420., dist);
      ${kind === 0 ? `vec2 mu = (vP.xz - uO.xy) / uO.z; vec3 q = texture2D(tN, mu).rgb; N.xz = q.rg * 2. - 1.; N.y = sqrt(max(.02, 1. - dot(N.xz, N.xz))); N = normalize(N); ao = q.b; vec3 w = texture2D(tM, mu).rgb; rock = w.r; dirt = w.g; wood = w.b;`
      : kind === 1 ? 'float gm = pn(vP.xz*.5)*.3; rock = 1. - smoothstep(.72, .93, N.y + gm - .15);' : 'rock = smoothstep(.90, .70, N.y + .12*(pn(vP.xz*.012)-.5));'}
      vec3 b = pow(abs(N), vec3(5.)); b /= b.x + b.y + b.z; float big = pn(vP.xz * .021), mid = pn(vP.xz * .11 + 7.);
      float s1 = .105, s2 = .031; // the same rock at two sizes: near it is crisp, from afar it never repeats
      vec3 r1 = texture2D(tR, vP.zy*s1).rgb*b.x + texture2D(tR, vP.xz*s1).rgb*b.y + texture2D(tR, vP.xy*s1).rgb*b.z;
      vec2 wr = vec2(big, pn(vP.xz*.017 + 31.) + .6*sin(vP.y*.013)) * 1.3; mat2 rr = mat2(.8,.6,-.6,.8)*s2; // turned and bent, or the rows of the picture show on the great walls
      vec3 r2 = texture2D(tR, rr*vP.zy+wr).rgb*b.x + texture2D(tR, rr*vP.xz+wr).rgb*b.y + texture2D(tR, rr*vP.xy+wr).rgb*b.z;
      vec3 cr = mix(r1, r2, .35 + .45*far1) * mix(vec3(1.75,1.68,1.60), vec3(1.95,1.78,1.55), big); cr *= .80 + .10*sin(vP.y*.4 + 5.*big + 2.*mid) + .22*mid; cr *= mix(1., .55 + 2.6*texture2D(tR, vP.zy*.012 + vP.xx*.009).r, .55); cr = mix(cr, cr*vec3(.80,.86,.66), smoothstep(.55,.8,mid)*smoothstep(.2,.7,N.y));
      vec2 gu = vP.xz*.21; vec3 g1 = texture2D(tG, gu).rgb, g2 = texture2D(tG, mat2(.8,.6,-.6,.8)*vP.xz*.047+.2).rgb;
      vec3 cg = mix(g1, g2, .3 + .5*far1) * 2.05; cg *= mix(vec3(.80,.90,.80), vec3(1.30,1.14,.86), smoothstep(.25,.8,big*.6+mid*.4)); cg = mix(vec3(dot(cg, vec3(.35,.5,.15))), cg, .74) * vec3(1.06,.90,.92); cg = mix(cg, cg*vec3(.52,.56,.54), wood*.75);
      vec3 cd = mix(texture2D(tD, vP.xz*.23).rgb, texture2D(tD, vP.zx*.061+.4).rgb, .3+.4*far1) * vec3(1.62,1.55,1.48);
      cd = mix(cd, vec3(dot(cd, vec3(.36))) * vec3(1.04, 1., .93), smoothstep(.97, .88, N.y) * .62); // screes are stone, not path
      vec3 c = mix(cg, cd, smoothstep(.25,.72, dirt + .28*(g1.g*4.-.35))); c = mix(c, cr, smoothstep(.28,.68, rock + .30*(mid-.5) + .5*(r1.r-.16)));
      ${kind === 2 ? 'float snow = smoothstep(300., 385., vP.y + 60.*(big-.5) + 30.*(mid-.5)) * smoothstep(.45,.75,N.y); c = mix(c, vec3(.86,.90,.96), snow);' : ''}
      ${kind === 0 ? 'float snow = smoothstep(300., 385., vP.y + 60.*(big-.5) + 30.*(mid-.5)) * smoothstep(.45,.75,N.y); c = mix(c, vec3(.86,.90,.96), snow);' : ''}
      diffuseColor.rgb = c * mix(1., ao, .75);
      float nf = smoothstep(${isMobile ? '55., 8.' : '110., 12.'}, dist); vec3 dn = vec3(0.);
      if (nf > 0.) { vec3 a = texture2D(tGn, gu).rgb*2.-1., d2 = texture2D(tDn, vP.xz*.23).rgb*2.-1.; vec2 fl = mix(a.xy*.55, d2.xy, smoothstep(.3,.7,dirt)); vec3 rx = texture2D(tRn, vP.zy*s1).rgb*2.-1., ry = texture2D(tRn, vP.xz*s1).rgb*2.-1., rz = texture2D(tRn, vP.xy*s1).rgb*2.-1.;
        vec3 rk = vec3(0., rx.y, rx.x)*b.x + vec3(ry.x, 0., ry.y)*b.y + vec3(rz.x, rz.y, 0.)*b.z; dn = mix(vec3(fl.x, 0., fl.y), rk*1.15, smoothstep(.3,.6,rock)) * nf; }
      pN = normalize(N + dn); pAO = ao;`)
      .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize((viewMatrix * vec4(pN, 0.)).xyz);')
      .replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse *= mix(.35, 1., pAO);\n#include <aomap_fragment>');
  };
  m.customProgramCacheKey = () => 'planata' + kind; return m;
}

// ---------- trees: branches photographed in Blender, laid in whorls ----------
// the ground in squares of the map: what is out of sight is not drawn
function piastrelle(g, lato) { const P = g.attributes.position, I = g.index, M = {}, v = V3(); for (let i = 0; i < I.count; i += 3) { const a = I.getX(i); (M[Math.floor(P.getX(a) / lato) + '|' + Math.floor(P.getZ(a) / lato)] ||= []).push(a, I.getX(i + 1), I.getX(i + 2)); }
  return Object.entries(M).map(([key, L]) => { const q = new THREE.BufferGeometry(); q.userData.key = key; const b = new THREE.Box3(); for (const n in g.attributes) q.setAttribute(n, g.attributes[n]); q.setIndex(new THREE.BufferAttribute(new Uint32Array(L), 1)); for (const i of L) b.expandByPoint(v.fromBufferAttribute(P, i)); q.boundingSphere = b.getBoundingSphere(new THREE.Sphere()); return q; }); }
export function chioma(kind, lod) {
  const p = [], n = [], u = [], r = rng(kind * 7 + lod), quad = (o, a, b, nn, uv) => { const P = [o.clone().sub(a), o.clone().add(a), o.clone().add(a).add(b), o.clone().sub(a).add(b)], T = [[uv[0], uv[1]], [uv[2], uv[1]], [uv[2], uv[3]], [uv[0], uv[3]]]; for (const i of [0, 1, 2, 0, 2, 3]) { p.push(P[i].x, P[i].y, P[i].z); n.push(nn.x, nn.y, nn.z); u.push(...T[i]); } };
  const trunk = (h, w, uv) => { for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI; quad(V3(0, -0.8, 0), V3(Math.cos(a) * w, 0, Math.sin(a) * w), V3(0, h, 0), V3(-Math.sin(a), 0.2, Math.cos(a)), uv); } };
  if (kind === 0 && lod === 2) for (let i = 0; i < 3; i++) { const a = i / 3 * Math.PI, c = Math.cos(a), z = Math.sin(a); quad(V3(0, 0.1, 0), V3(c * 2.7, 0, z * 2.7), V3(0, 12.2, 0), V3(-z * 0.5, 0.8, c * 0.5), [0, 0, 1, 1]); } // from afar one branch standing up is a whole fir
  else if (kind === 0) { const H = 12, L = [15, 7][lod], K = [6, 4][lod]; trunk(H * 0.7, 0.17, [0.499, 0.30, 0.501, 0.32]);
    for (let l = 0; l < L; l++) { const t = l / (L - 0.4), y = 1.1 + (H - 1.6) * Math.pow(t, 0.92), R = (3.1 * Math.pow(1 - t, 0.85) + 0.45) * (0.88 + 0.24 * r()); for (let k = 0; k < K; k++) { const a = (k + (l % 2) * 0.5 + r() * 0.3) / K * 6.283, dr = -0.42 + 0.75 * t + (r() - 0.5) * 0.16, d = V3(Math.cos(a), dr, Math.sin(a)).normalize().multiplyScalar(R), w = V3(-Math.sin(a), (r() - 0.5) * 0.35, Math.cos(a)).multiplyScalar(R * (lod ? 0.44 : 0.30)); quad(V3(0, y, 0), w, d, V3(Math.cos(a) * 0.75, 0.75, Math.sin(a) * 0.75).normalize(), [0, 0, 1, 1]); } }
    for (let i = 0; i < 2; i++) quad(V3(0, H - 1.5, 0), V3(i ? 0 : 0.42, 0, i ? 0.42 : 0), V3(0, 2.0, 0), V3(0, 1, 0), [0.15, 0.3, 0.85, 1]); }
  else { const H = 8.4; if (lod < 2) trunk(H * 0.62, 0.2, [0.492, 0.492, 0.508, 0.508]); const N = [46, 15, 6][lod]; for (let i = 0; i < N; i++) { const a = r() * 6.283, v = r() * 1.7 - 0.7, q = Math.sqrt(Math.max(0, 1 - v * v)), R = 0.62 + 0.4 * r(), o = V3(Math.cos(a) * q * 2.7 * R, H * 0.63 + v * 2.6 * R, Math.sin(a) * q * 2.7 * R), s = [1.08, 1.75, 2.7][lod] * (0.8 + 0.4 * r()), e = new THREE.Euler((r() - 0.5) * 2.4, r() * 6.283, (r() - 0.5) * 2), A = V3(s, 0, 0).applyEuler(e), Bq = V3(0, s, 0).applyEuler(e); quad(o.clone().sub(Bq), A, Bq.multiplyScalar(2), V3(o.x, (o.y - H * 0.5) * 1.1 + 0.6, o.z).normalize(), [0, 0, 1, 1]); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); return g;
}

// ---------- the river and the falls ----------
const acquaT = dipinta(256, 256, (g, n) => { const o = g.createImageData(n, n), r = rng(5), N = n * n, A = new Float32Array(N), B = new Float32Array(N), H = new Float32Array(N), S = Array.from({ length: n }, (_, q) => Math.sin(q / n * Math.PI * 2)), K = Array.from({ length: n }, (_, q) => Math.cos(q / n * Math.PI * 2));
  for (let m = 0; m < 26; m++) { const i = Math.round((r() - 0.5) * 18), j = Math.round((r() - 0.5) * 18), f = r() * 6.28, k = 0.4 + r(), sf = Math.sin(f) * k, cf = Math.cos(f) * k; for (let y = 0, q = 0; y < n; y++) for (let x = 0; x < n; x++, q++) { const w = i * x + j * y & 255, s = S[w] * cf + K[w] * sf, c = K[w] * cf - S[w] * sf; H[q] += s; A[q] += c * i; B[q] += c * j; } }
  for (let q = 0; q < N; q++) { const e = q * 4; o.data[e] = 128 + A[q] * 0.8; o.data[e + 1] = 128 + B[q] * 0.8; o.data[e + 2] = 128 + H[q] * 9; o.data[e + 3] = 255; } g.putImageData(o, 0, 0); }); acquaT.wrapS = acquaT.wrapT = THREE.RepeatWrapping;
function nastro(P, wide, fall, E = [-1, -0.5, 0, 0.5, 1], alto = 0.35) { // P: [x, y, z, steepness 0..1]
  const p = [], u = [], k = [], ix = []; let run = 0; P.forEach((q, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], dx = b[0] - a[0], dz = b[2] - a[2], l = Math.hypot(dx, dz) || 1, w = wide(i / (P.length - 1)); if (i) run += Math.hypot(q[0] - a[0], q[1] - a[1], q[2] - a[2]) * (i > 1 ? 0.5 : 1); for (const e of E) { const x = q[0] + dz / l * w * e, z = q[2] - dx / l * w * e; p.push(x, fall ? Math.max(q[1], quota(x, z)) + alto : q[1], z); u.push(e, run); k.push(q[3]); } if (i) for (let j = 0, m = E.length; j < m - 1; j++) { const o = (i - 1) * m + j; ix.push(o, o + 1, o + m, o + 1, o + m + 1, o + m); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setAttribute('kk', new THREE.Float32BufferAttribute(k, 1)); g.setIndex(ix); g.computeVertexNormals(); return g; }
function acquaMat() {
  const m = new THREE.MeshStandardMaterial({ color: 0x1f4a4c, roughness: 0.08, metalness: 0, transparent: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1 });
  m.onBeforeCompile = sh => { sh.uniforms.tW = { value: acquaT }; sh.uniforms.uT = timeU;
    sh.vertexShader = 'attribute float kk; varying float vK; varying vec2 vU; varying vec3 vP;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vK=kk; vU=uv; vP=position;');
    sh.fragmentShader = 'uniform sampler2D tW; uniform float uT; varying float vK; varying vec2 vU; varying vec3 vP; vec2 wn;\n' + sh.fragmentShader.replace('#include <map_fragment>', `
      float fl = uT*(1.6 + 5.*vK); vec2 a = vec2(vU.x*.55, (vU.y - fl)*mix(.055,.018,vK)); vec3 w1 = texture2D(tW, a + vP.xz*.004).rgb, w2 = texture2D(tW, vec2(vU.x*.9+.3, (vU.y - fl*1.35)*mix(.09,.03,vK))).rgb; wn = (w1.rg + w2.rg - 1.);
      float e = abs(vU.x) + .25*(w1.b - .5), foam = smoothstep(.72,.98,e)*.55*smoothstep(.35,.6,w2.b) + smoothstep(.16,.6,vK)*smoothstep(.30,.62,(w1.b + w2.b)*.5 + .12*vK) + smoothstep(.72,.84,(w1.b+w2.b)*.5)*.28;
      foam = clamp(foam, 0., 1.); diffuseColor.rgb = mix(mix(vec3(.030,.095,.085), vec3(.10,.17,.12), smoothstep(.3,.95,e)), vec3(.90,.95,.97), foam); float str = texture2D(tW, vec2(vU.x*1.7, (vU.y - fl*1.6)*.012)).b, brk = smoothstep(.34,.62, str*.6 + w2.b*.4 + .22*(1.-abs(vU.x))); diffuseColor.a = mix(.90, .97, foam) * smoothstep(1.02,.80,e) * mix(1., brk*(.35+.65*(1.-vU.x*vU.x)), smoothstep(.2,.7,vK));`)
      .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n { float wf = smoothstep(160., 15., length(vViewPosition)); vec3 nw = normalize(vec3(wn.x, 0., wn.y) * mix(.10, .34, wf) + vec3(0., 1., 0.)); normal = normalize(mix((viewMatrix*vec4(nw,0.)).xyz, normal, vK)); }')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = mix(roughness, .8, clamp(foam,0.,1.));'); };
  m.customProgramCacheKey = () => 'fiume'; return m;
}

// falling water: a few channels worn in the rock, threads that speed up as they drop, torn edges; between them the wet stone shows
const RUM = `float ch(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); } float cn(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(ch(i),ch(i+vec2(1,0)),f.x),mix(ch(i+vec2(0,1)),ch(i+vec2(1,1)),f.x),f.y); }\n`;
const VC = 'attribute float kk; varying float vK; varying vec2 vU;\n', vc = sh => { sh.uniforms.uT = timeU; sh.vertexShader = VC + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vK=kk; vU=uv;'); };
export function cascataMat() {
  const m = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.35, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3 });
  m.onBeforeCompile = sh => { vc(sh); sh.fragmentShader = 'uniform float uT; varying float vK; varying vec2 vU;\n' + RUM + sh.fragmentShader.replace('#include <map_fragment>', `
      float x = vU.x, y = vU.y, fl = uT*(3.4 + 5.5*vK);
      float wx = x + .30*(cn(vec2(y*.11, 3.))-.5) + .12*(cn(vec2(y*.42, 9.))-.5);
      float can = cn(vec2(wx*2.6 + 4., y*.045)) *.62 + cn(vec2(wx*6.5, y*.10 + 7.))*.38; // where the rock lets it through
      float fili = cn(vec2(wx*17., (y - fl)*.20))*.55 + cn(vec2(wx*41., (y - fl*1.25)*.34))*.45; // threads
      float onde = cn(vec2(wx*3.2 + 2., (y - fl*.85)*.42)); // pulses of water
      float dens = can + .30*(1.-abs(x)*1.15) + .20*(onde-.5) - .30*vK*(.55-fili);
      float a = smoothstep(.50, .74, dens) * smoothstep(1., .72, abs(x)) * (.45 + .55*smoothstep(.28,.62,fili + .25*onde));
      float bia = smoothstep(.25,.75, fili*.7 + onde*.45) * mix(.45, 1., vK);
      float lon = smoothstep(50., 240., length(vViewPosition)); // from afar the threads melt into one white fall
      a = mix(a, smoothstep(.95,.35,abs(x) + .5*(can-.5))*(.55 + .45*onde), lon*.75); bia = mix(bia, .62 + .38*onde, lon*.8);
      diffuseColor.rgb = mix(vec3(.24,.36,.37), vec3(.90,.95,.97), bia); diffuseColor.a = clamp(a,0.,1.)*mix(.74,.95,bia);`); };
  m.customProgramCacheKey = () => 'cascata'; return m; }
export function bagnatoMat() { // the dark, shining rock beside the water
  const m = new THREE.MeshStandardMaterial({ color: 0x2c2b27, roughness: 0.3, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 });
  m.onBeforeCompile = sh => { vc(sh); sh.fragmentShader = 'uniform float uT; varying float vK; varying vec2 vU;\n' + RUM + sh.fragmentShader.replace('#include <map_fragment>', 'float q = 1.-abs(vU.x) + .55*(cn(vec2(vU.x*3.,vU.y*.16))-.5) + .25*(cn(vec2(vU.x*9.,vU.y*.7))-.5); diffuseColor.a = smoothstep(.25,.85,q)*.5*smoothstep(.0,.25,vK);'); };
  m.customProgramCacheKey = () => 'bagnato'; return m; }
// spray: soft clouds that rise from the foot of the falls and drift away
export function spruzzi(L) { const p = [], f = [], r = rng(77); for (const [x, y, z, R, n] of L) for (let i = 0; i < n * (isMobile ? 0.45 : 0.75); i++) { const a = r() * 6.28, q = R * Math.sqrt(r()); p.push(x + Math.cos(a) * q, y, z + Math.sin(a) * q); f.push(r(), 0.6 + 0.8 * r(), R); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('ff', new THREE.Float32BufferAttribute(f, 3)); const m = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: timeU, uH: { value: innerHeight } },
    vertexShader: 'attribute vec3 ff; uniform float uT, uH; varying float vA, vS; void main(){ float t=fract(ff.x+uT*.16*ff.y); vec3 q=position+vec3(sin(ff.x*40.+uT*.5)*1.2*t, t*(2.+ff.z*.9)*ff.y, cos(ff.x*31.)*1.4*t); vec4 v=modelViewMatrix*vec4(q,1.); gl_Position=projectionMatrix*v; float s=(1.2+ff.z*.75)*(.55+1.1*t); gl_PointSize=min(uH*.35, s*projectionMatrix[1][1]*uH*.5/max(1.,-v.z)); vA=smoothstep(0.,.18,t)*(1.-t)*smoothstep(3.,14.,-v.z); vS=ff.x; }',
    fragmentShader: 'uniform float uT; varying float vA, vS;\n' + RUM + 'void main(){ vec2 c=gl_PointCoord-.5; float d=length(c)*2.; float n=cn(gl_PointCoord*4.+vS*50.+vec2(0.,uT*.5))*.6+cn(gl_PointCoord*9.+vS*20.)*.4; float a=smoothstep(1.,.15,d+.55*(n-.5))*vA*.30; if(a<.004) discard; gl_FragColor=vec4(vec3(.93,.96,.97),a); }' })); m.frustumCulled = false; m.renderOrder = 8; return m; }

// ---------- the rising air ----------
const ariaM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { uT: timeU }, vertexShader: 'varying vec2 vU; varying vec3 vN, vV; void main(){ vU=uv; vec4 p=modelViewMatrix*vec4(position,1.); vN=normalize(normalMatrix*normal); vV=normalize(-p.xyz); gl_Position=projectionMatrix*p; }',
  fragmentShader: 'uniform float uT; varying vec2 vU; varying vec3 vN, vV;\n' + NOI.replace(/ph\(/g, 'ah(').replace(/pn\(/g, 'an(') + `void main(){ float a=vU.x*6.2832, y=vU.y*9.; float s=0.; for(int i=0;i<3;i++){ float f=float(i); float q=a+f*2.094+y*1.15-uT*(2.3+.4*f); float w=.5+.5*cos(q); s+=pow(w,14.)*(.45+.55*an(vec2(q*1.5+f*9.,y*1.7-uT*2.6))); }
    float c=vU.x*24.; float str=pow(an(vec2(mod(c+y*1.8-uT*4.,24.),y*.55-uT*1.7)),4.); float edge=pow(clamp(abs(dot(normalize(vN),normalize(vV))),0.,1.),1.3), v=smoothstep(0.,.10,vU.y)*smoothstep(1.,.62,vU.y); gl_FragColor=vec4(vec3(.96,.99,1.), clamp((s*.55+str*.5)*edge*v,0.,.62)); }` });
const ariaG = new THREE.CylinderGeometry(5.6, 3.6, 46, 40, 1, true).translate(0, 23, 0);
const fogliaG = (() => { const s = new THREE.Shape(); s.moveTo(0, -0.3); s.quadraticCurveTo(0.2, 0, 0, 0.34); s.quadraticCurveTo(-0.2, 0, 0, -0.3); return new THREE.ShapeGeometry(s, 4); })();
// one updraft: a spire of rock in the river, a column of moving air and the leaves it carries
export function corrente(top, k, x, z, guglia = true) { const g = new THREE.Group(); if (guglia) { const s = new THREE.Mesh(D.gug[k % 3], D.rocciaM); s.position.y = top - 52; s.rotation.y = k * 2.1; s.castShadow = s.receiveShadow = true; g.add(s); } const a = new THREE.Mesh(ariaG, ariaM); a.position.y = top; a.renderOrder = 9; g.add(a); g.userData.blades = new THREE.Object3D(); g.userData.aria = a; soffi.push([x, top, z]); return g; }
export const correntiVia = () => { soffi = []; };

// ---------- loading and building ----------
// the pictures of rock, meadow, soil and leaves serve two courses (aerei.js): they are read once
let suoliP = null, foglieP = null;
export const suoliT = () => suoliP ||= import('./modelli/fogli.js').then(async m => { const T = {}; await Promise.all(Object.entries(m.valle_suoli).map(async ([k, v]) => { T[k] = await pic(v, !k.endsWith('_n')); })); return T; }).catch(e => { suoliP = null; throw e; });
export const foglieT = () => foglieP ||= import('./modelli/valle_alberi.js').then(m => pic(m.default.foglie, true, false)).catch(e => { foglieP = null; throw e; });
export function planataLoad() { return load ||= Promise.all(['valle', 'valle_mappe', 'valle_alberi', 'valle_guglie'].map(n => import('./modelli/' + (n === 'valle_mappe' ? 'fogli' : n) + '.js').then(m => m[n] || m.default))).then(async ([d, mp, al, gu]) => {
  const T = {}; await Promise.all([...Object.entries(mp).map(async ([k, v]) => { T[k] = await pic(v, false, false); }), suoliT().then(q => Object.assign(T, q)), foglieT().then(q => { T.foglie = q; }), pic(al.abete, true, false).then(q => { T.abete = q; })]);
  D = d; HT = new Uint16Array(bytes(d.h.d)); const g = new THREE.Group(), r = rng(21), M4 = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0), S = V3(), C = new THREE.Color();
  const terraM = terreno(T, 0); for (const q of piastrelle(griglia(d, geom(d.terra)), 260)) { const T2 = [q, lontano(d, 260, q.userData.key)].map(G => { const m = new THREE.Mesh(G, terraM); m.receiveShadow = true; g.add(m); return m; }); near.push({ c: q.boundingSphere.center, r: q.boundingSphere.radius * 0.72, a: T2[0], b: T2[1], lim: isMobile ? 150 : 520 }); } const monti = new THREE.Mesh(geom(d.monti), terreno(T, 2)); monti.frustumCulled = false; g.add(monti);
  D.rocciaM = terreno(T, 1); D.gug = gu.map(small);
  // trees, in squares of the map: whole near the glider, simpler far away
  const A = new Int16Array(bytes(d.alberi)), cells = {}, CS = 170; for (let i = 0; i < A.length; i += 6) { if (LOW && i % 12) continue; const x = A[i] / 10, z = A[i + 2] / 10, y = quota(x, z); if (Math.max(Math.abs(quota(x + 3, z) - quota(x - 3, z)), Math.abs(quota(x, z + 3) - quota(x, z - 3))) > 8.5 || Math.hypot(x - 709, z - clamp(z, 322, 404)) < 25 || Math.abs((x - 1600) * 0.33 - (z - 1455) * 0.944) < 15 && x > 1400 && x < 1690) continue; (cells[Math.floor(x / CS) + '|' + Math.floor(z / CS) + '|' + A[i + 5]] ||= []).push([x, y, z, A[i + 3] / 1000, A[i + 4] / 1000]); }
  const fm = [cut(T.abete, { alphaTest: 0.14, color: 0xd8dcc8 }, 0.5), cut(T.foglie, { alphaTest: 0.2, color: 0xe6e2cc }, 0.8)], geo = [0, 1].map(k => [0, 1, 2].map(l => chioma(k, l)));
  for (const [k, L] of Object.entries(cells)) { const kind = +k.split('|')[2], pair = [0, 1, 2].map(l => { const m = new THREE.InstancedMesh(geo[kind][l], fm[kind], L.length); L.forEach(([x, y, z, s, a], i) => { m.setMatrixAt(i, M4.compose(S.set(x, y, z).clone(), q.setFromAxisAngle(Y, a), V3(s * (0.9 + 0.2 * Math.sin(a * 5)), s, s))); const v = 0.78 + 0.4 * Math.abs(Math.sin(a * 9.1)); m.setColorAt(i, C.setRGB(v * (1 + 0.14 * Math.sin(a * 3)), v, v * 0.95)); }); m.castShadow = !l && !isMobile; m.receiveShadow = !l; m.computeBoundingSphere(); g.add(m); return m; }); near.push({ c: pair[0].boundingSphere.center, r: pair[0].boundingSphere.radius, a: pair[0], b: pair[1], c3: pair[2] }); }
  // boulders on the banks and on the screes
  { const R = new Int16Array(bytes(d.massi)), by = [[], [], []]; for (let i = 0; i < R.length; i += 6) by[R[i + 5]].push([R[i] / 10, quota(R[i] / 10, R[i + 2] / 10) - 0.1, R[i + 2] / 10, R[i + 3] / 1000, R[i + 4] / 1000]); al.massi.forEach((b, k) => { const sg = small(b), Q = {}; for (const w of by[k]) (Q[Math.floor(w[0] / 300) + '|' + Math.floor(w[2] / 300)] ||= []).push(w); for (const L of Object.values(Q)) { const m = new THREE.InstancedMesh(sg, D.rocciaM, L.length); L.forEach(([x, y, z, s, a], i) => m.setMatrixAt(i, M4.compose(V3(x, y, z), q.setFromAxisAngle(Y, a), V3(s * 1.1, s * (0.7 + 0.3 * Math.sin(a)), s)))); m.castShadow = m.receiveShadow = true; m.computeBoundingSphere(); g.add(m); near.push({ c: m.boundingSphere.center, r: m.boundingSphere.radius, a: m, b: {}, lim: isMobile ? 260 : 700 }); } }); }
  leaves = new THREE.InstancedMesh(fogliaG, new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, roughness: 0.8 }), 11 * 12); for (let i = 0; i < leaves.count; i++) leaves.setColorAt(i, C.set([0x8aa34a, 0xb98a3a, 0x6d8a3a, 0xc9a94e][i % 4])); leaves.frustumCulled = false; g.add(leaves);
  g.traverse(o => { if (o.geometry) o.userData.keep = true; }); g.visible = false; scene.add(g); G = g; return g; }).catch(e => { load = null; throw e; }); }
// what follows the course is laid at the first start, when the course of the flight is the one in use
let posato = false; function posa() { if (posato) return; posato = true; const g = G, r = rng(33), M4 = new THREE.Matrix4(), q = new THREE.Quaternion(), Y = V3(0, 1, 0);
  // grass and flowers beside the two dirt tracks
  { const put = (id, N, sc) => { const L = []; for (let i = 0; i < N; i++) { const land = r() < 0.68, s = land ? 2303 + r() * 165 : 1290 + r() * 76, side = r() < 0.5 ? -1 : 1, u = side * (6.4 + Math.pow(r(), 1.5) * 34), w = lungo(s, u); if (land && Math.hypot(s - 2385, u) < 20) continue; L.push([w.x, quota(w.x, w.z), w.z, sc * (0.7 + 0.7 * r()), r() * 6.28]); } for (const [gg, mm] of PLANTS[id]) { const m = new THREE.InstancedMesh(gg, mm, L.length); L.forEach(([x, y, z, s, a], i) => m.setMatrixAt(i, M4.compose(V3(x, y - 0.03, z), q.setFromAxisAngle(Y, a), V3(s, s, s)))); m.receiveShadow = true; m.frustumCulled = false; g.add(m); } }; const k = LOW ? 0.35 : isMobile ? 0.6 : 1; put('v_erba', 1500 * k | 0, 0.9); put('v_secca', 700 * k | 0, 0.8); put('v_fiori', 650 * k | 0, 0.75); }
  // the river, and two streams falling from the meadow where you land
  const wm = acquaMat(); { const P = []; for (let s = 1408; s <= 2262; s += 5) { const u = 11 * Math.sin(s / 75) + 6 * Math.sin(s / 31 + 1), w = lungo(s, u); P.push([w.x, 3.5 + 7 * sstep(2215, 2262, s) + 6 * sstep(1440, 1408, s), w.z, 0.12 + 0.75 * Math.max(sstep(2212, 2235, s), sstep(1442, 1420, s))]); } const m = new THREE.Mesh(nastro(P, t => 11 + 3 * Math.sin(t * 30)), wm); m.renderOrder = 2; g.add(m); }
  { const cm = cascataMat(), bm = bagnatoMat(), E = []; for (let i = 0; i <= 12; i++) E.push(i / 6 - 1); const SP = [];
    for (const [u0, u1, w0] of [[-27, -11, 3.4], [24, -7, 2.5]]) { const P = [], N = 110; for (let i = 0; i <= N; i++) { const t = i / N, s = 2318 - 96 * t, w = lungo(s, lerp(u0, u1, sstep(0.3, 1, t)) + 2.5 * Math.sin(t * 9) + 0.7 * Math.sin(t * 31 + u0)), y = quota(w.x, w.z); P.push([w.x, y, w.z, 0]); }
      for (let i = 1; i < P.length; i++) P[i][1] = Math.min(P[i][1], P[i - 1][1]); const pend = i => { const a = P[Math.max(0, i - 2)], b = P[Math.min(N, i + 2)]; return (a[1] - b[1]) / (Math.hypot(a[0] - b[0], a[2] - b[2]) || 1); }; P.forEach((q, i) => { q[3] = clamp(pend(i) / 1.5, 0.12, 1); });
      const wd = t => w0 * Math.min(1, 0.14 + t * 6) * (0.62 + 0.75 * t + 0.16 * Math.sin(t * 23) + 0.10 * Math.sin(t * 51 + u0)), wet = new THREE.Mesh(nastro(P, t => wd(t) * 1.75, true, E, 0.16), bm), fall = new THREE.Mesh(nastro(P, wd, true, E, 0.32), cm); wet.renderOrder = 1; fall.renderOrder = 2; g.add(wet, fall);
      let giu = 0; for (let i = 3; i <= N; i++) { const k = P[i][3]; if (k > 0.75) giu += P[i - 1][1] - P[i][1]; else { if (giu > 5) SP.push([P[i][0], P[i][1], P[i][2], Math.min(5, 1.6 + giu * 0.10), 10 + Math.min(16, giu * 0.6 | 0)]); giu = 0; } } const q = P[N]; SP.push([q[0], Math.max(q[1], 3.6), q[2], 4.6, 24]); }
    for (const [s, n] of [[2212, 26], [1444, 20]]) for (const d of [-6, 0, 6]) { const w = lungo(s, 11 * Math.sin(s / 75) + 6 * Math.sin(s / 31 + 1) + d); SP.push([w.x, 3.7, w.z, 4.2, n / 3 | 0]); } // the river has its own two falls
    g.add(spruzzi(SP)); g.userData.spruzzi = SP.length; }
  g.traverse(o => { if (o.geometry) o.userData.keep = true; }); }

let on = false, fogD = 0, vis = []; const wq = V3(); export const planataOn = () => on;
export function planataEntra(hide) { vis = hide.map(o => [o, o.visible]); on = true; posa(); scene.add(G); G.visible = true; fogD = scene.fog.density; setPlan((s, u) => { const w = worldAt(s, u, wq); return quota(w.x, w.z); }); }
export function planataEsce() { if (!on) return; on = false; G.visible = false; ricorda(G, true); scene.remove(G); scene.fog.density = fogD; setPlan(null); for (const [o, v] of vis) o.visible = v; }
const mm = new THREE.Matrix4(), mq = new THREE.Quaternion(), me = new THREE.Euler(), mp = V3(), ms = V3();
export function planataTick(T, cam, hide) { if (!on) return; for (const o of hide) o.visible = false; scene.fog.density = 0.00045;
  const lim = isMobile ? 5 : 210; for (const c of near) { const d = Math.hypot(c.c.x - cam.x, c.c.z - cam.z) - c.r, n = d < (c.lim || (LOW ? 40 : lim)); const l = c.c3 && d > (isMobile ? 210 : 480); c.a.visible = n; c.b.visible = !n && !l; if (c.c3) c.c3.visible = !n && l; }
  let i = 0; for (const [x, y, z] of soffi) for (let k = 0; k < 12 && i < leaves.count; k++, i++) { const t = (T * (0.13 + 0.05 * (k % 3)) + k * 0.381) % 1, a = k * 2.4 + T * (2.1 + 0.3 * (k % 4)), R = 2.2 + 2.6 * t + 0.6 * Math.sin(k * 5); mm.compose(mp.set(x + Math.cos(a) * R, y + t * 42, z + Math.sin(a) * R), mq.setFromEuler(me.set(T * 3 + k, T * 2.3 + k * 2, k)), ms.setScalar(1.1 * Math.min(1, 6 * t, 6 * (1 - t)))); leaves.setMatrixAt(i, mm); }
  for (; i < leaves.count; i++) leaves.setMatrixAt(i, mm.makeScale(0, 0, 0)); leaves.instanceMatrix.needsUpdate = true; }
