// Kinhold 2 — echar un pulso (lógica pura): quién se pone a cada lado del tonel, cuánto se juega y cómo va. Hay un tonel en la taberna de cada puerto y otro
// en la cubierta de cada barco, también en la mar. Las reglas, en pulso_reglas.js; los sitios, en pulso_sitios.js.
// Cada navegador manda el instante en que le dio a la rueda; aquí se mira en qué cayó la aguja en ese instante, y se dice a todos lo que ha pasado.
import { Pulso, Forzudo, P, vueltas } from './pulso_reglas.js'; import { TONEL, EN_TABERNA, EN_BARCO } from './pulso_sitios.js'; import { PUERTOS, YM } from './puertos.js'; import { conCuerpo } from './aspecto.js'; import { Andante } from './ayuda.js';
export { TONEL }; export const APUESTAS = [0, 5, 10, 25], CUENTA = 3.2, LLEGA = 1.3, TOPE = 100, ESPERA = 600, LETRAS = ['A', 'D', 'G', 'C', 'K', 'S', 'T'];
const TIC = .05, num = Number.isFinite, SUELO = .02, girar = a => Math.atan2(Math.sin(a), Math.cos(a));
// los de la taberna, uno por puerto, cada uno con su fuerza. Con ellos se juega por la honra: con dinero, quien tiene buen pulso se haría rico en una tarde
export const FORZUDOS = [
  { nombre: 'El calafate', nivel: 'flojo', as: conCuerpo([5, 3, 0, 1, 0, 2, 2, 1, 0, 0, 0], 0, 3, 3, 2, []) }, { nombre: 'La aguadora', nivel: 'medio', as: conCuerpo([7, 1, 1, 4, 5, 4, 1, 1, 0, 0, 0], 1, 2, 0, 3, []) },
  { nombre: 'El herrero', nivel: 'bruto', as: conCuerpo([3, 5, 0, 2, 3, 1, 2, 0, 0, 0, 0], 0, 3, 5, 4, []) }, { nombre: 'La carpintera', nivel: 'recio', as: conCuerpo([4, 4, 2, 1, 1, 1, 3, 1, 0, 0, 0], 1, 4, 0, 5, []) },
  { nombre: 'El vaquero', nivel: 'duro', as: conCuerpo([8, 6, 0, 5, 0, 1, 2, 1, 0, 0, 0], 0, 2, 4, 3, []) },
  { nombre: 'La estibadora', nivel: 'recio', as: conCuerpo([2, 2, 1, 3, 2, 4, 4, 1, 0, 0, 0], 1, 3, 0, 1, []) },
  { nombre: 'El alfarero', nivel: 'recio', as: conCuerpo([5, 2, 0, 3, 3, 4, 1, 0, 2, 0, 0], 0, 3, 5, 2, []) }];
export const DICE = { empieza: ['Pon el codo bien asentado y no me mires a mí, mira la mano.', 'Venga, a ver si aprietas tanto como hablas.', 'Te aviso de que este brazo lleva toda la mañana trabajando.'], gano: ['Te ha faltado un poco de paciencia. Vuelve cuando quieras.', 'No ha estado mal. Ahora descansa ese brazo.'], pierdo: ['Me has doblado bien doblado. Esto no lo cuentes por ahí.', 'Vaya mano tienes. A la próxima ronda invito yo.'] };
// el sitio de un tonel: en medidas del puerto o del barco. y: la altura del suelo; lado(i): dónde se pone cada uno
function pon(o, g, x, z, y) { return Object.freeze({ ...o, x, z, y, g, lado: [0, 1].map(i => { const a = g + i * Math.PI; return { x: x + Math.sin(a) * TONEL.sep, z: z + Math.cos(a) * TONEL.sep, giro: girar(a + Math.PI) }; }) }); }
const TAB = PUERTOS.map((p, i) => { const L = LETRAS[i], q = EN_TABERNA[L], c = q && p.pueblo.CASAS.find(c => c.c === q.casa); if (!c) return null; const f = (a, b) => [c.x + a * c.co + b * c.si, c.z - a * c.si + b * c.co], [x, z] = f(q.a, q.b), [u, w] = f(q.a + q.aparte[0], q.b + q.aparte[1]); return pon({ casa: q.casa, puerto: i, aparte: { x: u, z: w, giro: Math.atan2(x - u, z - w) } }, q.g + c.ry, x, z, YM + SUELO + c.y); }), BAR = {};
export const sitioTaberna = i => TAB[i], sitioBarco = F => BAR[F.tipo] ||= (q => q && pon({ tipo: F.tipo }, q.g, q.x, q.z, F.sueloY({ x: q.x, z: q.z, nivel: 'cubierta' })))(EN_BARCO[F.tipo]);
const suerte = () => crypto.getRandomValues(new Uint32Array(1))[0] / 4294967296;
// quien espera en la taberna junto al tonel: se arrima cuando se le reta y luego vuelve a su sitio
class Parroquiano extends Andante {
  constructor(m, i, S) { super(); const F = FORZUDOS[i], q = S.aparte; Object.assign(this, { m, p: i, S, id: 'pu' + i, nombre: F.nombre, as: F.as, nivel_: F.nivel, envia: () => {}, gorro: 0, carga: null, pz: null, n: null, hace: null, marco: 'p' + i, x: q.x, z: q.z, nivel: 'cubierta', giro: q.giro, anim: 'quieto', toca: true }); this.alto = { m: this.marco, x: q.x, z: q.z, y: S.y }; }
  tic() { if (this.hace?.next().done) { this.hace = null; this.anim = 'quieto'; this.toca = true; } } espera() { return false; }
  *ve(q) { yield* this.va([[q.x, q.z]], 1.2); Object.assign(this, { x: q.x, z: q.z }); this.alto = { m: this.marco, x: q.x, z: q.z, y: this.S.y }; this.quiere = q.giro; yield* this.gira(); this.giro = q.giro; this.toca = true; }
}
export class Tonel {
  constructor(D, clave, S, rival = null) { this.D = D; this.m = D.m; this.s = clave; this.S = S; this.rival = rival; this.uso = {}; this.vacia(); }
  vacia() { Object.assign(this, { est: 'libre', as: [null, null], ap: 0, P: null, sem: 0, t0: 0, otra: [0, 0], t: this.m.hora || 0, gana: null, como: null, ult: [-9, -9], tar: [9, 9], F: null }); }
  get foto() { const q = this.P; return { tipo: 'pulso', s: this.s, e: 'mesa', est: this.est, as: [...this.as], ap: this.ap, t0: r4(this.t0), sem: this.sem, otra: [...this.otra], gana: this.gana, como: this.como, ...(q ? { b: q.b, r: [...q.racha], roja: q.roja.map(r => r && r.a) } : {}) }; }
  cuenta() { this.m.todos(this.foto); } sitio(j) { return j ? this.as.indexOf(j.id) : -1; } quien(i) { return this.npc(i) ? this.rival : this.m.gente.get(this.as[i]) || null; } npc(i) { return !!this.rival && this.as[i] === this.rival.id; }
  puesto(j) { return this.est === 'juego' && this.sitio(j) >= 0 ? this.ap : 0; }
  frase(k) { const l = DICE[k]; this.uso[k] = ((this.uso[k] ?? Math.floor(this.D.azar() * l.length) - 1) + 1) % l.length; return [k, this.uso[k]]; }
  puede(j) { const M = this.m, S = this.S; return j.marco === this.s && j.nivel === 'cubierta' && Math.hypot(j.x - S.x, j.z - S.z) < 2.4 && (this.s[0] !== 'p' || Math.abs((M.altoDe(j) ?? YM) - S.y) < .9) && j.carga === null && !j.fa && !j.ap && !j.ob && j.tiro == null && M.hora >= (j.caido || 0) && M.hora >= (j.pasa || 0) && !(M.dados?.sitio(j) >= 0) && !M.enDuelo(j); }
  planta(j, i) { const q = this.S.lado[i], T = this.s[0] === 'p'; Object.assign(j, { x: q.x, z: q.z, giro: q.giro, anim: 'quieto', toca: true, credito: 1, visto: this.m.hora, alto: T ? { m: this.s, x: q.x, z: q.z, y: this.S.y } : null }); this.m.a(j, { tipo: 'sitio', marco: j.marco, x: j.x, z: j.z, nivel: j.nivel, y: T ? this.S.y : undefined }); }
  pide(j, m) { const k = this.sitio(j), v = m.v, no = t => this.m.aviso(j, t), h = this.m.hora;
    if (v === 'da') { if (k < 0 || this.est !== 'juego' || h < this.t0 - .15) return; if (!num(m.t)) return; const t = m.t, tarda = h - this.t0 - t; /* lo que tarda en llegar cada uno varía poco: quien elige el instante a su gusto se sale de su propio margen */ if (tarda < -.1 || tarda > 1) return; this.tar[k] = Math.min(this.tar[k], tarda); if (tarda > this.tar[k] + .3 || t <= this.ult[k] + .05 || t < 0) return; this.ult[k] = t; return this.da(k, t); }
    if (v === 'anima') { if (k >= 0 || this.est !== 'juego' || !this.cerca(j) || h < (j.tAni || 0)) return; j.tAni = h + 1.2; this.m.todos({ tipo: 'gesto', id: j.id, n: this.D.azar() < .5 ? 'hurra' : 'aplaudir' }); return this.m.todos({ tipo: 'pulso', s: this.s, e: 'anima' }); }
    if (k < 0) { if (!['espera', 'rival', 'une'].includes(v)) return; if (!this.puede(j)) return no(j.carga !== null ? 'Deja antes lo que llevas.' : 'Acércate más.');
      if (v === 'une') { const L = this.as[0] ? 1 : 0; if (this.est !== 'espera' || !this.quien(1 - L)?.envia) return no('Ahora está ocupado.'); if (m.ap !== this.ap) return no('La apuesta ha cambiado. Míralo otra vez.'); if (j.reales < this.ap) return no('No te llega para esa apuesta.'); this.as[L] = j.id; this.planta(j, L); this.est = 'llega'; this.t = h; return this.cuenta(); }
      if (this.est !== 'libre') return no('Ahora está ocupado.');
      if (v === 'rival') { const R = this.rival; if (!R) return; if (R.hace) return no('Ahora mismo no puede. Prueba en un momento.'); this.vacia(); const L = this.lejos(R); this.as[L] = j.id; this.as[1 - L] = R.id; this.planta(j, L); R.hace = R.ve(this.S.lado[1 - L]); this.est = 'llega'; this.t = h; return this.cuenta(); }
      if (!APUESTAS.includes(m.ap)) return; if (j.reales < m.ap) return no('No te llega para esa apuesta.'); this.vacia(); const d = this.S.lado.map(q => Math.hypot(q.x - j.x, q.z - j.z)), L = d[0] <= d[1] ? 0 : 1; this.as[L] = j.id; this.ap = m.ap; this.est = 'espera'; this.planta(j, L);
      if (h - (this.avisado ?? -999) > 60) { this.avisado = h; for (const o of this.m.gente.values()) if (o !== j && o.marco === this.s) this.m.aviso(o, `${j.nombre} espera a alguien para echar un pulso.`); } return this.cuenta(); }
    if (v === 'deja') return this.deja(k);
    if (v === 'rival' && this.est === 'espera' && this.rival && !this.rival.hace) { const R = this.rival; this.ap = 0; this.as[1 - k] = R.id; R.hace = R.ve(this.S.lado[1 - k]); this.est = 'llega'; this.t = h; return this.cuenta(); }
    if (v === 'otra' && this.est === 'fin' && this.as[1 - k]) { if (j.reales < this.ap) return no('No te llega para esa apuesta.'); this.otra[k] = 1; if (this.npc(1 - k)) this.otra[1 - k] = 1; if (this.otra[0] && this.otra[1]) { if ([0, 1].some(i => !this.npc(i) && (this.quien(i)?.reales ?? 0) < this.ap)) return; return this.empieza(); } return this.cuenta(); } }
  cerca(j) { return j.marco === this.s && Math.hypot(j.x - this.S.x, j.z - this.S.z) < 4.5; }
  // el lado que deja a quien reta: el que le queda más lejos al de la taberna
  lejos(R) { const d = this.S.lado.map(q => Math.hypot(q.x - R.x, q.z - R.z)); return d[0] > d[1] + .02 ? 0 : 1; }
  empieza() { const M = this.m; for (const i of [0, 1]) { const j = this.npc(i) ? null : this.quien(i); if (j) { this.planta(j, i); if (this.ap) { j.reales -= this.ap; } } } this.est = 'juego'; this.sem = Math.floor(this.D.azar() * 2 ** 31); this.P = new Pulso(this.sem); this.t0 = M.hora + CUENTA; this.otra = [0, 0]; this.gana = null; this.como = null; this.ult = [-9, -9]; this.tar = [9, 9]; this.F = this.rival && this.as.includes(this.rival.id) ? new Forzudo(this.rival.nivel_, this.D.azar) : null; if (this.ap) for (const i of [0, 1]) this.bolsa(this.quien(i), 0); M.todos({ ...this.foto, f: this.F ? this.frase('empieza') : null }); }
  bolsa(j, d) { if (!j || j === this.rival) return; j.reales += d; this.m.a(j, { tipo: 'bolsa', reales: j.reales }); this.m.guardaJ(j); }
  da(k, t) { const q = this.P, ahora = this.m.hora - this.t0, r = q.da(k, t, vueltas(ahora)); if (!r) return; this.m.todos({ tipo: 'pulso', s: this.s, e: 'da', i: k, q: r.q, v: r4(r.v), t: r4(t), b: q.b, r: [...q.racha], ...(r.roja ? { roja: r.roja.a } : {}) }); if (q.fin) this.acaba(q.gana, 'tumba'); }
  acaba(g, como) { this.est = 'fin'; this.gana = g; this.como = como; this.t = this.m.hora; if (this.ap) { if (g === null) for (const i of [0, 1]) this.bolsa(this.quien(i), this.ap); else this.bolsa(this.quien(g), 2 * this.ap); } this.tG = como === 'tumba' ? this.m.hora + 2 : 0; this.m.todos({ ...this.foto, f: this.F && g !== null ? this.frase(this.npc(g) ? 'gano' : 'pierdo') : null }); }
  // alguien lo deja. A medias, gana el otro
  deja(k) { const j = this.quien(k), o = this.as[1 - k]; if (this.est === 'juego') { this.acaba(1 - k, 'deja'); } const fin = this.est === 'fin'; this.as[k] = null; if (j && j !== this.rival) { j.toca = true; j.credito = 1; j.visto = this.m.hora; } if (fin && o && !(this.rival && o === this.rival.id)) { this.t = this.m.hora; return this.cuenta(); } this.despide(); }
  despide() { const R = this.rival; if (R && (R.x !== this.S.aparte.x || R.z !== this.S.aparte.z || R.hace)) R.hace = R.ve(this.S.aparte); this.vacia(); this.cuenta(); }
  tic() { const h = this.m.hora; if (this.rival?.hace) this.rival.tic(); if (this.est === 'libre') return;
    const fuera = []; for (const i of [0, 1]) { const id = this.as[i]; if (!id || this.npc(i)) continue; const j = this.m.gente.get(id), q = this.S.lado[i]; if (!j || j.marco !== this.s || j.nivel !== 'cubierta' || j.fa || j.ap || j.ob || j.carga !== null || h < (j.caido || 0) || Math.hypot(j.x - q.x, j.z - q.z) > .5) { fuera.push(i); continue; } if (j.envia) j.sinred = h; else if (h - (j.sinred ?? h) > 5) fuera.push(i); }
    // si se van los dos a la vez (el barco los deja en tierra, un corte), no pierde ninguno
    if (fuera.length === 2) { if (this.est === 'juego') this.acaba(null, 'deja'); return this.despide(); } if (fuera.length) return this.deja(fuera[0]);
    if (this.est === 'espera') { if (h - this.t > ESPERA) this.despide(); return; }
    if (this.est === 'llega') { if (this.rival?.hace && h - this.t < 8) return; if (h - this.t > LLEGA) { if (this.ap && [0, 1].some(i => (this.quien(i)?.reales ?? 0) < this.ap)) return this.despide(); this.empieza(); } return; }
    if (this.est === 'fin') { if (this.tG && h > this.tG) { this.tG = 0; for (const i of [0, 1]) { const j = this.quien(i); if (j) this.m.todos({ tipo: 'gesto', id: j.id, n: i === this.gana ? 'hurra' : 'pena' }); } } if (h - this.t > 45) this.despide(); return; }
    const t = h - this.t0; if (t < 0) return; if (this.F) { const i = this.as.indexOf(this.rival.id); for (const x of this.F.piensa(this.P, i, t)) { if (this.est !== 'juego') return; this.da(i, x); } } if (this.est === 'juego' && t > TOPE) this.acaba(this.P.b === 0 ? null : this.P.b > 0 ? 1 : 0, 'tiempo'); }
}
const r4 = x => Math.round(x * 1e4) / 1e4;
// todos los toneles del mundo. Los de las tabernas están siempre; los de los barcos se hacen la primera vez que alguien los usa. s: el marco ('p0', o el barco)
export class Toneles {
  constructor(m, azar = suerte) { this.m = m; this.azar = azar; this.T = new Map(); this.riv = []; TAB.forEach((S, i) => { if (!S) return; const R = new Parroquiano(m, i, S); this.riv.push(R); this.T.set('p' + i, new Tonel(this, 'p' + i, S, R)); }); }
  de(s) { if (typeof s !== 'string') return null; let t = this.T.get(s); if (!t && this.m.naves.has(s)) { const S = sitioBarco(this.m.naves.get(s).F); if (S) this.T.set(s, t = new Tonel(this, s, S)); } return t || null; }
  get foto() { return [...this.T.values()].filter(t => t.est !== 'libre').map(t => t.foto); }
  en(j) { if (!j) return null; for (const t of this.T.values()) if (t.est !== 'libre' && t.sitio(j) >= 0) return t; return null; }
  puesto(j) { return this.en(j)?.puesto(j) || 0; }
  pide(j, m) { const t = this.en(j) || this.de(j.marco); t?.pide(j, m); }
  seVa(j) { const t = this.en(j); if (t) t.deja(t.sitio(j)); }
  tic() { for (const [k, t] of this.T) { if (k[0] !== 'p' && !this.m.naves.has(k)) { if (t.est !== 'libre') t.despide(); this.T.delete(k); continue; } t.tic(); } }
}
void P; void TIC;
