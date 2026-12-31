// Kinhold 2 — las manos en el cabo: tirar de una driza mano sobre mano y hacerla firme en su cabilla, vistos desde fuera.
// El cuerpo, los hombros, las muñecas y los dedos se mueven a la vez a partir de una sola cosa: por dónde va el cabo. Cada mano que agarra viaja con él;
// la que suelta se abre, rodea a la otra y vuelve a cerrar arriba. El ritmo es el de una persona, por deprisa que se arrastre el dedo en la pantalla.
import * as THREE from 'three';
const lisa = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); }, dado = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5; return x - Math.floor(x); };
const G = Math.PI / 180, lim = (x, a, b) => Math.min(b, Math.max(a, x)), sua = x => { x = lim(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10); }, mez = (a, b, k) => a + (b - a) * k, X = new THREE.Vector3(1, 0, 0), V = () => new THREE.Vector3(), Q = () => new THREE.Quaternion();
// curva por claves [t, v], cíclica en 1 y sin pasarse de las claves
const curva = K => { const n = K.length, T = K.map(k => k[0]), Y = K.map(k => k[1]), h = i => (i < n - 1 ? T[i + 1] : T[0] + 1) - T[i], d = i => (Y[(i + 1) % n] - Y[i]) / h(i), m = Y.map((_, i) => { const a = d((i + n - 1) % n), b = d(i); return a * b <= 0 ? 0 : 2 * a * b / (a + b); }); return p => { p -= Math.floor(p); let i = n - 1; for (let k = 0; k < n; k++) if (T[k] <= p) i = k; if (p < T[0]) { p += 1; i = n - 1; } const w = h(i), t = (p - T[i]) / w, u = 1 - t, j = (i + 1) % n; return u * u * (1 + 2 * t) * Y[i] + t * u * u * w * m[i] + t * t * (3 - 2 * t) * Y[j] - t * t * u * w * m[j]; }; };
// ---- un tirón, de 0 a 1. Primero se deja caer el peso con el brazo estirado; luego dobla el codo; al final se endereza para el siguiente
const PESO = curva([[.02, .06], [.16, .16], [.48, .94], [.62, 1], [.84, .42]]), PECHO = curva([[.06, .0], [.24, .16], [.60, .96], [.72, 1], [.90, .40]]), CABO = p => sua((p - .05) / .88) * .94 + p * .06;
const SUELTA = 1.07, ABRE = 1.20, LLEGA = 1.82;   // de 0 a 2, la vida de una mano: agarra, tira, acompaña, suelta, sube, cierra
// dedos, en grados por falange: índice, medio, anular y meñique, y lo que cierra el pulgar. «cabo» está calculado para que las tres falanges de cada dedo
// apoyen en un cabo de 27 mm que cruza la palma por AGARRE (herramientas/movimientos/agarre.py): ni lo atraviesan ni quedan en el aire
const NOM = ['indice', 'medio', 'anular', 'menique'], AGARRE = [0, 10.15, 2.76], pose = (a, b, c, d, p) => [...a, ...b, ...c, ...d, p];
const D = { cabo: pose([87, 66, 60], [76, 66, 75], [63, 69, 63], [20, 64, 61], .60), abre: pose([12, 14, 6], [14, 18, 8], [16, 20, 9], [12, 24, 10], .05), busca: pose([34, 30, 14], [34, 32, 18], [32, 34, 18], [14, 34, 16], .12), flojo: pose([62, 50, 34], [60, 52, 40], [52, 54, 40], [18, 52, 40], .42), pinza: pose([80, 62, 50], [70, 62, 60], [66, 74, 60], [30, 72, 58], .60) };
// por dónde pasa la mano alrededor de la cabilla, dos puntos por paso: [lado, alto, hacia fuera]. Por detrás de la cabilla pasa el cabo, no la mano
const VUELTA = [[-.145, -.070, .115], [.0, -.125, .150], [.145, -.070, .115], [.02, .060, .165], [-.150, .215, .105], [.0, .330, .115], [.150, .215, .105], [-.02, .060, .170]];
export const giraMano = (s, o = [0, 0, 0]) => { const x = ((s - 1) * 2 % 8 + 8) % 8, i = Math.floor(x), t = x - i, p = k => VUELTA[(i + k + 8) % 8]; for (let c = 0; c < 3; c++) { const a = p(-1)[c], b = p(0)[c], d = p(1)[c], e = p(2)[c]; o[c] = .5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t * t * t); } return o; };
export function crearOficio(g, H, clips) {
  const pul = (n, c, w) => { const t = clips[c]?.tracks.find(t => t.name === n + '.quaternion'); return t ? new THREE.Quaternion().fromArray(t.values, Math.floor(t.times.length * w) * 4) : H[n].quaternion.clone(); };
  const lado = (N, q, s) => ({ s, ho: H[N + 'Shoulder'], b: H[N + 'Arm'], a: H[N + 'ForeArm'], m: H[N + 'Hand'], ag: new THREE.Vector3(...AGARRE), muslo: H[N + 'UpLeg'], pierna: H[N + 'Leg'], pie: H[N + 'Foot'], de: NOM.map(n => [1, 2, 3].map(i => { const h = H[n + i + '_' + q], r = h.userData.reposo; return [h, new THREE.Quaternion(...(r || h.quaternion.toArray()))]; })), pu: [1, 2, 3].map(i => { const n = 'pulgar' + i + '_' + q; return [H[n], pul(n, 'estirarse', .42), pul(n, 'atar', 0)]; }), T: V(), R: V(), F: V(), D: [...D.flojo], Qv: Q(), gira: false });
  const M = { i: lado('Left', 'l', 1), d: lado('Right', 'r', -1) }, ES = [H.Spine02, H.Spine01, H.Spine], huesos = [H.Hips, ...ES, H.neck, H.Head, ...['i', 'd'].flatMap(k => { const m = M[k]; return [m.ho, m.b, m.a, m.m, m.muslo, m.pierna, m.pie, ...m.de.flat().map(x => x[0]), ...m.pu.map(x => x[0])]; })], guarda = huesos.map(h => [h, Q(), Q(), Q()]), pC = V(), pC2 = V();
  const v = Array.from({ length: 12 }, V), q = Array.from({ length: 8 }, Q), eu = new THREE.Euler(), qg = Q(), qi = Q(), mm = new THREE.Matrix4(); let cambio = 0; const caderaA = V(); let peso = 0, job = null, e = 1, azar = 0, viejo = null;
  // gira un hueso en el mundo
  const gira = (h, r) => { h.getWorldQuaternion(q[0]).premultiply(r); h.parent.getWorldQuaternion(q[1]).invert(); h.quaternion.copy(q[1].multiply(q[0])); h.updateMatrixWorld(true); };
  const ponQ = (h, w) => { h.parent.getWorldQuaternion(q[1]).invert(); h.quaternion.copy(q[1].multiply(w)); h.updateMatrixWorld(true); };
  // (inclina adelante, gira a su izquierda, ladea a su derecha), en los ejes de la persona
  const giro = (a, b, c, o) => o.setFromEuler(eu.set(a * G, b * G, c * G, 'YXZ')).premultiply(qg).multiply(qi);
  const alza = (h, a, b) => gira(h, q[2].setFromUnitVectors(a, b));
  // dos huesos hasta T, doblando hacia E
  function dos(A, B, C, T, E, tope = .998) { const S = A.getWorldPosition(v[0]), P = B.getWorldPosition(v[1]), F = C.getWorldPosition(v[2]), l1 = S.distanceTo(P), l2 = P.distanceTo(F), d = v[3].subVectors(T, S), L = lim(d.length(), Math.abs(l1 - l2) + .01, (l1 + l2) * tope); d.normalize(); const x = (l1 * l1 - l2 * l2 + L * L) / (2 * L), y = Math.sqrt(Math.max(0, l1 * l1 - x * x)), n = v[4].copy(E).addScaledVector(d, -E.dot(d)).normalize(), K = v[5].copy(S).addScaledVector(d, x).addScaledVector(n, y), Z = v[6].copy(S).addScaledVector(d, L); alza(A, v[7].subVectors(P, S).normalize(), v[8].subVectors(K, S).normalize()); B.getWorldPosition(v[1]); C.getWorldPosition(v[2]); alza(B, v[7].subVectors(v[2], v[1]).normalize(), v[8].subVectors(Z, v[1]).normalize()); }
  // la mano k agarra en T (centro del puño) un cabo que sale por el índice hacia R; F: hacia dónde querrían ir los dedos
  function mano(k, T, R, codo, tope = .53, gmax = 1e9) {
    const m = M[k], hY = v[9], hX = v[10], hZ = v[11], esc = m.m.getWorldScale(pC2).x; let mu = pC.copy(T);
    for (let vez = 0; vez < 3; vez++) { dos(m.b, m.a, m.m, mu, codo); m.a.getWorldPosition(v[0]); m.m.getWorldPosition(v[1]); hY.subVectors(v[1], v[0]).normalize();
      // el cabo cruza la palma entre 58 y 122 grados: el resto lo pone la muñeca
      const c = lim(hY.dot(R), -tope, tope); hZ.copy(hY).addScaledVector(R, -hY.dot(R)); if (!m.fijo) { m.F.set(0, .1, 1); m.fijo = true; } v[2].copy(m.F).applyQuaternion(qg); v[2].addScaledVector(R, -v[2].dot(R)).normalize(); hZ.addScaledVector(v[2], .45).normalize(); if (vez === 2) m.F.copy(hZ).applyQuaternion(qi); hY.copy(hZ).multiplyScalar(Math.sqrt(1 - c * c)).addScaledVector(R, c);
      hX.copy(R).multiplyScalar(-m.s); hX.addScaledVector(hY, -hX.dot(hY)).normalize(); hZ.crossVectors(hX, hY); mm.makeBasis(hX, hY, hZ); q[3].setFromRotationMatrix(mm); if (gmax < 1e8) { if (m.gira) q[3].copy(q[7].copy(qg).multiply(m.Qv).rotateTowards(q[3], gmax)); if (vez === 2) { m.Qv.copy(qi).multiply(q[3]); m.gira = true; } } mu = pC.copy(m.ag).multiplyScalar(esc).applyQuaternion(q[3]).negate().add(T); }
    dos(m.b, m.a, m.m, mu, codo);
    // el giro de la palma lo hace el antebrazo entero, no la muñeca de golpe
    m.a.getWorldQuaternion(q[4]); q[5].copy(q[4]).invert().multiply(q[3]); let tw = 2 * Math.atan2(q[5].y, q[5].w); tw = Math.atan2(Math.sin(tw), Math.cos(tw)); m.a.quaternion.multiply(q[6].setFromAxisAngle(v[0].set(0, 1, 0), tw * .62)); m.a.updateMatrixWorld(true); ponQ(m.m, q[3]);
  }
  const cierra = (m, P, dt, r = 16) => { const k = 1 - Math.exp(-dt * r); for (let i = 0; i < 13; i++) m.D[i] += (P[i] - m.D[i]) * k; m.de.forEach((d, i) => d.forEach(([h, r0], n) => h.quaternion.copy(r0).multiply(q[6].setFromAxisAngle(X, m.D[i * 3 + n] * G)))); for (const [h, a, b] of m.pu) h.quaternion.copy(a).slerp(b, m.D[12] / .4); };
  // el cuerpo sobre los pies, que no se mueven del sitio
  function cuerpo(o) {
    const P = ['i', 'd'].map(k => { const m = M[k], p = m.pie.getWorldPosition(V()), r = m.pierna.getWorldPosition(V()), c = m.muslo.getWorldPosition(V()); return [m, p, m.pie.getWorldQuaternion(Q()), r.sub(c.add(p).multiplyScalar(.5)).normalize()]; });
    H.Hips.getWorldPosition(pC).add(pC2.set(...o.pel).multiplyScalar(e).applyQuaternion(qg)); H.Hips.position.copy(H.Hips.parent.worldToLocal(pC)); gira(H.Hips, giro(...o.pr, q[7])); for (const h of ES) gira(h, giro(o.tor[0] / 3, o.tor[1] / 3, o.tor[2] / 3, q[7])); gira(H.neck, giro(o.cab[0] * .4, o.cab[1] * .4, o.cab[2] * .4, q[7])); gira(H.Head, giro(o.cab[0] * .6, o.cab[1] * .6, o.cab[2] * .6, q[7]));
    for (const k of ['i', 'd']) { const m = M[k], h = o['h' + k]; gira(m.ho, giro(0, -m.s * h[1], -m.s * -h[0], q[7])); }
    P.forEach(([m, p, w, r], i) => { const t = o.talon?.[i] || 0, zp = o.pasos?.[i] || 0; if (zp) p.addScaledVector(pC2.set(0, 0, 1).applyQuaternion(qg), zp * e).addScaledVector(pC2.set(0, 1, 0).applyQuaternion(qg), .05 * Math.sin(Math.PI * peso)); if (t) { p.addScaledVector(pC2.set(0, 1, 0).applyQuaternion(qg), t * e * .135); p.addScaledVector(pC2.set(0, 0, 1).applyQuaternion(qg), t * t * e * .03); } dos(m.muslo, m.pierna, m.pie, p, r, .9985); ponQ(m.pie, t ? giro(t * 57, 0, 0, q[7]).clone().multiply(w) : w); });
  }
  const suelta = { s: 0, w: 0, vel: 0, k0: null, quieto: 9, t: 0, tir: 0, n: 0, y: [0, 0, 0], ax: V(), ax1: V(), listo: false };
  const O = { get peso() { return peso; }, get estado() { return suelta; }, M,
    // j: { f: 'tira' | 'larga' | 'nudo', k, n, arriba, abajo, pin } en las medidas del padre (el barco). null: se deja, sin tirones
    pon(j) { if (j && (!job || (job.f === 'nudo') !== (j.f === 'nudo') || peso < .01)) { if (peso > .01) { cambio = 1; for (const x of guarda) x[3].copy(x[0].quaternion); caderaA.copy(H.Hips.position); } else M.i.fijo = M.d.fijo = M.d.gira = false; Object.assign(suelta, { ri: 0, w: .1 + 2 * Math.round(Math.random()), vel: 0, k0: j.k, quieto: 9, t: 0, s: j.n || 0, tir: 0, listo: false }); } if (j) job = j; viejo = !j; },
    reinicia() { M.i.fijo = M.d.fijo = M.d.gira = false; suelta.listo = false; suelta.s = 0; }, get activo() { return !!job && !viejo; }, huesos,
    // la driza que se iza: recta y tensa hasta las manos, y de ahí cae floja a cubierta. Medidas del padre
    cabo() { const L = O.linea; if (!L) return []; const { alto: a, bajo: b, arriba: t, suelo: s } = L, d = [a.x - b.x, a.y - b.y, a.z - b.z], en = k => [b.x + d[0] * k, b.y + d[1] * k, b.z + d[2] * k], pu = O.punos.map((p, i) => [p, O.firme[i]]).filter(q => q[1]).sort((x, y) => y[0].y - x[0].y).map(q => q[0].toArray()), h = b.y - s, o = .015 * Math.sin(suelta.t * 2.1); return [job.alto || [t[0] - .02, t[1] + 3.3, t[2]], t, en(1.35), en(1.02), en(.66), en(.33), en(.0), [b.x - .01, b.y - h * .22, b.z - .015 + o], [b.x - .05, b.y - h * .55, b.z + .06 + o], [b.x - .10, s + .10, b.z + .13], [b.x - .02, s + .02, b.z + .22], [b.x + .16, s + .018, b.z + .20], [b.x + .14, s + .018, b.z + .04], [b.x - .04, s + .025, b.z + .05]]; },
    // el nudo tal como lo llevan sus manos, y el chicote que sale del puño
    vueltas(Nudo) { const n = O.nudo_ ||= new Nudo(), k = Math.min(12, Math.floor(suelta.s + 1e-4)); n.hechos = Array.from({ length: k }, (_, i) => ['bi', 'bd', 'ai', 'ad'][i % 4]); n.punta = [suelta.y[0], suelta.y[1]]; n.fin = false; return n; },
    chicote() { const p = O.punos[1], a = O.ejeP, k = q => [p.x + a.x * q, p.y + a.y * q, p.z + a.z * q], b = k(-.075), o = .012 * Math.sin(suelta.t * 2.3); return [k(.06), k(0), k(-.05), [b[0] - .01, b[1] - .10, b[2] - .02 + o], [b[0] - .02, b[1] - .30, b[2] + o], [b[0] - .06, b[1] - .52, b[2] + .05]]; }, ejeP: V(),
    // dónde queda el cabo en cada puño, para dibujarlo: [alto, bajo] en medidas del padre
    punos: [V(), V()], firme: [1, 1],
    paso(dt, padre, escala, panza = 0) {
      if (!job) return; if (dt > 0) peso = lim(peso + (viejo ? -dt / .30 : dt / .26), 0, 1); if (peso <= 0 && viejo) { job = null; return; } const S = suelta, j = job; e = escala; S.t += dt; O.padre = padre; g.getWorldQuaternion(qg); qi.copy(qg).invert(); for (const x of guarda) x[1].copy(x[0].quaternion); const hp = H.Hips.position.clone();
      const mundo = (x, y, z, o) => padre.localToWorld(o.set(x, y, z)), al = (a, b = 1) => Math.sin(S.t * a * b + azar) , resp = Math.sin(S.t * 1.75);
      // el barco se mueve: la persona corrige con la cadera y el pecho
      const up = pC.set(0, 1, 0).applyQuaternion(qi), bz = lim(Math.asin(lim(up.x, -1, 1)) / G * .5, -7, 7), bx = lim(Math.asin(lim(up.z, -1, 1)) / G * .5, -6, 6);
      if (j.f === 'nudo') nudo(dt, j, S, mundo, resp, bx, bz); else tira(dt, j, S, mundo, resp, bx, bz, panza);
      if (cambio > 0) { const c = sua(cambio); for (const x of guarda) x[0].quaternion.slerp(x[3], c); H.Hips.position.lerp(caderaA, c); cambio = Math.max(0, cambio - dt / .55); g.updateMatrixWorld(true); }
      const p = peso * peso * (3 - 2 * peso); if (p < 1) { for (const x of guarda) x[0].quaternion.copy(x[2].copy(x[0].quaternion)).slerp(x[1], 1 - p); H.Hips.position.lerp(hp, 1 - p); g.updateMatrixWorld(true); } } };
  // ------------------------------------------------ mano sobre mano
  const fuerte = n => dado(Math.floor(n / 4) + 9) * 4 >= n % 4 && dado(Math.floor(n / 4) + 9) * 4 < n % 4 + 1;   // uno de cada cuatro, más lento y con todo el cuerpo
  function tira(dt, j, S, mundo, resp, bx, bz, panza) {
    const larga = j.f === 'larga', dk = j.k - S.k0; S.k0 = j.k; if (Math.abs(dk) > .0005) S.quieto = 0; else S.quieto += dt; const ac = larga || S.quieto < .30;
    if (dt > 0) { S.ri = mez(S.ri || 0, lim(Math.abs(dk) / dt, 0, 3), 1 - Math.exp(-dt * 2)); if (ac) { const o = larga ? -.62 : lim(.66 + S.ri * .20, .66, 1.12) * (.86 + .30 * dado(S.n)) * (fuerte(S.n) ? .84 : 1); S.vel += (o - S.vel) * (1 - Math.exp(-dt * 5)); } else { const f = Math.ceil(S.w - .0301) + .03 - S.w; S.vel = Math.min(Math.max(S.vel, .30), .16 + f * 2.4); if (f < .012) { S.vel = 0; S.w += f; } } const n0 = Math.floor(S.w); S.w += S.vel * dt; if (Math.floor(S.w) !== n0) S.n++; }
    const w = ((S.w % 2) + 2) % 2, p = w % 1, fu = larga ? .40 : 1, ag = S.vel === 0 ? 1 : 0; S.ag = mez(S.ag ?? 1, ag, 1 - Math.exp(-dt * 3)); const va = S.va = mez(S.va ?? 1, fuerte(Math.floor(S.w + .0)) ? 1.30 : .88 + .20 * dado(S.w | 0), 1 - Math.exp(-dt * 6)), tironcito = S.ag * Math.max(0, Math.sin(S.t * 1.9)) ** 8, cuelga = Math.sin(Math.PI * lim(p / .62, 0, 1)) ** 2 * fu * va * (1 - S.ag), d = PESO(p) * fu * va + S.ag * .22 + tironcito * .16, d2 = PECHO(p) * fu * va + S.ag * .10, A = -Math.cos(Math.PI * (w + .10)), qr = S.ag;
    cuerpo({ pel: [A * .022 + qr * .006 * Math.sin(S.t * .7), .012 - .150 * d + resp * .002, .030 - .070 * d - .032 * cuelga - qr * (.030 + .010 * resp)], pr: [-1 + 9.5 * d - 5.5 * cuelga - 3 * qr + bx, A * 4, bz], tor: [-9 + 25 * d2 + bx * .5 - resp * (.7 + 1.6 * qr), A * 11 + qr * 2.5 * Math.sin(S.t * .55), -A * 5.5 + bz * .6], cab: [-7 - 20 * d2 + 4 * p + 3 * cuelga, -A * 9, A * 4 - bz * .8], hi: hom(w, 0), hd: hom(w, 1), talon: [0, .10 + .34 * d] });
    // la línea del cabo: de la pasteca, arriba, hasta la barriga
    const la = largo(), y1 = j.suelo + .80 * 1.78 * e + .90 * la, y0 = y1 - 1.36 * la, T = (y, o) => { const zb = j.z + .315 + panza, k = (y - y0) / (j.arriba[1] - y0); return o.set(mez(j.x + .015, j.arriba[0], k), y, mez(zb, j.arriba[2], k)); }, DY = y1 - y0;
    mundo(...j.arriba, v[1]); const alto = T(y1, V()), bajo = T(y0, V()); O.linea = { alto, bajo, arriba: j.arriba, suelo: j.suelo }; O.corre = DY * (Math.floor(S.w) + CABO(p)); const R = mundo(...alto.toArray(), V()).sub(mundo(...bajo.toArray(), V())).normalize();
    ['i', 'd'].forEach((k, n) => { const m = M[k], h = ((w - n) % 2 + 2) % 2, aqui = V(), baja = q => .085 * e * dado(n * 31 + Math.floor((S.w - n) / 2) + q); let ce, y, fu_ = 0, at = 0;
      if (h < SUELTA) { y = y1 - baja(0) - DY * (Math.floor(h) + CABO(h % 1)); ce = D.cabo; fu_ = 1; } else { const u = lisa((h - SUELTA) / (2 - .10 - SUELTA)), yb = y1 - baja(0) - DY * (1 + CABO(SUELTA - 1)); y = mez(yb, y1 - baja(1), u); at = Math.sin(Math.PI * lim((h - SUELTA) / (1.93 - SUELTA), 0, 1)); at = Math.pow(at, .7); ce = h < ABRE ? D.abre : h < LLEGA ? (h < 1.6 ? D.abre : D.busca) : D.cabo; }
      T(y, aqui); aqui.x += m.s * at * .150 * e; aqui.z += at * .020 * e; mundo(aqui.x, aqui.y, aqui.z, m.T); cierra(m, ce, dt, h < SUELTA ? 26 : h > LLEGA ? 24 : 15); O.punos[n].copy(aqui); O.firme[n] = fu_;
      const alt = lim((y - y0) / DY, 0, 1), co = v[9].set(m.s * mez(.75, .95, alt), mez(-.75, -.55, alt), mez(-.85, .05, alt)).applyQuaternion(qg).clone(); m.R.copy(R); mano(k, m.T, m.R, co); });
  }
  const largo = () => (M.i.b.getWorldPosition(v[1]).distanceTo(M.i.a.getWorldPosition(v[2])) + v[2].distanceTo(M.i.m.getWorldPosition(v[3])));
  const HOM = curva([[.0, 15], [.20, 12], [.50, 1], [.62, -3], [.75, 3], [.92, 14]]), hom = (w, n) => { const h = (((w - n) % 2 + 2) % 2) / 2; return [HOM(h), HOM(h) * .45]; };
  // ------------------------------------------------ hacer firme en la cabilla
  const uv = [0, 0, 0], ant = V(), EJE = new THREE.Vector3(.10, .90, .30),   // el puño casi no cambia de postura: pulgar arriba, y se inclina un poco hacia donde va el cabo
     real = (k, n) => O.padre.worldToLocal(O.punos[n].copy(M[k].ag).applyMatrix4(M[k].m.matrixWorld));   // el cabo pasa por donde está el puño de verdad
  const postura = (ti, resp, bx, bz) => { const yo = suelta.y, B = suelta.baja; cuerpo({ pel: [-yo[0] * .10, -.085 - .012 * resp * .3 - .02 * ti + yo[1] * .06 - B * 1.25, -.035 - B * .25 - .03 * ti], pr: [9 + B * 38 + bx + 2 * ti, yo[0] * 14, bz], tor: [-2 - yo[1] * 15 + bx * .5 - resp * .6 - 4 * ti, yo[0] * 26, yo[0] * -10 + bz * .6], cab: [-6 - B * 30 + yo[1] * -14, -yo[0] * 30, -bz * .8 + 3], hi: [2, 9], hd: [1 + yo[1] * 14, 10 - yo[0] * 14], talon: [0, .42 + .10 * ti], pasos: [.09, -.17] }); };
  function nudo(dt, j, S, mundo, resp, bx, bz) {
    // la mano sigue a las vueltas que lleva dadas, sin saltos y a paso de persona
    const o = Math.min(12, j.n), f = o - S.s; if (dt > 0) { const vm = lim(f * 3.2, 0, 2.1); S.vel += (vm - S.vel) * (1 - Math.exp(-dt * 7)); const a = Math.floor(S.s / 4 + 1e-4); S.s = Math.min(o, S.s + S.vel * dt); if (f < .002) S.s = o; if (Math.floor(S.s / 4 + 1e-4) > a) S.tir = 1; S.tir = Math.max(0, S.tir - dt / .85); S.quieto = f > .02 ? 0 : S.quieto + dt; }
    giraMano(S.s || .12, uv); const ti = S.tir > 0 ? Math.sin(Math.PI * Math.min(1, (1 - S.tir) * 1.25)) ** 2 : 0, es = Math.min(1, S.quieto / .6), re = es * Math.max(0, Math.sin(S.t * 1.15)) ** 6; const u = uv[0] + .012 * es * Math.sin(S.t * .9), vv = uv[1] - .050 * ti - .018 * re, de = uv[2] + .075 * ti + .030 * re;
    // cada cuerpo se agacha lo que necesita para llegar al punto más bajo sin estirar el brazo del todo
    if (!S.listo) { const yo = S.y; yo[0] = 0; yo[1] = -.12; S.baja = 0; const hp = H.Hips.position.clone(), la = largo(); for (let k = 0; k < 5; k++) { postura(0, 0, 0, 0); const d = M.d.b.getWorldPosition(v[0]).distanceTo(mundo(j.pin[0], j.pin[1] - .125, j.pin[2] - .15, v[1])) - .085 * e; for (const x of guarda) x[0].quaternion.copy(x[1]); H.Hips.position.copy(hp); g.updateMatrixWorld(true); if (d < la * .97) break; S.baja += .03; } }
    const yo = S.y; for (const [i, x] of [u, vv, de].entries()) yo[i] = S.listo ? mez(yo[i], x, 1 - Math.exp(-dt * 18)) : x;
    postura(ti, resp, bx, bz);
    const [px, py, pz] = j.pin, T = M.d.T, L = M.i.T; mundo(px - yo[0], py + yo[1], pz - yo[2], T);
    // el cabo entra por el índice, desde lo último que rodeó, y cae por el meñique
    const n0 = Math.floor(S.s + 1e-4), prev = n0 ? VUELTA[((n0 - 1) * 2) % 8] : [-.03, .36, .03], pr2 = S.s - n0 < .25 && n0 ? VUELTA[((n0 - 2) * 2 + 8) % 8] : prev; mundo(px - pr2[0] * .8, py + pr2[1] * .8 + .05, pz - .02, ant).sub(T).normalize(); ant.applyQuaternion(qi).multiplyScalar(.42).add(EJE).normalize(); if (!S.listo) { S.ax.copy(ant); S.ax1.copy(ant); } else { S.ax1.lerp(ant, 1 - Math.exp(-dt * 7)); S.ax.lerp(S.ax1, 1 - Math.exp(-dt * 9)).normalize(); } S.listo = true;
    cierra(M.d, S.vel > .1 || ti ? D.cabo : re > .2 ? D.pinza : D.cabo, dt, 12); mano('d', T, v[8].copy(S.ax).applyQuaternion(qg).clone(), v[9].set(-.95, -.62, -.35).applyQuaternion(qg).clone(), .72, 5.5 * dt); real('d', 1);
    O.ejeP.set(1, 0, 0).applyQuaternion(M.d.m.getWorldQuaternion(q[0])).transformDirection(mm.copy(O.padre.matrixWorld).invert());   // el cabo cruza el puño por donde lo cruza de verdad
    // la izquierda aguanta el cabo que baja, por encima de la cabilla
    const yi = .465 - .060 * ti + .012 * Math.sin(S.t * .8) + .020 * yo[1], zi = .042 - .030 * ti - .02 * re + .06 * Math.abs(yo[0]) * .3; mundo(px + .036 - yo[0] * .10, py + yi, pz + zi, L); cierra(M.i, D.cabo, dt, 12); mano('i', L, pC.set(.02, 1, .03).applyQuaternion(qg).normalize().clone(), v[9].set(.9, -.70, -.3).applyQuaternion(qg).clone()); real('i', 0); 
  }
  azar = Math.random() * 6; return O;
}
