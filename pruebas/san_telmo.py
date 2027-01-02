# San Telmo del Abrigo dentro del juego. python3 pruebas/san_telmo.py [movil] [toma…] -> capt/st_<p|m>_<toma>.jpg
import sys,time,os;os.environ.setdefault('PAGINA','http://127.0.0.1:8099/jugar/demo/local.html');sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: x, z, giro de la cámara, inclinación, distancia, luz
T=dict(muelle=(0,40,0,.25,14,'dia'),malecon=(-20,-8,.9,.3,16,'dia'),real=(0,-30,0,.35,12,'dia'),plaza=(0,-76,0,.5,22,'dia'),plaza2=(4,-96,3.14,.35,18,'dia'),aduana=(17,-9,0,.4,20,'dia'),pesaje=(8,-17.5,0,.9,11,'dia'),taberna=(-19,-18,0,.9,12,'dia'),cabildo=(-50,-64,1.57,.45,14,'dia'),tapada=(-60,-64,0,.5,14,'dia'),hospital=(52,-109,1.2,.5,16,'dia'),huertas=(-60,-148,.6,.5,16,'dia'),pesquero=(-150,-18,.5,.4,16,'dia'),castillo=(-196,-44,1.57,.4,24,'dia'),arsenal=(112,-49,-1.2,.4,22,'dia'),cabotaje=(-108,50,0,.3,20,'dia'),sastreria=(-25.4,-66,0,.8,10,'dia'),alto=(0,-60,0,1.2,45,'dia'),tarde=(0,0,0,.3,20,'tarde'),tonel=(-19.9,-18.4,0,.8,7,'dia'),compra=(-23.5,-63.05,3.14,.8,7,'dia'),armeria=(-43.5,-44.4,0,.9,8,'dia'),lonja=(-103,-18,0,.8,9,'dia'),romana=(-106,-6,2.6,.4,14,'dia'),noche=(-10,-8,.6,.3,16,'noche'))
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&flota&calidad='+(os.environ.get('CAL') or ('baja' if mo else 'media'))+('&tactil' if mo else ''),mo);t=[500.];g.set_default_timeout(400000)
        g.evaluate("window.MUDO=1;K.red.mundo.m_paso=()=>{};0");g.wait_for_function('window.K&&K.PUERTOS&&K.pos',timeout=100000);g.wait_for_timeout(3000);print('dentro',flush=True)
        def al(v):g.evaluate("""([v])=>{let [x,z,a,b,d,lu]=v;K.luz(lu);const y=1.68+K.PUERTOS[5].pueblo.piso(x,z,Math.max(z>-3?.1:-9,K.PUERTOS[5].pueblo.alt(x,z)+.4));K.al({tipo:'sitio',marco:'p5',x:x+.5,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:'p5',x,z,nivel:'cubierta',y});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[v])
        def pasa(k,ve=False):
            for i in range(k):t[0]+=.1;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],not ve or i<k-1])
        al(T['muelle']);pasa(2);t0=time.time()
        for i in range(400):
            if g.evaluate("K.pueblos[5].todo&&K.pueblos[5].repes?.hecho"):break
            g.wait_for_timeout(1000);pasa(1)
            if i%10==0:print(round(time.time()-t0),g.evaluate('[K.pueblos[5].todo,K.pueblos[5].EDI.length,K.pueblos[5].EDI.filter(e=>e.est>0).length,K.pueblos[5].repes?.lejos.length,K.pueblos[5].repes?.NIV.l.length]'),len(g.errores),flush=True)
        print('cargado',i,g.errores[:5],flush=True)
        for q in ([a for a in sys.argv[1:] if a in T] or T):
            al(T[q]);pasa(3)
            for _ in range(60):
                if not g.evaluate("K.pueblos[5].EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?10:28))"):break
                g.wait_for_timeout(300);pasa(1)
            pasa(14,True);g.wait_for_timeout(100);g.screenshot(path=f'capt/st_{n}_{q}.jpg',quality=88,type='jpeg',timeout=180000);print(q,g.evaluate('[K.E.tri,K.E.lla,K.pueblo.nombre(t=>t),K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
        b.close()
