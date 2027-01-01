// Kinhold 2 — el tablado de esgrima de Puerto Aldaba (lógica pura): quién se bate con quién, y el duelo entero, que lo lleva el servidor.
// Es de entrenamiento: contra el maestro de armas o contra otra persona. La espada se presta allí (valravnx, 31 dic 2026); no se pierde ni dinero ni salud.
// Las reglas del combate, en duelo_reglas.js. Cada navegador manda sus mandos con el número del paso en que los apretó; aquí se aplican en ese paso y se
// manda a todos la foto del combate en cada TIC. Con eso el navegador adelanta su propio muñeco, pero quién toca a quién solo se decide aquí.
import { Pelea, Rival, NIVELES, R, DT, MARCAS, nadie, empaca } from './duelo_reglas.js'; import { YM } from './puertos.js'; import { conCuerpo } from './aspecto.js';
export const TX = 15.6, PASOS = 3, ESPERA = 600, ENTRE = 2.9;
const TIC = .05, num = Number.isFinite, girar = a => Math.atan2(Math.sin(a), Math.cos(a)), eje = v => num(v) ? Math.max(-1, Math.min(1, Math.round(v * 8) / 8)) : 0;
export const ARMERO = { x: TX + 1.18, z: [.31, -.43] }, COGE = 1.5;
export const CASA = { x: TX - 1.45, z: -.35, giro: Math.PI + .35 }, SALIDA = [{ x: TX + .55, z: -.6 }, { x: TX - .35, z: -.9 }];
export const cercaTablado = (x, z) => Math.abs(x - TX) < 3.4 && z > -4.2 && z < R.z1 + .5, enLiza = (x, z) => Math.abs(x - TX) < 2.6 && z > R.z0 - .45;
export const MAESTRO = { id: 'es0', nombre: 'Baltasar, maestro de armas', as: conCuerpo([0, 0, 0, 2, 1, 3, 1, 0, 0, 0, 0], 0, 0, 5, 4, [1, 0, 0, 0, 0, 0, 4, 0]) };
export class Tablado {
  constructor(m, azar = Math.random) { this.m = m; this.azar = azar; this.vacia(); this.ma = { ...MAESTRO, envia: () => {}, marco: 'p0', nivel: 'cubierta', anim: 'quieto', gorro: 0, carga: null, pz: null, alto: null, toca: true, ...CASA }; this.vuelve = false; this.avisado = -999; }
  vacia() { this.est = 'libre'; this.as = [null, null]; this.nivel = null; this.P = null; this.rival = null; this.otra = [0, 0]; this.t = this.m?.hora ?? 0; this.t0 = 0; this.n = 0; this.co = [[], []]; this.ma_ = [nadie(), nadie()]; this.mar = [99, 99]; this.tarda = [0, 0]; this.como = null; this.armado = [0, 0]; this.paso_ = [0, 0]; }
  get foto() { return { tipo: 'duelo', e: 'sala', est: this.est, as: [...this.as], nivel: this.nivel, t0: this.t0, otra: [...this.otra], arm: [0, 1].map(i => this.npc(i) || this.armado[i] ? 1 : 0), g: this.P ? [...this.P.gana] : [0, 0], como: this.como, ...(this.P ? { n: this.n, q: empaca(this.P) } : {}) }; }
  cuenta() { this.m.todos(this.foto); }
  cerca(m) { for (const j of this.m.gente.values()) if (j.envia && j.marco === 'p0') j.envia(m); }
  sitio(j) { return this.as.indexOf(j.id); } quien(i) { return this.as[i] === 'es0' ? this.ma : this.m.gente.get(this.as[i]) || null; } npc(i) { return this.as[i] === 'es0'; }
  // mientras dos se baten, la liza es suya
  veda(x, z) { return this.est !== 'libre' && this.est !== 'espera' && enLiza(x, z); }
  puede(j) { return j.marco === 'p0' && j.nivel === 'cubierta' && j.carga === null && !j.fa && !j.ap && j.tiro == null && cercaTablado(j.x, j.z) && !(this.m.dados?.sitio(j) >= 0); }
  pide(j, m) {
    const k = this.sitio(j), v = m.v, no = t => this.m.aviso(j, t);
    if (v === 'm') { if (k < 0 || this.est !== 'juego' || !num(m.n)) return; const n = Math.floor(m.n), c = this.co[k]; if (num(m.d)) this.tarda[k] = Math.max(0, Math.min(.4, m.d)); if (n > this.n + 90 || c.length > 40) return; this.mar[k] = Math.min(this.mar[k], n - this.n); const b = m.b | 0; c.push({ n, m: { lado: eje(m.l), frente: eje(m.f), a: !!(b & 1), g: !!(b & 2), e: !!(b & 4) } }); return; }
    if (k < 0) {
      if (!['maestro', 'espera', 'une'].includes(v)) return; if (!this.puede(j)) return no(j.carga !== null ? 'Deja antes lo que llevas.' : 'Acércate al tablado.');
      if (v === 'une') { if (this.est !== 'espera') return no('Ahora mismo no hay nadie esperando rival.'); if (num(m.d)) this.tarda[1] = Math.max(0, Math.min(.4, m.d)); this.as[this.as[0] ? 1 : 0] = j.id; return this.junta(); }
      if (this.est !== 'libre') return no('El tablado está ocupado.');
      if (v === 'maestro') { if (!Object.hasOwn(NIVELES, m.nivel)) return; if (this.vuelve) return no('El maestro está volviendo a su sitio.'); this.vacia(); this.as = [j.id, 'es0']; this.nivel = m.nivel; if (num(m.d)) this.tarda[0] = Math.max(0, Math.min(.4, m.d)); return this.junta(); }
      this.vacia(); this.as[0] = j.id; if (num(m.d)) this.tarda[0] = Math.max(0, Math.min(.4, m.d)); this.est = 'espera'; if (this.m.hora - this.avisado > 90) { this.avisado = this.m.hora; for (const o of this.m.gente.values()) if (o !== j && o.marco === 'p0') this.m.aviso(o, `${j.nombre} espera rival en el tablado de esgrima.`); } return this.cuenta(); }
    if (v === 'deja') return this.deja(k);
    if (v === 'maestro' && this.est === 'espera' && Object.hasOwn(NIVELES, m.nivel) && !this.vuelve) { this.as = [j.id, 'es0']; this.nivel = m.nivel; return this.junta(); }
    if (v === 'otra' && this.est === 'fin' && this.as[1 - k]) { this.otra[k] = 1; if (this.npc(1 - k)) this.otra[1 - k] = 1; if (this.otra[0] && this.otra[1]) return this.junta(); return this.cuenta(); }
  }
  // cada uno va por su pie a su marca, y los que estorban se apartan
  junta() { { const [a, b] = [0, 1].map(i => this.quien(i)); if (a && b && b.z > a.z + .05) { this.as.reverse(); this.tarda.reverse(); this.otra.reverse(); this.co.reverse(); this.armado.reverse(); } }   // la marca de la punta, para quien ya está más adentro: así no se cruzan
    this.paso_ = [0, 1].map(i => this.armado[i] || this.npc(i) ? 2 : 0); this.est = 'va'; this.otra = [0, 0]; this.como = null; this.P = null; this.t = this.m.hora; for (const j of this.m.gente.values()) if (this.sitio(j) < 0 && j.marco === 'p0' && enLiza(j.x, j.z)) { Object.assign(j, { x: TX + (j.x > TX ? 1.1 : -.6), z: -1.0, alto: null, toca: true }); this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel, y: undefined }); } this.cuenta(); }
  anda(q, x, z, giro, v = 1.7) { const dx = x - q.x, dz = z - q.z, d = Math.hypot(dx, dz); q.toca = true; q.alto = null; if (d < .04) { const g = girar(giro - q.giro); q.giro += Math.abs(g) < .04 ? g : g * .3; q.anim = 'quieto'; return Math.abs(g) < .05; } const s = Math.min(d, v * TIC); q.x += dx / d * s; q.z += dz / d * s; q.giro += girar(Math.atan2(dx, dz) - q.giro) * .4; q.anim = 'andar'; return false; }
  // con retraso, el tajo rápido avisa un poco más. Se mira al empezar cada asalto
  margen() { const t = Math.max(...this.tarda); return t < .03 ? 0 : Math.min(.21, t); }
  // primero, al armero a por el sable; luego, a la marca
  llega(i) { const q = this.quien(i), h = this.m.hora; if (this.paso_[i] === 0) { if (this.anda(q, ARMERO.x, ARMERO.z[i], Math.PI / 2)) { this.paso_[i] = 1; q.tCoge = h; this.todosDuelo({ e: 'coge', i }); } return false; } if (this.paso_[i] === 1) { if (h - q.tCoge > COGE) { this.paso_[i] = 2; this.armado[i] = 1; } return false; } return this.anda(q, TX, MARCAS[i], i ? 0 : Math.PI); }
  todosDuelo(m) { this.cerca({ tipo: 'duelo', ...m }); }
  empieza() { const t = this.tarda; this.P = new Pelea(this.margen()); this.tarda = t; this.nuevoRival(); this.est = 'juego'; this.t0 = this.m.hora; this.n = 0; this.limpia(); this.cuenta(); }
  limpia() { this.co = [[], []]; this.ma_ = [nadie(), nadie()]; }
  nuevoRival() { const i = this.as.indexOf('es0'); if (i < 0) { this.rival = null; return; } const mem = this.rival?.mem || []; this.rival = new Rival(this.nivel, this.azar); this.rival.mem = mem; }
  // los mandos de quien juega, en el paso en que los apretó. Un toque corto que llega entero de golpe se reparte en dos pasos, para que cuente
  mandos(i) { const c = this.co[i]; let u = this.ma_[i]; while (c.length && c[0].n <= this.n) { const q = c.shift().m, pulsa = (q.a && !u.a) || (q.g && !u.g) || (q.e && !u.e); u = q; if (pulsa) break; } return this.ma_[i] = u; }
  tic() {
    const h = this.m.hora; if (this.vuelve && this.anda(this.ma, CASA.x, CASA.z, CASA.giro)) this.vuelve = false; if (this.est === 'libre') return;
    for (const i of [0, 1]) { const id = this.as[i]; if (!id || id === 'es0') continue; const j = this.m.gente.get(id); if (!j) return this.deja(i); if (j.envia) j.sinred = h; else if (h - (j.sinred ?? h) > 5) return this.deja(i); }
    if (this.est === 'espera') { const j = this.quien(0) || this.quien(1); if (!j || h - this.t > ESPERA || !this.puede(j)) { this.vacia(); this.cuenta(); } return; }
    if (this.est === 'va') { const a = [0, 1].map(i => this.llega(i)); if ((a[0] && a[1]) || h - this.t > 18) { this.armado = [1, 1]; this.empieza(); } return; }
    if (this.est === 'fin') { if (h - this.t > 45) this.recoge(); return; }
    const P = this.P, k = Math.floor((h - this.t0) / DT + 1e-6), ev = []; if (k - this.n > 30) { this.t0 = h - this.n * DT; return; }   // si el mundo se ha parado, no se recupera de golpe
    while (this.n < k) { this.n++; const m = [0, 1].map(i => this.npc(i) ? nadie() : this.mandos(i)); if (this.rival) { const i = this.as.indexOf('es0'); m[i] = P.hielo > 0 ? { ...P.p[i].antes } : this.rival.piensa(P, i); } for (const e of P.paso(m)) ev.push([this.n, ...e]); }
    let acaba = false; if (P.fase === 'fin' && P.tf > ENTRE) { if (P.final) acaba = true; else { P.margen = this.margen(); P.asalto(); this.nuevoRival(); this.limpia(); ev.push([this.n, 'asalto', P.gana[0] + P.gana[1] + 1]); } }
    for (const i of [0, 1]) { const q = this.quien(i), p = P.p[i]; q.x = TX + Math.max(-R.x, Math.min(R.x, p.x)); q.z = Math.max(R.z0, Math.min(R.z1, p.z)); q.giro = p.giro; q.anim = 'quieto'; q.alto = null; q.toca = true; }
    this.cerca({ tipo: 'duelo', e: 's', t: Math.round(h * 1e4) / 1e4, n: this.n, q: empaca(P), v: ev, k: this.mar }); this.mar = [99, 99];
    if (acaba) { this.est = 'fin'; this.t = h; this.como = 'gana'; this.cuenta(); } }
  // alguien se va: si era a mitad, el otro se queda con la victoria
  deja(k) { const o = this.as[1 - k], era = this.est; this.sale(k); if (era === 'juego' && o && o !== 'es0') { this.est = 'fin'; this.como = 'deja'; this.t = this.m.hora; this.as[k] = null; return this.cuenta(); } this.recoge(); }
  sale(k) { const j = this.quien(k); if (!j) return; if (j === this.ma) { this.vuelve = true; return; } if (this.est === 'espera') return; Object.assign(j, { ...SALIDA[k], giro: Math.PI, alto: null, anim: 'quieto', toca: true, credito: 1, visto: this.m.hora }); this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel }); }
  recoge() { for (const i of [0, 1]) this.sale(i); this.vacia(); this.cuenta(); }
  seVa(j) { const k = this.sitio(j); if (k >= 0) this.deja(k); }
}
void YM; void PASOS;
