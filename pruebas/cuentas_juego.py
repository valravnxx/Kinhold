# python3 pruebas/cuentas_juego.py — entrar en el juego de verdad (Kinhold 2.html) con una cuenta de Kinhold 1
import sys,json,subprocess,time;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True);w=json.loads(P.stdout.readline());T=time.time();di=lambda *a:print(round(time.time()-T),*a,flush=True)
try:
    with sync_playwright() as p:
        b,g=abre(p,800,500,f"calidad=baja&servidor=ws://127.0.0.1:{w['ws']}",False,False);g.set_default_timeout(100000);g.evaluate('window.MUDO=1;0');g.wait_for_selector('#ecuenta [name=quien]',state='attached');di('portada',g.evaluate("document.querySelector('#emal').textContent"))
        g.evaluate("(()=>{document.querySelector('[name=quien]').value='capitan';document.querySelector('[name=clave]').value='la clave de antes';document.querySelector('#empieza').click()})()")
        for i in range(40):
            s=g.evaluate("[document.querySelector('#empieza').textContent,document.querySelector('#emal').textContent,document.querySelector('#ecuenta').innerText]");di(s)
            if s[0]=='Entrar' and 'Capitan' in s[2]:break
            time.sleep(2)
        g.evaluate("document.querySelector('#empieza').click()");g.wait_for_function("!document.querySelector('#vestidor').hidden");g.evaluate("(()=>{const q=s=>document.querySelector(s);q('#vnombre').value='Capitan';q('#vlisto').click();q('#vsi').click()})()");g.wait_for_function("!document.querySelector('#elenco').hidden");g.evaluate("document.querySelector('#elentra').click()");g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");n=g.evaluate("[...K.co.gente.values()].find(p=>p.id===K.co.yo)?.nombre");di('dentro como',n);assert n=='Capitan';print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);b.close()
finally:P.kill()
