# El barrio pesquero, el muelle y las faenas de la pesca dentro del juego. python3 pruebas/barrio.py [movil] [toma…] -> capt/ba_<p|m>_<toma>.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: x, z, altura (None: la del suelo), giro de la cámara, inclinación, distancia, hora
T=dict(bote3=(-29,1.2,None,1.57,.75,9,'dia'),bote2=(8,2,None,2.2,.7,9,'dia'),bote=(-136,30,None,2.4,.6,9,'dia'),varado=(-148,19,None,.6,.45,9,'dia'),llegada=(-140,8,None,1.57,.3,16,'dia'),calle=(-158,44,None,3.14,.35,16,'dia'),calle2=(-158,44,None,0,.35,16,'dia'),casas=(-157,24,None,1.57,.35,17,'dia'),casas2=(-157,68,None,1.57,.35,17,'dia'),plaza=(-155,45,None,1.57,.3,16,'dia'),muelle=(-142,49.5,None,1.57,.25,12,'dia'),mar=(-142,49.5,None,-1.57,.25,12,'dia'),punta=(-112,54.5,None,1.57,.3,18,'dia'),senda=(-120,0,None,1.3,.3,13,'dia'),tarde=(-155,45,None,1.0,.3,16,'tarde'),noche=(-155,45,None,2.0,.35,15,'noche'),orilla=(-146,38,None,2.6,.5,9,'dia'),orilla2=(-146,60,None,.6,.5,9,'dia'),dentro_e=(-166.5,12.5,None,1.57,.8,9,'dia'),dentro_f=(-170.5,28.5,None,1.57,.8,9,'dia'),dentro_g=(-171.5,61.5,None,1.57,.8,9,'dia'),dentro_h=(-166.5,77.5,None,1.57,.8,9,'dia'),senda2=(-93,-5,None,2.2,.25,9,'dia'),senda3=(-93,-5,None,-1.2,.25,9,'dia'),senda4=(-80,-7,None,1.3,.3,11,'dia'),casa_e=(-152,12,None,1.4,.2,13,'dia'),arboles=(-160,4,None,0,.15,9,'dia'),alto=(-152,45,None,1.57,1.0,45,'dia'))
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.pueblo.todo',timeout=400000);t=[500.];g.evaluate("K.red.mundo.m_paso=()=>{};0")
        for q in ([a for a in sys.argv[1:] if a in T] or T):
            v=T[q]
            g.evaluate("""([v])=>{let [x,z,y,a,b,d,lu]=v;K.luz(lu);if(y===null)y=1.68+K.pueblo.P.pueblo.piso(x,z,30);K.al({tipo:'sitio',marco:'p0',x:x+2,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[v])
            def pasa(k):
                for i in range(k):t[0]+=.1;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
            pasa(3)
            for _ in range(60):
                if not g.evaluate("K.pueblo.EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?14:21))"):break
                g.wait_for_timeout(300);pasa(1)
            pasa(12);g.wait_for_timeout(100);g.screenshot(path=f'capt/ba_{n}_{q}.jpg',quality=88,type='jpeg');print(q,g.evaluate('[K.E.tri,K.E.lla,K.pueblo.nombre(t=>t),K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
        b.close()
