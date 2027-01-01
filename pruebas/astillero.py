# El astillero dentro del juego: el trato con el maestro y las tres faenas, en su sitio. python3 pruebas/astillero.py A|C [movil [apaisado]] [ingles] [costilla|tabla|calafate] [noche|tarde|alba] -> capt/as_<puerto>_<p|m|a>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;ap='apaisado' in sys.argv;W,H=(844,390) if ap else (390,844) if mo else (1280,800);I='C' if 'C' in sys.argv else 'A';N=3 if I=='C' else 0;n=I.lower()+'_'+('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.];hora=next((a for a in sys.argv if a in('noche','tarde','alba')),None)
NOM=dict(costilla=('Labrar la costilla','Shap'),tabla=('Poner la tabla','Hang'),calafate=('Calafatear','Caulk'))
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("n=>{window.N=n;window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);return 0}",N)
    def pasa(k,dt=.1,ver=True):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ver or i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(150);pasa(1,.03);g.screenshot(path=f'capt/as_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def pon(x,z,a,b_=.35,d=8):
        e("""([x,z,a,b,d])=>{const m='p'+N,y=K.PUERTOS[N].pueblo.alt(x,z)+1.68;K.al({tipo:'sitio',marco:m,x:x+.3,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:m,x,z,nivel:'cubierta',y});Object.assign(J_(),{marco:m,x,z,nivel:'cubierta',alto:{m,x,z,y}});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[x,z,a,b_,d])
    def boton(x):e("t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0}",x)
    a=e("n=>{const a=K.ASTILLEROS.find(a=>a.puerto===n);return[a.maestro.x,a.maestro.z,a.maestro.giro,a.faenas]}",N)
    pon(a[0]-1.6,a[1]+1.,2.4);pasa(3);g.wait_for_function('K.pueblos[N].todo',timeout=300000)
    if hora:e("h=>{K.luz(h);return 0}",hora)
    pon(a[0]-1.6,a[1]+1.,2.4);pasa(25)
    for _ in range(40):
        if e("[...document.querySelectorAll('#manos button')].some(b=>/astillero|shipyard/i.test(b.textContent))"):break
        g.wait_for_timeout(300);pasa(1)
    for _ in range(80):
        if e("K.vecinos.L.at(-1).v?.vestido"):break
        g.wait_for_timeout(300);pasa(1)
    pasa(4);foto('0_maestro');print(e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"));boton('shipyard' if en else 'astillero');pasa(2);foto('1_trato')
    for f in a[3]:
        q=[x for x in NOM if x in sys.argv]
        if q and f not in q:continue
        if e("K.astil.modo"):break
        if not e("K.astil.menu"):boton('shipyard' if en else 'astillero')
        boton(NOM[f][en]);
        for _ in range(200):
            if e("!!K.astil.modo"):break
            g.wait_for_timeout(100);pasa(1,.05,False)
        g.wait_for_timeout(300);pasa(30,.05,False);foto(f'2_{f}_ayuda');e("K.astil.ayuda(false)");pasa(80,.04,False);foto(f'3_{f}');print(f,e("[K.E.tri,K.E.lla]"))
        if 'vistas' in sys.argv:
            for k,(y,pz) in dict(iz=(-.9,0),de=(.9,0),alto=(0,.45)).items():
                if f=='calafate':break
                e("([y,p])=>{Object.assign(K.astil.obra.giro,{y,p,z:1.8});return 0}",[y,pz]);pasa(90,.04,False);foto(f'4_{f}_{k}')
        g.keyboard.press('Escape');e("document.querySelector('#tab:not([hidden]) .q.s,#cal:not([hidden]) .q.s').click();0");pasa(30);foto(f'5_{f}_sale')
    print('errores',g.errores);b.close()
