// Remendar un roto de la red, sin dibujo. El método es el de verdad: se corta todo lo que cuelga hasta que solo quedan dos nudos con tres hilos, uno arriba, por donde se empieza, y otro abajo, por donde se acaba,
// y se teje con una sola hebra, hilera a hilera: cada malla nueva cuelga del nudo de arriba, al tamaño del mallero, y en la hilera siguiente se anuda en ella. A los demás nudos del borde les faltan dos hilos: por uno se entra y por el otro se sale.
// Un nudo es [x, y] en medias mallas: x, a lo ancho; y, hacia abajo; x + y siempre par. Un hilo va de un nudo a otro de la hilera de abajo.
export const LARGA = 1.95, BIEN = .15, ROTOS = [{ n: 2, h: 1, suelto: 1 }, { n: 2, h: 3, suelto: 2 }, { n: 3, h: 3, suelto: 3 }, { n: 4, h: 3, suelto: 4 }];
export const K = ([x, y]) => x + ',' + y, hilo = (a, b) => a[1] < b[1] ? K(a) + '>' + K(b) : K(b) + '>' + K(a), de = k => k.split('>').map(q => q.split(',').map(Number));
// toda la hebra, de nudo a nudo: n mallas por hilera, h hileras de mallas nuevas, y una última que cierra contra el borde de abajo. esp: del revés, de derecha a izquierda
export function hebra(n, h, esp = false) { const o = [[0, 0]]; let x = 0, d = 1; for (let y = 1; y <= h + 1; y++) { for (let k = 0; k < n; k++) { o.push([x + d, y], [x + 2 * d, y - 1]); x += 2 * d; } o.push([x + d, y]); x += d; d = -d; } return esp ? o.map(([x, y]) => [2 * n - x, y]) : o; }
export class Roto {
  constructor(n, h, azar = Math.random, esp = azar() < .5, suelto = 1) { const H = hebra(n, h, esp); Object.assign(this, { n, h, ancho: [-1, 2 * n + 1], alto: h + 1, avisos: [], fase: 'corta', largo: new Map(), hecho: [], malas: 0, sanos: 0 });
    this.faltan = new Set(); for (let i = 1; i < H.length; i++) this.faltan.add(hilo(H[i - 1], H[i])); this.total = this.faltan.size; this.ini = H[0]; this.fin = H.at(-1); this.en = null; this.nuevos = new Set(); this.hechas = new Set();
    const cu = new Map(); for (const k of this.faltan) for (const q of de(k)) cu.set(K(q), (cu.get(K(q)) || 0) + 1); for (const [k, c] of cu) if (c === 4) this.nuevos.add(k);
    // lo que cuelga: cabos rotos en los nudos del borde, y algún nudo que sigue prendido de un solo hilo
    this.cuelga = []; const borde = []; for (const k of this.faltan) { const [a, b] = de(k); for (const [p, q] of [[a, b], [b, a]]) if (!this.nuevos.has(K(p))) borde.push([p, q]); }
    const baraja = l => { for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(azar() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; }; baraja(borde); const pr = new Set();
    for (const [p, q] of borde) { if (pr.size >= suelto) break; if (!this.nuevos.has(K(q)) || pr.has(K(q)) || [...pr].some(k => { const r = k.split(',').map(Number); return Math.abs(r[0] - q[0]) + Math.abs(r[1] - q[1]) < 3; })) continue; pr.add(K(q)); this.cuelga.push({ q: 'nudo', p, a: q, hilo: hilo(p, q), est: 'pende', l: 1, giro: azar() * 2 - 1 }); }
    const ya = new Set(this.cuelga.map(c => K(c.p) + K(c.a))); let m = Math.round(borde.length * .55); for (const [p, q] of borde) { if (m <= 0) break; if (ya.has(K(p) + K(q))) continue; m--; this.cuelga.push({ q: 'cabo', p, a: q, est: 'pende', l: .34 + .42 * azar(), giro: azar() * 2 - 1 }); } }
  sueltos() { return this.cuelga.filter(c => c.est === 'pende').length; }
  corta(c) { if (c.est !== 'pende') return; c.est = 'cae'; c.t = 0; this.avisos.push({ q: 'corte', c }); if (!this.sueltos()) { this.fase = 'teje'; this.en = this.ini; this.avisos.push({ q: 'teje' }); } }
  falta(a, b) { return this.faltan.has(hilo(a, b)); }
  esNuevo(a) { return this.nuevos.has(K(a)) && !this.hechas.has(K(a)); }   // todavía no hay nudo ni malla de que agarrarse
  // adónde puede ir la hebra: derecha a un nudo que ya está, o dejando colgada una malla nueva y subiendo al nudo siguiente
  salidas() { const o = [], c = this.en; if (this.fase !== 'teje' || !c) return o; for (const [dx, dy] of [[-1, 1], [1, 1], [-1, -1], [1, -1]]) { const a = [c[0] + dx, c[1] + dy]; if (!this.falta(c, a)) continue; if (!this.esNuevo(a)) o.push({ a }); else if (dy > 0) for (const e of [-1, 1]) { const u = [a[0] + e, a[1] - 1]; if (u[0] === c[0] || !this.falta(a, u) || this.esNuevo(u)) continue; o.push({ a: u, malla: a }); } } return o; }
  // pasa la aguja por un nudo. Si deja malla, queda por apretar: l, su largo (1, el de las demás)
  pasa(s) { const c = this.en, h = { de: c, a: s.a, malla: s.malla || null, l: s.malla ? LARGA : 1, hilos: s.malla ? [hilo(c, s.malla), hilo(s.malla, s.a)] : [hilo(c, s.a)] }; for (const k of h.hilos) this.faltan.delete(k); if (h.malla) { this.hechas.add(K(h.malla)); this.largo.set(K(h.malla), h.l); } this.en = s.a; this.hecho.push(h); this.abierta = h.malla ? h : null; this.avisos.push({ q: 'pasa', h }); return h; }
  aprieta(l) { const h = this.abierta; if (h) { h.l = l; this.largo.set(K(h.malla), l); } }
  // se asienta el nudo: la malla se queda como esté
  asienta() { const h = this.abierta; this.abierta = null; if (h) { h.mala = Math.abs(h.l - 1) > BIEN; this.avisos.push({ q: h.mala ? h.l > 1 ? 'floja' : 'prieta' : 'bien', h }); } if (!this.faltan.size) { this.fase = 'fin'; this.avisos.push({ q: 'fin' }); } return h; }
  deshace() { if (this.fase !== 'teje' || !this.hecho.length) return false; const h = this.hecho.pop(); this.abierta = null; for (const k of h.hilos) this.faltan.add(k); if (h.malla) { this.hechas.delete(K(h.malla)); this.largo.delete(K(h.malla)); } this.en = h.de; this.avisos.push({ q: 'deshace', h }); return true; }
  get malas_() { return this.hecho.filter(h => h.mala).length; }
  get calidad() { const m = this.hecho.filter(h => h.malla); return m.length ? m.filter(h => !h.mala).length / m.length : 1; }
}
