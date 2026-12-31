// Kinhold 2.0 — la portada: la hora, el viaje, el idioma y la solicitud de acceso a la beta.
(() => {
const SERVIDOR = window.SERVIDOR || 'wss://juego.playkinhold.com', BASE = window.BASE || 'portada/';
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const lee = k => { try { return localStorage.getItem(k); } catch { return null; } }, pon = (k, v) => { try { localStorage.setItem(k, v); } catch {} };

// ---- idioma: el español está en la página; aquí, el inglés
const EN = {
  salto: 'Skip to the access request', cerrada: 'Closed beta', n1: 'The voyage', n2: 'The ships', n3: 'The town', n4: 'What’s in', pedir: 'Request access', secciones: 'Sections', pie: 'Footer', flota: 'The ships',
  sub: 'Open sea', que: 'An online sailing game set around 1710, played in your browser. Sign on, do your share of the work and get paid when you make port.', cerrada2: 'We’re in closed beta.', soloinv: 'You need an invitation to get in.', pedir2: 'Request beta access', jugar: 'Play',
  legenda: 'Change the hour', alba: 'Dawn', dia: 'Day', tarde: 'Dusk', noche: 'Night',
  i1: 'The ship is really sailing, and you’re walking its deck.', i2: 'You climb down from the deck to the hold with no loading screens, and the ship never stops moving. The sails you see in the distance are ships bound for somewhere, and everyone at sea sees the same wave at the same moment.',
  at: 'The sloop crossing a storm',
  v0: 'A voyage, from dock to dock', p1: 'You sign up at the job board', p1b: 'Every dock has a job board listing departures. A ship sails every ten minutes, whether anyone has signed up or not: pick one, sign up and wait for it to tie up.', p2: 'You load the cargo', p2b: 'Barrels, crates, sacks and bales go from the warehouse to the hold, one by one and by hand. On your first trip Anselmo shows you the way and carries half.', p3: 'You hoist the sail and tie it off', p3b: 'You decide how many turns the rope gets. One holds in a calm; a storm needs three, and if you come up short the sail comes down.', p4: 'You cross', p4b: 'One at the tiller, one at the pump and one making sure the cargo stays put. If there are only a few of you, the ship’s crew does the rest.', p5: 'You throw the line, unload and get paid', p5b: 'Every job has its pay in reales, and it goes to whoever did it. Then it’s back to the board, or off to gamble it away in the tavern.',
  av1: 'The job board outside the harbour office', av2: 'A docker carrying cargo along the quay', av3: 'A sailor hauling on the rope to raise the sail', av4: 'The deck at sea, seen from the stern', av5: 'The ship tied up in port at night',
  b0: 'Four ships, four crews', b01: 'Seen from the same distance. In the beta you sail on all four, and each has its own skipper.', b1: 'The cutter', b1b: 'One mast, and six pieces of cargo at most. This one is La Golondrina, and Mateo runs it.', b2: 'The sloop', b2b: 'Six guns, silent for now, with crew quarters and a cabin below deck. Doña Brígida commands the Santa Inés.', b3: 'The storeship', b3b: 'Three masts and the biggest hold: eight pieces of cargo on two levels, a galley and a capstan. This one is La Tramontana, under Efraín.', b4: 'The brig', b4b: 'Two masts and eight pieces of cargo. This one is El Cormorán, under Tadeo: you climb the shrouds and furl the mainsail from up on the yard.',
  ab1: 'The single-masted cutter under full sail', ab2: 'The sloop, single-masted with a larger hull', ab3: 'The three-masted storeship', ab4: 'The two-masted brig',
  mv1: 'Previous', mv2: 'Next',
  u1: 'Puerto Aldaba', u2: 'A fishing town of eighteen buildings, and you can walk into every one: step through the door and the roof lifts away to show you the room. The townsfolk have their routines, and everyone there sees the same ones.', u3: 'The tavern at night', u4: 'The square at dusk', ap1: 'Puerto Aldaba seen from the water at dusk', ap2: 'Inside the tavern at night', ap3: 'The harbour square at dusk',
  e0: 'What’s in and what’s missing', e01: 'This is a beta: you’ll run into bugs, stutters and half-finished things. What you tell us helps fix them.', e1: 'You can already', s1: 'Sail between Puerto Aldaba and Cala Garza, with other people or on your own', s2: 'Work on board: cargo, ropes, knots, tiller, pump and anchor', s3: 'Walk around Puerto Aldaba, with its houses, tavern and warehouse', s4: 'Make your own sailor: body, skin, hair and beard', s5: 'Sail in a calm, a breeze or a storm', s6: 'Play on a computer or a phone, in English or Spanish', e2: 'Not yet', f1: 'Owning a ship', f2: 'Combat, which will be real-time with people loading the guns', f3: 'Piracy, and someone to hunt the pirates', f4: 'Buying things with what you earn: for now, reales are only good for betting', f5: 'The rest of the map: an invented Caribbean with more towns, and islands to settle',
  q0: 'Ask for a place on board', q1: 'The beta is closed: you need an invitation to get in. Leave us your details and, if there’s a place, we’ll email you one.', q2: 'Invitations are sent by hand, so there’s no fixed date.', q3: 'I have an invitation: go to the game', c1: 'Name or nickname', c2: 'Email', c3: 'Where will you play?', c3a: 'Computer', c3b: 'Phone', c3c: 'Both', c4: 'Who with?', c4a: 'On my own', c4b: 'With someone', c5: 'Anything you’d like to tell us (optional)', c6: 'I agree to these details being kept to run the beta.', c7: 'What is kept and how to delete it', h1: 'Request sent', h2: 'Join the Discord in the meantime',
  z1: 'The form isn’t open yet', z2: 'In the meantime, ask for a place on the game’s Discord.', z3: 'Ask on Discord',
  d0: 'Questions', d1: 'What do I need to play?', d1b: 'An up-to-date browser, on a computer or a phone. There’s nothing to install.', d2: 'Can I play alone?', d2b: 'Yes. Ships have their own crew, who do whatever you don’t.', d3: 'Does the beta cost anything?', d3b: 'No.', d4: 'Who makes it?', d4b: 'Valravn X Games: valravnx, an independent creator who designs and directs the game with the help of AI.', d5: 'What about the medieval Kinhold?', d5b: 'It’s archived. Kinhold 2.0 is a new game, with a different era and a different world.',
  f6: 'More clothes: you start out in rags',
  s8: 'Climb to the top of any of the ships and look out from there',
  s7: 'Bet your reales at dice in the tavern, against the locals or another player',
  der: 'All rights reserved.', capt: 'Every image is taken from the game.', priv: 'Privacy', parar: 'Pause the video', seguir: 'Play the video',
  'm-vacio': 'Write your email.', 'm-nombre': 'Write a name of at least two letters.', 'm-correo': 'That email doesn’t look complete. It should be like name@site.com.', 'm-donde': 'Choose where you’ll play.', 'm-con': 'Choose one of the two.', 'm-acepta': 'Without this box ticked we can’t keep your request.',
  enviando: 'Sending…', 'x-red': 'The server didn’t answer. What you wrote is still here: try again in a few minutes, or ask on Discord.', 'x-espera': 'Several requests have been sent from your connection. Try again in an hour.', 'x-llena': 'We’re not taking more requests right now. Ask on Discord.', listo: (n, c) => `You’re on the list, ${n}. If there’s a place, the invitation will reach you at ${c}.`,
};
const ES = {
  parar: 'Parar el vídeo', seguir: 'Seguir el vídeo',
  'm-vacio': 'Escribe tu correo.', 'm-nombre': 'Escribe un nombre de dos letras o más.', 'm-correo': 'Ese correo no parece completo. Tiene que ser como nombre@sitio.com.', 'm-donde': 'Elige dónde vas a jugar.', 'm-con': 'Elige una de las dos.', 'm-acepta': 'Sin marcar esta casilla no podemos guardar tu solicitud.',
  enviando: 'Enviando…', 'x-red': 'El servidor no ha contestado. Lo que has escrito sigue aquí: prueba otra vez en unos minutos o pídelo en el Discord.', 'x-espera': 'Desde tu conexión ya se han mandado varias solicitudes. Prueba dentro de una hora.', 'x-llena': 'Ahora mismo no se admiten más solicitudes. Pregunta en el Discord.', listo: (n, c) => `Ya estás en la lista, ${n}. Si hay plaza, la invitación te llegará a ${c}.`,
};
for (const e of $$('[data-t]')) ES[e.dataset.t] ??= e.textContent;
for (const e of $$('[data-ta]')) ES[e.dataset.ta] ??= e.getAttribute('aria-label');
for (const e of $$('[data-taa]')) ES[e.dataset.taa] ??= e.alt;
let idioma = 'es', vuelve = []; const t = k => (idioma === 'en' ? EN : ES)[k];
function habla(l) {
  idioma = l; document.documentElement.lang = l;
  for (const e of $$('[data-t]')) e.textContent = t(e.dataset.t);
  for (const e of $$('[data-ta]')) e.setAttribute('aria-label', t(e.dataset.ta));
  for (const e of $$('[data-taa]')) e.alt = t(e.dataset.taa);
  for (const f of vuelve) f();
  const b = $('#idioma'); b.textContent = l === 'en' ? 'Español' : 'English'; b.lang = l === 'en' ? 'es' : 'en';
}
$('#idioma').onclick = () => { habla(idioma === 'en' ? 'es' : 'en'); pon('idioma', idioma); };

// ---- la hora: se entra con la de quien mira. Los cuatro vídeos son el mismo momento, así que al cambiar siguen a la par
const estrecha = matchMedia('(max-width:960px)'), quieto = matchMedia('(prefers-reduced-motion:reduce)').matches || !!navigator.connection?.saveData;
const capas = Object.fromEntries($$('.capa').map(c => [c.dataset.de, c])); let hora = null, parado = quieto, aLaVista = true;
const src = n => window.INCRUSTADO?.[n] || BASE + n;
function monta(h) {
  const c = capas[h], modo = estrecha.matches ? 'movil' : 'ancha'; if (c.dataset.modo === modo) return; c.dataset.modo = modo; c.replaceChildren();
  const i = new Image(); i.alt = ''; i.src = src(modo === 'movil' ? `movil_${h}.webp` : `hora_${h}.webp`); c.append(i);
  if (!quieto) { const v = document.createElement('video'); Object.assign(v, { muted: true, loop: true, playsInline: true, preload: 'auto' }); v.setAttribute('aria-hidden', 'true'); v.style.opacity = 0; v.src = src(modo === 'movil' ? `movil_${h}.mp4` : `hora_${h}.mp4`); v.addEventListener('canplay', () => { v.style.opacity = 1; v.dataset.ok = 1; mueve(); }, { once: true }); c.append(v); }
}
function mueve() {
  const v = capas[hora]?.querySelector('video'); $('#pausa').hidden = !v?.dataset.ok;
  for (const [h, c] of Object.entries(capas)) { const q = c.querySelector('video'); if (!q) continue; if (h === hora && !parado && aLaVista && !document.hidden) q.play().catch(() => {}); else if (h !== hora) setTimeout(() => { if (h !== hora) q.pause(); }, 1200); else q.pause(); }
}
function ponHora(h) {
  const antes = capas[hora]?.querySelector('video'); hora = h; monta(h); const v = capas[h].querySelector('video');
  if (antes && v && antes !== v) { const pon = () => { v.currentTime = antes.currentTime; }; v.readyState ? pon() : v.addEventListener('loadedmetadata', pon, { once: true }); }
  for (const [k, c] of Object.entries(capas)) c.classList.toggle('ve', k === h); document.body.dataset.hora = h; $(`#horas input[value=${h}]`).checked = true; mueve();
}
$('#horas').onchange = e => ponHora(e.target.value);
$('#pausa').onclick = () => { parado = !parado; $('#pausa').dataset.t = parado ? 'seguir' : 'parar'; $('#pausa').textContent = t($('#pausa').dataset.t); mueve(); };
const H = new Date().getHours(); ponHora(H >= 5 && H < 9 ? 'alba' : H >= 9 && H < 17 ? 'dia' : H >= 17 && H < 21 ? 'tarde' : 'noche');
estrecha.addEventListener('change', () => ponHora(hora)); document.addEventListener('visibilitychange', mueve);
new IntersectionObserver(([e]) => { aLaVista = e.isIntersecting; mueve(); }).observe($('.portada'));
addEventListener('scroll', () => $('.barra').classList.toggle('fija', scrollY > 40), { passive: true }); $('.barra').classList.toggle('fija', scrollY > 40);

// ---- el viaje: la imagen es la del paso que se está leyendo
const paso = n => { for (const e of $$('.vista img,.pasos li')) e.classList.toggle('ve', e.dataset.paso === n); }; paso('1');
{ const o = new IntersectionObserver(l => { for (const e of l) if (e.isIntersecting) paso(e.target.dataset.paso); }, { rootMargin: '-48% 0px -48% 0px' }); for (const e of $$('.pasos li')) o.observe(e); }

// ---- la flota, de lado
{ const q = $('.flota'), a = $('#atras'), b = $('#adelante'), ve = () => { a.disabled = q.scrollLeft < 4; b.disabled = q.scrollLeft + q.clientWidth > q.scrollWidth - 4; a.parentElement.hidden = q.scrollWidth <= q.clientWidth + 4; }; const va = d => q.scrollBy({ left: d * q.clientWidth * .6, behavior: quieto ? 'auto' : 'smooth' }); a.onclick = () => va(-1); b.onclick = () => va(1); q.addEventListener('scroll', ve, { passive: true }); new ResizeObserver(ve).observe(q); ve(); }

// ---- la solicitud: va por el WebSocket del juego (servidor/solicitudes.mjs)
function manda(m, espera = 9000) {
  return new Promise((ok, no) => {
    const ws = new WebSocket(SERVIDOR), plazo = setTimeout(() => { ws.close(); no(); }, espera);
    ws.onopen = () => ws.send(JSON.stringify(m)); ws.onerror = () => { clearTimeout(plazo); no(); }; ws.onclose = () => { clearTimeout(plazo); no(); };
    ws.onmessage = e => { let r; try { r = JSON.parse(e.data); } catch { return; } if (r.tipo !== 'solicitud') return; clearTimeout(plazo); ok(r); ws.close(); };
  });
}
const f = $('#solicitud'), malos = new Set(), CAMPOS = ['nombre', 'correo', 'donde', 'con', 'acepta'];
const valor = () => { const d = new FormData(f); return { tipo: 'solicitud', nombre: (d.get('nombre') || '').trim(), correo: (d.get('correo') || '').trim(), donde: d.get('donde'), con: d.get('con'), nota: d.get('nota') || '', acepta: $('#acepta').checked, idioma }; };
const bien = { nombre: v => v.nombre.length >= 2, correo: v => /^[^\s@<>(),;:"\\]+@[^\s@<>(),;:"\\]+\.[^\s@<>(),;:"\\.]{2,}$/.test(v.correo), donde: v => !!v.donde, con: v => !!v.con, acepta: v => v.acepta };
function senala() { for (const c of CAMPOS) { const p = $('#m-' + c), mal = malos.has(c); p.hidden = !mal; p.textContent = mal ? t(c === 'correo' && !valor().correo ? 'm-vacio' : 'm-' + c) : ''; for (const i of f.querySelectorAll(`input[name=${c}]`)) mal ? i.setAttribute('aria-invalid', 'true') : i.removeAttribute('aria-invalid'); } }
let motivo = '', enviada = null; const avisa = m => { motivo = m; $('#aviso').textContent = m ? t(m) : ''; };
f.addEventListener('input', e => { const c = e.target.name; if (malos.has(c) && bien[c](valor())) { malos.delete(c); senala(); } if (motivo) avisa(''); });
const mira = () => { malos.clear(); const v = valor(); for (const c of CAMPOS) if (!bien[c](v)) malos.add(c); senala(); if (malos.size) f.querySelector(`[name=${CAMPOS.find(c => malos.has(c))}]`).focus(); return malos.size ? null : v; };
const acaba = () => { if (enviada) $('#hecho-t').textContent = t('listo')(enviada.nombre, enviada.correo); };
f.addEventListener('submit', async e => {
  e.preventDefault(); avisa(''); const v = mira(), b = $('#enviar'); if (!v || b.disabled) return; if (f.elements.web.value) { enviada = v; f.hidden = true; $('#hecho').hidden = false; return acaba(); }
  b.disabled = true; b.dataset.t = 'enviando'; b.textContent = t('enviando');
  try {
    const r = await manda(v);
    if (r.ok) { enviada = v; acaba(); f.hidden = true; $('#hecho').hidden = false; $('#hecho').focus({ preventScroll: true }); $('.hoja').scrollIntoView({ block: 'start' }); }
    else if (r.motivo === 'falta' && bien[r.campo]) { malos.add(r.campo); senala(); f.querySelector(`[name=${r.campo}]`).focus(); }
    else avisa(['espera', 'llena'].includes(r.motivo) ? 'x-' + r.motivo : 'x-red');
  } catch { avisa('x-red'); }
  b.disabled = false; b.dataset.t = 'pedir2'; b.textContent = t('pedir2');
});
// al acercarse se pregunta al servidor si ya recoge solicitudes (contesta que faltan datos). Si calla, se manda al Discord; se abre solo en cuanto conteste
{ const o = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; o.disconnect(); manda({ tipo: 'solicitud' }, 6000).catch(() => { const v = valor(); if (v.nombre || v.correo || v.nota || enviada) return; f.hidden = true; $('#cerrado').hidden = false; const q = $('[data-t=q1]'); q.dataset.t = 'soloinv'; q.textContent = t('soloinv'); $('[data-t=q2]').hidden = true; }); }, { rootMargin: '1500px 0px' }); o.observe(f); }
vuelve = [senala, () => avisa(motivo), acaba];

const l = lee('idioma'); habla(l === 'en' || l === 'es' ? l : /^(es|ca|gl|eu)/.test(navigator.language) ? 'es' : 'en');
window.PORTADA = { ES, EN, habla };
})();
