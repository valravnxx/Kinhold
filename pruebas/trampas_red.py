# Correr por el pueblo contra el servidor de verdad y con red lenta: el antitrampas no debe estorbar. python3 pruebas/trampas_red.py
import sys,time,json,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8199;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv4.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);pre=lambda r='':json.loads(urllib.request.urlopen(f'http://127.0.0.1:{P+1}/'+r).read())
try:
    with sync_playwright() as p:
        b,g=abre(p,844,390,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);e=g.evaluate;g.set_default_timeout(120000)
        def entra():
            e("(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})('Valravn')");g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");g.wait_for_timeout(2500)
        def compra(t):
            e("t=>{[...document.querySelectorAll('.tprenda')].find(b=>b.textContent.startsWith(t)).click();document.querySelector('#tipaga').click();return 0}",t);d=e("document.querySelector('#tidice').textContent");g.wait_for_function("document.querySelector('#tidice').textContent.startsWith('Hecho')");g.wait_for_timeout(1500);return d
        entra();t0=time.time();import random;random.seed(4);n=0;camino=0;a=pre()['gente'][0]
        e("window.C0=0;0")
        while time.time()-t0<90:
            e("a=>{K.C.a=K.C.da=a;K.tec.clear();K.tec.add('KeyW');K.tec.add('ShiftLeft');return 0}",random.random()*6.28);g.wait_for_timeout(1500);b_=pre()['gente'][0];camino+=((b_['x']-a['x'])**2+(b_['z']-a['z'])**2)**.5;a=b_
        e("K.tec.clear();0");g.wait_for_timeout(1500);q=pre();yo=e("[K.pos.x,K.pos.z]");d=((q['gente'][0]['x']-yo[0])**2+(q['gente'][0]['z']-yo[1])**2)**.5;print('metros',round(camino),'avisos',q['trampas'],'separación',round(d,3));assert camino>10 and d<.1 and sum(v for t in q['trampas'] for k,v in t.items() if k!='t')<5
        e("document.querySelector('#bprueba').click();0");g.wait_for_timeout(400);print('controles de prueba a la vista:',e("!!document.querySelector('[data-mar]').offsetParent"));g.screenshot(path='/tmp/aj.jpg',type='jpeg')
        print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);b.close()
finally:sv.terminate()
