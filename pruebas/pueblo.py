# El pueblo dentro del juego. python3 pruebas/pueblo.py [movil] [toma…] -> capt/pu_<p|m>_<toma>.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: x, z, altura del suelo, giro de la cámara, inclinación, distancia, hora
T=dict(muelle=(0,30,0,3.14159,.12,7,'dia'),plaza=(0,-6,0,2.6,.42,11,'dia'),calle=(0,-20,0,3.0,.25,7,'dia'),ermita=(0,-35,0,3.14,.2,9,'dia'),playa=(-49,-6,0,2.2,.3,11,'dia'),varadero=(28,-7,0,-2.2,.3,11,'dia'),lejos=(0,62,0,3.14,.25,20,'dia'),
 taberna=('taberna',-1.6,-2.2,0,3.0),arriba=('taberna',-2.7,-3,3.25,3.0),aduana=('aduana',None,None,0,3.0),almacen=('almacen',None,None,0,-1.6),noche=(0,-6,0,2.6,.42,11,'noche'),tarde=(-14,-8,0,2.2,.25,12,'tarde'),alba=(-14,-8,0,2.2,.25,12,'alba'),capitania=(-9.7,-8.4,0,3.14,.25,9,'dia'))
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);t0=time.time()
        g.wait_for_function('K.pueblo.todo',timeout=300000);print('pueblo puesto',round(time.time()-t0,1),'s');t=[500.];g.evaluate("K.red.mundo.m_paso=()=>{};0")
        for q in ([a for a in sys.argv[1:] if a in T] or T):
            v=T[q]
            g.evaluate("""async([v])=>{const P=K.pos;let x=v[0],z=v[1],y=v[2],a=v[3],b=v[4],d=v[5];if(typeof x==='string'){const E=K.pueblo.EDI.find(e=>e.c.c===x),c=E.c,s=E.L.salas[0].r,lx=v[1]??(s[0]+s[2])/2,lz=v[2]??(s[1]+s[3])/2;y=v[3];a=v[4];b=.8;d=9;x=c.x+lx*c.co+lz*c.si;z=c.z-lx*c.si+lz*c.co;y+=c.y}else K.luz(v[6]);
             K.al({tipo:'sitio',marco:'p0',x:x+2,z,nivel:'cubierta',y:y+1.68});K.al({tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y:y+1.68});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[v])
            def pasa(k):
                for i in range(k):t[0]+=.1;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
            pasa(3)
            for _ in range(60):
                if not g.evaluate("K.pueblo.EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?14:21))"):break
                g.wait_for_timeout(300);pasa(1)
            pasa(16);g.wait_for_timeout(100);g.screenshot(path=f'capt/pu_{n}_{q}.jpg',quality=88,type='jpeg');print(q,g.evaluate('[K.E.tri,K.E.lla,K.pueblo.nombre(t=>t),K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
        b.close()
