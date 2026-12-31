// Kinhold 2 — subir a la verga mayor y aferrar la vela (lógica pura): se trepa por los obenques, se sale por el marchapié y se
// pasan seis tomadores. Uno solo puede con todos; entre dos, cada uno por su banda. No hay caídas.
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
export const TOMADORES = [-4.1, -2.6, -1.1, 1.1, 2.6, 4.1], TODOS = 63, ALTO_ = 10, SALE = 1.02, VUELTAS = 4;   // ALTO_: pasos de la subida; SALE: por dónde se pasa del obenque a la verga
export const VERGA_ANCHO = .7;   // por dónde se apoya la mano en la verga, en radios
export const RITMO_SUBE = 2.3, PASO_SUBE = .85, V_VERGA = 1.15, V_BAJA = 1.9;
// las vueltas del tomador: por encima de la vela, por debajo de la verga y otra vez. (u, v): metros desde el punto que se ata, visto desde atrás
const AROS = [[-.13, .50], [-.05, -.16], [.05, .50], [.13, -.16]];
export class Tomador {
  constructor() { this.n = 0; this.punta = [.10, .05]; }
  get siguiente() { return AROS[this.n] || null; }
  lleva(u, v) { this.punta = [lim(u, -.5, .5), lim(v, -.6, .62)]; const s = this.siguiente; if (!s || Math.hypot(this.punta[0] - s[0], this.punta[1] - s[1]) > .125) return false; this.n++; return true; }
}
export const nueva = c => ({ paso: 'sube', h: 0, x: (c === 'b' ? 1 : -1) * SALE, en: -1, meta: -1, fuera: false });
// a qué tomador va cada uno: primero los de su banda, de dentro afuera, y luego los de la otra. ocupado: el que lleva el compañero
export function siguiente(tom, lado, ocupado = -1) { const o = lado < 0 ? [2, 1, 0, 3, 4, 5] : [3, 4, 5, 2, 1, 0]; for (const i of o) if (!(tom >> i & 1) && i !== ocupado) return i; return -1; }
// un paso de tiempo de quien está arriba. n: la nave (n.tom: tomadores pasados). Devuelve 'hecho' al acabar un tomador y 'abajo' al pisar cubierta
export function sigue(q, tom, ocupado, dt) {
  const a = q.a, lado = q.c === 'b' ? 1 : -1;
  if (a.paso === 'sube') { if (a.fuera) { a.paso = 'baja'; return null; } const s = Math.min(q.tiro, dt * RITMO_SUBE); q.tiro -= s; a.h = Math.min(ALTO_, a.h + s * PASO_SUBE); if (a.h >= ALTO_) { a.paso = 'verga'; q.tiro = 0; } }
  else if (a.paso === 'verga') { q.tiro = 0; const i = a.fuera ? -1 : siguiente(tom, lado, ocupado); if (i !== a.meta) { a.meta = i; a.en = -1; q.n = 0; } const x = i < 0 ? lado * SALE : TOMADORES[i], d = x - a.x, p = Math.min(Math.abs(d), dt * V_VERGA); a.x += Math.sign(d) * p; if (Math.abs(x - a.x) < .02) { if (i < 0) { a.x = x; a.paso = 'baja'; } else { a.en = i; if (q.n >= VUELTAS) { q.n = 0; a.en = a.meta = -1; return ['hecho', i]; } } } }
  else { a.h = Math.max(0, a.h - dt * V_BAJA); if (a.h <= 0) return ['abajo']; }
  return null;
}
// lo que viaja por la red en un solo número: 0..10 subiendo, 100 + x en la verga, 200 + altura bajando
export const codigo = a => a.paso === 'sube' ? a.h : a.paso === 'verga' ? 100 + a.x : 200 + a.h;
// ---- dónde está el cuerpo, en coordenadas del barco. Se trepa por el mismo camino que lleva a la cofa (jarcia.js) y a la altura del marchapié se pasa
// a la verga. h: 0 en cubierta, 10 en el marchapié. lado: 1 babor, -1 estribor
export function crearArriba(NAVE, J) {
  const V = NAVE.vergas.v_mayor, FEET = V.y - V.ho - .03; let S = 0; while (S < J.BORDE && J.sitio(S, 1).y < FEET) S += .01;
  // a la espalda de la verga, con el pecho encima; al pasar de una banda a otra se rodea el palo por detrás. En las medidas del grupo de la verga
  const enVerga = x => { const c = Math.exp(-((x / .50) ** 4)); return { x, y: FEET, z: V.dz - .34 - .78 * c, inc: .20 * (1 - c) }; };
  return Object.freeze({ VERGA: V, FEET, S, enObenque: h => lim(h / ALTO_, 0, 1) * S, enVerga }); }
