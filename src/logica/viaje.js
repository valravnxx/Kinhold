// Kinhold 2 — la travesía (lógica pura): el rumbo marcado, el aparejo del cúter y lo que se desvía solo.
import { MAX_NUDO, GIRO_MAX } from './barco.js';
export const girar = a => { a %= 2 * Math.PI; return a > Math.PI ? a - 2 * Math.PI : a < -Math.PI ? a + 2 * Math.PI : a; };
export const grados = r => ((180 - r * 180 / Math.PI) % 360 + 360) % 360;       // rumbo de la aguja: 0 norte, 90 este
export const VIENTOS = ['norte', 'nordeste', 'este', 'sudeste', 'sur', 'sudoeste', 'oeste', 'noroeste']; export const cuarta = r => VIENTOS[Math.round(grados(r) / 45) % 8];
// lo que el viento deja correr según de dónde venga (1: por la popa; -1: por la proa)
export const rinde = popa => popa < -.72 ? .22 : .22 + .78 * Math.min(1, (popa + .72) / .75) * (1 - .14 * Math.max(0, popa - .6) / .4);
export const escotaBuena = popa => Math.min(1, Math.max(0, (popa + .7) / 1.6));   // 0: cazada del todo; 1: largada del todo
export const nuevoAparejo = () => ({ mayor: 0, foques: 0, escota: .5, firme: 0, vueltas: 0, tom: 63 });
export const CARGADA = .10;   // la mayor arriada pero sin aferrar sigue cogiendo algo de viento
export function trimado(a, popa) { const d = a.escota - escotaBuena(popa), flamea = Math.min(1, Math.max(0, (d - .16) / .22)), dura = Math.min(1, Math.max(0, (-d - .20) / .35)); return { d, flamea, dura, rend: 1 - .55 * flamea - .38 * dura }; }
const ESTADO = [.5, 1, 3.2];
// se desvía solo: las olas lo empujan y, si la vela va muy cazada, el barco quiere subir hacia el viento
export function deriva(t, pesos, b, viento, a) { const m = pesos.reduce((s, p, i) => s + p * ESTADO[i], 0), popa = Math.cos(b.rumbo - viento.dir), lado = Math.sign(Math.sin(viento.dir - b.rumbo)) || 1; return .0072 * m * (.62 * Math.sin(t * .071) + .5 * Math.sin(t * .029 + 2.1) + .35 * Math.sin(t * .19 + .7)) - lado * .009 * trimado(a, popa).dura * a.mayor * Math.min(1, b.v / 3); }
export function navega(b, m, a, viento, dt, dv = 0) {
  const popa = Math.cos(b.rumbo - viento.dir), T = trimado(a, popa), vela = Math.min(1, Math.max(a.mayor, a.tom === undefined || a.tom === 63 ? 0 : CARGADA) * .72 + a.foques * .28), obj = MAX_NUDO * Math.min(1, .38 + viento.v / 13) * rinde(popa) * vela * T.rend * (1 - (m.agua || 0) * .45);
  b.v += (obj - b.v) * Math.min(1, dt / (obj > b.v ? 8 : 12)); const ag = Math.min(1, .16 + b.v / 5); b.w += (m.cana * GIRO_MAX * ag + dv * Math.min(1, b.v / 2.5) - b.w) * Math.min(1, dt / 1.5);
  b.rumbo += b.w * dt; b.x += Math.sin(b.rumbo) * b.v * dt; b.z += Math.cos(b.rumbo) * b.v * dt; return T;
}
// la driza mal amarrada se corre: con pocas vueltas y viento, la vela va bajando
export function correDriza(a, viento, dt) { const aguanta = [0, .35, .72, 1.4][a.vueltas] || 0, tira = viento.v / 13; if (a.mayor > .45 && tira > aguanta && a.vueltas < 3) { a.mayor = Math.max(.45, a.mayor - dt * .012 * (1 + tira - aguanta)); return true; } return false; }
// ---- la ruta: puntos en el mundo, en orden
export class Ruta {
  constructor() { this.p = []; this.i = 0; }
  get hay() { return this.p.length > 0; } get fin() { return this.i >= this.p.length; }
  pon(l) { this.p = l.map(q => ({ ...q })); this.i = 0; }
  avanza(b) { if (this.fin) return false; const q = this.p[this.i], ult = this.i === this.p.length - 1, d = Math.hypot(q.x - b.x, q.z - b.z); let ya = d < 110; if (!ya && !ult && d < 420) { const r = this.p[this.i + 1]; ya = Math.hypot(r.x - b.x, r.z - b.z) < Math.hypot(r.x - q.x, r.z - q.z); } if (ya && !ult) { this.i++; return true; } return false; }
  rumbo(b) { if (this.fin) return null; const q = this.p[this.i]; return Math.atan2(q.x - b.x, q.z - b.z); }
  falta(b) { if (this.fin) return 0; let s = Math.hypot(this.p[this.i].x - b.x, this.p[this.i].z - b.z); for (let k = this.i + 1; k < this.p.length; k++) s += Math.hypot(this.p[k].x - this.p[k - 1].x, this.p[k].z - this.p[k - 1].z); return s; }
}
// un tramo de la carta: largo, tiempo con el viento de ahora y si pasa por fondo malo
export function tramo(a, b, viento, costaEn, margen = 70, libre = () => false) { const L = Math.hypot(b.x - a.x, b.z - a.z), r = Math.atan2(b.x - a.x, b.z - a.z), popa = Math.cos(r - viento.dir), v = MAX_NUDO * Math.min(1, .38 + viento.v / 13) * rinde(popa); let malo = false; for (let s = 0; s <= L; s += 40) { const x = a.x + (b.x - a.x) * s / L, z = a.z + (b.z - a.z) * s / L; if (costaEn(x, z) < margen && !libre(x, z)) { malo = true; break; } } return { L, t: L / v, malo, proa: popa < -.45, rumbo: r }; }
// lleva el barco a la ruta como lo haría una persona: corrige poco a poco
export const timonel = (b, r) => r === null ? 0 : Math.max(-.8, Math.min(.8, girar(r - b.rumbo) * 1.7 - b.w * 6));
