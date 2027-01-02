// Kinhold 2 — las reglas de las cartas (lógica pura): la baraja, qué jugada es mejor, una mano de póker de principio a fin y una ronda de blackjack.
// Aquí no hay mundo, ni red, ni relojes: eso va en cartas.js. Una carta es un número de 0 a 51: el valor, c % 13 (0 es el dos y 12 el as); el palo, c / 13 (0 picas, 1 corazones, 2 diamantes, 3 tréboles).
export const valor = c => c % 13, palo = c => Math.floor(c / 13), PALOS = ['picas', 'corazones', 'diamantes', 'tréboles'], LETRA = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'];
export function baraja(azar, mazos = 1) { const l = Array.from({ length: 52 * mazos }, (_, i) => i % 52); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(azar() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; }
// ---- la mejor jugada con cinco de las cartas que haya. Un número: a más, mejor; iguales, empate. La clase, en clase(n)
export const JUGADAS = ['carta alta', 'pareja', 'dobles parejas', 'trío', 'escalera', 'color', 'full', 'póker', 'escalera de color'], clase = n => Math.floor(n / 13 ** 5);
const pun = (k, l) => { let n = k; for (let i = 0; i < 5; i++) n = n * 13 + (l[i] ?? 0); return n; };
const recta = m => { for (let a = 12; a >= 4; a--) if ((m >> (a - 4) & 31) === 31) return a; return (m & 4111) === 4111 ? 3 : -1; };   // 4111: el as por debajo del dos
export function jugada(L) {
  const n = new Uint8Array(13), p = [0, 0, 0, 0], q = [0, 0, 0, 0]; let m = 0; for (const c of L) { const v = c % 13, s = (c / 13) | 0; n[v]++; m |= 1 << v; p[s] |= 1 << v; q[s]++; }
  const s = q.findIndex(x => x > 4); if (s >= 0) { const r = recta(p[s]); if (r >= 0) return pun(8, [r]); }
  let c4 = -1; const t = [], d = [], u = []; for (let v = 12; v >= 0; v--) { if (n[v] === 4 && c4 < 0) c4 = v; else if (n[v] === 3) t.push(v); else if (n[v] === 2) d.push(v); else if (n[v]) u.push(v); }
  const sin = (x, k) => { const l = []; for (let v = 12; v >= 0 && l.length < k; v--) if (n[v] && !x.includes(v)) l.push(v); return l; };
  if (c4 >= 0) return pun(7, [c4, ...sin([c4], 1)]); if (t.length && (t.length > 1 || d.length)) return pun(6, [t[0], Math.max(t[1] ?? -1, d[0] ?? -1)]);
  if (s >= 0) { const l = []; for (let v = 12; v >= 0 && l.length < 5; v--) if (p[s] >> v & 1) l.push(v); return pun(5, l); }
  const r = recta(m); if (r >= 0) return pun(4, [r]); if (t.length) return pun(3, [t[0], ...sin([t[0]], 2)]); if (d.length > 1) return pun(2, [d[0], d[1], ...sin([d[0], d[1]], 1)]); if (d.length) return pun(1, [d[0], ...sin([d[0]], 3)]); return pun(0, u.slice(0, 5));
}
// cuáles son las cinco que cuentan, para enseñarlas
export function lasCinco(L) { const n = jugada(L), k = L.length; if (k <= 5) return L.slice(); for (let a = 0; a < k; a++) for (let b = a + (k > 6 ? 1 : 0); b < k; b++) { const l = L.filter((_, i) => i !== a && i !== b).slice(0, 5); if (l.length === 5 && jugada(l) === n) return l; } return L.slice(0, 5); }
// ---- una mano de póker, a dos cartas tapadas y cinco en la mesa (Texas). j: los que juegan, en orden: { n: sitio, st: dinero delante }; d: cuál reparte
export const CHICA = 1, GRANDE = 2, FASES = [0, 3, 4, 5];
export class Poker {
  constructor(j, d, mazo) { this.J = j.map(q => ({ n: q.n, st: q.st, c: [], ap: 0, pone: 0, fuera: false, hablo: false })); this.d = d; this.mazo = mazo; this.mesa = []; this.sube = GRANDE; this.alto = 0; this.fin = false; this.gana = []; this.vistas = false; this.ev = [];
    for (let k = 0; k < 2; k++) for (const q of this.J) q.c.push(mazo.pop()); const N = this.J.length, c = N === 2 ? d : (d + 1) % N, g = (c + 1) % N; this.ciegas = [c, g]; this.echa(this.J[c], CHICA); this.echa(this.J[g], GRANDE); this.alto = GRANDE; this.t = g; this.pasa(); }
  echa(q, n) { n = Math.min(n, q.st); q.st -= n; q.ap += n; q.pone += n; return n; }
  get bote() { return this.J.reduce((s, q) => s + q.pone, 0); } get vivos() { return this.J.filter(q => !q.fuera); } get de() { return this.fin ? null : this.J[this.t]; }
  // lo que puede hacer a quien le toca: lo que le cuesta seguir, y entre cuánto y cuánto puede subir (lo apostado en total en esta vuelta)
  get opciones() { const q = this.de; if (!q) return null; const debe = Math.min(q.st, this.alto - q.ap), max = q.ap + q.st, min = Math.min(max, this.alto + this.sube), otros = this.vivos.some(o => o !== q && o.st > 0); return { debe, sube: max > this.alto && otros && !(q.hablo && this.corta) ? [min, max] : null }; }
  // que: 'deja', 'sigue' (pasar o igualar) o 'sube' (hasta n). Devuelve si valía
  hace(que, n) { const q = this.de, o = this.opciones; if (!q) return false;
    if (que === 'deja') { q.fuera = true; this.ev.push({ t: 'hace', n: q.n, q: 'deja' }); }
    else if (que === 'sigue') { const x = this.echa(q, o.debe); this.ev.push({ t: 'hace', n: q.n, q: x ? (q.st ? 'iguala' : 'resto') : 'pasa', x }); }
    else if (que === 'sube') { if (!o.sube || !Number.isInteger(n) || n > o.sube[1] || n < o.sube[0]) return false; const s = n - this.alto, pri = this.alto === 0; this.echa(q, n - q.ap); /* quien se queda sin dinero sin llegar a la subida mínima no vuelve a abrir la apuesta a quien ya habló */ this.corta = s < this.sube; if (!this.corta) { this.sube = s; } for (const w of this.J) if (w !== q) { if (!this.corta) w.hablo = false; } this.alto = n; this.ev.push({ t: 'hace', n: q.n, q: q.st ? (pri ? 'apuesta' : 'sube') : 'resto', x: n }); }
    else return false; q.hablo = true; this.pasa(); return true; }
  falta(q) { return !q.fuera && q.st > 0 && (!q.hablo || q.ap < this.alto); }
  pasa() { if (this.vivos.length === 1) return this.acaba(); const N = this.J.length; for (let k = 1; k <= N; k++) { const i = (this.t + k) % N, q = this.J[i]; if (!this.falta(q)) continue; /* si los demás ya no tienen dinero y no debe nada, no hay nada que decir */ if (q.ap >= this.alto && !this.vivos.some(o => o !== q && o.st > 0)) continue; this.t = i; return; } this.sigue(); }
  // se cierra la vuelta: el dinero al bote, y más cartas a la mesa
  sigue() { for (const q of this.J) { q.ap = 0; q.hablo = false; } this.alto = 0; this.sube = GRANDE; this.corta = false; const k = FASES.indexOf(this.mesa.length); if (k === 3) return this.acaba(); const c = []; while (this.mesa.length < FASES[k + 1]) { const x = this.mazo.pop(); this.mesa.push(x); c.push(x); } this.ev.push({ t: 'mesa', c }); const con = this.vivos.filter(q => q.st > 0).length; if (con < 2) { this.vistas = true; return this.sigue(); } this.t = this.d; this.pasa(); }
  acaba() { this.fin = true; const V = this.vivos;
    // lo que puso de más quien más ha puesto, y nadie le igualó, vuelve a su sitio: ni se gana ni se pierde
    { const o = [...this.J].sort((a, b) => b.pone - a.pone), d = o[0].pone - o[1].pone; if (d > 0 && !o[0].fuera) { o[0].st += d; o[0].pone -= d; } }
    if (V.length === 1) { const n = this.bote; V[0].st += n; this.gana = [{ n: V[0].n, x: n, j: null }]; this.solo = true; } else { this.vistas = true; for (const q of V) q.j = jugada([...q.c, ...this.mesa]); const G = new Map(), niv = [...new Set(V.map(q => q.pone))].sort((a, b) => a - b); let de = 0, ult = null;
      // un bote por cada cantidad distinta: nadie gana a otro más de lo que él mismo ha puesto
      for (const t of niv) { const b = this.J.reduce((s, q) => s + Math.max(0, Math.min(q.pone, t) - de), 0), c = V.filter(q => q.pone >= t), m = Math.max(...c.map(q => q.j)), w = c.filter(q => q.j === m); const N = this.J.length, ord = w.sort((x, y) => (this.J.indexOf(x) - this.d - 1 + 2 * N) % N - (this.J.indexOf(y) - this.d - 1 + 2 * N) % N); let r = b % w.length; ult = ord[0]; for (const q of ord) G.set(q, (G.get(q) || 0) + Math.floor(b / w.length) + (r-- > 0 ? 1 : 0)); de = t; }
      // lo que puso de más quien se retiró va con el último bote
      const mas = this.J.reduce((s, q) => s + Math.max(0, q.pone - de), 0); if (mas) G.set(ult, G.get(ult) + mas); for (const [q, x] of G) q.st += x; this.gana = [...G].map(([q, x]) => ({ n: q.n, x, j: clase(q.j) })); } for (const q of this.J) q.ap = 0; this.ev.push({ t: 'fin' }); }
}
// ---- cómo juegan los de la taberna. Solo saben lo que sabe cualquiera: sus cartas, la mesa y lo apostado. Calculan lo que valen probando manos al azar
export function fuerza(c, mesa, rivales, azar, n = 140) { const fue = new Set([...c, ...mesa]), R = []; for (let i = 0; i < 52; i++) if (!fue.has(i)) R.push(i); let g = 0; const k = 2 * rivales + 5 - mesa.length; for (let v = 0; v < n; v++) { for (let i = 0; i < k; i++) { const j = i + Math.floor(azar() * (R.length - i)); [R[i], R[j]] = [R[j], R[i]]; } const M = [...mesa, ...R.slice(2 * rivales, k)], yo = jugada([...c, ...M]); let mejor = true, ig = 1; for (let r = 0; r < rivales && mejor; r++) { const o = jugada([R[2 * r], R[2 * r + 1], ...M]); if (o > yo) mejor = false; else if (o === yo) ig++; } if (mejor) g += 1 / ig; } return g / n; }
// carácter: suelto (cuántas manos juega), bravo (cuánto sube) y farol (cada cuánto miente)
export function piensa(P, q, car, azar) { const o = P.opciones, riv = P.vivos.length - 1, e = fuerza(q.c, P.mesa, Math.min(riv, 4), azar), bote = P.bote, pide = o.debe / (bote + o.debe || 1), justo = 1 / (riv + 1), ya = P.alto > GRANDE ? .05 : 0, grande = o.debe > .35 * (q.st + q.ap) ? .07 : 0;
  const r = () => azar() - .5, v = e + r() * .05, sube = f => { if (!o.sube) return null; const n = Math.round(Math.min(o.sube[1], Math.max(o.sube[0], P.alto + Math.max(GRANDE, (bote + o.debe) * f)))); /* si va a poner casi todo, lo pone todo */ return ['sube', n > o.sube[1] * .8 ? o.sube[1] : n]; };
  if (v > justo * (1.75 - car.bravo * .35) + ya + grande || v > .82) { const s = azar() < .45 + car.bravo * .5 && sube(.45 + azar() * .5); if (s) return s; return ['sigue']; }
  if (!o.debe) { if (azar() < car.farol * (riv < 3 ? 1 : .4)) { const s = sube(.4 + azar() * .35); if (s) return s; } return ['sigue']; }
  if (v > pide + .02 + ya + grande - car.suelto * .07) return ['sigue']; if (riv < 3 && azar() < car.farol * .25 && o.debe < q.st * .2) { const s = sube(.7); if (s) return s; } return ['deja']; }
// ---- blackjack: cuánto suman las cartas; blanda, si un as todavía vale once
export const suma = L => { let n = 0, a = 0; for (const c of L) { const v = c % 13; if (v === 12) { a++; n += 1; } else n += Math.min(10, v + 2); } const b = a > 0 && n < 12; return { n: b ? n + 10 : n, blanda: b }; }, negro = L => L.length === 2 && suma(L).n === 21, pesa = c => Math.min(10, c % 13 === 12 ? 11 : c % 13 + 2);
export const MAZOS = 4;
// una ronda. j: [{ n: sitio, ap: apuesta, st: lo que le queda en la bolsa, para doblar o partir }]
export class Veintiuna {
  constructor(j, mazo) { this.J = j.map(q => ({ n: q.n, st: q.st, M: [{ c: [], ap: q.ap, ya: false }] })); this.mazo = mazo; this.B = []; this.fin = false; this.paga = []; this.ev = []; for (let k = 0; k < 2; k++) { for (const q of this.J) q.M[0].c.push(this.da()); this.B.push(this.da()); } this.q = 0; this.m = 0; this.tapada = true; for (const q of this.J) if (negro(q.M[0].c)) q.M[0].ya = true; if (negro(this.B)) return this.banca(); this.busca(); }
  da() { return this.mazo.pop(); } get de() { return this.fin ? null : this.J[this.q]; } get mano() { return this.de?.M[this.m] || null; }
  get opciones() { const q = this.de, m = this.mano; if (!m) return null; return { dobla: m.c.length === 2 && q.st >= m.ap, parte: q.M.length === 1 && m.c.length === 2 && pesa(m.c[0]) === pesa(m.c[1]) && q.st >= m.ap }; }
  hace(que) { const q = this.de, m = this.mano, o = this.opciones; if (!m) return false;
    if (que === 'planta') { m.ya = true; this.ev.push({ t: 'hace', n: q.n, m: this.m, q: 'planta' }); }
    else if (que === 'carta') { m.c.push(this.da()); this.ev.push({ t: 'hace', n: q.n, m: this.m, q: 'carta' }); if (suma(m.c).n >= 21) m.ya = true; }
    else if (que === 'dobla' && o.dobla) { q.st -= m.ap; m.ap *= 2; m.c.push(this.da()); m.ya = true; this.ev.push({ t: 'hace', n: q.n, m: this.m, q: 'dobla' }); }
    else if (que === 'parte' && o.parte) { q.st -= m.ap; const as = m.c[0] % 13 === 12; q.M = m.c.map(c => ({ c: [c, this.da()], ap: m.ap, ya: as, parte: true })); for (const x of q.M) if (suma(x.c).n === 21) x.ya = true; this.ev.push({ t: 'hace', n: q.n, m: 0, q: 'parte' }); }
    else return false; this.busca(); return true; }
  busca() { for (; this.q < this.J.length; this.q++, this.m = 0) for (; this.m < this.J[this.q].M.length; this.m++) if (!this.J[this.q].M[this.m].ya) return; this.banca(); }
  // la banca: pide hasta diecisiete. Si todos se han pasado o tienen blackjack, no le hace falta
  banca() { this.tapada = false; if (!negro(this.B) && this.J.some(q => q.M.some(m => suma(m.c).n <= 21 && !(negro(m.c) && !m.parte)))) while (suma(this.B).n < 17) this.B.push(this.da()); const b = suma(this.B).n, bn = negro(this.B); this.fin = true;
    for (const q of this.J) for (const [i, m] of q.M.entries()) { const s = suma(m.c).n, n = negro(m.c) && !m.parte; /* el blackjack paga tres por dos; los medios reales se los queda la banca */ const r = s > 21 ? 'pasa' : n && !bn ? 'negro' : bn && !n ? 'pierde' : b > 21 || s > b ? 'gana' : s === b ? 'igual' : 'pierde', x = r === 'negro' ? m.ap + Math.floor(m.ap * 1.5) : r === 'gana' ? 2 * m.ap : r === 'igual' ? m.ap : 0; this.paga.push({ n: q.n, m: i, r, x, ap: m.ap }); } this.ev.push({ t: 'fin' }); }
}
