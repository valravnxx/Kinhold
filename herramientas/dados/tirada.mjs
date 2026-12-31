// La tirada en la cubeta. El resultado ya está decidido (en línea, lo dirá el servidor): se calcula la caída con física y se gira el dibujo de cada dado
// para que quede arriba la cara que toca. Nadie puede cambiar la suerte desde su navegador, y lo que se ve es una caída de verdad.
import R from '@dimforge/rapier3d-compat'; import * as THREE from 'three';
const K = 10, RAD = 1.88, H = .165, V = (x, y, z) => new THREE.Vector3(x, y, z); // en decímetros
export const CARA = [null, V(0, 1, 0), V(1, 0, 0), V(0, 0, 1), V(0, 0, -1), V(-1, 0, 0), V(0, -1, 0)]; export const SUELO = .018, MEDIO = .0165;
export const listo = R.init();
const EJES = [V(1, 0, 0), V(-1, 0, 0), V(0, 1, 0), V(0, -1, 0), V(0, 0, 1), V(0, 0, -1)];
// S: cómo está cada dado dentro del cubilete al soltarlos { p, q }; eje: hacia dónde mira la boca
// donde: función (segundos) -> { p, q } del cubilete, que se mueve con los dados dentro; así salen por la boca y no por la pared
export function una(n, S, eje, azar, donde) {
  const w = new R.World({ x: 0, y: -62, z: 0 }); w.timestep = 1 / 240; w.numSolverIterations = 8; const f = c => c.setFriction(.42).setRestitution(.42);
  w.createCollider(f(R.ColliderDesc.cuboid(4, .5, 4).setTranslation(0, -.5, 0))); for (let i = 0; i < 28; i++) { const a = i / 28 * 2 * Math.PI, q = new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), -a); w.createCollider(f(R.ColliderDesc.cuboid(.3, 6, .32).setTranslation(Math.cos(a) * (RAD + .3), 5, Math.sin(a) * (RAD + .3)).setRotation(q))); }
  const VA = w.createRigidBody(R.RigidBodyDesc.kinematicPositionBased()), pone = (t, ya) => { const { p, q } = donde(t), o = { x: p.x * K, y: (p.y - SUELO) * K, z: p.z * K }; if (ya) { VA.setTranslation(o); VA.setRotation(q); } else { VA.setNextKinematicTranslation(o); VA.setNextKinematicRotation(q); } }; pone(0, true);
  const liso = c => c.setFriction(.05).setRestitution(.1), GR = .12, INC = Math.atan2(.0085, .112); for (let i = 0; i < 16; i++) { const a = i / 16 * 2 * Math.PI, r = .0395 * K + GR, q = new THREE.Quaternion().setFromAxisAngle(V(0, 1, 0), -a).multiply(new THREE.Quaternion().setFromAxisAngle(V(0, 0, 1), -INC)); w.createCollider(liso(R.ColliderDesc.cuboid(GR, .60, .115).setTranslation(Math.cos(a) * r, .62, Math.sin(a) * r).setRotation(q)), VA); } w.createCollider(liso(R.ColliderDesc.cuboid(.36, .055, .36).setTranslation(0, .055, 0)), VA);
  const D = [], brio = 2.6 + azar() * 4, lado = (azar() * 2 - 1) * 2.6; for (let i = 0; i < n; i++) { const e = () => azar() * 2 - 1, v = brio + azar() * 1.6 + i * .9, b = w.createRigidBody(R.RigidBodyDesc.dynamic().setTranslation(S[i].p.x * K, (S[i].p.y - SUELO) * K, S[i].p.z * K).setRotation(S[i].q).setLinvel(eje.x * v - eje.z * lado * .35, eje.y * v, eje.z * v + eje.x * lado * .35).setAngvel({ x: e() * 5, y: e() * 5, z: e() * 5 }).setLinearDamping(.12).setAngularDamping(.25).setCcdEnabled(true)); w.createCollider(R.ColliderDesc.roundCuboid(H - .045, H - .045, H - .045, .045).setFriction(.38).setRestitution(.42).setDensity(1), b); D.push({ b }); }
  const C = [S.map(x => [x.p.x, x.p.y, x.p.z, x.q.x, x.q.y, x.q.z, x.q.w])]; let quieto = 0, k = 0; for (; k < 240 * 4; k++) { pone((k + 1) / 240); w.step(); if (k % 4 === 3) C.push(D.map(d => { const p = d.b.translation(), q = d.b.rotation(); return [p.x / K, p.y / K + SUELO, p.z / K, q.x, q.y, q.z, q.w]; })); const mov = Math.max(...D.map(d => { const v = d.b.linvel(), a = d.b.angvel(); return Math.hypot(v.x, v.y, v.z) + Math.hypot(a.x, a.y, a.z) * .165; })); quieto = mov < .10 ? quieto + 1 : 0; if (quieto > 20) break; }
  w.free(); const U = C.at(-1).map(c => new THREE.Quaternion(c[3], c[4], c[5], c[6])), ar = U.map(q => { let m = -2, s = 0; EJES.forEach((e, i) => { const y = e.clone().applyQuaternion(q).y; if (y > m) { m = y; s = i; } }); return [EJES[s], m]; });
  // ningún dado sale volando: ni más alto que el vaso ni contra la pared por encima del borde
  const bajo = C.every(f => f.every(c => { const r = Math.hypot(c[0], c[2]); return c[1] < .255 && (r < .160 || c[1] < .062 || f === C[0]) && (c[1] < .175 || r < .19); }));
  const bien = bajo && quieto > 20 && ar.every(a => a[1] > .9995) && C.at(-1).every(c => Math.abs(c[1] - SUELO - MEDIO) < .0012 && Math.hypot(c[0], c[2]) < .182); return { C, ar, bien };
}
// caras: lo que ha salido. Devuelve los cuadros a 60 por segundo y el giro del dibujo de cada dado
export function prepara(caras, S, eje, donde, azar = Math.random) {
  let r, k = 0; do r = una(caras.length, S, eje, azar, donde); while (!r.bien && ++k < 40);
  // lo que ya no se mueve a la vista no se espera
  { const f = r.C.at(-1); let i = r.C.length - 1; while (i > 1 && r.C[i - 1].every((c, n) => Math.hypot(c[0] - f[n][0], c[1] - f[n][1], c[2] - f[n][2]) < .0005 && Math.abs(c[3] * f[n][3] + c[4] * f[n][4] + c[5] * f[n][5] + c[6] * f[n][6]) > .9999)) i--; r.C = [...r.C.slice(0, i), f]; }
  return { cuadros: r.C, dura: (r.C.length - 1) / 60, intentos: k + 1, bien: r.bien, giro: caras.map((c, i) => { const q = new THREE.Quaternion().setFromUnitVectors(CARA[c], r.ar[i][0]); return new THREE.Quaternion().setFromAxisAngle(r.ar[i][0], Math.floor(azar() * 4) * Math.PI / 2).multiply(q); }) };
}
