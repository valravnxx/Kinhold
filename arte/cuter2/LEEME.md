# El cúter (desde el 30 dic 2026, noche)
Con la calidad del pueblo. Sustituye a `arte/cuter`, que se queda para `cuter.json`: las formas del casco son las mismas (`forma.py`), así que choques, puestos, flotación y servidor no cambian.
Orden, desde esta carpeta (Python con numpy, scipy, Pillow y bpy; `npm i -g gltfpack`):
1. `python3 texturas_barco.py`: los 12 materiales → `tex/obra_*.webp` (copiarlos a `rec/`; los `_m` son los del móvil).
2. `python3 barco.py`: casco, cubierta, interior y palo → `rec/cuter.glb` (cerca, PC), `cuter_medio.glb` (móvil y barcos de los demás) y `cuter_ligero.glb` (75 a 520 m). Tiene que decir `abiertas 0`.
3. `python3 lejos.py` → `rec/cuter_lejos.glb`.
4. `python3 blend.py "Cuter nuevo.blend"`: el mismo barco para Blender.
Lo que se mueve está en el juego: `src/juego/aparejo.js` (velas y cabos), `barco_vista.js` (niveles, faroles, aguja), `pintura.js` (material `obra`), `graciosos.js` (humo).
Capas (uv1.x): 0 roble, 1 cubierta, 2 pintada, 3 brea, 4 hierro, 5 bronce, 6 cabo, 7 lona, 8 lana, 9 ladrillo, 10 liso, 11 cobre, 12 vidrio, 13 luz.
Un aro hueco se hace con `anillo()`, nunca con `torno()`: `torno()` le pone tapas y tapa lo que haya dentro.
