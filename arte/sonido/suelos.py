"""Qué se pisa en cada puerto: de los pesos de rec/terreno_*.bin a casillas de dos metros, src/juego/sonido/suelos.json. Repetir si cambia un terreno o hay un puerto nuevo.
Filas de z = -130 a 130 (San Telmo, desde -200) y columnas de x = -230 a 230; p piedra, t tierra, a arena, h hierba; cada tramo, letra y cuántas."""
import json, struct, numpy as np
from itertools import groupby
from pathlib import Path
from scipy.spatial import cKDTree
R = Path(__file__).resolve().parents[2]; o_ = {}; DESDE = {'S': -200}
for f in sorted((R / 'rec').glob('terreno_*.bin')):
    id = f.stem[-1]; X, Z = np.meshgrid(np.arange(-230, 231, 2), np.arange(DESDE.get(id, -130), 131, 2)); b = f.read_bytes(); nv, nt = struct.unpack('<II', b[:8]); o = 8; P = np.frombuffer(b, '<f4', nv * 3, o).reshape(-1, 3); o += nv * 18; W = np.frombuffer(b, 'u1', nv * 4, o).reshape(-1, 4) / 255; o += nv * 4; o += -o & 3; o += nt * 12; M = np.frombuffer(b, 'u1', nv * 4, o).reshape(-1, 4) / 255 if len(b) >= o + nv * 4 else np.zeros((nv, 4))
    i = cKDTree(P[:, [0, 2]]).query(np.c_[X.ravel(), Z.ravel()])[1]; w, m = W[i], M[i]; c = np.where(m[:, 0] > .5, 'a', np.where((w[:, 2] > .5) | (w[:, 0] > .5), 'p', np.where((w[:, 1] < .4) | (m[:, 1] > .6), 'h', 't')))
    if id == 'S':   # la ciudad: el empedrado, las losas del malecón y las de la plaza son piezas sueltas (ancho y fondo de cada una)
        for k, (an, fo) in dict(s_cb=(6, 5), s_ca=(6, 5), s_cx=(6, 6), s_cr=(8, 5), s_ml=(6, 6.6), s_pl=(6.6, 6.4), s_pq=(6.6, 6.4)).items():
            for q in json.loads((R / 'rec/pueblo_casas_S.json').read_text())['repite'][k]: dx, dz, co, se = X.ravel() - q[0], Z.ravel() - q[2], np.cos(q[3]), np.sin(q[3]); c[(abs(dx * co - dz * se) <= an / 2 + .6) & (abs(dx * se + dz * co) <= fo / 2 + .6)] = 'p'
    o_[id] = ''.join(k + (str(n) if n > 1 else '') for k, n in ((k, len(list(g))) for k, g in groupby(c))); print(f.stem, {k: int((c == k).sum()) for k in 'ptah'}, len(o_[id]))
(R / 'src/juego/sonido/suelos.json').write_text(json.dumps(o_, separators=(',', ':')))
