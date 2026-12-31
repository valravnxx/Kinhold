// Kinhold 2 — un barco de varias cubiertas como suelo propio (lógica pura). Lo mismo que suelos.js, para cascos con cuatro pisos: la cubierta (el
// combés, con el alcázar y el castillo encima), la batería a cubierto, el entrepuente y la bodega. Coordenadas del barco: x babor, y arriba, z proa.
// Del combés se pasa a la batería andando, por debajo del alcázar o del castillo: es la misma cubierta y solo cambia el nivel. Al alcázar y al
// castillo se sube por las subidas; de un piso a otro, por las escalas, que nunca coinciden en z: por la z se sabe en cuál estás.
import { RADIO, NIVELES, crearCamino } from './suelos.js';
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), sg = e => Math.sign(e.b - e.a);
function empuja(p, cajas, circ) {
  for (const [x0, z0, x1, z1] of cajas) { const a = x0 - RADIO, b = z0 - RADIO, c = x1 + RADIO, d = z1 + RADIO; if (p.x > a && p.x < c && p.z > b && p.z < d) { const e = [p.x - a, c - p.x, p.z - b, d - p.z], m = Math.min(...e); if (m === e[0]) p.x = a; else if (m === e[1]) p.x = c; else if (m === e[2]) p.z = b; else p.z = d; } }
  for (const [x, z, r] of circ) { const dx = p.x - x, dz = p.z - z, q = Math.hypot(dx, dz), R = r + RADIO; if (q < R) { const k = q > 1e-4 ? R / q : 0; p.x = q > 1e-4 ? x + dx * k : x + R; p.z = z + dz * k; } }
}
export const PLANTA = { cubierta: 0, jarcia: 0, cofa: 0, bateria: 1, entrepuente: 2, sollado: 3 };
export function plantas(NAVE) {
const { za: ZA, zp: ZP, choques: K, escalas: ESC, subidas: SU } = NAVE, LE = Object.values(ESC), YB = { entrepuente: NAVE.pisoEntre, sollado: NAVE.piso };
const lee = (t, z, q) => { const u = (z - NAVE.z0) / (NAVE.z1 - NAVE.z0) * (NAVE.nz - 1), i = lim(Math.floor(u), 0, NAVE.nz - 2), k = lim(u - i, 0, 1), a = q === undefined ? t[i] : t[i][q], b = q === undefined ? t[i + 1] : t[i + 1][q]; return a + (b - a) * k; };
const llana = (x, z) => lee(NAVE.cubierta, z, 0) + .09 * (1 - (x / 3.4) ** 2);
// la subida en la que estás, si estás en una
const subida = (x, z) => { for (const s of SU) if (Math.abs(Math.abs(x) - s.x) < .41 && (z - s.a) * sg(s) > 0 && (s.b - z) * sg(s) > 0) return s; return null; };
const cubiertaY = (x, z) => { const y = llana(x, z); if (z <= ZA) return y + NAVE.meseta; if (z >= ZP) return y + NAVE.mec; const s = subida(x, z); return s ? y + s.alto * lim((z - s.a) / (s.b - s.a), 0, 1) : y; };
const cubiertaAncho = z => z <= ZA || z >= ZP ? lee(NAVE.alcazar, z) : lee(NAVE.cubierta, z, 1);
const cual = z => { let m = LE[0], d = 1e9; for (const e of LE) { const c = Math.abs(z - (e.a + e.b) / 2) - Math.abs(e.b - e.a) / 2; if (c < d) { d = c; m = e; } } return m; };
const sueloDe = (nivel, x, z) => nivel === 'bateria' ? llana(x, z) : nivel === 'cubierta' ? cubiertaY(x, z) : YB[nivel], arribaDe = e => sueloDe(e.de, 0, e.a);
const enHueco = (x, z, m = 0) => { for (const e of LE) { if (e.de !== 'cubierta') continue; const a = Math.min(e.a, e.b), b = Math.max(e.a, e.b); if (Math.abs(x) < .44 + m && z > a - m && z < b + m) return e; } return null; };
const pel = (z, e, ya, yb) => { const i = Math.floor((z - e.a) / (e.b - e.a) * e.n * .999 + .0001); return ya + (yb - ya) * lim(i + 1, 0, e.n) / e.n; };
const kE = (e, z) => lim((z - e.a) / (e.b - e.a), 0, 1);
function pisada(x, z, nivel) { if (nivel === 'cubierta') { const s = subida(x, z); if (s) { const k = (z - s.a) / (s.b - s.a); return llana(x, z) + s.alto * lim(Math.ceil(k * (s.n - .45) - .02), 0, s.n) / s.n; } return cubiertaY(x, z); } if (nivel === 'escala') { const e = cual(z), k = (z - e.a) / (e.b - e.a); if (k <= 0) return arribaDe(e); if (k >= 1) return e.y; return pel(z, e, arribaDe(e), e.y); } return sueloDe(nivel, x, z); }
// en qué piso estás: 0 al aire, 1 en la batería, 2 en el entrepuente, 3 en la bodega. En una escala, el de arriba hasta que ya se te ha metido medio cuerpo
const planta = p => { if (p.nivel !== 'escala') return PLANTA[p.nivel] ?? 0; const e = cual(p.z); return PLANTA[kE(e, p.z) > .42 ? e.al : e.de]; };
const bajado = p => p.nivel === 'escala' ? kE(cual(p.z), p.z) : planta(p) ? 1 : 0, pendiente = z => sg(cual(z)), enPeldanos = p => p.nivel === 'escala' || (p.nivel === 'cubierta' && !!subida(p.x, p.z));
const sueloDebajo = p => { if (p.nivel === 'escala') { const e = cual(p.z); return kE(e, p.z) > .42 ? e.y : arribaDe(e); } return sueloDe(p.nivel in PLANTA ? p.nivel : 'cubierta', 0, p.z); };
const sueloY = p => { if (p.nivel === 'escala') { const e = cual(p.z), k = kE(e, p.z); return arribaDe(e) * (1 - k) + e.y * k; } return sueloDe(p.nivel, p.x, p.z); };
// los huecos son cajas cerradas menos por donde se entra: por ahí se puede uno arrimar hasta el borde
const boca = (e, arriba) => { const s = sg(e), a = arriba ? e.a + s * RADIO : e.b - s * RADIO, b = arriba ? e.b : e.a; return [-.58, Math.min(a, b), .58, Math.max(a, b)]; };
const HU = {}; for (const n of ['cubierta', 'bateria', 'entrepuente', 'sollado']) HU[n] = [...LE.filter(e => e.de === n).map(e => boca(e, 1)), ...LE.filter(e => e.al === n).map(e => boca(e, 0))];
for (const s of SU) { const z = [s.a + sg(s) * RADIO, s.b].sort((a, b) => a - b); for (const l of [1, -1]) HU.cubierta.push([l * s.x - .46, z[0], l * s.x + .46, z[1]]); }
function anda(p, dx, dz) { const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)); let q = { x: p.x, z: p.z, nivel: p.nivel }; for (let k = 0; k < n; k++) q = paso(q, dx / n, dz / n); q.y = sueloY(q); return q; }
// basta con ir hacia el hueco: si vas un poco de lado, entras centrándote
const entra = (p, q, dx, dz, x, desde, s) => (p.z - desde) * s <= .02 && (q.z - desde) * s > -.05 && (q.z - desde) * s < .3 && dz * s > 0 && Math.abs(q.x - x) < .74 && dz * s > Math.abs(dx) * .35, tras = (z, a, s) => s > 0 ? Math.max(z, a + .001) : Math.min(z, a - .001);
// a la escala, desde arriba o desde abajo
function aEscala(p, q, dx, dz) { for (const e of LE) { const s = sg(e); if (e.de === p.nivel && entra(p, q, dx, dz, 0, e.a, s) && Math.abs(q.x) < .55) { q.nivel = 'escala'; q.x = lim(q.x, -e.hx, e.hx); q.z = tras(q.z, e.a, s); return true; } if (e.al === p.nivel && entra(p, q, dx, dz, 0, e.b, -s) && Math.abs(q.x) < .55) { q.nivel = 'escala'; q.x = lim(q.x, -e.hx, e.hx); q.z = tras(q.z, e.b, -s); return true; } } return false; }
function paso(p, dx, dz) {
  const q = { x: p.x + dx, z: p.z + dz, nivel: p.nivel }, ancho = w => { w = Math.max(.2, w); q.x = lim(q.x, -w, w); return q; };
  if (p.nivel === 'escala') { const e = cual(p.z), s = sg(e); q.x = lim(q.x, -e.hx, e.hx); if ((q.z - e.a) * s <= 0) q.nivel = e.de; else if ((q.z - e.b) * s >= 0) q.nivel = e.al; return q; }
  if (p.nivel === 'cubierta') {
    const l = Math.sign(p.x) || 1, en = subida(p.x, p.z); if (en) { q.x = l * lim(l * q.x, en.x - en.hx, en.x + en.hx); return q; }
    for (const s of SU) { const d = sg(s), alta = d < 0 ? p.z <= s.b : p.z >= s.b;
      if (alta && entra(p, q, dx, dz, l * s.x, s.b + d * .06, -d)) { q.x = l * lim(l * q.x, s.x - s.hx, s.x + s.hx); q.z = tras(q.z, s.b, -d); return q; }
      if (!alta && entra(p, q, dx, dz, l * s.x, s.a, d) && p.z > ZA && p.z < ZP) { q.x = l * lim(l * q.x, s.x - s.hx, s.x + s.hx); q.z = tras(q.z, s.a, d); return q; } }
    if (p.z <= ZA) { empuja(q, K.alc, K.alcc); q.z = lim(q.z, NAVE.finPopa, Math.abs(Math.abs(q.x) - SU[0].x) < .30 ? ZA - .05 : ZA - .34); return ancho(cubiertaAncho(q.z) - .20); }
    if (p.z >= ZP) { empuja(q, K.cas, K.casc); q.z = lim(q.z, Math.abs(Math.abs(q.x) - SU[1].x) < .30 ? ZP + .05 : ZP + .34, NAVE.finProa); return ancho(cubiertaAncho(q.z) - .20); }
    if (aEscala(p, q, dx, dz)) return q; empuja(q, HU.cubierta, []); empuja(q, K.cub, K.cubc); ancho(lee(NAVE.cubierta, q.z, 1) - .20); if (q.z <= ZA || q.z >= ZP) q.nivel = 'bateria'; return q;
  }
  if (aEscala(p, q, dx, dz)) return q;
  if (p.nivel === 'bateria') { empuja(q, HU.bateria, []); empuja(q, K.bat, K.batc); empuja(q, HU.cubierta, K.cubc); q.z = lim(q.z, NAVE.finCamara, NAVE.finBateria); ancho(lee(NAVE.cubierta, q.z, 1) - .20); if (q.z > ZA && q.z < ZP) q.nivel = 'cubierta'; return q; }
  const e = p.nivel === 'entrepuente', [a, b] = e ? NAVE.finEntre : NAVE.finBajo; empuja(q, HU[p.nivel], []); empuja(q, e ? K.ent : K.baj, e ? K.entc : K.bajc); q.z = lim(q.z, a, b); return ancho(lee(e ? NAVE.entre : NAVE.bajo, q.z) - RADIO);
}
function valido(b) { if (![b.x, b.z].every(Number.isFinite) || !NIVELES.includes(b.nivel) || b.nivel === 'jarcia' || b.nivel === 'cofa') return false; if (b.nivel === 'escala') { const e = cual(b.z), a = Math.min(e.a, e.b), c = Math.max(e.a, e.b); return Math.abs(b.x) < e.hx + .12 && b.z > a - .2 && b.z < c + .2; } if (b.nivel === 'bateria' && b.z > ZA + .1 && b.z < ZP - .1) return false; const q = anda({ x: b.x, z: b.z, nivel: b.nivel }, 0, 0); return Math.hypot(q.x - b.x, q.z - b.z) < .12; }
const camino = crearCamino(anda), C = NAVE.carga, BODEGA = { x: NAVE.puestos.ESTIBADOR.x, z: NAVE.puestos.ESTIBADOR.z };
return { NAVE, YP: NAVE.piso, YC: NAVE.pisoEntre, ZA, cubiertaY, cubiertaAncho, enHueco, pisada, bajado, pendiente, enPeldanos, sueloDebajo, bajoY: () => NAVE.piso, sueloY, planta, anda, valido, camino, BODEGA, CARGA: { x: C.x, z: C.z }, ESTIBA: C.estiba, ENTRADA: { ...NAVE.puestos.RESPIRO, nivel: 'cubierta' } };
}
