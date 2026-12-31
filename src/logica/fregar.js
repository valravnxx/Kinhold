// Kinhold 2 — fregar a bordo (lógica pura). El suelo se parte en zonas y cada zona lleva dos capas: primero se quita la mugre con el trapo mojado
// y luego se seca. Cada una va del 0 al 100 % y se cobra lo que se limpia. El servidor y cada navegador llevan la misma cuenta.
export const CEL = .1, R_TRAPO = .27, VEL_TRAPO = 1.9, BRAZO = 1.0;      // lado de cada casilla; radio que limpia el trapo; lo más deprisa que se frota; hasta dónde llega de rodillas
export const PAGA_CAPA = 2, CASI = .97, BRILLA = .90;                    // reales por una capa entera de una zona; desde cuánto se da por acabada; desde cuánto se marca lo que falta
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), dado = (x, z, s) => { const v = Math.sin(x * 127.1 + z * 311.7 + s * 74.7) * 43758.5453; return v - Math.floor(v); };
const ruido = (x, z, s) => { const i = Math.floor(x), j = Math.floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v), q = (p, r) => dado(i + p, j + r, s); return (q(0, 0) * (1 - a) + q(1, 0) * a) * (1 - b) + (q(0, 1) * (1 - a) + q(1, 1) * a) * b; };
// de popa a proa, dónde acaba cada zona
export const ZONAS = { cuter: { cubierta: [['popa', 'Popa', -3.2], ['centro', 'Centro', 1.2], ['proa', 'Proa', 99]], sollado: [['camara', 'Cámara', -3.0], ['bodega', 'Bodega', 1.45], ['rancho', 'Rancho', 99]] } };
// lo que hay posado en el suelo sin estorbar al que anda (adujas, un cubo, el pie del molinete): x, z y radio. Ahí no se friega y el trapo lo rodea
export const BULTOS = { cuter: { cubierta: [[.8, -6.95, .30], [-1.9, -.9, .27], [1.95, -.35, .28], [-1.85, 1.42, .30], [1.7, 2.1, .32], [-1.15, 6.75, .28], [1.1, 6.75, .28], [-.6, 4.6, .16], [-.35, 4.6, .16], [-.1, 4.6, .16], [.15, 4.6, .16]], sollado: [[-1.15, 4.2, .19], [-.1, -.3, .22], [.15, -.3, .22], [-.35, -.3, .22]] } };
export class Suelo {
  constructor(F, nivel) { this.F = F; this.nivel = nivel; const Z = ZONAS[F.tipo][nivel], L = 9, A = 2.7, nx = this.nx = Math.round(A * 2 / CEL), nz = this.nz = Math.round(L * 2 / CEL); this.x0 = -A; this.z0 = -L; const anda = new Uint8Array(nx * nz); this.zona = new Int8Array(nx * nz).fill(-1); this.mugre = new Float32Array(nx * nz); this.agua = new Float32Array(nx * nz); this.limpio = new Uint8Array(nx * nz); this.brea = new Float32Array(nx * nz);
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const p = { x: this.x(i), z: this.z(j), nivel }, q = F.anda(p, 0, 0); if (q.nivel === nivel && Math.hypot(q.x - p.x, q.z - p.z) < .03 && F.valido(p)) anda[j * nx + i] = 1; }
    // del sitio donde se puede estar, un palmo más: hasta el pie de cada cosa, que es donde llega el trapo
    this.z_ = Z.map(([id, nombre, z1]) => ({ id, nombre, z1, n: 0, h: [0, 0], capa: 1 })); for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { let si = anda[j * nx + i]; if (BULTOS[F.tipo]?.[nivel].some(q => Math.hypot(q[0] - this.x(i), q[1] - this.z(j)) < q[2])) continue; for (let b = -2; !si && b <= 2; b++) for (let a = -2; !si && a <= 2; a++) if (a * a + b * b < 5 && anda[(j + b) * nx + i + a]) si = 1; if (!si) continue; const k = Z.findIndex(q => this.z(j) < q[2]); this.zona[j * nx + i] = k; this.z_[k].n++; } }
  x(i) { return this.x0 + (i + .5) * CEL; } z(j) { return this.z0 + (j + .5) * CEL; }
  en(x, z) { const i = Math.floor((x - this.x0) / CEL), j = Math.floor((z - this.z0) / CEL); return i < 0 || j < 0 || i >= this.nx || j >= this.nz ? -1 : j * this.nx + i; }
  zonaEn(x, z) { const k = this.en(x, z); return k < 0 || this.zona[k] < 0 ? null : this.z_[this.zona[k]]; }
  // lo que ensucia un viaje: pisadas de barro por donde se anda, corros de mugre y dos o tres manchas de brea, que cuestan más
  ensucia(s = 1) { const M = []; for (const [k, q] of this.z_.entries()) { q.h = [0, 0]; q.capa = 1; const l = []; for (let c = 0; c < this.zona.length; c++) if (this.zona[c] === k) l.push(c); for (let n = 0; n < 2; n++) { const c = l[Math.floor(dado(k, n, s) * l.length)]; M.push([this.x(c % this.nx), this.z(Math.floor(c / this.nx)), .22 + .16 * dado(n, k, s + 3)]); } }
    for (let c = 0; c < this.zona.length; c++) { this.agua[c] = 0; this.limpio[c] = 0; this.brea[c] = 0; if (this.zona[c] < 0) { this.mugre[c] = 0; continue; } const x = this.x(c % this.nx), z = this.z(Math.floor(c / this.nx)), a = ruido(x * 1.3, z * 1.3, s) * .6 + ruido(x * 3.7, z * 3.7, s + 1) * .4; let m = .42 + 1.15 * a * a; for (const [X, Z, R] of M) { const d = Math.hypot(x - X, z - Z) / R * (.8 + .5 * ruido(x * 6, z * 6, s + 5)); if (d < 1) { this.brea[c] = Math.max(this.brea[c], 1 - d * d); m = Math.max(m, 1.5 + 1.3 * (1 - d * d)); } } this.mugre[c] = m; } return this; }
  // frota de a a b. Devuelve las casillas acabadas por zona y capa: [[zona, capa, cuántas], …]
  frota(ax, az, bx, bz) { const L = Math.hypot(bx - ax, bz - az), n = Math.ceil(L / .05), da = new Map(); if (!n || L > 1.2) return []; const w = L / n / (R_TRAPO * 2) * 1.55, R = Math.ceil(R_TRAPO / CEL);
    for (let s = 1; s <= n; s++) { const x = ax + (bx - ax) * s / n, z = az + (bz - az) * s / n, i0 = Math.floor((x - this.x0) / CEL), j0 = Math.floor((z - this.z0) / CEL); for (let j = Math.max(0, j0 - R); j <= Math.min(this.nz - 1, j0 + R); j++) for (let i = Math.max(0, i0 - R); i <= Math.min(this.nx - 1, i0 + R); i++) { const c = j * this.nx + i, k = this.zona[c]; if (k < 0) continue; const d = Math.hypot(this.x(i) - x, this.z(j) - z) / R_TRAPO; if (d > 1.05) continue; const q = this.z_[k], v = w * (1.15 - .45 * d * d);
          if (q.capa === 1 && this.mugre[c] > 0) { this.mugre[c] -= v; if (this.mugre[c] <= .04) { this.mugre[c] = 0; this.agua[c] = 1; this.brea[c] = 0; da.set(k * 4 + 1, (da.get(k * 4 + 1) || 0) + 1); q.h[0]++; } } else if (q.capa === 2 && this.agua[c] > 0) { this.agua[c] -= v * 1.5; if (this.agua[c] <= .08) { this.agua[c] = 0; this.limpio[c] = 1; da.set(k * 4 + 2, (da.get(k * 4 + 2) || 0) + 1); q.h[1]++; } } } }
    // con casi todo hecho, se da por acabada: no hay que buscar la última mota. Eso lo dice el servidor; quien solo mira (espera), aguarda su palabra
    if (!this.espera) for (const [k, q] of this.z_.entries()) if (q.capa < 3 && q.h[q.capa - 1] >= q.n * CASI) { const p = q.capa, falta = q.n - q.h[p - 1]; for (let c = 0; c < this.zona.length; c++) if (this.zona[c] === k) { if (p === 1) { if (this.mugre[c] > 0) { this.mugre[c] = 0; this.agua[c] = 1; this.brea[c] = 0; } } else { this.agua[c] = 0; this.limpio[c] = 1; } } if (falta) da.set(k * 4 + p, (da.get(k * 4 + p) || 0) + falta); q.h[p - 1] = q.n; q.capa++; }
    return [...da].map(([k, m]) => [k >> 2, k & 3, m]); }
  parte(q, capa) { return q.n ? q.h[capa - 1] / q.n : 0; }
  mojado(x, z) { const c = this.en(x, z); return c >= 0 && this.agua[c] > .5; }
  // para quien llega: una letra por casilla
  foto() { let t = ''; for (let c = 0; c < this.zona.length; c++) if (this.zona[c] >= 0) t += String.fromCharCode(48 + (this.limpio[c] ? 0 : this.agua[c] > 0 ? 1 + Math.round(this.agua[c] * 9) : 12 + Math.min(60, Math.round(this.mugre[c] * 20)))); return { t, z: this.z_.map(q => [q.h[0], q.h[1], q.capa]) }; }
  pon({ t, z }) { let i = 0; for (let c = 0; c < this.zona.length; c++) if (this.zona[c] >= 0) { const v = t.charCodeAt(i++) - 48; this.limpio[c] = v === 0 ? 1 : 0; this.agua[c] = v > 0 && v < 12 ? Math.max(.09, (v - 1) / 9) : 0; this.mugre[c] = v >= 12 ? Math.max(.05, (v - 12) / 20) : 0; this.brea[c] = lim(this.mugre[c] - 1.5, 0, 1); } z.forEach(([a, b, c], k) => { this.z_[k].h = [a, b]; this.z_[k].capa = c; }); return this; }
}
export const ANEGA = .16;   // con esta agua en la sentina, el suelo de abajo está cubierto: primero se achica
export const NIVEL_F = ['cubierta', 'sollado'];
export class Fregado {
  constructor(F, s = 1) { this.s = Object.fromEntries(NIVEL_F.map((n, i) => [n, new Suelo(F, n).ensucia(s + i * 7)])); }
  foto() { return Object.fromEntries(NIVEL_F.map(n => [n, this.s[n].foto()])); }
  mojado(p) { return !!this.s[p.nivel]?.mojado(p.x, p.z); }
}
// el sitio del cuerpo, siguiendo al trapo: se acerca si queda lejos, se aparta si queda encima, y nunca donde no cabe
// de rodillas se ocupa más de un metro: el pecho por delante y los pies por detrás. Alrededor del trapo se busca cómo ponerse sin meterse en nada, girando lo menos posible
const cabe = (F, x, z, nivel, m) => { const p = { x, z, nivel }; if (!F.valido(p)) return false; const q = F.anda(p, 0, 0); return q.nivel === nivel && Math.hypot(q.x - x, q.z - z) < m; };
const pisa = (F, x, z, nivel, m) => !!BULTOS[F.tipo]?.[nivel].some(q => Math.hypot(q[0] - x, q[1] - z) < q[2] + m);
export function postura(F, c, t, mira) { const g0 = c.giro; let m = 1e9, b = null; for (let i = 0; i < 24; i++) { const g = g0 + (i % 2 ? -1 : 1) * Math.ceil(i / 2) * .2618, s = Math.sin(g), k = Math.cos(g); for (const r of [.62, .74, .50, .86]) { const x = t.x - s * r, z = t.z - k * r; if (!cabe(F, x, z, c.nivel, .03)) continue; const e = Math.ceil(i / 2) * .2618 + Math.abs(r - .62) * .8 + (cabe(F, x + s * .36, z + k * .36, c.nivel, .10) ? 0 : 3) + (cabe(F, x - s * .30, z - k * .30, c.nivel, .10) ? 0 : 1.6) + (cabe(F, x - s * .58, z - k * .58, c.nivel, .12) ? 0 : .8) + (pisa(F, x, z, c.nivel, .16) || pisa(F, x - s * .45, z - k * .45, c.nivel, .10) ? .9 : 0) + (mira === undefined ? 0 : 2.4 * Math.max(0, Math.cos(g - mira) - .25)); if (e < m) { m = e; b = { x, z, g }; } } } return b; }
// mira: hacia dónde mira la cámara, para que el cuerpo no tape el trapo
// el trapo va y viene con los brazos; el cuerpo solo se mueve cuando deja de alcanzar bien, y procura no dar vueltas
export function sigue(F, c, t, dt, mira) { const giro = (a, b) => Math.atan2(Math.sin(a - b), Math.cos(a - b)), dx = t.x - c.x, dz = t.z - c.z, d = Math.hypot(dx, dz) || 1e-6, a = giro(Math.atan2(dx, dz), c.giro);
  if (!c.b_ || d > .84 || d < .44 || Math.abs(a) > .75) c.va_ = true;
  if (c.va_) { if (!c.b_ || Math.hypot(t.x - c.b_.tx, t.z - c.b_.tz) > .06) { const b = postura(F, c, t, mira); if (b) c.b_ = { dx: b.x - t.x, dz: b.z - t.z, tx: t.x, tz: t.z }; }
    const X = c.b_ ? t.x + c.b_.dx - c.x : dx, Z = c.b_ ? t.z + c.b_.dz - c.z : dz, L = Math.hypot(X, Z) || 1e-6; if (L < .05) c.va_ = false; else { const v = Math.min(L, dt * (d > .84 ? 2.2 : Math.min(2.2, .3 + L * 3.5))), q = F.anda({ x: c.x, z: c.z, nivel: c.nivel }, X / L * v, Z / L * v); if (q.nivel === c.nivel && F.valido(q)) { c.x = q.x; c.z = q.z; } } }
  if (d > .12) { const libre = c.va_ ? .10 : .42, e = Math.abs(a) > libre ? a - Math.sign(a) * libre : 0; c.giro += lim(e * Math.min(1, dt * 7), -2.6 * dt, 2.6 * dt); } return c; }
