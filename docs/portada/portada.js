// Kinhold 2.0 — la portada: la hora, la carta viva, los oficios, los barcos, el idioma y la solicitud de acceso a la beta.
(() => {
const SERVIDOR = window.SERVIDOR || 'wss://juego.playkinhold.com', BASE = window.BASE || 'portada/';
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const lee = k => { try { return localStorage.getItem(k); } catch { return null; } }, pon = (k, v) => { try { localStorage.setItem(k, v); } catch {} };

// ---- idioma: el español está en la página; aquí, el inglés
const EN = {
  salto: 'Skip to the access request', cerrada: 'Closed beta', n1: 'The chart', n2: 'The trades', n3: 'The ships', n4: 'What’s in', pedir: 'Request access', secciones: 'Sections', pie: 'Footer',
  sub: 'Open sea', que: 'An online world of ships and trades, set in an invented Caribbean in 1710. You start as a ship’s boy on someone else’s ship; where you end up is your call.', que2: ' With a ship of your own, a house ashore or a bad name.', cerrada2: 'We’re in closed beta.', soloinv: 'You need an invitation to get in.', pedir2: 'Request beta access', jugar: 'Play',
  legenda: 'Change the hour', alba: 'Dawn', dia: 'Day', tarde: 'Dusk', noche: 'Night',
  e_s: 'In the game', e_c: 'Being built', e_m: 'Later on',
  ca0: 'Ships leave on time, with or without you', ca1: 'There are fourteen, each with its own skipper and route, and the chart shows where each one should be right now. Pick a port and see what’s leaving.', c_al: 'Chart of the archipelago, with the ships where they are now', c_vi: 'Which part of the chart is shown', c_ce: 'What you can sail today', c_le: 'The whole archipelago',
  o0: 'How will you make a living?',
  o_marinero: 'Sailor', o_marinerot: 'You sign up for a departure at the dock’s job board and work on someone else’s ship. You load, hoist, tie off, take the tiller, work the pump. Every job is paid to whoever did it.', o_marinero0: 'Going with more people pays better than going alone', o_marinero1: 'Rising from ship’s boy to skipper, with new jobs opening along the way', o_marinero2: 'Contracts for scrubbing ships, if you’d rather not sail', o_marineroa: 'A sailor hauling on the rope to raise the sail',
  o_pescador: 'Fisher', o_pescadort: 'You go out with the net on board, shoot it at the fishing ground and wait, drifting. Then it’s hauled in by hand, and every fish has to be worked out of the mesh.', o_pescador0: 'Fishing trips out of Puerto Aldaba and Cala Garza', o_pescador1: 'Mending the net, salting the catch and selling it back in port', o_pescadora: 'A sailor hauling in the net, with two fish in the mesh',
  o_ribera: 'Shipwright', o_riberat: 'Ships are built on the slipway, piece by piece: you shape the rib with an adze, bend the plank over heat and caulk the seams with oakum and pitch.', o_ribera0: 'All three jobs, at the El Carenero shipyard', o_ribera1: 'Building a ship another player has ordered, as a group', o_riberaa: 'The ribs of a sloop on the slipway at El Carenero',
  o_marina: 'Gunner', o_marinat: 'Guns will be loaded by hand: powder, ball, rammer and match. When the captain brings the side to bear, you’ll do the aiming.', o_marina0: 'Your own sabre, training duels and drill with the Navy', o_marina1: 'Real-time gun battles, with leaks and wounded', o_marina2: 'Going on campaign aboard Navy ships', o_marinaa: 'The frigate’s deck, with its guns along both sides',
  o_mercante: 'Merchant', o_mercantet: 'With your own ship, you’ll choose the freight. Take guns out and you’ll gain hold space; leave them in and you’ll sleep better. Every island will be short of something different.', o_mercante0: 'A ship of your own, armed and painted your way', o_mercante1: 'Prices that move with what arrives and what’s missing', o_mercantea: 'The storeship sailing loaded at dusk',
  o_pirata: 'Pirate', o_piratat: 'Every sail you see in the distance is carrying somebody’s cargo. You’ll be able to go after it, and others will be able to come after you.', o_pirata0: 'Combat between two ships', o_pirata1: 'Boarding, surrender and sharing out the loot', o_pirata2: 'A pirate den, far from the king’s ports', o_pirataa: 'A cutter firing its gun at dusk',
  o_colono: 'Settler', o_colonot: 'There are 158 islands on the chart and almost all of them are empty. You’ll pick yours, put up the dock and sell whatever it yields.', o_colono1: 'Founding your settlement, alone or as a family', o_colono2: 'A house of your own in the ports', o_colonoa: 'An empty beach, with other islands on the horizon',
  b0: 'Five kinds of ship, all at the same scale', b01: 'You can walk them from hold to masthead while they sail, with no loading screens. Today you work on them; later on you’ll be able to have your own.',
  b_cuter: 'Cutter', b_cutert: 'The smallest, and the one that gets in anywhere. A skipper and two hands are enough to run it.', b_balandra: 'Sloop', b_balandrat: 'A bigger hull, with crew quarters and a cabin below. Along with the cutter, the only one that can dock at the small ports.', b_bergantin: 'Brig', b_bergantint: 'Two masts of square sails. You climb the shrouds and go out along the yard to furl them.', b_urca: 'Storeship', b_urcat: 'A cargo ship. Heavy pieces are hoisted with a tackle by several people and lowered into a two-level hold.', b_fragata: 'Frigate', b_fragatat: 'Four decks, with a surgeon, a carpenter’s shop and a powder room. Too big for the small ports: it carries a boat for going ashore.',
  b_e: 'Length', b_p: 'Masts', b_c: 'Guns', b_cc: '2, plus 4 swivels', b_g: 'Permanent crew',
  y0: 'And one day, your own', y1: 'You order it at a port and it goes up on the slipway, in plain sight and built by anyone who wants to work on it. It’s handed over bare: the rest is up to you.', y2: 'Guns or hold', y2b: 'You choose the type of gun and how many to mount. Each one you leave out makes room for more cargo.', y3: 'The captain’s cabin', y3b: 'You furnish it your way, with keepsakes from what you’ve done, models of the ships you’ve served on and one-off pieces you’ve won.', y4: 'Sunk doesn’t mean lost', y4b: 'If someone sends it to the bottom you pay for the repairs, but the ship is still yours.', y_a1: 'The frigate’s stern at night, with the cabin windows lit', y_a2: 'The captain’s cabin, with the chart on the table and a lantern',
  g0: 'Ashore, you spend your pay', g1: 'In the towns you just walk in: step through the door and the roof lifts away to show you the room. Your reales go on clothes, or on dice, against the locals or another player.', g2: 'You make your own sailor, with body, skin, hair and beard, and dress them piece by piece.', g_a1: 'Inside the tavern at night', g_a2: 'The harbour square in Puerto Aldaba at dusk',
  hh0: 'What’s in and what’s missing', hh1: 'This is a beta: you’ll run into bugs and half-finished things. We don’t give dates; each part goes in once it’s been tested.',
  h_s0: 'Five ports linked by fourteen ships that leave on time', h_s1: 'Working aboard five kinds of ship, alone or with others', h_s2: 'Whole fishing trips: shooting the net, hauling, salting and selling', h_s3: 'Shaping ribs, fitting planks and caulking at the shipyard', h_s4: 'Standing, from ship’s boy to skipper', h_s5: 'Clothes for sale, dice in the tavern and training duels', h_s6: 'Boats, swimming and the view from the masthead',
  h_c0: 'Gun battles, with damage and wounded', h_c2: 'San Telmo del Abrigo, the capital',
  h_m0: 'Your own ship: ordering, arming and furnishing it', h_m1: 'Houses, trade and prices that move', h_m2: 'Boarding, piracy and Navy campaigns', h_m3: 'The English ports and the pirate den', h_m4: 'Founding a settlement', h_m5: 'Friends, groups and families', h_m6: 'Sound and music',
  q0: 'Ask for a place on board', q1: 'The beta is closed. Create your account and tell us why you’d like to join: if there’s a place, we’ll write to you and you can play with it straight away.', q2: 'Requests are read one by one, so there’s no fixed date.', q4: 'If you had an account in the medieval Kinhold, it’s the same one: there’s nothing to request.', q3: 'I have an account: go to the game', c1: 'Username', c1a: 'This will be your name in the game.', c8: 'Password', c8a: 'Ten characters or more.', ver: 'Show', tapar: 'Hide', c9: 'How did you hear about the game?',
  k1: 'Check your email', k2: 'Six-digit code', k3: 'Confirm', k4: 'Send another code', k5: 'Change email', k6: 'Send the code here', kt: c => `We’ve sent a code to ${c}. It lasts 15 minutes. If you can’t see it, look in your spam folder.`, otro: 'We’ve sent you another code.', h1: 'Request sent', h3: 'Your account is ready', h3b: n => `You can play now, ${n}.`, c2: 'Email', c3: 'Where will you play?', c3a: 'Computer', c3b: 'Phone', c3c: 'Both', c4: 'Who with?', c4a: 'On my own', c4b: 'With someone', c5: 'Why would you like to join the beta?', c6: 'I agree to these details being kept for my account and to run the beta.', c7: 'What is kept and how to delete it', h2: 'Join the Discord in the meantime',
  z1: 'We can’t take requests right now', z2: 'In the meantime, ask for a place on the game’s Discord.', z3: 'Ask on Discord',
  d0: 'Questions', d1: 'What do I need to play?', d1b: 'An up-to-date browser, on a computer or a phone. There’s nothing to install.', d2: 'Can I play alone?', d2b: 'Yes. Ships have their own crew, who do whatever you don’t.', d3: 'Does the beta cost anything?', d3b: 'No.', d4: 'Who makes it?', d4b: 'Valravn X Games: valravnx, an independent creator who designs and directs the game with the help of AI.', d5: 'What about the medieval Kinhold?', d5b: 'It’s archived. Kinhold 2.0 is a new game, with a different era and a different world.',
  der: 'All rights reserved.', capt: 'Every image is from the game itself; some show parts still being built.', priv: 'Privacy', parar: 'Pause the video', seguir: 'Play the video',
  m_pr: (b, a) => `Next: ${b}, ${a}, in`, m_en: 'in', m_min: 'min', m_h: 'h', m_a: d => `to ${d}`, m_pez: 'fishing trip', m_obra: 'Being built. No ships call here yet.', m_ya: 'now',
  q_0: 'Eighteen buildings around a dock: tavern, harbour office, smithy, sailmaker’s and a fishermen’s quarter.', q_1: 'The fish market, the salt pans and a watchtower over the bay.', q_2: 'A small port that lives off its lime kilns.', q_3: 'Shipwrights’ country: a cutter careened on the sand and a sloop half built.', q_4: 'Cattle, a tannery and salt beef by the barrel.', q_5: 'The Spanish capital, with cobbled streets and a harbour for the big ships.',
  'm-vacio': 'Write your email.', 'm-usuario': 'Three to sixteen letters or numbers, with no spaces.', 'm-clave': 'The password needs at least ten characters.', 'm-nota': 'Tell us why, even if it’s just one line.', 'm-de': 'Tell us where you heard about it.', 'm-codigo': 'Write the six digits from the email.', 'm-correo': 'That email doesn’t look complete. It should be like name@site.com.', 'm-donde': 'Choose where you’ll play.', 'm-con': 'Choose one of the two.', 'm-acepta': 'Without this box ticked we can’t keep your request.',
  enviando: 'Sending…', 'x-red': 'The server didn’t answer. What you wrote is still here: try again in a few minutes, or ask on Discord.', 'x-espera': 'Several requests have been sent from your connection. Try again in an hour.', 'x-llena': 'We’re not taking more requests right now. Ask on Discord.', listo: (n, c) => `You’re on the list, ${n}. If there’s a place, we’ll write to you at ${c} and you’ll be able to sign in with your account.`,
};
const ES = {
  m_pr: (b, a) => `Próxima salida: ${b}, ${a}, en`, m_en: 'en', m_min: 'min', m_h: 'h', m_a: d => `a ${d}`, m_pez: 'salida de pesca', m_obra: 'En construcción. Todavía no llega ningún barco.', m_ya: 'ahora',
  q_0: 'Dieciocho edificios alrededor de un muelle: taberna, capitanía, herrería, velería y un barrio de pescadores.', q_1: 'La lonja, las salinas y una torre de vigía sobre la bahía.', q_2: 'Un puerto pequeño que vive de sus hornos de cal.', q_3: 'Tierra de carpinteros de ribera: un cúter tumbado en la arena y una balandra a medio hacer.', q_4: 'Ganado, una tenería y carne salada por barriles.', q_5: 'La capital española, con calles empedradas y puerto para los barcos grandes.',
  parar: 'Parar el vídeo', seguir: 'Seguir el vídeo',
  kt: c => `Te hemos mandado un código a ${c}. Vale 15 minutos. Si no lo ves, mira en el correo no deseado.`, otro: 'Te hemos mandado otro código.', tapar: 'Ocultar', h1: 'Solicitud enviada', h3: 'Tu cuenta está lista', h3b: n => `Ya puedes jugar, ${n}.`,
  'm-vacio': 'Escribe tu correo.', 'm-usuario': 'De tres a dieciséis letras o números, sin espacios.', 'm-clave': 'La contraseña necesita diez caracteres o más.', 'm-nota': 'Cuéntanos por qué, aunque sea una línea.', 'm-de': 'Dinos dónde lo has conocido.', 'm-codigo': 'Escribe las seis cifras del correo.', 'm-correo': 'Ese correo no parece completo. Tiene que ser como nombre@sitio.com.', 'm-donde': 'Elige dónde vas a jugar.', 'm-con': 'Elige una de las dos.', 'm-acepta': 'Sin marcar esta casilla no podemos guardar tu solicitud.',
  enviando: 'Enviando…', 'x-red': 'El servidor no ha contestado. Lo que has escrito sigue aquí: prueba otra vez en unos minutos o pídelo en el Discord.', 'x-espera': 'Desde tu conexión ya se han mandado varias solicitudes. Prueba dentro de una hora.', 'x-llena': 'Ahora mismo no se admiten más solicitudes. Pregunta en el Discord.', listo: (n, c) => `Ya estás en la lista, ${n}. Si hay plaza, te escribiremos a ${c} y podrás entrar con tu cuenta.`,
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

// ---- pestañas: se eligen con el ratón, el dedo o las flechas
function pestanas(caja, elige) {
  const l = [...caja.querySelectorAll('[role=tab]')], va = (b, foco) => { for (const q of l) { q.setAttribute('aria-selected', q === b); q.tabIndex = q === b ? 0 : -1; } if (foco) b.focus(); elige(b); };
  l.forEach((b, i) => { b.onclick = () => va(b); b.onkeydown = e => { const d = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key], n = e.key === 'Home' ? 0 : e.key === 'End' ? l.length - 1 : d ? (i + d + l.length) % l.length : -1; if (n >= 0) { e.preventDefault(); va(l[n], 1); } }; });
}
pestanas($('.lista'), b => { for (const i of $$('.fotos img')) i.classList.toggle('ve', i.dataset.o === b.dataset.o); for (const p of $$('.paneles>div')) p.hidden = p.id !== 'o-' + b.dataset.o; });
pestanas($('.perfil'), b => { for (const p of $$('#ficha>div')) p.hidden = p.dataset.b !== b.dataset.b; $('#ficha').setAttribute('aria-labelledby', b.id); if (estrecha.matches) $('#ficha').scrollIntoView({ block: 'nearest', behavior: quieto ? 'auto' : 'smooth' }); });

// ---- la carta viva: el horario de la flota es una cuenta con la hora (src/logica/flota.js), así que se hace aquí sin preguntar al servidor
const alCambiar = (() => {
  const M = window.MAR, hora = () => Date.now() / 1000 - 1.798e9, F = M.flota, imp = L => ((L % 2) + 2) % 2, tramo = f => f.tramo || M.TRAMO, tarda = (f, L) => f.tarda?.[imp(L)] || M.TARDA;
  const salida = (f, L) => { const s = M.ORIGEN + f.desde + L * tramo(f); if (f.pesca !== undefined) return { de: f.pesca, a: f.pesca, sale: s }; const v = imp(L), c = f.casa || 0, o = f.otro || 1; return { de: v ? o : c, a: v ? c : o, sale: s + (v ? f.va || 0 : 0) }; };
  const ultima = (f, h) => { const L = Math.floor((h - M.ORIGEN - f.desde) / tramo(f)); return salida(f, L).sale > h ? L - 1 : L; };
  const LUG = [...M.puertos, ['San Telmo del Abrigo', 8200, -8160]], CAP = 5;
  const sobre = (R, k) => { let T = 0; const l = R.slice(1).map((q, i) => { const d = Math.hypot(q[0] - R[i][0], q[1] - R[i][1]); T += d; return d; }); let q = Math.max(0, Math.min(1, k)) * T; for (let i = 0; i < l.length; i++) { if (q <= l[i] || i === l.length - 1) { const u = l[i] ? Math.min(1, q / l[i]) : 0, a = R[i], b = R[i + 1]; return { x: a[0] + (b[0] - a[0]) * u, z: a[1] + (b[1] - a[1]) * u, r: Math.atan2(b[0] - a[0], -(b[1] - a[1])) }; } q -= l[i]; } };
  const donde = (f, h) => { const L = ultima(f, h), s = salida(f, L), k = (h - s.sale) / tarda(f, L); if (k >= 1) return null; if (f.pesca === undefined) return sobre(M.rutas[s.de + '-' + s.a], k); const R = M.rutas['p' + f.pesca]; return k < .3 ? sobre(R, k / .3) : k < .7 ? sobre(R, 1) : sobre([...R].reverse(), (k - .7) / .3); };
  const proximas = (h, p) => F.flatMap(f => { const L = ultima(f, h); return [1, 2, 3].map(d => ({ f, ...salida(f, L + d) })); }).filter(s => s.sale > h && (p === undefined || s.de === p)).sort((a, b) => a.sale - b.sale);
  const MUNDO = { x: -15200, z: -34200, w: 72000, h: 60000 }, lz = $('#lienzo'), x = lz.getContext('2d'), caja = $('#mapa'), img = new Image(); let V = null, todo = false, viaja = 0, elegido = 0, W = 0, H = 0;
  const meta = () => { const a = W / H; if (!todo) { const h = 41500, w = h * a; return { x: -15100, z: -24800, w }; } const w = MUNDO.w, h = w / a; return a > MUNDO.w / MUNDO.h ? { x: MUNDO.x, z: MUNDO.z + (MUNDO.h - h) / 2, w } : { x: MUNDO.x, z: MUNDO.z - (h - MUNDO.h) / 2, w }; };
  const aP = (a, b) => [(a - V.x) / V.w * W, (b - V.z) / V.w * W];
  const PAL = { cuter: 9, balandra: 10.5, bergantin: 12, urca: 12.5, fragata: 14 };
  const bot = LUG.map(([n], i) => { const b = document.createElement('button'); b.type = 'button'; { const q = document.createElement('span'); q.textContent = n; b.append(q); } b.className = i === CAP ? 'obra' : ''; b.onclick = () => { elegido = i; lado(); pinta(); if (estrecha.matches) $('#puerto').scrollIntoView({ block: 'nearest', behavior: quieto ? 'auto' : 'smooth' }); }; $('#puertos').append(b); return b; });
  function pinta() {
    if (!V || !img.complete || !img.naturalWidth) return; const d = lz.width / W, h = hora(); x.setTransform(d, 0, 0, d, 0, 0); x.fillStyle = '#e3d1a1'; x.fillRect(0, 0, W, H);
    const [u, v] = aP(MUNDO.x, MUNDO.z), a = MUNDO.w / V.w * W, b = MUNDO.h / V.w * W; x.imageSmoothingQuality = 'high'; x.drawImage(img, u, v, a, b);
    for (const [y0, y1] of [[v, v + 46], [v + b, v + b - 46]]) if (y0 > -46 && y0 < H + 46) { const g = x.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, '#e3d1a1'); g.addColorStop(1, '#e3d1a100'); x.fillStyle = g; x.fillRect(0, Math.min(y0, y1), W, 46); }
    x.lineJoin = x.lineCap = 'round'; x.setLineDash([1, 6]); x.lineWidth = 2; x.strokeStyle = '#33220f99'; for (const k of ['0-1', '0-2', '0-3', '2-4', 'p0', 'p1']) { x.beginPath(); M.rutas[k].forEach((q, i) => { const [m, n] = aP(...q); i ? x.lineTo(m, n) : x.moveTo(m, n); }); x.stroke(); } x.setLineDash([]);
    const esc = todo ? .72 : 1, puestos = [], mar = F.map(f => [f, donde(f, h)]).filter(q => q[1]);
    for (const [f, q] of mar) { const [m, n] = aP(q.x, q.z), t = PAL[f.b] * esc; x.save(); x.translate(m, n); x.rotate(q.r); x.fillStyle = '#17405f'; x.strokeStyle = '#f6e9c4'; x.lineWidth = 1.6; x.beginPath(); x.moveTo(0, -t); x.quadraticCurveTo(t * .55, -t * .15, t * .36, t * .8); x.lineTo(-t * .36, t * .8); x.quadraticCurveTo(-t * .55, -t * .15, 0, -t); x.fill(); x.stroke(); x.restore(); puestos.push([f, m, n, t]); }
    if (!todo) { x.font = '400 16px "Alegreya Sans",sans-serif'; x.textBaseline = 'middle'; x.lineWidth = 4; x.strokeStyle = '#ecdcb2'; x.fillStyle = '#17405f'; const oc = bot.map((b, i) => { const [m, n] = aP(LUG[i][1], LUG[i][2]), w = b.offsetWidth; return b.classList.contains('izq') ? [m - w, n - 14, m + 10, n + 14] : [m - 10, n - 14, m + w, n + 14]; }).concat(puestos.map(([, m, n, t]) => [m - t, n - t, m + t, n + t]));
      for (const [f, m, n, t] of puestos) { const w = x.measureText(f.n).width; for (const [dx, dy] of [[t + 5, 0], [-t - 5 - w, 0], [-w / 2, t + 12], [-w / 2, -t - 12], [t + 5, 20], [t + 5, -20], [-t - 5 - w, 20], [-t - 5 - w, -20]]) { const r = [m + dx, n + dy - 9, m + dx + w, n + dy + 9]; if (r[0] < 6 || r[2] > W - 6 || r[1] < 6 || r[3] > H - 80 || oc.some(o => o !== r && r[0] < o[2] && r[2] > o[0] && r[1] < o[3] && r[3] > o[1] && !(o[0] === m - t && o[1] === n - t))) continue; oc.push(r); x.strokeText(f.n, r[0], n + dy); x.fillText(f.n, r[0], n + dy); break; } } }
    bot.forEach((b, i) => { const [m, n] = aP(LUG[i][1], LUG[i][2]), iz = i === 2 || i === 5 ? 0 : m + b.offsetWidth > W - 8; b.classList.toggle('izq', !!iz); b.style.transform = `translate(${(iz ? m - b.offsetWidth : m).toFixed(1)}px,${(n - b.offsetHeight / 2).toFixed(1)}px)`; b.firstChild.style.transform = todo && i < 2 ? `translateY(${i ? 21 : -27}px)` : ''; b.setAttribute('aria-pressed', i === elegido); });
  }
  const falta = (s, h) => { const q = Math.max(0, Math.round(s - h)); return q < 1 ? t('m_ya') : q < 3600 ? `${Math.floor(q / 60)}:${String(q % 60).padStart(2, '0')}` : `${Math.floor(q / 3600)} ${t('m_h')} ${Math.floor(q % 3600 / 60)} ${t('m_min')}`; };
  const aDonde = s => s.f.pesca !== undefined ? t('m_pez') : t('m_a')(M.puertos[s.a][0]);
  let firma = '';
  function lado() {
    const h = hora(), l = elegido === CAP ? [] : proximas(h, elegido).slice(0, 4), fi = elegido + idioma + l.map(s => s.f.n + s.sale).join();
    if (fi !== firma) { firma = fi; const i = $('#pu-img'), q = src(`p${elegido}.webp`); if (i.getAttribute('src') !== q) i.src = q; $('#pu-n').textContent = LUG[elegido][0]; $('#pu-t').textContent = t('q_' + elegido); const o = $('#pu-s'); o.replaceChildren(...(l.length ? l.map(s => { const e = document.createElement('li'), b = document.createElement('b'), p = document.createElement('span'); p.textContent = `${s.f.n}, ${aDonde(s)}`; e.append(b, p); return e; }) : [Object.assign(document.createElement('li'), { textContent: t('m_obra'), style: 'display:block' })])); }
    $$('#pu-s b').forEach((b, i) => { b.textContent = falta(l[i].sale, h); });
    const s = proximas(h)[0], e = $('#sale'), txt = `${s.f.n}|${s.a}|${idioma}`; if (e.dataset.k !== txt) { e.dataset.k = txt; e.replaceChildren(t('m_pr')(s.f.n, `${s.f.pesca !== undefined ? t('m_pez') + (idioma === 'en' ? ' from ' : ' desde ') + M.puertos[s.de][0] : (idioma === 'en' ? 'from ' : 'de ') + M.puertos[s.de][0] + ' ' + aDonde(s)}`), document.createElement('b')); e.hidden = false; } e.lastChild.textContent = falta(s.sale, h);
  }
  const va = () => { cancelAnimationFrame(viaja); const A = { ...V }, B = meta(), T = performance.now(); if (quieto) { V = B; return pinta(); } const f = n => { const k = Math.min(1, (n - T) / 700), s = k * k * (3 - 2 * k); V = { x: A.x + (B.x - A.x) * s, z: A.z + (B.z - A.z) * s, w: A.w + (B.w - A.w) * s }; pinta(); if (k < 1) viaja = requestAnimationFrame(f); }; viaja = requestAnimationFrame(f); };
  const elige = q => { todo = q; $('#cerca').setAttribute('aria-pressed', !q); $('#lejos').setAttribute('aria-pressed', q); va(); }; $('#cerca').onclick = () => elige(false); $('#lejos').onclick = () => elige(true);
  new ResizeObserver(() => { W = caja.clientWidth; H = caja.clientHeight; const d = Math.min(2, devicePixelRatio || 1); lz.width = Math.round(W * d); lz.height = Math.round(H * d); V = meta(); pinta(); }).observe(caja);
  let ve = false; new IntersectionObserver(([e]) => { ve = e.isIntersecting; if (ve && !img.src) { img.onload = pinta; img.src = src('carta.webp'); } if (ve) pinta(); }, { rootMargin: '600px 0px' }).observe(caja);
  setInterval(() => { if (document.hidden) return; lado(); if (ve) pinta(); }, 1000); document.fonts?.ready.then(pinta);
  return Object.assign(() => { firma = ''; $('#sale').dataset.k = ''; lado(); pinta(); }, { donde, salida, ultima, proximas });
})();

// ---- pedir la beta es crear la cuenta: va por el WebSocket del juego (servidor/cuentas.mjs). Los motivos del servidor ya vienen en su idioma
function manda(que, m = {}, espera = 25000) {
  return new Promise((ok, no) => {
    const ws = new WebSocket(SERVIDOR), plazo = setTimeout(() => { ws.close(); no(); }, espera);
    ws.onopen = () => ws.send(JSON.stringify({ tipo: 'cuenta', que, idioma, ...m })); ws.onerror = () => { clearTimeout(plazo); no(); }; ws.onclose = () => { clearTimeout(plazo); no(); };
    ws.onmessage = e => { let r; try { r = JSON.parse(e.data); } catch { return; } if (r.tipo !== 'cuenta') return; clearTimeout(plazo); ok(r); ws.close(); };
  });
}
const f = $('#solicitud'), malos = new Map(), CAMPOS = ['usuario', 'correo', 'clave', 'donde', 'con', 'nota', 'de', 'acepta']; let cuenta = null, sesion = lee('k2-sesion');
const valor = () => { const d = new FormData(f), v = k => (d.get(k) || '').trim(); return { usuario: v('usuario'), correo: v('correo'), clave: d.get('clave') || '', donde: d.get('donde'), con: d.get('con'), nota: v('nota'), de: v('de'), acepta: $('#acepta').checked }; };
const bien = { usuario: v => /^[\p{L}\p{N}_-]{3,16}$/u.test(v.usuario), correo: v => /^[^\s@<>(),;:"\\]+@[^\s@<>(),;:"\\]+\.[^\s@<>(),;:"\\.]{2,}$/.test(v.correo), clave: v => [...v.clave].length >= 10, donde: v => !!v.donde, con: v => !!v.con, nota: v => v.nota.length >= 4, de: v => v.de.length >= 2, acepta: v => v.acepta };
// malos: campo → lo que dijo el servidor, o nada si lo ha visto la página
function senala() { for (const c of CAMPOS) { const p = $('#m-' + c), mal = malos.has(c); p.hidden = !mal; p.textContent = mal ? malos.get(c) || t(c === 'correo' && !valor().correo ? 'm-vacio' : 'm-' + c) : ''; for (const i of f.querySelectorAll(`[name=${c}]`)) mal ? i.setAttribute('aria-invalid', 'true') : i.removeAttribute('aria-invalid'); } }
let motivo = ''; const avisa = m => { motivo = m; $('#aviso').textContent = m ? t(m) || m : ''; };
f.addEventListener('input', e => { const c = e.target.name; if (malos.has(c) && bien[c]?.(valor())) { malos.delete(c); senala(); } if (motivo) avisa(''); });
const alMal = () => { senala(); f.querySelector(`[name=${CAMPOS.find(c => malos.has(c))}]`).focus(); }, mira = () => { malos.clear(); const v = valor(); for (const c of CAMPOS) if (!bien[c](v)) malos.set(c, ''); if (malos.size) { alMal(); return null; } senala(); return v; };
const ocupa = (b, si, k) => { b.disabled = si; b.dataset.t = si ? 'enviando' : k; b.textContent = t(b.dataset.t); };
$('#verclave').onclick = e => { const i = $('#clave'), ve = i.type === 'password'; i.type = ve ? 'text' : 'password'; e.target.setAttribute('aria-pressed', ve); e.target.dataset.t = ve ? 'tapar' : 'ver'; e.target.textContent = t(e.target.dataset.t); };
// qué toca: el formulario, el código o la espera
function toca(foco) {
  const fin = !!cuenta?.verificado; f.hidden = !!cuenta; $('#confirma').hidden = !cuenta || fin; $('#hecho').hidden = !fin; if (!cuenta) return;
  $('#k-t').textContent = cuenta.correo ? t('kt')(cuenta.correo) : ''; $('#k-correo').hidden = !!cuenta.correo; const ya = cuenta.acceso === 'invitada'; $('#hecho-h').textContent = t(ya ? 'h3' : 'h1'); $('#hecho-t').textContent = ya ? t('h3b')(cuenta.usuario) : t('listo')(cuenta.usuario, cuenta.correo);
  if (foco) { const e = fin ? $('#hecho') : $('#codigo'); (estrecha.matches ? $(fin ? '#hecho' : '#confirma') : $('.hoja')).scrollIntoView({ block: estrecha.matches ? 'center' : 'start' }); e.focus({ preventScroll: true }); }
}
const coge = r => { if (r.sesion !== undefined) { sesion = r.sesion; if (sesion) pon('k2-sesion', sesion); } if (r.cuenta) cuenta = r.cuenta.verificado && cuenta?.correo ? { ...r.cuenta, correo: cuenta.correo } : r.cuenta; };
f.addEventListener('submit', async e => {
  e.preventDefault(); avisa(''); const v = mira(), b = $('#enviar'); if (!v || b.disabled) return; if (f.elements.web.value) { cuenta = { usuario: v.usuario, correo: v.correo, verificado: true }; return toca(1); }
  ocupa(b, true); try { const { usuario, correo, clave, ...solicitud } = v, r = await manda('crear', { usuario, correo, clave, solicitud }); if (r.ok) { coge(r); f.elements.clave.value = ''; toca(1); $('#k-dice').textContent = r.aviso || ''; } else if (bien[r.campo]) { malos.set(r.campo, r.motivo === 'Falta rellenar la solicitud.' ? '' : r.motivo); alMal(); } else avisa(r.motivo); } catch { avisa('x-red'); } ocupa(b, false, 'pedir2');
});
$('#confirma').addEventListener('submit', async e => {
  e.preventDefault(); const c = $('#codigo').value.replace(/\D/g, ''), m = $('#m-codigo'), b = $('#bcodigo'); m.textContent = $('#k-dice').textContent = ''; if (b.disabled) return; if (c.length !== 6) { m.textContent = t('m-codigo'); return $('#codigo').focus(); }
  ocupa(b, true); try { const r = await manda('verificar', { sesion, codigo: c }); if (r.ok) { coge(r); toca(1); } else { m.textContent = r.motivo; $('#codigo').select(); if (r.sesion === null) { cuenta = null; toca(); avisa(r.motivo); } } } catch { m.textContent = t('x-red'); } ocupa(b, false, 'k3');
});
const pide = async (que, m, b) => { $('#k-dice').textContent = ''; b.disabled = true; try { const r = await manda(que, { sesion, ...m }); coge(r); if (r.ok) toca(); $('#k-dice').textContent = r.ok ? t('otro') : r.motivo; } catch { $('#k-dice').textContent = t('x-red'); } b.disabled = false; };
$('#otro').onclick = e => pide('reenviar', {}, e.target); $('#malcorreo').onclick = () => { $('#k-correo').hidden = false; $('#correo2').focus(); }; const guardaCorreo = () => pide('correo', { correo: $('#correo2').value.trim() }, $('#guardacorreo')); $('#guardacorreo').onclick = guardaCorreo; $('#correo2').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); guardaCorreo(); } });
// al acercarse se pregunta al servidor si contesta, y si aquí ya hay una cuenta a medias. Si calla, se manda al Discord
{ const o = new IntersectionObserver(([e]) => { if (!e.isIntersecting) return; o.disconnect(); manda('puertas', sesion ? { sesion } : {}, 6000).then(r => { if (r.cuenta && !f.contains(document.activeElement)) { cuenta = r.cuenta; toca(); } }).catch(() => { const v = valor(); if (v.usuario || v.correo || v.nota || cuenta) return; f.hidden = true; $('#cerrado').hidden = false; const q = $('[data-t=q1]'); q.dataset.t = 'soloinv'; q.textContent = t('soloinv'); $('[data-t=q2]').hidden = true; }); }, { rootMargin: '1500px 0px' }); o.observe(f); }
vuelve = [senala, () => avisa(motivo), toca, alCambiar];

const l = lee('idioma'); habla(l === 'en' || l === 'es' ? l : /^(es|ca|gl|eu)/.test(navigator.language) ? 'es' : 'en');
window.PORTADA = { ES, EN, habla, carta: alCambiar };
})();
