// Kinhold 2 — echar un pulso: las reglas (lógica pura, sin red). Cada uno tiene su rueda, con una aguja que gira cada vez más deprisa, y hay que darle
// cuando pasa por una casilla. La clara empuja; el filo oscuro del final empuja el doble, pero si te pasas, fallas. Clavar varias seguidas empuja más, y un
// fallo corta la racha y le da aire al otro. Cuando te clavan una oscura sale en tu rueda una casilla roja: si la clavas, aguantas el golpe y lo devuelves.
// El sistema de la rueda es el que pidió valravnx (1 ene 2027). Todo sale de la semilla y de la hora: el servidor y el navegador ven la misma rueda.
export const P = { meta: 12, lenta: 1.75, rapida: .92, acelera: 30, claro: 1, oscuro: 2, roja: 2, fallo: .75, racha: [[3, .5], [6, 1]], ancho: .15, filo: .058, anchoRoja: .085, sale: .34, espera: .30, apura: 45 };
// las vueltas que ha dado la aguja a los t segundos (con decimales): de una vuelta cada `lenta` segundos a una cada `rapida`
const F0 = 1 / P.lenta, F1 = 1 / P.rapida;
export const vueltas = t => { if (t <= 0) return 0; const a = Math.min(t, P.acelera); return F0 * a + (F1 - F0) * a * a / (2 * P.acelera) + F1 * Math.max(0, t - P.acelera); };
export const ritmo = t => F0 + (F1 - F0) * Math.min(1, Math.max(0, t) / P.acelera);
const azar = (s, n) => { let t = (s ^ Math.imul(n + 1, 0x9E3779B1)) + 0x6D2B79F5 | 0; t = Math.imul(t ^ t >>> 15, 1 | t); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
// las casillas de la vuelta n: dónde empieza cada una y cuánto ocupa (en vueltas). Son las mismas para los dos
export function casillas(sem, n) { const r = k => azar(sem, n * 7 + k), w = P.ancho; if (n < 1) return [{ a: .58, w: w + .03 }]; if (n > 4 && r(0) < .4) return [{ a: .13 + r(1) * .17, w }, { a: .58 + r(2) * .22, w }]; return [{ a: .24 + r(1) * .54, w }]; }
export const gana = (racha, q) => q + P.racha.reduce((s, [n, v]) => racha >= n ? v : s, 0);
// un pulso en marcha. b: dónde están las manos, de -meta (gana el 0) a +meta (gana el 1)
export class Pulso {
  constructor(sem) { this.sem = sem; this.b = 0; this.racha = [0, 0]; this.roja = [null, null]; this.hechas = [new Set(), new Set()]; this.libre = [0, 0]; this.fin = false; this.gana = null; this.golpes = [0, 0]; this.fallos = [0, 0]; }
  // en qué cae la aguja en la posición v de la rueda de i: null si en nada
  mira(i, v) { const R = this.roja[i]; if (R && v >= R.a && v <= R.a + P.anchoRoja) return { q: 'roja', id: 'r' + R.a }; const n = Math.floor(v), u = v - n, l = casillas(this.sem, n); for (let k = 0; k < l.length; k++) if (u >= l[k].a && u <= l[k].a + l[k].w) { const id = n + '.' + k; if (this.hechas[i].has(id)) return null; return { q: u > l[k].a + l[k].w - P.filo ? 'oscuro' : 'claro', id }; } return null; }
  // alguien le da, a los t segundos de empezar. Devuelve lo que ha pasado, o null si aún no puede
  da(i, t, ahora = 0) { if (this.fin || t < this.libre[i]) return null; const v = vueltas(t), h = this.mira(i, v), j = 1 - i, s = i ? 1 : -1; if (!h) { this.racha[i] = 0; this.fallos[i]++; this.libre[i] = t + P.espera; this.mueve(-s * P.fallo); return { i, q: 'fallo', v }; }
    this.libre[i] = t + .1; this.golpes[i]++; this.racha[i]++; let f = P[h.q]; if (h.q === 'roja') this.roja[i] = null; else this.hechas[i].add(h.id); f = gana(this.racha[i], f) * (t > P.apura ? 1.5 : 1); this.mueve(s * f); let roja = null;
    if (h.q === 'oscuro' && !this.fin) { roja = this.ponRoja(j, Math.max(v, ahora)); } return { i, q: h.q, v, f, r: this.racha[i], roja }; }
  // la casilla roja, un poco por delante de la aguja y sin pisar otra casilla
  ponRoja(j, v) { let a = v + P.sale; for (let k = 0; k < 24; k++, a += .03) { const n = Math.floor(a), u = a - n, pisa = [[n, 0], [n + 1, 1]].some(([m, d]) => casillas(this.sem, m).some(c => u < c.a + d + c.w + .05 && u + P.anchoRoja + .05 > c.a + d)); if (!pisa) { const R = { a: Math.round(a * 1e4) / 1e4 }; if (!this.roja[j] || this.roja[j].a + P.anchoRoja < v) { this.roja[j] = R; return R; } return null; } } return null; }
  mueve(d) { this.b = Math.round((this.b + d) * 100) / 100; if (Math.abs(this.b) >= P.meta) { this.b = Math.sign(this.b) * P.meta; this.fin = true; this.gana = this.b > 0 ? 1 : 0; } }
}
// quien juega sin ser nadie: apunta al filo unas veces y otras no, y le tiembla la mano (tiembla: segundos de error; ve: cuántas casillas intenta)
export const NIVELES = { flojo: { tiembla: .070, ve: .74, filo: .15, roja: .3 }, medio: { tiembla: .058, ve: .82, filo: .3, roja: .4 }, recio: { tiembla: .048, ve: .86, filo: .45, roja: .5 }, duro: { tiembla: .038, ve: .92, filo: .6, roja: .65 }, bruto: { tiembla: .030, ve: .96, filo: .75, roja: .8 } };
const normal = a => Math.sqrt(-2 * Math.log(1 - a())) * Math.cos(2 * Math.PI * a());
export class Forzudo { constructor(nivel, a = Math.random) { this.N = NIVELES[nivel]; this.a = a; this.n = -1; this.plan = []; this.vistas = new Set(); }
  // se llama a menudo: dice a qué segundos le da en lo que viene
  piensa(p, i, t) { const v = vueltas(t), n = Math.floor(v + .12), N = this.N, a = this.a, cuando = u => t + (u - v) / ritmo(t); for (let m = Math.max(n, this.n + 1); m <= n; m++) { this.n = m; for (const c of casillas(p.sem, m)) if (m + c.a > v && a() < N.ve) this.plan.push(cuando(m + c.a + (a() < N.filo ? c.w - P.filo * .5 : (c.w - P.filo) * .5)) + normal(a) * N.tiembla); } const R = p.roja[i]; if (R && !this.vistas.has(R.a)) { this.vistas.add(R.a); if (a() < N.roja) this.plan.push(cuando(R.a + P.anchoRoja / 2) + normal(a) * N.tiembla); } this.plan.sort((x, y) => x - y); const o = []; while (this.plan.length && this.plan[0] <= t) o.push(this.plan.shift()); return o; } }
