// Cargar un barco con sus propios aparejos (lógica pura: ni dibujo ni pantalla). Dos cabos llevan el mismo gancho: el del penol, que cae a plomo sobre el muelle,
// y el del estay, que cae sobre la escotilla. La carga cuelga donde la dejan los dos. Todo pasa en el plano que corta el barco de banda a banda:
// x hacia fuera del muelle, y arriba; el cero, en crujía y en el agua. El barco escora con lo que lleva, y con él se ladea todo.
// La física viene de fuera (rapier): el navegador la baja solo cuando alguien va a cargar, y el servidor no la lleva.
let RAPIER = null;
export const lim = (x, a, b) => Math.max(a, Math.min(b, x));
// medio ancho, medio alto, medio largo, kilos, forma y cuánto golpe aguanta (m/s). ap: alto del gancho sobre el centro. vale: reales por embarcarla entera
export const CARGAS = {
  pipa: { x: .42, y: .42, z: .65, kg: 560, f: 'cil', aguanta: 2.0, ap: 1.05, vale: 34, n: ['Pipa de vino', 'Pipe of wine'] }, cajon: { x: .56, y: .39, z: .63, kg: 420, aguanta: 2.0, ap: 1.10, vale: 28, n: ['Caja de azúcar', 'Sugar chest'] },
  bala: { x: .545, y: .375, z: .62, kg: 240, aguanta: 5, ap: 1.05, vale: 20, n: ['Bala de lana', 'Bale of wool'] }, tablones: { x: .51, y: .255, z: 1.35, kg: 720, aguanta: 3, ap: 1.15, vale: 36, n: ['Haz de cedro', 'Cedar planks'] },
  canon: { x: .20, y: .20, z: 1.2, kg: 1150, f: 'cil', aguanta: 4, ap: 1.0, vale: 60, n: ['Cañón de a ocho', 'Eight-pounder gun'] }, muela: { x: .62, y: .15, z: .62, kg: 780, aguanta: 1.9, ap: 1.10, vale: 44, n: ['Piedra de molino', 'Millstone'] },
  loza: { x: .51, y: .40, z: .58, kg: 210, aguanta: 1.15, fragil: true, ap: 1.10, vale: 52, n: ['Tinajas de barro', 'Clay jars'] } };
// cada barco: de dónde cuelgan los cabos, el sollado, la escotilla (x y brazola), la cubierta, la borda, el costado por fuera y lo ancho de la bodega
export const CASCOS = {
  urca: { penol: [-5.55, 8.55], estay: [0, 10.0], suelo: -1.30, hueco: 1.32, brazola: 2.66, cub: [1.86, 2.26], bx: [3.24, 3.40], borda: 3.24, fuera: [[-3.36, 3.24, -4.36, .3], [-4.36, .3, -4.1, -1.8]], lado: 2.18, bote: true, zona: 3.6 },
  bergantin: { penol: [-5.30, 8.15], estay: [0, 9.6], suelo: -1.45, hueco: 1.00, brazola: 2.16, cub: [1.52, 1.86], bx: [3.38, 3.60], borda: 2.87, fuera: [[-3.56, 2.87, -3.86, .5], [-3.86, .5, -3.5, -1.8]], lado: 1.66, zona: 3.7 } };
export const MUELLE = [-9.1, -4.72], ALTO_MUELLE = 1.655, H = 1 / 120;
const G = 9.81;
export const listo = async R => { if (R) RAPIER = R; await RAPIER.init(); };
export class Estiba {
  // mar: { ola, viento }: grados de balance y empuje de las rachas
  constructor(tipo, mar = { ola: .3, viento: 0 }) {
    const K = this.K = CASCOS[tipo]; this.mar = mar; this.t = 0; this.fi = 0; this.vf = 0; this.alza = 0; this.cargas = []; this.act = null; this.cabo = [{ L: 7, v: 0, manda: 0, T: 0 }, { L: 9, v: 0, manda: 0, T: 0 }]; this.penol = [...K.penol]; this.gancho = [K.penol[0], 4.6]; this.avisos = [];
    const w = this.w = new RAPIER.World({ x: 0, y: -G, z: 0 }); w.timestep = H; w.integrationParameters.numSolverIterations = 8;
    const fijo = (x0, x1, y0, y1, r = .7) => w.createCollider(RAPIER.ColliderDesc.cuboid((x1 - x0) / 2, (y1 - y0) / 2, 2).setTranslation((x0 + x1) / 2, (y0 + y1) / 2, 0).setFriction(r).setRestitution(.02));
    fijo(-3.6, 3.6, K.suelo - .5, K.suelo); for (const s of [-1, 1]) { const a = (p, q) => s < 0 ? [-q, -p] : [p, q]; fijo(...a(K.lado, K.lado + .42), K.suelo - .2, K.cub[0] + .04, .3); fijo(...a(K.hueco, K.bx[0] + .11), K.cub[0], K.cub[1]); fijo(...a(K.hueco, K.hueco + .14), K.cub[1] - .06, K.brazola, .35); fijo(...a(K.bx[0], K.bx[1]), K.cub[1] - .06, K.borda, .35); }
    // el costado por fuera, inclinado: la carga resbala por él
    for (const q of K.fuera) { const [x0, y0, x1, y1] = q; w.createCollider(RAPIER.ColliderDesc.convexHull(new Float32Array([-2, 2].flatMap(z => [x0, y0, z, x1, y1, z, x0 + .12, y0, z, x1 + .12, y1, z]))).setFriction(.25)); }
    if (K.bote) fijo(1.60, 2.98, 2.2, 3.05);   // el bote, sobre la cubierta de fuera
    this.mu = w.createRigidBody(RAPIER.RigidBodyDesc.kinematicPositionBased()); w.createCollider(RAPIER.ColliderDesc.cuboid((MUELLE[1] - MUELLE[0]) / 2, 1, 2).setFriction(.55), this.mu); this.muelle(true);
  }
  // el muelle no se mueve: visto desde el barco, que escora, el que se ladea es él
  aBordo(x, y) { const c = Math.cos(this.fi), s = Math.sin(this.fi); y -= this.alza; return [c * x + s * y, -s * x + c * y]; }
  aTierra(x, y) { const c = Math.cos(this.fi), s = Math.sin(this.fi); return [c * x - s * y, s * x + c * y + this.alza]; }
  muelle(ya) { const [x, y] = this.aBordo((MUELLE[0] + MUELLE[1]) / 2, ALTO_MUELLE - 1), q = { x: 0, y: 0, z: Math.sin(-this.fi / 2), w: Math.cos(this.fi / 2) }; if (ya) { this.mu.setTranslation({ x, y, z: 0 }, true); this.mu.setRotation(q, true); } else { this.mu.setNextKinematicTranslation({ x, y, z: 0 }); this.mu.setNextKinematicRotation(q); } }
  // la carreta arrimada: el tablado y los estacones de los dos lados, que guían la carga hasta que los libra. x: su centro, en medidas de tierra; null: se va.
  // abierta: para descargar se quitan los estacones del lado del barco; quedan los de fuera, contra los que se arrima la pieza, y la rueda
  carreta(x, alto = .985, abierta = false) { for (const c of this.carro || []) this.w.removeCollider(c, true); this.carro = null; this.manos = x !== null && abierta ? x : null; if (x === null) return; const mx = (MUELLE[0] + MUELLE[1]) / 2, y0 = 1, pon = (u, w, a, b, r) => this.w.createCollider(RAPIER.ColliderDesc.cuboid(w, (b - a) / 2, 2).setTranslation(x - mx + u, y0 + (a + b) / 2, 0).setFriction(r).setRestitution(0), this.mu); this.carro = [pon(0, .66, abierta ? 0 : alto - .25, alto, .5), pon(-.64, .035, alto, alto + .60, .12), ...(abierta ? [pon(.90, .045, 0, alto + .415, .3)] : [pon(.64, .035, alto, alto + .60, .12)])]; }
  // una pieza en su sitio, en medidas del barco
  pon(tipo, X, Y) { const d = CARGAS[tipo], cu = this.w.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(X, Y, 0).setRotation({ x: 0, y: 0, z: Math.sin(-this.fi / 2), w: Math.cos(this.fi / 2) }).enabledTranslations(true, true, false).enabledRotations(false, false, true).setLinearDamping(.20).setAngularDamping(.9).setCcdEnabled(true).setCanSleep(false));
      this.w.createCollider((d.f === 'cil' ? RAPIER.ColliderDesc.cylinder(d.z, d.x).setRotation({ x: Math.SQRT1_2, y: 0, z: 0, w: Math.SQRT1_2 }) : RAPIER.ColliderDesc.roundCuboid(d.x - .02, d.y - .02, d.z - .02, .02)).setMass(d.kg).setFriction(d.f === 'cil' ? .8 : .6).setRestitution(.02), cu); { const I = d.f === 'cil' ? d.x * d.x / 2 : (d.x * d.x + d.y * d.y) / 3, f = Math.max(0, .24 - I) * d.kg; if (f) cu.setAdditionalMassProperties(.001, { x: 0, y: 0, z: 0 }, { x: f, y: f, z: f }, { x: 0, y: 0, z: 0, w: 1 }, true); }   // colgada de un metro por encima, una pieza delgada tiritaría
    const c = { tipo, d, cu, golpes: 0, rota: false, perdida: false, resp: 0, quieta: 0, ac: 0 }; this.cargas.push(c); return c; }
  // engancha una carga nueva que está en el muelle, en x (medidas de tierra), o una suelta que ya está a bordo
  engancha(tipo, x, alto = 0) { if (this.act) return null; let c = tipo; if (typeof tipo === 'string') { const d = CARGAS[tipo], [X, Y] = this.aBordo(x, ALTO_MUELLE + alto + d.y + .01); c = this.pon(tipo, X, Y); }
    this.act = c; const a = this.ojo(c); [this.penol, this.K.estay].forEach((p, i) => { const k = this.cabo[i]; k.L = Math.hypot(a[0] - p[0], a[1] - p[1]) + (i ? .06 : .03); k.v = 0; }); return c; }
  suelta() { const c = this.act; if (!c) return null; this.gancho = this.ojo(c); this.act = null; c.quieta = 0; return c; }
  ojo(c) { const p = c.cu.translation(), r = c.cu.rotation(), a = 2 * Math.atan2(r.z, r.w), h = c.d.ap; return [p.x - Math.sin(a) * h, p.y + Math.cos(a) * h]; }
  dentro(c) { const p = c.cu.translation(); return !c.perdida && p.y < this.K.cub[0] - .11 && Math.abs(p.x) < this.K.lado + .12; }
  enMuelle(c) { const p = c.cu.translation(), t = this.aTierra(p.x, p.y); return !c.perdida && t[0] > MUELLE[0] - .1 && t[0] < MUELLE[1] + .2 && t[1] > ALTO_MUELLE; }
  // posada en la carreta que está en x (medidas de tierra)
  enCarro(c, x, alto = .985) { const p = c.cu.translation(), t = this.aTierra(p.x, p.y); return !c.perdida && Math.abs(t[0] - x) < .52 && Math.abs(t[1] - c.d.y - ALTO_MUELLE - alto) < .10; }
  quita(c) { this.w.removeRigidBody(c.cu); this.cargas.splice(this.cargas.indexOf(c), 1); }
  get escora() { return this.fi0 || 0; }
  paso() {
    const w = this.w, h = H, S = Math.sin; this.t += h; const c = this.act; let M = 0;
    // la escora: lo estibado, por su peso y su sitio; lo que cuelga, desde donde cuelga
    for (const q of this.cargas) if (q !== c && this.dentro(q)) M -= q.d.kg * q.cu.translation().x * 2.1; const est = M; M -= (this.cabo[0].T * this.penol[0]) / G; const eq = lim(M / 86000, -.16, .16); this.fi0 = lim(est / 86000, -.16, .16);
    const o = this.mar.ola * Math.PI / 180 * (S(this.t * 2.05) + .45 * S(this.t * 2.9 + 1.7)); this.vf += ((eq + o - this.fi) * 2.6 - this.vf * 1.5) * h; this.fi += this.vf * h; this.alza = this.mar.ola * .03 * S(this.t * 1.07 + .6);
    w.gravity = { x: -G * S(this.fi), y: -G * Math.cos(this.fi), z: 0 }; this.muelle();
    this.racha = this.mar.viento * (.55 + .45 * S(this.t * .47)) * (.6 + .4 * S(this.t * 1.9 + 2)) * (S(this.t * .11 + .8) > -.2 ? 1 : -1);
    // los cabos: cobrar cuesta más cuanto más pesa; arriar es rápido, pero nunca se deja un seno grande
    const a = c ? this.ojo(c) : this.gancho, v0 = this.cargas.map(q => q.cu.linvel()); this.cargas.forEach(q => { q.cu.resetForces(true); q.cu.resetTorques(true); q.fx = q.fy = 0; });
    this.cabo.forEach((k, i) => { const p = i ? this.K.estay : this.penol, dx = p[0] - a[0], dy = p[1] - a[1], d = Math.hypot(dx, dy); k.T = 0; const sube = 1.25 * Math.sqrt(760 / (400 + (c?.d.kg || 0))), ob = k.manda > 0 ? -k.manda * sube : -k.manda * 1.75; k.v += lim(ob - k.v, -4.5 * h, 4.5 * h); if (!k.manda && Math.abs(k.v) < .02) k.v = 0; if (!c) return; k.L = Math.min(k.L + k.v * h, d + .55); if (k.v < 0 && (a[1] > p[1] - 1.3 || k.L < 1.2)) { k.v = 0; k.L = Math.max(k.L, d - .02, 1.2); }
      const e = d - k.L; if (e <= 0) return; const m = c.d.kg, kk = m * 230, ve = c.cu.velocityAtPoint({ x: a[0], y: a[1], z: 0 }), sep = -(ve.x * dx + ve.y * dy) / d, F = lim(kk * e + (sep - k.v) * m * 13, 0, m * 60); k.T = F; const f = { x: F * dx / d, y: F * dy / d, z: 0 }; c.cu.addForceAtPoint(f, { x: a[0], y: a[1], z: 0 }, true); c.fx += f.x; c.fy += f.y; });
    if (c && this.racha) { const f = this.racha * c.d.y * c.d.z * 4 * 60; c.cu.addForce({ x: f, y: 0, z: 0 }, true); c.fx += f; }
    // la eslinga de cuatro ramales no deja que la pieza dé la vuelta: tira de ella hasta ponerla derecha, más cuanto más torcida
    if (c) { const r = c.cu.rotation(), a0 = 2 * Math.atan2(r.z, r.w), an = Math.atan2(S(a0), Math.cos(a0)); if (Math.abs(an) > .6) c.cu.addTorque({ x: 0, y: 0, z: -(an - Math.sign(an) * .6) * c.d.kg * 9 - c.cu.angvel().z * c.d.kg * .8 }, true); }
    // al bajar a la carreta, la aguantan desde el muelle con una retenida: quita balanceo y la arrima
    if (c && this.manos != null) { const p = c.cu.translation(), X = this.aBordo(this.manos, ALTO_MUELLE + 1.3)[0], b = p.y - c.d.y - this.aBordo(this.manos, ALTO_MUELLE + .985)[1], k = lim((2.4 - b) / .8, 0, 1) * lim((1.9 - Math.abs(p.x - X)) / .5, 0, 1); if (k > 0) { const f = lim((X - p.x) * 8 - c.cu.linvel().x * 4.5, -3.2, 3.2) * k * c.d.kg; c.cu.addForce({ x: f, y: 0, z: 0 }, true); c.fx += f; } }
    // la tensión, sin el tembleque: para saber si ya descansa
    const Ts = this.cabo[0].T + this.cabo[1].T; this.Tm = c ? (this.Tm ?? c.d.kg * G) + (Ts - (this.Tm ?? c.d.kg * G)) * h * 7 : null;
    w.step(); const g = w.gravity;
    // golpe: lo que cambia la velocidad y no lo explican ni el peso ni los cabos
    this.cargas.forEach((q, i) => { const v = q.cu.linvel(), u = v0[i], dv = Math.hypot(v.x - u.x - (g.x + q.fx / q.d.kg) * h, v.y - u.y - (g.y + q.fy / q.d.kg) * h); q.ac = q.ac * .82 + Math.max(0, dv - .13); q.resp -= h; if (q.ac > q.d.aguanta && q.resp < 0 && !q.perdida) { q.resp = .7; q.golpes++; const f = q.ac; q.ac = 0; if (q.d.fragil) q.rota = true; this.avisos.push({ q: 'golpe', c: q, f }); }
      const p = q.cu.translation(), t = this.aTierra(p.x, p.y); if (!q.perdida && t[1] < .15 && Math.abs(p.x) > this.K.zona) { q.perdida = true; q.vy = v.y; this.avisos.push({ q: 'agua', c: q, x: p.x }); if (q === this.act) { this.gancho = this.ojo(q); this.act = null; } } if (q.perdida) q.cu.setLinvel({ x: v.x * .97, y: Math.max(v.y * .96, -.9), z: 0 }, true); q.quieta = Math.hypot(v.x, v.y) < .07 && Math.abs(q.cu.angvel().z) < .1 ? q.quieta + h : 0; });
  }
  get apoyada() { return !!this.act && (this.Tm ?? 1e9) < this.act.d.kg * G * .45; }
  libre() { this.w.free(); }
}
// quien juega bien, para medir y para enseñar: qué mandar en cada momento con la carga colgada. x0: dónde dejarla
export function maestro(E) {
  const c = E.act; if (!c) return null; const K = E.K, p = c.cu.translation(), v = c.cu.linvel(), fondo = p.y - c.d.y, sobre = K.borda + .36, br = K.brazola - 2.66, techo = E.cargas.filter(q => q !== c && E.dentro(q)).reduce((m, q) => { const t = q.cu.translation(); return Math.abs(t.x - p.x) < q.d.x + c.d.x - .03 ? Math.max(m, t.y + q.d.y) : m; }, K.suelo), hueco = K.hueco - .08 - c.d.x;
  if (p.x < -3.9 && fondo < sobre - .1) return [1, 0]; const pide = lim((sobre - fondo) * 2.2, -1, 1);
  if (fondo > 2.4 + br && p.x < -.5) return [lim(pide - .55, -1, .6), lim(.6 + pide * .5, 0, 1)];
  if (p.x > K.hueco + .03 && fondo < sobre + .1) return [-.3, 1];
  // sobre la escotilla: baja si ahí donde va a estar cabe; si no, aguanta
  if (fondo > 2.4 + br && fondo < 3.3 + br && (Math.abs(p.x + v.x * .5) > hueco || Math.abs(p.x) > hueco)) return [-1, fondo < 2.9 + br ? .5 : 0]; const baja = lim((fondo - techo - .03) * 1.1, .10, 1); return [-1, E.apoyada ? 0 : -baja];
}
// ¿tiene algo encima?
export const tapada = (E, c) => { const p = c.cu.translation(); return E.cargas.some(q => { if (q === c || q.perdida) return false; const t = q.cu.translation(); return t.y - q.d.y > p.y && Math.abs(t.x - p.x) < q.d.x + c.d.x - .06; }); };
// lo mismo al revés: de la bodega a la carreta, que está en x
export function maestroSaca(E, x) {
  const c = E.act; if (!c) return null; const K = E.K, p = c.cu.translation(), v = c.cu.linvel(), fondo = p.y - c.d.y, sobre = K.borda + .38, X = E.aBordo(x, ALTO_MUELLE + 1.3)[0], hueco = K.hueco - .08 - c.d.x;
  if (fondo < K.brazola + .1 && p.x > -K.hueco - .2) { const lado = p.x + v.x * .4; return fondo > K.cub[0] - .55 && Math.abs(lado) > hueco && fondo < K.brazola ? [lado > 0 ? .5 : -1, lado > 0 ? .5 : 1] : [-1, 1]; }   // arriba, por la escotilla
  if (p.x > -3.0 && fondo < sobre - .17) return [fondo > K.brazola - .1 ? .15 : -1, 1];
  if (p.x > X + .55) { const pide = lim((sobre - fondo) * 2.2, -1, 1); const fr = p.x < -4.3 ? .55 : 1; return [lim(.75 + pide * .6, .1, 1) * fr, lim(pide * .9 - .5, -1, .5) * fr]; }   // por encima de la borda
  // a plomo de la carreta: baja sin balanceo
  const lejos = p.x - X, alto = fondo - (E.aBordo(x, ALTO_MUELLE + .985)[1]); if (Math.abs(lejos) > .28 && alto > .12 && alto < .95) return [.7, -1];   // ha caído sobre los estacones o la rueda: arriba otra vez
  const baja = E.apoyada ? .5 : alto > .85 && (Math.abs(lejos + v.x * .45) > .36 || Math.abs(lejos) > .36) ? 0 : lim(alto * 1.0, .10, .9); return [-baja, -1];
}
