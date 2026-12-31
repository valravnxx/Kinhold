# Comprar contra el servidor de verdad, con red lenta: comprar, cortes de red con la tienda abierta, recargar y volver a entrar vestido. python3 pruebas/tienda_red.py
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8197;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv4.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read())
try:
    with sync_playwright() as p:
        b,g=abre(p,844,390,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);e=g.evaluate;g.set_default_timeout(120000)
        def entra():
            e("(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#ecuenta [name=nombre]').value=n;q('#empieza').click()})('Valravn')");g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");g.wait_for_timeout(2500)
        def compra(t):
            e("t=>{[...document.querySelectorAll('.tprenda')].find(b=>b.textContent.startsWith(t)).click();document.querySelector('#tipaga').click();return 0}",t);d=e("document.querySelector('#tidice').textContent");g.wait_for_timeout(1500);return d
        entra();pre('tienda');g.wait_for_function("K.acciones().some(a=>a.t==='Comprar ropa')");e("K.acciones().find(a=>a.t==='Comprar ropa').f();0");compra('Camisa de lino');compra('Gorro de lana');s=pre()['gente'][0];print(s['reales'],s['ropa'],s['as'][3],s['as'][28],e("document.querySelector('#tidice').textContent"));assert s['reales']==3000-340-280 and s['as'][3]==4 and s['as'][28]==3
        e("[...document.querySelectorAll('.tprenda')].find(b=>b.textContent.startsWith('Tricornio')).click();0");g.wait_for_timeout(500);pre('corta');g.wait_for_timeout(1500);g.wait_for_function("document.querySelector('#tienda').hidden");g.wait_for_timeout(4000);s=pre()['gente'][0];print('tras el corte',s['as'][3],s['as'][28],s['reales']);assert s['as'][28]==3
        g.reload();g.wait_for_function('window.LISTO');g.wait_for_timeout(3000);print('portada',e("document.querySelector('#portada').innerText"),e("JSON.parse(localStorage.getItem('k2-aspecto'))[3]"));e("document.querySelector('#empieza').click();0");g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");g.wait_for_timeout(2500);s=pre()['gente'][-1];print('al volver',s['as'][3],s['as'][28],s['ropa'],s['reales'],e("K.co.reales"));assert s['as'][3]==4 and s['as'][28]==3 and s['reales']==2380
        print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);b.close()
finally:sv.terminate()
