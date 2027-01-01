// La quijada es hueso de la cabeza: gira entera con ella. En los modelos la barbilla seguía a medias al cuello, y al mirar a un lado la cara se retorcía (valravnx, 1 ene 2027, 17:11).
// Aquí se reparte de nuevo, al cargar cada malla, lo que va entre el cuello y la cabeza: por encima del filo de la mandíbula, todo cabeza; por debajo, pasa al cuello poco a poco.
// En centímetros desde el hueso de la cabeza: y arriba, z hacia la cara. Lo que llevan los demás huesos no se toca, ni lo que no sigue a la cabeza (los cuellos de las camisas).
import * as THREE from 'three';
const HECHAS = new WeakSet(), suave = (a, b, x) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export const deCabeza = (y, z) => suave(-8.5, 0, y + .6 + (z > 0 ? .5 + z * .36 : .5 + z * .04));
export function quijada(o) {
  const g = o.geometry, S = g.attributes.skinIndex, W = g.attributes.skinWeight; if (!o.skeleton || !S || !W || HECHAS.has(g)) return; HECHAS.add(g);
  const B = o.skeleton.bones, c = B.findIndex(b => b.name === 'Head'), n = B.findIndex(b => b.name === 'neck'); if (c < 0 || n < 0) return;
  const P = g.attributes.position, M = new THREE.Matrix4().multiplyMatrices(o.skeleton.boneInverses[c], o.bindMatrix), v = new THREE.Vector3(); let w2 = null;
  for (let i = 0; i < P.count; i++) { let wc = 0, wn = 0, kc = -1, kn = -1; for (let k = 0; k < 4; k++) { const w = W.getComponent(i, k), b = S.getComponent(i, k); if (!(w > 0)) continue; if (b === c) { wc += w; kc = k; } else if (b === n) { wn += w; kn = k; } }
    if (wc < .02 || wn <= 0) continue; v.fromBufferAttribute(P, i).applyMatrix4(M); const h = deCabeza(v.y, v.z) * (wc + wn); if (!w2) { w2 = new Float32Array(P.count * 4); for (let j = 0; j < P.count; j++) for (let k = 0; k < 4; k++) w2[j * 4 + k] = W.getComponent(j, k); }
    w2[i * 4 + kc] = h; w2[i * 4 + kn] = wc + wn - h; }
  if (w2) g.setAttribute('skinWeight', new THREE.BufferAttribute(w2, 4)); }
