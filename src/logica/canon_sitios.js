// Kinhold 2 — dónde está cada cosa de los cañones en la cubierta del cúter (lógica pura). Lo usan el servidor, para saber si se llega, y el dibujo.
// Medidas del barco: x a babor, z a proa. El cañón mira hacia fuera; «a», hacia la borda desde el centro del montaje; «b», a lo largo.
import { HERRAMIENTAS, RETIRA } from './canones.js';
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
export const M = { z: -3.7, m: 2.532, ox: 1.812 }, EJE = .50, K = -1, Z = { bala: -4.74, taco: -5.36, armero: -5.32, cubo: -6.36 };
export const mI = z => 2.479 + (z + 4.72) * .1117, X_ = z => mI(z) - .34, XP = z => mI(z) - .64;
export const ARCON = { x: 1.62, z: -1.35 }, CAJA0 = [[1.40, -.72], [1.52, -2.06]], REPOSO = { x: -.9, z: -2.75, nivel: 'cubierta' };
export const SITIOS = [1, -1].map(l => ({ lado: l, x: l * M.ox, z: M.z }));
// el cañón gira sobre la porta y el tubo sube y baja sobre los muñones
export const PIVOTE = .55, MUNON = { y: .48, a: -.02 }, GIRO = .21, BAJA = -.16, SUBE = .17;
// adónde se va para cada cosa. w: { hace, que }; B: la batería con las manos de quien va; i: su cañón; de: dónde está. null si no se puede
export function destino(w, B, i, de) {
  const l = B.c[i ?? 0].lado, m = B.mano, lk = B.c[m?.de ?? i ?? 0].lado, C = (x, z) => ({ x, z, nivel: 'cubierta' }), rack = (z, k = lk) => C(k * XP(z), z), v = CAJA0[B.cajas.indexOf(B.caja)], bajo = { x: v[0] - .52, z: v[1], nivel: 'sollado' };
  const caja = () => { const c = B.caja, a = c.z < -4.5 ? Math.atan2(Math.sign(c.x || 1) * 1.24 - c.x, -4.86 - c.z) : Math.atan2(de.x - c.x, de.z - c.z); return C(c.x + Math.sin(a) * .5, c.z + Math.cos(a) * .5); };
  switch (w.hace) {
    case 'coge': if (w.que === 'saquito') return caja(); if (w.que === 'caja') return B.caja.en === 'mano' ? null : B.caja.en === 'cubierta' ? caja() : B.panol + B.caja.n > 0 ? bajo : null; if (w.que === 'bala') return B.balas[i] ? rack(Z.bala, l) : null; if (w.que === 'taco') return B.tacos[i] ? rack(Z.taco, l) : null; { const j = [i, 1 - i].find(q => B.sitioDe[q]?.[w.que]); return j === undefined ? null : { ...rack(Z.armero, B.c[j].lado), j }; }
    case 'deja': if (HERRAMIENTAS.includes(m.k)) return rack(Z.armero); if (m.k === 'saquito') return B.caja.en === 'cubierta' ? caja() : null; if (m.k === 'bala') return rack(Z.bala); if (m.k === 'taco') return rack(Z.taco); return destino({ hace: B.caja.n ? 'suelta' : 'rellena' }, B, i, de);
    case 'suelta': return C(l * 1.30, -4.94); case 'rellena': return bajo; case 'moja': return rack(Z.cubo, l);
    case 'limpia': case 'saca': case 'ataca': case 'mete': return C(l * 1.72, -4.66); case 'asoma': case 'recoge': return C(l * .17, M.z + .10); case 'ceba': case 'fuego': case 'apunta': return C(l * 1.15, -4.42); } return null; }
export const SUELTA = l => [l * 1.02, -5.36];   // dónde deja la caja el artillero
// quien hace algo tiene que estar donde se hace
export function llega(f, que, B, i, j) { const l = B.c[i].lado, d = (x, z) => Math.hypot(j.x - x, j.z - z), c = j.nivel === 'cubierta'; if (f === 'coge' && que === 'caja' || f === 'deja' && B.mano?.k === 'caja') return j.nivel === 'sollado' ? [...CAJA0, [ARCON.x, ARCON.z]].some(q => d(...q) < 2.1) : c && (f === 'deja' || d(B.caja.x, B.caja.z) < 1.7); if (!c) return false; if (que === 'saquito' && (f === 'coge' || f === 'deja')) return d(B.caja.x, B.caja.z) < 1.7; if (f === 'moja') return [1, -1].some(q => d(q * 2, -5) < 2.6); /* hay un cubo en cada banda */ if (f === 'coge' || f === 'deja') return j.x * l > -.6 && d(l * 2, -5) < 2.6; return d(l * (M.ox - .4), M.z - .3) < 2; }
// del barco al mundo: la punta y la dirección, con lo que se tumba y cabecea (el mismo giro con el que se dibuja)
export function gira(p, [x, y, z]) { const c = Math.cos, s = Math.sin, b = p.bal, a = p.cab, r = p.rumbo; let X = x * c(b) - y * s(b), Y = x * s(b) + y * c(b), Zz = z; const Y2 = Y * c(a) - Zz * s(a), Z2 = Y * s(a) + Zz * c(a); return [X * c(r) + Z2 * s(r), Y2, -X * s(r) + Z2 * c(r)]; }
export function desgira(p, [x, y, z]) { const c = Math.cos, s = Math.sin, b = p.bal, a = p.cab, r = p.rumbo, X = x * c(r) - z * s(r), Z2 = x * s(r) + z * c(r), Y = y * c(a) + Z2 * s(a), Zz = -y * s(a) + Z2 * c(a); return [X * c(b) + Y * s(b), -X * s(b) + Y * c(b), Zz]; }
// az: hacia proa, positivo; el: hacia arriba. En las medidas del barco
export const dirCanon = (l, az, el) => [l * Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az)], angulos = (l, [x, y, z]) => { const q = Math.hypot(x, y, z); return { az: Math.atan2(z, x * l), el: Math.asin(y / q) }; };
// la boca, con el cañón fuera y girado
export const boca = (l, az, el, yC) => { const r = .705 - PIVOTE, u = Math.cos(el) * (.705 - MUNON.a), a = MUNON.a + u, k = a - PIVOTE; void r; return [l * (M.ox + PIVOTE + k * Math.cos(az)), yC + MUNON.y + .02 + Math.sin(el) * (.705 - MUNON.a), M.z + k * Math.sin(az)]; };
export const corrige = (az, el) => ({ az: lim(az, -GIRO, GIRO), el: lim(el, BAJA, SUBE) }); void RETIRA;
