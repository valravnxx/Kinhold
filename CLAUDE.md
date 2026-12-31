# Kinhold 2 — reglas de trabajo

MMO de barcos para el navegador, hacia 1710, de valravnx. Kinhold 1 (medieval) está archivado entero en la rama `archivo/kinhold-1`: se consulta y se aprovecha, no se cambia ni se borra.

**El diseño y las decisiones no están aquí**: mandan en `REGISTRO.md`, en la carpeta kinhold2 del PC de valravnx. Leerlo antes de empezar, apuntar en «En curso» qué se toca y, al acabar, el historial. Trabajan varios chats a la vez.

## Dónde está cada cosa
- `src/logica/`: lógica pura, sin three.js ni red. `mundo.js` (personas, trabajos, carga, charla) y `nave.js` (un cúter, sus faenas y Mateo) son el mundo entero. Lo ejecuta el servidor y, al jugar solo, el navegador.
- `src/juego/`: lo que se ve. `red.js` (conexión), `compania.js` (los demás, sin tirones), `charla_vista.js`, `main.js`.
- La gente: `src/logica/aspecto.js` (treinta números: once de peinado, prendas y colores, nueve de cuerpo, la barba, el tono de piel y ocho de lo que va encima: chaleco, chaqueta, cuello y cabeza, cada uno con su modelo), `src/juego/gente.js` (vestir, moverse, poner las manos), `vestidor.js` (la pantalla), `vida.js`, `pelo.js` y `cuerpo.js` (salen de `03_Arte`; `cuerpo.js` da forma a cada malla con `rec/cuerpo.bin` y `rec/cuerpo_ella.bin`). `rec/marinero.glb`, `rec/marinera.glb` y `rec/pelo_*.glb` salen de `herramientas/marinero.mjs` con el kit de `03_Arte/Ropa`, los de `03_Arte/Pelo` y las posturas de trabajo de `herramientas/movimientos/trabajos.py`. Prenda nueva: su malla en el kit, una línea en `aspecto.js`, su inglés y `python3 pruebas/vestidor.py`.
- **Las prendas sueltas** (del chat de soporte, `03_Arte/Ropa/Conjuntos`; la skill `ropa-kinhold2` dice cómo se hacen): un archivo por prenda, `rec/ropa_<id>.glb`, que se baja solo si alguien la lleva. Se preparan con `node herramientas/ropa.mjs <carpeta Conjuntos> [id]` (versión de cerca y de lejos, y lo que esconden de la piel). Prenda nueva: ese paso, su opción en `PRENDAS`, seis modelos de color en `SUELTAS` (`aspecto.js`) y su inglés. Capas y qué tapa a qué: `geoS`/`geoC` en `gente.js`; el pelo bajo un sombrero, `sombrero.js`. Fotos: `[ANIM=andar] [LEJOS=1] python3 pruebas/ropa.py <salida> f0p f0_0 …`.
- **Los trabajos** (valravnx, 31 dic 2026: nadie tiene barco propio; se cogen en un tablón y se hacen las tareas que toquen): `src/logica/trabajos.js` (tipos, tareas, pagas y rutas de Mateo), `src/juego/tablon_vista.js` (las hojas y la paga), el tablón sale de `arte/tablon`. Tarea nueva: una línea en `PAGA` y en `TIPOS`, su nombre en `TAREA` y `nave.hecha('tarea', quién)` donde se termine.
- **Los barcos con itinerario** (valravnx, 31 dic 2026: que pasen a su hora, los llame alguien o no, y que se carguen y descarguen con su propia gente): `src/logica/flota.js`. Cuatro barcos fijos (`FLOTA`: nombre, patrón, tripulación, atraque) van y vienen; sale uno de cada puerto cada diez minutos (`CADA`, `TRAMO`, `VUELTA`). La salida número L de cada barco (`salidaDe`, `trabajoDe`) sale de la hora, sin guardar nada. Los jugadores se apuntan (`m_cita`) y entran en la cuadrilla cuando el barco amarra. `Tripulante` hace lo que nadie haga; viaja en la foto con id `t<barco>_<n>`. Con `flota: false` el mundo funciona como en la v10 (un barco por trabajo): solo lo usan las pruebas de faenas y las capturas (`?foto` sin `&flota`). Prueba: `prueba_flota.mjs`; fotos: `python3 pruebas/flota.py [movil] [toma]`. Un barco nuevo: una entrada en `FLOTA`, y que no comparta atraque a la misma hora.
- **La carga** (valravnx, 31 dic 2026: la que haga falta para el viaje, llevada desde los almacenes): `nuevoEncargo`, `mete` y `saca` en `trabajos.js`; cada bulto tiene su clase (barril, caja, saco, fardo; salen de `arte/carga`) y está en un solo sitio. Dónde están el tablón, el montón y quien ayuda en cada puerto: `SITIOS` en `puertos.js`. **Anselmo e Inés** (`src/logica/ayuda.js`) llevan la mitad y enseñan el camino a quien lleva menos de dos viajes; viajan en la foto como personas con id `ay0` y `ay1`, y no son jugadores: lo que cuente gente mira que el id empiece por `j`. Fotos: `python3 pruebas/carga.py [movil] [toma]`.
- **El ambiente** (niebla, rayos, motas, amanecer): `src/juego/aire.js`, del chat de modelaje; el ajuste «Ambiente» a 0 lo quita del todo.
- **El pueblo** (solo Puerto Aldaba): por dónde se anda, `src/logica/pueblo.js` con `pueblo_A.json` (choques, pisos, escaleras y alturas; lo usan el servidor y el navegador); lo que se ve, `src/juego/pueblo_vista.js` (corte por salas, puertas, hueco de la cámara) y `vecinos.js` (gente que da su vuelta según la hora del servidor). Las piezas salen de `03_Arte/Pueblo costero` con `arte/pueblo/` (`datos.py`, `empaqueta.sh`, `vecinos.mjs`) y están en `rec/pueblo*`: `_l` lejos, `_x` lejos en el móvil, `_m` de cerca, y sin letra, de cerca en calidad alta. Se bajan mientras se juega. Fotos: `python3 pruebas/pueblo.py [movil] [toma]`.
- **El cúter**: `src/juego/barco_vista.js`; velas y cabos, `aparejo.js`; sus materiales, `pinta(…, { obra })` en `pintura.js` con `rec/obra_*.webp`. Las piezas salen de `arte/cuter2` (Blender): `cuter.glb`, `cuter_medio`, `cuter_ligero` y `cuter_lejos`. La lógica del barco no depende del dibujo.
- Los nombres de los datos del corte del pueblo (`nuevoCorte`, `VISTA`) no pueden repetir los de `PU`: la luz los pisa y los tejados dejan de quitarse. Lo mira `prueba_pueblo.mjs`.
- **La maqueta** (desenfoque de miniatura): `crearRevelado` en `pintura.js`; cuánto, según dónde estés, en `main.js` (`mini`).
- `servidor/servidor.mjs`: red, disco e invitaciones. `servidor/nube/`: la máquina de Hetzner; `LEEME.md` explica cómo se pone al día.
- `arte/` genera las piezas; lo que carga el juego está en `rec/`.
- `docs/`: la web (GitHub Pages) y la demo.

- **Mesa de dados** («El viejo duende», taberna de Puerto Aldaba): `src/logica/dados.js` (asientos, apuestas, turnos y los cuatro de la taberna, que vienen andando; la suerte la echa el servidor) y `src/juego/dados_vista.js` (lo que se ve). Las reglas, en `src/logica/viejo_duende.js`. Las caídas se calculan una vez con `herramientas/dados/caidas.mjs` y van en `rec/caidas.bin`: el juego no lleva motor de física. Pruebas: `prueba_dados.mjs`, `dados.py` (capturas) y `dados_red.py` (una partida contra el servidor de verdad).

- **Subir a la cofa y aferrar**: `src/logica/jarcia.js` (la subida entera es una línea; un barco nuevo, una entrada en `DATOS`), `src/logica/arriba.js` (aferrar la mayor, solo en el bergantín) y `src/juego/alto.js`. Los escalones de los modelos salen de las mismas cifras. Pruebas: `prueba_cofa.mjs`, `prueba_aferrar.mjs`, `prueba_puestos.mjs`, `juega_cofa.py` y `barco_faenas.py <barco> [movil]` (todas las faenas, con la cámara del juego). `src/logica/prueba.js` solo lo usan las pruebas y la página suelta.

## Reglas técnicas
- **Un barco es un suelo propio.** Posición, choques y pasos, siempre en coordenadas del barco. El balanceo se pone al dibujar.
- **El mar, el viento y las rachas son función de la semilla y la hora del servidor.** Nada de olas por la red ni azar sin semilla.
- El servidor no se fía: cada paso y cada faena se comprueban con las mismas funciones que usa el navegador.
- `PROTOCOLO` (en `mundo.js`) sube cada vez que un navegador y un servidor de versiones distintas no se entenderían.
- **Las versiones son las de Kinhold 2 y empiezan en v1** (valravnx, 30 dic 2026). No seguir la cuenta de Kinhold 1.
- **Se publica sin pedir permiso** (valravnx, 30 dic 2026: «te doy el consentimiento total para subirlo automáticamente sin tenérmelo que decir, actualizando el servidor las veces que haga falta cuando toque»): cada versión acabada y probada va a `main`.
- Publicar: `node herramientas/construir.mjs web <N>` con el siguiente número, commit y push a `main`. El servidor se pone al día solo en unos minutos (se reinicia: los barcos y el dinero se guardan). Las versiones y los recursos publicados no se sobrescriben.
- Antes: `npm run pruebas`, `python3 pruebas/pareja.py` (viaje entero entre dos navegadores con red lenta) y mirar las capturas.
- Después: subir una rama `servidor-pedido/<algo>`; dice si la web y el servidor contestan.
- Invitaciones: `servidor/invitaciones.json` guarda solo la huella sha256 del código en mayúsculas. El código nunca se escribe en el repositorio. Hay además un código corto de cuatro números, que solo está en la carpeta del servidor y se cambia con `herramientas/codigo_corto.mjs` (ni él ni su huella van al repositorio: cuatro números se adivinan con la huella).
- Textos del jugador: en español en el código; su inglés, en `src/juego/idioma.js`.

## Reglas de valravnx
- El repositorio y la web son públicos: **nunca su nombre real ni datos suyos**. Se le llama «valravnx».
- Ninguna clave en archivos, chat o registros.
- Todo en español; la web, también en inglés.
- Nada de modelos de terceros, ni nombres o personajes de otras obras. Animaciones: el andar y la carga salen de una biblioteca libre (Mesh2Motion, CC0) porque valravnx los aprobó en vídeo y pidió ponerlos (31 dic); los demás movimientos los lleva el chat de consulta.
- **El jugador empieza solo con la ropa raída** (31 dic); el resto se comprará. Lo que tiene cada uno está en `j.ropa` («prenda:modelo») y lo hace cumplir el servidor (`conArmario`).
- Junto al nombre de un barco, siempre su clase (`conClase` en `barcos.js`). Más adelante, a más barco, viajes más largos y más nivel o prestigio: se diseña en otro chat.
- Mallas siempre cerradas; nada de low-poly cutre. Antes de enseñar algo, capturas de cerca de cada punto pedido y una segunda mirada aparte.
- Lo que él ya ha probado a mano no se vuelve a probar.
- Nada está atado al 100 %, pero todo cambio de lo decidido se habla antes con él.
- No publicar noticias ni avisos en Discord si no lo pide.
