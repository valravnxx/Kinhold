// Kinhold 2 — beber en la taberna (lógica pura): quién se sienta y dónde, qué se pide, la bandeja que se pone en la mesa, los brindis y lo que se sube a la cabeza.
// Decidido por valravnx (1 ene 2027): la bandeja se ofrece a una mesa y solo cogen los que están sentados a ella. Manda el servidor; el navegador pide y dibuja.
// Para añadir una taberna: una línea en TABERNAS, con las medidas de su casa. Los asientos valen para más cosas: quien quiera sentar a la gente, que use `sitio`.
import { PUEBLOS } from './pueblo.js'; import { YM } from './puertos.js'; import { mesaDe, cualCoge, jarroEnBandeja, EN_BANDEJA } from './taberna_sitios.js'; export * from './taberna_sitios.js';
// precio, en reales; carga: lo que se sube cada jarro; color de lo que se ve dentro. PROVISIONAL, sin aprobar: precios y cargas
export const BEBIDAS = { cerveza: { n: 'Cerveza', precio: 3, carga: 1, color: '#9a5a12' }, vino: { n: 'Vino', precio: 3, carga: 1, color: '#4a0d16' }, aguardiente: { n: 'Aguardiente de caña', precio: 4, carga: 1.6, color: '#b08a4a' } };
// n, cuántos jarros: uno va en la mano; de dos a seis, en bandeja (valravnx, 2 ene 2027: que se elija). Con seis, uno sale gratis
export const precioDe = (q, n = 1) => BEBIDAS[q].precio * (n === EN_BANDEJA ? n - 1 : n);
// en qué huecos de la bandeja van, repartidos para que no quede coja
export const HUECOS = { 2: [0, 3], 3: [0, 2, 4], 4: [0, 1, 3, 4], 5: [0, 1, 2, 3, 4], 6: [0, 1, 2, 3, 4, 5] };
// lo que dura cada cosa, en segundos: las mismas cifras que el movimiento (mesa.js). SORBOS: los tragos de un jarro
export const DURA_T = { entra: 3.1, sale: 2.9, coge: 1.9, bebe: 3.9, brinda: 6.4, posa: 2.4 }, SORBOS = 4, ESPERA_BRINDIS = 7, DURA_EB = 900, TOPE_EB = 7, PUNTOS = [1.5, 3, 5];
// Lo que pasa por ir bebido (valravnx, 2 ene 2027: «borracho sí que puedas hacer cosas, pero las hagas peor»). No se prohíbe nada. Por grado: sereno, alegre, achispado y borracho. Cifras de Claude, PROVISIONALES
// anda y corre: caídas por metro; faena: veces por segundo que se va al suelo con el trabajo en las manos; trepa: resbalones por metro al pie de la jarcia; cana: cuánto se va el timón; tiro: lo que se tuerce el cañón, en radianes; lanza: el cabo; hipo: frases con hipo
export const TORPE = { anda: [0, 0, 0, .035], corre: [0, 0, .02, .12], faena: [0, 0, .008, .03], trepa: [0, 0, .08, .25], cana: [0, .10, .28, .60], tiro: [0, .006, .02, .05], lanza: [0, .12, .4, .9], hipo: [0, 0, .2, .6], RESBALA: 1.6 };
export const NOMBRE_EB = ['', 'Estás alegre.', 'Estás achispado.', 'Estás borracho.'];
// las tabernas. mesas: x, z, giro, largo y fondo, en medidas de la casa; pide: delante del mostrador; lado: en qué punta se deja la bandeja si hay que elegir
const CASAS_T = [{ p: 0, id: 'A', casa: 'taberna', pide: [-.35, -4.1], suelo: .02, mesas: [[-4.05, -2.05, 0, 1.6, .8], [-4.45, -5.15, Math.PI / 2, 1.7, .82]] }];
export const TABERNAS = CASAS_T.map((q, k) => { const c = PUEBLOS[q.id].CASAS.find(c => c.c === q.casa), co = Math.cos(c.ry), si = Math.sin(c.ry), pt = (a, b) => [c.x + a * co + b * si, c.z - a * si + b * co]; return { ...q, k, c, pt, y: YM + (c.y || 0) + q.suelo, mostrador: pt(...q.pide), mesas: q.mesas.map(([x, z, ry, l, f], m) => { const [X, Z] = pt(x, z), M = mesaDe(X, Z, c.ry + ry, l, f); return { ...M, t: k, m, puntas: [-1, 1].map(s => { const [px, pz] = M.en(s * (l / 2 + .18), 0), [bx, bz] = M.en(s * .27, 0); return { x: px, z: pz, giro: M.ry - s * Math.PI / 2, b: { x: bx, z: bz, giro: M.ry } }; }) }; }) }; });
export const MESAS = TABERNAS.flatMap(t => t.mesas.map(m => ({ ...m, T: t })));   // todas seguidas: por la red va el número
// cuánto le dura lo bebido: del punto al que llegó baja uno cada cinco minutos, y a los quince está sereno
const puntoDe = p => PUNTOS.filter(x => p >= x - 1e-6).length;
export const nivelEb = (eb, h) => !eb ? 0 : Math.max(0, Math.ceil(puntoDe(eb.p) * (1 - (h - eb.t) / DURA_EB) - 1e-9)), cargaEb = (eb, h) => eb ? eb.p * Math.max(0, 1 - (h - eb.t) / DURA_EB) : 0;
const num = Number.isInteger;
export class Bebedores {
  // ---- lo que hace mal quien va bebido. azar: para poder probarlo
  g(j) { return j?.nEb || 0; } azar() { return Math.random(); }
  // un paso de d metros: a veces, al suelo. Con la bandeja en las manos se anda con más cuidado
  tropieza(j, d, corre) { const g = this.g(j), p = TORPE[corre ? 'corre' : 'anda'][g]; if (!p || d < .02 || j.band || this.azar() >= d * p) return false; if (j.ja) { j.ja = null; this.quien(j); } return !!this.m.tumba(j); }
  // el timón se va solo a un lado y a otro, y borracho, de vez en cuando, un volantazo
  cana(j, obj, h) { const g = this.g(j), k = TORPE.cana[g]; if (!k) return obj; const f = [...j.id].reduce((s, c) => s + c.charCodeAt(0), 0), v = (h + f * 3.1) % 13; return Math.max(-1, Math.min(1, obj + k * (Math.sin(h * .52 + f) + .6 * Math.sin(h * 1.13 + f * 2)) / 1.6 + (g > 2 && v < 1.6 ? .7 * Math.sin(v / 1.6 * Math.PI) * (Math.floor((h + f * 3.1) / 13) % 2 ? 1 : -1) : 0))); }
  lanza(j, f, d) { const k = TORPE.lanza[this.g(j)]; return k ? [Math.max(0, Math.min(1, f + (this.azar() - .5) * k * .6)), d + (this.azar() - .5) * k] : [f, d]; }
  tiro(id, q) { const k = TORPE.tiro[this.g(this.m.gente.get(id))]; if (!k) return q; const a = (this.azar() - .5) * 2 * k, c = Math.cos(a), s = Math.sin(a); return [q[0] * c + q[2] * s, q[1] + (this.azar() - .5) * k, q[2] * c - q[0] * s]; }
  // ¿se le va el pie en la jarcia? Solo cerca de cubierta: de más arriba, no
  resbala(j, d, alto) { const p = TORPE.trepa[this.g(j)]; return !!p && alto < TORPE.RESBALA && this.azar() < d * p; }
  hipo(j, t) { if (this.azar() >= TORPE.hipo[this.g(j)]) return t; const p = t.split(' '), i = 1 + Math.floor(this.azar() * p.length); p.splice(i, 0, '¡hip!'); return p.join(' '); }
  constructor(m) { this.m = m; this.me = MESAS.map(() => ({ q: [null, null, null, null], b: null, br: null })); }
  fotoM(k) { const q = this.me[k]; return { tipo: 'taberna', e: 'mesa', k, q: q.q, b: q.b && { que: q.b.que, quedan: q.b.quedan, l: q.b.l }, br: q.br && { de: q.br.de, con: q.br.con } }; }
  // lo que le hace falta a quien entra: las mesas, quién lleva qué y cómo va cada uno
  foto() { return { mesas: this.me.map((_, k) => this.fotoM(k)), gente: [...this.m.gente.values()].filter(j => j.ja || j.band || j.nEb).map(j => this.fotoJ(j)) }; }
  fotoJ(j) { return { tipo: 'taberna', e: 'quien', id: j.id, ja: j.ja || null, band: j.band || null, n: j.nEb || 0 }; }
  mesa(k) { this.m.todos(this.fotoM(k)); } quien(j) { this.m.todos(this.fotoJ(j)); } hace(j, ac, mas = {}) { this.m.todos({ tipo: 'taberna', e: 'ac', id: j.id, ac, ...mas }); }
  // el asiento de alguien, [mesa, sitio], o null. Mientras lo tenga no anda
  sitio(j) { return j?.asm ? [j.asm.k, j.asm.a] : null; } ocupa(j) { return !!j.asm; } manosLibres(j) { if (j.asm || j.band) return false; if (j.ja) { j.ja = null; this.quien(j); } return true; }
  cerca(j, x, z, d) { return Math.hypot(j.x - x, j.z - z) < d; }
  libre(j) { return j.marco && !j.fa && !j.ap && j.carga === null && !(this.m.dados?.sitio(j) >= 0) && !this.m.enDuelo(j) && !this.m.pulsos?.en(j) && !j.abatido && !j.lev && !j.tapa && !j.herido && this.m.hora >= (j.caido || 0) && this.m.hora >= j.pasa; }
  pide(j, m) { const M = this.m, h = M.hora, no = t => M.aviso(j, t), v = m.v;
    if (v === 'levanta') return this.levanta(j);
    if (v === 'pide') { const T = TABERNAS.find(t => j.marco === 'p' + t.p && this.cerca(j, ...t.mostrador, 1.5)); if (!T || !this.libre(j) || j.asm || (M.altoDe(j) ?? YM) > T.y + 1.5) return; const n = m.n ?? 1; if (!Object.hasOwn(BEBIDAS, m.que) || !num(n) || n < 1 || n > EN_BANDEJA) return; if (j.band || j.ja) return no('Ya llevas algo en las manos.'); const c = precioDe(m.que, n); if (j.reales < c) return no('No te llega el dinero.'); j.reales -= c; M.a(j, { tipo: 'bolsa', reales: j.reales }); M.guardaJ(j); if (n > 1) j.band = { que: m.que, quedan: [...HUECOS[n]] }; else j.ja = { que: m.que, q: SORBOS }; return this.quien(j); }
    if (v === 'deja') { const k = m.k, L = MESAS[k], q = this.me[k]; if (!num(k) || !L || ![0, 1].includes(m.l) || !j.band || j.asm || j.marco !== 'p' + L.T.p || !this.cerca(j, L.puntas[m.l].x, L.puntas[m.l].z, .6)) return; if (q.b) return no('En esa mesa ya hay una bandeja.'); q.b = { ...j.band, l: m.l, t: h, listo: h + DURA_T.posa, de: j.id }; j.band = null; j.x = L.puntas[m.l].x; j.z = L.puntas[m.l].z; j.giro = L.puntas[m.l].giro; j.toca = true; j.quieto = h + DURA_T.posa; this.hace(j, 'posa', { k, l: m.l, que: q.b.que, quedan: q.b.quedan }); this.quien(j); return this.mesa(k); }
    if (v === 'sienta') { const { k, a } = m, L = MESAS[k]; if (!num(k) || !L || !num(a) || !L.as[a] || j.asm || j.marco !== 'p' + L.T.p || !this.libre(j) || (M.altoDe(j) ?? YM) > L.T.y + 1.5) return; if (j.band) return no('Deja antes la bandeja en la mesa.'); const A = L.as[a]; if (!this.cerca(j, A.ex, A.ez, .75)) return; if (this.me[k].q[a]) return no('Ese sitio está cogido.'); this.me[k].q[a] = j.id; j.asm = { k, a, t: h, sale: 0 }; Object.assign(j, { x: A.x, z: A.z, giro: A.giro, anim: 'quieto', toca: true, oc: h + DURA_T.entra }); this.hace(j, 'entra', { k, a }); return this.mesa(k); }
    const t = j.asm; if (!t || t.sale || h < (j.oc || 0)) return; const q = this.me[t.k], L = MESAS[t.k];
    if (v === 'coge') { if (j.ja?.q > 0) return; const b = q.b; if (!b || h < b.listo || !b.quedan.length) return; const i = cualCoge(b.quedan, L.puntas[b.l].b, L.as[t.a]); b.quedan = b.quedan.filter(x => x !== i); b.t = h; j.ja = { que: b.que, q: SORBOS }; j.oc = h + DURA_T.coge; this.hace(j, 'coge', { i, l: b.l, que: b.que }); this.quien(j); return this.mesa(t.k); }
    if (v === 'bebe') { if (!(j.ja?.q > 0) || q.br?.con.includes(j.id)) return; this.hace(j, 'bebe', { q: j.ja.q }); this.traga(j); j.oc = h + DURA_T.bebe; return; }
    if (v === 'brinda') { if (!(j.ja?.q > 0)) return; if (q.br) { if (!q.br.con.includes(j.id)) { q.br.con.push(j.id); this.mira(t.k); this.mesa(t.k); } return; } if (!this.pueden(t.k).some(o => o !== j)) return no('No hay nadie más en la mesa con el jarro lleno.'); q.br = { de: j.id, con: [j.id], t: h }; this.mesa(t.k); } }
  pueden(k) { return this.me[k].q.map(i => i && this.m.gente.get(i)).filter(o => o && o.ja?.q > 0 && o.asm && !o.asm.sale); }
  // se choca cuando están todos los que pueden, o al cabo de un rato con los que se hayan apuntado
  mira(k) { const q = this.me[k], h = this.m.hora; if (!q.br) return; const p = this.pueden(k), con = p.filter(o => q.br.con.includes(o.id)); if (!con.some(o => o.id === q.br.de)) { q.br = null; return this.mesa(k); } const listos = con.every(o => h >= (o.oc || 0)); if ((con.length === p.length && con.length > 1 || h > q.br.t + ESPERA_BRINDIS) && listos) { q.br = null; if (con.length > 1) { this.m.todos({ tipo: 'taberna', e: 'brinda', k, con: con.map(o => [o.id, o.asm.a, o.ja.q]) }); for (const o of con) { o.oc = h + DURA_T.brinda; this.traga(o); } } this.mesa(k); } }
  traga(j) { const h = this.m.hora, B = BEBIDAS[j.ja.que]; j.ja = { ...j.ja, q: j.ja.q - 1 }; j.eb = { p: Math.min(TOPE_EB, cargaEb(j.eb, h) + B.carga / SORBOS), t: h }; this.pone(j); this.quien(j); }
  pone(j) { const n = nivelEb(j.eb, this.m.hora); if (!n && j.eb && this.m.hora - j.eb.t > DURA_EB) j.eb = null; if (n === (j.nEb || 0)) return; const sube = n > (j.nEb || 0); j.nEb = n; if (sube) this.m.aviso(j, NOMBRE_EB[n]); else if (!n) this.m.aviso(j, 'Ya se te ha pasado.'); this.quien(j); }
  levanta(j) { const t = j.asm, h = this.m.hora; if (!t || t.sale || h < (j.oc || 0)) return; t.sale = h + DURA_T.sale; if (j.ja && !(j.ja.q > 0)) { j.ja = null; this.quien(j); } this.hace(j, 'sale', { k: t.k, a: t.a }); }
  // fuera del asiento ya, sin esperar: se ha ido, lo han movido o ha caído al agua
  suelta(j) { const t = j.asm; if (!t) return; const q = this.me[t.k]; if (q.q[t.a] === j.id) q.q[t.a] = null; j.asm = null; if (q.br) { q.br.con = q.br.con.filter(i => i !== j.id); if (q.br.de === j.id) q.br = null; } this.mesa(t.k); }
  seVa(j) { this.suelta(j); j.ja = j.band = null; }
  tic() { const h = this.m.hora; for (const j of this.m.gente.values()) { const t = j.asm; if (t) { const L = MESAS[t.k], A = L.as[t.a]; if (j.marco !== 'p' + L.T.p) this.suelta(j); else if (t.sale && h >= t.sale) { Object.assign(j, { x: A.ex, z: A.ez, toca: true, credito: .5, visto: h }); this.suelta(j); } } if (j.eb) this.pone(j); { const p = TORPE.faena[this.g(j)]; if (p && j.fa && j.fa.f !== 'aferrar' && this.azar() < p * .05) this.m.tumba(j); } /* los jarros y la bandeja son de la casa */ if ((j.ja || j.band) && !t) { const T = TABERNAS.find(T => j.marco === 'p' + T.p); if (!T || !this.cerca(j, T.c.x, T.c.z, 9.5)) { j.ja = j.band = null; this.m.aviso(j, 'Los jarros son de la casa: se quedan en la taberna.'); this.quien(j); } } }
    this.me.forEach((q, k) => { if (q.br) this.mira(k); if (q.b && h > q.b.listo && ((!q.b.quedan.length && h > q.b.t + 9) || (!q.q.some(Boolean) && h > q.b.t + 90))) { q.b = null; this.mesa(k); } }); }
}
