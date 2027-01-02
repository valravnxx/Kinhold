# Un pulso entre dos navegadores contra el servidor de verdad, con 75 ms por lado y el reloj de verdad. Cada uno tiene un robot que le da cuando la ve pasar. python3 pruebas/pulso_red.py
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8197;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv5.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r,timeout=20).read())
ENTRA="(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<1200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('%s')"
ROBOT="window.DADAS=[0,0];window.CUADRO=0;setInterval(()=>{const p=K.puls,m=p.marco&&p.F.get(p.marco);if(!m||m.est!=='juego'||!m.P)return;const t=K.red.hora()-m.t0,i=m.as.indexOf(K.co.yo);if(i<0||t<0||t<m.P.libre[i])return;const q=m.P.mira(i,p.vueltas(t));if(q&&(window.FILO?q.q!=='claro':1)){DADAS[0]++;p.da()}},8);0"
def caja(p,n):
    b,g=abre(p,480,300,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);g.evaluate(ENTRA%n);g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=150000);return b,g
try:
    with sync_playwright() as p:
        b1,a=caja(p,'Anabel')
        print('uno dentro',flush=True);b2,z=caja(p,'Lucas');print('los dos dentro',flush=True);time.sleep(2);pre('pulso')
        for g in(a,z):g.wait_for_function("K.acciones().some(a=>a.t==='Echar un pulso')",timeout=150000);g.evaluate(ROBOT)
        a.evaluate("K.acciones().find(a=>a.t==='Echar un pulso').f();const B=t=>[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.textContent===t).click();B('Otra persona');B('10 reales');B('Poner el codo');0")
        z.wait_for_function("K.acciones().some(a=>/^Pulso con Anabel por 10/.test(a.t))",timeout=150000);z.evaluate("K.acciones().find(a=>/^Pulso con/.test(a.t)).f();0");t0=time.time();print('se pone',flush=True)
        while time.time()-t0<140:
            time.sleep(.5);s=pre()['pulsos']
            if s and s[0]['est']=='fin':break
        time.sleep(3);s=pre();q=s['pulsos'][0];print('dura',round(time.time()-t0),'s; estado',q['est'],q['como'],'mano',q['b'],'bolsas',[x['reales'] for x in s['gente']],'rtt',a.evaluate('K.red.rtt'));assert q['est']=='fin' and sorted(x['reales'] for x in s['gente'])==[40,60]
        for k,g in(('a',a),('z',z)):print(k,'dadas',g.evaluate('DADAS[0]'),g.evaluate("document.querySelector('#pfin').innerText.replace(/\\s+/g,' ')"),g.evaluate('K.co.reales'),g.errores[:3]);g.screenshot(path=f'capt/pulso_red_{k}.jpg',type='jpeg',quality=85)
        a.evaluate("document.querySelector('#potra').click();0");z.evaluate("document.querySelector('#potra').click();0");time.sleep(5);assert pre()['pulsos'][0]['est']=='juego';b2.close();time.sleep(9);s=pre();print('al irse Luis:',s['pulsos'] and s['pulsos'][0]['est'],a.evaluate("document.querySelector('#pfin').innerText.replace(/\\s+/g,' ')"));b1.close()
finally:sv.terminate()
