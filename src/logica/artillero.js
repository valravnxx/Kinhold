// Kinhold 2 — el NPC que carga cañones (lógica pura). Mira cómo está el cañón y qué lleva en las manos, y dice qué hace ahora.
// No sabe nada de pasos anteriores: por eso puede seguir una carga que haya dejado otro a medias, y arreglar una mal hecha.
// lo que lleva dentro, ¿vale tal cual? devuelve lo que falta por meter, en orden, o null si hay que sacarlo todo
// acepta: vale con la pólvora que haya puesto otro; si no, tiene que llevar la que se ha mandado
export function falta(q, libras, acepta = false) {
  let n = 0; while (q[n] === 'p') n++; const r = q.slice(n), plan = ['t', 'b', 't']; if (!r.length) return n > libras ? null : [...Array(libras - n).fill('p'), ...plan];
  if (!n || !acepta && n !== libras || r.length > 3 || r.some((k, i) => k !== plan[i])) return null; return plan.slice(r.length); }
// c: el cañón; mano: lo que lleva; caja: la de pólvora que usa; orden: { libras, fuego }, la de ese cañón; h: la hora
export function ahora_(c, mano, caja, orden, h) {
  const k = mano?.k || null, libre = que => k ? { hace: 'deja' } : que, con = (que, haz) => k === que ? haz : libre({ hace: 'coge', que });
  if (k === 'caja') return { hace: caja.n ? 'suelta' : 'rellena' };
  if (!orden.libras && !(orden.fuego && !c.dentro && c.polvora)) return k ? { hace: 'deja' } : { hace: 'nada' };
  const mala = c.polvora > 0 && c.humeda(h);
  const f = c.vacio ? falta([], orden.libras) : mala ? null : falta(c.q, orden.libras, orden.acepta), hecho = !!f && !f.length && c.ata >= c.q.length;
  if (!c.dentro) { if (mala || c.vacio || orden.libras && !hecho) return libre({ hace: 'recoge' }); if (!c.cebado) return libre({ hace: 'ceba' }); return orden.fuego ? libre({ hace: 'fuego' }) : k ? { hace: 'deja' } : { hace: 'nada', listo: true }; }
  if (!f) return con('sacatrapos', { hace: 'saca' });
  if (c.vacio && c.sucio) return con('lanada', { hace: mano?.mojada ? 'limpia' : 'moja' });
  if (f[0] === 'p') { const n = f.filter(x => x === 'p').length; if (k && k !== 'saquito') return { hace: 'deja' }; const tiene = mano?.n || 0; if (tiene > n) return { hace: 'deja' }; if (tiene < n && caja.en === 'cubierta' && caja.n > 0) return { hace: 'coge', que: 'saquito' }; return tiene ? { hace: 'mete' } : { hace: 'coge', que: 'caja' }; }
  if (f.length) { const que = f[0] === 't' ? 'taco' : 'bala'; return con(que, { hace: 'mete' }); }
  if (c.ata < c.q.length) return con('atacador', { hace: 'ataca' });
  return libre({ hace: 'asoma' }); }
// a qué cañón va: sigue en el suyo mientras tenga faena y no lo tenga otro; si no, al que la tenga
export function elige(cs, suyo, tomado, ordenes, h) {
  const faena = i => !tomado(i) && ahora_(cs[i], null, { n: 1, en: 'cubierta' }, ordenes[i], h).hace !== 'nada'; if (suyo !== null && faena(suyo)) return suyo; for (let i = 0; i < cs.length; i++) if (faena(i)) return i; return null; }
// por dónde se anda en el cúter, de proa a popa y al sollado. anda: el suelo de verdad, para no elegir un punto con algo en medio
export function camino(de, a, anda) {
  const N = { e0: [0, -2.5], c1: [0, -3.15], c2: [0, -3.78], es: [0, -1.2, 'escala'], b1: [0, .30, 'sollado'], b2: [.80, .30, 'sollado'], b3: [.80, -.80, 'sollado'], b4: [.80, -2.02, 'sollado'] }, V = [['e0', 'c1'], ['c1', 'c2'], ['e0', 'es'], ['es', 'b1'], ['b1', 'b2'], ['b2', 'b3'], ['b3', 'b4']];
  for (const l of [1, -1]) { const s = l > 0 ? '+' : '-', c = [['g', .60, -4.236], ['f', .98, -4.44], ['h', 1.22, -4.85]], p = [['w', 1.2, -2.5], ['v', 1.2, -1.0], ['u', 1.2, .8], ['t', .88, 2.3], ['q', .95, 3.4], ['o', .95, 4.4], ['i', 1.12, 5.4], ['j', .9, 6.4]]; for (const [k, x, z] of [...c, ...p]) N[k + s] = [l * x, z]; for (const [b, t] of [['c2', c], ['e0', p]]) t.forEach((q, i) => V.push([i ? t[i - 1][0] + s : b, q[0] + s])); }
  const nv = p => p.nivel === 'cubierta', recto = (p, q) => { const o = { x: p.x, z: p.z, nivel: p.nivel }; for (let k = 0; k < 200; k++) { const dx = q.x - o.x, dz = q.z - o.z, d = Math.hypot(dx, dz); if (d < .06) return o.nivel === q.nivel; const u = Math.min(.06, d) / d, w = anda(o, dx * u, dz * u); if (Math.hypot(w.x - o.x, w.z - o.z) < .012) return false; Object.assign(o, w); } return false; };
  const P = k => ({ x: N[k][0], z: N[k][1], nivel: N[k][2] || 'cubierta' }), cerca = (p, ida) => Object.keys(N).map(k => ({ k, p: P(k) })).filter(q => nv(q.p) === nv(p) && (q.k !== 'es' || p.nivel === 'escala')).map(q => ({ ...q, d: Math.hypot(q.p.x - p.x, q.p.z - p.z) })).sort((x, y) => x.d - y.d).slice(0, 6).find(q => ida ? recto(p, q.p) : recto(q.p, p))?.k;
  if (de.nivel === a.nivel && Math.hypot(de.x - a.x, de.z - a.z) < 1.2 && recto(de, a)) return [{ x: a.x, z: a.z, nivel: a.nivel }];
  const A = cerca(de, true) || (de.nivel === 'escala' ? 'es' : null), Z = cerca(a, false); if (!A || !Z) return null; const de_ = { [A]: null }, cola = [A]; while (cola.length) { const k = cola.shift(); if (k === Z) break; for (const [u, v] of V) { const o = u === k ? v : v === k ? u : null; if (o && !(o in de_)) { de_[o] = k; cola.push(o); } } }
  const r = []; for (let k = Z; k !== null; k = de_[k]) r.unshift(P(k)); return [...r, { x: a.x, z: a.z, nivel: a.nivel }]; }
