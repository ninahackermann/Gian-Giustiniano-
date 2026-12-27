// The buoys that mark the lane where the road goes through the sea.
import * as THREE from 'three';
import { timeU, merge, M4 } from './strade.js';
// ---------- buoys along the lane ----------
const paintB = [0xf4552f, 0xfff6e6];
export const buoy = merge([[new THREE.SphereGeometry(0.42, 14, 10), M4(0, 0.12, 0, 0, 0, 0, 1, 0.82, 1), paintB[0]], [new THREE.CylinderGeometry(0.425, 0.425, 0.16, 14), M4(0, 0.13, 0), paintB[1]], [new THREE.CylinderGeometry(0.10, 0.16, 0.42, 8), M4(0, 0.58, 0), paintB[1]], [new THREE.SphereGeometry(0.11, 8, 6), M4(0, 0.82, 0), 0xffc93c]]);
export const buoyMat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.38 });
buoyMat.onBeforeCompile = sh => { sh.uniforms.uT = timeU; sh.vertexShader = 'uniform float uT;\n' + sh.vertexShader.replace('#include <begin_vertex>', `vec3 transformed=position; { float f=instanceMatrix[3].x*.7+instanceMatrix[3].z*.9, a=.14*sin(uT*1.5+f), b=.12*sin(uT*1.15+f*1.7); transformed.x+=transformed.y*a; transformed.z+=transformed.y*b; transformed.y+=.09*sin(uT*1.8+f)-.02; }`); };
