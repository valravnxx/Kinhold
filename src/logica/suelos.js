// Kinhold 2 — un barco como suelo propio (lógica pura). Todo va en coordenadas del barco: x babor, y arriba, z proa.
// Se anda como si el barco estuviera quieto; el balanceo y el avance se ponen al dibujar. El servidor usa lo mismo para
// comprobar por dónde va cada uno. Las medidas y los estorbos de cada barco salen de su ficha, que la saca el mismo modelo.
// Arriba hay cubierta, subidas y alcázar; abajo, zonas seguidas de popa a proa (cámara, bodega, rancho), cada una con su
// altura. Las escalas unen lo de arriba con lo de abajo, y unos peldaños salvan el escalón entre dos zonas.
export const ALTO = 1.8, RADIO = .24, NIVELES = ['cubierta', 'escala', 'sollado', 'jarcia', 'cofa', 'bateria', 'entrepuente'];
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), sg = e => Math.sign(e.b - e.a);
function empuja(p, cajas, circ) {
  for (const [x0, z0, x1, z1] of cajas) { const a = x0 - RADIO, b = z0 - RADIO, c = x1 + RADIO, d = z1 + RADIO; if (p.x > a && p.x < c && p.z > b && p.z < d) { const e = [p.x - a, c - p.x, p.z - b, d - p.z], m = Math.min(...e); if (m === e[0]) p.x = a; else if (m === e[1]) p.x = c; else if (m === e[2]) p.z = b; else p.z = d; } }
  for (const [x, z, r] of circ) { const dx = p.x - x, dz = p.z - z, q = Math.hypot(dx, dz), R = r + RADIO; if (q < R) { const k = q > 1e-4 ? R / q : 0; p.x = q > 1e-4 ? x + dx * k : x + R; p.z = z + dz * k; } }
}
// ---- el camino más corto entre dos sitios, esquivando todo. Para el contramaestre y para las pruebas
const PC = .2, VE = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
export function crearCamino(anda) { const guardado = new Map(); return function camino(a, b) {
  const cl = (x, z, n) => n + Math.round(x / PC) + ',' + Math.round(z / PC), fin = cl(b.x, b.z, b.nivel), ini = { x: a.x, z: a.z, nivel: a.nivel }, k0 = cl(a.x, a.z, a.nivel) + '>' + fin; if (guardado.has(k0)) return guardado.get(k0);
  const D = new Map([[cl(a.x, a.z, a.nivel), { p: ini, d: 0, de: null }]]), F = [[0, cl(a.x, a.z, a.nivel)]], he = p => Math.hypot(p.x - b.x, p.z - b.z) + (p.nivel !== b.nivel ? 1.5 : 0); let hecho = null, n = 0;
  while (F.length && n++ < 9000) { let m = 0; for (let i = 1; i < F.length; i++) if (F[i][0] < F[m][0]) m = i; const [, k] = F.splice(m, 1)[0], o = D.get(k); if (o.ya) continue; o.ya = 1; if (o.p.nivel === b.nivel && Math.hypot(o.p.x - b.x, o.p.z - b.z) < PC * 1.1) { hecho = o; break; }
    for (const [i, j] of VE) { const q = anda(o.p, (Math.round(o.p.x / PC) + i) * PC - o.p.x, (Math.round(o.p.z / PC) + j) * PC - o.p.z), l = Math.hypot(q.x - o.p.x, q.z - o.p.z); if (l < .04) continue; const c = cl(q.x, q.z, q.nivel), d = o.d + l, v = D.get(c); if (!v || (!v.ya && d < v.d - 1e-6)) { D.set(c, { p: { x: q.x, z: q.z, nivel: q.nivel }, d, de: o }); F.push([d + he(q), c]); } } }
  if (!hecho) { guardado.set(k0, null); return null; } const L = [{ x: b.x, z: b.z, nivel: b.nivel }]; for (let o = hecho; o; o = o.de) L.unshift(o.p);
  // se tensa: fuera los puntos que se pueden saltar andando recto
  const recto = (p, q) => { if (p.nivel !== q.nivel || p.nivel === 'escala') return false; const l = Math.hypot(q.x - p.x, q.z - p.z), m = Math.ceil(l / .1); let r = { ...p }; for (let i = 1; i <= m; i++) { const x = p.x + (q.x - p.x) * i / m, z = p.z + (q.z - p.z) * i / m; r = anda(r, x - r.x, z - r.z); if (r.nivel !== p.nivel || Math.hypot(r.x - x, r.z - z) > .03) return false; } return true; };
  const R = [L[0]]; let i = 0; while (i < L.length - 1) { let j = L.length - 1; while (j > i + 1 && !recto(L[i], L[j])) j--; R.push(L[j]); i = j; } R.largo = hecho.d; if (guardado.size > 400) guardado.clear(); guardado.set(k0, R); return R;
} }
// todo lo que hay que saber para andar por un barco, a partir de su ficha: hay una por tipo de barco, y varios pueden navegar a la vez
export function suelos(NAVE) {
const ZA = NAVE.za, K = NAVE.choques, ESC = NAVE.escalas, LE = Object.values(ESC), SUB = NAVE.subidas, PEL = NAVE.peldanos, ZO = NAVE.zonas;
const lee = (t, z, q) => { const u = (z - NAVE.z0) / (NAVE.z1 - NAVE.z0) * (NAVE.nz - 1), i = lim(Math.floor(u), 0, NAVE.nz - 2), k = lim(u - i, 0, 1), a = q === undefined ? t[i] : t[i][q], b = q === undefined ? t[i + 1] : t[i + 1][q]; return a + (b - a) * k; };
const llana = (x, z) => lee(NAVE.cubierta, z, 0) + .09 * (1 - (x / 3.4) ** 2), enSub = (x, z) => z > ZA && z < SUB.a && Math.abs(Math.abs(x) - SUB.x) < .41;
const cubiertaY = (x, z) => { const y = llana(x, z); if (z <= ZA) return y + NAVE.meseta; if (enSub(x, z)) return y + NAVE.meseta * lim((SUB.a - z) / (SUB.a - SUB.b), 0, 1); return y; };
const cubiertaAncho = z => z <= ZA ? lee(NAVE.alcazar, z) : lee(NAVE.cubierta, z, 1);
// la escala que hay a esa altura del barco
const cual = z => { let m = LE[0], d = 1e9; for (const e of LE) { const c = Math.abs(z - (e.a + e.b) / 2) - Math.abs(e.b - e.a) / 2; if (c < d) { d = c; m = e; } } return m; };
const enHueco = (x, z, m = 0) => { for (const n in ESC) { const e = ESC[n], a = Math.min(e.a, e.b), b = Math.max(e.a, e.b); if (Math.abs(x) < .44 + m && z > a - m && z < b + m && n !== 'camara') return e; } return null; };
const pel = (z, e, ya, yb) => { const i = Math.floor((z - e.a) / (e.b - e.a) * e.n * .999 + .0001); return ya + (yb - ya) * lim(i + 1, 0, e.n) / e.n; };
const zona = z => { for (const q of ZO) if (z < q.z1) return q; return ZO.at(-1); };
const enPel = (x, z) => z > Math.min(PEL.lim, PEL.fin) && z < Math.max(PEL.lim, PEL.fin) && Math.abs(x - PEL.x) < .42, kPel = z => (z - PEL.lim) / (PEL.fin - PEL.lim);
// dónde pisa cada pie: en las escalas y en los peldaños, el escalón de verdad
function pisada(x, z, nivel) { if (nivel === 'cubierta') { if (enSub(x, z)) { const y = llana(x, z), k = (SUB.a - z) / (SUB.a - SUB.b); return y + NAVE.meseta * lim(Math.ceil(k * ((SUB.n || 5) - .45) - .02), 0, SUB.n || 5) / (SUB.n || 5); } return cubiertaY(x, z); } if (nivel === 'escala') { const e = cual(z), k = (z - e.a) / (e.b - e.a); if (k <= 0) return llana(0, e.a); if (k >= 1) return e.y; return pel(z, e, llana(0, e.a), e.y); } if (enPel(x, z)) return PEL.y1 + (PEL.y0 - PEL.y1) * lim(Math.floor((1 - kPel(z)) * 5 + .35), 0, 6) / 6; return zona(z).y; }
// lo que hace falta saber de las escalas: cuánto llevas bajado (0 arriba, 1 abajo), hacia dónde se baja y si estás pisando peldaños
const bajado = p => { if (p.nivel !== 'escala') return p.nivel === 'sollado' ? 1 : 0; const e = cual(p.z); return lim((p.z - e.a) / (e.b - e.a), 0, 1); }, pendiente = z => sg(cual(z)), enPeldanos = p => p.nivel === 'escala' || (p.nivel === 'cubierta' ? enSub(p.x, p.z) : enPel(p.x, p.z)), sueloDebajo = p => p.nivel === 'escala' ? cual(p.z).y : zona(p.z).y;
const bajoY = (x, z) => enPel(x, z) ? PEL.y0 + (PEL.y1 - PEL.y0) * kPel(z) : zona(z).y;
const sueloY = p => { if (p.nivel === 'cubierta') return cubiertaY(p.x, p.z); if (p.nivel === 'sollado') return bajoY(p.x, p.z); const e = cual(p.z), k = lim((p.z - e.a) / (e.b - e.a), 0, 1); return llana(0, e.a) * (1 - k) + e.y * k; };
// los huecos son cajas cerradas menos por donde se entra: por ahí se puede uno arrimar hasta el borde
const boca = (e, arriba) => { const s = sg(e), a = arriba ? e.a + s * RADIO : e.b - s * RADIO, b = arriba ? e.b : e.a; const w = e.hx + .28; return [-w, Math.min(a, b), w, Math.max(a, b)]; };
const ARR = [boca(ESC.bodega, 1), boca(ESC.proa, 1), [SUB.x - .46, ZA, SUB.x + .46, SUB.a - RADIO], [-SUB.x - .46, ZA, -SUB.x + .46, SUB.a - RADIO]], sP = Math.sign(PEL.fin - PEL.lim), ALTA = zona(PEL.lim + sP * .01), BAJA = zona(PEL.lim - sP * .01);
const LLEGAN = new Map(ZO.map(q => [q, LE.filter(e => zona(e.b) === q)])), CAJAS = new Map(ZO.map(q => { const l = LLEGAN.get(q).map(e => boca(e, 0)); if (q === ALTA) { const a = PEL.lim, b = PEL.fin - sP * RADIO; l.push([PEL.x - .46, Math.min(a, b), PEL.x + .46, Math.max(a, b)]); } return [q, l]; }));
// Da un paso (dx, dz) desde p = { x, z, nivel } y devuelve dónde se queda. nivel: 'cubierta' | 'escala' | 'sollado'
function anda(p, dx, dz) {
  const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / .12)); let q = { x: p.x, z: p.z, nivel: p.nivel };
  for (let k = 0; k < n; k++) q = paso(q, dx / n, dz / n);
  q.y = sueloY(q); return q;
}
// basta con ir hacia el hueco: si vas un poco de lado, entras centrándote
const entra = (p, q, dx, dz, e, desde, s) => (p.z - desde) * s <= .02 && (q.z - desde) * s > -.05 && (q.z - desde) * s < .3 && dz * s > 0 && Math.abs(q.x - (e.x || 0)) < .74 && dz * s > Math.abs(dx) * .35, tras = (z, a, s) => s > 0 ? Math.max(z, a + .001) : Math.min(z, a - .001);
function paso(p, dx, dz) {
  const q = { x: p.x + dx, z: p.z + dz, nivel: p.nivel };
  if (p.nivel === 'escala') { const e = cual(p.z), s = sg(e); q.x = lim(q.x, -e.hx, e.hx); if ((q.z - e.a) * s <= 0) { q.nivel = 'cubierta'; if (e === ESC.camara) q.z = Math.max(q.z, ZA + .001); } else if ((q.z - e.b) * s >= 0) q.nivel = 'sollado'; return q; }
  if (p.nivel === 'cubierta') {
    if (enSub(p.x, p.z)) { const s = Math.sign(p.x); q.x = s * lim(s * q.x, SUB.x - SUB.hx, SUB.x + SUB.hx); return q; }
    const s = Math.sign(p.x) || 1, sub = { x: s * SUB.x };
    if (p.z <= ZA) { // alcázar
      if (entra(p, q, dx, dz, sub, ZA - .06, 1)) { q.x = s * lim(s * q.x, SUB.x - SUB.hx, SUB.x + SUB.hx); q.z = Math.max(q.z, ZA + .001); return q; }
      empuja(q, K.alc, K.alcc || []); q.z = lim(q.z, NAVE.finPopa, Math.abs(Math.abs(q.x) - SUB.x) < .30 ? ZA - .05 : ZA - .34); }
    else {
      for (const e of [ESC.bodega, ESC.proa]) { const d = sg(e); if (entra(p, q, dx, dz, e, e.a, d)) { q.nivel = 'escala'; q.x = lim(q.x, -e.hx, e.hx); q.z = tras(q.z, e.a, d); return q; } }
      if (p.z < ZA + RADIO + .02 && dz < 0 && entra({ ...p, z: Math.max(p.z, ZA + RADIO) }, { ...q, z: Math.min(q.z, ZA + RADIO - .001) }, dx, dz, ESC.camara, ZA + RADIO, -1) && Math.abs(q.x) < .5) { q.nivel = 'escala'; q.x = lim(q.x, -ESC.camara.hx, ESC.camara.hx); q.z = ZA - .001; return q; }
      if (entra(p, q, dx, dz, sub, SUB.a, -1)) { q.x = s * lim(s * q.x, SUB.x - SUB.hx, SUB.x + SUB.hx); q.z = Math.min(q.z, SUB.a - .001); return q; }
      empuja(q, ARR, []); empuja(q, K.cub, K.cubc); q.z = lim(q.z, Math.abs(q.x) < .34 ? ZA + .001 : ZA + RADIO, NAVE.finProa); }
    const w = Math.max(0, cubiertaAncho(q.z) - (NAVE.borda ?? .29));   // el hombro no entra en la borda
    q.x = lim(q.x, -w, w); return q;
  }
  if (enPel(p.x, p.z)) { q.x = lim(q.x, PEL.x - PEL.hx, PEL.x + PEL.hx); if ((q.z - PEL.lim) * sP <= 0) q.z = tras(q.z, PEL.lim, -sP); return q; }
  const Z = zona(p.z), L = LLEGAN.get(Z);
  for (const e of L) { const s = -sg(e); if (entra(p, q, dx, dz, e, e.b, s) && Math.abs(q.x) < .55) { q.nivel = 'escala'; q.x = lim(q.x, -e.hx, e.hx); q.z = tras(q.z, e.b, s); return q; } }
  if (Z === ALTA && entra(p, q, dx, dz, PEL, PEL.fin, -sP) && Math.abs(q.x - PEL.x) < .5) { q.x = lim(q.x, PEL.x - PEL.hx, PEL.x + PEL.hx); q.z = tras(q.z, PEL.fin, -sP); return q; }
  if (Z === BAJA) { const b = PEL.lim - sP * RADIO; if ((p.z - b) * sP > -.02 && dz * sP > 0 && Math.abs(q.x - PEL.x) < .5 && dz * sP > Math.abs(dx) * .35) { q.x = lim(q.x, PEL.x - PEL.hx, PEL.x + PEL.hx); q.z = tras(q.z, PEL.lim, sP); return q; } }
  empuja(q, CAJAS.get(Z), []); empuja(q, K[Z.k], K[Z.k + 'c']); { const ab = Z === BAJA && Math.abs(q.x - PEL.x) < .34; q.z = lim(q.z, Z.z0 + (ab && sP < 0 ? .001 : RADIO), Z.z1 - (ab && sP > 0 ? .001 : RADIO)); } const w = Math.max(.2, lee(NAVE.bajo, q.z) - RADIO); q.x = lim(q.x, -w, w); return q;
}
function valido(b) { if (![b.x, b.z].every(Number.isFinite) || !NIVELES.includes(b.nivel) || NIVELES.indexOf(b.nivel) > 4) return false; if (b.nivel === 'escala') { const e = cual(b.z), a = Math.min(e.a, e.b), c = Math.max(e.a, e.b); return Math.abs(b.x) < e.hx + .12 && b.z > a - .2 && b.z < c + .2; } const q = anda({ x: b.x, z: b.z, nivel: b.nivel }, 0, 0); return Math.hypot(q.x - b.x, q.z - b.z) < .12; }
const camino = crearCamino(anda);
const C = NAVE.carga, BODEGA = { x: NAVE.puestos.ESTIBADOR.x, z: NAVE.puestos.ESTIBADOR.z }, ESTIBA = C.estiba;
return { NAVE, YP: NAVE.piso, YC: NAVE.pisoCamara, ZA, cubiertaY, cubiertaAncho, enHueco, pisada, bajado, pendiente, enPeldanos, sueloDebajo, bajoY, sueloY, anda, valido, camino, zona, BODEGA, CARGA: { x: C.x, z: C.z }, ESTIBA, ENTRADA: { ...NAVE.puestos.ENTRADA, nivel: 'cubierta' } };
}
