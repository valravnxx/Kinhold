// Kinhold 2 — un barco dibujado: flota sobre las olas, escora con el viento y mueve su aparejo de verdad.
import * as THREE from 'three'; import { pinta } from './pintura.js'; import { crearCabo, comba } from './cabos_vista.js'; import { VISTA } from './vista_barcos.js';
const GIRAN = ['mayor', 'pico'], NUNCA = ['moton', 'garrucho', 'barrilito'], ARRIBA = ['cubierta', 'lumbre', 'rosa', 'mayor', 'pico', 'palo', 'obenques', 'timon', 'molinete', ...VISTA.balandra.piezas], DENTRO_ = ['interior', 'mecha', 'vidrios', 'palanca', ...VISTA.balandra.faroles];
const base = () => new THREE.MeshLambertMaterial({ vertexColors: true });
// MATA: la pintura de los puertos. OBRA: la del barco y todo lo que lleva, con sus materiales de verdad
const mata = pinta(base(), { trazos: 1 }), obra = pinta(base(), { obra: 1 }), doble = () => Object.assign(base(), { side: THREE.DoubleSide, shadowSide: THREE.DoubleSide }), lona = pinta(doble(), { obra: 1, trans: 1, vela: 1 });
// lo que está encima de ti cuando bajas no se ve, pero sigue dando sombra: el sol entra solo por las escotillas
const sombra = new THREE.MeshBasicMaterial({ colorWrite: false, depthWrite: false });
// en tu barco, la vela que se pone entre la cámara y tú se abre en redondo: no puede taparte
export const recorte = { value: new THREE.Vector4(0, 0, 0, 0) };
const abre = m => { m.onBeforeCompile = s => { s.uniforms.uRec = recorte; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uRec;').replace('#include <color_fragment>', `#include <color_fragment>
if(uRec.w>0.){vec3 c=-uRec.xyz,p=vViewPosition;if(p.z<min(4.,c.z*.8)){vec2 e=p.xy/p.z-c.xy/c.z;float a=atan(e.y,e.x),l=length(e*vec2(1.,.78)),w=uRec.w*(1.+.05*sin(a*7.)+.03*sin(a*17.));if(l<w)discard;}}`); }; return m; };
const lonaMia = pinta(abre(doble()), { obra: 1, trans: 1, vela: 1, mia: 1 }), mataMia = pinta(base(), { obra: 1, mia: 1 });   // la madera no se recorta: hueca queda peor que delante
const suelo = pinta(base(), { obra: 1, moja: 1 });
// la jarcia pegada a la cámara no se dibuja: tapaba media pantalla
const jarcia = (() => { const m = base(); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\nif(vViewPosition.z<1.5)discard;'); }; return pinta(m, { obra: 1, jarcia: 1 }); })();
// bajo cubierta, la viga o la borda que quede por encima y entre la cámara y tú no se dibuja
export const techo = { value: 0 }, techoY = { value: 1 }, huecos = { value: [new THREE.Vector2(), new THREE.Vector2(), new THREE.Vector2()] }, huecoX = { value: .6 }, techoM = { value: new THREE.Matrix4() };
const sinTecho = m => { m.onBeforeCompile = s => { Object.assign(s.uniforms, { uTecho: techo, uTechoY: techoY, uHue: huecos, uHx: huecoX }); s.uniforms.uTechoM = techoM; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 uTechoM;uniform vec2 uHue[3];uniform float uHx;varying float vAlto;').replace('#include <project_vertex>', '#include <project_vertex>\nvec4 qT=uTechoM*modelMatrix*vec4(transformed,1.);vAlto=qT.y;if(qT.y<1.75&&abs(qT.x)<uHx)for(int i=0;i<3;i++)if(qT.z>uHue[i].x&&qT.z<uHue[i].y)vAlto=-9.;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uTecho,uTechoY;varying float vAlto;').replace('#include <color_fragment>', '#include <color_fragment>\nif(uTecho>0.&&vAlto>uTechoY&&vViewPosition.z<uTecho)discard;'); }; return m; };
const interiorMio = pinta(sinTecho(base()), { obra: 1, alto: 1 }), cascoMio = pinta(sinTecho(base()), { obra: 1, moja: 1, alto: 1 });
export { mata as MATA, obra as OBRA };
const muelle = (s, k, obj, tau, dt) => { const w = 2 / tau, d = s[k] - obj, v = s['v' + k] ?? 0, a = (v + w * d) * dt, e = Math.exp(-w * dt); s['v' + k] = (v - w * a) * e; s[k] = obj + (d + a) * e; };
export function crearBarcoVista({ cerca, medio, ligero, lejos }, mio = false, tinte = null, V = VISTA.cuter) {
  const M = mio ? cerca : medio, g = new THREE.Group(), p = [], niv = [], cascos = []; g.rotation.order = 'YXZ'; g.userData.V = V;
  const mete = (mod, i) => { const o = mod.clone(true), q = {}; g.add(o); o.traverse(h => { if (!h.isMesh) return; const n = h.parent.name && h.name.startsWith(h.parent.name) ? h.parent.name : h.name; if (NUNCA.includes(n)) { h.visible = false; return; } h.material = mio ? n === 'mayor' || n === 'pico' ? mataMia : n === 'obenques' ? jarcia : n === 'casco' ? cascoMio : DENTRO_.includes(n) ? interiorMio : suelo : obra; if (n === 'casco') { cascos.push([h, h.geometry]); if (tinte) h.geometry = tinte(h.geometry); } h.castShadow = n !== 'lumbre' && n !== 'vidrios'; h.receiveShadow = true; q[n] = h.parent.name === n ? h.parent : h; }); o.visible = false; niv[i] = o; p[i] = q; };
  mete(M, 0); mete(ligero, 1); if (lejos) mete(lejos, 2);
  const ap_ = V.aparejo({ lona: mio ? lonaMia : lona, cabo: mio ? jarcia : obra, pieza: mio ? mataMia : obra }, medio, mio); g.add(ap_.grupo); if (!mio) for (const q of p) for (const n of ['interior', 'mecha', ...V.faroles, 'palanca', 'rosa']) if (q?.[n]) q[n].visible = false; if (p[0].interior) p[0].interior.receiveShadow = true;
  const e = { y: 0, cab: 0, bal: 0, bota: 0, mayor: 0, foques: 0, panza: 1, cana: 0, gual: 0 }; let vieja = 0, dentro = false; const eCana = new THREE.Vector3(...V.cana.eje), PC = V.pico, y0 = p[0].pico.position.clone();
  const atada = mio ? [crearCabo(obra, 18, .015), crearCabo(obra, 18, .015)] : []; if (mio) g.add(...atada); for (const c of atada) c.visible = false;
  const O = { V, grupo: g, piezas: p[0], e, x: 0, z: 0, rumbo: 0, v: 0, nivel: 0, atada: false, cabo: 0,
    // b: { x, z, rumbo, v, w, cana }; a: { mayor, foques, escota, flamea, dura }; quieto: amarrado (no escora)
    cuadro(b, a, mar, viento, dt, dist = 0, seco = false) {
      Object.assign(O, { x: b.x, z: b.z, rumbo: b.rumbo, v: b.v }); const c = Math.cos(b.rumbo), s = Math.sin(b.rumbo), at = (x, z) => mar.agua(b.x + c * x + s * z, b.z - s * x + c * z);
      let h = 0, m = 0; for (const z of V.olas) { const q = at(0, z); h += q / 5; m += q * z / V.oq; } const [mx, za, zb, md] = V.bq, l = (at(mx, za) + at(mx, -zb) - at(-mx, za) - at(-mx, -zb)) / md, sot = Math.sin(viento.dir - b.rumbo), vela = a.mayor * .72 + a.foques * .28, ob = -sot * .165 * Math.min(1.35, viento.v / 9) * vela * (1 + .7 * (a.dura || 0) - .7 * (a.flamea || 0)) - (b.w || 0) * b.v * .035;
      if (seco) { e.y = h; e.cab = -Math.atan(m); e.bal = l * .6 + ob; for (const k of ['y', 'cab', 'bal', 'bota', 'mayor', 'foques', 'panza']) e['v' + k] = 0; } else { muelle(e, 'y', h, V.tau[0], dt); muelle(e, 'cab', -Math.atan(m) * .85 - .012 * vela + (b.vc || 0), V.tau[1], dt); muelle(e, 'bal', Math.atan(l) * .55 + ob + (b.vb || 0), V.tau[2], dt); }
      g.position.set(b.x, e.y - .04 - (b.agua || 0) * .30, b.z); g.rotation.set(e.cab, b.rumbo, e.bal);
      const lado = Math.abs(sot) < .12 && vieja ? vieja : sot >= 0 ? 1 : -1; vieja = lado; const ab = a.mayor < .06 ? .0 : .13 + V.bota * a.escota;
      muelle(e, 'bota', -lado * ab, seco ? .01 : 1.5, dt); muelle(e, 'panza', lado, 1.1, dt); muelle(e, 'mayor', a.mayor, .55, dt); muelle(e, 'foques', a.foques, .8, dt); muelle(e, 'cana', b.cana || 0, .4, dt); muelle(e, 'gual', a.flamea || 0, .5, dt);
      const n = dist < 75 ? 0 : dist < 520 ? 1 : 2; for (let i = 0; i < 3; i++) if (niv[i]) niv[i].visible = i === n; O.nivel = n; ap_.grupo.visible = n < 2 && !dentro; if (n === 2) { g.updateMatrixWorld(); return; }
      const q = p[n], t = performance.now() / 1000, fl = e.gual * (.55 * Math.sin(t * 11) + .35 * Math.sin(t * 17.3 + 1)), k = Math.min(1, Math.max(0, e.mayor)); q.mayor.rotation.y = e.bota + fl * .03; q.pico.rotation.order = 'YXZ'; q.pico.rotation.y = q.mayor.rotation.y * (1 + .16 * k) + fl * .05 * k;
      // el pico baja por el palo y se tiende sobre la botavara, con la vela recogida en medio
      const a0 = Math.atan2(PC.y, PC.z), a1 = Math.atan2(PC.y * k + PC.a * (1 - k), PC.z), gx = a0 - a1, ty = PC.ty, cy = Math.cos(gx), sy = Math.sin(gx); q.pico.rotation.x = -gx; const ny = PC.yb + (ty - PC.yb) * k + PC.b * (1 - k), rz = ty * -sy, ry = q.pico.rotation.y; q.pico.position.set(y0.x - Math.sin(ry) * rz, ny - ty * cy, y0.z - Math.cos(ry) * rz);
      ap_.cuadro(e, { mayor: q.mayor, pico: q.pico, escota: a.escota, fl: Math.max(e.gual, b.amarrado ? 0 : .05), viento, rel: viento.dir - b.rumbo + Math.sin(t * 2.4) * .10, dentro, cabo: O.cabo, t }); if (q.rosa) q.rosa.rotation.y = Math.PI - b.rumbo; for (const [i, w] of V.faroles.entries()) if (mio && q[w]) { q[w].rotation.z = -e.bal * 1.0 + .03 * Math.sin(t * (1.9 + i * .2) + i); q[w].rotation.x = -e.cab + .02 * Math.sin(t * 1.6 + i * 2); } q.timon.quaternion.setFromAxisAngle(eCana, e.cana * .5); g.updateMatrixWorld();
      if (mio) { for (const [i, c2] of atada.entries()) { c2.visible = O.atada && !dentro; if (c2.visible) { const sg = i ? -1 : 1, an = e.cana * .5, tx = Math.sin(an) * V.cana.L, tz = V.cana.pie + Math.cos(an) * V.cana.L; c2.pon(V.atada(tx, tz, sg)); } } } },
    // el color del casco es el de su dueño, lo mires desde fuera o vayas dentro
    tinta(t) { for (const [h, geo] of cascos) h.geometry = t ? t(geo) : geo; },
    abajo(si) { dentro = si; for (const n of ARRIBA) for (const q of p) { const o = q?.[n]; if (!o) continue; o.traverse(h => { if (!h.isMesh) return; if (si) { h.userData.mat ||= h.material; h.material = sombra; } else if (h.userData.mat) h.material = h.userData.mat; }); if (n === 'lumbre' || n === 'rosa') o.visible = !si; } ap_.grupo.visible = !si; } };
  return O;
}
