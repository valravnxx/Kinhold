# El sonido dentro del juego: se hace cada cosa y se mira si suena lo que toca, y solo eso. Con --rompe, sin paquetes, tiene que fallar.
# PAGINA=http://localhost:8000/jugar/demo/vN.html python3 pruebas/sonido.py [movil] [--rompe]
import sys, time, os; sys.path.insert(0, 'pruebas')
from playwright.sync_api import sync_playwright
mo = 'movil' in sys.argv; mal = []
def di(n, si, extra=''): print('bien' if si else 'MAL ', n, extra, flush=True); (None if si else mal.append(n))
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required']); c = b.new_context(locale='es-ES', viewport=dict(width=390 if mo else 900, height=700), has_touch=mo, is_mobile=mo); g = c.new_page(); err = []
    g.on('console', lambda m: err.append(m.text) if m.type in ('error', 'warning') and ('sonido' in m.text or m.type == 'error') else None); g.on('pageerror', lambda e: err.append('ERR ' + str(e)))
    if '--rompe' in sys.argv: g.route('**/sonido_*', lambda r: r.abort())
    g.goto(os.environ['PAGINA'] + '?foto&flota&entra&calidad=' + ('baja' if mo else 'minima')); g.wait_for_function('window.LISTO', timeout=240000); g.evaluate('window.MARCHA=1;window.MUDO=1;window.T=500;0'); g.mouse.click(5, 300); g.evaluate("""window.pasa=async(s,f)=>{const E=()=>K.estadoSon();for(let i=0;i<s*20;i++){T+=.05;f&&f(i);K.cuadro(.05,T);if(i%2)await new Promise(q=>setTimeout(q,18));}return E()};
      window.antes={};window.nuevo=()=>{const v=K.estadoSon().veces,o={};for(const k in v)if(v[k]!==antes[k])o[k]=v[k]-(antes[k]||0);antes={...v};return o};
      window.pon=(x,z,y=0)=>{K.red.mundo.m_paso=()=>{};K.al({tipo:'sitio',marco:'p0',x:x+2,z,nivel:'cubierta',y:y+1.68});K.al({tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y:y+1.68});};0""")
    P = lambda s, f='null': g.evaluate(f'(async()=>await pasa({s},{f}))()'); N = lambda: g.evaluate('nuevo()')
    P(2); g.wait_for_timeout(5000); e = P(3); print(e['ctx'], e['paquetes'], e['seguidos']); di('el contexto marcha', e['ctx'] == 'running'); di('paquete base abierto', e['clips'] >= 25, e['clips']); ids = [q[1] for q in e['seguidos']]; di('se oye el mar en el puerto', any(i.startswith('mar_') for i in ids)); N()
    # pasos por cada suelo, quieto en silencio
    anda = "(i=>{K.tec.add(i%80<40?'KeyW':'KeyS');K.tec.delete(i%80<40?'KeyS':'KeyW')})"; quieto = "(()=>K.tec.clear())"
    for n, x, z, q in [('muelle', 0, 30, 'paso_madera'), ('plaza', 0, -7, 'paso_piedra'), ('playa', -50, -5, 'paso_arena'), ('huertas', -20, -58, 'paso_hierba')]:
        g.evaluate(f'pon({x},{z})'); P(.5, quieto); N(); P(5, anda); v = N(); ps = {k: w for k, w in v.items() if k.startswith('paso')}; t = sum(w for k, w in ps.items() if k.startswith(q)); di(f'pasos en {n}', t >= 6 and t <= 24, ps); P(1, quieto); N(); P(3, quieto); v = N(); di(f'quieto en {n}, sin pasos míos', sum(w for k, w in v.items() if k.startswith('paso')) < 7, v)
    # taberna
    g.evaluate("(()=>{const E=K.pueblo.EDI?.find(e=>e.c.c==='taberna'),c=K.pueblo.EDI?E.c:null;const a=-1.6,b=-3,co=Math.cos(c.ry),s=Math.sin(c.ry);pon(c.x+a*co+b*s,c.z-a*s+b*co)})()"); g.wait_for_timeout(2500); P(4, quieto); e = P(2, quieto); di('dentro de la taberna se oye', any(q[1] == 'taberna' and q[2] > .3 for q in e['seguidos']), e['seguidos'])
    # San Telmo: las calles son de piedra, y su taberna también suena
    for n, x, z, q in [('la calle Real', 0, -40, 'paso_piedra'), ('la plaza mayor', 0, -76, 'paso_piedra'), ('el muelle de la flota', 56, 40, 'paso_madera'), ('las huertas de San Telmo', 24, -160, 'paso_hierba')]:
        g.evaluate(f"(()=>{{const q=K.PUERTOS[5].pueblo,y=1.68+q.piso({x},{z},Math.max(q.alt({x},{z}),0)+.4);for(const d of [2,0])K.al({{tipo:'sitio',marco:'p5',x:{x}+d,z:{z},nivel:'cubierta',y}})}})()"); P(.5, quieto); N(); P(5, anda); v = N(); ps = {k: w for k, w in v.items() if k.startswith('paso')}; di(f'pasos en {n}', sum(w for k, w in ps.items() if k.startswith(q)) >= 6, ps)
    g.evaluate("(()=>{const c=K.PUERTOS[5].pueblo.CASAS.find(c=>c.c==='s_taberna');for(const d of [2,0])K.al({tipo:'sitio',marco:'p5',x:c.cx+d,z:c.cz,nivel:'cubierta',y:1.68+c.y})})()"); g.wait_for_timeout(2500); P(4, quieto); e = P(2, quieto); di('dentro de la taberna de San Telmo se oye', any(q[1] == 'taberna' and q[2] > .3 for q in e['seguidos']), e['seguidos'])
    # a bordo, navegando, con temporal
    g.evaluate("K.abordoFlota(K.red.mundo,K.red.yo,'f1',1.3,-1.2);(()=>{const j=K.red.yo;K.red.mundo.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel})})()"); P(3); g.wait_for_timeout(4000); N(); e = P(25); v = N(); print('navegando', v, e['seguidos']); di('el agua que corta', any(q[1] == 'estela' for q in e['seguidos'])); di('crujen casco y cabos', v.get('crujido_casco', 0) + v.get('crujido_cabo', 0) >= 2); di('sin agobiar: menos de 3 golpes por segundo', sum(v.values()) < 75, sum(v.values()))
    g.evaluate("K.red.mundo.tiempo={de:'temporal',a:'temporal',t:-999};K.al({tipo:'mar',tiempo:{de:'temporal',a:'temporal',t:-999}})"); P(6); g.wait_for_timeout(3000); e = P(14); ids = {q[1]: q[2] for q in e['seguidos']}; di('temporal: mar, viento y lluvia', ids.get('mar_temporal', 0) > .3 and ids.get('lluvia', 0) > .1, e['seguidos']); v = N(); di('la proa golpea la ola', v.get('proa_ola', 0) >= 1, v)
    # lo que avisa el servidor
    for m, s in [("{tipo:'cae',id:K.co.yo}", 'resbalon'), ("{tipo:'hecha',c:5}", 'monedas'), ("{tipo:'ola',nave:K.act.id,s:1}", 'proa_ola'), ("{tipo:'pide',nombre:'Ana',nave:K.act.id}", 'aviso'), ("{tipo:'chorro',nave:K.act.id}", 'chorro')]: g.evaluate(f'K.al({m})'); P(.2); v = N(); di('aviso ' + s, v.get(s, 0) == 1, v)
    # combate, heridos y pulsos: lo que avisa el servidor
    g.evaluate("K.al({tipo:'tiro',nave:K.act.id,i:0,ev:'tiro',n:1,falta:null,quien:'x',az:0,el:0});K.al({tipo:'pulso',s:'zz',e:'anima'});K.tocaSon('mazo');0"); g.wait_for_timeout(3000); N()
    for m, s in [("{tipo:'tiro',nave:K.act.id,i:0,ev:'tiro',n:1,falta:null,quien:'x',az:0,el:0}", 'canonazo'), ("{tipo:'tiro',nave:K.act.id,i:0,ev:'cebo',n:0,falta:'x',quien:'x',az:0,el:0}", 'mecha'), ("{tipo:'choque',a:K.act.id,b:'x',x:K.act.b.x+2,z:K.act.b.z,f:4}", 'bala_casco'), ("{tipo:'choque',a:K.act.id,b:'x',x:K.act.b.x+2,z:K.act.b.z,f:1}", 'crujido_casco'), ("{tipo:'plof',id:1,x:K.act.b.x+20,z:K.act.b.z}", 'bala_agua'), ("{tipo:'herido',id:K.co.yo,v:2,g:0}", 'cae_pies'), ("{tipo:'herido',id:K.co.yo,v:0}", None), ("{tipo:'pulso',s:'zz',e:'mesa',est:'juego',as:[K.co.yo,null],sem:1,t0:0,r:[0,0],b:0}", 'coge_bulto'), ("{tipo:'pulso',s:'zz',e:'mesa',est:'fin',como:'tumba',gana:0,as:[K.co.yo,null],sem:1,t0:0,r:[0,0],b:0}", 'barril_pon')]:
        g.evaluate(f'K.al({m})'); P(.6); v = N()
        if s: di('aviso de combate o pulso: ' + s, v.get(s, 0) == 1, v)
    g.evaluate("K.al({tipo:'pulso',s:'zz',e:'mesa',est:'libre',as:[null,null]})")
    # cada sonido de la mezcla existe y se puede tocar
    g.evaluate("K.tocaSon('canonazo')"); P(.3); g.wait_for_timeout(2500); v = g.evaluate("['dado_rompe','sable_para','potala','azuela','mazo','remo'].map(n=>K.tocaSon(n))"); g.wait_for_timeout(4000); v = g.evaluate("['dado_rompe','sable_para','potala','azuela','mazo','canonazo'].map(n=>[n,K.tocaSon(n,null,{siempre:1})])"); di('los paquetes sueltos se bajan al pedirlos', all(q[1] for q in v), v)
    di('sin errores', not err, err[:4]); b.close()
print('FALLA: ' + ', '.join(mal) if mal else 'TODO BIEN'); sys.exit(bool(mal))
