# python3 pruebas/cuentas_web.py [salida] — la beta desde la portada, el panel y los correos, con el servidor de verdad y un cartero de mentira
import os,sys,time,json,subprocess,re
from playwright.sync_api import sync_playwright
O=sys.argv[1] if len(sys.argv)>1 else '/tmp/cw';os.makedirs(O,exist_ok=True);P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True);w=json.loads(P.stdout.readline());WS=f"ws://127.0.0.1:{w['ws']}";H=f"http://127.0.0.1:{w['http']}"
def codigo(p):
    import urllib.request
    for _ in range(40):
        l=[c for c in json.load(urllib.request.urlopen(H+'/buzon')) if c['para']==p]
        if l:return l[-1]
        time.sleep(.1)
mal=0
def si(t,x):
    global mal;print('bien' if x else 'MAL ',t);mal+=not x
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def pag(url,an=1280,al=900,loc='es-ES',mo=False):
        c=b.new_context(locale=loc,viewport=dict(width=an,height=al),has_touch=mo,is_mobile=mo);g=c.new_page();g.set_default_timeout(15000);g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda x:x.type=='error' and er.append(x.text));g.add_init_script(f"window.SERVIDOR='{WS}'");g.goto(H+url);return g
    for i,(an,al,mo,loc,u) in enumerate([(1280,900,False,'es-ES','Ana'),(390,780,True,'en-GB','Bert')]):
        g=pag('/index.html',an,al,loc,mo);g.locator('#solicitud').scroll_into_view_if_needed();time.sleep(.6);g.click('#enviar');si(f'{u}: vacío, señala los campos',g.locator('#solicitud .mal:visible').count()==8);g.screenshot(path=f'{O}/a{i}_vacio.png')
        g.fill('#usuario','a b');g.fill('#correo',u.lower()+'@malo.com');g.fill('#clave','1234567890');g.locator('.ops label').nth(2).click();g.locator('#c-con .ops label').nth(0).click();g.fill('#nota','Quiero navegar con mi pareja y cargar barriles.');g.fill('#de','Por un amigo');g.check('#acepta');g.click('#enviar');si(f'{u}: usuario con espacio, no',g.locator('#m-usuario').is_visible());g.fill('#usuario',u);g.click('#enviar');g.wait_for_selector('#m-clave:visible');si(f'{u}: contraseña fácil, lo dice en su idioma',('easy' if i else 'fáciles') in g.inner_text('#m-clave'))
        g.fill('#clave','barlovento-37');g.click('#verclave');si(f'{u}: ver la contraseña',g.get_attribute('#clave','type')=='text');g.screenshot(path=f'{O}/b{i}_lleno.png');g.click('#enviar');g.wait_for_selector('#confirma:visible');time.sleep(.4);g.screenshot(path=f'{O}/c{i}_codigo.png');g.fill('#codigo','000000');g.click('#bcodigo');g.wait_for_function("document.querySelector('#m-codigo').textContent");si(f'{u}: código mal',bool(g.inner_text('#m-codigo')))
        g.click('#malcorreo');g.fill('#correo2',u.lower()+'@ejemplo.com');g.click('#guardacorreo');g.wait_for_function("document.querySelector('#k-dice').textContent");g.reload();g.locator('.hoja').scroll_into_view_if_needed();g.wait_for_selector('#confirma:visible');si(f'{u}: al recargar sigue por el código',True);c=codigo(u.lower()+'@ejemplo.com');si(f'{u}: el correo, en su idioma',c['idioma']==('en' if i else 'es'));g.fill('#codigo',c['codigo'][:3]+' '+c['codigo'][3:]);g.click('#bcodigo');g.wait_for_selector('#hecho:visible');si(f'{u}: solicitud enviada',u in g.inner_text('#hecho-t'));time.sleep(.3);g.screenshot(path=f'{O}/d{i}_hecho.png');si(f'{u}: no se sale de ancho',not g.evaluate('document.documentElement.scrollWidth>innerWidth'))
        if not i:ga=g
    q=pag('/panel/index.html');q.screenshot(path=f'{O}/e_panel.png');q.fill('#quien','Ana');q.fill('#clave','barlovento-37');q.click('#fe .boton');q.wait_for_function("document.querySelector('#mal').textContent");si('panel: otra cuenta, no','administrador' in q.inner_text('#mal'));q.fill('#quien','capitan');q.fill('#clave','la clave de antes');q.click('#fe .boton');q.wait_for_selector('#dentro:visible');si('panel: con la cuenta de Kinhold 1',q.inner_text('#cuantas')=='2 solicitudes nuevas');q.screenshot(path=f'{O}/f_panel.png',full_page=True)
    q.locator('.s',has_text='Ana').get_by_text('Aprobar').click();q.wait_for_function("document.querySelector('#dice').textContent");si('panel: aprobada y avisada','aviso' in q.inner_text('#dice') and codigo('ana@ejemplo.com')['tipo']=='aprobada');q.get_by_text('Todas las cuentas').click();time.sleep(.2);q.screenshot(path=f'{O}/g_cuentas.png',full_page=True);si('panel: están las de Kinhold 1',q.locator('.s').count()==4);q.fill('#para','yo@ejemplo.com');q.click('#fp button');q.wait_for_function("document.querySelector('#cp').textContent.startsWith('Mandado')");si('panel: correo de prueba',True);q.click('#obliga');q.wait_for_function("document.querySelector('#obliga').textContent.startsWith('Volver')");si('panel: cuentas obligatorias',True)
    ga.reload();ga.locator('.hoja').scroll_into_view_if_needed();ga.wait_for_selector('#hecho:visible');si('Ana: ya aprobada, se lo dice',ga.inner_text('#hecho-h')=='Tu cuenta está lista');g=pag('/privacidad.html');g.screenshot(path=f'{O}/h_priv.png',full_page=True);si('sin errores: '+str(er[:3]),not er);b.close()
P.kill();sys.exit(1 if mal else 0)
