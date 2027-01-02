// Kinhold 2 — el barco como suelo propio (lógica pura). Todo va en coordenadas del barco: x babor, y arriba, z proa.
// Se anda como si el barco estuviera quieto; el balanceo y el avance se ponen al dibujar. El servidor usa lo mismo para
// comprobar por dónde va cada uno.
import CUTER from './cuter.json' with { type: 'json' }; import { enBarco } from './pulso_sitios.js';
export { CUTER };
export const YP = CUTER.piso, ALTO = 1.8, RADIO = .24;
export const ESCALA = { x: .30, z0: -2.15, z1: -.22 };    // de la cubierta (popa) al sollado (proa)
const HUECO = { x: .62, z0: -2.2, z1: -.05 };
const tabla = (t, z) => { const u = (z - CUTER.z0) / (CUTER.z1 - CUTER.z0) * (CUTER.nz - 1), i = Math.max(0, Math.min(CUTER.nz - 2, Math.floor(u))), a = Math.max(0, Math.min(1, u - i)); return [t[i], t[i + 1], a]; };
const lee = (t, z) => { const [a, b, k] = tabla(t, z); return a + (b - a) * k; };
export const cubiertaY = (x, z) => { const [a, b, k] = tabla(CUTER.cubierta, z); return a[0] + (b[0] - a[0]) * k + .07 * (1 - (x / 2.7) ** 2); };
export const cubiertaAncho = z => { const [a, b, k] = tabla(CUTER.cubierta, z); return a[1] + (b[1] - a[1]) * k; };
// obstáculos de cubierta: cajas [x0, z0, x1, z1] y círculos [x, z, r]
const CAJAS = [[-.54, 3.1, .54, 4.6], [-.55, -5.2, .55, -4.45], [-.62, 1.35, .62, 2.0], [-.78, 4.98, .78, 6.2], [-.28, 6.2, .28, 9], [-.36, -5.80, .42, -5.44]], CIRC = [[0, 1.9, .3], [-1.55, 2.45, .3], [1.4, 2.45, .3]];
CIRC.push(enBarco('cuter'));   // el tonel de los pulsos
for (const z of [-3.7]) for (const s of [1, -1]) { const w = cubiertaAncho(z); CAJAS.push(s > 0 ? [w - .82, z - .42, 9, z + .42] : [-9, z - .42, -w + .82, z + .42]); }
// bajo cubierta
export const BODEGA = { x: .74, z: .46 }, ESTIBA = [[1.26, .22], [1.26, .70], [1.72, .24], [1.72, .72], [1.30, .47], [1.70, .47]];   // los dos últimos, encima
const BAJO = [[1.04, .0, 9, .94], [.4, -3.38, .5, -3.12], [1.32, -3.38, 9, -3.12], [-9, -3.38, .5, -3.12], [-.55, -5.28, .55, -4.42], [-9, -5.75, -1.05, -3.75], [1.12, -5.05, 9, -4.1], [-9, -6.9, 9, -6.2], [-9, .0, -.95, 1.35], [.9, 2.4, 9, 3.15], [-9, 2.75, -.82, 4.3], [.25, 4.4, 9, 9], [.62 - .17, 1.95 - .17, .62 + .17, 1.95 + .17], [-9, 4.9, -.1, 9], [-9, 5.6, 9, 9], [-.23, -4.27, .13, -3.83], [1.24, 1.30, 9, 4.28], [-9, -2.95, -2.12, -.4], [1.48, -3.3, 9, -2.6], [-9, 4.62, -1.1, 9]], BCIRC = [[0, 1.9, .24]];
// el cúter que compra un jugador, sin nada dentro: quedan las escotillas, el palo, el molinete, la bomba, los mamparos, la mesa del rumbo y el sitio de la carga
const LISO = { CAJAS: CAJAS.slice(0, 4), CIRC: [CIRC[0], enBarco('cuter')], BAJO: [BAJO[0], BAJO[1], BAJO[2], BAJO[3], BAJO[4], [-9, -9, 9, -6.88], [.62 - .17, 1.95 - .17, .62 + .17, 1.95 + .17], [-9, 5.75, 9, 9]], BCIRC, popa: -6.62, ancho: z => lee(CUTER.estrecho, z) - .08 }, LLENO = { CAJAS, CIRC, BAJO, BCIRC, popa: -6.2, ancho: z => lee(CUTER.sollado, z) };
// las zancas de la escala, vistas desde el sollado: se pasa por los lados, no por en medio
const ESC_BAJO = [-.55, -2.2, .55, -.55];
function empuja(p, cajas, circ) {
  for (const [x0, z0, x1, z1] of cajas) { const a = x0 - RADIO, b = z0 - RADIO, c = x1 + RADIO, d = z1 + RADIO; if (p.x > a && p.x < c && p.z > b && p.z < d) { const e = [p.x - a, c - p.x, p.z - b, d - p.z], m = Math.min(...e); if (m === e[0]) p.x = a; else if (m === e[1]) p.x = c; else if (m === e[2]) p.z = b; else p.z = d; } }
  for (const [x, z, r] of circ) { const dx = p.x - x, dz = p.z - z, q = Math.hypot(dx, dz), R = r + RADIO; if (q < R) { const k = q > 1e-4 ? R / q : 0; p.x = q > 1e-4 ? x + dx * k : x + R; p.z = z + dz * k; } }
}
// los peldaños de la escala: dónde pisa cada pie
export function peldano(z) { const ya = cubiertaY(0, ESCALA.z0), i = Math.floor((z + 2.03) / .2325) + 1; return i <= 0 ? ya : i >= 9 ? YP : ya - (ya - YP) * i / 9; }
const enEscala = (x, z) => Math.abs(x) < ESCALA.x + .12 && z > ESCALA.z0 && z < ESCALA.z1;
export const sueloY = p => p.nivel === 'cubierta' ? cubiertaY(p.x, p.z) : p.nivel === 'sollado' ? YP : (() => { const k = Math.min(1, Math.max(0, (p.z - ESCALA.z0) / (ESCALA.z1 - ESCALA.z0))); return cubiertaY(0, ESCALA.z0) * (1 - k) + YP * k; })();
// Da un paso (dx, dz) desde p = { x, z, nivel } y devuelve dónde se queda. nivel: 'cubierta' | 'escala' | 'sollado'
export const anda = (p, dx, dz) => andaCon(p, dx, dz, LLENO), andaLiso = (p, dx, dz) => andaCon(p, dx, dz, LISO);
// el mismo, con cañones: a babor (1), a estribor (2) o a las dos bandas (3), y el arcón en la bodega
export const suelosConCanon = k => { const S = { ...LISO, CAJAS: [...LISO.CAJAS, ...(k & 1 ? [CAJAS[6]] : []), ...(k & 2 ? [CAJAS[7]] : [])], BAJO: [...LISO.BAJO, [1.42, -1.74, 9, -.96]] }, anda = (p, dx, dz) => andaCon(p, dx, dz, S); return { anda, valido: b => validoCon(b, anda) }; };
function andaCon(p, dx, dz, L) {
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)); let q = { x: p.x, z: p.z, nivel: p.nivel };
  for (let k = 0; k < n; k++) q = paso(q, dx / n, dz / n, L);
  q.y = sueloY(q); return q;
}
function paso(p, dx, dz, L) {
  const q = { x: p.x + dx, z: p.z + dz, nivel: p.nivel };
  if (p.nivel === 'escala') { q.x = Math.max(-ESCALA.x, Math.min(ESCALA.x, q.x)); if (q.z <= ESCALA.z0) q.nivel = 'cubierta'; else if (q.z >= ESCALA.z1) q.nivel = 'sollado'; return q; }
  if (p.nivel === 'cubierta') {
    // basta con ir hacia el hueco: si vas un poco de lado, entras centrándote
    if (p.z <= ESCALA.z0 + .02 && q.z > ESCALA.z0 - .05 && dz > 0 && Math.abs(q.x) < .86 && dz > Math.abs(dx) * .35 && q.z < ESCALA.z0 + .3) { q.nivel = 'escala'; q.x = Math.max(-ESCALA.x, Math.min(ESCALA.x, q.x)); return q; }
    empuja(q, [[-HUECO.x, HUECO.z0 + RADIO, HUECO.x, HUECO.z1]], []); empuja(q, L.CAJAS, L.CIRC);
    q.z = Math.max(-7.35, Math.min(7.5, q.z)); const w = Math.max(0, cubiertaAncho(q.z) - .22); q.x = Math.max(-w, Math.min(w, q.x)); return q;
  }
  if (p.z >= ESCALA.z1 - .02 && q.z < ESCALA.z1 + .05 && dz < 0 && Math.abs(q.x) < .72 && -dz > Math.abs(dx) * .35) { q.nivel = 'escala'; q.x = Math.max(-ESCALA.x, Math.min(ESCALA.x, q.x)); return q; }
  empuja(q, [ESC_BAJO, ...L.BAJO], L.BCIRC); q.z = Math.max(L.popa, Math.min(5.8, q.z)); const w = Math.max(.2, L.ancho(q.z)); q.x = Math.max(-w, Math.min(w, q.x)); return q;
}
export { NIVELES } from './suelos.js'; const MIOS = ['cubierta', 'escala', 'sollado', 'jarcia', 'cofa'];
export const ENTRADA = { x: .9, z: -5.9, nivel: 'cubierta' };
export const TIMON = { x: .52, z: -6.35, giro: 0 }, ALCANCE = 1.7;     // dónde se pone quien lleva la caña
export const CABILLERO = { x: 0, z: 1.1 };                              // desde donde se largan y se cargan las velas
// ¿Puede haber llegado de a a b en dt segundos? (el servidor no se fía de lo que manda cada navegador)
export const VEL_MAX = 6.8;
export const valido = b => validoCon(b, anda), validoLiso = b => validoCon(b, andaLiso);
function validoCon(b, anda) { if (![b.x, b.z].every(Number.isFinite) || !MIOS.includes(b.nivel)) return false; const q = anda({ x: b.x, z: b.z, nivel: b.nivel }, 0, 0); return b.nivel === 'escala' ? enEscala(b.x, b.z) || Math.abs(b.z - ESCALA.z0) < .2 || Math.abs(b.z - ESCALA.z1) < .2 : Math.hypot(q.x - b.x, q.z - b.z) < .12; }

// ---- cómo navega el casco (lo lleva el servidor; el navegador lo adelanta entre dato y dato)
export const VELAS = { cargadas: 0, media: .55, todas: 1 };
export const MAX_NUDO = 8.6, GIRO_MAX = .125;
// b: { x, z, rumbo, v, w }; mando: { cana: -1..1, velas: 0..1 }; viento: { v, dir }
export function navega(b, mando, viento, dt) {
  const rel = Math.cos(b.rumbo - viento.dir), popa = rel;                // 1: viento de popa; -1: de proa
  // rinde poco contra el viento, más de través y a un largo; nunca se queda clavado del todo
  const rinde = popa < -.72 ? .22 : .22 + .78 * Math.min(1, (popa + .72) / .75) * (1 - .14 * Math.max(0, popa - .6) / .4);
  const obj = MAX_NUDO * Math.min(1, .38 + viento.v / 13) * rinde * mando.velas;
  b.v += (obj - b.v) * Math.min(1, dt / (obj > b.v ? 9 : 14));
  const agarre = Math.min(1, .16 + b.v / 5); b.w += (mando.cana * GIRO_MAX * agarre - b.w) * Math.min(1, dt / 1.8);
  b.rumbo += b.w * dt; b.x += Math.sin(b.rumbo) * b.v * dt; b.z += Math.cos(b.rumbo) * b.v * dt; return b;
}
export const aMundo = (b, x, z) => ({ x: b.x + Math.cos(b.rumbo) * x + Math.sin(b.rumbo) * z, z: b.z - Math.sin(b.rumbo) * x + Math.cos(b.rumbo) * z });
