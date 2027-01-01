# El astillero contra el servidor de verdad, con red lenta: andar hasta el maestro, trabajar, y que el servidor pague o no. python3 pruebas/astillero_red.py
import sys,math,json,time,subprocess,urllib.request;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8291;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5);n=[0]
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
  with sync_playwright() as p:
    a=J(p,'Valravn',False);JS.append(a);a.g.wait_for_timeout(1500)
    for x,z in((0,-6),(14,-10.5),(26,-9.6),(41.9,-8.9)):a.ve(x,z,.35)
    a.g.wait_for_timeout(800);foto('astillero');yo=lambda:next(x for x in est()['gente'] if x['nombre']=='Valravn');print('sitio',a.e("[K.pos.x,K.pos.z]"),'reales',a.e('K.co.reales'))
    a.e("K.astil.abre();0");a.g.wait_for_timeout(300);a.g.locator('#asfaenas button').first.click();a.g.wait_for_function("K.astil.modo",timeout=90000);a.g.wait_for_timeout(1500);a.foto('trabaja');a.e("K.astil.ayuda(false);window.Q0=[K.pos.x,K.pos.z];K.tec.add('KeyW');0");a.g.wait_for_timeout(1500);print('no anda',a.e("K.tec.delete('KeyW');Math.hypot(K.pos.x-Q0[0],K.pos.z-Q0[1])"))
    a.e("K.envia({tipo:'astillero',v:'hecho',k:0,g:[[1,1,1],[1,1,1],[1,1,1]]});0");a.g.wait_for_timeout(900);print('haciendo trampa',a.e("K.co.reales||0"));r=a.e("K.co.reales||0");a.e("K.astil.obra.R.querySelector('.q.s').click();0");a.g.wait_for_timeout(500)
    # una de verdad: los golpes los da la cuenta de la propia página, por el mismo camino que el ratón
    a.e("K.astil.abre();0");a.g.wait_for_timeout(300);a.g.locator('#asfaenas button').first.click();a.g.wait_for_function("K.astil.modo",timeout=90000);a.g.wait_for_timeout(600);a.e("K.astil.ayuda(false);0");t=time.time()
    while not a.e("!!K.astil.obra.W.as") and time.time()-t<240:
        a.e("""()=>{const O=K.astil.obra,W=O.W;if(O.E.golpe||W.mala)return;let m=null;for(let x=.02;x<1.9;x+=.05)for(const d of[-1,1])for(const p of[.08,.2,.35,.5,.7,.9]){const X=Math.round(x*1000)/1000,c=O.corte(X,d,p);if(c.raja>.1)continue;let s=0,f=0;for(const[i,y]of c.C)if(y<W.h[i]){s+=W.h[i]-Math.max(y,W.t[i]);f=Math.max(f,W.t[i]-y)}if(f<.006&&(!m||s>m.s))m={s,x:X,d,p}}if(m){O.apunta(m.x,m.d,m.p);O.da()}}""");a.g.wait_for_timeout(120)
    a.foto('labrada');a.e("K.astil.obra.W.as.fill(0);K.astil.obra.frota(.9,0);0")
    for i in range(200):
        a.e("i=>{K.astil.obra.frota(.95+.4*Math.sin(i*.7),.04*Math.sin(i*.2))}",i);a.g.wait_for_timeout(80)
        if a.e("!!K.astil.obra.W.fin"):break
    a.g.wait_for_timeout(4000);a.foto('cobra');print('golpes',a.e("K.astil.obra.golpes.length"),'segundos',round(time.time()-t),'reales',r,'->',a.e("K.co.reales"),a.e("document.querySelector('#tab .fin')?.innerText"));assert a.e("K.co.reales")==r+15
    a.e("K.astil.obra.R.querySelector('.q.s').click();0");a.g.wait_for_timeout(600);x0=a.e("K.pos.x");a.ve(38.5,-9.3,.4);print('vuelve a andar',x0,a.e("K.pos.x"));print('errores',a.g.errores)
finally:sv.kill()
