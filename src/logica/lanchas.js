// Kinhold 2 — los barcos fondean y a tierra se va en lancha (lógica pura). valravnx, 2 ene 2027: «todo en lanchas, que queda más chulo», menos la carga muy grande de una urca.
// Quien lleva piezas de las que se izan con el aparejo atraca en el muelle; los demás echan el ancla en la rada (RADA, en puertos.js) y su lancha va y viene con la gente y los bultos.
// A bordo, la tripulación mete y saca la carga por el portalón; en tierra la llevan los estibadores del puerto; y rema un marinero, salvo que quiera hacerlo un jugador.
// Para todo lo demás (horario, pagas, cuadrilla) el barco está «amarrado», con un atraque que es su sitio en la rada.
import { PUERTOS, ESCALAS, RADA_0, enRadaK } from './puertos.js'; import { Andante } from './ayuda.js'; import { conCuerpo } from './aspecto.js'; import { mete, saca } from './trabajos.js'; import { fondoEn } from './faenas.js'; import { trabajoDe } from './flota.js'; import { portalonDe, EMBARCADERO } from './bote.js';
const TIC = .05, ESPERA_GENTE = 8;   // lo que espera la lancha, en segundos, desde que se sienta el último
export const enRada = n => !!n.flota && enRadaK(n.atraque);
// los sitios de la rada que le valen a un barco de la compañía en el puerto p, o nada si va al muelle: lo que trae o lo que se lleva son piezas grandes, o es de pesca y va al suyo
export function radaDe(p, n) { if (!n.flota || n.flota.k === 2) return null; const t = n.trabajo, i = n.flota.i, otro = t && t.a === p ? trabajoDe(i, n.L + 1) : trabajoDe(i, n.L); if ((t && t.a === p && t.pes) || otro.pes) return null; return PUERTOS[p].rada.slice(0, ESCALAS.length).map((_, k) => RADA_0 + k); }
// el ancla, echada: con el cabo por la proa
export function echaAncla(n) { const { b, anc } = n, prof = fondoEn(n.m.costaEn(b.x, b.z)), R = Math.sqrt(8) * prof; Object.assign(anc, { estado: 'fondo', prof, cabo: prof * 3, x: b.x + Math.sin(b.rumbo) * R, z: b.z + Math.cos(b.rumbo) * R }); }
// ---- la lancha, sola: cuándo sale y hacia dónde
export function lleva(o, dt) { const n = o.n, m = n.m; if (!o.auto || n.fase !== 'amarrado' || !n.amarras.proa || !n.amarras.popa) { if (o.re && o.llevada) { o.pon(false); o.llevada = false; } return; }
  o.pto = o.est === 'muelle' || o.est === 'arrima' ? o.pto : n.puerto; const h = m.hora, l = o.gente.length; if (o.carga !== o.nCarga) { o.nCarga = o.carga; o.tCarga = h; } if (l !== o.nGente) { o.nGente = l; o.tGente = h; }
  // recién fondeado: del remolque al costado, o de los pescantes al agua
  if (o.est === 'remolque') { o.escala(n.puerto); o.ini = { ...o.b }; o.a = 'costado'; o.dura = 5; return o.cambia('arrima'); }
  if (o.est === 'colgado') { o.escala(n.puerto); if (n.encargo?.l.bote?.length || h < n.tMuelle + 3) return; return o.cambia('aire'); }
  if (o.est === 'aire' && ![...n.fa.values()].some(q => q.f === 'arriabote' || q.f === 'izabote')) { for (const i of [0, 1]) o.k[i] = Math.max(0, o.k[i] - dt * .10); if (o.k[0] <= 0 && o.k[1] <= 0) o.cambia('va'); return; }
  if (!['costado', 'muelle', 'suelto'].includes(o.est)) return;
  // un jugador a los remos manda él; si los deja, vuelve el marinero
  const rema = [0, 1].some(i => o.as[i] && o.as[i] !== o.re?.id); if (!rema || o.R.some(r => r.i || r.d) || !o.tRema) o.tRema = h; if (!o.re) { if ((rema && h - o.tRema < 12) || m.cruzando(o.marco)) return; o.pon(true); if (!o.re) return; o.llevada = true; }
  if (o.re.meta) return; if (o.est === 'suelto') { o.re.meta = o.carga && n.encargo?.a === n.puerto ? 'muelle' : 'costado'; o.re.paso = null; return; }
  if (m.cruzando(o.marco)) return; const va = quiere(o); if (va) { o.re.meta = va; o.re.paso = null; } }
// quién tiene en las manos algo que va a la lancha, a bordo o en tierra
const traen = (n, tierra) => [...n.tr, ...n.m.ay, ...n.m.gente.values()].filter(j => j.carga === n.id && (j.marco[0] === 'p') === tierra).length;
export function quiere(o) { const n = o.n, e = n.encargo, p = n.puerto, h = n.m.hora, c = o.carga, sentados = o.gente.length > 0 && h - o.tGente > ESPERA_GENTE, trae = !!e && e.a === p && e.entregados < e.n, saca_ = !!e && e.de === p && !!n.trabajo;
  // recién llegada, se espera a que suba quien venía dentro
  if (o.gente.length && o.t < 20) return null;
  if (o.est === 'muelle') { if (trae && c) return null; if (c && (c >= o.cabe || (!e.muelle && (!traen(n, true) || h - Math.max(o.tCarga || 0, h - o.t) > 45)) || (sentados && h - o.tGente > 25))) return 'costado'; if (c) return null; if (trae && (e.bodega > 0 || traen(n, false))) return 'costado'; if (sentados) return 'costado'; if (saca_ && !e.muelle && !traen(n, true) && h > n.sale - 170) return 'costado'; return null; }
  /* a quien se queda con un bulto en brazos no se le espera más de medio minuto */ const harta = h - Math.max(o.tCarga || 0, h - o.t) > 30;
  if (trae) { if (c >= o.cabe || (c && !e.bodega && (harta || !traen(n, false)))) return 'muelle'; if (!c && !e.bodega && sentados) return 'muelle'; return null; }
  if (saca_ && c) return null; if (saca_ && (e.muelle > 0 || traen(n, true)) && !(h > n.sale + 60)) return 'muelle'; if (sentados && h < n.sale - 150) return 'muelle'; return null; }
// ---- la tripulación, en su barco: lo mismo que Tripulante en flota.js, pero por el portalón
export const DeTripulante = {
  eligeRada() { const n = this.n, e = n.encargo, o = n.bo, F = n.F, coge = k => n.reserva(k, this), h = this.m.hora; if (!this.abordo) { this.corta(); return null; }
    if (e && e.a === n.puerto) return n.puedeSuyo('baja') && e.bodega > 0 ? this.aLaLancha() : null; if (!e || e.de !== n.puerto || !n.trabajo) return null;
    if (o.est === 'costado' && o.carga > (n.vanB || 0) && this.suyoB()) return this.deLaLancha();
    if (n.lista && n.trinca < 3 && (!n.hayQuien('trinca') || h > n.sale - 50) && !n.fa.has('bodega') && coge('trinca')) return this.trinca(); void F;
    if (this.m.puedeZarpar(n) && !n.fa.has('molinete') && coge('leva')) return this.levaAncla(); return null; },
  // con jugadores a bordo, la tripulación les deja unos segundos para que cojan ellos
  suyoB() { const n = this.n; return ![...n.cuadrilla].some(i => { const j = this.m.gente.get(i); return j?.envia && j.marco === n.id && j.nivel === 'cubierta'; }) || n.bo.t > 12 || this.m.hora > n.sale - 150; },
  *enElPortalon() { const n = this.n, q = portalonDe(n.bo), w = n.F.anda({ x: q.x, z: q.z, nivel: 'cubierta' }, 0, ((this.i % 3) - 1) * .55); yield* this.a({ x: w.x, z: w.z }, 'cubierta', 1.5); this.quiere = Math.atan2(n.bo.E.s, 0); yield* this.gira(); },
  *aLaLancha() { const n = this.n, o = n.bo; n.van++; try { yield* this.para(this.i * .5); yield* this.a(n.F.BODEGA, 'sollado', 1.6); if (!this.toma('bodega')) return; } finally { n.van--; } yield* this.para(.4); yield* this.enElPortalon(); this.anim = 'quieto'; while (o.est !== 'costado' || o.carga >= o.cabe || o.re?.meta) { if (this.pz === null) return; this.toca = true; for (let t = 0; t < .4; t += TIC) yield; } yield* this.para(.5); n.encargo.l.bote ||= []; this.suelta_('bote'); yield* this.para(.4); },
  *deLaLancha() { const n = this.n, o = n.bo; n.vanB = (n.vanB || 0) + 1; try { yield* this.enElPortalon(); if (o.est !== 'costado' || !o.carga || !this.toma('bote')) return; } finally { n.vanB--; } yield* this.para(.6); yield* this.a(n.F.BODEGA, 'sollado', 1.4); this.suelta_('bodega'); yield* this.para(.3); },
  *levaAncla() { const n = this.n, q = yield* this.faena('leva', null, n.F.MOLINETE, 0); if (!q) return; q.da = true; while (this.sigue(q)) { q.da = true; q.tiro = Math.min(1.2, q.tiro + TIC * 1.5); yield; } },
  *fondea() { const n = this.n; yield* this.a(n.F.MOLINETE, 'cubierta', 2); yield* this.para(1.6); if (n.fase === 'arrima' && !n.fa.has('molinete')) n.anclado(); } };
// ---- los estibadores de cada puerto: del montón a la lancha y de la lancha al montón
const NOMBRES = [['Ciriaco', 'Melchora', 'Baltasar', 'Eusebia'], ['Froilán', 'Ventura', 'Saturnina'], ['Telmo', 'Gervasia'], ['Abundio', 'Críspula'], ['Ireneo', 'Casimira'], ['Hermógenes', 'Leocadia', 'Policarpo'], ['Gumersindo', 'Dorotea']];
const mujer = n => /a$/.test(n) && n !== 'Ventura', ASPECTO = (n, i) => conCuerpo([(i * 5 + 2) % 9, (i * 3 + 1) % 7, mujer(n) ? 1 + i % 3 : 0, 3 + i % 3, i % 6, mujer(n) ? 3 + i % 2 : 1 + i % 3, i % 4, i % 2, (i * 2) % 4, 0, 0], mujer(n) ? 1 : 0, 1 + i % 4, mujer(n) ? 0 : 1 + i % 7, (i * 7 + 1) % 10, [0, 0, 0, 0, i % 2, (i * 3) % 5, 3 + i % 2, i % 5]);
export class Estibador extends Andante {
  constructor(m, p, i, nombre, sem) { super(); Object.assign(this, { m, p, i, id: 'ay' + p + '_' + i, nombre, as: ASPECTO(nombre, sem), envia: () => {}, gorro: 0, carga: null, pz: null, n: null, cual: null, hace: null, marco: 'p' + p, nivel: 'cubierta', anim: 'quieto', alto: null, toca: true, t: 0 }); const s = this.rincon; this.x = s[0]; this.z = s[1]; this.giro = this.i % 2 ? 1.5 : -1.2; }
  // donde esperan: en tierra, al pie del muelle, por el lado por el que no pasa la carreta
  get rincon() { const R = PUERTOS[this.p].ruta; return [-Math.sign(R.at(-4)[0] || 1) * (3.6 + this.i * .95), -3]; } get barcos() { return this.m.flota ? this.m.flota.filter(n => enRada(n) && n.puerto === this.p && n.fase === 'amarrado' && n.encargo).sort((a, b) => a.sale - b.sale) : []; }
  // lo que aún no tiene dueño; si hay jugadores de la cuadrilla en tierra, se les deja la mitad mientras quede tiempo
  parte(n, quedan, van) { if (quedan - van <= 0) return false; const h = this.m.hora, e = n.encargo; if (![...n.cuadrilla].some(k => { const j = this.m.gente.get(k); return j?.envia && j.marco === 'p' + this.p; })) return true; if (e.de === this.p ? h > n.sale - 260 : h > n.tMuelle + 240) return true; return (n.estiba || 0) + van < Math.ceil(e.p.length / 2); }
  libre_() { return PUERTOS[this.p].carro[0][0] > .2 ? -2.06 : 2.06; }
  busca() { for (const n of this.barcos) { const e = n.encargo, o = n.bo; if (e.a === this.p && o.est === 'muelle' && this.parte(n, o.carga, n.vanT || 0)) return [n, 'baja']; if (e.de === this.p && n.trabajo && this.parte(n, e.muelle, n.vanM || 0)) return [n, 'sube']; } return null; }
  tic() { if (!this.hace) { if ((this.m.n + this.i * 3) % 10) return; const q = this.busca(); if (q) { [this.n, this.cual] = q; this.hace = this.cual === 'sube' ? this.subir(this.n) : this.bajar(this.n); } else if (Math.hypot(this.x - this.rincon[0], this.z - this.rincon[1]) > .6) this.hace = this.vuelve(); else return; }
    if (this.n && !(this.barcos.includes(this.n) && this.n.encargo?.[this.cual === 'sube' ? 'de' : 'a'] === this.p)) this.corta(); if (this.hace.next().done) { this.hace = null; this.n = null; this.anim = 'quieto'; this.toca = true; } }
  corta() { const n = this.n, e = n?.encargo; this.hace?.return(); if (this.pz !== null && e && this.m.naves.get(n.id) === n) { mete(e, this.cual === 'sube' ? 'muelle' : 'entregados', this.pz); this.m.cambio(n); } this.pz = this.carga = null; this.n = null; this.hace = this.vuelve(); this.toca = true; }
  // por el muelle: cargado, por la derecha; de vacío, por la izquierda
  camino(fin, z, lado) { const R = PUERTOS[this.p].ruta.filter(q => q[1] < z - 1.2), o = lado * (.5 + .14 * (this.i % 3)), L = R.map(([x, y]) => y > -1.5 ? [x + o, y] : [x, y]); let k = 0, m = 1e9; L.forEach((q, i) => { const d = Math.hypot(q[0] - this.x, q[1] - this.z); if (d < m) { m = d; k = i; } }); if (fin === 'escala') return this.z > 2 ? [[1.86, z]] : [...L.slice(k), [o, z - 2], [1.86, z]]; if (fin === 'rincon') return [...L.slice(k).filter(q => q[1] < 0), ...(this.z > 2 ? [[o, 0]] : []), this.rincon]; const q = this.n.pila.ante; return [...L.slice(1, k + 1).reverse(), [q[0] + .25 * (this.i % 2), q[1]]]; }
  *vuelve() { yield* this.va(this.camino('rincon', 99, -1), 1.7); this.quiere = 0; yield* this.gira(); }
  toma(n, de) { const e = n.encargo; this.pz = e?.l[de]?.length ? saca(e, de) : null; if (this.pz === null) return false; this.carga = n.id; n.estiba = (n.estiba || 0) + 1; this.toca = true; this.m.cambio(n); return true; }
  pon(n, en) { const e = n.encargo; e.l[en] ||= []; mete(e, en, this.pz); if (en === 'bote' && !e.ya.includes(this.pz)) e.ya += this.pz; this.pz = this.carga = null; this.toca = true; this.m.cambio(n); }
  *subir(n) { const z = ESCALAS[n.bo.es]; n.vanM = (n.vanM || 0) + 1; try { yield* this.va(this.camino('monton', z, -1), 2.4); this.mira(n.pila.x, n.pila.z); yield* this.gira(); yield* this.para(.4); if (!this.toma(n, 'muelle')) return; } finally { n.vanM--; } yield* this.para(.4); yield* this.va(this.camino('escala', z, 1), 1.85); this.quiere = Math.PI / 2; yield* this.gira(); const o = n.bo; while (o.est !== 'muelle' || o.carga >= o.cabe || o.re?.meta) { this.anim = 'quieto'; for (let t = 0; t < .4; t += TIC) yield; } yield* this.para(.5); this.pon(n, 'bote'); yield* this.para(.3); }
  *bajar(n) { const o = n.bo, z = ESCALAS[o.es]; n.vanT = (n.vanT || 0) + 1; try { yield* this.va(this.camino('escala', z, -1), 2.6); this.quiere = Math.PI / 2; yield* this.gira(); yield* this.para(.3 + .5 * this.i); if (o.est !== 'muelle' || !this.toma(n, 'bote')) return; } finally { n.vanT--; } yield* this.para(.4); yield* this.va(this.camino('monton', z, 1), 1.85); this.mira(n.pila.x, n.pila.z); yield* this.gira(); this.pon(n, 'entregados'); yield* this.para(.3); }
}
export const estibadores = m => NOMBRES.flatMap((l, p) => l.map((nombre, i) => new Estibador(m, p, i, nombre, p * 4 + i)));
// ---- lo que se le añade al mundo
export const DeLanchas = {
  // un jugador pasa un bulto de sus brazos a la lancha, o al revés, desde la cubierta
  porLaBorda(j, n, v) { const o = n.bo, e = n.encargo; if (!e || o.est !== 'costado' || o.re?.meta || j.nivel !== 'cubierta' || j.fa || !this.puedeSubir(j, n) || !this.cerca(j, portalonDe(o), 1.7)) return; if (v === 'deja') { if (j.carga !== n.id || j.pz === null) return; if (o.carga >= o.cabe) return this.aviso(j, 'En la lancha no cabe más.'); const i = j.pz; j.carga = j.pz = null; e.l.bote ||= []; mete(e, 'bote', i); if (e.a === n.puerto && !(e.yb ||= '').includes(i)) { e.yb += i; n.hecha('descarga', j.id); } } else { if (j.carga !== null || !e.l.bote?.length) return; j.pz = saca(e, 'bote'); j.carga = n.id; j.desde = 'bote'; } j.toca = true; this.cambio(n); },
  // la gente que sigue en la lancha cuando el barco se va: a bordo los de la cuadrilla y a tierra los demás
  recogeLancha(n) { const o = n.bo; if (!o) return; for (const j of o.gente) { o.as = o.as.map(i => i === j.id ? null : i); if (n.cuadrilla.has(j.id) && o.est === 'costado') { const q = portalonDe(o); Object.assign(j, { marco: n.id, x: q.x, z: q.z, nivel: 'cubierta', alto: null, credito: 1, toca: true }); this.a(j, { tipo: 'sitio', marco: n.id, x: q.x, z: q.z, nivel: 'cubierta' }); } else this.aTierra(j, n.puerto, EMBARCADERO.xin, ESCALAS[o.es]); } } };
