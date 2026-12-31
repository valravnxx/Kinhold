// Kinhold 2 — que nada pare el juego para preparar la gráfica. Cada material nuevo necesita su programa, y en Windows el navegador lo traduce a
// Direct3D: entre un cuarto de segundo y casi un segundo cada uno, y si se dibuja antes de que acabe, el juego se queda clavado (31 dic 2026: hasta
// cinco segundos al andar por Puerto Aldaba, en cualquier calidad). Aquí se encargan antes, se hacen aparte y cada cosa se dibuja cuando el suyo está.
import * as THREE from 'three';
const LIMITE = 15000;   // si algo tarda más que esto, se dibuja igual
export function crearCaldeo(r, escena, cam) {
  const hay = !!r.getContext().getExtension('KHR_parallel_shader_compile'), visto = new WeakMap(), tapados = new Map(), fuera = new WeakSet(), fondo = new Map(), guardado = new WeakSet(); let luces = null;
  // la escena de verdad, pero con sus luces a mano: recorrerla entera por cada pieza saldría caro
  const E = Object.create(escena, { traverseVisible: { value: f => { for (const l of luces) if (l.visible) f(l); } } }), una = { o: null, traverse(f) { f(this.o); }, traverseVisible() {} };
  // el programa se queda aunque se vaya el último que lo usaba (usedTimes): si no, al volver habría que hacerlo otra vez
  const programas = (o, m, L) => { const antes = o.material; o.material = m; una.o = o; r.compile(una, cam, E); o.material = antes; for (const q of [].concat(m)) for (const p of r.properties.get(q).programs?.values() || []) { if (!guardado.has(p)) { guardado.add(p); p.usedTimes++; } if (!p.isReady()) L.push(p); } };
  // la sombra lleva otro programa: el mismo que se hará three al dibujarla
  const deSombra = m => { const lado = m.shadowSide ?? { [THREE.FrontSide]: THREE.BackSide, [THREE.BackSide]: THREE.FrontSide, [THREE.DoubleSide]: THREE.DoubleSide }[m.side], cala = m.alphaTest > 0 && m.map, k = lado + (cala ? 'c' : ''); let d = fondo.get(k); if (!d) { d = new THREE.MeshDepthMaterial({ side: lado }); if (cala) { d.map = m.map; d.alphaTest = m.alphaTest; } fondo.set(k, d); } return d; };
  const firma = m => Array.isArray(m) ? m.map(q => q.id + '.' + q.version).join() : m.id + '.' + m.version;
  // ¿se puede dibujar ya? La primera vez, encarga lo que le falte
  function listo(o) {
    const m = o.material; let v = visto.get(o); const f = firma(m); if (!v || v.f !== f) { const L = []; try { programas(o, m, L); if (o.castShadow && r.shadowMap.enabled && !o.customDepthMaterial && !Array.isArray(m)) programas(o, deSombra(m), L); } catch (e) { console.warn('caldeo', e); } visto.set(o, v = { f, L: L.length ? L : null, t: performance.now() }); }
    if (v.L) { while (v.L.length && v.L.at(-1).isReady()) v.L.pop(); if (!v.L.length || performance.now() - v.t > LIMITE) v.L = null; } return !v.L; }
  const pieza = o => (o.isMesh || o.isPoints || o.isLine || o.isSprite) && o.material;
  const tapa = (o, si) => { if (si) { if (!tapados.has(o)) { tapados.set(o, o.layers.mask); o.layers.mask = 0; } } else if (tapados.has(o)) { o.layers.mask = tapados.get(o); tapados.delete(o); } };
  // una persona o un barco salen de una vez, no a trozos: grupo.userData.entero
  function mira(o, dentro) {
    if (!o.visible) return true; const junto = o.userData.entero && !fuera.has(o); let bien = true;
    if (pieza(o)) { bien = listo(o); if (!dentro) tapa(o, !bien); } for (const h of o.children) if (!mira(h, dentro || junto)) bien = false;
    if (junto) { o.traverseVisible(q => { if (pieza(q)) tapa(q, !bien); }); if (bien) fuera.add(o); } return bien || !dentro; }
  const prepara = () => { if (!luces) { luces = []; escena.traverse(o => { if (o.isLight) luces.push(o); }); } };
  return { hay, get pendientes() { return tapados.size; },
    // antes de cada dibujo, con el lienzo de destino ya puesto (el programa depende de él)
    mira() { if (!hay) return; prepara(); mira(escena, false); },
    // encarga todo lo de un modelo, se vea o no, y avisa cuando está
    async espera(raiz, destino) { if (!hay) return; prepara(); const L = [], rt = r.getRenderTarget(); r.setRenderTarget(destino); raiz.traverse(o => { if (pieza(o)) L.push(o); }); let u = performance.now(); for (const o of L) { listo(o); if (performance.now() - u > 6) { r.setRenderTarget(rt); await new Promise(q => setTimeout(q, 0)); r.setRenderTarget(destino); u = performance.now(); } } r.setRenderTarget(rt); for (const t = performance.now(); performance.now() - t < LIMITE && !L.every(listo);) await new Promise(q => setTimeout(q, 40)); } };
}
