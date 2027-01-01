// Kinhold 2 — lo que se ve cuando un golpe de sable da en algo. Solo es dibujo. Capas de un impacto, de la más corta a la más larga (guías de efectos de combate, 1 ene 2027):
// el cuerpo se enciende por el borde (2 o 3 cuadros), destello cálido (0,1 s), chispas en abanico (0,3 s), jirones y polvo (0,7 s), y en la pantalla un tirón hacia el punto del golpe.
// Medida de estilo: la parada, chispas doradas con dirección. Nada de aros, líneas de tebeo ni blanco que tape a quien recibe: el peso lo ponen la pausa, el cuerpo y la cámara.
import * as THREE from 'three'; import { PU, IM } from './pintura.js';
const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), lim = (x, a, b) => Math.max(a, Math.min(b, x)), sale = k => 1 - (1 - lim(k, 0, 1)) ** 3, al = (a, b) => a + Math.random() * (b - a);
const lienzo = (n, f) => { const c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'); x.translate(n / 2, n / 2); f(x, n / 2); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; };
// púas de canto duro: lo que se lee de lejos es la silueta, no el brillo
const puas = (x, l) => { x.fillStyle = '#fff'; x.beginPath(); const R = [1, .42, .74, .36, .92, .40, .62, .34, .98, .44, .70, .36, .84, .40, .58, .36], n = R.length; for (let i = 0; i < n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, r = i % 2 ? .085 : R[i >> 1]; x[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r * l, Math.sin(a) * r * l); } x.fill(); const g = x.createRadialGradient(0, 0, 0, 0, 0, l * .20); g.addColorStop(0, 'rgba(255,255,255,.8)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(-l, -l, l * 2, l * 2); };
export function crearImpacto(escena, cam, calma) {
  const estampa = (t, fondo) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: t, transparent: true, depthWrite: false, depthTest: false, opacity: 0, ...(fondo ? { blending: THREE.AdditiveBlending } : {}) })); s.visible = false; escena.add(s); return { s, t: 9, T: 1, a: 1, b: 1, o: 1 }; };
  const tP = lienzo(256, puas), E = [0, 1, 2].map(() => estampa(tP, true)); let iE = 0;
  // jirones de ropa: trocitos que giran y caen
  const NJ = 60, J = Array.from({ length: NJ }, () => ({ p: V3(), v: V3(), g: V3(), r: 0, t: 0, T: 1 })), jm = new THREE.InstancedMesh(new THREE.OctahedronGeometry(1, 0), new THREE.MeshBasicMaterial({ color: '#b3a283', transparent: true }), NJ); jm.frustumCulled = false; const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), EU = new THREE.Euler(), S = V3(), P = V3(); for (let i = 0; i < NJ; i++) jm.setMatrixAt(i, M.makeScale(0, 0, 0)); jm.visible = false; escena.add(jm); let iJ = 0;
  const pan = { t: 9, T: .2, f: 0, n: 0 }, cu = { t: 9, T: .1, k: 0 }; let herida = 0, cal = 0;
  const pone = (L, i, p, a, b, T, o, c, giro = 0) => { const e = L[i % L.length]; e.t = 0; e.T = T; e.a = a; e.b = b; e.o = o; e.s.position.copy(p); e.s.material.color.set(...c); e.s.material.rotation = giro; };
  return {
    // p: dónde; f: fuerza (1, un tajo); c: color; d: hacia dónde va la hoja; cuerpo: el centro de quien lo recibe (null si es acero con acero)
    da(p, f, c, d, cuerpo = null, luz = 1) {
      const q = calma < 1 ? .45 : 1; pone(E, iE++, p, .30 * f * q, .62 * f * q, .07 + .02 * f, q, c, al(0, 6));
      if (cuerpo) { PU.uCu.value.set(cuerpo.x, cuerpo.y, cuerpo.z, 0); cu.t = 0; cu.T = .055 + .018 * f; cu.k = lim(.45 + .30 * f, 0, 1.1) * (calma < 1 ? .35 : 1) * (.35 + .65 * luz);
        const l = Math.max(.1, d.length()); for (let k = 0; k < 2 + 5 * f; k++) { const o = J[iJ++ % NJ]; o.p.copy(p); o.v.copy(d).multiplyScalar(al(.8, 3.2) / l).add(S.set(al(-1, 1), al(.2, 2.2), al(-1, 1))); o.g.set(al(-14, 14), al(-14, 14), al(-14, 14)); o.r = al(.010, .024) * (.8 + .25 * f); o.t = o.T = al(.45, .8); } } },
    // lo de la pantalla, solo para quien se bate. f, el tirón; negro, cuánto se apaga lo demás; 
    pantalla(p, f, negro = 0, T = .2) { P.copy(p).project(cam); if (P.z > 1) return; IM.uIm.value.x = lim(P.x * .5 + .5, .1, .9); IM.uIm.value.y = lim(P.y * .5 + .5, .1, .9); pan.t = 0; pan.T = T; pan.f = f * calma; pan.n = negro * (calma < 1 ? .4 : 1); IM.uIn.value.w = Math.random() * 50; },
    duele(k) { herida = Math.max(herida, k * (calma < 1 ? .5 : 1)); }, apaga() { pan.t = cu.t = 9; herida = 0; },
    // dt, el del reloj; fr, el de los efectos (en la pausa van más despacio, pero no se paran)
    paso(dt, fr, luz) {
      for (const e of E) { const k = e.t / e.T; e.t += dt; e.s.visible = k < 1; if (k < 1) { e.s.scale.setScalar(e.a + (e.b - e.a) * sale(k * 2.2)); e.s.material.opacity = e.o * (k < .45 ? 1 : 1 - (k - .45) / .55); } }
      { const k = cu.t / cu.T; cu.t += dt; PU.uCu.value.w = k < 1 ? cu.k * (k < .4 ? 1 : ((1 - k) / .6) ** 1.5) : 0; }
      { const k = pan.t / pan.T; pan.t += dt; const q = k < 1 ? 1 - sale(k) : 0, u = IM.uIm.value, v = IM.uIn.value; u.z = .16 * pan.f * q; v.x = k < 1 ? pan.n * (k < .4 ? 1 : 1 - (k - .4) / .6) : 0; }
      herida *= Math.exp(-dt * 4.2); IM.uRo.value = herida < .01 ? 0 : herida;
      let hay = false; for (let i = 0; i < NJ; i++) { const o = J[i]; if (o.t <= 0) { if (o.r) { jm.setMatrixAt(i, M.makeScale(0, 0, 0)); o.r = 0; hay = true; } continue; } hay = true; o.t -= fr; o.v.multiplyScalar(Math.exp(-fr * 2.6)); o.v.y -= 6.5 * fr; o.p.addScaledVector(o.v, fr); const w = (o.T - o.t); M.compose(o.p, Q.setFromEuler(EU.set(o.g.x * w, o.g.y * w, o.g.z * w)), S.set(o.r * 1.5, o.r * .12, o.r * .45).multiplyScalar(Math.min(1, o.t * 5))); jm.setMatrixAt(i, M); } cal += dt; jm.visible = hay || cal < 3; /* al principio, sin tamaño, para que la tarjeta lo prepare */ if (hay) { jm.instanceMatrix.needsUpdate = true; jm.material.color.setRGB(.46 * luz, .40 * luz, .31 * luz); } } };
}
