# dos navegadores de verdad, uno de PC y otro de móvil, contra el servidor con 75 ms por lado y vaivén: el viaje entero entre dos. python3 pruebas/pareja.py
import sys,math,json,time,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8191;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);n=[0]
est=lambda:json.load(urllib.request.urlopen(f'http://127.0.0.1:{P+1}'));T0=time.time()
class J:
    def __init__(s,p,nombre,mv):
        s.mv=mv;s.nombre=nombre;s.w,s.h=(390,844) if mv else (1280,720);s.b,s.g=abre(p,s.w,s.h,f'calidad=baja&servidor=ws://127.0.0.1:{P}'+('&tactil' if mv else ''),mv);s.e=s.g.evaluate
        s.e("window.MUDO=1;HTMLCanvasElement.prototype.setPointerCapture=()=>{};window.U=performance.now();window.PASOS=[];setInterval(()=>{const q=performance.now(),d=Math.min(.1,(q-U)/1000);U=q;window.OBJ&&(()=>{const [x,z,t]=OBJ,dx=x-K.pos.x,dz=z-K.pos.z,l=Math.hypot(dx,dz);if(l<t){OBJ=null;K.tec.delete('KeyW');return}K.C.a=K.C.da=Math.atan2(dx,dz);K.tec.add('KeyW')})();window.GOB&&GOB();K.cuadro(d)},33)")
        s.e("(window.ENTRA=async n=>{const q=s=>document.querySelector(s),b=t=>[...document.querySelectorAll('#eotras button')].find(x=>x.textContent===t),w=async f=>{for(let i=0;i<200&&!f();i++)await new Promise(r=>setTimeout(r,50));return f()};await w(()=>b('Tengo un código de invitación'));b('Tengo un código de invitación').click();b('Entrar solo con el código').click();q('#empieza').click();await w(()=>!q('#vestidor').hidden);q('#vnombre').value=n;q('#vlisto').click();q('#vsi').click()})"+f"({json.dumps(nombre)})");s.g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=15000)
    def ve(s,x,z,t=.22,tope=70,espera=True):
        s.e(f"window.OBJ=[{x},{z},{t}]")
        if espera:s.llega(tope)
    def llega(s,tope=70):
        try:s.g.wait_for_function("!window.OBJ",timeout=tope*1000)
        except Exception:raise SystemExit(f"{s.nombre} no llega: {s.e('[K.pos,OBJ,K.miMarco()]')}")
        s.g.wait_for_timeout(250)
    def acc(s):return s.e("K.acciones().map(q=>q.t)")
    def boton(s,t,tope=8):
        q=s.g.locator('#manos button',has_text=t).first
        try:q.wait_for(timeout=tope*1000);q.dispatch_event('click')
        except Exception:foto('fallo');raise SystemExit(f"{s.nombre} sin botón {t}: {s.acc()} {s.meta()} {est()['naves']}")
        s.g.wait_for_timeout(450)
    def meta(s):return s.e("document.querySelector('#meta').textContent")
    def foto(s,t):s.e("window.MUDO=0;K.cuadro(.016);window.MUDO=1");s.g.wait_for_timeout(150);s.g.screenshot(path=f"capt/{'m' if s.mv else 'p'}_{n[0]:02d}_{t}.jpg",type='jpeg',quality=86)
    def ev(s,t,x,y):s.g.dispatch_event('#lienzo',t,dict(pointerId=4,clientX=x,clientY=y,pointerType='touch' if s.mv else 'mouse',bubbles=True))
    def aros(s,k,obj):
        s.g.wait_for_timeout(1400);s.ev('pointerdown',s.w/2,s.h*.3)
        for i in range(k):
            m=s.e("document.querySelector('#nodo').style.transform.match(/-?[\\d.]+/g).map(Number)");s.ev('pointermove',*m);s.g.wait_for_timeout(130)
            if i==obj:foto('aros')
        s.ev('pointerup',5,5)
    def tira(s,f,tope=60,en=None):
        for i in range(tope):
            if s.e("K.faena?.tipo")!=f:return i
            s.ev('pointerdown',s.w/2,s.h*.35);s.ev('pointermove',s.w/2,s.h*.65);s.ev('pointerup',s.w/2,s.h*.65);s.g.wait_for_timeout(330)
            if i==en:foto(f)
def foto(t):
    n[0]+=1;print(f'{time.time()-T0:5.0f}s',t,flush=True)
    for j in JS:j.foto(t)
def espera(f,tope,q):
    t=time.time()
    while time.time()-t<tope:
        if f(est()):return
        time.sleep(.3)
    foto('fallo');raise SystemExit('no pasa: '+q+' '+json.dumps(est()['naves'])[:1500])
JS=[]
try:
  with sync_playwright() as p, sync_playwright() if False else open('/dev/null') as _:
    a=J(p,'Valravn',False);JS.append(a);b=J(p,'Yara',True);JS.append(b);nv=lambda e:next(x for x in e['naves'] if x['id']=='n1');S=lambda e,k:next(x for x in e['gente'] if x['nombre']==k)
    b.e("K.C.a=K.C.da=.2");a.g.wait_for_timeout(700);foto('juntos')
    # el aspecto: cada uno ve al otro como se ha vestido, y si se cambia, también
    b.e("K.vest.abre();0");b.g.wait_for_timeout(400);b.g.locator('#vhuecos button',has_text='Pelo').click();b.g.locator('#vprendas button',has_text='Trenza').click();b.g.wait_for_timeout(1500);b.foto('vestidor');b.g.locator('#vhuecos button',has_text='Camisa').click();b.g.locator('#vprendas button',has_text='por fuera').click();b.g.locator('#vcolores button').nth(2).click();b.g.wait_for_timeout(1200);b.foto('camisa');b.g.locator('#vlisto').click();b.g.wait_for_timeout(1500)
    lo=b.e("K.yoV.aspecto.join()");ve=a.e("(p=>p.v.aspecto.join()+'|'+p.v.peinado)([...K.co.gente.values()].find(p=>p.id!==K.co.yo&&p.id[0]==='j'))");assert ve==lo+'|trenza' and lo.startswith('7,') and ',1,2,' in lo,(lo,ve);print('aspecto',lo,'visto por el otro',ve)
    # hablar
    a.g.keyboard.press('Enter');a.g.fill('#ctexto','¿Te vienes a la otra isla?');a.g.keyboard.press('Enter');b.g.locator('#bhabla').click();b.foto('hablar');b.g.locator('#rapidas button',has_text='¡Hola!').first.click();a.g.wait_for_timeout(700)
    assert a.e("Object.values(K.charla.bocas).length")==2 and b.e("Object.values(K.charla.bocas).length")==2,(a.e("K.charla.bocas"),b.e("K.charla.bocas"));a.ve(-.2,27,espera=False);b.ve(.9,30);a.llega();a.e("K.C.a=K.C.da=.4;K.C.d=4");b.e("K.C.a=K.C.da=Math.PI+.3;K.C.d=4");b.g.wait_for_timeout(500)
    b.g.locator('#bhabla').click();b.g.locator('#rapidas button',has_text='Saludar').click();b.g.locator('#bhabla').click();b.g.fill('#ctexto','Claro. ¿Llevamos algo?');b.g.locator('#charla button[type=submit]').click();b.g.wait_for_timeout(700);foto('charla')
    # el tablón está ante la capitanía: hasta allí a pie, y de allí al almacén
    PLAZA=[(.1,-1),(-3.2,-8.4)];ALM=[(-6,-7),(-14,-10.2),(-28.4,-9.9),(-31.4,-9.8)];VUELTA=[(-31.4,-9.8),(-28.4,-9.9),(-14,-10.2),(-6,-7),(.1,-1),(.2,20),(.2,42)]
    def van(j,l,tol=.45):
        for q in l:j.ve(*q,tol,tope=150)
    van(a,PLAZA);a.ve(-4.2,-10.0);a.boton('Mirar el tablón');a.foto('tablon');a.g.locator('.hoja',has_text='Cuatro bultos').locator('.coge').click();a.g.wait_for_timeout(900);assert a.e('!!K.co.mia')
    van(b,PLAZA);b.ve(-4.9,-9.9);b.boton('Mirar el tablón');b.foto('tablon2');b.g.locator('.hoja',has_text='Ya va Valravn').locator('.coge').click();b.g.wait_for_timeout(900);a.g.locator('#btareas').click();a.g.wait_for_timeout(300);foto('tareas');a.g.locator('#tcierra').click()
    van(a,ALM);a.ve(-32.0,-11.1);van(b,ALM);b.ve(-31.2,-11.6,.35);foto('almacen');a.boton('Coger');b.boton('Coger');a.g.wait_for_timeout(500);foto('cogen');assert a.e('K.cargado')and b.e('K.cargado')
    van(b,VUELTA[:4]);foto('por_la_plaza');van(b,VUELTA[4:]);espera(lambda e:nv(e)['fase']=='amarrado',80,'amarrado');van(a,VUELTA)
    b.ve(1.0,45.45);b.boton('Subir');b.g.wait_for_timeout(1500);foto('pasarela');b.g.wait_for_function("K.miMarco()[0]=='n'&&!K.faena",timeout=9000);b.ve(-1.05,-2.95,.12);b.ve(0,-2.9,.15);b.ve(0,.3);b.ve(.72,.4);foto('bodega');b.boton('Estibar');b.ve(0,.3);b.ve(0,-2.9,.15);b.ve(-1.05,-2.95,.12)
    # al vuelo: uno lo lanza desde el muelle y el otro, quieto y de cara, lo caza en cubierta
    a.ve(1.6,49.2,.12);b.ve(-1.05,.2);b.ve(-.75,1.0,.12);b.e("K.girado(-Math.PI/2);0");a.e("K.C.a=K.C.da=Math.PI/2;0");time.sleep(1.2)
    a.g.keyboard.down('KeyF');a.g.wait_for_function("document.querySelector('#fuerza i').style.width.replace('%','')>=48",timeout=9000);a.foto('apunta');a.g.keyboard.up('KeyF');time.sleep(2.2);foto('al_vuelo');print('lanzado:',b.e('K.cargado'),nv(est())['encargo'],b.e("K.act.sue.length"));assert b.e('K.cargado'),'no lo caza'
    b.ve(-1.05,.2);b.ve(-1.05,-2.95,.12);b.ve(0,-2.9,.15);b.ve(0,.3);b.ve(.72,.4);b.boton('Estibar');b.ve(0,.3);b.ve(0,-2.9,.15);b.ve(-1.05,-2.95,.12)
    a.ve(1.0,45.45);a.boton('Subir');a.g.wait_for_function("K.miMarco()[0]=='n'&&!K.faena",timeout=9000);a.ve(-1.05,-2.95,.12);a.ve(0,-2.9,.15);a.ve(0,.3);a.ve(.72,.4)
    # lo demás lo ha llevado Anselmo
    espera(lambda e:nv(e)['encargo']['bodega']==4,260,'la ayuda');foto('ayuda');print('ayudado:',nv(est())['encargo'])
    assert nv(est())['encargo']['bodega']==4;a.boton('Trincar');a.aros(12,5);a.g.locator('#rematar').click();a.g.wait_for_timeout(600);assert nv(est())['trinca']==3;print(a.meta(),'|',b.meta());foto('estibados')
    a.ve(0,.3);a.ve(0,-2.9,.15);a.ve(1.05,-3.4);a.ve(.78,-5.2,.3);a.boton('Mirar la carta');a.g.wait_for_timeout(300);a.foto('carta');a.g.locator('#ccierra').click();b.ve(-.98,2.8);b.ve(-1.2,4.6);b.ve(-1.0,6.5);a.ve(1.0,-6.6,.3);a.ve(-1.0,-6.95,.3)
    b.boton('Soltar la amarra de proa');b.aros(8,3);a.boton('Soltar la amarra de popa');a.aros(8,9);b.tira('cobra',en=3);a.tira('cobra');espera(lambda e:nv(e)['fase']=='sale',12,'sale');foto('sale')
    b.ve(-.98,2.8);b.ve(-.95,.5);b.ve(0,.98,.2);b.boton('Izar');b.g.wait_for_timeout(900);b.tira('halar',en=6);assert b.e("K.faena?.tipo")=='nudo',b.e("K.faena");b.aros(12,7);b.g.wait_for_timeout(400);b.g.locator('#rematar').click();b.g.wait_for_timeout(2500);assert nv(est())['vueltas']==3,nv(est())
    a.ve(0,-6.95,.4);espera(lambda e:nv(e)['fase']=='mar',120,'mar');a.ve(.56,-6.3,.35);a.boton('Coger la caña');a.g.wait_for_timeout(600);assert a.e('K.lleva')
    a.e("window.GOB=()=>{const r=K.ruta.rumbo(K.S);let d=r===null?0:r-K.S.rumbo;d=Math.atan2(Math.sin(d),Math.cos(d));K.canaDedo=Math.round(Math.max(-1,Math.min(1,d*2-K.S.w*5))*20)/20}")
    # lo que se ve: el compañero no resbala por cubierta mientras el barco navega
    b.ve(.98,-2.9,.3);b.e("K.C.a=K.C.da=Math.PI-.3;K.C.d=5");b.g.wait_for_timeout(1500);foto('navegan');a.e("window.MU=[]");
    for j in(a,b):j.e("window.MU=[];const f=K.cuadro;window.GOB2=setInterval(()=>{const o=[...K.co.gente.values()].find(p=>p.id!==K.co.yo&&p.id[0]==='j'),n=K.act;MU.push([K.red.hora(),n.b.x,n.b.z,n.b.rumbo,o.x,o.z,K.propio.e.y])},50)")
    time.sleep(6);ma,mb=[sorted(j.e("(()=>{clearInterval(GOB2);return MU})()")) for j in(a,b)];ds=[];giros=[]
    for q in ma:
        r=min(mb,key=lambda w:abs(w[0]-q[0]))
        if abs(r[0]-q[0])<.02:ds.append(math.hypot(q[1]-r[1],q[2]-r[2]));giros.append(abs(q[6]-r[6]))
    v=[math.hypot(y[1]-x[1],y[2]-x[2])/max(.001,y[0]-x[0]) for x,y in zip(ma,ma[1:]) if y[0]-x[0]>.02];print('barco visto por los dos: separación media %.2f m, máxima %.2f m; altura sobre la ola %.3f m; velocidad entre cuadros %.1f a %.1f m/s'%(sum(ds)/len(ds),max(ds),sum(giros)/len(giros),min(v),max(v)));print('compañero en cubierta: se mueve',round(max(math.hypot(q[4]-ma[0][4],q[5]-ma[0][5]) for q in ma),3),'m estando quieto; red',a.e('K.red.rtt'),'ms, margen',round(a.e('K.red.retraso'),2))
    b.ve(-1.05,-2.95,.12);b.ve(0,-2.95,.12);b.ve(0,.1,.2);b.ve(.62,1.12,.25);a.e("document.querySelector('#bprisa').click()")
    for i in range(400):
        e=nv(est());ac=a.acc()
        if i==20:foto('mar')
        if e['fase']!='mar':break
        tr=a.e("[K.tr.flamea,K.tr.dura]")
        if tr[0]>.1:a.g.keyboard.press('KeyQ')
        if tr[1]>.1:a.g.keyboard.press('KeyX')
        if e['agua']>.1 and not b.e('K.faena?.tipo') and 'Darle a la bomba' in b.acc():
            b.boton('Darle a la bomba');b.g.wait_for_timeout(1200);b.ev('pointerdown',195,300)
            for k in range(14):
                b.ev('pointermove',195,300 if k%2 else 480);b.g.wait_for_timeout(200)
                if k==5:foto('bomba')
            b.ev('pointerup',195,480);b.g.locator('#rematar').click(timeout=900) if b.e('K.faena?.tipo') else 0
        if 'Pedir atraque' in ac:a.e("window.GOB=null;K.canaDedo=null");a.boton('Pedir atraque')
        time.sleep(.5)
    foto('atraca');a.ve(1.0,-5.6,.3);a.ve(.98,.4,.3);a.ve(.1,1.0,.25);
    if 'Arriar la mayor' in a.acc():a.boton('Arriar la mayor')
    b.ve(0,.3);b.ve(0,-2.9,.15);b.ve(-1.05,-2.95,.12);b.ve(-.98,2.8);b.ve(-1.2,4.6);b.ve(-1.0,6.5);espera(lambda e:nv(e)['fase'] in('arrima','amarrado'),150,'arrima');b.boton('Lanzar el cabo');b.g.wait_for_timeout(1200)
    for k,fz in enumerate((.44,.38,.50,.34,.56,.3,.62,.47)):
        if b.e("K.faena?.tipo")!='lanza':break
        b.ev('pointerdown',285,420)
        for q in range(400):
            w=q*.75;b.ev('pointermove',195+90*math.cos(w),420+90*math.sin(w));b.g.wait_for_timeout(34)
            if b.e('K.faena?.f>='+str(fz)):break
        if k==0:b.foto('voltea')
        b.ev('pointerup',195,340);a.g.wait_for_timeout(420)
        if k==0:foto('lanza')
        b.g.wait_for_timeout(2300)
    espera(lambda e:nv(e)['fase']=='amarrado',60,'amarrado en D');a.g.wait_for_timeout(1500);foto('llegan');print(a.meta(),'|',b.meta());assert nv(est())['puerto']==1
    b.ve(-1.2,4.6);b.ve(-.98,2.8);a.ve(-.98,.4,.3)
    for j in(b,a):
        j.ve(-1.05,-2.95,.12);j.ve(0,-2.95,.12);j.ve(0,.3);j.ve(.72,.4);j.boton('Coger');j.ve(0,.3);j.ve(0,-2.9,.15);j.ve(-1.05,-2.95,.12);j.ve(-1.6,-2.55);j.boton('Bajar');j.g.wait_for_function("K.miMarco()[0]=='p'&&!K.faena",timeout=9000);van(j,[(.2,42),(.1,20),(.1,-1),(2,-2.9)]);j.ve(9.4 if j is b else 8.6,-4.6);foto('entrega');j.boton('Entregar')
    espera(lambda e:not any(x['id']=='n1' and x.get('trabajo') for x in e['naves']),200,'la ayuda en Garza')
    a.g.wait_for_timeout(1500);foto('cobran');print([(g['nombre'],g['reales']) for g in est()['gente']]);assert sum(g['reales'] for g in est()['gente'])>=26*2+60,est()['gente'];[j.g.locator('#cocierra').click() for j in(a,b)];a.g.wait_for_timeout(2500);foto('despues')
    # se corta la red y vuelve; y el servidor manda
    b.e("K.red.manda({tipo:'eco',t:0})");a.g.locator('#bgente').click();a.foto('gente');print('errores',a.g.errores[:4],b.g.errores[:4],f'{time.time()-T0:.0f} s')
finally:sv.kill()
