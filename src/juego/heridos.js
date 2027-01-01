// Kinhold 2 — los heridos, entre dos: quién levanta a quién, en qué segundo va cada uno y que las manos se encuentren.
// Los movimientos son los de rec/movimientos.json: derriba_c (caer), tendido, alza (levantarse) y ayuda (quien levanta); «_e», en espejo, para quien ayuda por la derecha del herido.
// El servidor solo dice quién está herido y quién se agacha a su lado (logica/dano.js): aquí no se decide nada, solo se ve.
import * as THREE from 'three';
export const ADEL = .70, SUBE_T = 4.3, TODO = ADEL + SUBE_T;   // lo que el que ayuda tarda en arrodillarse; lo que tarda el herido en ponerse en pie (los de heridos.py)
export const RITMO = 1.12, LARGO_SOLO = 3.4;
const sua = x => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); }, lim = (x, a, b) => Math.max(a, Math.min(b, x));
const ESPALDA = t => { const a = sua((t - .5) / .9), b = sua((t - 2.1) / .5); return [.075 - .19 * a + .065 * b, .465 - .03 * a + .03 * b, -.162 - .008 * a]; };   // por la espalda, en las medidas del cuerpo en reposo: primero por debajo del hombro; al incorporarlo, hasta el otro costado (lo mismo que en heridos.py)
const a = new THREE.Vector3(), b = new THREE.Vector3(), c = new THREE.Vector3();
// gente: [{ id, v, her, anim, marco, nivel, x, z, giro, vel }], todos en las medidas de su marco
export function crearHeridos() {
  const P = new Map();
  return { P,
    paso(dt, gente) {
      const G = new Map(gente.map(q => [q.id, q])), ocupa = new Set(); for (const p of P.values()) if (p.h) ocupa.add(p.h);
      for (const q of gente) { const v = q.v; let p = P.get(q.id); if (p && p.v !== v) { P.delete(q.id); p = null; }
        if (q.her === 2) { v.yace(true); let h = p?.h ? G.get(p.h) : null; if (h && (h.anim !== 'agachado' || h.marco !== q.marco || Math.hypot(h.x - q.x, h.z - q.z) > 1.35)) h = null;
          if (!h) { let m = 1.25; for (const k of gente) { if (k === q || k.her === 2 || k.anim !== 'agachado' || k.marco !== q.marco || k.nivel !== q.nivel || (ocupa.has(k.id) && p?.h !== k.id)) continue; const l = Math.hypot(k.x - q.x, k.z - q.z); if (l < m) { m = l; h = k; } } }
          if (h && v.tumbado) { if (!p) P.set(q.id, p = { v, u: 0 }); if (p.h !== h.id) { if (p.u <= ADEL || !p.lado) p.lado = (h.x - q.x) * Math.cos(q.giro) - (h.z - q.z) * Math.sin(q.giro) >= 0 ? 1 : -1; p.h = h.id; ocupa.add(h.id); } p.u = Math.min(TODO - .9, p.u + dt * RITMO); }
          else if (p) { p.h = null; p.u -= dt * 1.5; if (p.u <= 0) { P.delete(q.id); p = null; } } if (p) p.fin = 0; }
        else if (q.her === 1 && v.enElSuelo) { if (!p) P.set(q.id, p = { v, u: ADEL, h: null, lado: 1, solo: 1 }); if (!p.fin) { p.fin = 1; p.r = p.solo ? SUBE_T / LARGO_SOLO : lim((TODO - p.u) / 1.45, .9, 1.75); } p.u += dt * p.r; if (p.u >= TODO) { v.yace(false); P.delete(q.id); p = null; } }
        else { if (v.enElSuelo) v.yace(false); if (p) P.delete(q.id); p = null; }
        v.sube = p && p.u > ADEL ? { s: p.u - ADEL, lado: p.lado } : null; }
      for (const q of gente) q.v.ayuda = null;
      for (const p of P.values()) { const h = p.h && G.get(p.h); if (!h) continue; if (p.fin && (h.vel > .4 || h.her === 2)) { p.h = null; continue; } h.v.ayuda = { s: p.u, lado: p.lado }; } },
    // después de mover a todos: las manos, a su sitio exacto
    manos(gente) { if (!P.size) return; const G = new Map(gente.map(q => [q.id, q])); for (const [id, p] of P) { const q = G.get(id), h = p.h && G.get(p.h); if (!q || !h || !q.v.grupo.visible || !h.v.grupo.visible) continue; const V = q.v, H = h.v, u = p.u, t = u - ADEL, e = p.lado > 0 ? 1 : -1, kd = e > 0 ? 'd' : 'i', ki = e > 0 ? 'i' : 'd', /* el ajuste solo manda mientras la mano está puesta; al llegar y al soltar, el brazo va como está grabado */ wr = sua((u - .60) / .25) * (1 - sua((u - TODO + 1.10) / .20)), wl = sua((u - .62) / .23) * (1 - sua((t - 2.90) / .25));
        const E_ = ESPALDA(t); if (wr > .01) H.alcanza(kd, V.enCuerpo('Spine', E_[0] * e, E_[1], E_[2], a), wr);
        // y por el brazo, encima del codo: por delante, con los dedos hacia dentro
        if (wl > .01) { const l = e > 0 ? 'Left' : 'Right'; V.huesos[l + 'Arm'].getWorldPosition(a); V.huesos[l + 'ForeArm'].getWorldPosition(b); c.subVectors(b, a).normalize(); a.lerp(b, .66); H.huesos[l + 'Arm'].getWorldPosition(b).sub(a); b.addScaledVector(c, -b.dot(c)).normalize(); const ej_ = c.clone(); c.cross(b).normalize().multiplyScalar(e); const sb = Math.sin(Math.PI * lim((t - 1.95) / .85, 0, 1)) ** 2; /* y al rodearlo por detrás, lo mismo; al soltar, primero se separa hacia fuera: así no cruza la manga */ a.addScaledVector(c, (.050 + .13 * sua((t - 2.80) / .28) + .13 * sb + .08 * Math.sin(Math.PI * lim((t + .25) / .75, 0, 1)) ** 2) * V.escala).addScaledVector(b, .012).addScaledVector(ej_, .05 * sb * V.escala); H.alcanza(ki, a, wl); } } } };
}
