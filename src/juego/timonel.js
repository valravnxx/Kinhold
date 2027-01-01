// Kinhold 2 — quien gobierna con caña o pinzote: los pies, clavados en la cubierta, dan pasos de verdad detrás de la caña. Antes el cuerpo iba arrastrado.
// Se pone casi de cara a la caña y mira a proa; cuando barre, la empuja o cede ante ella andando, con las dos manos. El cuerpo lo arma oficio.js («presas»).
// Todo en las medidas del barco. Solo se dibuja: ni el servidor ni la caña dependen de esto.
const lim = (x, a, b) => Math.max(a, Math.min(b, x)), sua = x => { x = lim(x, 0, 1); return x * x * (3 - 2 * x); }, girar = a => Math.atan2(Math.sin(a), Math.cos(a)), G = 180 / Math.PI;
// respira y aprieta cuando aguanta la caña metida
const pulso = () => Math.sin(reloj * 2.1) * .6 + Math.sin(reloj * 3.7) * .4;
let reloj = 0; export const tic = dt => { reloj += dt; };
const CERCA = .34, LEJOS = .48, VEL = 1.8, ANCHO = .14;   // a cuánto de la caña queda el cuerpo; a cuánto anda como mucho; medio ancho entre los pies
// el grueso de la caña en el forro de cabo, medido en los barcos: radio, cuánto queda su centro bajo cana.y y cuánto cae por metro; y dónde va cada mano, desde cana.mano
const PALO = { balandra: { r: .081, y: -.026, cae: -.047, d: -.13, i: .04 }, cuter: { r: .074, y: -.036, cae: -.137, d: .07, i: .22 } };
const gira = (x, z, g) => [x * Math.cos(g) + z * Math.sin(g), z * Math.cos(g) - x * Math.sin(g)];
// la caña: el punto a l metros de la mecha, con la caña girada a. El eje va inclinado en la balandra: al meterla, la punta baja 6 cm
const enCana = (W, a, l) => { const E = W.cana.eje, c = E.y ?? E[1], s = -(E.z ?? E[2]), q = c * l - .1 * s, k = 1 - Math.cos(a); return [Math.sin(a) * q, W.cana.y - k * s * q, W.cana.pie + l - k * c * q]; };
export const sirve = W => !!W.cana && (!W.cana.manos || !!W.cana.x(1));   // las ruedas no mueven a nadie del sitio
// v: la persona; W: la vista del barco; cana: -1..1. Devuelve dónde está el cuerpo, o null si aún viene de camino
export function gobierna(v, W, cana) {
  const F = W.F, T = F.TIMON, palo = !!W.cana.manos, a = cana * .5, m = W.cana.mano, tx = palo ? T.x + W.cana.x(cana) * .95 : Math.sin(a) * m, tz = palo ? T.z + .23 : T.z + (Math.cos(a) - 1) * m * .8, e = v.escala || 1, w = v.vista;
  let S = v.tim; if (S && reloj - S.t > .25) S = v.tim = null;
  const cer = palo ? 0 : CERCA, lej = palo ? 0 : LEJOS, nom = (s, x = S.x, z = S.z) => { const [dx, dz] = gira(s * ANCHO * e, .035 + s * .17 * S.ca * (1 - Math.min(1, Math.abs(S.v) / .5)), S.g); return [x + dx, z + dz]; };
  if (!S) { if (Math.abs(w.z - T.z) > .3 || Math.abs(girar(w.giro)) > .9 || w.x < tx + cer - .35 || w.x > tx + lej + .35) return null; S = v.tim = { t: reloj, x: w.x, z: w.z, c: w.x, g: girar(w.giro), v: 0, tx, tv: 0, dos: 0, man: 0, ca: 0, cv: 0, baja: 0, va: null, pies: {} }; for (const [k, s] of [['i', 1], ['d', -1]]) { const [x, z] = nom(s); S.pies[k] = { s, x, z, g: S.g + s * .14, u: 0 }; } }
  const dt = Math.min(.1, reloj - S.t); S.t = reloj; S.dx = undefined;
  if (dt > 0) {
    S.tv += ((tx - S.tx) / dt - S.tv) * Math.min(1, dt * 10); S.tx = tx; const c0 = S.c; if (!palo) S.c += (tx + .39 - S.c) * Math.min(1, dt * (S.dos > 0 ? 2.5 : .5)); S.c = lim(S.c, tx + cer, tx + lej); S.cv += ((S.c - c0) / dt - S.cv) * Math.min(1, dt * 14);
    // el cuerpo arranca y para con su peso
    const q = lim((S.c - S.x) * 6 + S.cv * .85, -VEL, VEL); S.v += lim(q - S.v, -13 * dt, 10 * dt); S.x += S.v * dt; S.z += (tz - S.z) * Math.min(1, dt * 5);
    const an = lim(Math.abs(S.v) / .6, 0, 1); S.ca += ((S.dos > 0 ? 1 : 0) - S.ca) * Math.min(1, dt * 5); S.g += girar((palo ? -.22 * an * Math.sign(S.v || 1) * -1 : -(.50 + .30 * S.ca + .20 * an)) - S.g) * Math.min(1, dt * (palo ? 5 : 4.5));
    S.dos = Math.max(S.dos - dt, Math.abs(S.tv) > .12 || an > .25 || Math.abs(cana) > .22 ? .7 : 0);
    S.man = lim(S.man + (S.dos > 0 ? dt / .36 : -dt / .45), 0, 1);
    // los pies, de uno en uno: sale el que más atrás se ha quedado y cae por delante de donde va el cuerpo
    const du = .46 - .09 * an, P = Object.values(S.pies);
    if (!S.va) { const err = P.map(p => { const [x, z] = nom(p.s, S.x + S.v * .16); return Math.hypot(p.x - x, p.z - z) + Math.abs(girar(S.g + p.s * .14 - p.g)) * .12; }), i = err[0] > err[1] ? 0 : 1; if (err[i] > .085) { const p = S.va = P[i]; p.u = .0001; p.x0 = p.x; p.z0 = p.z; p.g0 = p.g; } }
    if (S.va) { const p = S.va; p.u = Math.min(1, p.u + dt / du); if (p.u < .75 || p.x1 === undefined) { const [x, z] = nom(p.s, S.x + S.v * ((1 - p.u) * du + .17)); p.x1 = x; p.z1 = z; p.g1 = S.g + p.s * .14; } const k = .85 * sua(p.u) + .15 * p.u; p.x = p.x0 + (p.x1 - p.x0) * k; p.z = p.z0 + (p.z1 - p.z0) * k; p.g = p.g0 + girar(p.g1 - p.g0) * k; if (p.u >= 1) { p.u = 0; p.x1 = undefined; S.va = null; } }
    // con los pies separados la cadera baja, lo justo para que las piernas lleguen
    const L = .86 * e, D = Math.max(...P.map(p => p.u ? 0 : Math.min(.5, Math.hypot(p.x - S.x, p.z - S.z) - ANCHO * e * .6))), ba = L - Math.sqrt(L * L - Math.max(0, D) ** 2); S.baja += (ba - S.baja) * Math.min(1, dt * 10); }
  const an = lim(Math.abs(S.v) / .6, 0, 1), dist = S.x - tx, sin = S.va ? Math.sin(Math.PI * S.va.u) * S.va.s : 0, pie = p => ({ p: [p.x, F.cubiertaY(p.x, p.z) + .075 * Math.sin(Math.PI * Math.pow(p.u, .8)), p.z], c: .115, g: p.g, u: p.u }), gg = S.g * G;
  // empuja: el peso hacia la caña; cede: atrás
  const cae = palo ? 9 : lim(4 + 9 * S.ca + Math.max(dist - .42, -.05) * 75 - S.v * (S.v > 0 ? 15 : 3), -10, 26), j = { f: 'presas', pi: pie(S.pies.i), pd: pie(S.pies.d), dir: [0, 0, 1], base: { a: an > .2 || S.dos > 0 ? 'quieto' : 'timonel', s: null }, abre: .30, pel: [-sin * .018, .022 - S.baja - .065 * S.ca * (palo ? 0 : 1) - (palo ? 0 : .035 * lim(S.v, 0, 1) + .25 * lim(dist - .42, 0, .25)), cae * .0035], tor: [cae + 1.6 * S.ca * (1 - an) * pulso(), -gg * (.28 - (palo ? 0 : .32) * S.ca), sin * 2], cab: [-cae * .7, -gg * (.55 + (palo ? 0 : .22) * S.ca), -sin] };
  if (palo) { const [d, i] = W.cana.manos(cana), r = [d[0] - i[0], d[1] - i[1], d[2] - i[2]], l = Math.hypot(...r) || 1, R = r.map(q => q / l); j.md = { p: d, u: 0, f: 1, r: R, ce: 'cabo', codo: [.95, -.35, .15] }; j.mi = { p: d.map((q, n) => q + (i[n] - q) * .62), u: 0, f: 1, r: R, ce: 'cabo', codo: [.95, -.35, .15] }; }
  else { const B = PALO[F.tipo] || PALO.balandra, d = [Math.sin(a), 0, Math.cos(a)], r = B.r - .0135, pon = (l, ph) => { const f = ph / G;  const p = enCana(W, a, m + l), x = -Math.sin(f) * r; p[1] += B.y + B.cae * l + Math.cos(f) * r; p[0] += x * Math.cos(a); p[2] -= x * Math.sin(a); return p; }; j.md = { p: pon(B.d, 60), u: 0, f: 1, r: d, ce: 'gruesa', codo: [.95, -.3, -.1] }; 
    // la izquierda va del costado a la caña por fuera y por arriba, abierta, y solo cierra al llegar
    const mk = sua(S.man), [lx, lz] = gira(.27 * e, .10, S.g), de = [S.x + lx, F.cubiertaY(S.x, S.z) + .80 * e, S.z + lz], a_ = pon(B.i, 35); j.mi = { p: a_.map((q, n) => de[n] + (q - de[n]) * mk + (n === 1 ? .07 * Math.sin(Math.PI * mk) : 0)), u: 0, f: S.man > 0 ? 1 : 0, r: d.map(q => -q), ce: S.man > .85 ? 'gruesa' : 'abre', codo: [.95, -.3, .1] }; }
  S.j = j; v.labora(j); w.x = S.x; w.z = S.z; w.giro = S.g; return S; }
// al soltar la caña, quien no es uno mismo vuelve a su sitio sin saltos
export function queda(v) { const S = v.tim, w = v.vista; if (!S || reloj - S.t < .001) return; const k = 1 - sua((reloj - S.t) / .5); if (k <= 0) { v.tim = null; return; } if (S.dx === undefined) { S.dx = S.x - w.x; S.dz = S.z - w.z; S.dg = girar(S.g - w.giro); } if (Math.hypot(S.dx, S.dz) > 1) return; w.x += S.dx * k; w.z += S.dz * k; w.giro += S.dg * k; }
