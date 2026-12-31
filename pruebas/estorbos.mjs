// Inspección de estorbos: en cada sitio al que se llega andando (cubiertas, escalas, subidas, cámaras y bodegas) se mira si alguna pieza del modelo de verdad
// atraviesa el cuerpo. Lee el .glb publicado, no el generador. node pruebas/estorbos.mjs [barco…]   Falla si hay una zona de 12 sitios o más por encima de la rodilla. CABEZA=1 ALTO=1.86: solo la cabeza, para gente alta
import { readFileSync } from 'fs'; import * as THREE from 'three'; import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'; import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js'; import { BARCOS } from '../src/logica/barcos.js';
globalThis.self = globalThis; const L = new GLTFLoader(); L.setMeshoptDecoder(MeshoptDecoder); await MeshoptDecoder.ready;
const PASO = .1, R = +(process.env.R || .07), BAJO = .32, ALTO = +(process.env.ALTO || 1.74), CEL = .4; let malos = 0;
// lo que se mueve o se aparta solo, o no es del barco
const NO = /^(palanca|molinete|rueda|timon|cabrestante|eslinga|barrilito|moton|garrucho|agua|lumbre|v_|botavara|pico|entena|mayor$|foque|farolpopa|barras$|ancla$)/;
for (const t of process.argv.length > 2 ? process.argv.slice(2) : Object.keys(BARCOS)) {
  const F = BARCOS[t], b = readFileSync(`rec/${t}.glb`), g = await L.parseAsync(b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength), ''), C = new Map(), T = []; g.scene.updateMatrixWorld(true);
  g.scene.traverse(o => { if (!o.isMesh) return; const n = o.name || o.parent.name; if (NO.test(n) || NO.test(o.parent.name)) return; const p = o.geometry.attributes.position, I = o.geometry.index, P = [], v = new THREE.Vector3(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(o.matrixWorld); P.push(v.x, v.y, v.z); }
    for (let i = 0; i < I.count; i += 3) { const q = [0, 1, 2].map(k => { const j = I.getX(i + k) * 3; return [P[j], P[j + 1], P[j + 2]]; }), x = q.map(a => a[0]), z = q.map(a => a[2]), id = T.push({ n, q }) - 1; for (let a = Math.floor((Math.min(...x) - R) / CEL); a <= Math.floor((Math.max(...x) + R) / CEL); a++) for (let c = Math.floor((Math.min(...z) - R) / CEL); c <= Math.floor((Math.max(...z) + R) / CEL); c++) { const k = a + ',' + c; (C.get(k) || C.set(k, []).get(k)).push(id); } } });
  // todo lo que se pisa, andando desde el portalón en las ocho direcciones
  const S = new Map(), O = { ...F.DENTRO, nivel: 'cubierta' }, cl = p => p.nivel + Math.round(p.x / PASO) + ',' + Math.round(p.z / PASO), cola = [O]; S.set(cl(O), O); while (cola.length) { const p = cola.pop(); for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, q = F.anda(p, Math.sin(a) * PASO * 1.05, Math.cos(a) * PASO * 1.05), k = cl(q); if (!S.has(k)) { S.set(k, q); cola.push(q); } } }
  const tri = new THREE.Triangle(), pt = new THREE.Vector3(), out = new THREE.Vector3(), M = [];
  for (const p of S.values()) { const y = F.pisada ? F.pisada(p.x, p.z, p.nivel) : F.sueloY(p), bajo = F.enPeldanos?.(p) ? .55 : BAJO; let peor = null; const ids = C.get(Math.floor(p.x / CEL) + ',' + Math.floor(p.z / CEL)) || [];
    for (const id of ids) { const { n, q } = T[id], a = Math.min(q[0][1], q[1][1], q[2][1]), c = Math.max(q[0][1], q[1][1], q[2][1]); if (c < y + bajo - R || a > y + ALTO + R) continue; tri.a.set(...q[0]); tri.b.set(...q[1]); tri.c.set(...q[2]); for (let h = process.env.CABEZA ? 1.5 : bajo; h <= ALTO + .001; h += .09) { pt.set(p.x, y + h, p.z); if (pt.y < a - R || pt.y > c + R) continue; tri.closestPointToPoint(pt, out); const d = out.distanceTo(pt); if (d < R && (!peor || d < peor.d)) peor = { d, n, h: out.y - y, p, y: out.y, o: [out.x, out.y, out.z] }; } }
    if (peor) M.push(peor); }
  // en grupos: sitios seguidos del mismo piso
  const G = []; for (const m of M) { const v = G.filter(q => q.some(w => w.p.nivel === m.p.nivel && Math.hypot(w.p.x - m.p.x, w.p.z - m.p.z) < .25)); const u = [m]; for (const q of v) { u.push(...q); G.splice(G.indexOf(q), 1); } G.push(u); }
  malos += G.filter(q => q.length >= 12 && q.some(m => m.h > .55)).length; console.log(`${t}: ${S.size} sitios pisados, ${M.length} con algo dentro del cuerpo, en ${G.length} zonas`);
  for (const q of G.sort((a, b) => b.length - a.length)) { const r = f => { const v = q.map(f); return Math.min(...v).toFixed(2) + '…' + Math.max(...v).toFixed(2); }, w = q.reduce((a, b) => a.d < b.d ? a : b); console.log(`  ${q[0].p.nivel}  x ${r(m => m.p.x)}  z ${r(m => m.p.z)}  a ${r(m => m.h)} m del suelo  (${q.length})  ${[...new Set(q.map(m => m.n))].slice(0, 4)}  peor ${w.d.toFixed(2)} en [${w.o.map(v => v.toFixed(2))}]`); }
}
process.exit(malos ? 1 : 0);
