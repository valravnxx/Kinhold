# Una salida de la Marina entre dos navegadores contra el servidor de verdad, con red lenta: se apuntan, embarcan, uno dispara, el otro lo ve, el corsario se hunde, cobran y vuelven. Luego otra, y se hunden ellos.
# PAGINA=http://127.0.0.1:8123/jugar/demo/v999.html python3 pruebas/salida.py -> capt/sa_<toma>_<0 PC|1 móvil>.jpg
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8197;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'30','15'],stdout=open('/tmp/sv_sa.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read());mal=0
def ok(c,t):
    global mal;mal+=not c;print('  bien' if c else '  MAL ',t,flush=True)
try:
    with sync_playwright() as p:
        G=[]
        for i,(n,w,h,mo) in enumerate((('Valravn',900,560,False),('Berta',390,780,True))):
            b,g=abre(p,w,h,f'calidad=baja&servidor=ws://127.0.0.1:{P}'+('&tactil' if mo else ''),mo,False);G.append(g);g.evaluate("window.MUDO=1;0;(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('%s')"%n);g.wait_for_function("K.co.yo&&document.documentElement.classList.contains('juega')",timeout=120000);g.evaluate("window.MUDO=0;0")
        a,b=G;foto=lambda x:[g.screenshot(path=f'capt/sa_{x}_{i}.jpg',type='jpeg',quality=88,timeout=180000) for i,g in enumerate(G)];ac=lambda g:g.evaluate("K.acciones().map(a=>a.t)")
        def haz(g,t,s=60):
            try:g.wait_for_function("t=>{const a=K.acciones().find(a=>a.t.startsWith(t));if(a)a.f();return !!a}",arg=t,timeout=s*1000,polling=250);return True
            except Exception:ok(False,'no sale «'+t+'»: '+str(ac(g)));return False
        meta=lambda g:g.evaluate("document.querySelector('#meta').textContent")
        time.sleep(3);pre('patio');time.sleep(8);foto('1_patio');print(ac(a),ac(b))
        for vez,(ruta,fin) in enumerate((('pique','El corsario se va a pique'),('apique','Tu barco se va a pique'))):
            pre('dinero') if vez==0 else 0;haz(a,'Salir a por');time.sleep(1.5);print('meta',meta(a),ac(a));haz(b,'Embarcar con');time.sleep(1.5);print('meta',meta(b),ac(b));foto(f'{vez}2_apuntados');haz(a,'Zarpar ya');time.sleep(2.2)
            for g in G:g.wait_for_function("K.act&&K.act.l.cm&&!!K.cn&&!document.querySelector('#negro').classList.contains('si')",timeout=60000)
            time.sleep(2);foto(f'{vez}3_a_bordo');ok(all(g.evaluate("K.pos.marco==='barco'&&K.act.id===K.co.mia?.id") for g in G),'los dos a bordo');vn=[g.evaluate("[...document.querySelectorAll('#bocas .nombre')].filter(e=>e.style.display!=='none').map(e=>e.textContent)") for g in G];ok(all(set(v)<={'Valravn','Berta'} for v in vn),'nombre encima solo en jugadores '+str(vn));print('meta',meta(a),'|',meta(b),'|',ac(a),ac(b))
            if vez==0:
                # quien va en PC saca el cañón de babor, ceba y tira; quien va en el móvil está mirando
                s=pre();n=[q for q in s['naves'] if q.get('cm')];print('naves',[(q['nombre'],q['cm']) for q in n])
                time.sleep(14);pre('canon');b.evaluate("window.VIO=[];const A=K.cn.tiro;K.cn.tiro=m=>{VIO.push(m.ev+' '+(m.quien===K.co.yo));A(m)};0");time.sleep(2);foto('04_junto');print(ac(a),meta(a))
                haz(a,'Apuntar',40);time.sleep(4);foto('04_apunta');haz(a,'¡Fuego!');time.sleep(2);foto('04_fuego');time.sleep(3);print('tiro visto por el otro',b.evaluate("VIO"));ok('tiro false' in b.evaluate("VIO"),'el otro ve el tiro');foto('05_combate');print('pos',[g.evaluate("[K.pos.x.toFixed(1),K.pos.z.toFixed(1),K.cn?.B.c.map(c=>c.q.join('')+(c.dentro?'':'>')+(c.cebado?'*':'')).join('/')]") for g in G],meta(a),'|',meta(b))
            pre(ruta)
            MIRA="()=>{const e=[...K.co.naves.values()].find(n=>n.l.cm&&n.id!==K.co.mia?.id),m=K.co.mia;if(!e||!m)return null;const d=Math.atan2(e.b.x-m.b.x,e.b.z-m.b.z);K.C.a=K.C.da=d+Math.PI-(K.pos.marco==='barco'?m.b.rumbo:0);K.C.b=K.C.db=.1;return [Math.hypot(e.b.x-m.b.x,e.b.z-m.b.z),e.l.hunT||0]}"
            for k in range(4):
                time.sleep([2,.5,.1,3][k])
                if vez==0:
                    for g in G:
                        try:print('mira',g.evaluate(MIRA))
                        except Exception as x:print('mira',str(x)[:120])
                    time.sleep(.4);a.screenshot(path=f'capt/sa_06_corsario{k}_0.jpg',type='jpeg',quality=88,timeout=180000)
            foto(f'{vez}6_a_pique')
            for g in G:g.wait_for_selector('#fincm',timeout=90000)
            time.sleep(1);foto(f'{vez}7_final');print([g.evaluate("document.querySelector('#fincm').innerText.replace(/\\n+/g,' | ')") for g in G]);ok(all(fin in g.evaluate("document.querySelector('#fincm h2').textContent") for g in G),fin)
            for g in G:g.evaluate("document.querySelector('#fincm button').click()")
            time.sleep(2);foto(f'{vez}8_despues');print('donde',[g.evaluate("[K.pos.marco,K.pos.x.toFixed(1),K.pos.z.toFixed(1),K.co.mia?.id||null]") for g in G],ac(a),ac(b))
            if vez==0:ok(all(g.evaluate("K.pos.marco==='puerto'&&!K.co.mia") for g in G),'de vuelta en el patio')
            else:
                for g in G:haz(g,'Dejar de nadar',20);time.sleep(1);haz(g,'Dejar de nadar',20)
                time.sleep(6);foto('19_sacados');ok(all(g.evaluate("K.pos.marco==='puerto'") for g in G),'los sacan en el puerto')
            s=pre();ok(not [q for q in s['naves'] if q.get('cm')],'no queda ningún barco armado')
        for g in G:ok(not [x for x in g.errores if 'ERR_' not in x],'sin errores '+str([x for x in g.errores if 'ERR_' not in x][:3]))
finally:sv.terminate()
print('mal',mal);sys.exit(1 if mal else 0)
