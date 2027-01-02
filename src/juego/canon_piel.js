// Kinhold 2 — los cañones de un barco particular: la misma pieza de rec/canones.glb, con su calibre, su metal y el color de su cureña. q: { t, m, c } (logica/aparejos.js)
import * as THREE from 'three'; import { CANONES } from '../logica/aparejos.js'; import { colorDe } from '../logica/pintado.js'; import { MUNON } from '../logica/canon_sitios.js';
const BRONCE = [.50, .245, .070], ROBLE = [.46, .28, .145], EJE_Y = MUNON.y + .02, hechas = new Map();
// saca: la que da cada geometría de canones.glb. Devuelve otra igual, pero con las del cañón cambiadas. Las hechas se guardan: hay pocas distintas
export const pielDe = (saca, q) => n => {
  const g0 = saca(n); if (!q || !n.startsWith('canon_')) return g0; const k = [n, q.t, q.m, q.c].join(), ya = hechas.get(k); if (ya) return ya;
  const g = g0.clone(), P = g.attributes.position, C0 = g0.attributes.color, U0 = g0.attributes.uv1, N = P.count, c = new Float32Array(N * 3), u = new Float32Array(N * 2), f = CANONES[q.t].fino, pig = q.c ? colorDe(q.c + ':pura') : null, tubo = i => n === 'canon_tubo' || n === 'canon_lejos' && Math.floor(U0.getX(i) + .001) === 4;
  for (let i = 0; i < N; i++) { const capa = Math.floor(U0.getX(i) + .001), frac = U0.getX(i) - capa, l = 1 + .16 * (frac - .5); let w = capa, x = [C0.getX(i), C0.getY(i), C0.getZ(i)];
    if (tubo(i)) { const X = P.getX(i), Y = P.getY(i), Z = P.getZ(i); /* los muñones no adelgazan, que encajan en la cureña */ if (f !== 1 && !(Math.abs(X) > .125 && Math.abs(Z - MUNON.a) < .05)) P.setXYZ(i, X * f, EJE_Y + (Y - EJE_Y) * f, Z); if (q.m === 'bronce' && capa === 4) { w = 5; x = BRONCE.map(v => v * l); } }
    else if (capa === 2) { if (pig) x = pig.map(v => v * l); else { w = 0; x = ROBLE.map(v => v * l); } }
    c.set(x, i * 3); u[i * 2] = w + Math.min(.98, Math.max(0, frac)); u[i * 2 + 1] = U0.getY(i); }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setAttribute('uv1', new THREE.BufferAttribute(u, 2)); P.needsUpdate = true; g.computeBoundingSphere(); hechas.set(k, g); return g; };
export const mismaPiel = (a, b) => (a?.t || '') + (a?.m || '') + (a?.c || '') === (b?.t || '') + (b?.m || '') + (b?.c || '');
