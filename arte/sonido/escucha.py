"""La página para que valravnx escuche los sonidos tal como van en el juego: python3 arte/sonido/escucha.py <encargo.json>... <salida.html>
Saca los archivos de rec/sonido y los niveles de mezcla.js. Lleva todo dentro: se abre sin red."""
import json, re, struct, sys, base64
from pathlib import Path
R = Path(__file__).resolve().parents[2]; MZ = (R / 'src/juego/sonido/mezcla.js').read_text(encoding='utf8'); N = {}
for f in sys.argv[1:-1]:
    for s in json.loads(Path(f).read_text(encoding='utf8'))['sonidos']: N[s['nombre']] = (N.get(s['nombre'], (0, s['seccion']))[1], s['para']) if s['nombre'] in N else (s['seccion'], s['para'])
SEG = set(re.findall(r"'(\w+)'", MZ.split('SEGUIDOS = new Set(')[1].split(')')[0])); DB = {k: float(v) for k, v in re.findall(r"(\w+): \[(-\d+), '", MZ)}; D = {}
for b in sorted((R / 'rec/sonido').glob('*.bin')):
    q = b.read_bytes(); n = struct.unpack('<I', q[:4])[0]
    for k, L in json.loads(q[4:4 + n]).items(): D[k] = dict(db=DB[k], s=int(k in SEG), dura=[l[2] for l in L], a=[base64.b64encode(q[4 + n + o:4 + n + o + t]).decode() for o, t, _ in L])
ORD = ['Ambiente', 'Pasos', 'Barco', 'Faenas', 'Carga', 'Pueblo', 'Menús', 'Dados', 'Pulso', 'Cartas', 'Sable', 'Pesca', 'Astillero', 'Cañones']; SE = {}
for k in D: SE.setdefault(N.get(k, ('Otros', k))[0], []).append([k, N.get(k, ('', k))[1]])
SE = [[s, SE[s]] for s in sorted(SE, key=lambda s: ORD.index(s) if s in ORD else 99)]
ESC = [['En el muelle', [['mar_calma', .6], ['muelle_agua', .9], ['viento_suave', .5], ['campo_dia', .25]], [['gaviotas', 9], ['crujido_cabo', 7], ['paso_madera_pie', .55]]], ['En la plaza', [['plaza', 1], ['campo_dia', .6], ['palmeras', .5], ['viento_suave', .3]], [['gallinas', 11], ['yunque', 8], ['paso_piedra', .55]]], ['Navegando con brisa', [['mar_brisa', 1], ['estela', .9], ['viento_suave', .9]], [['crujido_casco', 5], ['crujido_cabo', 7], ['proa_ola', 8]]], ['Temporal', [['mar_temporal', 1], ['viento_fuerte', .95], ['lluvia', 1], ['estela', .9]], [['trueno', 14], ['proa_ola', 5], ['crujido_casco', 4]]], ['En la taberna', [['taberna', 1], ['fuego', .9]], [['jarra', 4]]], ['De noche en la playa', [['orilla', 1], ['campo_noche', .8], ['palmeras', .5]], [['paso_arena', .6]]], ['Duelo a sable', [['mar_calma', .4]], [['sable_aire', 1.1], ['sable_para', 1.7], ['sable_toca', 4.5]]], ['Combate', [['mar_brisa', .8], ['viento_suave', .8]], [['canonazo', 6], ['canonazo_lejos', 5], ['bala_agua', 4.3], ['bala_casco', 7], ['ataca', 3]]]]
H = (Path(__file__).parent / 'escucha.html').read_text(encoding='utf8').replace('/*DATOS*/', 'const D=' + json.dumps(D, separators=(',', ':')) + ',SE=' + json.dumps(SE, ensure_ascii=False) + ',ESC=' + json.dumps(ESC, ensure_ascii=False) + ';'); Path(sys.argv[-1]).write_text(H, encoding='utf8'); print(len(D), 'sonidos', round(len(H) / 1e6, 1), 'MB')
