// Kinhold 2 — los barriles del encargo: duelas de madera, tapas hundidas y cuatro aros de hierro. Pequeños, para que los lleve una persona.
import * as THREE from 'three';
const lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
export function crearBarriles(mat) {
  const R = .185, H = .46, n = 22, P = [], N = [], U = [], M = [], C = [], I = [], madera = lin('#9a673b'), hierro = lin('#4c515c'), oscura = lin('#684428');
  // un perfil que gira: cada tramo con su color, su material y su sombra de rincón
  const gira = (pf, col, tex, ao, sem) => { const b = P.length / 3; let L = 0; pf.forEach(([r, y], i) => { const a = pf[Math.max(0, i - 1)], c = pf[Math.min(pf.length - 1, i + 1)], dx = c[0] - a[0], dy = c[1] - a[1], l = Math.hypot(dx, dy) || 1; if (i) L += Math.hypot(r - pf[i - 1][0], y - pf[i - 1][1]); for (let k = 0; k <= n; k++) { const w = k / n * 6.28319, co = Math.cos(w), s = Math.sin(w), d = tex === 0 ? (k % 2 ? .996 : 1) : 1; P.push(co * r * d, y, s * r * d); N.push(co * dy / l, -dx / l, s * dy / l); U.push(L, w * R); M.push(tex + sem, ao); C.push(...col); } }); const w = n + 1; for (let i = 0; i < pf.length - 1; i++) for (let k = 0; k < n; k++) { const a = b + i * w + k; I.push(a, a + w, a + 1, a + 1, a + w, a + w + 1); } };
  const panza = k => R * (.82 + .18 * Math.sin(Math.PI * k)); gira(Array.from({ length: 11 }, (_, i) => [panza(i / 10), H * i / 10]), madera, 0, .95, .31);
  for (const [y, s] of [[H - .018, 1], [.018, -1]]) { const q = [[panza(1), s > 0 ? H : 0], [panza(1) - .016, s > 0 ? H : 0], [panza(1) - .018, y], [0, y]]; gira(s > 0 ? q : q.reverse(), oscura, 0, .72, .6); }
  for (const k of [.08, .27, .73, .92]) { const a = k - .028, b = k + .028; gira([[panza(a) - .004, H * a], [panza(a) + .006, H * a], [panza(b) + .006, H * b], [panza(b) - .004, H * b]], hierro, 2, .9, .2); }
  const g = new THREE.BufferGeometry(); for (const [k, v, t] of [['position', P, 3], ['normal', N, 3], ['uv', U, 2], ['uv1', M, 2], ['color', C, 3]]) g.setAttribute(k, new THREE.BufferAttribute(new Float32Array(v), t)); g.setIndex(I);
  return { geometria: g, uno() { const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; } };
}
