# Dos navegadores en la mesa de póker (o de blackjack) contra el servidor de verdad, con 75 ms por lado y el reloj de verdad. Cada uno juega pulsando sus botones. python3 pruebas/cartas_red.py [negro]
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
ENTRA="(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<1200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('%s')"
bj='negro' in sys.argv;P=8199;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv6.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r,timeout=20).read())
ROBOT="window.DADAS=0;window.ULT=0;setInterval(()=>{const b=[...document.querySelectorAll('#cbots button')].filter(b=>b.offsetParent&&!b.disabled);if(!b.length||Date.now()<ULT)return;ULT=Date.now()+900;const t=b.map(x=>x.textContent),i=t.findIndex(x=>/^(Pasar|Igualar|Plantarse|Poner 20|10reales)/.test(x));if(i>=0){DADAS++;b[i].click()}},300);0"
def caja(p,n):
    b,g=abre(p,640,420,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);g.evaluate(ENTRA%n);g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=150000);return b,g
try:
    with sync_playwright() as p:
        b1,a=caja(p,'Anabel');b2,z=caja(p,'Lucas');print('dentro',flush=True);time.sleep(2);pre('negro' if bj else 'cartas');T='Sentarse al '+('blackjack' if bj else 'póker')
        for g in(a,z):
            g.wait_for_function("K.acciones().some(a=>a.t==='%s')"%T,timeout=200000);g.evaluate(ROBOT);g.evaluate("K.acciones().find(a=>a.t==='%s').f();0"%T)
            if not bj:g.evaluate("[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.textContent==='Sentarse').click();0")
        k=1 if bj else 0;t0=time.time()
        while time.time()-t0<200 and pre()['cartas'][k]['r']<4:time.sleep(1)
        s=pre();m=s['cartas'][k];print('rondas',m['r'],'en',round(time.time()-t0),'s',m['est'],'bolsas',[g['reales'] for g in s['gente']],'en la mesa',s['puesto'],flush=True);assert m['r']>=4
        for n,g in(('a',a),('z',z)):print(n,'pulsó',g.evaluate('DADAS'),'modo',g.evaluate('K.cart.modo'),g.errores[:3]);g.screenshot(path=f'capt/cartas_red_{n}.jpg',type='jpeg',quality=85)
        # un corte de red: vuelve y sigue en su silla, con sus cartas
        r=m['r'];pre('corta');time.sleep(9);print('tras el corte',[g.evaluate('[K.cart.modo,K.cart.MESAS[%d].F?.est].join()'%k) for g in(a,z)],flush=True);assert a.evaluate('K.cart.modo')=='juega';t0=time.time()
        while time.time()-t0<120 and pre()['cartas'][k]['r']<r+2:time.sleep(1)
        assert pre()['cartas'][k]['r']>=r+2;b2.close();a.evaluate("document.querySelector('#catras').click();0");time.sleep(.6);a.evaluate("K.cart.modo&&document.querySelector('#catras').click();0");time.sleep(2);s=pre();print('al irse',s['cartas'][k]['est'],[g['reales'] for g in s['gente']],s['puesto'],a.evaluate('K.cart.modo'));assert a.evaluate('K.cart.modo') is None and a.evaluate('K.co.reales')==next(g for g in s['gente'] if g['nombre']=='Anabel')['reales']
        print('errores',[x for x in a.errores if 'ERR_' not in x][:3]);b1.close()
finally:sv.terminate()
