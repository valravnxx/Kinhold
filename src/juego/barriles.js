// Kinhold 2 — los barriles del encargo: duelas de madera, tapas hundidas y cuatro aros de hierro. Pequeños, para que los lleve una persona.
import * as THREE from 'three';
export function crearBarriles(mat, modelo) {
  // el barril bueno viene con el barco: duelas, tapas, tapón y aros
  let o = null; modelo.traverse(q => { if (q.isMesh && (q.name === 'barrilito' || q.parent?.name === 'barrilito')) o = q; }); o.updateWorldMatrix(true, false); const g = o.geometry.clone(); for (const k of ['position', 'normal']) { const a = g.attributes[k], v = new THREE.Vector3(), f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { v.fromBufferAttribute(a, i); if (k === 'position') v.applyMatrix4(o.matrixWorld); else v.transformDirection(o.matrixWorld); v.toArray(f, i * 3); } g.setAttribute(k, new THREE.BufferAttribute(f, 3)); }
  return { geometria: g, uno() { const m = new THREE.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; } };
}
