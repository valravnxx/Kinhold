// Kinhold 2 — las manos en el cabo: tirar de una driza mano sobre mano y hacerla firme en su cabilla, vistos desde fuera.
// El cuerpo, los hombros, las muñecas y los dedos se mueven a la vez a partir de una sola cosa: por dónde va el cabo. Cada mano que agarra viaja con él;
// la que suelta se abre, rodea a la otra y vuelve a cerrar arriba. El ritmo es el de una persona, por deprisa que se arrastre el dedo en la pantalla.
import * as THREE from 'three';
const CLASE = f => f === 'nudo' ? 1 : f === 'presas' ? 2 : f === 'porta' ? 3 : f === 'quita' ? 4 : f === 'cobra' ? 5 : 0, lisa = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); }, dado = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5; return x - Math.floor(x); };
const G = Math.PI / 180, G_ = G, lim = (x, a, b) => Math.min(b, Math.max(a, x)), sua = x => { x = lim(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10); }, mez = (a, b, k) => a + (b - a) * k, X = new THREE.Vector3(1, 0, 0), V = () => new THREE.Vector3(), Q = () => new THREE.Quaternion();
// curva por claves [t, v], cíclica en 1 y sin pasarse de las claves
const curva = K => { const n = K.length, T = K.map(k => k[0]), Y = K.map(k => k[1]), h = i => (i < n - 1 ? T[i + 1] : T[0] + 1) - T[i], d = i => (Y[(i + 1) % n] - Y[i]) / h(i), m = Y.map((_, i) => { const a = d((i + n - 1) % n), b = d(i); return a * b <= 0 ? 0 : 2 * a * b / (a + b); }); return p => { p -= Math.floor(p); let i = n - 1; for (let k = 0; k < n; k++) if (T[k] <= p) i = k; if (p < T[0]) { p += 1; i = n - 1; } const w = h(i), t = (p - T[i]) / w, u = 1 - t, j = (i + 1) % n; return u * u * (1 + 2 * t) * Y[i] + t * u * u * w * m[i] + t * t * (3 - 2 * t) * Y[j] - t * t * u * w * m[j]; }; };
// ---- un tirón, de 0 a 1. Primero se deja caer el peso con el brazo estirado; luego dobla el codo; al final se endereza para el siguiente
const PESO = curva([[.02, .06], [.16, .16], [.48, .94], [.62, 1], [.84, .42]]), PECHO = curva([[.06, .0], [.24, .16], [.60, .96], [.72, 1], [.90, .40]]), CABO = p => sua((p - .05) / .88) * .94 + p * .06;
// lo mismo alrededor de una cornamusa, que está tumbada: [hacia fuera, a lo largo de la regala, alto]
const CORNA = [[-.125, -.055, .120], [.0, -.140, .100], [.090, -.055, .135], [.0, .062, .185], [-.125, .185, .120], [.0, .270, .100], [.090, .185, .135], [.0, .062, .185]];
const SUELTA = 1.07, ABRE = 1.20, LLEGA = 1.82;   // de 0 a 2, la vida de una mano: agarra, tira, acompaña, suelta, sube, cierra
// dedos, en grados por falange: índice, medio, anular y meñique, y lo que cierra el pulgar. «cabo» está calculado para que las tres falanges de cada dedo
// apoyen en un cabo de 27 mm que cruza la palma por AGARRE (herramientas/movimientos/agarre.py): ni lo atraviesan ni quedan en el aire
const NOM = ['indice', 'medio', 'anular', 'menique'], AGARRE = [0, 10.15, 2.76], pose = (a, b, c, d, p) => [...a, ...b, ...c, ...d, p];
const D = { cabo: pose([87, 66, 60], [76, 66, 75], [63, 69, 63], [20, 64, 61], .60), abre: pose([12, 14, 6], [14, 18, 8], [16, 20, 9], [12, 24, 10], .05), busca: pose([34, 30, 14], [34, 32, 18], [32, 34, 18], [14, 34, 16], .12), flojo: pose([62, 50, 34], [60, 52, 40], [52, 54, 40], [18, 52, 40], .42), pinza: pose([80, 62, 50], [70, 62, 60], [66, 74, 60], [30, 72, 58], .60) };
// por dónde pasa la mano alrededor de la cabilla, dos puntos por paso: [lado, alto, hacia fuera]. Por detrás de la cabilla pasa el cabo, no la mano
const VUELTA_ = [[-.145, -.070, .115], [.0, -.125, .150], [.145, -.070, .115], [.02, .060, .165], [-.150, .215, .105], [.0, .330, .115], [.150, .215, .105], [-.02, .060, .170]];
export const giraMano = (s, o = [0, 0, 0], VUELTA = VUELTA_) => { const x = ((s - 1) * 2 % 8 + 8) % 8, i = Math.floor(x), t = x - i, p = k => VUELTA[(i + k + 8) % 8]; for (let c = 0; c < 3; c++) { const a = p(-1)[c], b = p(0)[c], d = p(1)[c], e = p(2)[c]; o[c] = .5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t * t + (3 * b - a - 3 * d + e) * t * t * t); } return o; };
export function crearOficio(g, H, clips, reposoPie) {
  const pul = (n, c, w) => { const t = clips[c]?.tracks.find(t => t.name === n + '.quaternion'); return t ? new THREE.Quaternion().fromArray(t.values, Math.floor(t.times.length * w) * 4) : H[n].quaternion.clone(); };
  const lado = (N, q, s) => ({ s, ho: H[N + 'Shoulder'], b: H[N + 'Arm'], a: H[N + 'ForeArm'], m: H[N + 'Hand'], ag: new THREE.Vector3(...AGARRE), muslo: H[N + 'UpLeg'], pierna: H[N + 'Leg'], pie: H[N + 'Foot'], de: NOM.map(n => [1, 2, 3].map(i => { const h = H[n + i + '_' + q], r = h.userData.reposo; return [h, new THREE.Quaternion(...(r || h.quaternion.toArray()))]; })), pu: [1, 2, 3].map(i => { const n = 'pulgar' + i + '_' + q; return [H[n], pul(n, 'estirarse', .42), pul(n, 'atar', 0)]; }), T: V(), R: V(), F: V(), D: [...D.flojo], Qv: Q(), gira: false });
  const M = { i: lado('Left', 'l', 1), d: lado('Right', 'r', -1) }, ES = [H.Spine02, H.Spine01, H.Spine], huesos = [H.Hips, ...ES, H.neck, H.Head, ...['i', 'd'].flatMap(k => { const m = M[k]; return [m.ho, m.b, m.a, m.m, m.muslo, m.pierna, m.pie, ...m.de.flat().map(x => x[0]), ...m.pu.map(x => x[0])]; })], guarda = huesos.map(h => [h, Q(), Q(), Q(), Q(), Q()]), pC = V(), pC2 = V();
  const v = Array.from({ length: 12 }, V), q = Array.from({ length: 8 }, Q), eu = new THREE.Euler(), qg = Q(), qi = Q(), mm = new THREE.Matrix4(); let cambio = 0, inercia = 0, ult = .016; const QU = Q(), qv_ = Q(); const caderaA = V(), caderaU = V(); let peso = 0, job = null, e = 1, azar = 0, viejo = null;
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
    pon(j) { if (j && (!job || CLASE(job.f) !== CLASE(j.f) || peso < .01)) { if (peso > .01) { cambio = 1; inercia = 1; for (const x of guarda) x[3].copy(x[4]); caderaA.copy(caderaU); } else M.i.fijo = M.d.fijo = M.d.gira = false; Object.assign(suelta, { ri: 0, w: j.f === 'cobra' ? 1.03 : .1 + 2 * Math.round(Math.random()), vel: 0, k0: j.k, quieto: 9, t: suelta.t || 0, s: j.n || 0, tir: 0, listo: false }); } if (j) job = j; viejo = !j; },
    reinicia() { M.i.fijo = M.d.fijo = M.d.gira = false; suelta.listo = suelta.medido = false; suelta.s = 0; }, get activo() { return !!job && !viejo; }, huesos,
    // la driza que se iza: recta y tensa hasta las manos, y de ahí cae floja a cubierta. Medidas del padre
    cabo() { const L = O.linea; if (!L) return []; const { alto: a, bajo: b, arriba: t, suelo: s } = L, d = [a.x - b.x, a.y - b.y, a.z - b.z], en = k => [b.x + d[0] * k, b.y + d[1] * k, b.z + d[2] * k], pu = O.punos.map((p, i) => [p, O.firme[i]]).filter(q => q[1]).sort((x, y) => y[0].y - x[0].y).map(q => q[0].toArray()), h = b.y - s, o = .015 * Math.sin(suelta.t * 2.1); return [job.alto || [t[0] - .02, t[1] + 3.3, t[2]], t, en(1.35), en(1.02), en(.66), en(.33), en(.0), [b.x - .01, b.y - h * .22, b.z - .015 + o], [b.x - .05, b.y - h * .55, b.z + .06 + o], [b.x - .10, s + .10, b.z + .13], [b.x - .02, s + .02, b.z + .22], [b.x + .16, s + .018, b.z + .20], [b.x + .14, s + .018, b.z + .04], [b.x - .04, s + .025, b.z + .05]]; },
    // el nudo tal como lo llevan sus manos, y el chicote que sale del puño
    vueltas(Nudo) { const n = O.nudo_ ||= new Nudo(), k = Math.min(12, Math.floor(suelta.s + 1e-4)); n.hechos = Array.from({ length: k }, (_, i) => ['bi', 'bd', 'ai', 'ad'][i % 4]); n.punta = [suelta.y[0], suelta.y[1]]; n.fin = false; return n; },
    chicote() { const p = O.punos[1], a = O.ejeP, k = q => [p.x + a.x * q, p.y + a.y * q, p.z + a.z * q], b = k(-.075), o = .012 * Math.sin(suelta.t * 2.3); return [k(.06), k(0), k(-.05), [b[0] - .01, b[1] - .10, b[2] - .02 + o], [b[0] - .02, b[1] - .30, b[2] + o], [b[0] - .06, b[1] - .52, b[2] + .05]]; }, ejeP: V(),
    // dónde queda el cabo en cada puño, para dibujarlo: [alto, bajo] en medidas del padre
    punos: [V(), V()], firme: [1, 1], va: [V(), V()], en: [0, 1], falta: [V(), V()],
    paso(dt, padre, escala, panza = 0) {
      if (!job) return; if (dt > 0) peso = lim(peso + (viejo ? -dt / .30 : dt / .26), 0, 1); if (peso <= 0 && viejo) { job = null; return; } const S = suelta, j = job; e = escala; S.t += dt; O.padre = padre; g.getWorldQuaternion(qg); qi.copy(qg).invert(); for (const x of guarda) x[1].copy(x[0].quaternion); const hp = H.Hips.position.clone();
      const mundo = (x, y, z, o) => padre.localToWorld(o.set(x, y, z)), al = (a, b = 1) => Math.sin(S.t * a * b + azar) , resp = Math.sin(S.t * 1.75);
      // el barco se mueve: la persona corrige con la cadera y el pecho
      const up = pC.set(0, 1, 0).applyQuaternion(qi), bz = lim(Math.asin(lim(up.x, -1, 1)) / G * .5, -7, 7), bx = lim(Math.asin(lim(up.z, -1, 1)) / G * .5, -6, 6);
      if (j.f === 'porta') porta(dt, j, S, resp); else if (j.f === 'presas') presas(dt, j, S, mundo, resp, bx, bz); else if (j.f === 'nudo') nudo(dt, j, S, mundo, resp, bx, bz); else if (j.f === 'quita') quita(dt, j, S, mundo, resp, bx, bz, panza); else if (j.f === 'cobra') cobra(dt, j, S, mundo, resp, bx, bz, panza); else tira(dt, j, S, mundo, resp, bx, bz, panza);
      if (cambio > 0) { const c = sua(cambio); inercia *= Math.exp(-dt * 9); for (const x of guarda) { if (dt > 0) x[3].premultiply(qv_.copy(QU).slerp(x[5], lim(inercia * dt / ult, 0, 1))); x[0].quaternion.slerp(x[3], c); } H.Hips.position.lerp(caderaA, c); cambio = Math.max(0, cambio - dt / .55); g.updateMatrixWorld(true); }
      const p = peso * peso * (3 - 2 * peso); if (p < 1) { for (const x of guarda) x[0].quaternion.copy(x[2].copy(x[0].quaternion)).slerp(x[1], 1 - p); H.Hips.position.lerp(hp, 1 - p); g.updateMatrixWorld(true); }
      // al pasar de quitar vueltas a cobrar, el cabo sigue a los puños mientras el cuerpo cambia de postura
      if (j.f === 'cobra') ['i', 'd'].forEach((k, n) => { O.punos[n].copy(M[k].ag).applyMatrix4(M[k].m.matrixWorld); padre.worldToLocal(O.punos[n]); O.falta[n].subVectors(O.punos[n], O.va[n]); });
      for (const x of guarda) { if (dt > 0) x[5].copy(x[4]).invert().premultiply(x[0].quaternion); x[4].copy(x[0].quaternion); } if (dt > 0) ult = dt; caderaU.copy(H.Hips.position); } };
  // ------------------------------------------------ mano sobre mano
  const fuerte = n => dado(Math.floor(n / 4) + 9) * 4 >= n % 4 && dado(Math.floor(n / 4) + 9) * 4 < n % 4 + 1;   // uno de cada cuatro, más lento y con todo el cuerpo
  function ritmo(dt, j, S) {
    const larga = j.f === 'larga', dk = j.k - S.k0; S.k0 = j.k; if (Math.abs(dk) > .0005) S.quieto = 0; else S.quieto += dt; const ac = S.quieto < .30;
    if (dt > 0) { S.ri = mez(S.ri || 0, lim(Math.abs(dk) / dt, 0, 3), 1 - Math.exp(-dt * 2)); if (ac) { const o = larga ? -.62 : lim(.66 + S.ri * .20, .66, 1.12) * (.86 + .30 * dado(S.n)) * (fuerte(S.n) ? .84 : 1); S.vel += (o - S.vel) * (1 - Math.exp(-dt * 5)); } else if (larga) S.vel += (0 - S.vel) * (1 - Math.exp(-dt * 9)); else { const f = Math.ceil(S.w - .0301) + .03 - S.w; S.vel = Math.min(Math.max(S.vel, .30), .16 + f * 2.4); if (f < .012) { S.vel = 0; S.w += f; } } const n0 = Math.floor(S.w); S.w += S.vel * dt; if (Math.floor(S.w) !== n0) S.n++; }
    return larga;
  }
  function tira(dt, j, S, mundo, resp, bx, bz, panza) {
    const larga = ritmo(dt, j, S);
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
    const n0 = Math.floor(S.s + 1e-4), prev = n0 ? VUELTA_[((n0 - 1) * 2) % 8] : [-.03, .36, .03], pr2 = S.s - n0 < .25 && n0 ? VUELTA_[((n0 - 2) * 2 + 8) % 8] : prev; mundo(px - pr2[0] * .8, py + pr2[1] * .8 + .05, pz - .02, ant).sub(T).normalize(); ant.applyQuaternion(qi).multiplyScalar(.42).add(EJE).normalize(); if (!S.listo) { S.ax.copy(ant); S.ax1.copy(ant); } else { S.ax1.lerp(ant, 1 - Math.exp(-dt * 7)); S.ax.lerp(S.ax1, 1 - Math.exp(-dt * 9)).normalize(); } S.listo = true;
    cierra(M.d, S.vel > .1 || ti ? D.cabo : re > .2 ? D.pinza : D.cabo, dt, 12); mano('d', T, v[8].copy(S.ax).applyQuaternion(qg).clone(), v[9].set(-.95, -.62, -.35).applyQuaternion(qg).clone(), .72, 5.5 * dt); real('d', 1);
    O.ejeP.set(1, 0, 0).applyQuaternion(M.d.m.getWorldQuaternion(q[0])).transformDirection(mm.copy(O.padre.matrixWorld).invert());   // el cabo cruza el puño por donde lo cruza de verdad
    // la izquierda aguanta el cabo que baja, por encima de la cabilla
    const yi = .465 - .060 * ti + .012 * Math.sin(S.t * .8) + .020 * yo[1], zi = .042 - .030 * ti - .02 * re + .06 * Math.abs(yo[0]) * .3; mundo(px + .036 - yo[0] * .10, py + yi, pz + zi, L); cierra(M.i, D.cabo, dt, 12); mano('i', L, pC.set(.02, 1, .03).applyQuaternion(qg).normalize().clone(), v[9].set(.9, -.70, -.3).applyQuaternion(qg).clone()); real('i', 0); 
  }
  // ------------------------------------------------ llevar un bulto en brazos
  // Las palmas van al canto de abajo, a los dos lados, sacado de la forma de cada bulto: por fuera y por debajo a 45 grados. El bulto va contra el pecho y se mueve con él.
  // j: { f: 'porta', bulto: la malla (colgada de la persona), panza }
  let portaG = null; const PALMA = new THREE.Vector3(0, 8.2, 1.35), CANTOS = new WeakMap(), PB = [V(), V(), V(), V(), V()], pechoM = V(); let pechoListo = false, altoB = null;
  const canto = geo => { let c = CANTOS.get(geo); if (c) return c; const P = geo.attributes.position, z0 = -.035; let fondo = 0, alto = 0; const lado = s => { let m = -1e9, x = 0, y = 0; for (let i = 0; i < P.count; i++) { if (Math.abs(P.getZ(i) - z0) > .05) continue; const d = s * P.getX(i) * .70 - P.getY(i) * .714; if (d > m) { m = d; x = P.getX(i); y = P.getY(i); } } return [x, y, z0]; }; for (let i = 0; i < P.count; i++) { alto = Math.max(alto, P.getY(i)); if (Math.abs(P.getX(i)) < .2) fondo = Math.max(fondo, -P.getZ(i)); } CANTOS.set(geo, c = { i: lado(1), d: lado(-1), fondo, alto }); return c; };
  // barril, caja, saco y fardo: giro de la mano y dedos sacados en el taller (herramientas/movimientos/taller), cerrando cada dedo hasta que la piel toca
  const LLEVA = [[-14, -7, 0, 1.3, 1.5, 1, 16.1, 17.9, 12.0, 53.8, 59.9, 39.9, 0], [-14, -7, 0, -1.1, -0.4, 0, 10.2, 11.4, 7.6, 20.9, 23.3, 15.5, 0], [-4, 4, 2, 6, 8, 5, 15, 16, 11, 26, 28, 19, 0.02], [-6, -1, 0, -3, 1, 1, 3, 3, 3, 10, 9, 6, 0]]; const PRESA = [{ a: 0.25, n: 65, f: 0.0082, p: -0.25, s: 0.004 }, { a: 0.45, n: 50, f: 0.0165, p: -0.05, s: 0.005 }, { a: 0.55, n: 40, f: 0.0055, p: -0.05, s: 0.019 }, { a: 0.35, n: 60, f: 0.022, p: -0.05, s: 0.019 }]; Object.assign(O, { LLEVA, PRESA });
  function porta(dt, j, S, resp) {
    // los hombros, caídos y un poco adelante, por el peso
    for (const k of ['i', 'd']) gira(M[k].ho, giro(0, -M[k].s * 9, -M[k].s * 6, q[7]));
    const b = j.bulto, C = canto(b.geometry), pe = g.worldToLocal(H.Spine.getWorldPosition(PB[0])); if (portaG !== b.geometry) { portaG = b.geometry; altoB = null; } if (!pechoListo || dt <= 0 || PB[1].subVectors(pe, pechoM).length() > .3) { pechoM.copy(pe); pechoListo = true; } else pechoM.lerp(pe, 1 - Math.exp(-dt * 1.2));
    // el sitio: contra el pecho, a la altura a la que llegan los brazos sin estirarse; el vaivén, el del pecho
    const d = PB[1].subVectors(pe, pechoM).clone(), z = .148 + ((j.panza || 0) * 1.28 + C.fondo + (PRESA[j.clase] || PRESA[0]).s) / e; b.scale.setScalar(1 / e);
    // la altura sale del alcance de este cuerpo: lo más bajo a lo que llega la palma con el codo todavía doblado
    let hom = 0; for (const k of ['i', 'd']) { const m = M[k], h = g.worldToLocal(m.b.getWorldPosition(v[0])), dx = Math.abs(C[k][0]) / e + .045 - Math.abs(h.x), dz = z + C[k][2] / e - .080 - h.z, l = largo() / e * .945; hom += (h.y - Math.sqrt(Math.max(.02, l * l - dx * dx - dz * dz)) - C[k][1] / e + .006) / 2; }
    altoB = altoB === null || dt <= 0 ? hom : mez(altoB, hom, 1 - Math.exp(-dt * 1.5));
    b.position.set(d.x * .7, altoB + d.y * .6 + resp * .002, z + d.z * .7); b.rotation.set(-.05, 0, d.x * -.6); b.updateMatrixWorld(true);
    for (const k of ['i', 'd']) { const m = M[k], s = m.s, G = PRESA[j.clase] || PRESA[0], cn = Math.cos(G.n * G_), sn = Math.sin(G.n * G_), T = b.localToWorld(PB[2].set(C[k][0] + s * cn * G.f, C[k][1] - sn * G.f, C[k][2])), hZ = PB[3].set(-s * cn, sn, 0).transformDirection(b.matrixWorld), hY = PB[4].set(-s * G.a, G.p, .98).transformDirection(b.matrixWorld); hY.addScaledVector(hZ, -hY.dot(hZ)).normalize(); const hX = v[10].crossVectors(hY, hZ).normalize(); mm.makeBasis(hX, hY, hZ); const qm = q[3].setFromRotationMatrix(mm).clone(), mu = pC2.copy(PALMA).multiplyScalar(m.m.getWorldScale(pC).x).applyQuaternion(qm).negate().add(T).clone(), co = V().set(s * .75, -.62, -.55).applyQuaternion(qg);
      dos(m.b, m.a, m.m, mu, co, .985); m.a.getWorldQuaternion(q[4]); q[5].copy(q[4]).invert().multiply(qm); let tw = 2 * Math.atan2(q[5].y, q[5].w); tw = Math.atan2(Math.sin(tw), Math.cos(tw)); m.a.quaternion.multiply(q[6].setFromAxisAngle(v[0].set(0, 1, 0), tw * .5)); m.a.updateMatrixWorld(true); ponQ(m.m, qm); m.T.copy(T); cierra(m, LLEVA[j.clase] || LLEVA[0], dt, 14); }
  }
  // ------------------------------------------------ manos y pies en su sitio: trepar por los obenques y trabajar en la verga
  // El tronco sale del movimiento de la biblioteca (trepar) y aquí se retoca; cada mano y cada pie van a la presa que toca.
  // j: { pi, pd: { p, c, g, u }, mi, md: { p, u, f, r, ce }, cab, tor, pel, codo, abre, blando }. p: la presa, en las medidas del padre; c: de ahí al tobillo; g: hacia dónde mira
  // el pie; u: 0 apoyado, 0..1 de camino; f: cuánto agarra; r: hacia dónde sale el cabo por el índice; abre: cuánto se separan las rodillas
  const pesoM = { i: 0, d: 0 }, gb = Array.from({ length: 4 }, Q), ANT = { i: [Q(), Q(), Q(), Q()], d: [Q(), Q(), Q(), Q()] }, EY = new THREE.Vector3(0, 1, 0);
  function presas(dt, j, S, mundo, resp, bx, bz) {
    const pel = j.pel || [0, 0, 0], tor = j.tor || [0, 0, 0], cab = j.cab || [0, 0, 0]; H.Hips.getWorldPosition(pC).add(pC2.set(pel[0], pel[1] + resp * .003, pel[2]).multiplyScalar(e).applyQuaternion(qg)); H.Hips.position.copy(H.Hips.parent.worldToLocal(pC)); H.Hips.updateMatrixWorld(true); gira(H.Hips, giro(bx * .4, 0, bz * .4, q[7]));
    for (const h of ES) gira(h, giro((tor[0] - resp * .8) / 3, tor[1] / 3, (tor[2] + bz * .3) / 3, q[7])); gira(H.neck, giro(cab[0] * .4, cab[1] * .4, cab[2] * .4, q[7])); gira(H.Head, giro(cab[0] * .6 - bx * .4, cab[1] * .6, cab[2] * .6 - bz * .6, q[7]));
    O.padre.getWorldQuaternion(gb[0]);
    for (const [k, z] of [['i', j.pi], ['d', j.pd]]) { const m = M[k], en = Math.sin(Math.PI * z.u), G = gb[1].setFromAxisAngle(EY, z.g).premultiply(gb[0]); pC2.set(0, .085 * e + (j.alz || 0), -z.c * e).applyQuaternion(G); const T = mundo(...z.p, V()).add(pC2), pun = (z.pun || 0) + 26 * en * (z.u < .5 ? 1 : .35), Qp = gb[2].copy(G).multiply(gb[3].setFromAxisAngle(X, pun * G_)).multiply(reposoPie[k]).clone(); const ab = j.abre ?? .55, ro = V().set(m.s * ab, .12, 1).applyQuaternion(qg); dos(m.muslo, m.pierna, m.pie, T, ro, .9985); ponQ(m.pie, Qp); }
    // los hombros acompañan a la mano que sube
    for (const k of ['i', 'd']) { const m = M[k], z = k === 'i' ? j.mi : j.md, a = ANT[k], hs = [m.ho, m.b, m.a, m.m]; hs.forEach((h, i) => a[i].copy(h.quaternion)); const qu = z.f > 0 || z.u > 0 ? 1 : 0; pesoM[k] += (qu - pesoM[k]) * (dt > 0 ? 1 - Math.exp(-dt * 9) : 1); const wm = sua(pesoM[k]); if (wm < .002) { m.fijo = m.gira = false; cierra(m, D.flojo, dt, 10); continue; }
      mundo(...z.p, m.T); m.b.getWorldPosition(v[0]); const alto = lim((v[1].subVectors(m.T, v[0]).applyQuaternion(qi).y / e + .10) / .45, -.4, 1); gira(m.ho, giro(0, -m.s * (6 + 4 * Math.max(0, alto)), m.s * 13 * alto, q[7]));
      const r = z.r || j.dir, R = m.R.set(...r).transformDirection(O.padre.matrixWorld), co = V().set(...(z.codo || j.codo || [.62, -.80, -.22])); co.x *= m.s; co.applyQuaternion(qg); mano(k, m.T, R.clone(), co, z.tope ?? .60, dt > 0 ? 11 * dt : 9); cierra(m, z.ce ? D[z.ce] : z.f > .5 ? D.cabo : z.u > .72 ? D.busca : D.abre, dt, z.f > .5 ? 22 : 15);
      if (wm < 1) { hs.forEach((h, i) => h.quaternion.slerp(a[i], 1 - wm)); m.ho.updateMatrixWorld(true); } } }
  // ------------------------------------------------ la amarra en su cornamusa. j: { corn: [x, y, z], lado: ±1, x, z, giro, suelo, n | k }
  const deLa = (j, u, w, d) => [j.corn[0] - u, j.corn[1] + .145 + d, j.corn[2] + (w - .065) * j.lado], de = (j, l, y, f) => { const a = Math.sin(j.giro), b = Math.cos(j.giro); return V().set(j.x + l * b + f * a, j.suelo + y, j.z - l * a + f * b); };
  const P1 = V(), EJE2 = new THREE.Vector3(.10, .88, .30), xyz = p => [p.x, p.y, p.z];
  // el hombro de cada lado en la postura de ahora, en las medidas del padre
  const hombro = k => O.padre.worldToLocal(M[k].b.getWorldPosition(V()));
  // prueba posturas sin que se vean: hace f() y deja el cuerpo como estaba
  const ensaya = f => { const hp = H.Hips.position.clone(), pr = guarda.map(x => x[0].quaternion.clone()); f(); guarda.forEach((x, i) => x[0].quaternion.copy(pr[i])); H.Hips.position.copy(hp); g.updateMatrixWorld(true); };
  // ya está plantado donde trabaja, o aún viene andando
  const plantado = j => { O.padre.worldToLocal(g.getWorldPosition(P1)); return Math.hypot(P1.x - j.x, P1.z - j.z) < .04 && Math.abs(Math.atan2(Math.sin(g.rotation.y - j.giro), Math.cos(g.rotation.y - j.giro))) < .06; };
  // cobrar: el cabo entra por encima de la regala y se trae mano sobre mano, echando el peso atrás. Las palmas, hacia abajo, y los codos, abiertos
  const ALTA = .062, LARGO = 1 / 1.07, CABO2 = p => .68 * sua((p - .03) / .90) + .32 * p;   // más seguido que en la driza: la mano no se para al agarrar
  function cobra(dt, j, S, mundo, resp, bx, bz, panza) {
    ritmo(dt, j, S); const w = ((S.w % 2) + 2) % 2, quieto = S.vel === 0 ? 1 : 0; S.ag = mez(S.ag ?? 1, quieto, 1 - Math.exp(-dt * 3)); const va = S.va = mez(S.va ?? 1, fuerte(Math.floor(S.w)) ? 1.18 : .85 + .18 * dado(S.w | 0), 1 - Math.exp(-dt * 6)), qr = S.ag, la = largo(), yc = j.corn[1] + .145 - j.suelo;
    const planta = (w, va, qr, resp, bx, bz) => { const p = w % 1, d = PESO(p) * va * (1 - qr) + qr * .50, d2 = PECHO(p) * va * (1 - qr) + qr * .45, A = -Math.cos(Math.PI * (w + .10)); cuerpo({ pel: [A * .020, -.060 - .030 * d + resp * .002, .085 - .125 * d], pr: [8 - 12 * d + bx, A * 7 + 4, bz], tor: [13 - 19 * d2 + bx * .5 - resp * (.6 + qr), A * 18 + 2 * qr * Math.sin(S.t * .55), -A * 3 + bz * .6], cab: [1 + 12 * d2, -A * 19 - 3, A * 2 - bz * .8], hi: [3 - A * 3, 9 - A * 12], hd: [3 + A * 3, 9 + A * 12], talon: [.10 * d, .16 + .42 * (1 - d)], pasos: [.17, -.20] }); };
    if (!S.listo) { S.alc = S.alcM = .10 + .78 * la; S.sube = S.subeM = 0; S.medido = false; }
    const lejos = (z, u) => de(j, -.05, yc + .08 + u * .8, z), cerca_ = u => de(j, -.12 * e - panza * .4, yc - .04 + u, .23 * e + panza);
    // hasta dónde llega cada cuerpo sin estirar el brazo del todo: se ensaya el ciclo entero y se queda con lo más corto
    if (!S.medido && plantado(j)) { S.medido = true; const L = []; ensaya(() => { const q0 = guarda.map(x => x[0].quaternion.clone()), hp = H.Hips.position.clone(); for (let i = 0; i < 20; i++) { planta(i / 10, 1.16, 0, 0, 0, 0); L.push([hombro('i'), hombro('d')]); guarda.forEach((x, k) => x[0].quaternion.copy(q0[k])); H.Hips.position.copy(hp); g.updateMatrixWorld(true); } }); const P = V(), hs = L.reduce((q, l) => q + l[0].y + l[1].y, 0) / 40 - j.suelo; S.subeM = lim(yc - .04, hs - .62 * la, hs - .50 * la) - (yc - .04); S.alcM = .10 + la;
      for (let v_ = 0; v_ < 40; v_++) { const a = lejos(S.alcM, S.subeM), b = cerca_(S.subeM); let mal = false; for (let i = 0; i < 20 && !mal; i++) for (const n of [0, 1]) { const h = ((i / 10 - n) % 2 + 2) % 2; if (h > 1.02 && h < 1.75) continue; const y = h > 1.7 ? 1 : 1 - LARGO * (Math.floor(h) + CABO2(h % 1)); if (P.copy(b).lerp(a, y).distanceTo(L[i][n]) > la * .91 + .055 * e) mal = true; } if (!mal || S.alcM < .34 * e) break; S.alcM -= .015; } }
    { const k = 1 - Math.exp(-dt * 5); S.alc = mez(S.alc, S.alcM, k); S.sube = mez(S.sube, S.subeM, k); S.listo = true; }
    planta(w, va, qr, resp, bx, bz);
    const a = lejos(S.alc, S.sube), b = cerca_(S.sube), L = V().subVectors(a, b), T = (k, o) => o.copy(b).addScaledVector(L, k), DY = LARGO, p = w % 1;
    O.linea = { alto: a, bajo: b, suelo: j.suelo, j }; O.tension = PESO(p) * (1 - qr); O.corre = L.length() * DY * (Math.floor(S.w) + CABO2(p)); const R = mundo(a.x, a.y, a.z, V()).sub(mundo(b.x, b.y, b.z, V())).normalize();
    ['i', 'd'].forEach((k, n) => { const m = M[k], h = ((w - n) % 2 + 2) % 2, aqui = V(), corto = q => .13 * dado(n * 31 + Math.floor((S.w - n) / 2) + q); let ce, y, fu = 0, at = 0;
      if (!m.fijo) { m.F.set(-m.s * .85, -.35, .25).normalize(); m.fijo = true; }
      if (h < SUELTA) { y = 1 - corto(0) - DY * (Math.floor(h) + CABO2(h % 1)); ce = D.cabo; fu = 1; } else { const u = sua((h - SUELTA) / (2 - .06 - SUELTA)); y = mez(1 - corto(0) - DY * (1 + CABO2(SUELTA - 1)), 1 - corto(1), u); at = Math.sin(Math.PI * sua(lim((h - SUELTA) / (1.95 - SUELTA), 0, 1))); ce = h < ABRE ? D.abre : h < 1.72 ? (h < 1.45 ? D.abre : D.busca) : D.cabo; }
      T(y, aqui); { const q = de(j, m.s * at * .085 * e, at * .095 * e, 0).sub(de(j, 0, 0, 0)); aqui.add(q); } mundo(aqui.x, aqui.y, aqui.z, m.T); cierra(m, ce, dt, h < SUELTA ? 26 : h > 1.72 ? 20 : 15); O.punos[n].copy(aqui); O.firme[n] = fu; O.va[n].copy(aqui); O.en[n] = y;
      m.R.copy(R); mano(k, m.T, m.R, v[9].set(m.s, m.s > 0 ? -.05 : -.32, -.30).applyQuaternion(qg).clone(), .74); });
  }
  // quitar las vueltas: la derecha lleva el cabo al revés de como se amarró; la izquierda va recogiendo lo que sobra
  function quita(dt, j, S, mundo, resp, bx, bz, panza) {
    const o = Math.min(8, j.n), f = o - S.s; if (dt > 0) { const vm = lim(f * 3.2, 0, 2.1); S.vel += (vm - S.vel) * (1 - Math.exp(-dt * 7)); const a = Math.floor(S.s / 2 + 1e-4); S.s = Math.min(o, S.s + S.vel * dt); if (f < .002) S.s = o; if (Math.floor(S.s / 2 + 1e-4) > a) S.tir = 1; S.tir = Math.max(0, S.tir - dt / .8); S.quieto = f > .02 ? 0 : S.quieto + dt; }
    giraMano(9 - (S.s < .9 ? .45 + S.s * S.s / 1.8 : S.s), uv, CORNA); const ti = S.tir > 0 ? Math.sin(Math.PI * (1 - S.tir)) ** 2 : 0, es = S.es = mez(S.es ?? 0, S.quieto > .3 ? 1 : 0, 1 - Math.exp(-dt * 4)), yo = S.y, X = [uv[0] - .012 * es * Math.sin(S.t * .9) - .02 * es, uv[1] + .010 * es * Math.sin(S.t * .7), uv[2] + .012 * es + .008 * es * Math.sin(S.t * 1.3)];
    const inclina = (yo, ti, resp, bx, bz) => { const u = yo[0], w_ = yo[1] * j.lado, B = S.baja; cuerpo({ pel: [w_ * .16, -.040 - B * .05 - .002 * resp, .035 + B * .04 + u * .10 - .02 * ti], pr: [7 + B * 16 + bx, w_ * 10 + B * 8, bz], tor: [8 + B * 26 + u * 40 + bx * .5 - resp * .6 - 3 * ti, 8 + w_ * 26 + B * 16, -w_ * 14 + bz * .6], cab: [14 - B * 14 - u * 14, 2 + w_ * 16 - B * 12, -bz * .8 - 2], hi: [2, 4], hd: [2, 10 + u * 34 + B * 10], talon: [0, .10 + .5 * Math.max(0, u + .05) + .3 * B], pasos: [.10, -.13] }); };
    // cada cuerpo se inclina lo que necesita para llegar a la vuelta más lejana sin que el codo llegue al tope
    if (!S.listo) { for (let c = 0; c < 3; c++) yo[c] = X[c]; S.baja = S.bajaM = .2; S.medido = false; }
    if (!S.medido && plantado(j)) { S.medido = true; const la = largo(), b0 = S.baja; S.baja = 0; for (let k = 0; k < 9; k++) { let q = 0; for (let i = 0; i < 8; i++) ensaya(() => { inclina(CORNA[i], 0, 0, 0, 0); q = Math.max(q, hombro('d').distanceTo(P1.set(...deLa(j, ...CORNA[i])))); }); if (q < la * .93 + .055 * e) break; S.baja += .1; } S.bajaM = S.baja; S.baja = b0; }
    S.baja = mez(S.baja, S.bajaM, 1 - Math.exp(-dt * 5));
    for (let c = 0; c < 3; c++) yo[c] = mez(yo[c], X[c], 1 - Math.exp(-dt * 18));
    inclina(yo, ti, resp, bx, bz); const T = mundo(...deLa(j, ...yo), M.d.T);
    // el cabo viene de la cornamusa por el índice y sale por el meñique hacia la otra mano
    mundo(...deLa(j, 0, .065, .02), ant).sub(T).normalize().applyQuaternion(qi).multiplyScalar(.35).add(EJE2).normalize(); if (!S.listo) { S.ax.copy(ant); S.ax1.copy(ant); } else { S.ax1.lerp(ant, 1 - Math.exp(-dt * 7)); S.ax.lerp(S.ax1, 1 - Math.exp(-dt * 9)).normalize(); } S.listo = true;
    cierra(M.d, D.cabo, dt, 12); mano('d', T, v[8].copy(S.ax).applyQuaternion(qg).clone(), v[9].set(-1, -.18, -.28).applyQuaternion(qg).clone(), .60, 5.5 * dt); real('d', 1);
    O.ejeP.set(1, 0, 0).applyQuaternion(M.d.m.getWorldQuaternion(q[0])).transformDirection(mm.copy(O.padre.matrixWorld).invert());
    const yc = j.corn[1] + .145 - j.suelo, li = de(j, .16 * e + .06 * ti + .02 * Math.sin(S.t * .6), lim(yc + .05, .94 * e, 1.14 * e) - .15 * ti + .20 * yo[2] - .015 - .06 * S.baja, .235 * e + panza - .11 * ti + .16 * yo[0] + .10 * S.baja); mundo(li.x, li.y, li.z, M.i.T); cierra(M.i, ti > .25 ? D.cabo : D.flojo, dt, 9); mano('i', M.i.T, pC.set(-.55, .45, .70).applyQuaternion(qg).normalize().clone(), v[9].set(.80, -.85, -.35).applyQuaternion(qg).clone(), .6); real('i', 0);
    O.linea = { suelo: j.suelo, j };
  }
  // el cabo en estos dos trabajos, de fuera adentro. t: las vueltas que quedan en la cornamusa, ya en medidas del padre (al quitar). Devuelve [puntos, cuál va en el puño derecho, cómo está puesto]
  O.amarra = t => { const { j, alto: a, bajo: b } = O.linea, S_ = suelta, cob = j.f === 'cobra', xs = V();
    // lo que sobra cae a cubierta y se va adujando: cada vuelta que se quita y cada brazada lo alargan
    const sobra = .55 + (cob ? 1.0 + lim(j.k, 0, 9) * .62 : S_.s * .125); S_.sobra = S_.sobra === undefined || Math.abs(S_.sobra - sobra) > 1.5 ? sobra : S_.sobra + lim(sobra - S_.sobra, -.03, .03);
    const cae = p => { const o = .012 * Math.sin(S_.t * 2.1), c = de(j, -.27, .016, .30), n = S_.sobra * 9, l = [[p[0], p[1] - .10, p[2]], [(p[0] * 2 + c.x) / 3, mez(j.suelo, p[1], .55), (p[2] * 2 + c.z) / 3 + o], [(p[0] + 2 * c.x) / 3, mez(j.suelo, p[1], .20), (p[2] + 2 * c.z) / 3 + o]]; for (let i = 0; i < n + 1; i++) { const i_ = Math.min(i, n), v_ = i_ / 9, g_ = i_ * .698, r_ = .145 + .030 * Math.sin(v_ * 2.6) + .012 * Math.sin(i_ * 1.9); if (i > n && i - n > .85) break; l.push([c.x + Math.cos(g_) * r_, j.suelo + .016 + .022 * (n - i_) / 9, c.z + Math.sin(g_) * r_]); } return l; };
    if (cob) { const L = V().subVectors(a, b), d_ = O.en[1] - O.en[0], en = q => { const k = Math.abs(d_) < .05 ? .5 : lim((q - O.en[0]) / d_, 0, 1); return xyz(V().copy(b).addScaledVector(L, q).add(V().lerpVectors(O.falta[0], O.falta[1], k))); }, qd = lim(O.en[1], -.05, 1.02), Q = [.95, .70, .45, .20, 0].filter(q => Math.abs(q - qd) > .11), u = (O.tension || 0) * .03; Q.push(qd); Q.sort((x, y) => y - x);
      // entra por encima de la cornamusa, sin tocar la madera
      const l = [deLa(j, .75, .42, -.16), deLa(j, .42, .24, -.02 + u), deLa(j, .13, .095, ALTA), deLa(j, -.04, .065, ALTA + .012), ...Q.map(en)]; return [[...l, ...cae(en(-.12))], 4 + Q.indexOf(qd), 'cobra']; }
    const p = O.punos[1], x = O.ejeP, k = q => [p.x + x.x * q, p.y + x.y * q, p.z + x.z * q], borda = j.corn[1] + .118, i = xyz(O.punos[0]), f = k(-.075), me = [(f[0] + i[0]) / 2, Math.max(borda, Math.min(f[1], i[1]) - .05 - .012 * Math.sin(S_.t * 1.7)), (f[2] + i[2]) / 2]; f[1] = Math.max(borda, f[1]); return [[...t, k(.06), k(0), k(-.05), f, me, i, ...cae(i)], t.length + 1, 'q' + t.length]; };
  azar = Math.random() * 6; return O;
}
