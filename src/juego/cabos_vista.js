// Kinhold 2 — cabos que se mueven: tubos con su textura de cabo, rehechos solo cuando cambian.
import * as THREE from 'three';
export function crearCabo(mat, n = 24, r = .02, m = 7, color = [.60, .46, .24]) {
  const g = new THREE.BufferGeometry(), V = (n + 1) * (m + 1), P = new Float32Array(V * 3), N = new Float32Array(V * 3), U = new Float32Array(V * 2), M = new Float32Array(V * 2), C = new Float32Array(V * 3), I = [];
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const q = i * (m + 1) + j; M[q * 2] = 3.5; M[q * 2 + 1] = .8; C.set(color, q * 3); if (i < n && j < m) { const a = q, b = q + 1, c = q + m + 2, d = q + m + 1; I.push(a, d, b, b, d, c); } }
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setAttribute('uv1', new THREE.BufferAttribute(M, 2)); g.setAttribute('color', new THREE.BufferAttribute(C, 3)); g.setIndex(I);
  const o = new THREE.Mesh(g, mat); o.frustumCulled = false; o.castShadow = o.receiveShadow = true; const cur = new THREE.CatmullRomCurve3([], false, 'centripetal'), p = new THREE.Vector3(), t = new THREE.Vector3(), a = new THREE.Vector3(), b = new THREE.Vector3(), up = new THREE.Vector3(0, 1, 0), q0 = new THREE.Vector3(); let firma = '';
  o.pon = (pts, rr = r) => { const f = pts.map(q => q.map(v => v.toFixed(4)).join()).join(';'); if (f === firma) return; firma = f; cur.points = pts.map(q => new THREE.Vector3(...q)); let L = 0; const muchos = pts.length > 8; if (muchos) cur.arcLengthDivisions = n * 2; cur.needsUpdate = true;
    for (let i = 0; i <= n; i++) { const k = i / n; if (muchos) { cur.getPointAt(k, p); cur.getTangentAt(k, t); } else { cur.getPoint(k, p); cur.getTangent(k, t); } if (i) L += p.distanceTo(q0); q0.copy(p); if (!i) { a.crossVectors(Math.abs(t.y) > .9 ? b.set(1, 0, 0) : up, t).normalize(); } else { a.addScaledVector(t, -a.dot(t)).normalize(); } b.crossVectors(t, a);
      for (let j = 0; j <= m; j++) { const w = j / m * 6.28319, c = Math.cos(w), s = Math.sin(w), x = a.x * c + b.x * s, y = a.y * c + b.y * s, z = a.z * c + b.z * s, v = i * (m + 1) + j; P[v * 3] = p.x + x * rr; P[v * 3 + 1] = p.y + y * rr; P[v * 3 + 2] = p.z + z * rr; N[v * 3] = x; N[v * 3 + 1] = y; N[v * 3 + 2] = z; U[v * 2] = L * .045 / rr * .5; U[v * 2 + 1] = j / m * .1333; } }
    for (const k of ['position', 'normal', 'uv']) g.attributes[k].needsUpdate = true; };
  return o;
}
export const comba = (a, b, c, n = 7) => Array.from({ length: n }, (_, i) => { const k = i / (n - 1); return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k - 4 * c * k * (1 - k), a[2] + (b[2] - a[2]) * k]; });
