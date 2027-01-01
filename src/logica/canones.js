// Kinhold 2 — cargar un cañón a mano (lógica pura). PRUEBA: solo la usa la página «Cargar el cañón».
// Nadie dice qué va después: cada cosa se puede hacer si se tiene en la mano y se está en su sitio, y el cañón responde según lo que lleve dentro.
export const MAX_POLVORA = 4, DURA = 600, AVISA = 420, CABE = 8;         // libras; segundos que aguanta la carga; cuándo empieza a notarse; saquitos en la caja
export const ALCANCE = [0, 110, 190, 270, 350];                          // metros con 1, 2, 3 y 4 saquitos, bien cargado
export const RETIRA = .62;                                               // lo que recula
// lo largo que ocupa cada cosa en el ánima, en metros, y dónde acaba el ánima (desde el centro del montaje)
export const LARGO = { p: .105, t: .055, b: .09 }, FONDO = -.42, BOCA = .705;
export const HERRAMIENTAS = ['lanada', 'atacador', 'sacatrapos'];
export class Canon {
  constructor(id, lado, x, z) { this.id = id; this.lado = lado; this.x = x; this.z = z; this.dentro = true; this.sucio = true; this.q = []; this.ata = 0; this.cebado = false; this.tP = null; }
  get polvora() { return this.q.filter(k => k === 'p').length; }
  get vacio() { return !this.q.length; }
  edad(h) { return this.tP === null ? 0 : h - this.tP; }
  humeda(h) { return this.edad(h) >= DURA; }
  // hasta dónde llega lo que hay, desde el fondo; lo que no está atacado queda flojo, más cerca de la boca
  sitios() { let y = FONDO; return this.q.map((k, i) => { const suelto = i >= this.ata ? .10 + .03 * (i - this.ata) : 0, a = y + suelto; y += LARGO[k]; return { k, y: a + LARGO[k] / 2, suelto: i >= this.ata }; }); }
  get tope() { const s = this.sitios(); return s.length ? s.at(-1).y + LARGO[s.at(-1).k] / 2 : FONDO; }
  get firme() { return FONDO + this.q.reduce((s, k) => s + LARGO[k], 0); }   // donde se queda todo al atacarlo
  // qué pasaría al dar fuego: pólvora al fondo, y encima la bala
  juzga(h) { const n = this.polvora, ib = this.q.indexOf('b'); if (!this.cebado) return { r: 'nada' }; if (!n) return { r: 'cebo', falta: 'polvora' }; if (this.humeda(h)) return { r: 'cebo', falta: 'humeda' }; if (this.q[0] !== 'p') return { r: 'cebo', falta: 'orden' }; if (ib < 0) return { r: 'salva', n };
    const bien = this.q.slice(0, ib).filter(k => k === 'p').length; let k = 1; if (!this.q.slice(0, ib).includes('t')) k *= .75; if (this.ata < this.q.length) k *= .6; return { r: 'tiro', n: bien, k, d: ALCANCE[bien] * k, balas: this.q.filter(q => q === 'b').length }; }
}
export class Bateria {
  // sitios: [{ lado, x, z }]
  constructor(sitios) { this.c = sitios.map((s, i) => new Canon(i, s.lado, s.x, s.z)); this.balas = sitios.map(() => 6); this.tacos = sitios.map(() => 12); this.sitioDe = sitios.map(() => ({ lanada: true, atacador: true, sacatrapos: true })); this.cajas = [0, 1].map(() => ({ n: 0, en: 'panol', x: 0, z: 0 })); this.caja = this.cajas[0]; this.alm = { n: 40 }; this.mano = null; this.disparos = []; }
  get panol() { return this.alm.n; } set panol(v) { this.alm.n = v; }
  // las mismas cosas, con otras manos: para cada persona más que trabaje en los cañones
  otra() { const b = Object.create(this); b.mano = null; b.caja = this.cajas[1]; return b; }
  get libre() { return this.mano === null; }
  // ---- recoger y dejar
  coge(k, i = 0) {
    const m = this.mano;
    if (HERRAMIENTAS.includes(k)) { if (m || !this.sitioDe[i][k]) return null; this.sitioDe[i][k] = false; this.mano = { k, de: i, mojada: false }; return { ok: 1 }; }
    if (k === 'bala') { if (m || !this.balas[i]) return null; this.balas[i]--; this.mano = { k, de: i }; return { ok: 1 }; }
    if (k === 'taco') { if (m || !this.tacos[i]) return null; this.tacos[i]--; this.mano = { k, de: i }; return { ok: 1 }; }
    if (k === 'saquito') { if (this.caja.en !== 'cubierta' || !this.caja.n || (m && (m.k !== 'saquito' || m.n >= MAX_POLVORA))) return null; this.caja.n--; if (m) m.n++; else this.mano = { k, n: 1 }; return { ok: 1 }; }
    if (k === 'caja') { if (m || this.caja.en === 'mano') return null; if (this.caja.en === 'panol') { const n = Math.min(CABE - this.caja.n, this.panol); this.panol -= n; this.caja.n += n; } this.caja.en = 'mano'; this.mano = { k }; return { ok: 1 }; }
    return null; }
  // i: junto a qué cañón; x, z: dónde se pone la caja; panol: está delante del pañol
  deja(i = 0, x = 0, z = 0, panol = false) {
    const m = this.mano; if (!m) return null;
    if (HERRAMIENTAS.includes(m.k)) { this.sitioDe[m.de][m.k] = true; }
    else if (m.k === 'bala') this.balas[i]++; else if (m.k === 'taco') this.tacos[i]++;
    else if (m.k === 'saquito') { if (this.caja.en !== 'cubierta') return null; if (--m.n > 0) { this.caja.n++; return { ok: 1 }; } this.caja.n++; }
    else if (m.k === 'caja') { this.caja.en = panol ? 'panol' : 'cubierta'; this.caja.x = x; this.caja.z = z; }
    this.mano = null; return { ok: 1 }; }
  moja() { if (this.mano?.k !== 'lanada') return null; this.mano.mojada = true; return { ok: 1 }; }
  // ---- en la boca del cañón
  mete(i, h) {
    const c = this.c[i], m = this.mano; if (!m || !c.dentro) return null;
    if (m.k === 'saquito') {
      if (c.polvora >= MAX_POLVORA) return { no: 'max' };
      if (c.sucio) { this.mano = m.n > 1 ? { ...m, n: m.n - 1 } : null; return { ok: 1, ev: 'fogonazo' }; }
      c.q.push('p'); if (c.tP === null) c.tP = h; if (--m.n <= 0) this.mano = null; return { ok: 1, ev: 'polvora' }; }
    if (m.k === 'bala' || m.k === 'taco') { const k = m.k === 'bala' ? 'b' : 't'; if (c.firme + LARGO[k] > BOCA - .12) return { no: 'lleno' }; c.q.push(k); this.mano = null; return { ok: 1, ev: m.k }; }
    return null; }
  // la lanada, hasta el fondo y fuera. Seca no apaga nada; con carga dentro, no pasa
  limpia(i) { const c = this.c[i], m = this.mano; if (m?.k !== 'lanada' || !c.dentro) return null; if (!c.vacio) return { no: 'cargado' }; if (!m.mojada) return { no: 'seca' }; c.sucio = false; m.mojada = false; return { ok: 1, ev: 'limpio' }; }
  ataca(i) { const c = this.c[i]; if (this.mano?.k !== 'atacador' || !c.dentro) return null; if (c.vacio) return { no: 'vacio' }; c.ata = c.q.length; return { ok: 1, ev: 'atacado' }; }
  // el sacatrapos lo saca todo: la bala vuelve a su sitio; la pólvora y los tacos se tiran, y el ánima queda sucia
  saca(i) { const c = this.c[i]; if (this.mano?.k !== 'sacatrapos' || !c.dentro) return null; if (c.vacio) return { no: 'vacio' }; const b = c.q.filter(k => k === 'b').length, p = c.polvora; this.balas[i] += b; Object.assign(c, { q: [], ata: 0, cebado: false, tP: null, sucio: true }); return { ok: 1, ev: 'sacado', balas: b, polvora: p }; }
  // ---- detrás del cañón
  asoma(i) { const c = this.c[i]; if (!c.dentro || this.mano) return null; c.dentro = false; const u = c.q.at(-1); if (u === 'b' || (c.q.includes('b') && c.ata < c.q.length && u !== 't')) { while (c.q.at(-1) === 'b') c.q.pop(); c.ata = Math.min(c.ata, c.q.length); return { ok: 1, ev: 'rueda' }; } return { ok: 1, ev: 'fuera' }; }
  recoge(i) { const c = this.c[i]; if (c.dentro || this.mano) return null; c.dentro = true; c.cebado = false; return { ok: 1, ev: 'dentro' }; }
  ceba(i) { const c = this.c[i]; if (c.dentro || c.cebado || this.mano) return null; c.cebado = true; return { ok: 1, ev: 'cebado' }; }
  // escora: cuánto mira hacia arriba esa banda, en radianes
  fuego(i, h, escora = 0) { const c = this.c[i]; if (c.dentro || this.mano) return null; const j = c.juzga(h); if (j.r === 'nada') return null; c.cebado = false; if (j.r === 'cebo') return { ok: 1, ev: 'cebo', falta: j.falta }; Object.assign(c, { q: [], ata: 0, tP: null, sucio: true, dentro: true }); if (j.r === 'salva') return { ok: 1, ev: 'salva', n: j.n }; const d = Math.max(25, j.d * (1 + Math.max(-.5, Math.min(.6, escora * 2.4)))); this.disparos.push(d); return { ok: 1, ev: 'tiro', d, n: j.n, k: j.k, balas: j.balas }; }
  adelanta(s) { for (const c of this.c) if (c.tP !== null) c.tP -= s; }
}
