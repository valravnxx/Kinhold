# python3 pruebas/cuentas_entrada.py [salida] — entrar al juego con cuenta, con código, con el marinero de antes y cambiando la contraseña
import sys
import json,subprocess,time,urllib.request,os
from playwright.sync_api import sync_playwright
P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True);w=json.loads(P.stdout.readline());H=f"http://127.0.0.1:{w['http']}";U=H+f"/_entrada.html?servidor=ws://127.0.0.1:{w['ws']}";O=(sys.argv[1] if len(sys.argv)>1 else '/tmp/cw')+'/';os.makedirs(O,exist_ok=True);subprocess.run(['node','pruebas/entrada_suelta.mjs'],check=True);n=0
cod=lambda p:[c for c in json.load(urllib.request.urlopen(H+'/buzon')) if c['para']==p][-1]['codigo']
MAL=[]
def si(t,x):print('bien' if x else 'MAL ',t);x or MAL.append(t)
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def pag(an=1100,al=640,loc='es-ES',mo=False,q=''):
        c=b.new_context(locale=loc,viewport=dict(width=an,height=al),has_touch=mo,is_mobile=mo);g=c.new_page();g.set_default_timeout(12000);g.on('pageerror',lambda e:er.append(str(e)));g.goto(U+q);g.wait_for_function("window.E&&E.estado");return g
    est=lambda g,k:g.wait_for_function(f"E.estado==='{k}'&&!document.querySelector('#empieza').disabled")
    def foto(g):
        global n;n+=1;g.screenshot(path=O+f'j{n}.png')
    L=lambda g,t:g.locator('#eotras').get_by_text(t).click()
    f=lambda g,k,v:g.fill(f'#ecuenta [name={k}]',v)
    g=pag();est(g,'entrar');foto(g);f(g,'quien','capitan');f(g,'clave','mal');g.click('#empieza');g.wait_for_function("document.querySelector('#emal').textContent");si('clave mal','incorrectos' in g.inner_text('#emal'));f(g,'clave','la clave de antes');g.keyboard.press('Enter');est(g,'lista');foto(g);g.click('#empieza');g.wait_for_function('window.B');si('Kinhold 1 entra',g.evaluate('B')=='Capitan');g.reload();g.wait_for_function("window.E&&E.estado==='lista'");si('recuerda la sesión',True);L(g,'Usar otra cuenta');est(g,'entrar')
    m=pag(390,780,'es-ES',True);est(m,'entrar');L(m,'Tengo un código');est(m,'crear');foto(m);f(m,'usuario','Rui');f(m,'correo','rui@ejemplo.com');f(m,'elige','trinquete-9x');m.click('#empieza');m.wait_for_function("document.querySelector('#emal').textContent");si('sin código, lo dice','código' in m.inner_text('#emal'));f(m,'codigo','ola-9');f(m,'elige','trinquete-9x');m.click('#empieza');est(m,'seis');foto(m);f(m,'seis',cod('rui@ejemplo.com'));m.click('#empieza');est(m,'lista');m.click('#empieza');m.wait_for_function('window.B');si('con código, crea y entra',m.evaluate('B')=='Rui')
    z=pag();est(z,'entrar');L(z,'Tengo un código');L(z,'Entrar solo con el código');est(z,'antes');z.evaluate("window.NOM='Zoe'");f(z,'codigo','nada');z.click('#empieza');z.wait_for_function("document.querySelector('#emal').textContent");si('código malo','no vale' in z.inner_text('#emal'));f(z,'codigo','OLA-9');z.click('#empieza');z.wait_for_function('window.B');si('como antes, solo con código',z.evaluate('B')=='Zoe');z.reload();z.wait_for_function("window.E&&E.estado==='antes'");foto(z);L(z,'Crear mi cuenta');est(z,'crear');foto(z);si('propone su nombre',z.input_value('#ecuenta [name=usuario]')=='Zoe');f(z,'correo','zoe@ejemplo.com');f(z,'elige','sotavento-51');z.click('#empieza');est(z,'seis');f(z,'seis',cod('zoe@ejemplo.com'));z.click('#empieza');est(z,'lista');z.click('#empieza');z.wait_for_function('window.B');si('su marinero, con cuenta',z.evaluate('B')=='Zoe')
    # un marinero en el aparato de otra persona: se pregunta
    y=pag();est(y,'entrar');L(y,'Tengo un código');L(y,'Entrar solo con el código');est(y,'antes');y.evaluate("window.NOM='Gil'");f(y,'codigo','OLA-9');y.click('#empieza');y.wait_for_function('window.B');y.reload();y.wait_for_function("window.E&&E.estado==='antes'");L(y,'Ya tengo cuenta');est(y,'entrar');f(y,'quien','nadia');f(y,'clave','la clave de antes');y.click('#empieza');est(y,'suyo');foto(y);si('pregunta de quién es','Gil' in y.inner_text('#ecuenta'));L(y,'No es mío');est(y,'lista');si('no es suyo, y no se lo lleva',True)
    e=pag(844,390,'en-GB',True);est(e,'entrar');foto(e);e.locator('#eotras').get_by_text("forgotten").click();est(e,'olvido');f(e,'quien','nadia@ejemplo.com');e.click('#empieza');est(e,'nueva');foto(e);si('en inglés','on its way' in e.inner_text('#emal'));time.sleep(.3);f(e,'ocho',cod('nadia@ejemplo.com'));f(e,'nueva','una-nueva-larga');e.click('#empieza');est(e,'lista');e.click('#empieza');e.wait_for_function('window.B');si('contraseña cambiada y dentro',e.evaluate('B')=='Nadia')
    si('sin errores '+str(er[:2]),not er);b.close()
P.kill()
os.remove('docs/_entrada.html');sys.exit(1 if MAL else 0)
