# Una partida contra el servidor de verdad, con 75 ms por lado y el reloj de verdad: sentarse, esperar a la cocinera, tirar con el botón hasta el final. python3 pruebas/dados_red.py
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8195;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv3.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read())
try:
    with sync_playwright() as p:
        b,g=abre(p,480,300,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);e=g.evaluate;e("(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('Valravn')");g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=60000);g.wait_for_timeout(3000);pre('dados')
        g.wait_for_function("K.mesaD.lista&&K.mesaD.grupo.visible&&K.acciones().some(a=>a.t==='Jugar a los dados')",timeout=120000);e("K.C.da=3.1;K.acciones().find(a=>a.t==='Jugar a los dados').f();const B=t=>[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.textContent===t).click();B('La cocinera');B('10 reales');B('Sentarse');0")
        t0=time.time();n=0;bocas=set()
        while time.time()-t0<420:
            q=e("({t:K.mesaD.toca(),fin:!document.querySelector('#dfin').hidden,b:K.charla.bocas,r:K.co.reales})");bocas|=set(q['b'].values())
            if q['fin']:break
            if q['t']:e("K.mesaD.pulsa();0");g.wait_for_timeout(1400);e("K.mesaD.suelta();0");n+=1
            g.wait_for_timeout(300)
        s=pre();print('tiradas mías',n,'segundos',round(time.time()-t0),'fin',q['fin'],'bolsa',q['r'],s['gente'][0]['reales'],s['dados']['P'],bocas,flush=True);assert q['fin'] and q['r']==s['gente'][0]['reales']
        g.screenshot(path='capt/dados_red.jpg',type='jpeg',quality=85);e("document.querySelector('#dotra').click();0");g.wait_for_timeout(2500);assert pre()['dados']['est']=='juego';e("document.querySelector('#datras').click();0");g.wait_for_timeout(900);assert pre()['dados']['est']=='juego';e("document.querySelector('#datras').click();0");g.wait_for_timeout(2500);s=pre();print('libre',s['dados']['est'],s['gente'][0]['reales'],e("[K.mesaD.modo,K.co.reales].join()"));assert s['dados']['est']=='libre'
        print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);b.close()
finally:sv.terminate()
