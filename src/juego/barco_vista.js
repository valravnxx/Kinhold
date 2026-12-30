// Kinhold 2 — el cúter dibujado: flota sobre las olas, escora con el viento y mueve su aparejo de verdad.
import * as THREE from 'three'; import { pinta } from './pintura.js'; import { crearCabo, comba } from './cabos_vista.js'; import { YP } from '../logica/barco.js';
const YB = 3.66, SUELTAS = ['vmayor', 'foque', 'trinquetilla', 'gallardete'], GIRAN = ['mayor', 'vmayor', 'pico'];
const base = () => new THREE.MeshLambertMaterial({ vertexColors: true });
const mata = pinta(base(), { trazos: 1 }), lona = pinta(base(), { trazos: 1, trans: 1 });
// en tu barco, la vela que se pone entre la cámara y tú se abre en redondo: no puede taparte
export const recorte = { value: new THREE.Vector4(0, 0, 0, 0) };
const abre = m => { m.onBeforeCompile = s => { s.uniforms.uRec = recorte; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uRec;').replace('#include <color_fragment>', `#include <color_fragment>
if(uRec.w>0.){vec3 c=-uRec.xyz,p=vViewPosition;if(p.z<c.z-.18){vec2 e=p.xy/p.z-c.xy/c.z;float a=atan(e.y,e.x),l=length(e*vec2(1.,.78)),w=uRec.w*(1.+.05*sin(a*7.)+.03*sin(a*17.));if(l<w)discard;}}`); }; return m; };
const lonaMia = pinta(abre(base()), { trazos: 1, trans: 1, mia: 1 }), mataMia = pinta(abre(base()), { trazos: 1, mia: 1 });
const suelo = pinta(base(), { trazos: 1, moja: 1 });
// la jarcia pegada a la cámara no se dibuja: tapaba media pantalla
const jarcia = (() => { const m = base(); m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\nif(vViewPosition.z<2.4)discard;'); }; return pinta(m, { trazos: 1, jarcia: 1 }); })();
// bajo cubierta, la viga o la borda que quede por encima y entre la cámara y tú no se dibuja
export const techo = { value: 0 }, techoM = { value: new THREE.Matrix4() };
const sinTecho = m => { m.onBeforeCompile = s => { s.uniforms.uTecho = techo; s.uniforms.uTechoM = techoM; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform mat4 uTechoM;varying float vAlto;').replace('#include <project_vertex>', '#include <project_vertex>\nvec4 qT=uTechoM*modelMatrix*vec4(transformed,1.);vAlto=abs(qT.x)<.62&&qT.z>-2.4&&qT.z<.05?-9.:qT.y;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uTecho;varying float vAlto;').replace('#include <color_fragment>', '#include <color_fragment>\nif(uTecho>0.&&vAlto>'+(YP+1.42).toFixed(2)+'&&vViewPosition.z<uTecho)discard;'); }; return m; };
const interiorMio = pinta(sinTecho(base()), { trazos: 1, alto: 1 }), cascoMio = pinta(sinTecho(base()), { trazos: 1, moja: 1, alto: 1 });
export { mata as MATA };
const muelle = (s, k, obj, tau, dt) => { const w = 2 / tau, d = s[k] - obj, v = s['v' + k] ?? 0, a = (v + w * d) * dt, e = Math.exp(-w * dt); s['v' + k] = (v - w * a) * e; s[k] = obj + (d + a) * e; };
export function crearBarcoVista({ cerca: M, medio, lejos }, mio = false, tinte = null) {
  const g = new THREE.Group(), p = {}, niv = [], cascos = []; g.rotation.order = 'YXZ';
  const mete = (mod, i) => { const o = mod.clone(true), q = {}; g.add(o); o.traverse(h => { if (!h.isMesh) return; const n = h.parent.name && h.name.startsWith(h.parent.name) ? h.parent.name : h.name; const v = SUELTAS.includes(n), pr = mio && ['vmayor', 'foque', 'trinquetilla', 'mayor', 'pico'].includes(n); h.material = v ? pr ? lonaMia : lona : pr ? mataMia : mio && n === 'palo' ? jarcia : mio && n === 'casco' ? cascoMio : mio && n !== 'interior' ? suelo : mio ? interiorMio : mata; if (n === 'casco') { cascos.push([h, h.geometry]); if (tinte) h.geometry = tinte(h.geometry); } h.castShadow = true; h.receiveShadow = true; q[n] = h.parent.name === n ? h.parent : h; }); o.visible = false; niv[i] = o; p[i] = q; };
  mete(M, 0); if (medio) mete(medio, 1); if (lejos) mete(lejos, 2);
  const e = { y: 0, cab: 0, bal: 0, bota: 0, mayor: 0, foques: 0, panza: 1, cana: 0, gual: 0 }; let vieja = 0, dentro = false; const y0 = p[0].pico.position.clone();
  // la escota va del extremo de la botavara a la barra de popa, y de ahí a su cornamusa
  const esc = mio ? [crearCabo(mata, 14, .017), crearCabo(mata, 14, .017), crearCabo(mata, 12, .014)] : []; if (mio) g.add(...esc); const atada = mio ? [crearCabo(mata, 18, .019), crearCabo(mata, 18, .019)] : []; if (mio) g.add(...atada); for (const c of atada) c.visible = false;
  const O = { grupo: g, piezas: p[0], e, x: 0, z: 0, rumbo: 0, v: 0, nivel: 0, atada: false,
    // b: { x, z, rumbo, v, w, cana }; a: { mayor, foques, escota, flamea, dura }; quieto: amarrado (no escora)
    cuadro(b, a, mar, viento, dt, dist = 0, seco = false) {
      Object.assign(O, { x: b.x, z: b.z, rumbo: b.rumbo, v: b.v }); const c = Math.cos(b.rumbo), s = Math.sin(b.rumbo), at = (x, z) => mar.agua(b.x + c * x + s * z, b.z - s * x + c * z);
      let h = 0, m = 0; for (const z of [-7, -3.5, 0, 3.5, 7]) { const q = at(0, z); h += q / 5; m += q * z / 122.5; } const l = (at(2.3, 1.5) + at(2.3, -4) - at(-2.3, 1.5) - at(-2.3, -4)) / 9.2, sot = Math.sin(viento.dir - b.rumbo), vela = a.mayor * .72 + a.foques * .28, ob = -sot * .165 * Math.min(1.35, viento.v / 9) * vela * (1 + .7 * (a.dura || 0) - .7 * (a.flamea || 0)) - (b.w || 0) * b.v * .035;
      if (seco) { e.y = h; e.cab = -Math.atan(m); e.bal = l * .6 + ob; for (const k of ['y', 'cab', 'bal', 'bota', 'mayor', 'foques', 'panza']) e['v' + k] = 0; } else { muelle(e, 'y', h, .75, dt); muelle(e, 'cab', -Math.atan(m) * .85 - .012 * vela + (b.vc || 0), .95, dt); muelle(e, 'bal', Math.atan(l) * .55 + ob + (b.vb || 0), 1.25, dt); }
      g.position.set(b.x, e.y - .04 - (b.agua || 0) * .30, b.z); g.rotation.set(e.cab, b.rumbo, e.bal);
      const lado = Math.abs(sot) < .12 && vieja ? vieja : sot >= 0 ? 1 : -1; vieja = lado; const ab = a.mayor < .06 ? .0 : .13 + .80 * a.escota;
      muelle(e, 'bota', -lado * ab, seco ? .01 : 1.5, dt); muelle(e, 'panza', lado, 1.1, dt); muelle(e, 'mayor', a.mayor, .55, dt); muelle(e, 'foques', a.foques, .8, dt); muelle(e, 'cana', b.cana || 0, .4, dt); muelle(e, 'gual', a.flamea || 0, .5, dt);
      const n = dist < 75 ? 0 : dist < 520 ? 1 : 2; for (let i = 0; i < 3; i++) if (niv[i]) niv[i].visible = i === n; O.nivel = n; if (n === 2) { g.updateMatrixWorld(); return; }
      const q = p[n], t = performance.now() / 1000, fl = e.gual * (.55 * Math.sin(t * 11) + .35 * Math.sin(t * 17.3 + 1)), k = Math.max(.05, e.mayor), pz = Math.sign(e.panza || 1) * Math.max(.10, Math.abs(e.panza)) * (.50 + .5 * Math.min(1, viento.v / 9)) * (1 - .8 * e.gual) * (e.mayor < .1 ? .25 : 1) + fl * .5; for (const w of GIRAN) q[w].rotation.y = e.bota + fl * .035;
      q.vmayor.scale.set(pz || .05, k, 1); q.vmayor.position.y = YB * (1 - k); q.vmayor.visible = !dentro;
      const a0 = Math.atan2(3.4, 5.9), a1 = Math.atan2(3.4 * k, 5.9), gx = a0 - a1, ty = 9.35, cy = Math.cos(gx), sy = Math.sin(gx); q.pico.rotation.order = 'YXZ'; q.pico.rotation.x = -gx; const ny = YB + (ty - YB) * k + .16 * (1 - k), rz = ty * -sy; q.pico.position.set(y0.x - Math.sin(e.bota) * rz, ny - ty * cy, y0.z - Math.cos(e.bota) * rz);
      for (const w of ['trinquetilla', 'foque']) { const f = Math.min(1, Math.max(0, w === 'foque' ? e.foques * 1.6 - .6 : e.foques * 1.6)); q[w].visible = f > .05 && !dentro; const pf = pz === 0 ? .1 : Math.sign(pz) * Math.max(.2, Math.abs(pz)); q[w].scale.set(pf * Math.max(f, .1), Math.max(f, .05), Math.max(f, .05)); q[w].rotation.y = -Math.sign(e.panza || 1) * (.06 + .16 * a.escota); }
      q.gallardete.rotation.y = viento.dir - b.rumbo + Math.PI + Math.sin(t * 2.4) * .16; q.timon.rotation.y = e.cana * .5; g.updateMatrixWorld();
      if (mio && !dentro) { const sb = Math.sin(e.bota + fl * .035), cb = Math.cos(e.bota + fl * .035), P = r => [-sb * r, 3.56 + r * .058, 1.9 - cb * r], y7 = 2.50, su = a.escota * (.2 + .5 * e.gual), ex = P(9.35), ho = [Math.max(-1.2, Math.min(1.2, ex[0] * .3)), y7, -7.75]; esc[0].pon(comba([ex[0] - .04, ex[1] - .1, ex[2]], [ho[0] - .05, y7, -7.75], su * .15)); esc[1].pon(comba([ex[0] + .04, ex[1] - .1, ex[2]], [ho[0] + .05, y7, -7.72], su * .2)); esc[2].pon(comba([ho[0], y7 - .02, -7.7], [-1.55, 1.81, -6.95], .07)); }
      if (mio) { for (const [i, c2] of atada.entries()) { c2.visible = O.atada && !dentro; if (c2.visible) { const sg = i ? -1 : 1, an = e.cana * .5, tx = Math.sin(an) * 2.15, tz = -8.42 + Math.cos(an) * 2.15; c2.pon([[tx - .05 * sg, 2.72, tz + .03], [tx + .07 * sg, 2.64, tz], [tx + .02 * sg, 2.76, tz - .05], [tx + .10 * sg, 2.68, tz + .01], [sg * 1.2, 2.50, tz - .1], [sg * 1.92, 2.48, -6.5], [sg * 1.98, 2.56, -6.42]]); } } } },
    // el color del casco es el de su dueño, lo mires desde fuera o vayas dentro
    tinta(t) { for (const [h, geo] of cascos) h.geometry = t ? t(geo) : geo; },
    abajo(si) { dentro = si; for (const n of ['cubierta', 'vmayor', 'mayor', 'pico', 'trinquetilla', 'foque', 'palo', 'timon', 'gallardete', 'molinete']) if (p[0][n]) p[0][n].visible = !si; for (const c of esc) c.visible = !si; } };
  return O;
}
