// Kinhold 2 — un barril suelto (lógica pura): se lanza, bota, rueda con el barco, se cae al agua y tumba a quien no lo ve venir.
// Cada barril va en las medidas del suelo en que está (p0, p1 o el barco), como la gente. Lo lleva el servidor.
import { NIVELES } from './barco.js'; import { BARCOS } from './barcos.js'; import { andaTierra, sueloTierra, PUERTOS, YM } from './puertos.js';
export const RB = .19, MANO = 1.05, HUNDE = .04, G = 9.8, BORDA = .86, ESPERA = 11;
const lim = (x, a, b) => Math.max(a, Math.min(b, x));
// lo que sale de las manos según la fuerza (0 a 1) y a cuánto cae en llano
export const tiro = f => ({ h: 1.0 + 4.6 * f, v: 1.3 + 2.0 * f }), alcance = f => { const t = tiro(f); return .4 + t.h * (t.v + Math.sqrt(t.v * t.v + 2 * G * (MANO - .1))) / G; };
// el balanceo de la mar de fondo: función de la hora y del barco, igual en el servidor y en la pantalla. bal, de banda a banda; cab, de proa a popa
export function vaiven(id, h, pesos) { const p = (+String(id).slice(1) || 1) * 1.7, a = pesos[0] * .010 + pesos[1] * .042 + pesos[2] * .085; return { bal: a * (.72 * Math.sin(h * .92 + p) + .28 * Math.sin(h * 1.53 + p * 2)), cab: a * .6 * Math.sin(h * 1.17 + p * 3) }; }
// lo que se inclina el suelo del barco: la mar de fondo y lo que lo tumba la vela
export function inclina(n, h, pesos) { if (n.fase !== 'mar' && n.fase !== 'sale') return { bal: 0, cab: 0 }; const v = vaiven(n.id, h, pesos), so = Math.sin(n.viento.dir - n.b.rumbo), ve = n.ap.mayor * .72 + n.ap.foques * .28; return { bal: v.bal - so * .165 * Math.min(1.35, n.viento.v / 9) * ve - n.b.w * n.b.v * .035, cab: v.cab }; }
const deNave = (A, x, z) => { const c = Math.cos(A.giro), s = Math.sin(A.giro), u = x - A.x, v = z - A.z; return [c * u - s * v, s * u + c * v]; }, aPuerto = (A, x, z) => { const c = Math.cos(A.giro), s = Math.sin(A.giro); return [A.x + c * x + s * z, A.z - s * x + c * z]; };
// lo que es tierra, o tablas, al otro lado de la orilla: el barrio de los pescadores
const barrio = (s, x, z) => { const P = s[0] === 'p' && PUERTOS[+s.slice(1)]; return !!P && !!P.muelle2 && Math.abs(x) > 45 && P.pueblo.piso(x, z, 1) > -1.6; };
export class Barril {
  // i: qué bulto de la carga es; c: su clase. Solo el barril rueda: lo demás arrastra y se para
  constructor(id, s, nivel, x, z, y, vx = 0, vz = 0, vy = 0, i = 0, c = 0, F = BARCOS.cuter) { Object.assign(this, { F, id, s, nivel, x, z, y, vx, vz, vy, i, c, e: 'rueda', quien: null, t: 0 }); }
  get v() { return Math.hypot(this.vx, this.vz); }
  piso() { return this.s[0] === 'p' ? sueloTierra(this, PUERTOS[+this.s.slice(1)]) : this.F.sueloY(this); }
  alBarco(n) { const A = n.A, [x, z] = deNave(A, this.x, this.z), c = Math.cos(A.giro), s = Math.sin(A.giro), { vx, vz } = this; Object.assign(this, { s: n.id, nivel: 'cubierta', x, z, vx: c * vx - s * vz, vz: s * vx + c * vz, y: this.y + HUNDE }); }
  alPuerto(n) { const A = n.A, [x, z] = aPuerto(A, this.x, this.z), c = Math.cos(A.giro), s = Math.sin(A.giro), { vx, vz } = this; Object.assign(this, { s: 'p' + n.puerto, nivel: 'cubierta', x, z, vx: c * vx + s * vz, vz: -s * vx + c * vz, y: this.y - HUNDE }); }
  agua(h) { this.e = 'agua'; this.t = h; this.vx *= .15; this.vz *= .15; this.vy = 0; this.y = 0; }
  choca(x, z, dt, r = .38) { // hasta dónde ha llegado de verdad: lo que falta, rebota
    const ex = this.x + this.vx * dt - x, ez = this.z + this.vz * dt - z; let g = 0; if (Math.abs(ex) > 1e-4 && ex * this.vx > 0) { g = Math.abs(this.vx); this.vx *= -r; } if (Math.abs(ez) > 1e-4 && ez * this.vz > 0) { g = Math.max(g, Math.abs(this.vz)); this.vz *= -r; } this.x = x; this.z = z; return g; }
  // n: el barco al que pertenece; suelo: { bal, cab }. Devuelve 'agua' si acaba de caer
  paso(dt, n, suelo, h) { const { anda, cubiertaY, cubiertaAncho, YP } = this.F, HUECO = this.F.enHuecoB, LA = this.F.LARGO;
    if (this.e === 'agua') { this.x += this.vx * dt; this.z += this.vz * dt; return null; }
    const tierra = this.s[0] === 'p', at = n.puerto === +this.s.slice(1) && (n.fase === 'amarrado' || n.fase === 'arrima');
    if (this.e === 'aire') {
      this.vy -= G * dt; this.y += this.vy * dt; let x = this.x + this.vx * dt, z = this.z + this.vz * dt;
      if (tierra) { this.x = x; this.z = z; const muelle = z > -1.75 ? Math.abs(x) < 2.14 && z < 69.5 || barrio(this.s, x, z) : true;
        if (!muelle && at) { const [u, w] = deNave(n.A, x, z), W = cubiertaAncho(w); if (Math.abs(w) < LA - .2 && Math.abs(u) < W + .12) { const y = this.y + HUNDE; if (y > cubiertaY(u, w) + BORDA || this.F.enPortal(w) || Math.abs(u) < W - .5) this.alBarco(n); else { this.x -= this.vx * dt; this.vx *= -.2; this.vz *= .5; } } }
        if (this.s[0] === 'p') { const P = PUERTOS[+this.s.slice(1)]; let su = YM; /* en el pueblo hay cuestas, pisos y paredes */ if (P.pueblo && (z < -1.75 || barrio(this.s, x, z))) { const q = { x, z, y: this.y - YM }; P.pueblo.empuja(q); if (Math.hypot(q.x - x, q.z - z) > 1e-4) { this.choca(q.x, q.z, 0, .25); } su = sueloTierra({ x: this.x, z: this.z, y: this.y }, P); } if (muelle && su > .1 && this.y <= su) return this.bota(su); if (this.y < 0) { this.agua(h); return 'agua'; } return null; } x = this.x; z = this.z; }
      if (this.nivel === 'cubierta') { const W = cubiertaAncho(z); if (Math.abs(x) > W || Math.abs(z) > LA) { if (this.y > cubiertaY(this.x, this.z) + BORDA || Math.abs(x) > W + .3 || Math.abs(z) > LA + .2) { this.x = x; this.z = z; if (n.fase === 'amarrado' || n.fase === 'arrima') this.alPuerto(n); else if (this.y < .4) { this.agua(h); return 'agua'; } return null; } this.vx *= -.35; this.vz *= .8; x = this.x; z = this.z; }
        this.x = x; this.z = z; const y = cubiertaY(x, z); if (HUECO(x, z) && this.y < y + .1) { this.nivel = 'escala'; this.x = lim(x, -.28, .28); { const e = this.F.hueco || this.F.enHueco(x, z), s = Math.sign(e.b - e.a); this.z = s > 0 ? Math.max(e.a + .05, z) : Math.min(e.a - .05, z); this.vz = s * Math.max(1.2, Math.abs(this.vz)); } this.e = 'rueda'; this.vx *= .2; return null; } if (this.y <= y) return this.bota(y); return null; }
      const q = anda({ x: this.x, z: this.z, nivel: this.nivel }, x - this.x, z - this.z); this.choca(q.x, q.z, dt); this.nivel = q.nivel; this.y = Math.min(this.y, (this.F.planta ? this.F.sueloDebajo(this) : YP) + 1.5); const y = this.piso(); return this.y <= y ? this.bota(y) : null; }
    // rodando: cuesta abajo se acelera solo (algo más que de verdad, para que se note); en llano se va parando
    if (!tierra) { const ax = -15 * Math.sin(suelo.bal), az = 15 * Math.sin(suelo.cab), a = Math.hypot(ax, az); if (this.c ? a > 2.6 : this.v > .05 || a > .22) { this.vx += ax * dt; this.vz += az * dt; } if (this.nivel === 'escala') this.vz += 5 * dt * this.F.baja(this.z); }
    const v = this.v; if (v > 0) { const k = Math.max(0, v - (this.c ? 7 : tierra ? .55 : .30) * dt) / v * (v > 5 ? .98 : 1); this.vx *= k; this.vz *= k; } if (v < .02) return null;
    if (tierra) { const x = this.x + this.vx * dt, z = this.z + this.vz * dt, puente = at && n.fase === 'amarrado' && n.amarras.proa && n.amarras.popa && n.atraque < 2 && Math.abs(z - n.A.pas) < .46 && x * n.A.lado > 0;
      if (z > -1.75 && (Math.abs(x) > 2.12 || z > 69.4) && !barrio(this.s, x, z)) { if (puente) { this.x = x; this.z += (n.A.pas - z) * .2 + this.vz * dt; this.y = YM + .06; const [u] = deNave(n.A, this.x, this.z); if (u > this.F.BORDE) this.alBarco(n); return null; } this.x = x; this.z = z; this.e = 'aire'; this.vy = 0; return null; }
      const q = andaTierra(PUERTOS[+this.s.slice(1)], this, this.vx * dt, this.vz * dt); this.choca(q.x, q.z, dt); this.y = this.piso(); return null; }
    const q = anda({ x: this.x, z: this.z, nivel: this.nivel }, this.vx * dt, this.vz * dt); this.nivel = q.nivel; const g = this.choca(q.x, q.z, dt); this.y = this.piso(); return g > 1.1 ? 'golpe' : null; }
  bota(y) { this.y = y; if (this.vy < -2.4) { this.vy *= -.28; this.vx *= .8; this.vz *= .8; } else { this.vy = 0; this.e = 'rueda'; this.vx *= .85; this.vz *= .85; } return 'golpe'; }
  red() { const r = v => Math.round(v * 100) / 100; return [this.id, this.s, NIVELES.indexOf(this.nivel), r(this.x), r(this.z), r(this.y), r(this.vx), r(this.vz), { rueda: 0, aire: 1, agua: 2 }[this.e], this.c]; }
}
// ---- trincar la carga: se pasa el cabo de cáncamo en cáncamo por encima de los barriles. Cada aspa es una pasada; con tres aguanta un temporal
export const PASADA = ['a', 'd', 'b', 'c'], AGUANTA = [.012, .035, .075, 9];
export class Trinca {
  constructor(F = BARCOS.cuter) { this.F = F; this.hechos = []; this.punta = [...F.PUNTA]; this.fin = false; }
  get vueltas() { return Math.min(3, Math.floor(this.hechos.length / 4)); } get siguiente() { return this.vueltas >= 3 ? null : PASADA[this.hechos.length % 4]; } get puedeRematar() { return !this.fin && this.vueltas >= 1; }
  lleva(x, z) { if (this.fin) return null; { const [a, b, c, d] = this.F.LIMP; this.punta = [lim(x, a, b), lim(z, c, d)]; } const s = this.siguiente; if (!s) return null; const [a, b] = this.F.ARGOLLAS[s]; if (Math.hypot(this.punta[0] - a, this.punta[1] - b) < .13) { this.hechos.push(s); return s; } return null; }
  remata() { if (!this.puedeRematar) return false; return this.fin = true; }
}
export const enAcopio = (b, a, k = 0) => b.s === 'p' + a && Math.hypot(b.x - PUERTOS[a].acopios[k].x, b.z - PUERTOS[a].acopios[k].z) < 1.15;
