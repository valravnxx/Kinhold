// Kinhold 2 — por dónde se anda en el pueblo (lógica pura): calles, casas con sus pisos y escaleras, y el campo de alrededor.
// Lo usan el servidor y el navegador. Medidas del puerto; aquí la altura 0 es la plaza. Un pueblo por puerto: `PUEBLOS[id]`; las funciones sueltas son las de Puerto Aldaba.
import DA from './pueblo_A.json' with { type: 'json' }; import DD from './pueblo_D.json' with { type: 'json' }; import DG from './pueblo_G.json' with { type: 'json' }; import DC from './pueblo_C.json' with { type: 'json' }; import DK from './pueblo_K.json' with { type: 'json' }; import DS from './pueblo_S.json' with { type: 'json' }; import DT from './pueblo_T.json' with { type: 'json' }; import { enPueblo } from './pulso_sitios.js'; import { mesasEnPueblo } from './cartas_sitios.js'; import { dadosEnPueblo } from './dados_sitios.js';
const lim = (x, a, b) => Math.min(b, Math.max(a, x)), AGUA = -1.655, CEL = 4, RADIO = .20;
// D: los datos del pueblo; borde: hasta dónde se puede andar [x0, z0, x1, z1]; sitio: cómo se llama cada parte
function crea(letra, D, borde, sitio) {
const [RX, RZ, RQ, RW, RH] = D.red, [BX0, BZ0, BX1, BZ1] = borde;
const B = Uint8Array.from(atob(D.alturas), c => c.charCodeAt(0)), ALT = new Int16Array(B.buffer);
const CASAS = D.casas.map(c => ({ ...c, co: Math.cos(c.ry), si: Math.sin(c.ry) }));
function alt(x, z) { const u = lim((x - RX) / RQ, 0, RW - 1.001), v = lim((z - RZ) / RQ, 0, RH - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * RW + i; return ((ALT[k] * (1 - a) + ALT[k + 1] * a) * (1 - b) + (ALT[k + RW] * (1 - a) + ALT[k + RW + 1] * a) * b) / 500; }
const REJ = new Map(); for (const c of [...D.choques, ...enPueblo(CASAS), ...mesasEnPueblo(CASAS), ...dadosEnPueblo(CASAS)]) { const h = [...c, Math.cos(c[4]), Math.sin(c[4])], R = Math.hypot(c[2], c[3]) + .4; for (let i = Math.floor((c[0] - R) / CEL); i <= Math.floor((c[0] + R) / CEL); i++) for (let j = Math.floor((c[1] - R) / CEL); j <= Math.floor((c[1] + R) / CEL); j++) { const k = i * 1000 + j; (REJ.get(k) || REJ.set(k, []).get(k)).push(h); } }
function empuja(p, R = RADIO) { for (let n = 0; n < 3; n++) for (const c of REJ.get(Math.floor(p.x / CEL) * 1000 + Math.floor(p.z / CEL)) || []) { if (c[6] < p.y + .28 || c[5] > p.y + 1.5) continue; const dx = p.x - c[0], dz = p.z - c[1], co = c[7], si = c[8], u = dx * co - dz * si, w = dx * si + dz * co, cu = lim(u, -c[2], c[2]), cw = lim(w, -c[3], c[3]); let a = u - cu, b = w - cw, d = Math.hypot(a, b); if (d >= R) continue; if (d < 1e-5) { const pu = c[2] - Math.abs(u), pw = c[3] - Math.abs(w); if (pu < pw) { a = Math.sign(u) || 1; b = 0; d = -pu; } else { a = 0; b = Math.sign(w) || 1; d = -pw; } } else { a /= d; b /= d; } const f = R - d, mu = a * f, mw = b * f; p.x += mu * co + mw * si; p.z += -mu * si + mw * co; } }
const enCasa = (c, x, z) => { x -= c.x; z -= c.z; return [x * c.co - z * c.si, x * c.si + z * c.co]; };
const dentro = (q, x, z) => x > q[0] && z > q[1] && x < q[2] && z < q[3];
// el suelo más alto al que se llega desde la altura y
function piso(x, z, y) {
  let h = -99; const t = q => { if (q <= y + .45 && q > h) h = q; }; t(alt(x, z)); for (const p of D.llano) if (dentro(p, x, z)) t(p[4]);
  for (const p of D.placas || []) { const a = x - p[0], b = z - p[1], c = Math.cos(p[4]), d = Math.sin(p[4]); if (Math.abs(a * c - b * d) < p[2] && Math.abs(a * d + b * c) < p[3]) t(p[5]); }   // tarimas y muelles girados
  for (const s of D.rampasx || []) if (x >= s[0] && x <= s[1] && Math.abs(z - s[2]) < s[3] / 2) t(s[4] + (s[5] - s[4]) * (x - s[0]) / (s[1] - s[0]));   // el puente
  for (const s of D.rampas) { const f = (z - s[1]) / (s[3] - s[1]); if (Math.abs(x - s[0]) < s[4] / 2 && f > -.02 && f < 1.05) t(s[5] + (s[6] - s[5]) * lim(f, 0, 1)); }
  for (const c of CASAS) { if (Math.hypot(x - c.cx, z - c.cz) > c.r + 3) continue; const [a, b] = enCasa(c, x, z); const g = c.y > .1 ? .5 : 0;   // en las que están en alto, el umbral también es suelo
    for (const q of c.salas) if (a > q[0] - g && b > q[1] - g && a < q[2] + g && b < q[3] + g) t(.02 + c.y);
    for (const p of c.piso) if (a > p[0] - .3 && b > p[1] - .3 && a < p[2] + .3 && b < p[3] + .3 && !(p[5] && a > p[5][0] && a < p[5][1] && b > p[5][2] && b < p[5][3])) t(p[4] + c.y);
    for (const s of c.esc) { const dx = s[2] - s[0], dz = s[3] - s[1], q2 = dx * dx + dz * dz, f = ((a - s[0]) * dx + (b - s[1]) * dz) / q2; if (Math.abs((a - s[0]) * dz - (b - s[1]) * dx) / Math.sqrt(q2) < s[4] / 2 + .06 && f > -.02 && f < 1.03) t(s[5] + (s[6] - s[5]) * lim(f, 0, 1) + c.y); } }
  return h;
}
const mal = (h, y) => h < AGUA + .02 || h < y - 1.1;
// un paso: choca, sube o baja, y no se mete en el agua ni se tira de un piso. extra: lo que ocupa sitio además del pueblo, [x, z, radio]
function andaPueblo(p, dx, dz, extra = []) {
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)), q = { x: p.x, z: p.z, y: p.y };
  for (let k = 0; k < n; k++) { const x0 = q.x, z0 = q.z; q.x = lim(x0 + dx / n, BX0, BX1); q.z = lim(z0 + dz / n, BZ0, BZ1); empuja(q);
    for (const [a, b, r] of extra) { const u = q.x - a, v = q.z - b, d = Math.hypot(u, v), m = r + RADIO; if (d < m && q.y < 1.5) { const f = d > 1e-4 ? m / d : 0; q.x = a + (f ? u * f : m); q.z = b + v * f; } }
    let h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { const x1 = q.x, z1 = q.z; q.z = z0; h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { q.x = x0; q.z = z1; h = piso(q.x, q.z, q.y); if (mal(h, q.y)) { q.z = z0; h = piso(x0, z0, q.y); } } } if (h > -90) q.y = h; }
  return q;
}
// en qué casa está uno, para decirlo
const casaEn = (x, z) => { for (const c of CASAS) { if (Math.hypot(x - c.cx, z - c.cz) > c.r + 1) continue; const [a, b] = enCasa(c, x, z); if (c.salas.some(q => dentro(q, a, b))) return c; } return null; };
const lugar = (x, z) => casaEn(x, z)?.n || sitio(x, z);
// si se ve un punto desde otro sin nada de por medio (para la cámara del vestidor)
function hueco(x, z, y, dx, dz, l, sube = 0) { for (let d = .5; d <= l; d += .25) { const p = { x: x + dx * d, z: z + dz * d, y: y + sube * d }; const a = p.x, b = p.z; empuja(p, .12); if (Math.hypot(p.x - a, p.z - b) > 1e-4) return d; } return 9; }
return { D, CASAS, alt, empuja, piso, enCasa, andaPueblo, casaEn, lugar, hueco };
}
const enLugar = (D, x, z) => D.lugares.find(l => (l[0] !== 'Playa' || z > -4) && x > l[1] && z > l[2] && x < l[3] && z < l[4])?.[0];
export const PUEBLOS = {
  A: crea('A', DA, [-205, -76, 80, 108], (x, z) => (x < -149.5 && z > 0 ? 'Barrio pesquero' : x < -106 && z > 40 && z < 62 ? 'Muelle de los pescadores' : x < -140 && z > 0 ? 'Playa de poniente' : x < -66 ? 'Senda de la ensenada' : z > -1.7 && Math.abs(x) < 2.3 ? 'Muelle' : x > 44 ? 'Batería' : z < -36.4 ? Math.abs(x) < 18.5 ? 'Plazuela de la ermita' : 'Las huertas' : x < -40 ? 'Playa de los pescadores' : z > -14.6 ? x > 28 ? 'Varadero' : 'Plaza del muelle' : z < -24.6 ? 'Calle de atrás' : Math.abs(x) < 4 ? 'Calle de la Ermita' : 'Pueblo')),
  D: crea('D', DD, [-148, -100, 86, 69.4], (x, z) => DD.lugares.find(l => x > l[1] && z > l[2] && x < l[3] && z < l[4])?.[0] || 'Cala Garza'),
  G: crea('G', DG, [-96, -84, 84, 69.4], (x, z) => (z < -3.5 && z > -36 && x > -9 && x < 15 ? 'Plaza' : DG.lugares.find(l => (l[0] !== 'Playa' || z > -4) && x > l[1] && z > l[2] && x < l[3] && z < l[4])?.[0] || 'Los Hornos')),
  C: crea('C', DC, [-96, -92, 94, 69.4], (x, z) => enLugar(DC, x, z) || (z < -3.5 && z > -24 && Math.abs(x) < 22 ? 'Ribera' : 'El Carenero')),
  K: crea('K', DK, [-96, -96, 96, 69.4], (x, z) => enLugar(DK, x, z) || (z < -3.5 && z > -24 && Math.abs(x) < 22 ? 'Ribera' : 'Los Corrales')),
  S: crea('S', DS, [-246, -192, 210, 92], (x, z) => enLugar(DS, x, z) || 'San Telmo del Abrigo'),
  T: crea('T', DT, [-100, -94, 94, 69.4], (x, z) => enLugar(DT, x, z) || (z < -3.5 && z > -18 && Math.abs(x) < 30 ? 'Ribera' : 'El Tejar')) };
export const { CASAS, alt, empuja, piso, enCasa, andaPueblo, casaEn, lugar, hueco } = PUEBLOS.A; export { RADIO };
