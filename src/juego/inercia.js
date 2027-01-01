// Kinhold 2 — que un cuerpo no cambie de movimiento a tirones, y que acuse los golpes. Solo es dibujo: ni los tiempos ni quién da a quién salen de aquí.
// Uno: al cortar un movimiento a medias no se funden los dos en línea recta. Se pasa al nuevo de golpe, se apunta lo que le faltaba a cada hueso para estar ahí, con la velocidad que
// llevaba, y esa diferencia se gasta con un muelle que no rebota («inertialization», Bollo, GDC 2018; Holden, «Dead Blending»). Cortar un corte no da salto: se parte siempre de lo que se ve.
// Dos: los golpes se suman a lo que se esté haciendo: el tronco cede hacia donde empujan, la cabeza se queda un instante atrás y luego llega.
import * as THREE from 'three';
const LN = 2 * Math.LN2, TOPE = 16;
// un giro como vector: eje por ángulo, por el camino corto
const aVec = (q, v) => { const s = q.w < 0 ? -1 : 1, l = Math.hypot(q.x, q.y, q.z); if (l < 1e-7) return v.set(0, 0, 0); const a = 2 * Math.atan2(l, q.w * s) * s / l; return v.set(q.x * a, q.y * a, q.z * a); }, deVec = (v, q) => { const a = v.length(); if (a < 1e-7) return q.set(0, 0, 0, 1); const s = Math.sin(a / 2) / a; return q.set(v.x * s, v.y * s, v.z * s, Math.cos(a / 2)); };
export function crearInercia(huesos, cadera) {
  const L = huesos.map(h => ({ h, o: new THREE.Vector3(), w: new THREE.Vector3(), g: new THREE.Vector3(), T: h.quaternion.clone(), s: h.quaternion.clone() })), C = { o: new THREE.Vector3(), w: new THREE.Vector3(), g: new THREE.Vector3(), T: cadera.position.clone(), s: cadera.position.clone() }, q = new THREE.Quaternion(), v = new THREE.Vector3(), j = new THREE.Vector3(); let hay = false, salta = 0, resto = 0, estrena = false, ancho = false;
  const gasta = (e, y, dt) => { const k = Math.exp(-y * dt); j.copy(e.w).addScaledVector(e.o, y); e.o.addScaledVector(j, dt).multiplyScalar(k); e.w.addScaledVector(j, -y * dt).multiplyScalar(k); };
  let y = LN / .06;
  return {
    get viva() { return hay; }, get falta() { return resto; }, get huesos() { return L; },
    // media: en cuánto se gasta la mitad de la diferencia (s)
    // holgado: si el salto es grande (un brazo de arriba abajo), se toma más tiempo, para que no vaya a latigazos
    corta(media, holgado = false) { salta = media; ancho = holgado; },
    // la primera vez, antes de quitar lo que se estuviera moviendo: se parte de la postura que se ve
    arranca() { if (hay) return; for (const e of L) { e.T.copy(e.h.quaternion); e.s.copy(e.T); e.o.set(0, 0, 0); e.w.set(0, 0, 0); e.g.set(0, 0, 0); } C.T.copy(cadera.position); C.s.copy(C.T); C.o.set(0, 0, 0); C.w.set(0, 0, 0); C.g.set(0, 0, 0); hay = true; estrena = false; },
    // antes de que el mezclador escriba: lo suyo, sin lo nuestro
    limpia() { if (!hay) return; for (const e of L) e.h.quaternion.copy(e.T); cadera.position.copy(C.T); },
    paso(dt) {
      if (!hay) { this.arranca(); salta = 0; return; }
      if (salta) { y = LN / salta; for (const e of L) { aVec(q.copy(e.h.quaternion).invert().premultiply(e.s), e.o); e.w.copy(e.g).clampLength(0, TOPE); /* si lo que llevaba lo aleja todavía más, solo un poco: si no, el brazo se va al quinto pino */ if (e.w.dot(e.o) > 0) e.w.multiplyScalar(.35); } if (ancho) { let mx = 0; for (const e of L) mx = Math.max(mx, e.o.length()); y /= 1 + .45 * Math.min(2, Math.max(0, mx - .6)); } C.o.copy(C.s).sub(cadera.position); C.w.copy(C.g).clampLength(0, 1.5); salta = 0; estrena = true; }
      // un cuadro después ya se sabe a qué velocidad va el movimiento nuevo: se le resta, para que tampoco arranque de golpe
      else if (estrena && dt > 1e-4) { estrena = false; const d = Math.max(dt, 1 / 120); for (const e of L) e.w.sub(aVec(q.copy(e.T).invert().premultiply(e.h.quaternion), v).divideScalar(d).clampLength(0, TOPE)); C.w.sub(v.subVectors(cadera.position, C.T).divideScalar(d).clampLength(0, 1.5)); }
      resto = 0; for (const e of L) { e.T.copy(e.h.quaternion); gasta(e, y, dt); resto = Math.max(resto, e.o.lengthSq()); q.copy(e.s); e.s.copy(deVec(e.o, e.h.quaternion)).multiply(e.T); e.h.quaternion.copy(e.s); if (dt > 1e-4) { aVec(q.invert().premultiply(e.s), v).divideScalar(Math.max(dt, 1 / 120)); e.g.lerp(v, .6); } }
      C.T.copy(cadera.position); gasta(C, y, dt); v.copy(C.s); C.s.copy(C.T).add(C.o); cadera.position.copy(C.s); if (dt > 1e-4) C.g.lerp(v.subVectors(C.s, v).divideScalar(Math.max(dt, 1 / 120)), .6); resto = Math.sqrt(resto); },
    // se llama recién escrito el mezclador: no hay nada nuestro que quitar
    suelta() { hay = false; } }; }
// ---- los golpes que se suman. Todo en los ejes del mundo: empuja(x, z) es hacia dónde lo mandan; f, los grados de más; gira, hacia qué lado lo vuelve
const G = Math.PI / 180, giraM = (h, r, q0, q1) => { deVec(r, q0); h.getWorldQuaternion(q1).premultiply(q0); h.parent.getWorldQuaternion(q0).invert(); h.quaternion.copy(q0.multiply(q1)); h.updateMatrixWorld(true); };
export function crearSacudida(H) {
  const T = { a: new THREE.Vector3(), v: new THREE.Vector3() }, B = { a: new THREE.Vector3(), v: new THREE.Vector3() }, lenta = new THREE.Vector3(), r = new THREE.Vector3(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), tr = [[H.Spine, .26], [H.Spine01, .34], [H.Spine02, .40]].filter(e => e[0]), todos = [...tr.map(e => e[0]), H.Head, H.RightArm].filter(Boolean), G0 = todos.map(h => h.quaternion.clone()); let hay = false;
  const muelle = (e, w, z, dt) => { const n = Math.max(1, Math.ceil(dt / .008)), d = dt / n; for (let i = 0; i < n; i++) { e.v.addScaledVector(e.a, -w * w * d).addScaledVector(e.v, -2 * z * w * d); e.a.addScaledVector(e.v, d); } };
  return { huesos: todos,
    empuja(x, z, f, gira = 0, brazo = 0) { const l = Math.hypot(x, z) || 1, W = 13; T.v.addScaledVector(r.set(z / l, 0, -x / l), f * G * W * 1.75).addScaledVector(r.set(0, 1, 0), gira * f * G * W * 1.1).clampLength(0, 62 * G * W); if (brazo) B.v.addScaledVector(r.set(z / l, 0, -x / l), brazo * G * 26 * 1.7); hay = true; },
    // se llama con el cuerpo ya en su sitio (matrices al día) y antes de colocar las manos
    paso(dt) { if (!hay) return; muelle(T, 13, .46, dt); muelle(B, 26, .5, dt); lenta.lerp(T.a, 1 - Math.exp(-dt / .075)); if (T.a.lengthSq() + T.v.lengthSq() * .002 + B.a.lengthSq() + lenta.lengthSq() < 1e-6) { hay = false; T.a.set(0, 0, 0); T.v.set(0, 0, 0); B.a.set(0, 0, 0); B.v.set(0, 0, 0); lenta.set(0, 0, 0); return; }
      for (const [h, k] of tr) giraM(h, r.copy(T.a).multiplyScalar(k), q0, q1); if (H.Head) giraM(H.Head, r.copy(T.a).sub(lenta).multiplyScalar(-1.15).addScaledVector(T.a, -.25), q0, q1); if (H.RightArm) giraM(H.RightArm, r.copy(B.a).addScaledVector(T.a, .2), q0, q1); }, get viva() { return hay; } }; }
