// Kinhold 2 — los puertos que hay (lógica pura): por dónde se anda en tierra, dónde se atraca y cómo entra el barco.
import A from './puerto_A.json' with { type: 'json' }; import D from './puerto_D.json' with { type: 'json' }; import G from './puerto_G.json' with { type: 'json' }; import { PUEBLOS } from './pueblo.js';
export const PUERTOS = [{ id: 'A', nombre: 'Puerto Aldaba', pueblo: PUEBLOS.A, ...A }, { id: 'D', nombre: 'Cala Garza', pueblo: PUEBLOS.D, ...D }, { id: 'G', nombre: 'Los Hornos', chico: true, pueblo: PUEBLOS.G, ...G }];
// chico: puerto pequeño. Todos los periféricos lo son, siempre (valravnx, 1 ene 2027): los barcos grandes fondean fuera y se va a tierra en bote
export const ABRIGO = PUERTOS.map(p => ({ x: p.x + Math.sin(p.rumbo) * 60, z: p.z + Math.cos(p.rumbo) * 60, r0: 190, r1: 640 }));
export function calma(x, z) { let m = 1; for (const a of ABRIGO) { const k = Math.min(1, Math.max(0, (Math.hypot(x - a.x, z - a.z) - a.r0) / (a.r1 - a.r0))), s = k * k * (3 - 2 * k); m = Math.min(m, .13 + .87 * s); } return m; }
export const alMundo = (p, x, z) => ({ x: p.x + Math.cos(p.rumbo) * x + Math.sin(p.rumbo) * z, z: p.z - Math.sin(p.rumbo) * x + Math.cos(p.rumbo) * z });
export const alPuerto = (p, x, z) => { const a = x - p.x, b = z - p.z, c = Math.cos(p.rumbo), s = Math.sin(p.rumbo); return { x: c * a - s * b, z: s * a + c * b }; };
export const YM = 1.655, YP = 1.62;
export const FONDEOS = [[52, 92], [74, 118], [52, 142], [98, 98], [92, 146], [70, 172]];   // donde esperan los barcos de quien está en el puerto
export const CAMPANA = { x: -1.1, z: 33.4 }, LLEGADA = { x: .6, z: 5 };
// almacen: dónde se está ya dentro [x0, z0, x1, z1] y la marca de su puerta
// lo de cada puerto para trabajar: el tablón, los montones de la carga, uno por atraque (dentro del almacén), quien ayuda, dónde espera (colgado del
// punto «en» de la ruta) y la ruta del montón a la punta del muelle
const SITIOS = [{ almacen: { en: [-99, -99, -30.2, 99], puerta: { x: -30, y: 4.4, z: -9.75 } }, tablon: { x: -4.4, z: -11.3, giro: .12 }, acopio: { x: -32.1, z: -12.1 }, acopios: [{ x: -32.1, z: -12.1, ante: [-32.9, -11.35] }, { x: -35.4, z: -12.1, ante: [-35.1, -11.05] }], ayudante: { nombre: 'Anselmo', x: -7.1, z: -10.3, giro: .5, en: 4 }, ruta: [[-32.9, -11.35], [-31.4, -9.8], [-28.4, -9.9], [-14, -10.2], [-6, -7], [.1, -1], [.1, 20], [.2, 42]] },
  { almacen: { en: [-99, -99, 99, -7.6], puerta: { x: 27.5, y: 4.4, z: -7.4 } }, tablon: { x: 4.6, z: -9.2, giro: -.14 }, acopio: { x: 25.42, z: -9.87 }, acopios: [{ x: 25.42, z: -9.87, ante: [26.42, -9.8] }, { x: 25.49, z: -12.27, ante: [26.59, -12.19] }], ayudante: { nombre: 'Inés', x: 7.4, z: -8.4, giro: -.5, en: 4 }, ruta: [[26.42, -9.8], [27.4, -8.6], [27.3, -5.6], [26.6, -3], [2, -3], [.1, -1], [.1, 20], [.2, 42]] },
  // Los Hornos: puerto pequeño; la carga, en la casa de la cal, tres escalones por encima de la calle
  { almacen: { en: [-28.6, -16.6, -15.4, -9.2], puerta: { x: -19.6, y: 4.5, z: -8.4 } }, tablon: { x: 5.4, z: -9.6, giro: -.16 }, acopio: { x: -19.7, z: -13.5, y: .38 }, acopios: [{ x: -21.3, z: -13.2, y: .38, ante: [-20.6, -12.1] }, { x: -19.5, z: -13.6, y: .38, ante: [-19.5, -12.3] }], ayudante: { nombre: 'Celedonio', x: -5.2, z: -8.2, giro: .5, en: 4 }, ruta: [[-19.5, -12.3], [-19.6, -8.4], [-19.6, -6.3], [-14, -5.6], [-3, -4.2], [.1, -1], [.1, 20], [.2, 42]] }];
// El muelle de los pescadores (valravnx, 1 ene 2027): aparte del de la carga y con barcos a un solo lado, el atraque 2. x, z: su origen; giro: hacia dónde sale; z0, z1: de dónde a
// dónde tiene tablas; noray: a qué altura están los suyos. entra y sale: por dónde se llega y por dónde se sale ciando, en medidas del puerto; acopio y ruta: lo que se descarga y el camino
const PI_ = Math.PI;
const MUELLE2 = [{ x: -169.2, z: 44.7, giro: 80 * PI_ / 180, z0: 19, z1: 61, noray: [36, 60.2], entra: [[16, 168], [-14, 122], [-52, 88]], lejos: 20, cia: 34, vira: [24, 90], avante: [[34, 60], [[-26, 104], [0, 140], [12, 172]]], acopio: { x: -154.9, z: 36.4, ante: [-154.2, 37.6] }, ruta: [[-154.2, 37.6], [-152.6, 44.5], [-150.6, 48.0]] },
  { x: -57.1, z: -17.6, giro: -.5934, z0: 0, z1: 68.8, noray: [36.1, 55.7], entra: [[-20, 186], [-70, 180], [-116, 150], [-134, 112], [-126, 76]], lejos: 20, cia: 48, vira: [24, -90], avante: [[60, -4], [[-112, 86], [-84, 107], [-58, 130], [-34, 158], [-14, 190]]], acopio: { x: -52.6, z: -14.2, ante: [-54.0, -14.0] }, ruta: [[-54.0, -14.0], [-56.4, -15.2]] }, null];
const girado = (M, x, z) => { const c = Math.cos(M.giro), s = Math.sin(M.giro); return [M.x + c * x + s * z, M.z - s * x + c * z]; };
SITIOS.forEach((s, i) => { Object.assign(PUERTOS[i], s); const M = PUERTOS[i].muelle2 = MUELLE2[i]; if (!M) return; PUERTOS[i].acopios.push(M.acopio); M.p = (x, z) => girado(M, x, z); PUERTOS[i].norays = [...PUERTOS[i].norays, ...[1, -1].flatMap(l => M.noray.map(z => { const q = M.p(l * 1.86, z); return [q[0], 2.08, q[1]]; }))]; });
// dónde está un atraque, en medidas del puerto: el sitio del barco y, con en(u, dz), un punto del muelle a u metros del centro, hacia el barco. Del 0 y el 1, los del muelle de la carga; el 2, el de los pescadores
const ATR = new Map();
export function atraqueDe(F, i, k) { const id = F.tipo + i + ',' + k; let a = ATR.get(id); if (a) return a; const M = k === 2 && PUERTOS[i].muelle2, A = F.ATRAQUES[M ? 1 : k === 2 ? 1 : k]; a = { ...A, k, en: (u, dz = 0) => { const q = M ? M.p(u * A.lado, A.pas + dz) : [u * A.lado, A.pas + dz]; return { x: q[0], z: q[1] }; }, al: (u, z) => { const q = M ? M.p(u, z) : [u, z]; return { x: q[0], z: q[1] }; }, gira: M ? M.giro : 0 }; if (M) { const q = M.p(A.x, A.z); Object.assign(a, { x: q[0], z: q[1], giro: A.giro + M.giro, proa: 4 + A.proa, popa: 4 + A.popa }); } ATR.set(id, a); return a; }
// si un punto está sobre las tablas de algún muelle
export const enMuelle = (P, x, z) => { if (Math.abs(x) < 2.6 && z < 70) return true; const M = P.muelle2; if (!M) return false; const c = Math.cos(M.giro), s = Math.sin(M.giro), a = x - M.x, b = z - M.z, u = c * a - s * b, w = s * a + c * b; return Math.abs(u) < 2.6 && w > M.z0 && w < M.z1 + .6; };
// de la carga al barco, por tierra
export const rutaA = (P, k) => k === 2 && P.muelle2 ? [...P.muelle2.ruta, ...[Math.max(P.muelle2.z0, 2), 28, 42].map(z => P.muelle2.p(0, z))] : P.ruta;
const R = .26;
// p.y: a qué altura está; en el pueblo hay pisos, y sin saberla se supone a ras de plaza
const plano = p => p.z > -2 ? YM : p.z > -7.5 ? YP + .015 : YP; export const sueloTierra = (p, P) => { if (!P?.pueblo) return plano(p); const h = P.pueblo.piso(p.x, p.z, (p.y ?? YM + .03) - YM); return h < -90 ? YM : YM + h; };
export function andaTierra(P, p, dx, dz, carro) {   // carro: sin atravesar la carreta de bueyes
  if (P.pueblo) { const q = P.pueblo.andaPueblo({ x: p.x, z: p.z, y: (p.y ?? YM + .03) - YM }, dx, dz, carro && P.carro ? [...P.circ, ...P.carro] : P.circ); return { x: q.x, z: q.z, y: q.y + YM }; }
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)); let x = p.x, z = p.z;
  for (let k = 0; k < n; k++) { x += dx / n; z += dz / n;
    for (const [a, b, ry, w, d] of P.cajas) { const c = Math.cos(ry), s = Math.sin(ry), u = c * (x - a) - s * (z - b), v = s * (x - a) + c * (z - b), W = w + R, D2 = d + R; if (Math.abs(u) < W && Math.abs(v) < D2) { const e = W - Math.abs(u), f = D2 - Math.abs(v); let q = u, t = v; if (e < f) q = Math.sign(u) * W; else t = Math.sign(v) * D2; x = a + c * q + s * t; z = b - s * q + c * t; } }
    for (const [a, b, r] of carro && P.carro ? [...P.circ, ...P.carro] : P.circ) { const u = x - a, v = z - b, q = Math.hypot(u, v), m = r + R; if (q < m) { const k2 = q > 1e-4 ? m / q : 0; x = a + (q > 1e-4 ? u * k2 : m); z = b + v * k2; } }
    // el muelle y la plaza
    if (z > -1.75) x = Math.max(-2.12, Math.min(2.12, x)); z = Math.min(69.4, z); if (z <= -1.75) { x = Math.max(-55, Math.min(55, x)); z = Math.max(-33, z); if (Math.abs(x) > 2.12) z = Math.min(z, -1.85); } }
  return { x, z, y: plano({ x, z }) };
}
// ---- maniobras del práctico: un recorrido suave en coordenadas del puerto
export function recorrido(pts) {
  const P = [], n = pts.length, g = i => pts[Math.max(0, Math.min(n - 1, i))]; for (let i = 0; i < n - 1; i++) for (let k = 0; k < 24; k++) { const t = k / 24, a = g(i - 1), b = g(i), c = g(i + 1), d = g(i + 2), f = q => .5 * (2 * b[q] + (c[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * c[q] - d[q]) * t * t + (3 * b[q] - a[q] - 3 * c[q] + d[q]) * t ** 3); P.push([f(0), f(1)]); } P.push(pts[n - 1]);
  const S = [0]; for (let i = 1; i < P.length; i++) S.push(S[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); const L = S.at(-1);
  const en = s => { s = Math.max(0, Math.min(L, s)); let a = 0, b = S.length - 1; while (b - a > 1) { const m = (a + b) >> 1; if (S[m] <= s) a = m; else b = m; } const k = (s - S[a]) / Math.max(1e-6, S[b] - S[a]); return { x: P[a][0] + (P[b][0] - P[a][0]) * k, z: P[a][1] + (P[b][1] - P[a][1]) * k }; };
  return { L, en, rumbo(s) { const a = en(s - 1.5), b = en(s + 1.5); return Math.atan2(b.x - a.x, b.z - a.z); } };
}
// un trozo de circunferencia, en puntos: centro, radio y de qué ángulo a cuál (0 mira al mar, 90 a la derecha)
const arco = (cx, cz, r, a, b, n = Math.ceil(Math.abs(b - a) / 4)) => Array.from({ length: n + 1 }, (_, i) => { const t = (a + (b - a) * i / n) * Math.PI / 180; return [cx + Math.sin(t) * r, cz + Math.cos(t) * r]; });
// F: la ficha del barco; cuanto más ancho, más separado del muelle
const cerca = (F, l, n, m = 99) => { const e = F.separa - 5.72; return l.map(([x, z], i) => [i >= n && i < m ? x + Math.sign(x) * e : x, z]); };
// Las maniobras, con giros abiertos (valravnx, 1 ene 2027): 20 m de radio o más para entrar y 24 para salir; antes daban la vuelta en 6, menos que su eslora.
// Un barco que tiene que quedar con la proa al mar da la vuelta fuera, pasada la punta del muelle, y entra ciando; el que está con la proa a tierra sale ciando.
// Cada tramo: sus puntos y si se anda hacia atrás. Los puntos se reparten cada 4 m para que la curva no se encoja en los codos
const parejo = l => { const o = [l[0]]; let r = 0; for (let i = 1; i < l.length; i++) { const [a, b] = [l[i - 1], l[i]], d = Math.hypot(b[0] - a[0], b[1] - a[1]); let t = 4 - r; while (t < d - .01) { o.push([a[0] + (b[0] - a[0]) * t / d, a[1] + (b[1] - a[1]) * t / d]); t += 4; } r = d - (t - 4); } const u = l.at(-1), q = o.at(-1); if (o.length > 1 && Math.hypot(u[0] - q[0], u[1] - q[1]) < 2) o.pop(); o.push(u); return o; };
// Por unos puntos de paso, rectas unidas con trozos de circunferencia: de radio R o, si no hay sitio, del mayor que quepa. Así un barco que llega de cualquier sitio no hace quiebros
export const curva = (pts, R = 42) => { const l = pts.filter((p, i) => !i || Math.hypot(p[0] - pts[i - 1][0], p[1] - pts[i - 1][1]) > .5), n = l.length, o = [l[0]]; let rm = 1e9; for (let i = 1; i < n - 1; i++) { const [a, b, c] = [l[i - 1], l[i], l[i + 1]], u = Math.hypot(b[0] - a[0], b[1] - a[1]), w = Math.hypot(c[0] - b[0], c[1] - b[1]), d = [(b[0] - a[0]) / u, (b[1] - a[1]) / u], e = [(c[0] - b[0]) / w, (c[1] - b[1]) / w], g = Math.atan2(e[0] * d[1] - e[1] * d[0], d[0] * e[0] + d[1] * e[1]), t = Math.tan(Math.abs(g) / 2); if (t < .004) { o.push(b); continue; } const r = Math.min(R, Math.min(i > 1 ? u / 2 : u - 1, i < n - 2 ? w / 2 : w - 1) / t), m = Math.ceil(Math.abs(g) * r / 2.5) + 1, k = Math.sign(g), N = [d[1] * k, -d[0] * k], q = [b[0] - d[0] * r * t, b[1] - d[1] * r * t]; rm = Math.min(rm, r);
  for (let j = 0; j <= m; j++) { const f = Math.abs(g) * j / m; o.push([q[0] + d[0] * r * Math.sin(f) + N[0] * r * (1 - Math.cos(f)), q[1] + d[1] * r * Math.sin(f) + N[1] * r * (1 - Math.cos(f))]); } } o.push(l.at(-1)); const P = parejo(o); P.rm = rm; return P; };
// llega de (x, z) a los puntos de paso l; si el primero obliga a revolverse, se lo salta. fin: lo que ya no se puede saltar
const llega = (x, z, l, fin) => { let m = null; for (let i = 0; i <= l.length; i++) { const P = curva([[x, z], ...l.slice(i), ...fin]); if (P.rm >= 24) return P; if (!m || P.rm > m.rm + 2) m = P; } return m; };
export function tramos(...T) { const l = T.map(([pts, cia, hecho]) => ({ r: recorrido(hecho ? pts : parejo(pts)), cia })); let L = 0; for (const t of l) { t.de = L; L += t.r.L; } const cual = s => { let i = 0; while (i < l.length - 1 && s >= l[i + 1].de) i++; return l[i]; };
  return { L, en: s => { const t = cual(s); return t.r.en(s - t.de); }, rumbo: s => { const t = cual(s); return t.r.rumbo(s - t.de) + (t.cia ? Math.PI : 0); }, cia: s => !!cual(s).cia, lleva: s => s - cual(s).de, queda: s => { const t = cual(s); return t.de + t.r.L - s; } }; }
const DENTRO0 = [[5.72, 138], [5.72, 48]];
// al entrar y al salir, el casco no pasa por encima del muelle: se aparta de lado lo que haga falta. Devuelve la x del barco ya librada.
// Se mira el ancho del casco a la altura del tablado, a lo largo de toda la eslora
const CASCO = new Map(), costado = F => { let l = CASCO.get(F.tipo); if (l) return l; const M = F.M, N = 40; l = []; for (let i = 0; i <= N; i++) { let w = 0; M.manga.forEach((f, j) => { const y = M.y0 + (M.y1 - M.y0) * j / (M.manga.length - 1); if (y < .9 || y > 2.3) return; const u = i / N * (f.length - 1), a = Math.min(f.length - 2, Math.floor(u)); w = Math.max(w, f[a] + (f[a + 1] - f[a]) * (u - a)); }); if (w > .05) l.push([w, M.z0 + (M.z1 - M.z0) * i / N]); } CASCO.set(F.tipo, l); return l; };
export function libra(F, x, z, giro) { const c = Math.cos(giro), s = Math.sin(giro), g = x < 0 ? -1 : 1, li = v => Math.max(0, Math.min(1, v)); let m = 0; for (const [w, l] of costado(F)) for (const a of [-w, w]) { const X = x + c * a + s * l, Z = z - s * a + c * l, k = Math.min(li((73 - Z) / 3), li((Z + 4) / 3)); if (k > 0) m = Math.max(m, (2.5 - X * g) * k); } return x + g * m; }
export const desdeFondeo = (F, k, x, z) => k === 0 ? tramos([curva([[x, z], ...(z > 95 ? [[46, 91]] : []), [5.72, 91], [5.72, 138]], 24), false, true], [cerca(F, DENTRO0, 1), true]) : tramos([curva([[x, z], [20, 152], ...cerca(F, [[-6.2, 122], [-5.72, 46]], 1)], 34), false, true]);
// el muelle de los pescadores: se entra de frente, con la proa a tierra, y se sale ciando hasta tener sitio para dar la vuelta
const A2 = (F, P) => { const A = atraqueDe(F, PUERTOS.indexOf(P), 2), M = P.muelle2, d = [Math.sin(M.giro), Math.cos(M.giro)]; return { A, M, d, q: s => [A.x + d[0] * s, A.z + d[1] * s] }; };
const entra2 = (F, P, x, z) => { const { A, M, q } = A2(F, P); return tramos([llega(x, z, M.entra.filter(([a, b]) => Math.hypot(a - A.x, b - A.z) < Math.hypot(x - A.x, z - A.z) - 20), [q(M.lejos + 10), [A.x, A.z]]), false, true]); };
const sale2 = (F, P) => { const { A, M, d, q } = A2(F, P), g = Math.atan2(d[0], d[1]), [r, gi] = M.vira, l = Math.sign(gi), c0 = q(M.cia), n = g + l * PI_ / 2, c = [c0[0] + Math.sin(n) * r, c0[1] + Math.cos(n) * r], gr = a => a * 180 / PI_, a0 = n - PI_, atras = [[A.x, A.z], q(M.cia / 2), ...arco(c[0], c[1], r, gr(a0), gr(a0) + gi)], e = atras.at(-1), h = g + gi * PI_ / 180 + PI_, [r2, g2] = M.avante[0], l2 = Math.sign(g2), m = h + l2 * PI_ / 2, c2 = [e[0] + Math.sin(m) * r2, e[1] + Math.cos(m) * r2], b0 = m - PI_; return tramos([atras, true], [curva([...arco(c2[0], c2[1], r2, gr(b0), gr(b0) + g2), ...M.avante[1]], 60)]); };
export const desdeMar = (F, k, x, z, P) => { if (k === 2 && P?.muelle2) return entra2(F, P, x, z); return k ? tramos([llega(x, z, [[-14, 200]], cerca(F, [[-6.6, 108], [-5.72, 46]], 1)), false, true]) : tramos([llega(x, z, [[42, 205]], [[42, 134], ...arco(21, 105, 21, 90, 270), [0, 114], [5.72, 130], [5.72, 138]]), false, true], [cerca(F, DENTRO0, 1), true]); };
const SALE1 = [[[-5.72, 46], [-6, 62], [-6.6, 80], ...arco(-36.6, 92, 30, 90, 0)], [...arco(-36.6, 152, 30, 180, 90), [-6.6, 176]]];
export const salir = (F, k, P) => k === 2 && P?.muelle2 ? sale2(F, P) : k === 0 ? recorrido(cerca(F, [[5.72, 48], [6.1, 60], [8, 82], [12, 118], [14, 160]], 0, 2)) : tramos([cerca(F, SALE1[0], 0, 2), true], [SALE1[1]]);
export const bocaDe = i => alMundo(PUERTOS[i], 20, 190);
// el tablón de anuncios, de punta a punta, y el montón de la carga ocupan sitio
for (const p of PUERTOS) { const { x, z, giro } = p.tablon; for (const k of [-.86, -.43, 0, .43, .86]) p.circ.push([x + Math.cos(giro) * k, z - Math.sin(giro) * k, .2]); for (const a of p.acopios) p.circ.push([a.x, a.z, .6]); }
