// Kinhold 2 — labrar una costilla: lo que le pasa a la madera con cada golpe. Sin dibujo: se prueba solo.
// x a lo largo de la pieza (0 a L), alturas en metros. t: la línea marcada; h: la cara que se labra; g: por dónde va la veta; b: la cara de abajo.
export const L = 1.9, N = 304, DX = L / N, GRUESO = .19;
export const lim = (x, a, b) => Math.max(a, Math.min(b, x)), mez = (a, b, k) => a + (b - a) * k, sua = x => { x = lim(x, 0, 1); return x * x * (3 - 2 * x); };
export const azar = s => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
// las tres piezas: la de la manga, arco parejo; la del pantoque, cerrada por una punta; la de popa, que se vuelve hacia dentro
export const PIEZAS = ['arco', 'pantoque', 'revés'];
const FORMAS = [u => .17 * (1 - (2 * u - 1) ** 2), u => .24 * (1 - ((1 - u) ** 2.6) * 1.0 - .62 * u ** 2 * .55), u => .11 * Math.sin((u * 1.18 - .09) * Math.PI * 2) * (.75 + .25 * u) + .03 * u];
export const OK = .016, MELLA = .011, FUERA = .044;   // lo que puede sobrar, lo que ya es un hueco y lo que echa a perder la pieza
/** facil: la primera pieza, con la veta derecha. Las demás traen la veta revuelta, y hay que mirarla */
export function nuevaPieza(tipo, sem, facil = false) {
  const r = azar(sem), vol = r() < .5, k = .70 + .24 * r(), f = u => FORMAS[tipo](vol ? 1 - u : u) * k, A = () => new Float64Array(N + 1), W = { tipo, sem, facil, t: A(), h: A(), g: A(), b: A(), h0: A(), marca: A(), raja: A(), golpes: 0, tiempo: 0, mellas: 0, mala: false, hecha: false };
  const onda = facil ? 0 : .026 + .016 * r(), vu = .8 + .7 * r(), fa = r() * 6.3, u0 = .17, u1 = .83, y0 = f(u0), y1 = f(u1), rec = .30 + .25 * r(), o = [1, 2, 3, 5].map(() => r() * 6.3), al = [.028, .017, .013, .007], so = .076 + .014 * r();
  for (let i = 0; i <= N; i++) { const u = i / N, c = f(u) - mez(y0, y1, (u - u0) / (u1 - u0)); W.t[i] = GRUESO + c; W.b[i] = c; W.g[i] = c * rec + onda * Math.sin(fa + vu * 6.3 * u); let e = so; [1, 2, 3, 5].forEach((q, j) => { e += al[j] * Math.sin(o[j] + q * 6.3 * u); }); W.h[i] = W.h0[i] = W.t[i] + Math.max(.032, e); }
  W.pend = 0; mide(W); W.pend0 = W.pend; return W;
}
export const aI = x => lim(x / DX, 0, N), en = (a, x) => { const f = aI(x), i = Math.min(N - 1, Math.floor(f)); return mez(a[i], a[i + 1], f - i); };
const llana = (a, x, r = 5) => { const i = Math.round(aI(x)); let s = 0, n = 0; for (let j = Math.max(0, i - r); j <= Math.min(N, i + r); j++) { s += a[j]; n++; } return s / n; };
/** el corte que haría un golpe: desde x hacia d (±1), con fuerza p (0-1). Devuelve la cara que dejaría y si raja */
export function corte(W, x, d, p, limpio = false) {
  p = lim(p, 0, 1); const largo = .11 + .32 * p, hondo = .007 + .056 * p ** 1.15, x1 = x + d * largo, ya = llana(W.h, x), yb = llana(W.h, lim(x1, 0, L)), vetaA = llana(W.g, x), vetaB = llana(W.g, lim(x1, 0, L));
  // a contrapelo: la cara sube más que la veta en el sentido del golpe, y la raja sigue la veta por debajo
  const contra = ((yb - ya) - (vetaB - vetaA)) / Math.max(.05, Math.abs(lim(x1, 0, L) - x)), raja = limpio ? 0 : sua((contra - .008) / .04) * sua((p - .06) / .20), fin = largo * (1 + .55 * raja), C = [];
  for (let i = 0; i <= N; i++) { const s = (i * DX - x) * d; if (s < -.012 || s > fin) continue; const u = lim(s / largo, 0, 1), q = Math.sin(Math.PI * Math.min(1, u) ** .62), base = mez(ya, yb, lim(s / largo, 0, 1)); let y = base - hondo * q; if (raja > 0) { const z = lim(s / fin, 0, 1); y -= raja * ((W.facil ? .9 : 1.2) * contra * s + (W.facil ? .045 : .070) * p) * Math.sin(Math.PI * z ** 1.25); } if (raja > 0 && W.facil) y = Math.max(y, Math.min(base - hondo * q, W.t[i] - .034)); C.push([i, y]); }   // en la primera pieza, una sola raja no la echa a perder
  return { C, raja, contra, largo, hondo, x, d, p };
}
export function golpea(W, x, d, p) {
  const c = corte(W, x, d, p), r = azar((W.sem + W.golpes * 977) >>> 0), ru = new Float64Array(N + 1); { let i = 0, v = r(); while (i <= N) { const n = 2 + Math.floor(r() * 11), w = r() ** 1.5; for (let k = 0; k < n && i <= N; k++, i++) ru[i] = mez(v, w, k / n); v = w * .25; } } let qui = 0, i0 = N, i1 = 0, ym = -9; W.golpes++;
  for (const [i, y0] of c.C) { const y = y0 - (c.raja > .2 ? c.raja * .009 * ru[i] : 0); if (y < W.h[i]) { const q = W.h[i] - y; qui += q * DX; W.h[i] = y; W.marca[i] = W.golpes; W.raja[i] = Math.max(W.raja[i] * .4, c.raja > .2 ? c.raja : 0); i0 = Math.min(i0, i); i1 = Math.max(i1, i); ym = Math.max(ym, q); } }
  mide(W); return { ...c, quita: qui, i0, i1, alto: Math.max(0, ym) };
}
export function mide(W) {
  let pend = 0, mal = 0, fue = 0, run = 0, zonas = 0; for (let i = 0; i <= N; i++) { const s = W.h[i] - W.t[i]; if (s > OK) pend++; if (s < -MELLA) { run++; if (run === 6) zonas++; } else run = 0; fue = Math.max(fue, -s); } W.pend = pend / (N + 1); W.mellas = zonas; W.fuera = fue; void mal;
  W.mala = fue > FUERA || zonas > 2; W.hecha = !W.mala && pend <= 2; return W;
}
