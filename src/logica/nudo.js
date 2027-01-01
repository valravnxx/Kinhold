// Kinhold 2 — hacer firme una driza en su cabilla (lógica pura). Se lleva el cabo con la mano: por debajo, cruza, por encima, cruza.
// Cada ocho completo es una vuelta. Con una aguanta la calma; con tres, un temporal. Rematar antes es decisión de quien amarra.
const N = { bi: [-.150, -.085], bd: [.150, -.085], ai: [-.150, .215], ad: [.150, .215] };
export const NODOS = N, ORDEN = ['bi', 'bd', 'ai', 'ad'], RADIO = .078, MAX = 3;
export class Nudo {
  constructor() { this.hechos = []; this.punta = [-.03, .36]; this.cogido = false; this.resbala = 0; this.t = 0; this.fin = false; this.azoca = 0; }
  get vueltas() { return Math.min(MAX, Math.floor(this.hechos.length / 4)); }
  get siguiente() { return this.vueltas >= MAX ? null : ORDEN[this.hechos.length % 4]; }
  get puedeRematar() { return !this.fin && this.vueltas >= 1; }
  // la mano va a (u, v), en metros desde el centro de la cabilla
  lleva(u, v) { if (this.fin) return null; this.punta = [Math.max(-.34, Math.min(.34, u)), Math.max(-.30, Math.min(.42, v))]; const s = this.siguiente; if (!s) return null; const [a, b] = N[s]; if (Math.hypot(this.punta[0] - a, this.punta[1] - b) < RADIO) { this.hechos.push(s); return this.hechos.length % 4 === 0 ? 'vuelta' : 'paso'; } return null; }
  // mientras no hay ni una vuelta, el peso de la vela tira del cabo si se suelta
  pasa(dt, tira) { if (this.fin) return 0; this.t += dt; const agarra = this.hechos.length / 4; const s = Math.max(0, tira * (this.cogido ? .15 : 1) * (1 - agarra)) * dt * .022; this.resbala += s; return s; }
  remata() { if (!this.puedeRematar) return false; this.fin = true; return true; }
}
// por dónde pasa el cabo: [lateral, alto, profundidad hacia quien mira]; el que cruza por delante se monta sobre lo anterior
export function trazado(n, conPunta = true, corn = false) {
  const P = corn ? [[.75, .42, -.16], [.36, .24, -.05], [.12, .12, .06]] : [[-.055, 1.5, -.02], [-.035, .80, .0], [-.03, .36, .035]]; let capa = 0; const f = k => .05 + capa * .010 + k, z = k => .082 + capa * .020 + k;
  n.hechos.forEach((h, i) => { const u = Math.sign(N[h][0]), q = i % 4;
    if (q === 0) { if (i > 0) P.push([0, .005 + capa * .012, z(0)]); else P.push(corn ? [-.02, .03, .092] : [-.072, .06, .088]); capa++; }
    const c = capa - 1, b = -.080 - c * .025, a = .205 - c * .032, m = .088 + c * .007;
    if (q === 0) P.push([u * m, b + .020, .090], [u * m * .72, b - .026, .038]);
    if (q === 1) P.push([-u * .03, b - .038, -.040], [u * .03, b - .038, -.040], [u * m * .72, b - .026, .038], [u * m, b + .020, .090]);
    if (q === 2) P.push([0, .005 + c * .012 + .006, z(-.008)], [u * m * .92, a - .02, .040], [u * m * .66, a + .018, .006]);
    if (q === 3) P.push([-u * .028, a + .022, -.040], [u * .028, a + .022, -.040], [u * m * .66, a + .018, .006], [u * m * .92, a - .02, .040]); });
  if (n.fin && corn) { P.push([-.10, .10, .085], [-.24, .02, .01], [-.27, -.03, -.35], [-.26, .0, -.80]); return P; }
  if (n.fin) { P.push([0, .005, z(.012)], [-.085, -.09, .075], [-.045, -.19, .035], [-.06, -.40, .05], [-.03, -.72, .05]); return P; }
  if (conPunta && corn) { const q = n.hechos.length % 4, [u, v] = n.punta, z = P.at(-1); if (q === 1 || q === 3) P.push([(z[0] + u) / 2, (z[1] + v) / 2 + (q === 1 ? -.03 : .03), .0]); P.push([u, v, .13], [u - .16, v * .8, .10], [u - .42, v * .6, -.05], [u - .58, v * .5, -.42]); return P; }
  if (conPunta) { const q = n.hechos.length % 4, d = q === 1 || q === 3 ? -.03 : f(.03); if (q === 1) P.push([(P.at(-1)[0] + n.punta[0]) / 2, Math.min(P.at(-1)[1], n.punta[1]) - .03, -.03]); if (q === 3) P.push([(P.at(-1)[0] + n.punta[0]) / 2, Math.max(P.at(-1)[1], n.punta[1]) + .012, -.03]); P.push([n.punta[0], n.punta[1], Math.max(.05, d + .03)]); const [u, v] = n.punta; P.push([u + .02, v - .10, .11], [u + .03, v - .5, .10]); }
  return P;
}
// Largar una amarra: el mismo ocho, al revés. Se quita vuelta a vuelta desde la última; luego se cobra el cabo.
export class Suelta {
  constructor(v = 2) { this.hechos = []; for (let i = 0; i < v * 4; i++) this.hechos.push(ORDEN[i % 4]); this.punta = [.22, .20]; this.total = this.hechos.length; this.cobrado = 0; this.fin = false; }
  get siguiente() { return this.hechos.at(-1) || null; }
  lleva(u, v) { this.punta = [Math.max(-.40, Math.min(.40, u)), Math.max(-.34, Math.min(.44, v))]; const s = this.siguiente; if (!s) return false; const [a, b] = N[s]; if (Math.hypot(this.punta[0] - a, this.punta[1] - b) < RADIO) { this.hechos.pop(); return true; } return false; }
}
export const firme = v => { const n = new Suelta(v); n.fin = true; return n; };
// El mismo cabo a medio quitar, sin saltos: quedan r hechos, con decimales. Es el camino entero de la amarra hecha, cortado donde toca; de ahí sale hacia la mano.
const ENTERO = (() => { const n = new Suelta(2), I = []; for (let k = 8; k >= 0; k--) { I[k] = trazado(n, false, true).length; n.hechos.pop(); } return { P: trazado(new Suelta(2), false, true), I }; })();
// la cornamusa es un huso tumbado, a lo largo de v: su grueso en cada punto. mano: dónde está el puño, [hacia dentro, a lo largo, alto]
const GRUESO = v => { const q = (v - .065) / .325; return Math.abs(q) < 1 ? .050 * Math.sqrt(1 - q * q) : 0; }, PUNTAS = [-.285, .415], lisa = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
export function queda(r, mano) {
  const { P, I } = ENTERO, a = Math.min(8, Math.max(0, r + .5 * lisa(r))), k = Math.min(7, Math.floor(a)), x = I[k] - 1 + (I[k + 1] - I[k]) * (a - k), i = Math.floor(x), t = x - i, l = P.slice(0, i + 1).map(p => [...p]); if (t > .02 && P[i + 1]) l.push(P[i].map((v, c) => v + (P[i + 1][c] - v) * t));
  // del corte a la mano va recto. Si en medio está la madera, el lazo se corre hacia la punta y sale por ella
  const c = [...l.at(-1)], dx = mano[0] - c[0], dz = mano[2] - c[2], u = Math.min(1, Math.max(0, -(c[0] * dx + c[2] * dz) / (dx * dx + dz * dz || 1))), cerca = Math.hypot(c[0] + dx * u, c[2] + dz * u), sale = (1 - lisa((cerca - .005) / .085)) * (r > .02 ? lisa(r * 3) : 0), lejos = PUNTAS[r >= 1 && c[1] > .065 ? 1 : 0], n = 16;
  let d = 0; for (let q = l.length - 1; q > 2; q--) { if (q < l.length - 1) d += Math.hypot(...l[q].map((v, e) => v - l[q + 1][e])); const w = sale * (1 - lisa(d / .22)); if (w <= 0) break; l[q] = [l[q][0], l[q][1] + (lejos - l[q][1]) * w, l[q][2]]; }
  for (let q = 1; q < n; q++) { const e = q / n, w = sale * (1 - lisa((e - u) / (1.02 - u))), v = c[1] + (mano[1] - c[1]) * e; l.push([c[0] + dx * e, v + (lejos - v) * w, c[2] + dz * e]); }
  // con la última vuelta fuera, el cabo solo puede pasar por encima; y se alisa, que un cabo tenso no hace picos
  const fuera = () => { for (const p of l.slice(3)) { const R = GRUESO(p[1]) + .016; if (R <= .016) continue; if (a < 1 && p[0] > -R && p[0] < .14) p[2] = Math.max(p[2], p[0] > 0 ? R : Math.sqrt(R * R - p[0] * p[0])); const h = Math.hypot(p[0], p[2]); if (h < R && h > 1e-4) { p[0] *= R / h; p[2] *= R / h; } } };
  fuera(); const liso = lisa((1.2 - a) / .5); if (liso > 0) for (let v = 0; v < 8; v++) { const A = l.map(p => [...p]), m = [...A, mano]; for (let q = 3; q < l.length; q++) for (let e = 0; e < 3; e++) l[q][e] = A[q][e] + ((m[q - 1][e] + m[q + 1][e]) / 2 - A[q][e]) * .5 * liso; fuera(); }
  return l; }
