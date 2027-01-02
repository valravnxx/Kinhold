"""Encargo de sonidos de Kinhold 2 para MOSS-SoundEffect v2. Una descripción por sonido, en inglés, que es lo que entiende el modelo.
Una toma cuesta lo mismo dure 2 s o 30: por eso los sueltos se piden repetidos dentro de la misma toma y luego se cortan."""
import json, sys
SUE = " Natural and warm, clearly audible, full body and detail, recorded close in a quiet place. No music, no voices."
REP = " Repeated several times, each one separate, with a short silence between them."
BUC = " The sound is continuous and steady, with no start or end."
AMB = " Natural outdoor field recording, calm and spacious. No music, no voices, no engines."
L = []
def s(sec, n, para, prompt, seg=12, cola=REP + SUE, bucle=False, tomas=2, neg=None):
    d = dict(nombre=n, segundos=float(seg), tomas=tomas, bucle=bucle, para=para, seccion=sec, prompt=prompt.rstrip('.') + '.' + cola)
    if neg: d['negativo'] = neg
    L.append(d)
def amb(n, para, prompt, seg=30): s('Ambiente', n, para, prompt, seg, BUC + AMB, True)
def buc(sec, n, para, prompt, seg=12): s(sec, n, para, prompt, seg, BUC + SUE, True)

# --- lo primero: lo que suena siempre
amb('mar_calma', 'Mar en calma', "Calm open sea heard from the deck of an old wooden sailing ship: small slow swells, soft low water movement")
amb('mar_brisa', 'Mar con brisa', "Open sea with a fresh breeze heard from a sailing ship: rounded medium waves rolling by, deep and full, soft foam")
amb('mar_temporal', 'Mar con temporal', "Heavy rough sea at a distance: big deep waves rolling and breaking, low rumbling water, powerful but not harsh")
amb('orilla', 'Olas en la playa', "Gentle tropical beach: small waves slowly washing up on sand and drawing back, relaxed rhythm")
amb('muelle_agua', 'Agua bajo el muelle', "Water softly lapping against the wooden pilings of an old pier, small hollow gurgles and slaps, peaceful")
amb('viento_suave', 'Viento suave', "Soft steady breeze in the open air, low and airy, with no whistling")
amb('viento_fuerte', 'Viento fuerte', "Strong wind at sea, deep low gusts swelling and fading, full and dark, with no whistling")
amb('lluvia', 'Lluvia', "Steady rain falling on a wooden deck and on the sea, soft dense patter, relaxing")
s('Ambiente', 'trueno', 'Trueno lejano', "A distant thunder rolling slowly over the sea, very deep and long, soft", 20, " Two separate thunders with a long silence between them." + AMB)
amb('campo_dia', 'Campo de día', "Quiet tropical island countryside by day: a few small birds chirping softly far away, light breeze in palm leaves, faint insects")
amb('campo_noche', 'Campo de noche', "Warm tropical night: soft low crickets and a few distant tree frogs, calm and quiet, light breeze")
s('Ambiente', 'gaviotas', 'Gaviotas a lo lejos', "A few seagulls calling far away over a harbour, soft and distant, sparse calls with long pauses", 25, AMB)
amb('palmeras', 'Hojas de palmera', "Palm tree leaves rustling gently in a warm breeze, soft dry swishing growing and fading")
amb('bodega', 'Dentro del barco', "Inside the hold of an old wooden ship at sea: low muffled water against the hull, slow deep timber creaks now and then")
MUR = "music, singing, clear words, shouting, laughter close to the microphone, shrill, piercing, distorted, clipping, low quality, modern, television"
s('Ambiente', 'taberna', 'Murmullo de la taberna', "Inside a small old tavern in the evening: low blurred murmur of a few people talking far in the background, wooden mugs set on tables, a chair moving now and then, cosy", 30, BUC + " Natural indoor recording, warm and muffled. No music.", True, neg=MUR)
s('Ambiente', 'plaza', 'Vida del pueblo', "A quiet old village square by the sea in the morning: very distant blurred murmur of people, a few footsteps on stone, a basket set down, a far wooden door", 30, BUC + " Natural outdoor field recording, calm. No music, no engines.", True, neg=MUR)
buc('Ambiente', 'fuego', 'Hogar y fogón', "A small wood fire burning in a stone fireplace: soft low crackle and gentle warm flames", 20)

# --- pasos: descalzo (como se empieza) y calzado
P = "Slow walking footsteps, one step after another, clearly separated: "
for n, para, t in [
    ('paso_madera_pie', 'Descalzo en cubierta', "bare feet on wooden ship planks, soft pats with a little wood creak"),
    ('paso_madera', 'Calzado en cubierta', "leather shoes on wooden ship planks, hollow rounded wooden knocks"),
    ('paso_piedra_pie', 'Descalzo en piedra', "bare feet on smooth stone paving, light skin pats"),
    ('paso_piedra', 'Calzado en piedra', "leather soles on old stone paving, soft taps with a little scuff"),
    ('paso_tierra', 'En tierra', "footsteps on dry dirt path, gritty soft crunch"),
    ('paso_arena', 'En arena', "footsteps on dry beach sand, soft grainy crunch"),
    ('paso_hierba', 'En hierba', "footsteps through short grass, gentle swish and soft step")]:
    s('Pasos', n, para, P + t, 14, SUE)
s('Pasos', 'escala', 'Subir la jarcia', "A sailor climbing a rope ladder on a ship: soft creak of taut hemp rope and a hand gripping it, one step after another, clearly separated", 14, SUE)
s('Pasos', 'cae_pies', 'Caer de pie', "A person landing on both feet on wooden planks after a small jump: one rounded wooden thud")
s('Pasos', 'resbalon', 'Resbalón', "A person slipping and falling on a wet wooden floor: a short slide and a soft body thud")
s('Pasos', 'chapuzon', 'Caer al agua', "A person jumping into deep calm water: one full rounded splash with soft bubbles", 16)
buc('Pasos', 'nado', 'Nadar', "A person swimming slowly in calm water: soft regular strokes, rounded gentle splashes", 14)

# --- el barco
buc('El barco', 'estela', 'Estela del barco', "Water flowing along the hull of a wooden sailing ship under way: smooth soft rushing water, low and even", 20)
s('El barco', 'proa_ola', 'La proa en la ola', "The bow of a wooden ship dipping into a wave: one deep soft thump of water and a rounded wash of foam", 20)
s('El barco', 'crujido_casco', 'Crujido del casco', "Thick old ship timbers creaking slowly as the ship rolls: one low deep wooden groan", 20)
s('El barco', 'crujido_cabo', 'Crujido de los cabos', "A thick hemp rope under tension creaking slowly against wood: one soft fibrous creak", 20)
buc('El barco', 'vela_flamea', 'Vela que flamea', "A big heavy canvas sail fluttering loosely in the wind: low soft cloth flapping, irregular", 14)
s('El barco', 'vela_hincha', 'Vela que toma viento', "A large canvas sail filling with wind: one deep soft whump of heavy cloth", 16)
s('El barco', 'vela_sube', 'Izar la vela', "Heavy canvas sail being hauled up a mast one pull at a time: soft cloth rustle and wooden rings sliding", 16)
s('El barco', 'vela_baja', 'Arriar la vela', "A heavy canvas sail coming down and folding onto a wooden deck: long soft rustle and a dull landing", 14)
s('El barco', 'timon', 'Caña del timón', "A heavy wooden tiller moving slowly: one soft wooden creak", 14)
s('El barco', 'arrima', 'El barco toca el muelle', "A wooden ship gently touching a pier with rope fenders: one low dull wooden bump and a soft squeeze of rope", 16)
s('El barco', 'campana', 'Campana', "An old bronze harbour bell rung once, mellow and low, soft attack, long gentle fade", 18, " Three separate rings with a long silence between them. Warm, round and distant tone. No music, no voices.")

# --- faenas de a bordo
s('Faenas', 'tira_cabo', 'Tirar del cabo', "Hands hauling a thick hemp rope with one strong pull: soft fibre rub and a low wooden pulley turn")
buc('Faenas', 'cabo_corre', 'Cabo que corre', "A thick hemp rope running out steadily over a smooth wooden rail: soft low fibre rubbing")
s('Faenas', 'vuelta_cabo', 'Dar una vuelta al cabo', "A hemp rope wrapped once around a wooden pin: short soft fibre rub")
s('Faenas', 'cabo_firme', 'Cabo firme', "A rope knot pulled tight on a wooden post: a short low creak of fibres ending in a firm soft stop")
s('Faenas', 'cabo_aire', 'Voltear el cabo', "A heavy rope end swung in a circle through the air: one soft whoosh")
s('Faenas', 'cabo_agua', 'Cabo al agua', "A coil of wet rope falling into calm water: one soft flat splash")
s('Faenas', 'cabo_muelle', 'Cabo en el muelle', "A coil of thick rope landing on wooden planks: one soft dull slap")
s('Faenas', 'molinete', 'Molinete del ancla', "An old wooden ship windlass turned by hand: one low wooden knock of the pawl and a creak of thick cable", 16)
s('Faenas', 'ancla_agua', 'El ancla cae', "A heavy iron anchor dropped into the sea: one deep full splash and a low gulp of water", 18)
s('Faenas', 'bomba', 'Bomba de achique', "An old wooden hand pump on a ship worked slowly: one low wooden stroke with a suck and gush of water", 16)
s('Faenas', 'chorro', 'Chorro de agua', "A burst of water spilling over a wooden deck: one rounded splash running away")
s('Faenas', 'braza', 'Cabo en el motón', "A wooden pulley block turning under load with a hemp rope: one soft creak and roll", 14)
buc('Faenas', 'fregar', 'Fregar', "Scrubbing a wet wooden floor with a thick cloth: soft low back and forth rubbing with a little water")
s('Faenas', 'escurre', 'Escurrir el trapo', "A wet cloth wrung out over a wooden bucket: soft water dripping and pouring", 14)
s('Faenas', 'remo', 'Remar', "One oar stroke of a small wooden rowing boat: soft dip in calm water, a gentle pull and a low wooden knock of the oar", 18)
s('Faenas', 'bote_agua', 'El bote toca el agua', "A small wooden boat lowered onto calm water: one soft low slap and ripples", 16)

# --- carga
s('Carga', 'coge_bulto', 'Coger un bulto', "Hands grabbing and lifting a heavy wooden crate: a short soft wood scrape and a grip")
s('Carga', 'barril_pon', 'Dejar un barril', "A full wooden barrel set down on planks: one low rounded wooden thump")
s('Carga', 'caja_pon', 'Dejar una caja', "A heavy wooden crate set down on planks: one solid wooden thud")
s('Carga', 'saco_pon', 'Dejar un saco', "A heavy grain sack dropped on wooden planks: one soft grainy thump")
s('Carga', 'fardo_pon', 'Dejar un fardo', "A bale of cloth dropped on wooden planks: one soft padded thump")
buc('Carga', 'barril_rueda', 'Barril que rueda', "A wooden barrel rolling slowly on ship planks: hollow continuous wooden rumble")
s('Carga', 'carga_golpe', 'Golpe de la carga', "A heavy wooden load bumping hard into a ship hull: one deep dull wooden crash, short", 16)
buc('Carga', 'carreta', 'Carreta', "An old wooden ox cart rolling slowly on dirt and stone: low rumble of big wooden wheels and a soft creak", 20)
s('Carga', 'buey', 'Buey', "A calm ox breathing out through its nose and giving one low soft moo", 20, " Two or three separate sounds with long silences between them." + SUE)
buc('Carga', 'pezunas', 'Pasos del buey', "A heavy ox walking slowly on packed dirt: regular soft hoof steps", 16)
buc('Carga', 'aparejo', 'Aparejo de carga', "Wooden blocks and thick ropes lifting a heavy load on a ship: slow low creaking of rope and pulleys", 16)

# --- pueblo, tiendas y papeles
s('Pueblo y menús', 'puerta_abre', 'Abrir puerta', "An old wooden door opening: a soft latch and one low short hinge creak", 14)
s('Pueblo y menús', 'puerta_cierra', 'Cerrar puerta', "An old wooden door closing gently: one low wooden thud and a soft latch", 14)
s('Pueblo y menús', 'monedas', 'Cobrar', "A few heavy old silver coins dropped into a leather pouch: short, warm jingle", 14, REP + " Warm, rounded tone, recorded close. No music, no voices.")
s('Pueblo y menús', 'paga', 'Paga grande', "A full leather purse of heavy old coins set down on a wooden table: one rich soft jingle and thud", 14, REP + " Warm, rounded tone, recorded close. No music, no voices.")
s('Pueblo y menús', 'papel', 'Abrir hoja', "A thick sheet of old parchment paper picked up and turned: short soft rustle")
s('Pueblo y menús', 'mapa', 'Abrir la carta', "A large old paper map unrolled on a wooden table: one soft long paper rustle", 14)
s('Pueblo y menús', 'pluma', 'Firmar', "A goose quill writing one short word on thick paper: soft light scratching", 14)
s('Pueblo y menús', 'tela', 'Ropa', "Thick linen and wool clothing put on: one short soft cloth rustle")
s('Pueblo y menús', 'toque', 'Botón', "A fingertip tapping once on a small piece of soft wood: one tiny soft wooden tap", 10)
s('Pueblo y menús', 'aviso', 'Aviso', "Two gentle knocks of knuckles on a wooden door", 12)
s('Pueblo y menús', 'jarra', 'Jarra en la mesa', "A wooden mug set down on a tavern table: one low soft knock")
s('Pueblo y menús', 'gallinas', 'Gallinas', "A few hens clucking softly and calmly in a yard, low relaxed clucks with pauses", 20, AMB)
s('Pueblo y menús', 'yunque', 'Herrero a lo lejos', "A blacksmith working inside a distant workshop: soft hammer blows on hot iron, far away", 16, AMB)

# --- dados
s('El viejo duende', 'dados_vaso', 'Agitar el vaso', "Three bone dice shaken in a thick leather cup: short soft rattle", 14)
s('El viejo duende', 'dados_caen', 'Caen los dados', "Three bone dice rolling and stopping on a wooden table: short soft wooden clatter", 14)
s('El viejo duende', 'vaso_golpe', 'Vaso en la mesa', "A leather dice cup turned down on a wooden table: one soft thump")
s('El viejo duende', 'dado_rompe', 'Se rompe un dado', "A small bone die crushed on a wooden table: one short dry crack, low and soft")

# --- sable
s('Sable', 'sable_saca', 'Sacar el sable', "A sabre drawn slowly from a leather scabbard: one soft smooth slide of steel on leather, low", 14, REP + " Warm, rounded tone, recorded close. No music, no voices.")
s('Sable', 'sable_aire', 'Tajo al aire', "A sabre swung through the air: one soft whoosh", 12)
s('Sable', 'sable_para', 'Parar el golpe', "Two heavy sabres meeting in a parry: one short solid steel clank, damped", 14, REP + " Warm, rounded tone, recorded close. No music, no voices.")
s('Sable', 'sable_toca', 'Golpe que llega', "A blunt blow landing on a thick padded wool coat: one soft thump", 12)

# --- pesca
s('Pesca', 'red_agua', 'Calar la red', "A wet fishing net sliding over a wooden rail into calm water: soft heavy rustle and small splashes", 16)
buc('Pesca', 'red_cobra', 'Cobrar la red', "A wet heavy fishing net pulled by hand over a wooden rail: soft dripping water and rope rub", 16)
s('Pesca', 'potala', 'La potala cae', "A heavy stone dropped into the sea: one deep round plunk", 14)
buc('Pesca', 'peces', 'Peces en cubierta', "Several fish flapping weakly on a wet wooden deck: soft low wet slaps", 14)
s('Pesca', 'pez_cesto', 'Pez al cesto', "A wet fish dropped into a wicker basket: one soft wet thud")
s('Pesca', 'hilo_red', 'Hilo de la red', "A cotton fishing net thread pulled free and snapping softly: one tiny soft fibre pluck")
s('Pesca', 'navaja', 'Limpiar el pescado', "A knife slicing slowly on a wet wooden board: one short soft cut")
s('Pesca', 'sal', 'Echar sal', "A handful of coarse salt sprinkled over a wooden board: short soft grainy shower")
s('Pesca', 'aguja_red', 'Remendar', "Twine pulled through a fishing net with a wooden needle: one short soft fibre slide")
s('Pesca', 'romana', 'Pesar', "A basket hung on an old iron balance scale: one low soft clink and a slow creak", 14)

# --- astillero
s('Astillero', 'azuela', 'Golpe de azuela', "An adze chopping a thick oak timber: one low woody chop and a chip falling", 14)
buc('Astillero', 'lija', 'Lijar', "Sanding a large oak beam by hand with long slow strokes: soft low wooden rub")
s('Astillero', 'raja', 'Madera que se raja', "A thick oak plank splitting a little: one low dry wooden crack", 14)
s('Astillero', 'agua_caliente', 'Agua caliente en la tabla', "Hot water poured slowly over a wooden plank: soft full pouring and a gentle low steam hiss", 16)
s('Astillero', 'tabla_dobla', 'La tabla se dobla', "A thick wet oak plank bending slowly under force: one long low wooden creak", 16)
s('Astillero', 'estopa', 'Meter la estopa', "Hemp fibres pushed into a wooden seam with an iron: one short soft fibrous press")
s('Astillero', 'mazo', 'Mazo de calafate', "A wooden mallet hitting a caulking iron in a ship hull: one low hollow wooden knock", 12)
buc('Astillero', 'brea', 'Brea caliente', "Thick hot tar poured and spread slowly with a brush: soft low sticky bubbling", 14)
s('Astillero', 'cubo_agua', 'Cubo de agua', "A bucket of water thrown gently against a wooden ship hull: one rounded splash running down", 14)

# --- cañones (combate entre cúteres, aún sin publicar)
CAN = " Deep, full and low, natural open air recording, no harsh crackle. No music, no voices."
s('Cañones', 'canonazo', 'Cañonazo', "A small naval cannon firing on a wooden ship: one deep round boom with a soft low tail over the sea", 24, " Three separate shots with a long silence between them." + CAN)
s('Cañones', 'canonazo_lejos', 'Cañonazo lejano', "A naval cannon firing far away across the sea: one very deep muffled boom rolling slowly", 24, " Three separate shots with a long silence between them." + CAN)
s('Cañones', 'bala_casco', 'Bala en el casco', "A cannonball hitting a thick oak ship hull: one deep wooden crash with planks splintering", 20, " Three separate impacts with a silence between them." + CAN)
s('Cañones', 'bala_agua', 'Bala en el agua', "A cannonball plunging into the sea: one big deep splash with water falling back", 20, " Three separate splashes with a silence between them." + CAN)
s('Cañones', 'ataca', 'Atacar el cañón', "A wooden ramrod pushed down a cannon barrel: one low hollow thump and a soft scrape", 14)
s('Cañones', 'canon_rueda', 'Mover el cañón', "A heavy cannon on small wooden wheels pushed across ship planks: one short low wooden rumble", 16)
s('Cañones', 'bala_coge', 'Meter la bala', "A heavy iron ball rolling down a cannon barrel and stopping: one low hollow roll and dull clunk", 16)
s('Cañones', 'mecha', 'Mecha', "A slow match touching gunpowder: one short soft low fizz", 12)

# --- segunda vuelta (1 ene, 14:00): la primera toma de estos salió como retumbe sin detalle. Se pide el detalle y se prohíbe el retumbe
NO = "low rumble, bass rumble, wind noise on microphone, hum, drone, music, singing, speech, human voice, shrill, piercing, whistling, engine, traffic, electronic, distorted, clipping, low quality"
OTRA = {
 'mar_calma': "Small waves of a calm sea gently splashing and trickling against a wooden boat, clear soft water sounds, light foam, steady and relaxing." + AMB,
 'mar_brisa': "Sea waves rolling past a sailing boat on a breezy day: clear water swishing, splashing and soft foam fizzing away, steady rhythm." + AMB,
 'orilla': "Gentle waves washing up on a sandy beach, clear soft swash of water and foam drawing back over the sand, relaxing, close." + AMB,
 'muelle_agua': "Clear water lapping and gurgling around wooden pier posts, light splashes and drips, close and detailed." + AMB,
 'viento_suave': "A light breeze rustling softly through dry grass and leaves, gentle airy whoosh, continuous." + AMB,
 'viento_fuerte': "Strong wind blowing through ropes and sails of a ship, full airy gusts rising and falling, whooshing air, continuous." + AMB,
 'lluvia': "Steady rain pattering on wooden planks, many clear drops, full and even, close." + AMB,
 'campo_dia': "Birds singing in a sunny tropical garden, several different small birds chirping melodiously at medium distance, leaves rustling, clear." + AMB,
 'campo_noche': "Tropical frogs croaking gently at night by a pond with a few slow crickets, rounded mellow croaks, clear and rhythmic." + AMB,
 'palmeras': "Big palm leaves swaying and rustling in the wind, clear dry swishing of fronds, close." + AMB,
 'gaviotas': "Seagulls calling over a harbour, a few clear mellow calls one after another with pauses between them." + AMB,
 'bodega': "Old wooden ship creaking as it rocks, clear slow creaks of timber beams and water sloshing outside the hull, heard from inside the cabin." + AMB,
 'fuego': "Campfire crackling: clear wood crackles and pops with flickering flames, close and cosy." + SUE,
 'taberna': "A busy old tavern: crowd of men chatting and murmuring, wooden mugs clinking on tables, chairs moving, lively but relaxed." + BUC + " Clear indoor recording. No music.",
 'plaza': "An old town market square: people chatting in the background, footsteps on stone, baskets and wooden crates set down, lively but relaxed." + BUC + " Clear outdoor recording. No music, no engines.",
 'paso_madera_pie': "Barefoot person walking on a wooden floor, clear separate footsteps, skin slapping gently on wood planks, one step after another." + SUE,
 'paso_piedra_pie': "Barefoot person walking on stone tiles, clear separate footsteps, skin slapping gently on stone, one step after another." + SUE,
 'crujido_casco': "Old wooden beam creaking and groaning as it bends, a slow stretched wood creak, clear and detailed." + REP + SUE,
 'crujido_cabo': "Thick rope creaking and stretching under heavy load, a slow fibrous squeak, clear and loud." + REP + SUE,
 'cabo_corre': "Rope sliding fast through hands and over wood, clear fibrous rubbing sound, loud and close." + BUC + SUE,
 'escala': "Rope ladder creaking under a climbing person, clear rope squeaks and hands grabbing the rope, loud and close." + SUE,
 'nado': "Person swimming in a pool with slow strokes, clear water splashes and trickles, loud and close." + BUC + SUE,
 'paso_arena': "Footsteps walking on dry sand, clear crunchy grains at every step, loud and close, one step after another." + SUE,
 'vela_flamea': "Large canvas flag flapping in strong wind, clear cloth flutter and snaps, loud and close." + BUC + SUE,
 'vela_hincha': "A large canvas sheet snapping open in the wind, a clear full cloth whoosh and flap, loud and close." + REP + SUE }
for q in L:
    if q['nombre'] in OTRA: q['prompt'] = OTRA[q['nombre']]; q['negativo'] = NO if q['nombre'] not in ('taberna', 'plaza') else MUR + ', low rumble, bass rumble, hum'
e = dict(proyecto='kinhold2', negativo="music, melody, singing, speech, talking, human voice, shrill, piercing, screeching, squealing, whistling, ringing, hiss, beeping, electronic, 8-bit, engine, traffic, distorted, clipping, low quality", sonidos=L)
assert len({q['nombre'] for q in L}) == len(L)
json.dump(e, open('kinhold2.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1); print(len(L), 'sonidos')
