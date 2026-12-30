// Kinhold 2 — por dónde se anda en el pueblo (lógica pura): calles, casas con sus pisos y escaleras, y el campo de alrededor.
// Lo usan el servidor y el navegador. Medidas del puerto; aquí la altura 0 es la plaza.
import D from './pueblo_A.json' with { type: 'json' };
const lim = (x, a, b) => Math.min(b, Math.max(a, x)), AGUA = -1.655, CEL = 4, [RX, RZ, RQ, RW, RH] = D.red;
const B = Uint8Array.from(atob(D.alturas), c => c.charCodeAt(0)), ALT = new Int16Array(B.buffer);
export const CASAS = D.casas.map(c => ({ ...c, co: Math.cos(c.ry), si: Math.sin(c.ry) })), RADIO = .20;
export function alt(x, z) { const u = lim((x - RX) / RQ, 0, RW - 1.001), v = lim((z - RZ) / RQ, 0, RH - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * RW + i; return ((ALT[k] * (1 - a) + ALT[k + 1] * a) * (1 - b) + (ALT[k + RW] * (1 - a) + ALT[k + RW + 1] * a) * b) / 500; }
const REJ = new Map(); for (const c of D.choques) { const h = [...c, Math.cos(c[4]), Math.sin(c[4])], R = Math.hypot(c[2], c[3]) + .4; for (let i = Math.floor((c[0] - R) / CEL); i <= Math.floor((c[0] + R) / CEL); i++) for (let j = Math.floor((c[1] - R) / CEL); j <= Math.floor((c[1] + R) / CEL); j++) { const k = i * 1000 + j; (REJ.get(k) || REJ.set(k, []).get(k)).push(h); } }
export function empuja(p, R = RADIO) { for (let n = 0; n < 3; n++) for (const c of REJ.get(Math.floor(p.x / CEL) * 1000 + Math.floor(p.z / CEL)) || []) { if (c[6] < p.y + .28 || c[5] > p.y + 1.5) continue; const dx = p.x - c[0], dz = p.z - c[1], co = c[7], si = c[8], u = dx * co - dz * si, w = dx * si + dz * co, cu = lim(u, -c[2], c[2]), cw = lim(w, -c[3], c[3]); let a = u - cu, b = w - cw, d = Math.hypot(a, b); if (d >= R) continue; if (d < 1e-5) { const pu = c[2] - Math.abs(u), pw = c[3] - Math.abs(w); if (pu < pw) { a = Math.sign(u) || 1; b = 0; d = -pu; } else { a = 0; b = Math.sign(w) || 1; d = -pw; } } else { a /= d; b /= d; } const f = R - d, mu = a * f, mw = b * f; p.x += mu * co + mw * si; p.z += -mu * si + mw * co; } }
export const enCasa = (c, x, z) => { x -= c.x; z -= c.z; return [x * c.co - z * c.si, x * c.si + z * c.co]; };
const dentro = (q, x, z) => x > q[0] && z > q[1] && x < q[2] && z < q[3];
// el suelo más alto al que se llega desde la altura y
export function piso(x, z, y) {
  let h = -99; const t = q => { if (q <= y + .45 && q > h) h = q; }; t(alt(x, z)); for (const p of D.llano) if (dentro(p, x, z)) t(p[4]);
  for (const s of D.rampas) { const f = (z - s[1]) / (s[3] - s[1]); if (Math.abs(x - s[0]) < s[4] / 2 && f > -.02 && f < 1.05) t(s[5] + (s[6] - s[5]) * lim(f, 0, 1)); }
  for (const c of CASAS) { if (Math.hypot(x - c.cx, z - c.cz) > c.r + 3) continue; const [a, b] = enCasa(c, x, z); for (const q of c.salas) if (dentro(q, a, b)) t(.02 + c.y);
    for (const p of c.piso) if (a > p[0] - .3 && b > p[1] - .3 && a < p[2] + .3 && b < p[3] + .3 && !(p[5] && a > p[5][0] && a < p[5][1] && b > p[5][2] && b < p[5][3])) t(p[4] + c.y);
    for (const s of c.esc) { const dx = s[2] - s[0], dz = s[3] - s[1], q2 = dx * dx + dz * dz, f = ((a - s[0]) * dx + (b - s[1]) * dz) / q2; if (Math.abs((a - s[0]) * dz - (b - s[1]) * dx) / Math.sqrt(q2) < s[4] / 2 + .06 && f > -.02 && f < 1.03) t(s[5] + (s[6] - s[5]) * lim(f, 0, 1) + c.y); } }
  return h;
}
const mal = (h, y) => h < AGUA + .02 || h < y - 1.1;
// un paso: choca, sube o baja, y no se mete en el agua ni se tira de un piso. extra: lo que ocupa sitio además del pueblo, [x, z, radio]
export function andaPueblo(p, dx, dz, extra = []) {
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)), q = { x: p.x, z: p.z, y: p.y };
  for (let k = 0; k < n; k++) { const x0 = q.x, z0 = q.z; q.x = lim(x0 + dx / n, -80, 80); q.z = lim(z0 + dz / n, -76, 69.4); empuja(q);
    for (const [a, b, r] of extra) { const u = q.x - a, v = q.z - b, d = Math.hypot(u, v), m = r + RADIO; if (d < m && q.y < 1.5) { const f = d > 1e-4 ? m / d : 0; q.x = a + (f ? u * f : m); q.z = b + v * f; } }
    let h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { const x1 = q.x, z1 = q.z; q.z = z0; h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { q.x = x0; q.z = z1; h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { q.z = z0; h = piso(x0, z0, q.y); } } } if (h > -90) q.y = h; }
  return q;
}
// en qué casa está uno, para decirlo
export const casaEn = (x, z) => { for (const c of CASAS) { if (Math.hypot(x - c.cx, z - c.cz) > c.r + 1) continue; const [a, b] = enCasa(c, x, z); if (c.salas.some(q => dentro(q, a, b))) return c; } return null; };
export const lugar = (x, z) => casaEn(x, z)?.n || (z > -1.7 && Math.abs(x) < 2.3 ? 'Muelle' : x > 44 ? 'Batería' : z < -36.4 ? Math.abs(x) < 18.5 ? 'Plazuela de la ermita' : 'Las huertas' : x < -40 ? 'Playa de los pescadores' : z > -14.6 ? x > 28 ? 'Varadero' : 'Plaza del muelle' : z < -24.6 ? 'Calle de atrás' : Math.abs(x) < 4 ? 'Calle de la Ermita' : 'Pueblo');
// si se ve un punto desde otro sin nada de por medio (para la cámara del vestidor)
export function hueco(x, z, y, dx, dz, l) { for (let d = .5; d <= l; d += .25) { const p = { x: x + dx * d, z: z + dz * d, y }; const a = p.x, b = p.z; empuja(p, .12); if (Math.hypot(p.x - a, p.z - b) > 1e-4) return d; } return 9; }
