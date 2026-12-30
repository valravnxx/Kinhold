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
