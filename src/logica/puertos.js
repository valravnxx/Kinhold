// Kinhold 2 — los puertos que hay (lógica pura): por dónde se anda en tierra, dónde se atraca y cómo entra el barco.
import A from './puerto_A.json' with { type: 'json' }; import D from './puerto_D.json' with { type: 'json' }; import G from './puerto_G.json' with { type: 'json' }; import C from './puerto_C.json' with { type: 'json' }; import K from './puerto_K.json' with { type: 'json' }; import { PUEBLOS } from './pueblo.js';
export const PUERTOS = [{ id: 'A', nombre: 'Puerto Aldaba', pueblo: PUEBLOS.A, ...A }, { id: 'D', nombre: 'Cala Garza', pueblo: PUEBLOS.D, ...D }, { id: 'G', nombre: 'Los Hornos', chico: true, pueblo: PUEBLOS.G, ...G }, { id: 'C', nombre: 'El Carenero', chico: true, pueblo: PUEBLOS.C, ...C }, { id: 'K', nombre: 'Los Corrales', chico: true, pueblo: PUEBLOS.K, ...K }];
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
  { almacen: { en: [-28.6, -16.6, -15.4, -9.2], puerta: { x: -19.6, y: 4.5, z: -8.4 } }, tablon: { x: 5.4, z: -9.6, giro: -.16 }, acopio: { x: -19.7, z: -13.5, y: .38 }, acopios: [{ x: -21.3, z: -13.2, y: .38, ante: [-20.6, -12.1] }, { x: -19.5, z: -13.6, y: .38, ante: [-19.5, -12.3] }], ayudante: { nombre: 'Celedonio', x: -5.2, z: -8.2, giro: .5, en: 4 }, ruta: [[-19.5, -12.3], [-19.6, -8.4], [-19.6, -6.3], [-14, -5.6], [-3, -4.2], [.1, -1], [.1, 20], [.2, 42]] },
  // El Carenero: la carga, en la casa de pertrechos
  { almacen: { en: [10.0, -15.2, 20.6, -9.2], puerta: { x: 15.46, y: 4.2, z: -9.81 } }, tablon: { x: 4.2, z: -12.2, giro: -0.16 }, acopio: { x: 18.92, z: -12.19, y: -0.16 }, acopios: [{ x: 18.92, z: -12.19, y: -0.16, ante: [17.7, -11.59] }, { x: 18.78, z: -10.79, y: -0.16, ante: [17.5, -11.02] }], ayudante: { nombre: 'Matilde', x: -3.2, z: -8.6, giro: 0.5, en: 4 }, ruta: [[17.7, -11.59], [15.46, -9.81], [15.2, -8.33], [7, -8.6], [1.2, -6.6], [.1, -1], [.1, 20], [.2, 42]] },
  // Los Corrales: en la bodega del muelle
  { almacen: { en: [10.6, -18.8, 23.4, -10.2], puerta: { x: 15.5, y: 4.3, z: -11.03 } }, tablon: { x: 4.4, z: -12.4, giro: -0.16 }, acopio: { x: 19.64, z: -12.41, y: -0.12 }, acopios: [{ x: 19.64, z: -12.41, y: -0.12, ante: [18.28, -12.1] }, { x: 13.86, z: -16.56, y: -0.12, ante: [14.73, -15.63] }], ayudante: { nombre: 'Crisanto', x: -3.2, z: -8.6, giro: 0.5, en: 4 }, ruta: [[18.28, -12.1], [15.5, -11.03], [15.29, -9.55], [8.5, -7.6], [1.2, -6.4], [.1, -1], [.1, 20], [.2, 42]] }];
SITIOS.forEach((s, i) => Object.assign(PUERTOS[i], s));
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
// F: la ficha del barco; cuanto más ancho, más separado del muelle
const cerca = (F, l, n, m = 99) => { const e = F.separa - 5.72; return l.map(([x, z], i) => [i >= n && i < m ? x + Math.sign(x) * e : x, z]); };
const ENTRAR = [[[33, 78], [29, 54], [23, 38], [14.5, 32], [7.6, 36], [6.0, 42.5], [5.72, 48]], [[-10, 88], [-6.6, 68], [-5.8, 56], [-5.72, 46]]], entrar = (F, k) => cerca(F, ENTRAR[k], k ? 0 : 3);
// al entrar y al salir, el casco no pasa por encima del muelle: se aparta de lado lo que haga falta. Devuelve la x del barco ya librada.
// Se mira el ancho del casco a la altura del tablado, a lo largo de toda la eslora
const CASCO = new Map(), costado = F => { let l = CASCO.get(F.tipo); if (l) return l; const M = F.M, N = 40; l = []; for (let i = 0; i <= N; i++) { let w = 0; M.manga.forEach((f, j) => { const y = M.y0 + (M.y1 - M.y0) * j / (M.manga.length - 1); if (y < .9 || y > 2.3) return; const u = i / N * (f.length - 1), a = Math.min(f.length - 2, Math.floor(u)); w = Math.max(w, f[a] + (f[a + 1] - f[a]) * (u - a)); }); if (w > .05) l.push([w, M.z0 + (M.z1 - M.z0) * i / N]); } CASCO.set(F.tipo, l); return l; };
export function libra(F, x, z, giro) { const c = Math.cos(giro), s = Math.sin(giro), g = x < 0 ? -1 : 1, li = v => Math.max(0, Math.min(1, v)); let m = 0; for (const [w, l] of costado(F)) for (const a of [-w, w]) { const X = x + c * a + s * l, Z = z - s * a + c * l, k = Math.min(li((73 - Z) / 3), li((Z + 4) / 3)); if (k > 0) m = Math.max(m, (2.5 - X * g) * k); } return x + g * m; }
export const desdeFondeo = (F, k, x, z) => k === 0 ? recorrido([[x, z], [42, 88], ...entrar(F, 0)]) : recorrido([[x, z], [40, 112], [14, 124], [-8, 110], ...entrar(F, 1)]);
export const desdeMar = (F, k, x, z) => { const X = k ? -16 : 36, d = Math.hypot(x - X, z - 130), m = []; if (d > 60) m.push([(x + X) / 2, Math.max(150, (z + 175) / 2)]); return recorrido([[x, z], ...m, [X, 122], ...entrar(F, k)]); };
// en Los Hornos la orilla está más cerca y la vuelta se da más corta, para no tocar fondo
const CORTA = [[-5.72, 46], [-6.4, 43], [-9.6, 39.5], [-15.5, 39.5], [-21.5, 44], [-25, 54], [-27, 84], [-22, 122], [-18, 160]];
export const salir = (F, k, P) => k === 0 ? recorrido(cerca(F, [[5.72, 48], [6.1, 60], [8, 82], [12, 118], [14, 160]], 0, 2)) : P?.id === 'G' ? recorrido(cerca(F, CORTA, 0, 3)) : recorrido(cerca(F, [[-5.72, 46], [-6.2, 40], [-9.5, 31], [-17, 27], [-25, 33], [-28, 50], [-27, 84], [-22, 122], [-18, 160]], 0, 4));
export const bocaDe = i => alMundo(PUERTOS[i], 20, 190);
// el tablón de anuncios, de punta a punta, y el montón de la carga ocupan sitio
for (const p of PUERTOS) { const { x, z, giro } = p.tablon; for (const k of [-.86, -.43, 0, .43, .86]) p.circ.push([x + Math.cos(giro) * k, z - Math.sin(giro) * k, .2]); for (const a of p.acopios) p.circ.push([a.x, a.z, .6]); }
