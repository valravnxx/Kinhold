"""De las tomas de la IA (sonido_ia/salida/kinhold2) a los paquetes del juego (rec/sonido/*.bin).
   python3 arte/sonido/prepara.py <carpeta de tomas> [--mide]
1. Limpia: quita el siseo y el retumbe, rebaja los pitidos fijos y lo que hiere (3-7 kHz) cuando sobresale del resto.
2. Golpes: corta cada repetición de la toma, desecha las que no valen y deja las mejores. Seguidos: busca el trozo más parejo y lo empalma consigo mismo sin que se note.
3. Nivela todo a la misma sonoridad (en mezcla.js se decide cuánto suena cada uno) y lo guarda en MP3 mono, que abren todos los navegadores.
Con --mide escribe además medidas.json: con eso se elige, y se decide qué hay que volver a pedir."""
import json, re, struct, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, stft, istft, resample_poly, find_peaks
AQUI = Path(__file__).resolve().parent; RAIZ = AQUI.parents[1]; SR = 48000
MZ = (RAIZ / 'src/juego/sonido/mezcla.js').read_text(encoding='utf8')
SEG = set(re.findall(r"'(\w+)'", MZ.split('SEGUIDOS = new Set(')[1].split(')')[0]))
PAQ = {k: re.findall(r"'(\w+)'", v) for k, v in re.findall(r"(\w+): \[((?:'\w+'(?:, )?)+)\]", MZ.split('PAQUETES = {')[1].split('};')[0])}
AJ = json.loads((AQUI / 'ajustes.json').read_text(encoding='utf8')) if (AQUI / 'ajustes.json').exists() else {}   # a mano: { nombre: { fuera: [tomas], max: n, largo: s, grave: Hz, agudo: Hz, tono: 1 normal, menos es más grave, floja: true si se quiere aunque venga baja, ancho: true si el seguido es muy desigual, corta: true si la toma no para y hay que trocearla, agudos: cuánto se deja mandar a lo agudo (0,5) } }
LARGO = dict(trueno=9, campana=6, gaviotas=5, gallinas=4, yunque=4, buey=3.5, canonazo=4.5, canonazo_lejos=6, bala_casco=3, bala_agua=3.5, chapuzon=2.8, ancla_agua=3, proa_ola=3, crujido_casco=2.6, crujido_cabo=2, vela_baja=2.4, vela_sube=1.6, arrima=2.4, chorro=2, remo=1.9, cubo_agua=2.2, escurre=2.2, mapa=1.5, pluma=1.2, tabla_dobla=1.9, red_agua=2.2, bote_agua=2.2, potala=2, carga_golpe=1.8, sable_saca=1.2, timon=1.7, raja=1.1, puerta_abre=1.5, puerta_cierra=1.3, resbalon=1.5, bomba=1.5, molinete=1.1, canon_rueda=1.8, bala_coge=1.8, romana=1.6, dados_vaso=1.1, dados_caen=1.2)
CORTO = {**{k: .42 for k in ('paso_madera_pie', 'paso_madera', 'paso_piedra_pie', 'paso_piedra', 'paso_tierra', 'paso_arena', 'paso_hierba')}, 'toque': .2, 'mazo': .5, 'azuela': .6, 'vuelta_cabo': .5, 'hilo_red': .4, 'dado_rompe': .6, 'estopa': .45}
def db(x): return 20 * np.log10(max(float(x), 1e-9))
def rms(x): return float(np.sqrt(np.mean(x ** 2) + 1e-12))
def paso(x, f, t): return sosfiltfilt(butter(2, f, t, fs=SR, output='sos'), x)
def sonoridad(x):   # parecida a la del oído: pesa menos los graves hondos y algo más los medios-agudos; por ventanas, sin contar los silencios
    y = paso(x, 90, 'highpass'); y = y + .5 * paso(y, 1700, 'highpass'); n = int(.1 * SR); v = np.array([rms(y[i:i + n]) for i in range(0, max(1, len(y) - n + 1), n // 2)]); v = v[v > v.max() * .1]; return db(np.sqrt(np.mean(v ** 2)))
def bandas(x):
    f, _, Z = stft(x, SR, nperseg=2048); P = (np.abs(Z) ** 2).mean(1); t = P.sum() + 1e-20; return f, P, {k: float(P[(f >= a) & (f < b)].sum() / t) for k, (a, b) in dict(grave=(0, 250), medio=(250, 2000), hiere=(2500, 7000), fino=(7000, 24000)).items()}
def limpia(x, n):
    a = AJ.get(n, {}); x = paso(x - x.mean(), a.get('grave', 38), 'highpass'); x = paso(x, a.get('agudo', 12500), 'lowpass')
    f, t, Z = stft(x, SR, nperseg=2048, noverlap=1536); A = np.abs(Z); med = np.sqrt((A ** 2).mean(1)) + 1e-9
    # pitidos: rayas estrechas que sobresalen más de 11 dB de sus vecinas, todo el rato
    L = 20 * np.log10(med); S = np.array([np.median(L[max(0, i - 14):i + 15]) for i in range(len(L))]); g = np.ones(len(L)); hot = (f > 700) & (L - S > 11); pit = int(hot.sum())
    fijo = np.array([np.mean(A[i] > .35 * A[i].max()) for i in range(len(f))]); hot &= fijo > .30; g[hot] = 10 ** (-(L[hot] - S[hot]) * .8 / 20)
    # lo que hiere: en cada momento, 2,8-7,5 kHz no pasa de un tanto de lo de debajo
    b = (f > 2800) & (f < 7500); c = (f > 200) & (f < 2800); eb = np.sqrt((A[b] ** 2).sum(0)); ec = np.sqrt((A[c] ** 2).sum(0)) + 1e-9; k = a.get('hiere', .42); q = np.minimum(1, (k * ec + 1e-9) / (eb + 1e-9)) ** .75; q = np.convolve(q, np.ones(5) / 5, 'same')
    G = np.outer(g, np.ones(A.shape[1])); rampa = np.clip((f - 2200) / 1400, 0, 1)[:, None]; G *= 1 - rampa * (1 - q[None, :]) * .92
    if n not in SEG and not a.get('corta'):   # el fondo de las tomas sueltas: se baja lo que haya en los silencios
        e = np.sqrt((A ** 2).sum(0)); qu = e <= np.percentile(e, 15); ru = A[:, qu].mean(1) * 1.6 if qu.sum() > 3 else 0; G *= np.clip(1 - ru[:, None] / (A + 1e-9), .12, 1) if qu.sum() > 3 else 1
    _, y = istft(Z * G, SR, nperseg=2048, noverlap=1536); return y[:len(x)], pit
def golpes(x, n):
    """las repeticiones de la toma: desde donde sube de golpe hasta que se apaga"""
    h = int(.005 * SR); e = np.sqrt(np.convolve(x ** 2, np.ones(h * 2) / (h * 2), 'same'))[::h]; es = np.convolve(e, np.ones(5) / 5, 'same'); suelo = np.percentile(es, 20); pico = np.percentile(es, 99.3); um = max(pico * .16, suelo * 3.2); mx = LARGO.get(n, CORTO.get(n, .95)); mx = AJ.get(n, {}).get('largo', mx)
    junta = int({True: .2, False: .32}[n in CORTO] / .005) if mx < 1.3 else int(min(.55, mx * .3) / .005); R = []; i = 0
    while i < len(es):
        if es[i] < um: i += 1; continue
        j = i; u = i
        while j < len(es) and j - u <= junta and j - i < mx / .005:
            if es[j] > um * .55: u = j
            j += 1
        a = i
        while a > 0 and es[a] > max(pico * .03, suelo * 1.15) and i - a < 30: a -= 1
        b = min(u + int(.18 / .005), len(es)); k = b
        while k < len(es) and es[k] > max(pico * .012, suelo * 1.1) and k - i < mx / .005: k += 1
        R.append((a * h, min(k * h, a * h + int(mx * SR), len(x)))); i = max(k, u + 1)
    S = []
    for a, b in R:
        y = x[max(0, a - int(.004 * SR)):b].copy()
        if len(y) < .05 * SR: continue
        p = np.abs(y).max(); f1 = int(.003 * SR); f2 = min(len(y) // 2, int((.06 if n in CORTO else .16) * SR)); y[:f1] *= np.linspace(0, 1, f1); y[-f2:] *= np.cos(np.linspace(0, np.pi / 2, f2)) ** 2; S.append((y, p, a == 0 and es[0] > um, b >= len(x) - h))
    return S
GRAVES = {'trueno', 'canonazo', 'canonazo_lejos', 'bala_casco', 'viento_fuerte', 'mar_temporal', 'carreta'}   # los que sí viven abajo
def cuerpo(y, n):
    """muchas tomas salen como puro retumbe, que en un móvil no se oye: se baja lo hondo hasta que se oiga la madera o la piedra"""
    if n in GRAVES: return y
    for f in (70, 110, 150):
        b = bandas(y)[2]
        if b['grave'] < .72: break
        y = paso(y, f, 'highpass')
    return y
def suaviza(y, n):
    """que nada pinche: si lo agudo manda, se inclina poco a poco hacia lo grave (una caída suave, no un corte) hasta que deje de mandar"""
    tope = AJ.get(n, {}).get('agudos', .5)
    for fc in (0, 6500, 5000, 3800, 2900, 2200, 1700, 1300):
        z = sosfiltfilt(butter(1, fc, 'lowpass', fs=SR, output='sos'), y) if fc else y; b = bandas(z)[2]
        if b['hiere'] + 1.3 * b['fino'] <= tope: break
    return z
def corta(y, n, toma):   # de una toma que no para (un chorro), golpes sueltos con su entrada y su salida
    d = int(LARGO.get(n, 1.5) * SR); R = []
    for a in range(int(.6 * SR), len(y) - d, int(d * 1.3)): z = y[a:a + d].copy(); i = int(.06 * SR); o = int(.45 * d); z[:i] *= np.linspace(0, 1, i) ** 2; z[-o:] *= np.cos(np.linspace(0, np.pi / 2, o)) ** 2; R.append((z, np.abs(z).max(), False, False))
    return R
def nota(y, n=''):   # cuanto más bajo, mejor: lo que hiere, los agudos finos, lo que salta y lo que es solo retumbe
    _, _, b = bandas(y); return b['hiere'] * 2.2 + b['fino'] * 3 + (0 if n in GRAVES else max(0, b['grave'] - .6) * 2.5) + max(0, db(np.abs(y).max()) - db(rms(y)) - 20) * .03
def bucle(x, n):
    L = len(x); mar = int(1.2 * SR); x = x[int(.35 * SR):L - int(.35 * SR)] if L > 4 * SR else x; v = int(.25 * SR); e = np.array([rms(x[i:i + v]) for i in range(0, len(x) - v, v)]); q = np.median(e); an = AJ.get(n, {}).get('ancho'); ok = (e > q * (.1 if an else .38)) & (e < q * (9 if an else 2.7)); me = (0, 0); i = 0
    while i < len(ok):
        if not ok[i]: i += 1; continue
        j = i
        while j < len(ok) and ok[j]: j += 1
        if j - i > me[1] - me[0]: me = (i, j)
        i = j
    a, b = me[0] * v, min(len(x), me[1] * v + v); tr = x[a:b]; tope = AJ.get(n, {}).get('largo', 20 if n not in ('fregar', 'lija', 'brea', 'cabo_corre', 'barril_rueda', 'aparejo', 'red_cobra', 'peces', 'agua_caliente') else 9); tr = tr[:int((tope + 1.2) * SR)]
    if len(tr) < 2.5 * SR: return None
    # el nivel, más parejo, para que no se note la vuelta
    w = int(.8 * SR); en = np.sqrt(np.convolve(tr ** 2, np.ones(w) / w, 'same')) + 1e-6; m = np.median(en); k = .5 if n not in ('mar_temporal', 'mar_brisa', 'orilla', 'mar_calma', 'taberna', 'plaza', 'fuego', 'campo_dia', 'campo_noche') else .25; k = .75 if an else k; tr = tr * np.clip((m / en) ** k, .5, 1.9)
    f = min(mar, len(tr) // 4); N = len(tr) - f; y = tr[:N].copy(); t = np.linspace(0, 1, f); c = np.corrcoef(tr[:f], tr[N:N + f])[0, 1]; A, B = (np.sin(t * np.pi / 2), np.cos(t * np.pi / 2)) if abs(c) < .5 else (t, 1 - t); y[:f] = tr[:f] * A + tr[N:N + f] * B; return y
def mp3(y, n):
    k = '80k' if n in SEG else '96k'
    with tempfile.TemporaryDirectory() as d:
        sf.write(f'{d}/a.wav', np.clip(y, -1, 1), SR, subtype='PCM_16'); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{d}/a.wav', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', k, f'{d}/a.mp3'], check=True); return Path(f'{d}/a.mp3').read_bytes()
def main():
    D = Path(sys.argv[1]); mide = '--mide' in sys.argv; T = {}; M = {}; falta = []
    for f in sorted(D.glob('*.wav')):
        m = re.fullmatch(r'(\w+)_(\d+)', f.stem)
        if m: T.setdefault(m[1], []).append((int(m[2]), f))
    sale = {}
    for n in sorted({q for l in PAQ.values() for q in l}):
        L = [(k, f) for k, f in T.get(n, []) if k not in AJ.get(n, {}).get('fuera', [])]; C = []; info = []
        for k, f in L:
            x, sr = sf.read(f, dtype='float64'); x = x.mean(1) if x.ndim > 1 else x
            if sr != SR: x = resample_poly(x, SR, sr)
            if AJ.get(n, {}).get('tono'): t_ = AJ[n]['tono']; x = resample_poly(x, 100, round(100 * t_))
            if np.abs(x).max() < .004 and not AJ.get(n, {}).get('floja'): info.append(dict(toma=k, muda=True)); continue
            _, _, b0 = bandas(x); y, pit = limpia(x, n); y = cuerpo(y, n); v = int(.02 * SR); ev = np.array([rms(y[i:i + v]) for i in range(0, len(y) - v, v)]); fuerte = db(np.percentile(ev, 99)); floja = fuerte < -52 and not AJ.get(n, {}).get('floja')   # casi muda: al subirla solo se oiría el fondo
            if floja: info.append(dict(toma=k, floja=round(fuerte, 1))); continue
            y = suaviza(y, n); _, _, b1 = bandas(y); q = [] if n in SEG else corta(y, n, k) if AJ.get(n, {}).get('corta') else golpes(y, n); info.append(dict(toma=k, nivel=round(db(rms(x)), 1), pitidos=pit, antes={a: round(v, 3) for a, v in b0.items()}, despues={a: round(v, 3) for a, v in b1.items()}, trozos=len(q)))
            if n in SEG: z = bucle(y, n); (C.append((nota(z, n), k, z)) if z is not None else None)
            else:
                P = np.median([p for _, p, _, _ in q]) if q else 0
                for z, p, ini, fin in q:
                    if p > P * .35 and not ini and not (fin and len(q) > 1) : C.append((nota(z, n) + .15 * abs(np.log2(p / P)), k, z))
                if not C and q: C = [(nota(z, n), k, z) for z, *_ in q]
        if not C: falta.append(n); M[n] = info; continue
        C.sort(key=lambda q: q[0]); mx = AJ.get(n, {}).get('max', 1 if n in SEG else 8 if n.startswith('paso') else 5); E = [q[2] for q in C[:mx]]; R = []
        for y in E:
            obj = -24. ; y = y * 10 ** ((obj - sonoridad(y)) / 20); p = np.abs(y).max()
            if p > .7: y = np.tanh(y / p * 1.3) / np.tanh(1.3) * min(p, .84)   # el pico, redondeado: sin chasquido
            dura = len(y) / SR
            if n in SEG: k = int(.35 * SR); y = np.r_[y, np.tile(y, 1 + k // len(y))[:k]]   # un poco más de vuelta: el MP3 añade un silencio al principio y se entra pasado él
            R.append((mp3(y, n), round(dura, 5), y))
        sale[n] = R; M[n] = dict(tomas=info, quedan=len(R), elegidas=[q[1] for q in C[:mx]], dura=[r[1] for r in R], nota=[round(q[0], 3) for q in C[:mx]], final={k: round(v, 3) for k, v in bandas(np.concatenate([r[2] for r in R]))[2].items()})
    O = RAIZ / 'rec/sonido'; O.mkdir(parents=True, exist_ok=True); tot = 0
    for p, l in PAQ.items():
        I = {}; B = b''
        for n in l:
            if n in sale: I[n] = []; [(I[n].append([len(B) + sum(len(z[0]) for z in sale[n][:i]), len(r[0]), r[1]])) for i, r in enumerate(sale[n])]; B += b''.join(r[0] for r in sale[n])
        if not I: (O / f'{p}.bin').unlink(missing_ok=True); continue
        j = json.dumps(I, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4); (O / f'{p}.bin').write_bytes(struct.pack('<I', len(j)) + j + B); tot += len(B); print(f'{p:10s} {len(I):3d} sonidos {len(B) / 1024:7.0f} KB')
    print('total', round(tot / 1e6, 2), 'MB; sin tomas:', ' '.join(falta) or 'ninguno')
    if mide: (D / 'medidas.json').write_text(json.dumps(M, ensure_ascii=False, indent=1), encoding='utf8')
if __name__ == '__main__': main()
