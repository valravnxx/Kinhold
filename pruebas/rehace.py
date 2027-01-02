# Una mujer de antes de las caras de mujer: al entrar sale el editor, se cambia la cara y entra; la segunda vez, entra sin más.
# PAGINA=http://…/vN.html python3 pruebas/rehace.py [movil] [ingles]  -> capt/rh_*.jpg
import sys,os,json,subprocess;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;W,H=(390,844) if mo else (900,560);n=('m' if mo else 'p')+('e' if en else '');MAL=[]
P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True,env={**os.environ,'VIEJA':'1'});w=json.loads(P.stdout.readline())
def si(t,x):print('bien' if x else 'MAL ',t,flush=True);x or MAL.append(t)
try:
  with sync_playwright() as p:
    b,g=abre(p,W,H,f"calidad=baja&servidor=ws://127.0.0.1:{w['ws']}"+('&idioma=en' if en else ''),mo,False);e=g.evaluate;g.set_default_timeout(90000);t=[700.]
    def pasa(s=4):
        for i in range(s):t[0]+=.05;e('([t,m])=>{window.MUDO=m;K.cuadro(.05,t);return 0}',[t[0],i<s-1])
    def foto(q):
        for _ in range(6):pasa(1);g.wait_for_timeout(700)
        pasa(20);g.screenshot(path=f'capt/rh_{n}_{q}.jpg',type='jpeg',quality=88);e('window.MUDO=1;0');print('foto',q,flush=True)
    da=lambda q:e('q=>{document.querySelector(q).click();return 0}',q);ve=lambda q:e('q=>{const x=document.querySelector(q);return !!x&&x.getClientRects().length>0}',q);tx=lambda q:e('q=>document.querySelector(q).innerText',q)
    e('window.MUDO=1;0');g.wait_for_selector('#ecuenta [name=quien]',state='attached');e("(()=>{document.querySelector('[name=quien]').value='capitan';document.querySelector('[name=clave]').value='la clave de antes';document.querySelector('#empieza').click()})()")
    g.wait_for_function("document.querySelector('#ecuenta').innerText.includes('Capitan')");da('#empieza');g.wait_for_function("!document.querySelector('#elenco').hidden");si('sale la lista','Rosa Marina' in tx('#ellista'))
    a0=e('K.yoV.aspecto.join()');da('#elentra');g.wait_for_function("!document.querySelector('#vestidor').hidden");pasa(3);print(tx('#vestidor'));si('se abre el editor con ella, sin pedir el nombre',e('K.yoV.aspecto.join()')==a0 and not ve('#vllama') and ve('#vavisa'));foto('editor')
    da('#vvuelve');si('volver deja como estaba',ve('#elenco') and e('K.yoV.aspecto.join()')==a0);da('#elentra');pasa(2)
    e("()=>{[...document.querySelectorAll('#vhuecos button')][1].click();[...document.querySelectorAll('#vprendas button')][2].click();return 0}");foto('cara');da('#vlisto');pasa(2);print(tx('#vseguro'));si('pregunta con su nombre','Rosa Marina' in tx('#vseguro'));foto('seguro')
    e('window.MUDO=1;0');g.wait_for_timeout(1500);da('#vsi')
    try:g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo",timeout=150000)
    except Exception:print('no entra:',tx('#vestidor'),'|',tx('#elenco'),'|',e('K.co.yo'),g.errores);raise
    pasa(6);si('entra, con la cara nueva',e('K.yoV.aspecto[38]')==2 and e("[...K.co.gente.values()].find(p=>p.id===K.co.yo).as[38]")==2);si('sin paneles abiertos',not ve('#vestidor') and not ve('#elenco'));si('conserva el dinero',e('K.co.reales')==340);foto('dentro')
    print('errores',g.errores);si('sin errores',not g.errores);b.close()
    b,g=abre(p,W,H,f"calidad=baja&servidor=ws://127.0.0.1:{w['ws']}",mo,False);e=g.evaluate;g.set_default_timeout(90000);e('window.MUDO=1;0');g.wait_for_selector('#ecuenta [name=quien]',state='attached');e("(()=>{document.querySelector('[name=quien]').value='capitan';document.querySelector('[name=clave]').value='la clave de antes';document.querySelector('#empieza').click()})()")
    g.wait_for_function("document.querySelector('#ecuenta').innerText.includes('Capitan')");da('#empieza');g.wait_for_function("!document.querySelector('#elenco').hidden");da('#elentra');g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");si('la segunda vez entra sin más',not ve('#vestidor'));b.close()
finally:P.kill()
print('MAL' if MAL else 'todo bien',MAL)
