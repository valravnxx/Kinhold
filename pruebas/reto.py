# El reto, en capturas: un navegador contra el servidor de verdad y una jugadora de mentira. python3 pruebas/reto.py nombre "x,z,puerto" [movil] [recibe]
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
N,L=sys.argv[1:3];movil='movil' in sys.argv;recibe='recibe' in sys.argv;cal='baja' if 'baja' in sys.argv else 'media';P=8205;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'20','10'],stdout=open('/tmp/sv5.log','w'),stderr=subprocess.STDOUT);time.sleep(2);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read())
try:
    with sync_playwright() as p:
        b,g=abre(p,*((390,780) if movil else (760,428)),f'calidad={cal}&servidor=ws://127.0.0.1:{P}',movil,False);foto=lambda t:(g.screenshot(path=f'capt/{N}_{t}.jpg',type='jpeg',quality=90,timeout=180000),print(t,round(time.time()-T0),flush=True));T0=time.time();da=lambda q:g.evaluate('q=>{document.querySelector(q).click()}',q)
        g.evaluate("window.MUDO=1;0;(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('Valravn')");g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=120000);g.evaluate("window.MUDO=0;0")
        g.evaluate("K.creaGente.tanda=4000;0");pre("bot");time.sleep(1);pre('reto,'+L);g.evaluate("window.OTRO=()=>[...K.co.gente.values()].find(p=>p.id[0]==='j'&&p.id!==K.co.yo)");g.wait_for_function("OTRO()?.v?.vestido&&OTRO().as[36]===1",timeout=150000);time.sleep(3)
        g.evaluate("(()=>{const a=K.co.gente.get(K.co.yo).as;K.yoV.viste(a.slice())})()")
        g.evaluate("(()=>{const o=OTRO();K.C.a=K.C.da=Math.atan2(K.pos.x-o.x,K.pos.z-o.z)+%s;K.C.d=6})()"%('.15' if movil else '.5'));time.sleep(8);foto('0antes')
        if 'mira' in sys.argv:
            pre('bot-caro');time.sleep(1);pre('reto,'+L);time.sleep(3);pre('bot-dos');g.wait_for_function("K.esgrima.est!=='libre'",timeout=60000)
            for k in range(8):time.sleep(5);g.evaluate("(()=>{const o=[...K.co.gente.values()].filter(p=>p.id[0]==='j'&&p.id!==K.co.yo),x=(o[0].x+o[1].x)/2,z=(o[0].z+o[1].z)/2;K.C.a=Math.atan2(x-K.pos.x,z-K.pos.z);K.C.d=3})()");time.sleep(1);foto('m%d'%k);print(g.evaluate("[K.esgrima.est,K.esgrima.modo,K.esgrima.aqui,K.esgrima.lista,K.pos.x,K.pos.z]"))
            print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);sys.exit()
        if recibe:pre('bot-reta');g.wait_for_selector('#reto:not([hidden])',timeout=60000);time.sleep(1.5);foto('1reto');da('#rfila .oro')
        else:
            xy=g.evaluate("(()=>{const g=OTRO().v.grupo;const v=g.getWorldPosition(g.position.clone());v.y+=1;v.project(K.cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]})()");xy[0]=min(xy[0],380 if movil else 9999);print(xy);(g.touchscreen.tap if movil else g.mouse.click)(*xy);g.wait_for_selector('#quien:not([hidden])',timeout=60000);time.sleep(2);foto('1papel');da('#qcosas .oro');time.sleep(.6);da('.qap button:nth-child(4)');time.sleep(.5);foto('2apuesta');da('#qayuda');time.sleep(.5);foto('3ayuda');da('#qcosas .dfila .oro');g.wait_for_selector('#reto:not([hidden])',timeout=60000);time.sleep(1);foto('4espera')
        for t in range(60):
            time.sleep(.5);e=g.evaluate("K.esgrima.est")
            if e=='va' and t%6==2:foto('5va%d'%t)
            if e=='juego':break
        print(e,g.evaluate("[K.co.reales,K.esgrima.aqui,K.esgrima.lista,K.pos.x,K.pos.y,K.pos.z]"));time.sleep(.5);foto('6empieza');g.evaluate("""()=>{setInterval(()=>{const E=K.esgrima,P=E.P;if(!P||E.est!=='juego')return;const i=E.as.indexOf(K.co.yo),a=P.p[i],o=P.p[1-i],d=Math.hypot(a.x-o.x,a.z-o.z),m=E.mando;m.frente=d>1.5?1:0;const k=(window.kB=(window.kB||0)+1);if(d<1.8&&k%8===0){E.aprieta('a');setTimeout(()=>{m.a=false},60)}},100)}""")
        for k in range(14):
            time.sleep(6)
            if k<5:foto('7pelea%d'%k)
            if g.evaluate("K.esgrima.est")!='juego' or 'cede' in sys.argv or 'sale' in sys.argv:break
        if g.evaluate("K.esgrima.est")=='juego':
            if 'cede' in sys.argv:pre('bot-deja')
            else:da('#efuera');time.sleep(.6);foto('8avisa');da('#efuera')
        time.sleep(3);foto('9fin');print(g.evaluate("[K.co.reales,document.querySelector('#efin h2').textContent,document.querySelector('#efin p').textContent,document.querySelector('#eotra').textContent]"));g.evaluate("document.querySelector('#edeja').click()");time.sleep(5);foto('9z');print(g.evaluate("[K.esgrima.modo,K.esgrima.est,K.pos.x,K.pos.z,K.pos.y]"),'errores',[x for x in g.errores if 'ERR_' not in x][:3])
finally:sv.terminate()
