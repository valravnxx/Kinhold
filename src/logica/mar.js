// Kinhold 2 — el mar (lógica pura: la misma en el navegador y en el servidor).
// Mar de Tessendorf por FFT, en tres grupos de olas (cascadas): el mar de fondo, el oleaje y el rizo. Depende solo de la
// semilla, de los estados (viento) y de la hora: dos aparatos con la misma hora ven la misma ola sin mandarla por la red.
// Se calcula en el procesador (no en la tarjeta gráfica): a 64 x 64 cuesta décimas de milisegundo, sale igual en todos
// los aparatos y quien haga flotar un barco lee exactamente el agua que se dibuja.
export const G = 9.81, N = 64;
export const CASCADAS = [{ L: 397, min: 25, max: 1e9 }, { L: 101, min: 6, max: 25 }, { L: 23, min: 1.3, max: 6 }];
// viento (m/s) y fetch (km) de cada estado; alto: cuánto se exagera sobre el mar de verdad; punta: lo picudas que son
export const ESTADOS = {
  calma: { viento: 4.2, fetch: 40, alto: 1, punta: .7 },
  brisa: { viento: 8.5, fetch: 45, alto: 1.3, punta: 1 },
  temporal: { viento: 16, fetch: 42, alto: 2.05, punta: 1.1 } };
export const NOMBRES = Object.keys(ESTADOS);
export const RUMBO_VIENTO = .55;          // hacia dónde sopla (rad, de +z hacia +x)
export const CAMBIO = 25;                 // s que tarda el mar en pasar de un estado a otro

export function azar(s) { s |= 0; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function espectro(w, { viento, fetch }) {
  const F = fetch * 1000, wp = 22 * Math.pow(G * G / (viento * F), 1 / 3), a = .076 * Math.pow(viento * viento / (F * G), .22), s = w <= wp ? .07 : .09;
  return a * G * G / w ** 5 * Math.exp(-1.25 * (wp / w) ** 4) * 3.3 ** Math.exp(-((w - wp) ** 2) / (2 * s * s * wp * wp));
}
const BR = new Uint8Array(N), CO = new Float64Array(N / 2), SE = new Float64Array(N / 2);
for (let i = 0; i < N; i++) { let r = 0; for (let b = 0; b < 6; b++) r |= ((i >> b) & 1) << (5 - b); BR[i] = r; }
for (let k = 0; k < N / 2; k++) { CO[k] = Math.cos(2 * Math.PI * k / N); SE[k] = Math.sin(2 * Math.PI * k / N); }
const tr = new Float64Array(N), ti = new Float64Array(N);
function fft1(re, im, off, st) {
  for (let i = 0; i < N; i++) { const q = off + BR[i] * st; tr[i] = re[q]; ti[i] = im[q]; }
  for (let h = 1, s = N / 2; h < N; h <<= 1, s >>= 1) for (let i = 0; i < N; i += 2 * h) for (let k = 0, w = 0; k < h; k++, w += s) {
    const a = i + k, b = a + h, c = CO[w], d = SE[w], x = tr[b] * c - ti[b] * d, y = tr[b] * d + ti[b] * c; tr[b] = tr[a] - x; ti[b] = ti[a] - y; tr[a] += x; ti[a] += y; }
  for (let i = 0; i < N; i++) { const q = off + i * st; re[q] = tr[i]; im[q] = ti[i]; }
}
export function fft2(re, im) { for (let j = 0; j < N; j++) fft1(re, im, j * N, 1); for (let i = 0; i < N; i++) fft1(re, im, i, N); }

export class Cascada {
  constructor({ L, min, max }, semilla) {
    this.L = L; this.celda = L / N; const r = azar(semilla), n2 = N * N, dk = 2 * Math.PI / L;
    this.w = new Float64Array(n2); this.ux = new Float64Array(n2); this.uz = new Float64Array(n2); this.fase = new Float64Array(n2); this.neg = new Uint16Array(n2);
    this.amp = NOMBRES.map(() => new Float64Array(n2)); this.m0 = NOMBRES.map(() => 0);
    const vx = Math.sin(RUMBO_VIENTO), vz = Math.cos(RUMBO_VIENTO);
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
      const q = j * N + i, a = i < N / 2 ? i : i - N, b = j < N / 2 ? j : j - N, kx = a * dk, kz = b * dk, k = Math.hypot(kx, kz); this.fase[q] = r() * 2 * Math.PI; this.neg[q] = ((N - j) % N) * N + (N - i) % N;
      if (!k || a === -N / 2 || b === -N / 2) continue; const l = 2 * Math.PI / k; if (l < min || l >= max) continue;
      const w = Math.sqrt(G * k), c = (kx * vx + kz * vz) / k; this.w[q] = w; this.ux[q] = kx / k; this.uz[q] = kz / k;
      // reparto por direcciones: casi todo hacia sotavento, con un resto cruzado que quita el aspecto de chapa ondulada
      const D = (c > 0 ? 2 / Math.PI * c * c * .86 : 0) + .14 / (2 * Math.PI);
      NOMBRES.forEach((e, n) => { const A = Math.sqrt(2 * espectro(w, ESTADOS[e]) * D * (G / (2 * w)) / k) * dk * ESTADOS[e].alto; this.amp[n][q] = A; this.m0[n] += A * A / 2; });
    }
    const f = () => new Float32Array(n2); this.h = f(); this.dx = f(); this.dz = f(); this.sx = f(); this.sz = f(); this.espuma = f();
    this.r1 = new Float64Array(n2); this.i1 = new Float64Array(n2); this.r2 = new Float64Array(n2); this.i2 = new Float64Array(n2); this.a = new Float64Array(n2); this.fr = new Float64Array(n2); this.fi = new Float64Array(n2); this.tf = null;
  }
  // t: hora del mar (s); pesos: cuánto hay de cada estado (suman 1); picos: ajuste de las puntas
  calcula(t, pesos, punta, soloAltura = false) {
    const n2 = N * N, { fr, fi, r1, i1, r2, i2, neg } = this;
    for (let q = 0; q < n2; q++) { if (!this.w[q]) continue; let a = 0; for (let n = 0; n < pesos.length; n++) a += pesos[n] * this.amp[n][q]; const p = this.fase[q] - this.w[q] * t; fr[q] = a * Math.cos(p); fi[q] = a * Math.sin(p); }
    // tres campos reales (alto y los dos desplazamientos) en dos FFT, usando la simetría hermítica
    for (let q = 0; q < n2; q++) { const m = neg[q], ar = (fr[q] + fr[m]) / 2, ai = (fi[q] - fi[m]) / 2;   // alto = Re F
      // desplazamiento = -û·sen(fase)·a = Re(i·û·F): con la fase de aquí las crestas se juntan
      const gr = -fi[q], gi = fr[q], hr = -fi[m], hi = fr[m], ux = this.ux[q], uz = this.uz[q], vx = this.ux[m], vz = this.uz[m];
      const xr = (ux * gr + vx * hr) / 2, xi = (ux * gi - vx * hi) / 2, zr = (uz * gr + vz * hr) / 2, zi = (uz * gi - vz * hi) / 2;
      r1[q] = ar - xi; i1[q] = ai + xr; r2[q] = zr; i2[q] = zi; }
    fft2(r1, i1); fft2(r2, i2);
    const { h, dx, dz, sx, sz, espuma } = this; for (let q = 0; q < n2; q++) { h[q] = r1[q]; dx[q] = i1[q] * punta; dz[q] = r2[q] * punta; }
    if (soloAltura) return;
    const e = 1 / (2 * this.celda), dt = this.tf === null ? 0 : Math.min(Math.max(t - this.tf, 0), 1), baja = Math.exp(-dt / 2.6); this.tf = t;
    for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const q = j * N + i, d = j * N + (i + 1) % N, l = j * N + (i + N - 1) % N, u = ((j + 1) % N) * N + i, b = ((j + N - 1) % N) * N + i;
      const xx = (dx[d] - dx[l]) * e, zz = (dz[u] - dz[b]) * e, xz = (dx[u] - dx[b]) * e; sx[q] = (h[d] - h[l]) * e / Math.max(.35, 1 + xx); sz[q] = (h[u] - h[b]) * e / Math.max(.35, 1 + zz);
      // lo que se aprieta el agua (0: nada; al sumar los tres grupos, donde pasa de cierto punto rompe): se queda y se va borrando
      const nueva = Math.max(0, 1 - (1 + xx) * (1 + zz) + xz * xz); espuma[q] = Math.max(espuma[q] * baja, nueva); }
  }
  lee(c, x, z) { const u = x / this.celda, v = z / this.celda, i = Math.floor(u), j = Math.floor(v), a = u - i, b = v - j, i0 = i & 63, i1 = (i + 1) & 63, j0 = (j & 63) * N, j1 = ((j + 1) & 63) * N; return (c[j0 + i0] * (1 - a) + c[j0 + i1] * a) * (1 - b) + (c[j1 + i0] * (1 - a) + c[j1 + i1] * a) * b; }
}
export class Mar {
  constructor({ semilla = 1710, cascadas = 3 } = {}) { this.c = CASCADAS.slice(0, cascadas).map((d, i) => new Cascada(d, semilla * 31 + i * 7919)); this.pesos = [0, 1, 0]; this.punta = 1; }
  // altura significativa de las olas (la media del tercio más alto), en m
  altura3(pesos = this.pesos) { return 4 * Math.sqrt(this.c.reduce((s, c) => s + pesos.reduce((a, p, n) => a + p * Math.sqrt(c.m0[n]), 0) ** 2, 0)); }
  calcula(t, pesos = this.pesos, { solo = 9, alturas = false } = {}) { this.pesos = pesos; this.punta = pesos.reduce((s, p, n) => s + p * ESTADOS[NOMBRES[n]].punta, 0); this.c.forEach((c, i) => { if (i < solo) c.calcula(t, pesos, this.punta, alturas); }); }
  // altura del agua en el punto (x, z) del mundo: deshace el desplazamiento horizontal con tres vueltas
  altura(x, z, n = 2) { let a = x, b = z, h = 0; for (let k = 0; k < 3; k++) { let dx = 0, dz = 0; for (let i = 0; i < n && i < this.c.length; i++) { const c = this.c[i]; dx += c.lee(c.dx, a, b); dz += c.lee(c.dz, a, b); } a = x - dx; b = z - dz; } for (let i = 0; i < n && i < this.c.length; i++) h += this.c[i].lee(this.c[i].h, a, b); return h; }
}
// el tiempo del mundo: { de, a, t } (de un estado a otro desde la hora t, en s) -> pesos
export function pesosDe(tiempo, t) { const k = Math.min(1, Math.max(0, (t - tiempo.t) / CAMBIO)), s = k * k * (3 - 2 * k); return NOMBRES.map(n => (n === tiempo.de ? 1 - s : 0) + (n === tiempo.a ? s : 0)); }
