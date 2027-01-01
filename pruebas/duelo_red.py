# Un duelo entre dos navegadores contra el servidor de verdad, con red lenta (30 ms por lado y vaivén): uno espera, el otro acepta, pelean y uno se va. python3 pruebas/duelo_red.py
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8197;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'30','15'],stdout=open('/tmp/sv4.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read())
try:
    with sync_playwright() as p:
        G=[]
        for i,n in enumerate(('Valravn','Berta')):
            b,g=abre(p,360,300,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);G.append(g);g.evaluate("(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('%s')"%n);g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=90000)
        time.sleep(2);pre('duelo')
        for g in G:g.wait_for_function("K.esgrima.lista&&K.acciones().some(a=>a.t==='Practicar esgrima')",timeout=200000)
        a,b=G;a.evaluate("K.acciones().find(a=>a.t==='Practicar esgrima').f();0");a.click('#eamigo');b.wait_for_function("K.acciones().some(a=>/^Batirse con Valravn/.test(a.t))",timeout=20000);print('aviso',b.evaluate("document.querySelector('#dice').textContent"));b.evaluate("K.acciones().find(a=>/^Batirse/.test(a.t)).f();0")
        for g in G:g.wait_for_function("K.esgrima.est==='juego'",timeout=40000);g.evaluate("""()=>{setInterval(()=>{const E=K.esgrima,P=E.P;if(!P||E.est!=='juego')return;const i=E.as.indexOf(K.co.yo),a=P.p[i],o=P.p[1-i],d=Math.hypot(a.x-o.x,a.z-o.z),m=E.mando;m.frente=d>1.5?1:0;const k=(window.kB=(window.kB||0)+1);if(d<1.8){if(k%9===i*4){E.aprieta('a');setTimeout(()=>{m.a=false},60)}if(k%31===20){E.aprieta('e');setTimeout(()=>{m.e=false},60)}}},100)}""")
        t0=time.time();k=0
        while time.time()-t0<75:
            time.sleep(12);s=pre()['duelo'];print(round(time.time()-t0),s['est'],s['g'],[q[5] for q in s['q']['p']],[g.evaluate("[K.esgrima.P.gana.join('-'),K.esgrima.P.p.map(p=>p.vida).join('/'),K.red.rtt,K.esgrima.margen]") for g in G],s['q']['ma'],flush=True)
            for i,g in enumerate(G):g.screenshot(path=f'capt/dr_{k}_{i}.jpg',type='jpeg',quality=85)
            k+=1
            if s['est']!='juego':break
        if pre()['duelo']['est']=='juego':b.click('#efuera');time.sleep(2.5)
        s=pre()['duelo'];print(s['est'],s['como'],[g.evaluate("[K.esgrima.modo,document.querySelector('#efin h2').textContent,document.querySelector('#efin p').textContent].join(' | ')") for g in G]);a.screenshot(path='capt/dr_fin.jpg',type='jpeg',quality=85);a.click('#edeja');time.sleep(2.5);s=pre();print(s['duelo']['est'],[(q['nombre'],q['x'],q['z']) for q in s['gente'] if q['id'][0]=='j']);assert s['duelo']['est']=='libre'
        for g in G:print('errores',[x for x in g.errores if 'ERR_' not in x][:3])
finally:sv.terminate()
