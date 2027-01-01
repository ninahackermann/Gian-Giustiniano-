// The bending of space (the city that folds, course 104). The game goes on thinking on a flat road: only the picture is bent, point by point, while it is drawn. The bend is tied to a
// point of the map and a direction, and can do these things, one after the other: one side rises and closes over the other like a lid (k), the ground ahead turns round its own length like a
// corkscrew (t), it runs in waves like a shaken carpet (o), it folds up or down (e). Then everything is brought back to the plane of the kart, so that under the wheels the world is
// always level: the kart, the view, the shadows and the bumps do not know anything about it. In the other courses the switch is off and nothing changes.
import * as THREE from 'three';
import { renderer, clamp, sstep } from './core.js';

// what can be changed, in metres and radians, measured from the anchor (x, z, direction dx dz, height y): e = curvature of the fold (+ = up) along L metres · t = radians per metre of the corkscrew
// between t0 and t1, round an axis c metres over the road · k = curvature of the hinge of the lid, which begins piano metres from the avenue, on the left (lato 1) or on the right (-1), and is arco metres long · o = height of the waves, lu their length, n how
// many, da where the first one begins · a = how much everything that stands leans to the left, from the ground up, people included, as reeds do in the wind (a0 metres: how soon) · zl = length of the pieces into which the road is cut, every one turned a little more than the one before, zk = metre of the first kart (the pieces close to it are in their place), zn = the last piece, which has no end, zt = the time, they bob · ombra = 1: what hangs upside down is in the shade, 0: every part of the town has its own sun · perno = how many metres ahead of the kart (less than nothing: behind it) lies the point that stays still and level
export const PG = { on: false, x: 0, z: 0, dx: 0, dz: 1, y: 0, e: 0, L: 1, t: 0, t0: 0, t1: 1, c: 6, k: 0, piano: 75, arco: 99, lato: 1, ombra: 0, a: 0, a0: 0.9, zl: 0, zk: 0, zn: 0, zt: 0, o: 0, lu: 60, n: 1, da: 0, perno: 0 };
const QUANTI = 10, D = new Float32Array(QUANTI * 4), K = new THREE.Matrix4();

const SC = THREE.ShaderChunk;
SC.fog_pars_vertex += `
#define PIEGA
uniform vec4 uPg[${QUANTI}]; vec4 pgA;
vec3 piega( vec3 p ) {
	vec2 q = p.xz - uPg[1].xy, D = uPg[1].zw; float d = dot( q, D ), u = q.x * D.y - q.y * D.x, h = p.y - uPg[2].x, b = 0., g = 0.;
	float A = uPg[0].z; if ( A != 0. && h > 0. ) { float l = h - uPg[0].w * ( 1. - exp( - h / uPg[0].w ) ); u += sin( A ) * l; h -= ( 1. - cos( A ) ) * l; }
	float k = uPg[4].x; if ( k > 0. ) { float sd = uPg[4].w, x = u * sd - uPg[4].y; if ( x > 0. ) { float l = min( x, uPg[4].z ), a = k * l, c = cos( a ), s = sin( a ), y = ( 1. - c ) / k + ( x - l ) * s; u = sd * ( uPg[4].y + s / k + ( x - l ) * c - h * s ); h = y + h * c; b = a * sd; } }
	float t = uPg[3].x; if ( t != 0. ) { float c0 = uPg[3].w, sn = t * c0, q0 = sqrt( 1. - sn * sn ), x = clamp( d - uPg[3].y, 0., uPg[3].z - uPg[3].y ), a = t * x, c = cos( a ), s = sin( a ); vec3 A = vec3( q0, - sn, 0. ), v = vec3( d - uPg[3].y - x, u, h - c0 ); v = v * c + cross( A, v ) * s + A * ( dot( A, v ) * ( 1. - c ) + x * q0 ); d = uPg[3].y + v.x; u = v.y; h = v.z + c0; b += a; }
	float Z = uPg[9].x; if ( Z > 0. && d > 0. && abs( u ) < 450. ) { float i = min( floor( d / Z ), uPg[9].z ), v = i * Z - uPg[9].y - 12.; if ( v > 0. ) { float r = v < 30. ? v * v / 60. : v - 15., m = min( 1., r / 30. ), F = i < uPg[9].z ? 1. : 0., a = F * ( .0128 * r + m * .05 * sin( uPg[9].w * .7 + i * 2.1 ) ), c = cos( a ), s = sin( a ), y = h - 1.5 - r * mix( .16, .045, F ) + m * .9 * sin( uPg[9].w * .9 + i * 1.7 ); d += r * .10; h = y * c + u * s + 1.5; u = u * c - y * s; b += a; } }
	float o = uPg[8].x, w = 0.; if ( o != 0. ) { float l = uPg[8].y, x = d - uPg[8].w; if ( x > 0. && x < l * uPg[8].z ) { x *= 6.2831853 / l; w = o * .5 * ( 1. - cos( x ) ); float a = atan( o * 3.1415927 / l * sin( x ) ); d -= h * sin( a ); h = h * cos( a ); g = a; } }
	float e = uPg[2].y; h += w; if ( e != 0. ) { float l = clamp( d, 0., uPg[2].z ), a = e * l, c = cos( a ), s = sin( a ), z = s / e + ( d - l ) * c, y = ( 1. - c ) / e + ( d - l ) * s; d = z - h * s; h = y + h * c; g += a; }
	pgA = vec4( cos( b ), sin( b ), cos( g ), sin( g ) ); vec4 v = vec4( d * D.x + u * D.y, h, d * D.y - u * D.x, 1. );
	return vec3( dot( uPg[5], v ), dot( uPg[6], v ), dot( uPg[7], v ) );
}
vec3 piegaN( vec3 n ) { vec2 D = uPg[1].zw; float d = dot( n.xz, D ), u = n.x * D.y - n.z * D.x, h = u * pgA.y + n.y * pgA.x; u = u * pgA.x - n.y * pgA.y;
	float e = d * pgA.z - h * pgA.w; h = d * pgA.w + h * pgA.z; vec3 v = vec3( e * D.x + u * D.y, h, e * D.y - u * D.x ); return vec3( dot( uPg[5].xyz, v ), dot( uPg[6].xyz, v ), dot( uPg[7].xyz, v ) ); }`;
SC.normal_vertex += `
#ifndef FLAT_SHADED
#define PG_N
#endif`;
SC.project_vertex = SC.project_vertex.replace('mvPosition = modelViewMatrix * mvPosition;', `
#if defined( PIEGA ) && ! defined( DRITTO )
if ( uPg[0].x > 0. ) { mvPosition = viewMatrix * vec4( piega( ( modelMatrix * mvPosition ).xyz ), 1. );
#ifdef PG_N
if ( uPg[0].y > 0. ) vNormal = normalize( ( viewMatrix * vec4( piegaN( ( vec4( vNormal, 0. ) * viewMatrix ).xyz ), 0. ) ).xyz );
#endif
} else
#endif
mvPosition = modelViewMatrix * mvPosition;`);

// the numbers reach every program by themselves, when it is its turn to draw
const gl = renderer.getContext(), usa = gl.useProgram, dove = new WeakMap(); let giro = 0, qui = null;
function carica(p) { if (!p) return; let l = dove.get(p); if (!l) dove.set(p, l = { u: gl.getUniformLocation(p, 'uPg[0]'), n: 0 }); if (l.u && l.n !== giro) { gl.uniform4fv(l.u, D); l.n = giro; } }
gl.useProgram = p => { usa.call(gl, p); qui = p; if (giro) carica(p); };
const manda = () => { giro++; carica(qui); };

// the same sums for one point: where it goes (d, u, h) and how it is turned (b round the road, g up and down)
const o = {}, TAU = Math.PI * 2;
function B(d, u, h, o) { let b = 0, g = 0, w = 0; if (PG.a && h > 0) { const l = h - PG.a0 * (1 - Math.exp(-h / PG.a0)); u += Math.sin(PG.a) * l; h -= (1 - Math.cos(PG.a)) * l; } if (PG.k > 0) { const k = PG.k, sd = PG.lato, x = u * sd - PG.piano; if (x > 0) { const l = Math.min(x, PG.arco), a = k * l, c = Math.cos(a), s = Math.sin(a), y = (1 - c) / k + (x - l) * s; u = sd * (PG.piano + s / k + (x - l) * c - h * s); h = y + h * c; b = a * sd; } }
  if (PG.t) { const sn = PG.t * PG.c, q0 = Math.sqrt(1 - sn * sn), x = clamp(d - PG.t0, 0, PG.t1 - PG.t0), a = PG.t * x, c = Math.cos(a), s = Math.sin(a), X = d - PG.t0 - x, Y = u, Z = h - PG.c, k = (q0 * X - sn * Y) * (1 - c) + x * q0; d = PG.t0 + X * c - sn * Z * s + q0 * k; u = Y * c - q0 * Z * s - sn * k; h = Z * c + (q0 * Y + sn * X) * s + PG.c; b += a; } /* a screw: the road runs along the helix, every house stands straight on it */
  if (PG.zl && d > 0 && Math.abs(u) < 450) { const i = Math.min(Math.floor(d / PG.zl), PG.zn), v = i * PG.zl - PG.zk - 12; if (v > 0) { const r = v < 30 ? v * v / 60 : v - 15, m = Math.min(1, r / 30), F = i < PG.zn ? 1 : 0, a = F * (0.0128 * r + m * 0.05 * Math.sin(PG.zt * 0.7 + i * 2.1)), c = Math.cos(a), s = Math.sin(a), y = h - 1.5 - r * (F ? 0.045 : 0.16) + m * 0.9 * Math.sin(PG.zt * 0.9 + i * 1.7), U = u; d += r * 0.10; h = y * c + U * s + 1.5; u = U * c - y * s; b += a; } } /* the pieces of town */
  if (PG.o) { let x = d - PG.da; if (x > 0 && x < PG.lu * PG.n) { x *= TAU / PG.lu; w = PG.o * 0.5 * (1 - Math.cos(x)); const a = Math.atan(PG.o * Math.PI / PG.lu * Math.sin(x)); d -= h * Math.sin(a); h *= Math.cos(a); g = a; } } h += w;
  if (PG.e) { const l = clamp(d, 0, PG.L), a = PG.e * l, c = Math.cos(a), s = Math.sin(a), z = s / PG.e + (d - l) * c, y = (1 - c) / PG.e + (d - l) * s; d = z - h * s; h = y + h * c; g += a; }
  o.d = d; o.u = u; o.h = h; o.b = b; o.g = g; return o; }
export function piegaPunto(v) { if (!D[0]) return v; const x = v.x - PG.x, z = v.z - PG.z; B(x * PG.dx + z * PG.dz, x * PG.dz - z * PG.dx, v.y - PG.y, o); return v.set(o.d * PG.dx + o.u * PG.dz, o.h, o.d * PG.dz - o.u * PG.dx).applyMatrix4(K); }
// how much the world has turned under the kart up to here (for the sky, which does not turn with the road)
export const piegaGiro = { su: 0, lato: 0 };

// what is out of the picture is judged where the bend has taken it; the shadows are worked out on the level world (piatto: their frustum)
const FP = THREE.Frustum.prototype, vede = FP.intersectsSphere, W = new THREE.Sphere();
FP.intersectsSphere = function (s) { if (!D[0] || this.piatto) return vede.call(this, s); W.center.copy(s.center); piegaPunto(W.center); W.radius = s.radius + Math.abs(PG.o) + (PG.zl ? 40 : 0); return vede.call(this, W); };
export const piegaAncora = (x, z, h, y) => Object.assign(PG, { x, z, dx: Math.sin(h), dz: Math.cos(h), y });
export function piegaVia() { Object.assign(PG, { on: false, e: 0, t: 0, k: 0, o: 0, a: 0, zl: 0, perno: 0 }); if (D[0]) { D.fill(0); manda(); } }
// once per picture, when the kart is in its place: C = the point of the road under the kart, h its heading. In a leap the whole town can also turn round the kart: rolla = how much the kart has
// turned in space on to its left side, su = how high it is, qui = where it is drawn (C is then the place it really has over the town)
const Q = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], F = [[0, 0, 0], [0, 0, 0], [0, 1, 0]];
const R2 = new THREE.Matrix4(), T1 = new THREE.Matrix4(), FW = new THREE.Vector3();
export function piegaTick(C, h = 0, rolla = 0, su = 0, qui = null) { if (!PG.on || !PG.e && !PG.t && !PG.k && !PG.o && !PG.a && !PG.zl) { if (D[0]) { D.fill(0); manda(); } piegaGiro.su = piegaGiro.lato = 0; return; }
  const { dx, dz } = PG, cx = C.x + Math.sin(h) * PG.perno, cz = C.z + Math.cos(h) * PG.perno, x = cx - PG.x, z = cz - PG.z; B(x * dx + z * dz, x * dz - z * dx, C.y - PG.y, o);
  piegaGiro.su = o.g; piegaGiro.lato = o.b; const pd = o.d, pu = o.u, ph = o.h;
  // the three axes of the ground under the kart (ahead, left, up of the anchor), as the bend has turned them, in the axes of the world
  const d0 = x * dx + z * dz, u0 = x * dz - z * dx, h0 = C.y - PG.y, diff = (a, b, c, k) => { B(d0 + a, u0 + b, h0 + c, o); const p = [o.d, o.u, o.h]; B(d0 - a, u0 - b, h0 - c, o); const q = [p[0] - o.d, p[1] - o.u, p[2] - o.h]; if (k) { const m = q[0] * k[0] + q[1] * k[1] + q[2] * k[2]; for (let i = 0; i < 3; i++) q[i] -= m * k[i]; } const l = Math.hypot(q[0], q[1], q[2]) || 1; return [q[0] / l, q[1] / l, q[2] / l]; };
  const a0 = diff(0.05, 0, 0), a1 = diff(0, 0.05, 0, a0), A = [...a0, ...a1, a0[1] * a1[2] - a0[2] * a1[1], a0[2] * a1[0] - a0[0] * a1[2], a0[0] * a1[1] - a0[1] * a1[0]]; o.d = pd; o.u = pu; o.h = ph; for (let i = 0; i < 3; i++) { const d = A[i * 3], u = A[i * 3 + 1]; Q[i][0] = d * dx + u * dz; Q[i][1] = A[i * 3 + 2]; Q[i][2] = d * dz - u * dx; }
  F[0][0] = dx; F[0][2] = dz; F[1][0] = dz; F[1][2] = -dx; const px = o.d * dx + o.u * dz, py = o.h, pz = o.d * dz - o.u * dx, q = [cx, C.y, cz];
  D[0] = 1; D[1] = PG.ombra; D[2] = PG.a; D[3] = PG.a0; D[4] = PG.x; D[5] = PG.z; D[6] = dx; D[7] = dz; D[8] = PG.y; D[9] = PG.e; D[10] = PG.L; D[12] = PG.t; D[13] = PG.t0; D[14] = PG.t1; D[15] = PG.c; D[16] = PG.k; D[17] = PG.piano; D[18] = PG.arco; D[19] = PG.lato; D[32] = PG.o; D[33] = PG.lu; D[34] = PG.n; D[35] = PG.da; D[36] = PG.zl; D[37] = PG.zk; D[38] = PG.zn; D[39] = PG.zt;
  const M = K.elements; for (let i = 0; i < 3; i++) { const a = F[0][i] * Q[0][0] + F[1][i] * Q[1][0] + F[2][i] * Q[2][0], b = F[0][i] * Q[0][1] + F[1][i] * Q[1][1] + F[2][i] * Q[2][1], c = F[0][i] * Q[0][2] + F[1][i] * Q[1][2] + F[2][i] * Q[2][2], t = q[i] - a * px - b * py - c * pz; D[20 + i * 4] = M[i] = a; D[21 + i * 4] = M[4 + i] = b; D[22 + i * 4] = M[8 + i] = c; D[23 + i * 4] = M[12 + i] = t; }
  M[3] = M[7] = M[11] = 0; M[15] = 1;
  if (qui) { K.premultiply(T1.makeTranslation(-cx, -C.y - su, -cz)); if (rolla) K.premultiply(R2.makeRotationAxis(FW.set(Math.sin(h), 0, Math.cos(h)), rolla)); K.premultiply(T1.makeTranslation(qui.x, qui.y, qui.z)); for (let i = 0; i < 3; i++) { D[20 + i * 4] = M[i]; D[21 + i * 4] = M[4 + i]; D[22 + i * 4] = M[8 + i]; D[23 + i * 4] = M[12 + i]; } }
  manda(); }
