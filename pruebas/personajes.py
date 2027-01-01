# Los personajes, jugados contra el servidor de verdad: crear, elegir, entrar, cambiarse de ropa donde se puede y volver con otro.
# PAGINA=http://…/docs/jugar/demo/vN.html python3 pruebas/personajes.py [movil] [ingles] [rapido]  -> capt/pj_*.jpg
import sys,json,subprocess,time,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;n=('m' if mo else 'p')+('e' if en else '');W,H=(390,844) if mo else (1180,740);MAL=[]
P=subprocess.Popen(['node','pruebas/cuentas_servidor.mjs'],stdout=subprocess.PIPE,text=True);w=json.loads(P.stdout.readline());k=[0]
def si(t,x):print('bien' if x else 'MAL ',t,flush=True);x or MAL.append(t)
try:
    with sync_playwright() as p:
        b,g=abre(p,W,H,f"calidad=media&servidor=ws://127.0.0.1:{w['ws']}"+('&idioma=en' if en else ''),mo,False);e=g.evaluate;g.set_default_timeout(90000);t0=[700.]
        def pasa(s=8):
            for i in range(s):t0[0]+=.05;e('([t,m])=>{window.MUDO=m;K.cuadro(.05,t);return 0}',[t0[0],i<s-2])
            e('window.MUDO=1;0')
        def foto(nom,s=40):
            if 'rapido' in sys.argv and nom not in('comprada','vestidor','perfil','dentro'):pasa(3);return
            for _ in range(60):
                pasa(2)
                if e('K.yoV.vestido!==false'):break
                g.wait_for_timeout(200)
            g.wait_for_timeout(1200);pasa(s);k[0]+=1;g.screenshot(path=f'capt/pj_{n}_{k[0]:02d}_{nom}.jpg',type='jpeg',quality=88)
        ve=lambda q:e('q=>{const x=document.querySelector(q);return !!x&&!x.hidden&&x.getClientRects().length>0}',q)
        di=lambda q:e('q=>document.querySelector(q).textContent',q)
        da=lambda q:e('q=>{document.querySelector(q).click();return 0}',q)
        def hueco(i):e("i=>{[...document.querySelectorAll('#vhuecos button')][i].click();return 0}",i)
        def prenda(i):e("i=>{[...document.querySelectorAll('#vprendas button')][i].click();return 0}",i)
        e('window.MUDO=1;0');g.wait_for_selector('#ecuenta [name=quien]',state='attached');e("(()=>{document.querySelector('[name=quien]').value='capitan';document.querySelector('[name=clave]').value='la clave de antes';document.querySelector('#empieza').click()})()")
        g.wait_for_function("document.querySelector('#ecuenta').innerText.includes('Capitan')");foto('portada',4);da('#empieza');g.wait_for_function("!document.querySelector('#vestidor').hidden")
        si('la primera vez sale crear, sin volver a una lista vacía',ve('#vnombre') and not ve('#elenco'));foto('crear');prenda(0);pasa(3)
        H_=e("[...document.querySelectorAll('#vhuecos button')].map(x=>x.textContent)");print(H_);si('solo lo que es fijo',len(H_)==5)
        da('#vlisto');si('sin nombre, lo dice',bool(di('#vmal')) and not ve('#vseguro'))
        hueco(1);prenda(1);foto('cara_veterano');prenda(3);foto('cara_nariz');hueco(4);prenda(6);foto('barba')
        e("()=>{const i=document.querySelector('#vnombre');i.value='  doña brígida ';return 0}");da('#vlisto');foto('seguro',20);si('pide confirmar',ve('#vseguro'));da('#vsi');g.wait_for_function("document.querySelector('#vmal').textContent");si('nombre de un patrón, no',ve('#vnombre'));foto('cogido',4)
        e("()=>{document.querySelector('#vnombre').value='rodrigo de la cueva';return 0}");da('#vlisto');si('arregla el nombre',di('#vcomo')=='Rodrigo de la Cueva');as0=e('K.yoV.aspecto.join()');da('#vsi');g.wait_for_function("!document.querySelector('#elenco').hidden");foto('lista_uno');si('está en la lista','Rodrigo de la Cueva' in di('#ellista'))
        e("document.querySelector('.ficha.nueva').click()");pasa(2);da('#vazar');e("()=>{document.querySelector('#vnombre').value='Barba Negra';return 0}");da('#vlisto');da('#vsi');g.wait_for_function("document.querySelectorAll('.ficha:not(.nueva)').length===2");foto('lista_dos')
        e("document.querySelector('.ficha').click()");foto('elegido');si('se ve al elegido',e('K.yoV.aspecto.join()')==as0);da('#elentra');g.wait_for_function("document.documentElement.classList.contains('juega')&&K.co.yo");pasa(20)
        yo="[...K.co.gente.values()].find(p=>p.id===K.co.yo)";si('dentro, con su nombre y su cara',e(yo+'.nombre')=='Rodrigo de la Cueva' and e(yo+'.as.join()')==as0);si('sin botón de la camisa',not e("!!document.querySelector('#bropa')") and e('!K.vest.abierto&&!document.querySelector("#portada")'));foto('dentro',30)
        # la ropa: en la calle no; en la sastrería, sí
        ac="K.acciones().map(a=>a.t)";si('en la calle no hay vestidor',not any('ropa' in x for x in e(ac)))
        e("()=>{const a=K.yoV.aspecto.slice();a[3]=0;a[0]=1;K.envia({tipo:'aspecto',as:a});return 0}");g.wait_for_timeout(500);pasa(4);si('y a la fuerza tampoco',e('K.yoV.aspecto.join()')==as0)
        # se le lleva a la sastrería por dentro del servidor: la prueba es de la ropa, no de andar
        urllib.request.urlopen(f"http://127.0.0.1:{w['http']}/_lleva").read();g.wait_for_timeout(600);pasa(30);print(e(ac));si('en la sastrería, comprar y cambiarse',any('Cambiarte' in x for x in e(ac)))
        e("K.acciones().find(a=>a.t==='Comprar ropa').f();0");pasa(4);e("[...document.querySelectorAll('.tprenda')].find(x=>/lino|[Ll]inen/.test(x.textContent)).click()");da('#tipaga');g.wait_for_timeout(700);foto('comprada');si('comprada y puesta',e('K.yoV.aspecto[3]')==4 and ('puesta' in di('#tipaga') or 'wearing' in di('#tipaga')));da('#tisale');pasa(6)
        e("K.acciones().find(a=>a.t==='Cambiarte de ropa').f();0");foto('vestidor');V_=e("[...document.querySelectorAll('#vhuecos button')].map(x=>x.textContent)");print(V_);si('en el vestidor, solo ropa',not ve('#vseguro') and not any(x in V_ for x in ['Cuerpo','Cara','Piel','Pelo','Barba']));e("[...document.querySelectorAll('#vprendas button')].find(x=>/raída|[Rr]agged/.test(x.textContent)).click()");g.wait_for_timeout(1200);pasa(4);si('se cambia',e('K.yoV.aspecto[3]')==3);da('#vlisto');pasa(3);si('y el servidor lo sabe',e(yo+".v?0:K.yoV.aspecto[3]")==3 and json.load(urllib.request.urlopen(f"http://127.0.0.1:{w['http']}/_lleva"))[3]==3)
        e("K.perfil.abre();0");foto('perfil',10);si('cambiar de personaje, en el perfil',ve('#peotro'))
        print(e(ac));print('errores',[x for x in g.errores if 'ERR_' not in x][:4]);b.close()
finally:P.kill()
sys.exit(1 if MAL else 0)
