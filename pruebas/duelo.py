# El duelo dentro del juego. python3 pruebas/duelo.py [movil] [sitio|pelea…] -> capt/du_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (900,560);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo or 'pelea' in sys.argv else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.pueblo.todo',timeout=300000);t=[500.]
    def pasa(k,d=.05,mudo=True):
        for i in range(k):t[0]+=d;g.evaluate('([t,m,d])=>{window.HORA=t;window.MUDO=m;K.cuadro(d,t);return 0}',[t[0],mudo and i<k-1,d])
    def foto(q):g.screenshot(path=f'capt/du_{n}_{q}.jpg',quality=90,type='jpeg')
    def pon(x,z,a,bb,d):
        g.evaluate("([x,z,a,b,d])=>{K.luz('dia');const j=K.red.yo;j.x=x;j.z=z;j.alto=null;for(const u of [2,0])K.al({tipo:'sitio',marco:'p0',x:x+u,z,nivel:'cubierta',y:1.68});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}",[x,z,a,bb,d])
    pon(15.6,-3,0,.3,8);pasa(4)
    for _ in range(80):
        if g.evaluate('K.esgrima.lista'):break
        g.wait_for_timeout(250);pasa(1)
    print('lista',g.evaluate('K.esgrima.lista'),g.errores[:3]);pasa(20)
    if 'pelea' not in sys.argv:
        for q,v in dict(entrada=(15.6,-3.2,0,.30,6),lado=(12.6,-2.6,.75,.35,9),punta=(15.6,9,3.14,.3,8),armero=(16.4,-.2,1.2,.12,2.2),lejos=(6,20,-2.2,.3,18)).items():pon(*v);pasa(14);foto(q)
    pon(15.6,-2.4,0,.3,6);pasa(6);print(g.evaluate("K.acciones().map(a=>a.t)"));g.evaluate("K.acciones().find(a=>/esgrima/.test(a.t)).f()");pasa(2);foto('menu');g.click('#eva');pasa(20);foto('va')
    for _ in range(300):
        if g.evaluate("K.esgrima.est")=='juego':break
        pasa(2)
    pasa(12);foto('saludo');pasa(30)
    g.evaluate("""()=>{window.BOT=()=>{const E=K.esgrima,P=E.P;if(!P||E.est!=='juego')return;const m=E.mando,a=P.p[0],o=P.p[1],d=Math.hypot(a.x-o.x,a.z-o.z);m.frente=d>1.55?1:0;const k=(window.kB=(window.kB||0)+1);if(d<1.8){if(k%34===0)E.aprieta('a');if(k%34===3)m.a=false;if(k%101===60)E.aprieta('e');if(k%101===63)m.e=false}m.g=['prepara','rapido'].includes(o.est)&&k%3!==0}}""")
    for i in range(6 if 'pelea' not in sys.argv else 12):
        for _ in range(16):g.evaluate('BOT()');pasa(1,.034)
        foto(f'pelea{i}')
    print(g.evaluate("[K.esgrima.est,K.esgrima.P&&K.esgrima.P.p.map(p=>[p.est,p.vida])]"),g.errores[:4]);b.close()
