// Kinhold 2 — el tablado de esgrima de Puerto Aldaba (lógica pura): quién se bate con quién, y el duelo entero, que lo lleva el servidor.
// Es de entrenamiento: contra el maestro de armas o contra otra persona. La espada se presta allí (valravnx, 31 dic 2026); no se pierde ni dinero ni salud.
// Las reglas del combate, en duelo_reglas.js. Cada navegador manda sus mandos con el número del paso en que los apretó; aquí se aplican en ese paso y se
// manda a todos la foto del combate en cada TIC. Con eso el navegador adelanta su propio muñeco, pero quién toca a quién solo se decide aquí.
import { Pelea, Rival, NIVELES, R, DT, LIZA, nadie, empaca } from './duelo_reglas.js'; import { YM, PUERTOS, sueloTierra } from './puertos.js'; import { conCuerpo, conSable } from './aspecto.js'; import { LECCIONES, EXAMEN, Instructor, Cuenta } from './leccion.js';
export const TX = 15.6, PASOS = 3, ESPERA = 600, ENTRE = 2.9;
const TIC = .05, num = Number.isFinite, girar = a => Math.atan2(Math.sin(a), Math.cos(a)), eje = v => num(v) ? Math.max(-1, Math.min(1, Math.round(v * 8) / 8)) : 0;
export const ARMERO = { x: 1.18, z: [.31, -.43] }, COGE = 1.5, SACA = 1.25;
export const cercaTablado = (x, z) => Math.abs(x - TX) < 3.4 && z > -4.2 && z < R.z1 + .5, enLiza = (x, z) => Math.abs(x - TX) < 2.6 && z > R.z0 - .45;
export const MAESTRO = { id: 'es0', nombre: 'Baltasar, maestro de armas', as: conCuerpo([0, 0, 0, 2, 1, 3, 1, 0, 0, 0, 0], 0, 0, 5, 4, [1, 0, 0, 0, 0, 0, 4, 0]) };
// dónde se puede uno batir. x0, z0 y ry: dónde cae la liza en el puerto; lo demás, en medidas de la liza (z, a lo largo; x, a lo ancho)
export const INSTRUCTOR = { id: 'es1', nombre: 'Cabo Moncada, de la Marina', as: conCuerpo([2, 1, 0, 5, 0, 5, 1, 3, 1, 0, 0], 0, 2, 2, 2, [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 1]) };
export const SITIOS = [
  { id: 'tablado', x0: TX, z0: 0, ry: 0, L: LIZA, ma: MAESTRO, casa: { x: -1.45, z: -.35, giro: Math.PI + .35 }, salida: [{ x: .55, z: -.6 }, { x: -.35, z: -.9 }], armero: { x: 0, z: 0 }, aviso: 'en el tablado de esgrima', cerca: cercaTablado, liza: enLiza, fuera: x => ({ x: x > 0 ? 1.1 : -.6, z: -1.0 }) },
  // la batería de Puerto Aldaba: el patio, entre los cañones y el cuerpo de guardia. Aquí enseña la Marina (leccion.js)
  { id: 'marina', x0: 52, z0: -6.5, ry: Math.PI / 2, L: { x: 1.35, z0: .7, z1: 8.2, postes: [], agua: false, marcas: [6.5, 2.9] }, ma: INSTRUCTOR, casa: { x: 1.35, z: 1.5, giro: -Math.PI / 2 }, salida: [{ x: .7, z: 4.9 }, { x: .7, z: 3.9 }], armero: { x: .42, z: 4.55 }, lecciones: true, aviso: 'en el patio de la Marina', cerca: (x, z) => x > 50.4 && x < 60.6 && z > -10.9 && z < -3, liza: (x, z) => x > 52.4 && x < 60.5 && z > -7.9 && z < -5.0, fuera: () => ({ x: 2.6, z: 7.4 }) }];
export const aPuerto = (S, x, z) => { const c = Math.cos(S.ry), s = Math.sin(S.ry); return { x: S.x0 + x * c + z * s, z: S.z0 - x * s + z * c }; }, deLiza = (S, x, z) => { const c = Math.cos(S.ry), s = Math.sin(S.ry), u = x - S.x0, v = z - S.z0; return { x: u * c - v * s, z: u * s + v * c }; };
export class Tablado {
  constructor(m, azar = Math.random, n = 0, S = SITIOS[n]) { this.m = m; this.azar = azar; this.num = n; this.S = S; this.ap = this.bote = 0; if (!S) { this.ma = null; this.vuelve = false; this.vacia(); return; } { const q = this.S.casa; this.casa = { ...aPuerto(this.S, q.x, q.z), giro: q.giro + this.S.ry }; } this.vacia(); this.ma = { ...this.S.ma, envia: () => {}, marco: this.marco, nivel: 'cubierta', anim: 'quieto', gorro: 0, carga: null, pz: null, alto: null, toca: true, ...this.casa }; this.vuelve = false; this.avisado = -999; }
  // el puerto en que está. Los dos sitios fijos, en Puerto Aldaba; los de la calle, donde toque (reto.js)
  get marco() { return 'p' + (this.S?.p || 0); } get calle() { return this.num >= SITIOS.length; } suyo(id) { return !!this.ma && id === this.ma.id; }
  // ---- la apuesta: los dos ponen lo mismo al aceptar. Se la lleva quien gana, y quien lo deja a mitad la pierde; si no ha empezado, se devuelve
  mueve(j, d) { if (!j || !d) return; j.reales += d; this.m.a(j, { tipo: 'bolsa', reales: j.reales }); this.m.guardaJ(j); }
  puesto(j) { return this.bote && this.sitio(j) >= 0 ? this.ap : 0; }
  cobra() { if (!this.ap || this.bote) return true; if ([0, 1].some(i => (this.quien(i)?.reales ?? -1) < this.ap)) return false; this.bote = 2 * this.ap; for (const i of [0, 1]) this.mueve(this.quien(i), -this.ap); return true; }
  reparte(i) { const b = this.bote; if (!b) return; this.bote = 0; if (i >= 0 && this.quien(i)) { this.mueve(this.quien(i), b); const o = this.quien(1 - i); if (o) this.m.guardaJ(o); return; } for (const k of [0, 1]) this.mueve(this.quien(k), b / 2); }
  // dos que se han retado (reto.js). S: el sitio, si es en la calle
  reta(a, b, ap, tarda, S = null) { this.vacia(); if (S) this.S = S; this.as = [a.id, b.id]; this.tarda = [...tarda]; this.ap = ap; this.retado = 1; for (const j of [a, b]) this.m.deja(j); if (!this.cobra()) { this.vacia(); return this.cuenta(); } this.junta(); }
  vacia() { this.ap = 0; this.bote = 0; this.retado = 0; this.est = 'libre'; this.as = [null, null]; this.nivel = null; this.P = null; this.rival = null; this.otra = [0, 0]; this.t = this.m?.hora ?? 0; this.t0 = 0; this.n = 0; this.co = [[], []]; this.ma_ = [nadie(), nadie()]; this.mar = [99, 99]; this.tarda = [0, 0]; this.como = null; this.armado = [0, 0]; this.paso_ = [0, 0]; this.lec = null; }
  get foto() { return { tipo: 'duelo', s: this.num, e: 'sala', ...(this.calle ? { si: this.est === 'libre' ? null : this.S.q } : {}), ...(this.ap ? { ap: this.ap, ...(this.est === 'fin' && [0, 1].some(i => (this.quien(i)?.reales ?? 1e9) < this.ap) ? { corto: 1 } : {}) } : {}), est: this.est, as: [...this.as], nivel: this.nivel, t0: this.t0, otra: [...this.otra], arm: [0, 1].map(i => this.armado[i] || (this.npc(i) && !this.propio(i)) ? 1 : 0), ...(this.lec ? { lec: { n: this.lec.n, h: [...this.lec.h] } } : {}), pro: [0, 1].map(i => this.propio(i) ? 1 : 0), g: this.P ? [...this.P.gana] : [0, 0], como: this.como, ...(this.P ? { n: this.n, q: empaca(this.P) } : {}) }; }
  cuenta() { this.m.todos(this.foto); }
  cerca(m) { for (const j of this.m.gente.values()) if (j.envia && j.marco === this.marco) j.envia(m); }
  sitio(j) { return this.as.indexOf(j.id); } quien(i) { return this.npc(i) ? this.ma : this.m.gente.get(this.as[i]) || null; } npc(i) { return this.suyo(this.as[i]); }
  // quien lleva sable al cinto se bate con el suyo (valravnx, 1 ene 2027): no pasa por el armero, lo saca en su marca. No da ventaja
  propio(i) { const j = this.quien(i); return !!j && conSable(j.as); }
  // mientras dos se baten, la liza es suya
  veda(x, z) { return this.est !== 'libre' && this.est !== 'espera' && this.S.liza(x, z); }
  // batiéndose o yendo a ello: lo lleva el duelo
  ocupa(j) { return this.sitio(j) >= 0 && this.est !== 'espera'; }
  puede(j) { return j.marco === this.marco && j.nivel === 'cubierta' && j.carga === null && !j.fa && !j.ap && j.tiro == null && this.S.cerca(j.x, j.z) && !(this.m.dados?.sitio(j) >= 0) && !this.m.pulsos?.en(j) && !this.m.cartas?.en(j); }
  pide(j, m) {
    const k = this.sitio(j), v = m.v, no = t => this.m.aviso(j, t);
    if (v === 'm') { if (k < 0 || this.est !== 'juego' || !num(m.n)) return; const n = Math.floor(m.n), c = this.co[k]; if (num(m.d)) this.tarda[k] = Math.max(0, Math.min(.4, m.d)); if (n > this.n + 90 || c.length > 40) return; this.mar[k] = Math.min(this.mar[k], n - this.n); const b = m.b | 0; c.push({ n, m: { lado: eje(m.l), frente: eje(m.f), a: !!(b & 1), g: !!(b & 2), e: !!(b & 4) } }); return; }
    if (k < 0) {
      if (this.calle) return; if (!['maestro', 'espera', 'une', 'leccion'].includes(v) || (v === 'leccion' && !this.S.lecciones)) return; if (!this.puede(j)) return no(j.carga !== null ? 'Deja antes lo que llevas.' : 'Acércate más.');
      if (v === 'une') { if (this.est !== 'espera') return no('Ahora mismo no hay nadie esperando rival.'); if (num(m.d)) this.tarda[1] = Math.max(0, Math.min(.4, m.d)); this.as[this.as[0] ? 1 : 0] = j.id; return this.junta(); }
      if (this.est !== 'libre') return no('Ahora está ocupado.');
      if (v === 'leccion') { const n = m.n | 0; if (n < 0 || n > Math.min(EXAMEN, j.instr || 0)) return; if (this.vuelve) return no('Espera: está volviendo a su sitio.'); this.vacia(); this.as = [j.id, this.ma.id]; this.nivel = 'marinero'; this.lec = new Cuenta(n); if (num(m.d)) this.tarda[0] = Math.max(0, Math.min(.4, m.d)); return this.junta(); }
      if (v === 'maestro') { if (!Object.hasOwn(NIVELES, m.nivel)) return; if (this.vuelve) return no('Espera: está volviendo a su sitio.'); this.vacia(); this.as = [j.id, this.ma.id]; this.nivel = m.nivel; if (num(m.d)) this.tarda[0] = Math.max(0, Math.min(.4, m.d)); return this.junta(); }
      this.vacia(); this.as[0] = j.id; if (num(m.d)) this.tarda[0] = Math.max(0, Math.min(.4, m.d)); this.est = 'espera'; if (this.m.hora - this.avisado > 90) { this.avisado = this.m.hora; for (const o of this.m.gente.values()) if (o !== j && o.marco === 'p0') this.m.aviso(o, `${j.nombre} espera rival ${this.S.aviso}.`); } return this.cuenta(); }
    if (v === 'deja') return this.deja(k);
    if (this.ma && v === 'maestro' && this.est === 'espera' && Object.hasOwn(NIVELES, m.nivel) && !this.vuelve) { this.as = [j.id, this.ma.id]; this.nivel = m.nivel; return this.junta(); }
    if (v === 'otra' && this.est === 'fin' && this.as[1 - k]) { if (j.reales < this.ap) return no('No te llega para esa apuesta.'); this.otra[k] = 1; if (this.npc(1 - k)) this.otra[1 - k] = 1; if (this.otra[0] && this.otra[1]) { if (!this.cobra()) { this.otra = [0, 0]; for (const i of [0, 1]) this.m.aviso(this.quien(i), 'A uno de los dos no le llega para la apuesta.'); return this.cuenta(); } if (this.lec) this.lec = new Cuenta(this.como === 'leccion' ? Math.min(EXAMEN, this.lec.n + 1) : this.lec.n); return this.junta(); } return this.cuenta(); }
  }
  // cada uno va por su pie a su marca, y los que estorban se apartan
  junta() { { const [a, b] = [0, 1].map(i => { const q = this.quien(i); return q && deLiza(this.S, q.x, q.z); }); if (a && b && b.z > a.z + .05) { this.as.reverse(); this.tarda.reverse(); this.otra.reverse(); this.co.reverse(); this.armado.reverse(); this.S.via?.reverse(); } }   // la marca de la punta, para quien ya está más adentro: así no se cruzan
    this.paso_ = [0, 1].map(i => this.armado[i] || this.npc(i) || this.propio(i) ? 2 : 0); this.est = 'va'; this.otra = [0, 0]; this.como = null; this.P = null; this.t = this.m.hora; for (const j of this.m.gente.values()) if (this.sitio(j) < 0 && j.marco === this.marco && this.S.liza(j.x, j.z)) { const l = deLiza(this.S, j.x, j.z), f = this.S.fuera(l.x, l.z); this.pon(j, aPuerto(this.S, f.x, f.z)); this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel, y: this.m.altoDe(j) }); } this.cuenta(); }
  // en la calle el suelo no siempre está a la altura de la plaza
  pon(j, q) { j.x = q.x; j.z = q.z; j.toca = true; j.alto = this.calle ? { m: j.marco, x: q.x, z: q.z, y: Math.round(sueloTierra({ x: q.x, z: q.z, y: this.m.altoDe(j) ?? this.S.y }, PUERTOS[this.S.p]) * 1000) / 1000 } : null; }
  irA(q, x, z, giro) { const w = aPuerto(this.S, x, z); return this.anda(q, w.x, w.z, giro + this.S.ry); }
  anda(q, x, z, giro, v = 1.7) { const dx = x - q.x, dz = z - q.z, d = Math.hypot(dx, dz); q.toca = true; if (!this.calle) q.alto = null; if (d < .04) { const g = girar(giro - q.giro); q.giro += Math.abs(g) < .04 ? g : g * .3; q.anim = 'quieto'; return Math.abs(g) < .05; } const s = Math.min(d, v * TIC), y = this.calle ? this.m.altoDe(q) ?? this.S.y : 0; q.x += dx / d * s; q.z += dz / d * s; if (this.calle) { q.alto = { m: q.marco, x: q.x, z: q.z, y }; this.pon(q, { x: q.x, z: q.z }); } q.giro += girar(Math.atan2(dx, dz) - q.giro) * .4; q.anim = 'andar'; return false; }
  // con retraso, el tajo rápido avisa un poco más. Se mira al empezar cada asalto
  margen() { const t = Math.max(...this.tarda); return t < .03 ? 0 : Math.min(.21, t); }
  // primero, al armero a por el sable; luego, a la marca
  llega(i) { const q = this.quien(i), h = this.m.hora; if (this.paso_[i] === 0) { if (this.irA(q, ARMERO.x + this.S.armero.x, ARMERO.z[i] + this.S.armero.z, Math.PI / 2)) { this.paso_[i] = 1; q.tCoge = h; this.todosDuelo({ e: 'coge', i }); } return false; } if (this.paso_[i] === 1) { if (h - q.tCoge > COGE) { this.paso_[i] = 2; this.armado[i] = 1; } return false; } if (this.paso_[i] === 3) { q.anim = 'quieto'; if (h - q.tCoge > SACA) { this.paso_[i] = 2; this.armado[i] = 1; } return false; } { const v = this.S.via?.[i]; if (v?.length && !this.armado[i]) { if (this.anda(q, v[0].x, v[0].z, q.giro)) v.shift(); return false; } } const ya = this.irA(q, 0, this.S.L.marcas[i], i ? 0 : Math.PI); if (ya && !this.armado[i] && this.propio(i)) { this.paso_[i] = 3; q.tCoge = h; this.todosDuelo({ e: 'saca', i }); return false; } return ya; }
  todosDuelo(m) { this.cerca({ tipo: 'duelo', s: this.num, ...m }); }
  empieza() { const t = this.tarda; this.P = new Pelea(this.margen(), this.S.L); this.tarda = t; this.nuevoRival(); this.est = 'juego'; this.t0 = this.m.hora; this.n = 0; this.limpia(); this.cuenta(); }
  limpia() { this.co = [[], []]; this.ma_ = [nadie(), nadie()]; }
  nuevoRival() { const i = this.ma ? this.as.indexOf(this.ma.id) : -1; if (i < 0) { this.rival = null; return; } const mem = this.rival?.mem || []; this.rival = this.lec ? new Instructor(this.lec.n, this.azar) : new Rival(this.nivel, this.azar); this.rival.mem = mem; }
  // los mandos de quien juega, en el paso en que los apretó. Un toque corto que llega entero de golpe se reparte en dos pasos, para que cuente
  mandos(i) { const c = this.co[i]; let u = this.ma_[i]; while (c.length && c[0].n <= this.n) { const q = c.shift().m, pulsa = (q.a && !u.a) || (q.g && !u.g) || (q.e && !u.e); u = q; if (pulsa) break; } return this.ma_[i] = u; }
  tic() {
    const h = this.m.hora; if (this.ma && this.vuelve && this.anda(this.ma, this.casa.x, this.casa.z, this.casa.giro)) this.vuelve = false; if (this.est === 'libre') return;
    for (const i of [0, 1]) { const id = this.as[i]; if (!id || this.npc(i)) continue; const j = this.m.gente.get(id); if (!j) return this.deja(i); if (j.envia) j.sinred = h; else if (h - (j.sinred ?? h) > 5) return this.deja(i); }
    if (this.est === 'espera') { const j = this.quien(0) || this.quien(1); if (!j || h - this.t > ESPERA || !this.puede(j)) { this.vacia(); this.cuenta(); } return; }
    if (this.est === 'va') { const a = [0, 1].map(i => this.llega(i)); if ((a[0] && a[1]) || h - this.t > 18) { this.armado = [1, 1]; this.empieza(); } return; }
    if (this.est === 'fin') { if (h - this.t > 45) this.recoge(); return; }
    const P = this.P, le = this.lec && this.lec.n !== EXAMEN ? this.lec : null, k = Math.floor((h - this.t0) / DT + 1e-6), ev = []; if (k - this.n > 30) { this.t0 = h - this.n * DT; return; }   // si el mundo se ha parado, no se recupera de golpe
    while (this.n < k) { this.n++; const m = [0, 1].map(i => this.npc(i) ? nadie() : this.mandos(i)); if (this.rival) { const i = this.as.indexOf(this.ma.id); m[i] = P.hielo > 0 ? { ...P.p[i].antes } : this.rival.piensa(P, i); } const antes = P.p.map(p => p.est), pa = P.paso(m); for (const e of pa) ev.push([this.n, ...e]);
      // en una lección nadie pierde vida ni resuello del todo: se repite hasta que sale
      if (le) { for (const p of P.p) { p.vida = R.vida; if (p.al < 40) p.al += 60 * DT; } if (!le.hecha && le.mira(P, pa, 1 - this.as.indexOf(this.ma.id), antes, P.hielo > 0 && !pa.length ? 0 : DT) /* en la pausa de un golpe el reloj de la lección tampoco corre */) { this.todosDuelo({ e: 'lec', n: le.n, h: [...le.h] }); if (le.hecha) this.tl = h; } } }
    let acaba = le?.hecha && h - this.tl > 1.1; if (P.fase === 'fin' && P.tf > ENTRE) { if (P.final) acaba = true; else { P.margen = this.margen(); P.asalto(); this.nuevoRival(); this.limpia(); ev.push([this.n, 'asalto', P.gana[0] + P.gana[1] + 1]); } }
    for (const i of [0, 1]) { const q = this.quien(i), p = P.p[i]; const L = this.S.L; this.pon(q, aPuerto(this.S, Math.max(-L.x, Math.min(L.x, p.x)), Math.max(L.z0, Math.min(L.z1, p.z)))); q.giro = p.giro + this.S.ry; q.anim = 'quieto'; }
    this.cerca({ tipo: 'duelo', s: this.num, e: 's', t: Math.round((this.t0 + this.n * DT) * 1e4) / 1e4, n: this.n, q: empaca(P), v: ev, k: this.mar }); this.mar = [99, 99];
    if (acaba) { this.est = 'fin'; this.t = h; this.como = 'gana'; this.gano = this.bote; this.reparte(P.gana[0] > P.gana[1] ? 0 : 1); if (this.lec) { const i = 1 - this.as.indexOf(this.ma.id); if (le || P.gana[i] > P.gana[1 - i]) { this.como = 'leccion'; const j = this.quien(i); if (j && (j.instr || 0) <= this.lec.n) { j.instr = this.lec.n + 1; this.m.a(j, { tipo: 'instruccion', n: j.instr }); this.m.guardaJ(j); } } } this.cuenta(); } }
  // alguien se va: si era a mitad, el otro se queda con la victoria
  deja(k) { const o = this.as[1 - k], era = this.est; this.reparte(era === 'juego' ? 1 - k : -1); this.sale(k); if (era === 'juego' && o && !this.suyo(o)) { this.est = 'fin'; this.como = 'deja'; this.t = this.m.hora; this.as[k] = null; return this.cuenta(); } this.recoge(); }
  sale(k) { const j = this.quien(k); if (!j) return; if (j === this.ma) { this.vuelve = true; return; } if (this.est === 'espera') return; if (this.calle) { /* quien se va mientras el otro sigue dentro, al borde: la liza está vedada y no podría salir */ if (this.est === 'juego') { const l = deLiza(this.S, j.x, j.z), f = this.S.fuera(l.x, l.z); this.pon(j, aPuerto(this.S, f.x, f.z)); } Object.assign(j, { anim: 'quieto', toca: true, credito: 1, visto: this.m.hora }); return this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel, y: this.m.altoDe(j) }); } Object.assign(j, { ...aPuerto(this.S, this.S.salida[k].x, this.S.salida[k].z), giro: Math.PI + this.S.ry, alto: null, anim: 'quieto', toca: true, credito: 1, visto: this.m.hora }); this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel }); }
  recoge() { for (const i of [0, 1]) this.sale(i); this.vacia(); this.cuenta(); }
  seVa(j) { const k = this.sitio(j); if (k >= 0) this.deja(k); }
}
void YM; void PASOS; void LECCIONES;
