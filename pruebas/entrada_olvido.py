# La portada de principio a fin: fallar la contraseña, pedir el código, recargar, volver con él desde la pantalla equivocada, cambiarla y entrar; y el vestidor, que enseña el marinero y se puede dejar como estaba.
# PAGINA=http://127.0.0.1:8099/jugar/demo/local.html python3 pruebas/entrada_olvido.py [movil]
import sys,json,subprocess,time,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True);w=json.loads(P.stdout.readline());mal=0;n=0
def ok(c,t):
    global mal;mal+=not c;print('  bien' if c else '  MAL ',t,flush=True)
try:
    with sync_playwright() as p:
        b,g=abre(p,*((390,780) if mo else (1100,620)),f"calidad=baja&servidor=ws://127.0.0.1:{w['ws']}"+('&tactil' if mo else ''),mo,False);g.set_default_timeout(90000);S=lambda:g.evaluate("['#empieza','#emal','#ecuenta','#eotras'].map(q=>document.querySelector(q).innerText)")
        def foto(x):
            global n;n+=1;g.screenshot(path=f"capt/eo_{n}_{x}{'_m' if mo else ''}.jpg",type='jpeg',quality=88)
        def pon(k,v):g.evaluate("([k,v])=>{document.querySelector(`#ecuenta [name=${k}]`).value=v}",[k,v])
        def da(q='#empieza'):g.evaluate("q=>document.querySelector(q).click()",q)
        def en(t):g.evaluate("t=>[...document.querySelectorAll('#eotras button')].find(b=>b.textContent===t).click()",t)
        def espera(t,s=60):g.wait_for_function("t=>document.querySelector('#portada')?.innerText.includes(t)",arg=t,timeout=s*1000)
        listo=lambda:g.wait_for_selector('#ecuenta input',state='attached')
        listo();time.sleep(2);foto('entrar');ok(g.evaluate("document.querySelector('#evestir').hidden"),'sin cuenta no sale «Tu marinero»')
        pon('quien','capitan');pon('clave','no es esta');da();espera('incorrectos');foto('mal')
        en('He olvidado la contraseña');time.sleep(.3);ok('Ya tengo el código' not in S()[3],'sin haberlo pedido no ofrece el código');pon('quien','capitan');da();time.sleep(.2);ok('ocho cifras' in S()[2],'al momento pide el código');espera('le llegará un código');foto('codigo');cod=json.loads(urllib.request.urlopen(f"http://127.0.0.1:{w['http']}/buzon").read())[-1]['codigo']
        g.reload();listo();espera('ocho cifras');ok(True,'tras recargar sigue pidiendo el código')
        en('Volver');time.sleep(.2);en('He olvidado la contraseña');time.sleep(.2);ok('Ya tengo el código' in S()[3],'y desde «olvidado» se puede volver a él');foto('ya_tengo');pon('quien',cod+'D');da();time.sleep(.3);ok(g.evaluate("document.querySelector('[name=ocho]')?.value")==cod,'si pone el código donde el usuario, lo pasa a su sitio')
        pon('nueva','mesana-y-foque');da();espera('Entras como');ok('Capitan' in S()[2],'contraseña cambiada y dentro');ok(g.evaluate("!document.querySelector('#evestir').hidden&&!localStorage.getItem('k2-recupera')"),'ahora sí, «Tu marinero»');foto('dentro')
        g.wait_for_function("window.K&&K.yoV.vestido");da('#evestir');time.sleep(6);foto('vestidor');D="(()=>{const a=K.yoV.grupo.getWorldPosition(K.cam.position.clone()),b=a.clone().setY(a.y+1).project(K.cam);return [K.yoV.grupo.visible,a.distanceTo(K.cam.position),b.x,b.y]})()";v=g.evaluate(D);ok(v[0] and v[1]<9 and abs(v[2])<1 and abs(v[3])<1,'se ve el marinero '+str(v))
        a0=g.evaluate("K.yoV.altura");g.evaluate("[...document.querySelectorAll('#vprendas button')].find(b=>b.textContent==='Gigante').click()");time.sleep(2);a1=g.evaluate("K.yoV.altura");da('#vvolver');time.sleep(2);ok(a1!=a0 and g.evaluate("K.yoV.altura")==a0 and g.evaluate("document.querySelector('#vestidor').hidden"),'«Volver» cierra y lo deja como estaba');foto('vuelta')
        da();g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo",timeout=120000);time.sleep(4);foto('juega');ok(g.evaluate("K.yoV.grupo.visible"),'entra en el juego');ok(not [x for x in g.errores if 'ERR_' not in x],'sin errores '+str(g.errores[:3]));b.close()
finally:P.kill()
print('mal',mal);sys.exit(1 if mal else 0)
