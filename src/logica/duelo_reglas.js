// Kinhold 2 — las reglas del duelo (lógica pura, a pasos fijos y sin azar): las mismas para el servidor, que manda, y para el navegador, que se adelanta
// para que tus mandos respondan al momento. Las cifras se midieron con miles de asaltos entre máquinas (pruebas/prueba_duelo.mjs).
// Medidas del tablado: x, desde su eje; z, la del puerto. El rival siempre a pasos de 1/60 s.
// Tres botones. Atacar: toque, tajo rápido; mantener, tajo fuerte al soltar. Guardia: mientras se mantiene. Estocada (en el código, «empuja»): echa atrás, y si no hay guardia, hiere.
// El rápido se adelanta al fuerte y a la estocada; la guardia para el rápido y deja vendido a quien lo da; el fuerte y la estocada rompen la guardia.
// Un fuerte a medio cargar se puede cambiar por guardia o por estocada: ese es el amago.
export const DT = 1 / 60;
export const R = { vida: 8, asaltos: 3, x: 2.12, z0: 1.0, z1: 12.0, radio: .25, junto: 1.12, postes: [[1.90, 11.78, .13], [-1.90, 11.78, .13]],
  va: { adelante: 1.38, atras: 1.15, lado: 1.02, guardia: .55, carga: .18 },
  rapido: { golpe: .30, fin: .62, sigue: .57, llega: 1.80, paso: .55, da: 1, gasta: 15 },
  mantener: .17, fuerte: { minimo: .46, maximo: 1.25, golpe: .20, fin: .62, llega: 2.00, paso: .95, da: 2, gasta: 26 },
  empujon: { golpe: .46, fin: .86, llega: 1.70, paso: .60, atras: .30, da: 1, gasta: 26, mueve: 1.15, mueveG: 1.75, borde: .42 },
  sube: .03, para: 9, parado: 8, rebote: .52, tocado: .28, empujado: .40, roto: .72, borde: .24, choque: .30, aliento: 100, recobra: 26, recobraG: 7, espera: .40, falta: 30, memoria: .20 };
// dónde empieza cada uno, y lo que se para el tiempo cuando el acero da en algo (s): sin esa pausa el golpe no pesa
export const MARCAS = [8.4, 4.8], HIELO = { para: .05, choque: .07, toca: .055, tocaF: .10, rota: .09, patada: .07, agua: .12, cae: .12 };
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), vuelta = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
export const nadie = () => ({ lado: 0, frente: 0, a: false, g: false, e: false });   // lado: derecha +; frente: hacia el rival +
const uno = (x, z, giro) => ({ x, z, giro, est: 'libre', t: 0, vida: R.vida, al: R.aliento, sin: false, calma: 0, n: 0, vx: 0, vz: 0, vl: 0, vf: 0, dio: false, quiere: null, tq: 0, antes: nadie(), cayo: 0, dur: 0, alto: 0, suelta: false });
// la liza: medio ancho, los dos extremos, los postes, si al salirse hay agua, y las marcas. La del tablado; otros sitios traen la suya
export const LIZA = { x: R.x, z0: R.z0, z1: R.z1, postes: R.postes, agua: true, marcas: MARCAS };
export class Pelea {
  // margen: por la red, lo que hace el otro se ve un poco tarde; el tajo rápido se arma ese poco más despacio, para los dos, y así se puede parar
  constructor(margen = 0, L = LIZA) { this.margen = margen; this.L = L; this.gana = [0, 0]; this.asalto(); }
  get rap() { const m = this.margen, r = R.rapido; return m ? { ...r, golpe: r.golpe + m, fin: r.fin + m, sigue: r.sigue + m } : r; }
  asalto() { this.p = [uno(0, this.L.marcas[0], Math.PI), uno(0, this.L.marcas[1], 0)]; this.t = 0; this.fase = 'listos'; this.tf = 0; this.ev = []; this.quien = -1; this.hielo = 0; }
  // m: los mandos de los dos. Devuelve lo que ha pasado en este paso
  paso(m, dt = DT) {
    this.ev = []; const P = this.p;
    if (this.hielo > 0) { this.hielo -= dt; P.forEach((p, i) => { for (const k of ['a', 'g', 'e']) if (m[i][k] && !p.antes[k]) p[k + '_'] = true; }); return this.ev; }   // lo que se apriete en la pausa no se pierde
    this.t += dt; this.tf += dt;
    if (this.fase === 'listos' && this.tf > 1.6) { this.fase = 'pelea'; this.tf = 0; this.pasa('ya'); }
    const vale = this.fase === 'pelea';
    for (const i of [0, 1]) { const p = P[i], q = vale ? { ...m[i] } : nadie(); for (const k of ['a', 'g', 'e']) if (p[k + '_']) { q[k] ||= vale; p[k + '_'] = false; } this.manda(i, q, dt); }
    for (const i of [0, 1]) this.mueve(i, dt);
    if (vale && !this.adivina) this.golpes();
    this.separa();
    if (vale && !this.adivina) { const [a, b] = P, ka = a.est === 'agua' || a.est === 'cae', kb = b.est === 'agua' || b.est === 'cae'; if (ka || kb) { this.fase = 'fin'; this.tf = 0; this.quien = ka && kb ? -1 : ka ? 1 : 0; if (this.quien >= 0) this.gana[this.quien]++; this.pasa('fin', this.quien); } }
    return this.ev;
  }
  pasa(q, i, j) { this.ev.push([q, i, j]); const h = HIELO[j === 'fuerte' && q === 'toca' ? 'tocaF' : q]; if (h) this.hielo = Math.max(this.hielo, h); }
  pon(p, est, dur = 0) { p.est = est; p.t = 0; p.dur = dur; p.dio = false; }
  gasta(p, k) { p.al = Math.max(0, p.al - k); p.calma = R.espera; if (p.al <= 0) p.sin = true; }
  puede(p) { return !p.sin && p.al > 0; }
  get final() { return Math.max(...this.gana) >= R.asaltos; }
  manda(i, m, dt) {
    const p = this.p[i], o = this.p[1 - i], q = p.antes; p.t += dt; p.tq -= dt;
    if (m.a && !q.a) { p.quiere = 'a'; p.tq = R.memoria; p.suelta = false; } if (!m.a && q.a) p.suelta = true; if (m.e && !q.e) { p.quiere = 'e'; p.tq = R.memoria; } if (p.tq <= 0 && !(p.quiere === 'a' && m.a)) p.quiere = null;   // si se sigue apretando, el golpe sale en cuanto se puede
    if (p.calma > 0) p.calma -= dt; else p.al = Math.min(R.aliento, p.al + (p.est === 'para' ? R.recobraG : R.recobra) * dt); if (p.sin && p.al >= R.falta) p.sin = false;
    if (m.g && !q.g) p.gn = true;
    const E = p.est, libre = E === 'libre' || E === 'para', d = Math.hypot(o.x - p.x, o.z - p.z);
    const empuja = () => { p.quiere = null; if (!this.puede(p)) return this.pasa('sin', i); this.pon(p, 'empuja'); this.gasta(p, R.empujon.gasta); this.pasa('empuja', i); };
    const ataca = n => { p.quiere = null; if (!this.puede(p)) return this.pasa('sin', i); this.pon(p, 'prepara'); p.n = n; p.gn = false; };
    if (libre) {
      if (p.quiere === 'e') empuja(); else if (p.quiere === 'a') ataca(0); else if (m.g && !p.sin && E === 'libre') { this.pon(p, 'para'); } else if (!m.g && E === 'para') this.pon(p, 'libre'); else if (p.sin && E === 'para') this.pon(p, 'libre');
    } else if (E === 'prepara') {   // aún no se sabe si es toque o mantener
      if (p.suelta || !m.a) { const t = p.t; this.pon(p, 'rapido'); p.t = Math.min(t, this.rap.golpe - .04); this.gasta(p, R.rapido.gasta); this.pasa('rapido', i, p.n); } else if (p.t >= R.mantener) { const t = p.t; this.pon(p, 'carga'); p.t = t; this.pasa('carga', i); }
    } else if (E === 'carga') {
      if (p.quiere === 'e') empuja(); else if (m.g && p.gn) { this.pon(p, 'para'); this.pasa('amaga', i); } else if ((!m.a && p.t >= R.fuerte.minimo) || p.t >= R.fuerte.maximo) { this.pon(p, 'fuerte'); this.gasta(p, R.fuerte.gasta); this.pasa('fuerte', i); }
    } else if (E === 'rapido') { if (p.t >= this.rap.sigue && p.quiere === 'a' && p.n < 2) ataca(p.n + 1); else if (p.t >= this.rap.sigue && m.g && !p.sin) this.pon(p, 'para'); else if (p.t >= this.rap.fin) this.pon(p, 'libre');
    } else if (E === 'fuerte') { if (p.t >= R.fuerte.fin) this.pon(p, 'libre'); } else if (E === 'empuja') { if (p.t >= R.empujon.fin) this.pon(p, 'libre'); }
    else if (p.dur && p.t >= p.dur) this.pon(p, 'libre');
    // encararse: siempre al rival, menos en pleno golpe o en el suelo
    if (!['agua', 'cae'].includes(p.est)) { const w = Math.atan2(o.x - p.x, o.z - p.z), k = ['rapido', 'fuerte', 'empuja'].includes(p.est) ? 3 : 10; p.giro = vuelta(p.giro + lim(vuelta(w - p.giro), -k * dt, k * dt)); }
    // andar
    let l = lim(m.lado, -1, 1), f = lim(m.frente, -1, 1); const n = Math.hypot(l, f); if (n > 1) { l /= n; f /= n; } let k = 0;
    if (p.est === 'libre' || p.est === 'prepara') k = p.sin ? .75 : 1; else if (p.est === 'para') k = R.va.guardia; else if (p.est === 'carga') k = R.va.carga; else if (p.est === 'borde') { k = 1.3; f = 0; }   // tambaleando en el filo aún se puede uno escurrir de lado
    let vl = l * R.va.lado * k, vf = f * (f > 0 ? R.va.adelante : R.va.atras) * k; if (vf > 0 && d < R.junto + .12) vf = 0; const s = Math.min(1, dt * 14); p.vl += (vl - p.vl) * s; p.vf += (vf - p.vf) * s; if (p.est === 'agua' || p.est === 'cae') p.vl = p.vf = 0;
    // el paso que acompaña al golpe: solo lo que falta para llegar
    let av = 0; const G = { rapido: this.rap, fuerte: R.fuerte, empuja: R.empujon }[p.est]; if (G && p.t < G.golpe) av = Math.max(p.est === 'empuja' ? -R.empujon.atras / G.golpe : 0, Math.min(G.paso / G.golpe, (d - (p.est === 'empuja' ? 1.60 : 1.46)) / (G.golpe - p.t + dt)));
    const c = Math.cos(p.giro), S = Math.sin(p.giro), F = p.vf + av; p.dx = (S * F - c * p.vl) * dt; p.dz = (c * F + S * p.vl) * dt; p.antes = { ...m };
  }
  mueve(i, dt) {
    const p = this.p[i]; if (p.est === 'agua') { p.x += p.vx * dt; p.z += p.vz * dt; p.cayo += dt; if (p.cayo > .5) { const f = Math.exp(-dt * 5); p.vx *= f; p.vz *= f; } return; }
    const r = Math.exp(-dt * 7); p.x += p.dx + p.vx * dt; p.z += p.dz + p.vz * dt; p.vx *= r; p.vz *= r; this.sitio(i);
  }
  sitio(i) {
    const p = this.p[i], L = this.L; for (const [x, z, r] of L.postes) { const u = p.x - x, v = p.z - z, q = Math.hypot(u, v), m = r + R.radio; if (q < m && q > 1e-5) { p.x = x + u / q * m; p.z = z + v / q * m; } }
    const X = Math.max(-L.x, Math.min(L.x, p.x)), Z = lim(p.z, L.z0, L.z1); if (L.agua && p.empujado && (Math.abs(p.x) > L.x || p.z > L.z1)) {   // al filo: tambalea, aún no cae
      if (Math.hypot(p.vx, p.vz) > .5 && p.est !== 'cae') { this.pon(p, 'borde', R.borde); p.vx = p.vz = 0; this.pasa('borde', i); } p.empujado = false; }
    if (X !== p.x) { p.x = X; p.vx = 0; } if (Z !== p.z) { p.z = Z; p.vz = 0; } if (Math.hypot(p.vx, p.vz) < .3) p.empujado = false;
  }
  separa() { const [a, b] = this.p; if ([a, b].some(p => p.est === 'agua' || p.est === 'cae')) return; const u = b.x - a.x, v = b.z - a.z, q = Math.hypot(u, v) || 1e-4, f = R.junto - q; if (f > 0) { const x = u / q * f / 2, z = v / q * f / 2; a.x -= x; a.z -= z; b.x += x; b.z += z; this.sitio(0); this.sitio(1); } }
  filo(p, ux, uz) { const L = this.L; return Math.min(ux > .15 ? (L.x - p.x) / ux : ux < -.15 ? (-L.x - p.x) / ux : 99, uz > .15 ? (L.z1 - p.z) / uz : uz < -.15 && !L.agua ? (L.z0 - p.z) / uz : 99); }   // metros hasta el filo en esa dirección
  golpes() {
    const G = { rapido: this.rap, fuerte: R.fuerte, empuja: R.empujon }, toca = [0, 1].map(i => { const p = this.p[i], g = G[p.est]; if (!g || p.dio || p.t < g.golpe) return null; p.dio = true; const o = this.p[1 - i], d = Math.hypot(o.x - p.x, o.z - p.z), a = Math.abs(vuelta(Math.atan2(o.x - p.x, o.z - p.z) - p.giro)); return d <= g.llega && a < .9 ? p.est : (this.pasa('aire', i, p.est), null); });
    // los dos a la vez: los aceros chocan, y nadie se lleva nada
    const cerca = i => toca[i] === 'rapido' && this.p[1 - i].est === 'rapido' && Math.abs(this.p[1 - i].t - this.rap.golpe) < .045; if ((toca[0] === 'rapido' && toca[1] === 'rapido') || cerca(0) || cerca(1)) { for (const p of this.p) { this.pon(p, 'rebota', R.choque); p.dio = true; } this.lanza(0, 1, .5); this.lanza(1, 0, .5); this.pasa('choque'); return; }
    if (toca[0] === 'fuerte' && toca[1] === 'fuerte') { for (const p of this.p) this.pon(p, 'rebota', R.choque + .15); this.lanza(0, 1, .8); this.lanza(1, 0, .8); this.pasa('choque'); return; }
    const va = { rapido: 0, fuerte: 1, empuja: 2 }, orden = [0, 1].filter(i => toca[i]).sort((a, b) => va[toca[a]] - va[toca[b]]), igual = toca[0] === toca[1];
    for (const i of orden) if (igual || this.p[i].est === toca[i]) this.da(i, toca[i]);   // en el mismo instante, el rápido va antes
  }
  lanza(i, j, m) { const a = this.p[i], b = this.p[j], u = b.x - a.x, v = b.z - a.z, q = Math.hypot(u, v) || 1; b.vx = u / q * m * 7; b.vz = v / q * m * 7; }   // m: metros que recorre
  cae(i, j, f, ux, uz) { const o = this.p[j]; if (f < 1.9 && this.L.agua) { this.pon(o, 'agua'); o.vx = ux * 2.6; o.vz = uz * 2.6; this.pasa('agua', j, i); } else { this.pon(o, 'cae'); this.lanza(i, j, .3); this.pasa('cae', j, i); } }
  da(i, que) {
    const j = 1 - i, p = this.p[i], o = this.p[j]; if (['agua', 'cae'].includes(o.est)) return; const u = o.x - p.x, v = o.z - p.z, q = Math.hypot(u, v) || 1, ux = u / q, uz = v / q, para = o.est === 'para' && o.t >= R.sube, f = this.filo(o, ux, uz);
    if (que === 'empuja') {
      if (this.L.agua && (f < R.empujon.borde || (o.est === 'borde' && f < .8))) { this.pon(o, 'agua'); o.vx = ux * 2.6; o.vz = uz * 2.6; this.pasa('agua', j, i); return; }
      const g = para; if (!g) { o.vida = Math.max(0, o.vida - R.empujon.da); if (o.vida <= 0) { this.pasa('patada', j, false); this.cae(i, j, f, ux, uz); return; } }
      this.pon(o, g ? 'rota' : 'empujado', g ? R.roto : R.empujado); o.empujado = true; this.lanza(i, j, g ? R.empujon.mueveG : R.empujon.mueve); this.pasa('patada', j, g); return; }
    if (que === 'rapido' && para) {
      this.gasta(o, R.para); if (o.sin) { this.pon(o, 'rota', R.roto); this.pasa('rota', j, i); return; }
      this.gasta(p, R.parado); this.pon(p, 'rebota', R.rebote); p.dio = true; this.lanza(j, i, .25); this.lanza(i, j, .10); this.pasa('para', j, i); return; }
    const roto = que === 'fuerte' && para; o.vida = Math.max(0, o.vida - (roto ? 1 : R[que].da)); this.pasa(roto ? 'rota' : 'toca', j, que);
    if (o.vida <= 0) return this.cae(i, j, f, ux, uz);
    this.pon(o, roto ? 'rota' : 'tocado', roto ? R.roto : que === 'fuerte' ? R.tocado + .14 : R.tocado); this.lanza(i, j, que === 'fuerte' ? .75 : .32);
  }
}
// ---- para mandarlo por la red: cada uno, en una fila de números
const EST = ['libre', 'para', 'prepara', 'carga', 'rapido', 'fuerte', 'empuja', 'rebota', 'rota', 'tocado', 'empujado', 'borde', 'agua', 'cae'], FASE = ['listos', 'pelea', 'fin'], r4 = v => Math.round(v * 1e4) / 1e4;   // los relojes van enteros, sin redondear: si no, justo al acabar un movimiento se vuelve a él un paso
export function empaca(P) { return { f: FASE.indexOf(P.fase), tf: P.tf, h: P.hielo, ma: r4(P.margen), g: [...P.gana], w: P.quien, p: P.p.map(p => [r4(p.x), r4(p.z), r4(p.giro), EST.indexOf(p.est), p.t, p.vida, r4(p.al), r4(p.calma), p.n, r4(p.vx), r4(p.vz), r4(p.vl), r4(p.vf), r4(p.tq), r4(p.cayo), p.dur, p.antes.lado, p.antes.frente, (p.sin && 1) | (p.dio && 2) | (p.suelta && 4) | (p.gn && 8) | (p.empujado && 16) | (p.antes.a && 32) | (p.antes.g && 64) | (p.antes.e && 128) | (p.quiere === 'a' && 256) | (p.quiere === 'e' && 512) | (p.a_ && 1024) | (p.g_ && 2048) | (p.e_ && 4096)]) }; }
export function desempaca(P, q) { P.fase = FASE[q.f]; P.tf = q.tf; P.hielo = q.h; P.margen = q.ma; P.gana = [...q.g]; P.quien = q.w; P.p = q.p.map(l => { const b = l[18], s = k => !!(b & k); return { ...uno(l[0], l[1], l[2]), est: EST[l[3]], t: l[4], vida: l[5], al: l[6], calma: l[7], n: l[8], vx: l[9], vz: l[10], vl: l[11], vf: l[12], tq: l[13], cayo: l[14], dur: l[15], antes: { lado: l[16], frente: l[17], a: s(32), g: s(64), e: s(128) }, sin: s(1), dio: s(2), suelta: s(4), gn: s(8), empujado: s(16), quiere: s(256) ? 'a' : s(512) ? 'e' : null, a_: s(1024), g_: s(2048), e_: s(4096) }; }); return P; }
// ---- en el navegador: con la última foto del servidor y tus propios mandos se calcula cómo va el combate en el paso que toca ahora. Quién da a quién no
// se adivina: eso llega siempre del servidor. yo: 0 o 1; -1, quien mira (que va un poco por detrás, entre dos fotos)
export class Adelanto {
  constructor(yo = -1, L = LIZA) { this.yo = yo; this.F = []; this.M = []; this.P = new Pelea(0, L); this.P.adivina = true; this.n = -1; this.b = null; }
  foto(n, q) { if (this.F.length && n <= this.F.at(-1).n) return; this.F.push({ n, q }); if (this.F.length > 16) this.F.shift(); while (this.M.length > 1 && this.M[1].n <= n - 60) this.M.shift(); }
  manda(n, m) { this.M.push({ n, m: { ...m } }); }
  mando(n) { let r = null; for (const q of this.M) { if (q.n > n) break; r = q.m; } return r; }
  en(n) { if (!this.F.length) return null; let b = this.F[0]; for (const f of this.F) if (f.n <= n) b = f; n = Math.min(Math.max(n, b.n), b.n + 45); if (b !== this.b || n < this.n || this.sucio) { desempaca(this.P, b.q); this.n = b.n; this.b = b; this.sucio = false; } const ot = b.q.p.map(l => ({ lado: l[16], frente: l[17], a: !!(l[18] & 32), g: !!(l[18] & 64), e: !!(l[18] & 128) }));
    while (this.n < n) { this.n++; this.P.paso([0, 1].map(i => i === this.yo ? this.mando(this.n) || ot[i] : ot[i])); } return this.P; }
}
// ---- el rival de la máquina: ve lo que haces con retraso, como cualquiera, y se equivoca según el nivel
export const NIVELES = { grumete: { ve: .42, lee: .30, ansia: .55, amaga: .05, sigue: .25 }, marinero: { ve: .29, lee: .60, ansia: .85, amaga: .18, sigue: .5 }, maestro: { ve: .20, lee: .85, ansia: 1.15, amaga: .35, sigue: .75 } };
export class Rival {
  constructor(nivel, azar = Math.random) { this.n = typeof nivel === 'string' ? NIVELES[nivel] : nivel; this.azar = azar; this.v = []; this.m = nadie(); this.plan = null; this.t = 0; this.hasta = 0; this.lado = 1; this.leido = ''; this.cta = 0; this.te = 0; this.mem = []; }
  piensa(P, i, dt = DT) {
    const n = this.n, z = this.azar, yo = P.p[i], o = P.p[1 - i]; this.t += dt; this.v.push([this.t, o.est, o.t, o.n]); while (this.v.length > 1 && this.v[1][0] <= this.t - n.ve) this.v.shift(); const [, est, te] = this.v[0], dr = Math.hypot(o.x - yo.x, o.z - yo.z), d = dr - .25, m = nadie(), clave = est + (te < this.te ? ++this.cta : this.cta |= 0); this.te = te;
    if (P.fase !== 'pelea') { this.plan = null; return m; }
    // a qué distancia se quiere estar y por dónde se escapa del filo
    if (this.t > (this.tl || 0)) { this.lado = z() < .5 ? 1 : -1; this.tl = this.t + .7 + z() * 1.6; this.quiere = 1.45 + z() * .9; this.anda = z() < .75; }
    const ux = (yo.x - o.x) / (dr || 1), uz = (yo.z - o.z) / (dr || 1), f = P.filo(yo, ux, uz), c = Math.cos(yo.giro), s = Math.sin(yo.giro); m.frente = d > this.quiere + .15 ? 1 : d < this.quiere - .25 && f > .9 ? -.8 : 0; m.lado = this.anda ? this.lado * .7 : 0; if (f < .8) { m.lado = Math.sign(-yo.x * -c) || 1; m.frente = d > 1.9 ? .7 : .2; }
    if (yo.sin || yo.al < 22) { m.frente = f > 1 ? -1 : 0; if (d < 1.9 && !yo.sin && ['prepara', 'rapido'].includes(est)) m.g = true; if (!this.plan) return m; }
    // leer: una sola vez por cada cosa que hace el otro
    if (yo.est === 'tocado' && !this.dolido) { this.dolido = 1; this.plan = z() < n.lee * .6 ? { q: 'g', hasta: this.t + .75 } : z() < .6 ? { q: 'a' } : null; } if (yo.est !== 'tocado') this.dolido = 0;
    if (clave !== this.leido) { this.leido = clave; if (['rapido', 'fuerte', 'empuja', 'para'].includes(est)) { this.mem.push(est); if (this.mem.length > 4) this.mem.shift(); } if (d < 2.3 && ['libre', 'para'].includes(yo.est) && z() < n.lee) { if (est === 'prepara' || est === 'rapido') this.plan = { q: 'g', hasta: this.t + .55 + z() * .35 }; else if (est === 'carga') this.plan = d < 1.95 ? { q: 'a' } : { q: 'atras', hasta: this.t + .85 }; else if (est === 'empuja') this.plan = te < .15 && d < 1.7 ? { q: 'a' } : { q: 'atras', hasta: this.t + .35 }; else if (est === 'para' && te > .15 && d < 1.9) this.plan = { q: z() < (P.filo(o, -ux, -uz) < 1.9 ? .8 : .5) ? 'e' : 'f', c: .5 + z() * .35 }; else if (['rebota', 'rota', 'tocado', 'borde', 'empujado', 'fuerte'].includes(est)) this.plan = { q: P.filo(o, -ux, -uz) < .75 ? 'e' : 'a' }; } }
    if (!this.plan && ['libre', 'para'].includes(yo.est) && d < 2.0 && z() < n.ansia * dt * 1.6) { const k = z(), al = P.filo(o, -ux, -uz); const cu = q => this.mem.filter(x => x === q).length, mania = z() < n.lee && this.mem.length > 2 ? ['rapido', 'fuerte', 'empuja', 'para'].find(q => cu(q) > 2) : null;   // si siempre haces lo mismo, se lo aprende
      this.plan = mania && z() < .8 ? mania === 'rapido' ? { q: 'g', hasta: this.t + .9 } : mania === 'para' ? { q: z() < .55 ? 'e' : 'f', c: .5 } : { q: 'a' } : al < .8 && k < .55 ? { q: 'e' } : k < .55 ? { q: 'a' } : k < .75 ? { q: 'f', c: .48 + z() * .5, am: z() < n.amaga * 1.6 } : k < .88 ? { q: 'e' } : { q: 'g', hasta: this.t + .4 + z() * .7 }; }
    const p = this.plan; if (p) { p.t = (p.t || 0) + dt;
      if (p.q === 'g') { m.g = true; if (yo.est === 'para' && est === 'rebota' && te < .3 && z() < n.sigue * .4) { this.plan = { q: 'a' }; m.g = false; } else if (this.t > p.hasta) this.plan = null; else if (est === 'rapido' && z() < n.lee * .2) p.hasta = Math.max(p.hasta, this.t + .45); }
      else if (p.q === 'atras') { m.frente = f > .7 ? -1 : 0; m.lado = this.lado; if (this.t > p.hasta) this.plan = null; }
      else if (p.q === 'a') { m.frente = 1; if (d < 2.0 || p.v) { p.v = 1; m.a = p.t % .12 < .06; } if (p.t > .5) this.plan = z() < n.sigue && d < 1.8 && !p.s ? { q: 'a', s: 1 } : null; }
      else if (p.q === 'e') { m.frente = 1; if (d < 1.75) { m.e = !yo.antes.e; } if (yo.est === 'empuja' || p.t > .8) this.plan = null; }
      else if (p.q === 'f') { m.frente = d > 1.6 ? 1 : 0; m.a = p.t < p.c; if (p.am && p.t > .34) { m.a = false; this.plan = z() < .5 ? { q: 'e' } : { q: 'g', hasta: this.t + .35 }; if (this.plan.q === 'e') m.e = true; else m.g = true; } if (p.t > p.c + .1) this.plan = null; } }
    return m;
  }
}
