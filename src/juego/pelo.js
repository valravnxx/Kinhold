// Caída del pelo largo: cada cadena cuelga de la cabeza, se balancea y resbala sobre la espalda (puntos de la camisa que siguen al esqueleto).
// const c=caida(THREE,malla,cadenas,bulto,esqueleto,modelo); en cada imagen, después de mover el esqueleto: c.paso(dt). c.asienta() para una pose fija.
export function caida(T, m, cadenas, bulto, esq, modelo) {
  const V = (a = [0, 0, 0]) => new T.Vector3(...a), cab = esq.bones[esq.bones.findIndex(b => b.name === 'Head')], iC = esq.bones.indexOf(cab), inv0 = esq.boneInverses[iC], base = esq.bones.length;
  const nB = bulto.p.length, bp = bulto.p.map(V), bn = bulto.n.map(V), P = bp.map(() => V()), Nn = bp.map(() => V()), A = new T.Matrix4(), B = new T.Matrix4(), v = V(), w = V(), q = new T.Quaternion(), q2 = new T.Quaternion(), qC = new T.Quaternion(), M0 = new T.Matrix4(), qm = new T.Quaternion(), HI = new T.Matrix4(), es = V(), po = V(), mi = V(), m0 = V();
  let k = base; const C = cadenas.map(c => { const p = c.p.map(V), H = p.slice(1).map(() => m.skeleton.bones[k++]); return { p, H, r: c.r, duro: c.duro, l: p.slice(1).map((x, i) => x.distanceTo(p[i])), x: p.map(() => V()), a: p.map(() => V()), Q: H.map(() => new T.Quaternion()) }; });
  let nuevo = true, resto = 0; const raiz = V(), raiz0 = V();
  const bulta = () => { for (let i = 0; i < nB; i++) { P[i].set(0, 0, 0); Nn[i].set(0, 0, 0); for (let j = 0; j < 4; j++) { const u = bulto.w[i][j]; if (!u) continue; B.multiplyMatrices(esq.bones[bulto.j[i][j]].matrixWorld, esq.boneInverses[bulto.j[i][j]]); P[i].addScaledVector(v.copy(bp[i]).applyMatrix4(B), u); Nn[i].addScaledVector(v.copy(bn[i]).transformDirection(B), u); } Nn[i].normalize(); } };
  const choca = (x, r) => { let d1 = 1e9, d2 = 1e9, d3 = 1e9, a = 0, b = 0, c = 0; for (let i = 0; i < nB; i++) { const d = x.distanceToSquared(P[i]); if (d < d1) { d3 = d2; c = b; d2 = d1; b = a; d1 = d; a = i; } else if (d < d2) { d3 = d2; c = b; d2 = d; b = i; } else if (d < d3) { d3 = d; c = i; } } if (d1 > .012) return false; const w1 = 1 / (d1 + 1e-5), w2 = 1 / (d2 + 1e-5), w3 = 1 / (d3 + 1e-5), s = w1 + w2 + w3; v.set(0, 0, 0).addScaledVector(P[a], w1 / s).addScaledVector(P[b], w2 / s).addScaledVector(P[c], w3 / s); w.set(0, 0, 0).addScaledVector(Nn[a], w1 / s).addScaledVector(Nn[b], w2 / s).addScaledVector(Nn[c], w3 / s).normalize(); const h = po.copy(x).sub(v).dot(w); if (h < r) { x.addScaledVector(w, Math.min(r - h, .05)); return true; } return false; };
  // en reposo nada empuja: cada punto choca, como mucho, a la distancia que ya tenía
  { for (let i = 0; i < nB; i++) { P[i].copy(bp[i]); Nn[i].copy(bn[i]); } for (const c of C) c.R = c.p.map(p => { const r = c.r + 0; let h = 1; const y = v.copy(p).clone(); for (let t = 0; t < 12; t++) { const g = r * (1 - t / 6); const z = y.clone(); if (!choca(z, g)) { h = g; break; } h = g; } return Math.max(.008, Math.min(r, h)); }); }
  const cuadro = (dt, roza) => { M0.multiplyMatrices(cab.matrixWorld, inv0); M0.decompose(po, qC, es); bulta();
    for (const c of C) { c.x[0].copy(c.p[0]).applyMatrix4(M0); if (nuevo) for (let i = 1; i < c.x.length; i++) { c.x[i].copy(c.p[i]).applyMatrix4(M0); c.a[i].copy(c.x[i]); }
      q.copy(qC); for (let i = 1; i < c.x.length; i++) { const x = c.x[i], a = c.a[i], L = c.l[i - 1] * es.x; v.copy(x).sub(a).multiplyScalar(roza); a.copy(x); x.add(v); x.y -= 9.8 * dt * dt;
        const f = w.copy(c.p[i]).sub(c.p[i - 1]).applyQuaternion(q); x.lerp(v.copy(c.x[i - 1]).add(f.multiplyScalar(es.x)), c.duro);
        const largo = () => { v.copy(x).sub(c.x[i - 1]); x.copy(c.x[i - 1]).addScaledVector(v, L / Math.max(v.length(), 1e-5)); };
        for (let n = 0; n < 3; n++) { largo(); if (choca(x, c.R[i] * es.x)) a.lerp(x, .25); largo();
          // también a mitad de tramo: un pliegue del cuello no puede asomar entre dos puntos
          for (const u of [.33, .66]) { mi.copy(c.x[i - 1]).lerp(x, u); m0.copy(mi); if (choca(mi, c.R[i] * .9 * es.x)) x.addScaledVector(mi.sub(m0), .8 / u); } }
        largo();   // el pelo no se estira nunca
        q2.setFromUnitVectors(w.copy(c.p[i]).sub(c.p[i - 1]).applyQuaternion(q).normalize(), v.copy(x).sub(c.x[i - 1]).normalize()); q.premultiply(q2); c.Q[i - 1].copy(q); } } nuevo = false; };
  const pone = () => { HI.copy(cab.matrixWorld).invert(); for (const c of C) c.H.forEach((h, i) => { // el hueso guarda la orientación de la cabeza en reposo
      A.compose(c.x[i], c.Q[i], es); B.makeTranslation(-c.p[i].x, -c.p[i].y, -c.p[i].z); A.multiply(B).multiply(h.userData.repo).premultiply(HI); A.decompose(h.position, h.quaternion, h.scale); h.updateMatrixWorld(true); }); };
  for (const c of C) c.H.forEach(h => { h.userData.repo = m.skeleton.boneInverses[m.skeleton.bones.indexOf(h)].clone().invert(); });
  const D = new T.Matrix4(); return {
    // el suelo que se mueve (un barco): el pelo viaja con él, y solo nota lo que se mueve la persona por encima
    lleva(de, a) { D.copy(de).invert().premultiply(a); for (const c of C) for (let i = 0; i < c.x.length; i++) { c.x[i].applyMatrix4(D); c.a[i].applyMatrix4(D); } raiz0.applyMatrix4(D); }, nuevo() { nuevo = true; },
    paso(dt) { modelo.updateMatrixWorld(true); raiz.setFromMatrixPosition(cab.matrixWorld); if (raiz.distanceTo(raiz0) > .8) nuevo = true; raiz0.copy(raiz); resto = Math.min(resto + dt, .067); if (nuevo) resto = Math.max(resto, 1 / 60 + 1e-6);   // recién puesto o recién movido: se coloca ya, sin esperar al siguiente paso
      let n = 0; while (resto >= 1 / 60) { cuadro(1 / 60, .90); resto -= 1 / 60; n++; } if (nuevo) { cuadro(1 / 60, .90); n = 1; } if (!n) { M0.multiplyMatrices(cab.matrixWorld, inv0); M0.decompose(po, qC, es); for (const c of C) c.x[0].copy(c.p[0]).applyMatrix4(M0); } pone(); },
    asienta() { modelo.updateMatrixWorld(true); nuevo = true; for (let i = 0; i < 90; i++) cuadro(1 / 60, .80); pone(); } };
}
