// Kinhold 2 — los bultos del encargo: barriles, cajas, sacos y fardos. Los barriles: duelas de madera, tapas hundidas y cuatro aros de hierro. Pequeños, para que los lleve una persona.
import * as THREE from 'three';
const limpia = (raiz, n, cero = false) => { let o = null; raiz.traverse(q => { if (q.isMesh && (q.name === n || q.parent?.name === n)) o = q; }); o.updateWorldMatrix(true, false); const g = o.geometry.clone(), O = cero ? new THREE.Vector3().setFromMatrixPosition((o.name === n ? o : o.parent).matrixWorld) : new THREE.Vector3(); for (const k of ['position', 'normal']) { const a = g.attributes[k], v = new THREE.Vector3(), f = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { v.fromBufferAttribute(a, i); if (k === 'position') v.applyMatrix4(o.matrixWorld).sub(O); else v.transformDirection(o.matrixWorld); v.toArray(f, i * 3); } g.setAttribute(k, new THREE.BufferAttribute(f, 3)); } return g; };
export function crearBarriles(mat, modelo, carga) {
  // el barril bueno viene con el barco: duelas, tapas, tapón y aros. Lo demás, en carga.glb. El orden es el de CLASES. El cesto y el cajón de pescado vienen con la lonja (pesca()); mientras llegan, una caja
  const G = [limpia(modelo, 'barrilito'), ...['caja', 'saco', 'fardo'].map(n => limpia(carga, n, true))], uno = (k = 0) => { const m = new THREE.Mesh(G[k] || G[1], mat); m.castShadow = m.receiveShadow = true; return m; };
  // un bulto que cambia de clase según lo que toque; clase null, no se ve
  return { uno, pesca(cesto, cajon) { G[4] = cesto; G[5] = cajon; }, bulto() { const m = uno(); m.clase = k => { m.que = k; m.visible = k !== null && k >= 0; if (m.visible) { const q = G[k] || G[1]; if (m.geometry !== q) m.geometry = q; } return m; }; return m; } };
}
