// Kinhold 2 — quien ayuda con la carga en cada puerto (lógica pura): Anselmo en Puerto Aldaba e Inés en Cala Garza.
// Lleva la mitad de los bultos del almacén a la bodega, y al llegar, la mitad de la bodega a tierra. A quien empieza le enseña el camino y lo espera.
// Va en las mismas medidas que la gente (marco, x, z) y sale en la foto como uno más, con el id ay0 o ay1.
import { PUERTOS, andaTierra } from './puertos.js'; import { conCuerpo } from './aspecto.js'; import { saca, mete, conAlmacen } from './trabajos.js';
const TIC = .05, NOVATO = 2, girar = a => Math.atan2(Math.sin(a), Math.cos(a));
const AS = [conCuerpo([8, 6, 0, 5, 0, 1, 2, 1, 1, 0, 0], 0, 4, 3, 1, [1, 3, 0, 0, 0, 0, 0, 0]), conCuerpo([7, 1, 1, 4, 5, 4, 1, 1, 2, 0, 0], 1, 2, 0, 0, [0, 0, 0, 0, 0, 0, 4, 5])];
// lo común de quien se mueve solo por el mundo y lleva carga: esta gente y la tripulación de cada barco (flota.js). Hace falta: m (el mundo), n (el barco), p (el puerto)
export class Andante {
  gesto(n) { this.m.todos({ tipo: 'gesto', id: this.id, n }); }
  *para(s, anim = 'quieto') { this.anim = anim; this.toca = true; for (let t = 0; t < s; t += TIC) yield; }
  mira(x, z) { this.quiere = Math.atan2(x - this.x, z - this.z); } *gira() { for (let k = 0; k < 30 && Math.abs(girar(this.quiere - this.giro)) > .05; k++) { this.giro += girar(this.quiere - this.giro) * .22; this.anim = 'quieto'; this.toca = true; yield; } }
  junto() { return this.marco[0] === 'p' && !!PUERTOS[this.p].carro?.some(([x, z, r]) => Math.hypot(this.x - x, this.z - z) < r + .5); }
  // si justo ahí está la carreta, se pasa por el lado que deja libre
  tapado(x, z) { return this.marco[0] === 'p' && !!PUERTOS[this.p].carro?.some(([a, b, r]) => Math.hypot(x - a, z - b) < r + .24); } libre_() { return PUERTOS[this.p].carro[0][0] > .2 ? -1.72 : 1.72; }
  get pasarela() { const A = this.n.A; return [[.9 * A.lado, A.pas]]; }
  // anda por los puntos; con sigue, se para cuando el novato se queda atrás
  *va(pts, v, sigue = false) { let harto = 0, avisa = 0; for (const [k_, [x_, z]] of pts.entries()) { let mal = 0, x = x_; if (this.tapado(x, z)) { if (z > 0) x = this.libre_(); else if (k_ < pts.length - 1) continue; } for (;;) { if (mal === 0 && this.tapado(x, z)) { if (z > 0) x = this.libre_(); else if (k_ < pts.length - 1) break; } const dx = x - this.x, dz = z - this.z, d = Math.hypot(dx, dz); if (d < .12) break;
        const w = sigue ? this.alumno : null; if (w && w.marco === this.marco && w.nivel === this.nivel) { const l = Math.hypot(w.x - this.x, w.z - this.z), va = Math.hypot(w.x - x, w.z - z); if (l > 9 && va > d && harto < 14) { let t = 0; this.mira(w.x, w.z); yield* this.gira(); while (harto < 14 && Math.hypot(w.x - this.x, w.z - this.z) > 5 && w.marco === this.marco) { t += TIC; harto += TIC; if (t > 1.5 && this.m.hora > avisa) { avisa = this.m.hora + 20; this.di('Es por aquí. Ven, que te espero.'); if (this.pz === null) this.gesto('senalar'); } this.anim = 'quieto'; this.toca = true; yield; } continue; } }
        if (this.espera(dx / d, dz / d)) { this.anim = 'quieto'; this.toca = true; yield; continue; } const s = Math.min(d, v * TIC), a = { x: this.x, z: this.z, y: this.m.altoDe(this), nivel: this.nivel }, q = this.marco[0] === 'p' ? andaTierra(PUERTOS[this.p], a, dx / d * s, dz / d * s, true) : this.n.F.anda(a, dx / d * s, dz / d * s); mal = Math.hypot(q.x - this.x, q.z - this.z) < s * .2 ? mal + TIC * (this.junto() ? .2 : 1) : Math.max(0, mal - TIC); if (mal > 1 && !this.tapado(x, z)) { q.x = x; q.z = z; mal = 0; }
        this.x = q.x; this.z = q.z; if (this.marco[0] === 'p') this.alto = { m: this.marco, x: q.x, z: q.z, y: Math.round(q.y * 1000) / 1000 }; else this.nivel = q.nivel; this.giro += girar(Math.atan2(dx, dz) - this.giro) * .35; this.anim = v > 2.4 ? 'correr' : 'andar'; this.toca = true; yield; } } this.anim = 'quieto'; this.toca = true; }
  *cruza(sube) { const n = this.n, A = n.A; yield* this.turno(sube); this.m.todos({ tipo: 'pasa', id: this.id, nave: n.id, sube, carga: this.carga !== null }); Object.assign(this, sube ? { marco: n.id, ...n.F.DENTRO } : { marco: 'p' + this.p, x: .75 * A.lado, z: A.pas }, { nivel: 'cubierta', alto: null, toca: true }); for (let t = 0; t < 3.4; t += TIC) yield; }
  get alumno() { return null; } di() {}
  // que no se pisen: si delante, y hacia el mismo lado, va otro muy cerca, se le deja ir
  espera(ux, uz) { this.rumbo = [ux, uz]; if ((this.harto = this.harto || 0) > 4) { this.harto -= TIC * 2; if (this.harto < 2) this.harto = 0; else return false; } for (const o of [...this.m.tr, ...this.m.ay]) { if (o === this || o.marco !== this.marco || (o.marco[0] !== 'p' && o.nivel !== this.nivel)) continue; const x = o.x - this.x, z = o.z - this.z, d = Math.hypot(x, z); if (d > .95) continue; const r = o.rumbo || [0, 0], mismo = o.anim === 'quieto' || r[0] * ux + r[1] * uz > .2; if (!mismo) continue; if (d < .12 ? o.id < this.id : (x * ux + z * uz) / d > .5) { this.harto += TIC; return true; } } this.harto = Math.max(0, this.harto - TIC * .5); return false; }
  // la pasarela es estrecha: en fila hacia el mismo lado, y de uno en uno si se cruzan
  *turno(sube) { const n = this.n; for (let t = 0; t < 12 && n.cruza_ && this.m.hora < n.cruza_.h + (n.cruza_.sube === sube ? 2.2 : 3.6); t += TIC) { this.anim = 'quieto'; this.toca = true; yield; } n.cruza_ = { h: this.m.hora, sube }; }
}
export class Ayudante extends Andante {
  constructor(m, p) { super(); const s = PUERTOS[p].ayudante; Object.assign(this, { m, p, id: 'ay' + p, nombre: s.nombre, as: AS[p], envia: () => {}, gorro: 0, carga: null, pz: null, n: null, hace: null, t: 0, cerca: null }); this.casa(); }
  casa() { const s = PUERTOS[this.p].ayudante; Object.assign(this, { marco: 'p' + this.p, x: s.x, z: s.z, nivel: 'cubierta', giro: s.giro, anim: 'quieto', alto: null, toca: true }); }
  di(t) { for (const i of this.n?.cuadrilla || []) { const j = this.m.gente.get(i); if (j?.envia && this.m.lugar(j) === 'p' + this.p) this.m.a(j, { tipo: 'dice', q: this.nombre, t }); } }
  // el primero de la cuadrilla que casi no ha trabajado y está por aquí
  get alumno() { for (const i of this.n.cuadrilla) { const j = this.m.gente.get(i); if (j?.envia && (j.viajes || 0) < NOVATO && (j.marco === 'p' + this.p || j.marco === this.n.id)) return j; } return null; }
  quedan(n, cual) { const e = n.encargo; return cual === 'sube' ? e.muelle > 0 && (e.ay || 0) < this.tope(n) : e.bodega > 0 && (e.ad || 0) < this.tope(n); }
  // en los barcos con su gente, lleva uno y enseña el camino; lo demás es cosa de ellos
  tope(n) { return n.flota ? 1 : Math.floor(n.encargo.n / 2); }
  firme(n) { return n.fase === 'amarrado' && n.amarras.proa && n.amarras.popa; }
  // qué le toca con ese cúter: subir carga, bajarla o nada
  toca_(n) { const e = n.encargo; if (!n.trabajo || !conAlmacen(n.trabajo) || !e || n.sola || !n.cuadrilla.size || n.puerto !== this.p) return null; if (n.flota && ![...n.cuadrilla].some(i => { const j = this.m.gente.get(i); return j?.envia && (j.viajes || 0) < NOVATO && (j.marco === 'p' + this.p || j.marco === n.id); })) return null; return e.de === this.p && this.m.enPuerto(n) ? 'sube' : e.a === this.p && this.firme(n) ? 'baja' : null; }
  vale() { const n = this.n; return this.m.naves.get(n.id) === n && this.toca_(n) === this.cual && (this.marco !== n.id || this.firme(n)); }
  tic() {
    if (!this.hace) { if (this.m.n % 10) return; for (const n of this.m.naves.values()) { const c = this.toca_(n); if (c && this.quedan(n, c)) { this.n = n; this.cual = c; this.hace = c === 'sube' ? this.subir() : this.bajar(); break; } } if (!this.hace) return; }
    if (this.n && !this.vale()) this.corta(); if (this.hace.next().done) { this.hace = null; this.n = null; this.anim = 'quieto'; this.toca = true; } }
  // el trabajo se ha acabado o ha cambiado: lo que lleve vuelve a su sitio, y si estaba a bordo, a tierra
  corta() { const n = this.n, e = n.encargo; if (this.pz !== null && e && this.m.naves.get(n.id) === n) { mete(e, this.cual === 'sube' ? 'muelle' : 'bodega', this.pz); const k = this.cual === 'sube' ? 'ay' : 'ad'; e[k] = Math.max(0, (e[k] || 1) - 1); this.m.cambio(n); } this.pz = this.carga = null; if (this.marco !== 'p' + this.p) { const A = n.A; Object.assign(this, { marco: 'p' + this.p, x: .75 * A.lado, z: A.pas, nivel: 'cubierta', alto: null }); } this.n = null; this.hace = this.aCasa(); this.toca = true; }
  *aCasa() { yield* this.va(this.ir('casa'), 1.9); const s = PUERTOS[this.p].ayudante; this.quiere = s.giro; yield* this.gira(); }
  // la ruta del puerto va del montón a la punta del muelle; su sitio cuelga de uno de sus puntos. Se entra en ella por el punto más cercano
  ir(fin) { const P = PUERTOS[this.p], R = P.ruta, h = P.ayudante; let k = 0, m = 1e9; R.forEach((q, i) => { const d = Math.hypot(q[0] - this.x, q[1] - this.z); if (d < m) { m = d; k = i; } }); const a = fin === 'casa' ? h.en : fin === 'monton' ? 0 : R.length - 1; if (Math.hypot(h.x - this.x, h.z - this.z) < 1) k = h.en; const l = k <= a ? R.slice(k, a + 1) : R.slice(a, k + 1).reverse(); return fin === 'casa' ? [...l, [h.x, h.z]] : fin === 'monton' ? [...l.slice(0, -1), this.n.pila.ante] : l; }
  coge(de, k) { const e = this.n.encargo; this.pz = saca(e, de); if (this.pz === null) return false; e[k] = (e[k] || 0) + 1; this.carga = this.n.id; if (de === 'bodega') this.n.trinca = 0; this.m.cambio(this.n); this.toca = true; return true; }
  *subir() { const n = this.n, e = n.encargo, P = PUERTOS[this.p]; let nuevo = !!this.alumno, otra = false; if (nuevo) { const w = this.alumno; this.mira(w.x, w.z); yield* this.gira(); this.gesto('saludar'); this.di(`Buenas. Soy ${this.nombre}, y llevo la carga de este puerto. Ven conmigo y te enseño por dónde va.`); yield* this.para(2.6); } else this.di('La carga ya está preparada. Vamos, que os echo una mano.');
    // hasta el montón
    yield* this.va(this.ir('monton'), nuevo ? 1.75 : 3, nuevo);
    while (this.quedan(n, 'sube')) { if (otra) yield* this.va(this.ir('monton'), 3.1); this.mira(n.pila.x, n.pila.z); yield* this.gira();
      if (nuevo && !otra) { const w = this.alumno; if (w && w.carga === null && e.muelle > 1) { this.di('Esto es lo que va en el viaje. Coge uno tú, que yo llevo otro.'); this.gesto('senalar'); for (let t = 0; t < 30 && this.alumno && this.alumno.carga === null && e.muelle > 1; t += TIC) yield; } }
      yield* this.para(.5); if (!this.coge('muelle', 'ay')) break; yield* this.para(.4); if (nuevo && !otra) this.di('Con las dos manos, así. Ahora al muelle, detrás de mí.');
      yield* this.va(this.ir('muelle'), 1.75, nuevo && !otra); if (!this.firme(n)) { this.di('El barco todavía está entrando. Esperamos aquí.'); this.mira(n.A.x, this.z + 4); yield* this.gira(); while (!this.firme(n)) { this.anim = 'quieto'; yield; } }
      yield* this.va(this.pasarela, 1.75); yield* this.cruza(true); if (nuevo && !otra) this.di('La bodega está abajo. Por la escalera del centro, viniendo desde popa.'); yield* this.va(n.F.A_BODEGA, 1.35); mete(e, 'bodega', this.pz); if (!e.ya.includes(this.pz)) e.ya += this.pz; this.pz = this.carga = null; n.trinca = 0; this.m.cambio(n); this.toca = true; if (nuevo && !otra) this.di('Aquí se deja, junto a los demás. Yo voy a por más; ya sabes el camino.');
      yield* this.va([...n.F.A_BODEGA].reverse(), 1.75); yield* this.cruza(false); otra = true; }
    this.di(e.muelle ? 'Lo mío ya está a bordo. Lo que queda en tierra es vuestro.' : 'Todo a bordo. No os olvidéis de trincarlo, y buen viento.'); yield* this.aCasa(); }
  *bajar() { const n = this.n, e = n.encargo, nuevo = !!this.alumno; let primera = true; yield* this.va([...this.ir('muelle'), ...this.pasarela], 3); this.di(nuevo ? `Bienvenidos a ${PUERTOS[this.p].nombre}. Ahora, al revés: de la bodega a tierra. Os ayudo con la mitad.` : 'Bienvenidos. Os ayudo a descargar.');
    while (this.quedan(n, 'baja')) { yield* this.cruza(true); yield* this.va(n.F.A_BODEGA, 1.6); if (!this.coge('bodega', 'ad')) { yield* this.va([...n.F.A_BODEGA].reverse(), 1.75); yield* this.cruza(false); break; } yield* this.para(.4); yield* this.va([...n.F.A_BODEGA].reverse(), 1.35); yield* this.cruza(false); if (nuevo && primera) this.di(this.p ? 'Va al almacén, nada más entrar, a la izquierda. Sígueme.' : 'Va al almacén, nada más entrar, a la derecha. Sígueme.'); yield* this.va(this.ir('monton'), 1.75, nuevo && primera); primera = false;
      this.mira(n.pila.x, n.pila.z); yield* this.gira(); const z = this.pz; this.pz = this.carga = null; this.toca = true; mete(e, 'entregados', z); this.m.cambio(n); if (e.entregados >= e.n) { this.m.paga(n); this.n = null; yield* this.aCasa(); return; } yield* this.para(.4); if (this.quedan(n, 'baja')) yield* this.va([...this.ir('muelle'), ...this.pasarela], 3.1); }
    yield* this.aCasa(); }
}
