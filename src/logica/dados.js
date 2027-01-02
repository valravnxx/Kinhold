// Kinhold 2 — las mesas de dados de las tabernas (lógica pura): quién se sienta, cuánto se juega, a quién le toca y qué sale.
// La suerte la echa el servidor con viejo_duende.js; los navegadores solo la enseñan, y todos ven la misma tirada. Se juega contra otra persona
// o contra alguien de la taberna, que viene andando desde su sitio, se sienta y, cuando acaba, se vuelve.
import { PUERTOS, YM } from './puertos.js'; import { MESAS_DADOS } from './dados_sitios.js'; import { nueva, tira, DADOS } from './viejo_duende.js'; import { conCuerpo, DE_CASA } from './aspecto.js'; import { Andante } from './ayuda.js';
const TIC = .05; export const SUELO_T = .02, TABLA = .76, APUESTAS = [0, 5, 10, 25], CAIDAS = 40;
const aspecto = (c, s, t) => { const a = conCuerpo(DE_CASA[c], s, t); a[9] = 0; return a; };
// lo que dicen los de la taberna; cuál toca lo elige el servidor, para que todos oigan lo mismo
export const DICE = {
  empieza: ['Siéntate, que el duende lleva toda la noche con hambre.', 'Pon tu dinero en la mesa y que no te tiemble la mano.', 'Te aviso de que hoy no he perdido ni una.'], gratis: ['Siéntate, que el duende lleva toda la noche con hambre.', 'Hoy jugamos por la honra, que también se pierde.', 'Te aviso de que hoy no he perdido ni una.'],
  suUno: ['Uno menos. Todavía me quedan para darte un disgusto.', 'Vaya. Ese dado me lo regaló mi madre.'], tuUno: ['Ese ha sonado a hueso, ¿eh?', 'Tranquilo, que con menos se juega más rápido.'],
  suOjos: ['No me mires así, que esa serpiente venía a por ti.'], tuOjos: ['Los ojos de la serpiente. Yo que tú no salía a la mar mañana.'], suRompe: ['Dame ese dado, que a ti ya no te hace falta.'], tuRompe: ['¡Oye! Que ese dado estaba quieto y sin molestar a nadie.'],
  suVuelve: ['¿Ves? El duende también tiene sus favoritos.'], tuVuelve: ['No me lo puedo creer. Ya te daba por muerto.'], gano: ['Buena partida. Tu dinero va a dormir conmigo esta noche.', 'Cuando quieras la revancha, ya sabes en qué mesa estoy.'], ganoGratis: ['Buena partida. Cuando quieras la revancha, ya sabes en qué mesa estoy.'],
  pierdo: ['Llévatelo, anda, antes de que me arrepienta.', 'Me has ganado bien. La próxima ronda la pagas tú.'], pierdoGratis: ['Me has ganado bien. La próxima ronda la pagas tú.'], nefastaTu: ['Tres unos de golpe. Eso no lo veía yo desde hace años.'], nefastaSu: ['Tres unos. A mí. Delante de toda la taberna.'] };
// lo que tarda en verse cada cosa, en segundos: hasta entonces nadie tira otra vez
const DURA = { mete: 1.0, agita: .55, cae: 1.5, ojos: 4.4, nefasta: 5.6, uno: 1.5, rompe: 3.2, libra: 2.1, vuelve: 2.1, nada: 1.2, empieza: 2.7 };
export const queEs = r => r.ojos ? 'ojos' : r.nefasta ? 'nefasta' : r.rotos.length ? 'uno' : r.rompeRival ? 'rompe' : r.seLibra ? 'libra' : r.vuelve ? 'vuelve' : 'nada';
// ---- una mesa: su sitio en el puerto, los asientos, quiénes juegan y el camino por la sala, rodeando mesas y bancos: por casillas de quince centímetros y luego recto donde se puede
const PASO = .15; let sig = 0;
function lugar(S) {
  const p = PUERTOS.findIndex(P => P.pueblo?.CASAS.some(c => c.c === S.casa)); if (p < 0) return null; const { CASAS, empuja } = PUERTOS[p].pueblo, T = CASAS.find(c => c.c === S.casa), SUELO = T.y + SUELO_T, pt = (a, b) => ({ x: T.x + a * T.co + b * T.si, z: T.z - a * T.si + b * T.co }), aCasa = (x, z) => { x -= T.x; z -= T.z; return [x * T.co - z * T.si, x * T.si + z * T.co]; };
  const MESA = { ...pt(S.a, S.b), ry: T.ry + S.g, y: YM + SUELO + TABLA };
  // en medidas de la mesa (x a lo largo, z a lo ancho) a medidas del puerto
  const deMesa = (u, w) => { const c = Math.cos(MESA.ry), s = Math.sin(MESA.ry); return { x: MESA.x + u * c + w * s, z: MESA.z - u * s + w * c }; }, ASIENTOS = [{ ...deMesa(0, .70), giro: MESA.ry + Math.PI }, { ...deMesa(0, -.70), giro: MESA.ry }];
  // los de la taberna: dónde están cuando no juegan (en medidas de la casa) y hacia dónde miran
  const RIVALES = S.riv.map(([nombre, c, s, t, en]) => ({ id: 'du' + sig++, nombre, as: aspecto(c, s, t), en })), [X0, Z0, NX, NZ] = S.malla; let LIBRE = null;
  const cabe = (a, b, r) => { const q = { ...pt(a, b), y: SUELO }, x = q.x, z = q.z; empuja(q, r); return Math.hypot(q.x - x, q.z - z) < 1e-4; }, recto = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.ceil(l / .06); for (let i = 1; i < n; i++) if (!cabe(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, .215)) return false; return true; };
  function camino(de, a) { LIBRE ||= Array.from({ length: NX * NZ }, (_, i) => cabe(X0 + i % NX * PASO, Z0 + (i / NX | 0) * PASO, .23)); const cas = p => { let m = -1, d = 9; for (let i = 0; i < NX * NZ; i++) if (LIBRE[i]) { const q = Math.hypot(X0 + i % NX * PASO - p[0], Z0 + (i / NX | 0) * PASO - p[1]); if (q < d) { d = q; m = i; } } return m; }, s = cas(de), f = cas(a), D = new Float32Array(NX * NZ).fill(1e9), P = new Int32Array(NX * NZ).fill(-1), Q = [s]; D[s] = 0;
  while (Q.length) { let k = 0; for (let i = 1; i < Q.length; i++) if (D[Q[i]] < D[Q[k]]) k = i; const u = Q.splice(k, 1)[0]; if (u === f) break; const x = u % NX, z = u / NX | 0; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) { const X = x + i, Z = z + j, v = Z * NX + X; if ((!i && !j) || X < 0 || Z < 0 || X >= NX || Z >= NZ || !LIBRE[v] || (i && j && (!LIBRE[z * NX + X] || !LIBRE[Z * NX + x]))) continue; const d = D[u] + Math.hypot(i, j); if (d < D[v] - 1e-6) { if (D[v] === 1e9) Q.push(v); D[v] = d; P[v] = u; } } }
  if (P[f] < 0 && f !== s) return null; const l = []; for (let u = f; u >= 0; u = P[u]) l.unshift([X0 + u % NX * PASO, Z0 + (u / NX | 0) * PASO]); l[0] = de; if (recto(l.at(-2) || de, a)) l[l.length - 1 || 1] = a; const o = [l[0]]; for (let i = 0; i < l.length - 1;) { let j = l.length - 1; while (j > i + 1 && !recto(l[i], l[j])) j--; o.push(l[j]); i = j; } return o; }
  return Object.freeze({ id: S.id, casa: S.casa, p, marco: 'p' + p, T, suelo: YM + SUELO, pt, aCasa, MESA, deMesa, ASIENTOS, RIVALES, camino });
}
// las mesas que hay de verdad: las de una taberna que ya está en algún puerto. Sueltas, las cosas de la primera, la de Puerto Aldaba
export const MESAS = MESAS_DADOS.map(lugar).filter(Boolean), { MESA, ASIENTOS, RIVALES, deMesa, camino } = MESAS[0];
// alguien de la taberna: está en su sitio, viene a la mesa cuando se le llama y se vuelve
export class Parroquiano extends Andante {
  constructor(t, i) { super(); const m = t.m, L = t.L, R = L.RIVALES[i], [a, b, g] = R.en; Object.assign(this, { m, t, L, i, id: R.id, nombre: R.nombre, as: R.as, p: L.p, envia: () => {}, gorro: 0, carga: null, pz: null, n: null, hace: null, marco: L.marco, ...L.pt(a, b), nivel: 'cubierta', giro: g + L.T.ry, casa: g + L.T.ry, anim: 'quieto', toca: true }); this.alto = { m: L.marco, x: this.x, z: this.z, y: L.suelo }; }
  tic() { if (this.hace?.next().done) { this.hace = null; this.anim = 'quieto'; this.toca = true; } } get aqui() { return this.L.aCasa(this.x, this.z); }
  *anda(a) { const { camino, pt } = this.L, l = camino(this.aqui, a); if (l) yield* this.va(l.slice(1).map(q => { const p = pt(...q); return [p.x, p.z]; }), 1.2); }
  *viene(k) { yield* this.para(.5); const { camino, deMesa, aCasa, ASIENTOS } = this.L, s = k ? -1 : 1, L = [.62, -.62].map(u => { const p = deMesa(u, s * .80); return aCasa(p.x, p.z); }), [a, b] = this.aqui, d = L.map(q => { const l = camino([a, b], q); return l ? l.slice(1).reduce((t, w, i) => t + Math.hypot(w[0] - l[i][0], w[1] - l[i][1]), 0) : 1e9; }); yield* this.anda(L[d[0] <= d[1] ? 0 : 1]); this.quiere = ASIENTOS[k].giro; yield* this.gira(); this.t.llego(this); }
  *vuelve() { yield* this.para(1.2); yield* this.anda(this.L.RIVALES[this.i].en); this.quiere = this.casa; yield* this.gira(); }
}
const suerte = () => crypto.getRandomValues(new Uint32Array(1))[0] / 4294967296;
export class MesaDados {
  constructor(m, azar = suerte, n = 0) { this.m = m; this.azar = azar; this.n = n; this.L = MESAS[n]; this.riv = this.L.RIVALES.map((_, i) => new Parroquiano(this, i)); this.uso = {}; this.vacia(); }
  vacia() { Object.assign(this, { est: 'libre', as: [null, null], ap: 0, P: null, lista: 0, agita: 0, quiere: null, otra: [0, 0], t: this.m.hora || 0, abandona: null }); }
  get foto() { const P = this.P; return { tipo: 'dados', n: this.n, e: 'mesa', est: this.est, as: this.as, ap: this.ap, P: P && { dados: P.dados.slice(), turno: P.turno, fin: P.fin, gana: P.gana, como: P.como }, otra: this.otra.slice() }; }
  todos(x) { this.m.todos(x); } cuenta() { this.todos(this.foto); } sitio(j) { return j ? this.as.indexOf(j.id) : -1; } nadie(i) { return this.as[i]?.startsWith('du') ? this.riv.find(r => r.id === this.as[i]) || null : null; } quien(i) { return this.m.gente.get(this.as[i]) || null; }
  // lo que esa persona tiene puesto en la mesa: si el servidor se para a media partida, se le devuelve
  puesto(j) { return this.est === 'juego' && this.sitio(j) >= 0 ? this.ap : 0; }
  frase(k) { const l = DICE[k]; this.uso[k] = ((this.uso[k] ?? Math.floor(this.azar() * l.length) - 1) + 1) % l.length; return [k, this.uso[k]]; }
  bolsa(j, d) { j.reales += d; this.m.a(j, { tipo: 'bolsa', reales: j.reales }); this.m.guardaJ(j); }
  // ---- lo que pide cada uno
  pide(j, m) { const { MESA, ASIENTOS, marco } = this.L, k = this.sitio(j), no = t => this.m.aviso(j, t), v = m.v, M = this.m;
    if (v === 'sienta' || v === 'une') { if (k >= 0 || j.marco !== marco || Math.abs((M.altoDe(j) ?? YM) - this.L.suelo) > TABLA || j.carga !== null || j.fa || M.hora < (j.caido || 0) || M.hora < j.pasa) return; const L = [0, 1].filter(i => !this.as[i]).sort((a, b) => Math.hypot(ASIENTOS[a].x - j.x, ASIENTOS[a].z - j.z) - Math.hypot(ASIENTOS[b].x - j.x, ASIENTOS[b].z - j.z))[0]; if (L === undefined || Math.hypot(MESA.x - j.x, MESA.z - j.z) > 2.6) return no('La mesa está ocupada.');
      if (v === 'une') { if (this.est !== 'espera' || !this.quien(1 - L)?.envia) return no('La mesa está ocupada.'); if (j.reales < this.ap) return no('No te llega para esa apuesta.'); this.as[L] = j.id; M.deja(j); return this.empieza(); }
      if (this.est !== 'libre') return no('La mesa está ocupada.'); if (!APUESTAS.includes(m.ap)) return; if (j.reales < m.ap) return no('No te llega para esa apuesta.'); const R = m.rival === null || m.rival === undefined ? null : this.riv.find(r => r.id === m.rival); if (R === undefined) return; if (R?.hace) return no('Ahora mismo no puede. Prueba en un momento.'); this.vacia(); this.as[L] = j.id; this.ap = m.ap; this.est = 'espera'; if (R) this.llama(R, 1 - L); return this.cuenta(); }
    if (k < 0) return; if (v === 'levanta') return this.levanta(j);
    if (v === 'llama' && this.est === 'espera') { const R = this.riv.find(r => r.id === m.rival); if (!R || R.hace) return no('Ahora mismo no puede. Prueba en un momento.'); this.llama(R, 1 - k); return this.cuenta(); }
    if (this.est === 'juego' && this.P.turno === k && !this.P.fin) { if (v === 'agita') this.quiere ||= { suelta: false }; if (v === 'tira' && this.quiere) this.quiere.suelta = true; return; }
    if (v === 'otra' && this.est === 'fin') { if (j.reales < this.ap) return no('No te llega para esa apuesta.'); if (!this.as[1 - k] || (this.quien(1 - k) && !this.quien(1 - k).envia)) return; this.otra[k] = 1; const r = this.nadie(1 - k); if (r) this.otra[1 - k] = 1; if (this.otra[0] && this.otra[1]) { if ([0, 1].some(i => (this.quien(i)?.reales ?? 1e9) < this.ap)) return; return this.empieza(); } return this.cuenta(); } }
  llama(R, k) { this.as[k] = R.id; this.est = 'llega'; R.hace = R.viene(k); }
  llego(R) { if (this.est === 'llega' && this.as.includes(R.id)) { this.est = 'sienta'; this.t = this.m.hora; this.cuenta(); } }
  empieza() { for (const i of [0, 1]) { const j = this.quien(i); if (j) { j.reales -= this.ap; } } this.est = 'juego'; this.P = nueva(this.azar() < .5 ? 0 : 1); this.quiere = null; this.agita = 0; this.otra = [0, 0]; this.lista = this.m.hora + DURA.empieza; this.t = this.lista; for (const i of [0, 1]) { const j = this.quien(i); if (j) { this.m.a(j, { tipo: 'bolsa', reales: j.reales }); this.m.guardaJ(j); } } const r = this.as.some(i => i?.startsWith('du')); this.todos({ ...this.foto, e: 'empieza', f: r ? this.frase(this.ap ? 'empieza' : 'gratis') : null }); }
  // se levanta. A media partida, pierde lo puesto y gana el otro
  levanta(j) { const k = this.sitio(j); if (k < 0) return; if (this.est === 'juego' && !this.P.fin) { this.P.fin = true; this.P.gana = 1 - k; this.P.como = 'deja'; this.paga(); this.as[k] = null; j.toca = true; this.est = 'fin'; this.t = this.m.hora; this.cuenta(); return; } this.as[k] = null; j.toca = true; const R = this.nadie(1 - k); if (R || !this.as[1 - k]) return this.despide(); if (this.est === 'fin') { this.t = this.m.hora; return this.cuenta(); } this.despide(); }
  paga() { const j = this.quien(this.P.gana); if (this.ap && j) this.bolsa(j, 2 * this.ap); }
  despide() { for (const i of [0, 1]) { const R = this.nadie(i), j = this.quien(i); if (R) R.hace = R.vuelve(); if (j) j.toca = true; } this.vacia(); this.cuenta(); }
  seVa(j) { if (this.sitio(j) >= 0) this.levanta(j); }
  echa() { const P = this.P, j = P.turno, r = tira(P, this.azar), q = queEs(r), R = this.nadie(j), E = this.nadie(1 - j), w = R ? 'su' : 'tu'; let f = null; if (R || E) { const c = { ojos: w + 'Ojos', nefasta: R ? 'nefastaSu' : 'nefastaTu', uno: !r.fin && this.azar() < .55 ? w + 'Uno' : null, rompe: w + 'Rompe', vuelve: w + 'Vuelve' }[q]; if (c) f = this.frase(c); } this.quiere = null; this.agita = 0; this.lista = this.m.hora + DURA.cae + DURA[q]; this.t = this.lista;
    let g = null; if (P.fin) { this.est = 'fin'; this.paga(); if (R || E) { const gana = !!this.nadie(P.gana); g = this.frase((gana ? 'gano' : 'pierdo') + (this.ap ? '' : 'Gratis')); } this.lista += 2.5; this.t = this.lista; } this.todos({ ...this.foto, e: 'tira', r, c: Math.floor(this.azar() * CAIDAS), v: r.caras.map(() => Math.floor(this.azar() * 4)), f, g }); }
  tic() { for (const r of this.riv) if (r.hace) r.tic(); const h = this.m.hora; if (this.est === 'libre') return; for (const i of [0, 1]) { const id = this.as[i]; if (id && id[0] === 'j' && !this.m.gente.has(id)) { this.as[i] = null; } }
    if (this.est === 'espera') { const j = this.quien(0) || this.quien(1); if (!j || !j.envia || h - this.t > 600) this.despide(); return; } if ((this.est === 'llega' || this.est === 'sienta') && ![0, 1].some(i => this.quien(i)?.envia)) return this.despide(); if (this.est === 'llega') return; if (this.est === 'sienta') { if (h - this.t > 1.9) { const j = this.quien(0) || this.quien(1); if (!j || j.reales < this.ap) return this.despide(); this.empieza(); } return; }
    if (this.est === 'fin') { if (h < this.lista && this.P.como !== 'deja') return; const H = [0, 1].map(i => this.quien(i)); if (!H[0] && !H[1]) return this.despide(); if (h - this.t > 60 || H.some(j => j && !j.envia)) this.despide(); return; }
    const P = this.P, R = this.nadie(P.turno), j = this.quien(P.turno); if (h < this.lista) return;
    // quien no tira en veinticinco segundos, o se ha quedado sin conexión, tira igual
    if (!this.quiere && (R ? h > this.lista + .35 + (this.pausa ??= this.azar() * .7) : h - this.lista > (j?.envia ? 25 : 4))) this.quiere = { suelta: false, sola: h + DURA.mete + DURA.agita + this.azar() * .8 };
    if (this.quiere && !this.agita) { this.agita = h; this.pausa = undefined; this.todos({ tipo: 'dados', n: this.n, e: 'agita', j: P.turno }); } if (this.agita && (this.quiere.suelta || h > (this.quiere.sola ?? 1e12) || h - this.agita > 12) && h - this.agita > DURA.mete + DURA.agita) this.echa(); }
}
// todas las mesas de dados del mundo
export class Dados {
  constructor(m, azar) { this.L = MESAS.map((_, n) => new MesaDados(m, azar, n)); this.riv = this.L.flatMap(t => t.riv); }
  get foto() { return this.L.map(t => t.foto); } en(j) { return this.L.find(t => t.sitio(j) >= 0) || null; } sitio(j) { return this.en(j)?.sitio(j) ?? -1; } puesto(j) { return this.en(j)?.puesto(j) || 0; } seVa(j) { this.en(j)?.seVa(j); }
  // quien ya está sentado habla con su mesa; si no, con la que pide, y sin decir cuál, con la primera
  pide(j, m) { (this.en(j) || this.L[Number.isInteger(m.n) ? m.n : 0])?.pide(j, m); } tic() { for (const t of this.L) t.tic(); }
}
void DADOS;
