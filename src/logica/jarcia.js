// Kinhold 2 — subir a la cofa por fuera de los obenques, en cualquier barco y cuando se quiera (lógica pura). No es una faena: se sube, se
// para, se baja. Todo el camino es una sola línea, de la cubierta a la cofa, y quien sube está en un punto de ella: h, en metros. De h salen el
// cuerpo, cada mano y cada pie, siempre en su escalón o en su obenque, igual para todos y también hacia abajo. El servidor solo mira h.
// Coordenadas del barco: x babor, y arriba, z proa. Se escribe la banda de babor (lado 1); la de estribor es su espejo.
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), mez = (a, b, k) => a + (b - a) * k, sua = x => { x = lim(x, 0, 1); return x * x * (3 - 2 * x); }, PI = Math.PI;
export const SUBE = .72, SUBE_YA = 1.05, SUBE_MAX = 1.35, PASO = .38;   // metros por segundo: a paso normal, con prisa y lo que admite el servidor
const serie = (a, n) => Array.from({ length: n }, (_, k) => a + PASO * k);
// ob: por dónde pasa cada obenque (la vigota de arriba), de proa a popa; tope: donde se juntan; esc: altura de cada escalón, los mismos que saca el
// modelo (arte/subida.py); piso: suelo de la cofa; R: su radio; xt: el asidero de hierro; yd, yr, xr, xt_: cubierta, regala y tojino en ese sitio
const DATOS = {
  cuter: { ob: [[2.730, 2.653, 1.572], [2.732, 2.633, 1.014], [2.731, 2.619, .456], [2.725, 2.610, -.103]], tope: [.10, 10.2, 1.85], esc: serie(3.07, 19), piso: 10.44, zm: 1.9, R: .92, xt: .215, corte: -.36, mastil: [.13, .27, .10], zd: 1.91, xd: 2.20, yd: 1.442, yr: 2.401, xr: 2.607, tojino: 2.52, junta: [.10, .45] },
  balandra: { ob: [[3.596, 3.109, 2.867], [3.610, 3.088, 2.261], [3.615, 3.071, 1.655], [3.616, 3.057, 1.048]], tope: [.11, 14.35, 3.0], esc: [3.30, 3.575, ...serie(3.85, 27)], piso: 14.30, zm: 3.1, R: .98, xt: .245, corte: -.36, mastil: [.16, .31, .12], zd: 3.17, xd: 2.98, yd: 1.780, yr: 2.809, xr: 3.427, tojino: 3.35, junta: [.10, .45] },
  urca: { ob: [[3.418, 3.490, -1.167], [3.418, 3.493, -1.581], [3.420, 3.503, -3.070], [3.421, 3.506, -3.486]], tope: [.12, 13.55, -.95], esc: serie(3.756, 25), piso: 13.43, zm: -.9, R: 1.06, xt: .24, corte: -9, mastil: [.19, .335, .15], zd: -.82, xd: 2.80, yd: 2.102, yr: 3.181, xr: 3.183, tojino: 3.13, junta: [.40, .50] },
  bergantin: { ob: [[3.585, 3.126, -2.473], [3.582, 3.133, -2.940], [3.578, 3.139, -3.407], [3.573, 3.145, -3.874]], tope: [.12, 11.75, -2.8], esc: serie(3.395, 21), piso: 11.63, zm: -2.75, R: .96, xt: .24, corte: -9, mastil: [.18, .325, .15], zd: -2.09, xd: 3.02, yd: 1.750, yr: 2.829, xr: 3.415, tojino: 3.31, junta: [.10, .45] },
  fragata: { ob: [[4.283, 3.321, -1.220], [4.282, 3.323, -1.833], [4.282, 3.323, -2.446], [4.282, 3.323, -3.059]], tope: [.12, 13.35, -1.55], esc: serie(3.573, 24), piso: 13.23, zm: -1.50, R: 1.05, xt: .24, corte: -9, mastil: [.20, .35, .165], zd: -.84, xd: 3.74, yd: 1.801, yr: 3.030, xr: 4.124, tojino: 4.03, junta: [.10, .45] } };
const VUELO = .34, BOCA = [.29, .66, -.34, .30], CUERPO = .20;   // VUELO: lo que dura en el aire una mano o un pie, en metros de subida; BOCA: la boca de lobo
export function crearJarcia(tipo) {
  const D = DATOS[tipo === 'cuter_liso' ? 'cuter' : tipo]; if (!D) return null; const { ob, tope: T, esc: E, piso: Y1, zm } = D, N = E.length, en = (i, y) => { const k = (y - ob[i][1]) / (T[1] - ob[i][1]); return [mez(ob[i][0], T[0], k), mez(ob[i][2], T[2], k)]; }, xs = y => (en(0, y)[0] + en(3, y)[0]) / 2, pend = (ob[1][0] - T[0]) / (T[1] - ob[1][1]), TITA = Math.atan(pend), dir = [-Math.sin(TITA), Math.cos(TITA), 0];
  // el centro de quien sube: abajo, entre los dos primeros obenques; más arriba, en medio de todos
  const centro = y => { const a = (en(0, y)[1] + en(1, y)[1]) / 2, b = (en(0, y)[1] + en(3, y)[1]) / 2; return mez(a, b, sua(((y - E[0]) / (T[1] - E[0]) - D.junta[0]) / D.junta[1])); };
  // ---- la línea: s de cada cosa. A es el lado de proa, el que toca el primer obenque; B, el de popa
  const S0 = 1.72, sE = E.map(y => S0 + y - E[0]), sN = sE[N - 1], yT = E[N - 1], L = sN + 1.55, z0 = en(0, D.yr)[1], xc = y => xs(y) + .19;
  const alto = s => s < sE[1] ? mez(Math.min(E[0] - .48, D.yr + .02), E[1] - .48, (s - S0) / (sE[1] - S0)) : E[0] + s - S0 - .48;
  // claves del cuerpo: s, x, y (la suela), z, giro, inclinación
  const K = [[0, D.xd, D.yd, D.zd, PI / 2, 0], [.44, D.xd + .15, D.yd + .06, D.zd, PI * .53, 0], [.86, D.xr - .26, D.yd + Math.max(.45, D.yr - D.yd - .64), D.zd - .02, PI * .72, .02], [1.24, D.xr - .02, D.yr - .06, z0 + .30, PI * 1.0, .06], [S0, xc(alto(S0)) - .13, alto(S0), z0 + .10, PI * 1.27, TITA * .55]];
  // al asomar por la boca se endereza y se aparta del palo, para no darse con el asidero
  const asoma = y => sua((y + 1.62 - (Y1 - .50)) / .75), fuera = y => mez(xc(y), .35, asoma(y));
  for (let k = 1; k < N; k++) { const y = alto(sE[k]); K.push([sE[k], fuera(y), y, centro(y + .9), PI * 1.5, TITA * lim((sE[k] - S0) / .7, 0, 1) * (1 - .85 * asoma(y))]); }
  { const y = yT - .06; K.push([sN + .42, fuera(y), y, zm - .02, PI * 1.5, TITA * .12], [sN + .66, .42, yT, zm + .02, PI * 1.5, TITA * .10], [sN + 1.08, .52, Y1 - .20, zm + .20, PI * 1.5, .03], [sN + 1.32, .54, Y1 - .02, zm + .40, PI * 1.5, 0], [L, .54, Y1, zm + .47, PI * 1.5, 0]); }
  // ---- presas: [s en que se apoya, x, y, z, cuánto va del apoyo al tobillo, giro del pie, vuelo, arco]
  const pieE = (k, s) => { const y = E[k], c = centro(y + .35); let z = c + s * .115; const w = [en(0, y)[1], en(3, y)[1]], h = Math.max((w[0] - w[1]) / 2 + .02, .15), m = (w[0] + w[1]) / 2; z = lim(z, m - h, m + h); if (w[0] - w[1] > .5) for (let i = 0; i < 4; i++) { const zi = en(i, y)[1], d = z - zi; if (Math.abs(d) < .062) z = zi + (d * s >= 0 ? s : -s) * .062; } return [xs(y) + .008, y + .013, z]; };
  const A = [[0, D.xd + .10, D.yd, D.zd - .105, .035, PI * .47, 0, 0], [.40, D.tojino, D.yd + .46, D.zd - .07, .085, PI * .5, .34, [-.10, .10, 0]], [1.24, D.xr - .06, D.yr, z0 + .16, .03, PI * .97, .36, [-.12, .16, .05]]], B = [[0, D.xd + .08, D.yd, D.zd + .115, .035, PI * .54, 0, 0], [.86, D.xr - .04, D.yr, z0 + .42, .03, PI * .72, .44, [-.16, .18, .04]]];
  for (let k = 0; k < N; k++) (k % 2 ? A : B).push([sE[k], ...pieE(k, k % 2 ? 1 : -1), .125, PI * (k ? 1.5 : 1.42) + (k % 2 ? -.10 : .10), k === 1 ? .44 : VUELO, k < 2 ? [.16, .06, k ? .06 : 0] : [.13, .02, 0]]);
  // los dos últimos pasos: primero el pie de proa a la tabla, y luego el otro, desde el último escalón
  A.push([sN + .66, .56, Y1, zm + .54, .03, PI * 1.48, .52, [.04, .13, 0]]); B.push([sN + 1.36, .55, Y1, zm + .36, .03, PI * 1.55, .72, [.05, .12, 0]]);
  // ---- manos: [s, x, y, z, vuelo, arco, agarra]. A los obenques, siempre a la altura del pecho, y arriba al asidero de hierro
  const enOb = (i, y) => [en(i, y)[0], y, en(i, y)[1]], cerca = (y, z, s) => { let m = 0, d = 9; for (let i = 0; i < 4; i++) { const zi = en(i, y)[1], q = Math.abs(zi - z) + ((zi - centro(y)) * s < -.02 ? .10 : 0); if (q < d) { d = q; m = i; } } return m; };
  const MA = [[0, D.xd + .10, D.yd + .95, D.zd - .30, 0, 0, 0], [.24, ...enOb(0, D.yd + 1.52), .24, [-.06, .05, 0], 1], [1.06, ...enOb(0, D.yr + 1.18), .22, [-.08, .03, .06], 1]], MB = [[0, D.xd + .10, D.yd + .95, D.zd + .30, 0, 0, 0], [.42, ...enOb(0, D.yd + 1.68), .28, [-.10, .05, .04], 1], [1.36, ...enOb(0, D.yr + 1.36), .22, [.02, .04, .08], 1]];
  for (let k = 0; k < N; k++) { const M = k % 2 ? MB : MA, s = k % 2 ? -1 : 1, Y = alto(sE[k]), y = Y + (k < 1 ? 1.50 : k < 2 ? 1.50 : 1.58); let p; if (y < Y1 + .06) { const v = Math.min(y, T[1] - .10, Y1 - .10); p = enOb(cerca(v, centro(v) + s * .17, s), v); } else p = [D.xt, lim(y, Y1 + .22, Y1 + .66), zm + s * .20]; M.push([sE[k], ...p, VUELO, [.09, .03, s * .03], 1]); }
  MA.push([sN + .60, D.xt, Y1 + .70, zm + .20, .22, [.07, .02, .02], 1], [sN + 1.34, .56, Y1 + 1.02, zm + .62, .24, [.05, 0, 0], 0]); MB.push([sN + .42, D.xt, Y1 + .66, zm - .20, .30, [.07, .02, -.02], 1], [sN + .95, D.xt, Y1 + .74, zm + .12, .20, [.07, .06, 0], 1], [sN + 1.44, .56, Y1 + 1.02, zm + .20, .22, [.05, 0, 0], 0]);
  const busca = (l, s) => { let i = 0; while (i < l.length - 1 && l[i + 1][0] <= s) i++; return i; };
  const cuerpo = s => { const i = Math.min(busca(K, s), K.length - 2), a = K[i], b = K[i + 1], h = b[0] - a[0], u = lim((s - a[0]) / h, 0, 1), P = K[Math.max(0, i - 1)], Q = K[Math.min(K.length - 1, i + 2)], o = []; for (let c = 1; c < 6; c++) { const d = (b[c] - a[c]) / h, ma = i ? (b[c] - P[c]) / (b[0] - P[0]) : 0, mb = i < K.length - 2 ? (Q[c] - a[c]) / (Q[0] - a[0]) : 0, f = m => d === 0 || m * d <= 0 ? 0 : Math.sign(d) * Math.min(Math.abs(m), 3 * Math.abs(d)), A_ = f(ma) * h, B_ = f(mb) * h, v = 1 - u; o.push(v * v * (1 + 2 * u) * a[c] + u * v * v * A_ + u * u * (3 - 2 * u) * b[c] - u * u * v * B_); } return o; };
  // una mano o un pie: quieto en su presa o de camino a la siguiente, separándose antes de avanzar
  const presa = (l, s, pie) => { const i = busca(l, s), a = l[i], b = l[i + 1], w = pie ? 6 : 4; let u = 0; if (b) u = lim((s - b[0] + b[w]) / b[w], 0, 1); const q = pie ? { p: [a[1], a[2], a[3]], c: a[4], g: a[5], u } : { p: [a[1], a[2], a[3]], u, f: a[6] }; if (u > 0) { const r = b[w + 1], e = sua(u), v = sua(lim(u * 1.25, 0, 1)), h = Math.sin(PI * Math.pow(u, .85)); q.p = [mez(a[1], b[1], e) + r[0] * h, mez(a[2], b[2], v) + r[1] * h, mez(a[3], b[3], e) + r[2] * h]; if (pie) { q.c = mez(a[4], b[4], e); q.g = mez(a[5], b[5], e); } else q.f = u < .12 ? a[6] : u > .93 ? b[6] : 0; } return q; };
  // en las medidas del barco, para una banda. i, d: izquierda y derecha de la persona
  const espejo = (q, l) => { q.p[0] *= l; if (q.g !== undefined) q.g *= l; return q; };
  function sitio(h, lado) { const s = lim(h, 0, L), [x, y, z, g, inc] = cuerpo(s); return { x: lado * x, y, z, giro: lado * g, inc }; }
  function todo(h, lado) { const s = lim(h, 0, L), o = sitio(s, lado), a = espejo(presa(A, s, 1), lado), b = espejo(presa(B, s, 1), lado), c = espejo(presa(MA, s), lado), d = espejo(presa(MB, s), lado), fe = lado > 0; return Object.assign(o, { h: s, lado, pi: fe ? a : b, pd: fe ? b : a, mi: fe ? c : d, md: fe ? d : c, dir: s > sN + .15 ? [0, 1, 0] : [lado * dir[0], dir[1], 0], fase: (s - S0) / (2 * PASO), trepa: sua((s - .6) / .9) * (1 - sua((s - sN - .3) / .9)) }); }
  // donde se puede parar: con los dos pies y las dos manos en su sitio
  const PARA = []; { let a = null; for (let s = 0; s <= L + 1e-9; s += .01) { const q = Math.min(s, L), ok = [presa(A, q, 1), presa(B, q, 1), presa(MA, q), presa(MB, q)].every(x => x.u === 0); if (ok && a === null) a = q; if (!ok && a !== null) { PARA.push((a + q - .01) / 2); a = null; } } PARA[0] = 0; PARA.push(L); }
  const reposo = (h, hacia = 0) => { let m = 0, d = 99; for (const p of PARA) { const q = Math.abs(p - h) + ((p - h) * hacia < 0 ? .12 : 0); if (q < d) { d = q; m = p; } } return m; };
  // ---- la cofa: se anda por las tablas, alrededor del palo, sin meterse en las bocas
  const [mr, tz, tr] = D.mastil;
  function andaCofa(p, dx, dz) { const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .05)); let { x, z } = p; for (let i = 0; i < n; i++) { x += dx / n; z += dz / n;
      for (let v = 0; v < 2; v++) { for (const s of [1, -1]) { const a = (s > 0 ? BOCA[0] : -BOCA[1]) - .06, b = (s > 0 ? BOCA[1] : -BOCA[0]) + .06, c = zm + (D.corte > -5 ? -2 : BOCA[2] - .06), d = zm + BOCA[3] + .06; if (x > a && x < b && z > c && z < d) { const e = [s > 0 ? 9 : x - a, s > 0 ? b - x : 9, D.corte > -5 ? 9 : z - c, d - z], m = Math.min(...e); if (m === e[0]) x = a; else if (m === e[1]) x = b; else if (m === e[2]) z = c; else z = d; } }
        for (const [cz, r] of [[zm, mr + CUERPO - .04], [zm + tz, tr + CUERPO - .04]]) { const ex = x, ez = z - cz, q = Math.hypot(ex, ez); if (q < r) { const k = q > 1e-4 ? r / q : 0; x = q > 1e-4 ? ex * k : r; z = cz + ez * k; } }
        const r = D.R - CUERPO - (D.R < .95 ? .03 : 0), q = Math.hypot(x, z - zm); if (q > r) { x *= r / q; z = zm + (z - zm) * r / q; } if (D.corte > -5) z = Math.max(z, zm + D.corte + .16); } }
    return { x, z, nivel: 'cofa', y: Y1 }; }
  const validoCofa = p => { const q = andaCofa(p, 0, 0); return Math.hypot(q.x - p.x, q.z - p.z) < .12; };
  const abajo = l => ({ x: l * D.xd, z: D.zd }), arriba = l => ({ x: l * .54, z: zm + .47 });
  return Object.freeze({ L, SUBIDO: PARA[2], BORDE: sN, piso: Y1, zm, R: D.R, sitio, todo, reposo, andaCofa, validoCofa, abajo, arriba, PARA });
}
