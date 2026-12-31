# Los Hornos dentro del juego. python3 pruebas/pueblo_g.py [movil] [toma…] -> capt/g_<p|m>_<toma>.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: x, z, altura del suelo, giro de la cámara, inclinación, distancia, hora
N=2
T=dict(lengua=(-20,-4,-.5,-1.57,.3,12,'dia'),muelle=(0,30,0,3.14159,.12,7,'dia'),lejos=(0,62,0,3.14,.25,20,'dia'),plaza=(3,-24,-.3,3.0,.35,12,'dia'),pie=(0,-5,0,2.6,.3,11,'dia'),hornos=(-46,-3,-.5,2.6,.3,12,'dia'),coral=(-62,3,-1,-2.6,.3,11,'dia'),lenera=(-46,-25,0,3.0,.25,9,'dia'),
 aljibe=(1,-41,.3,3.1,.3,12,'dia'),caleros=(-24,-34,.2,2.8,.3,11,'dia'),caleros2=(29,-35,.3,-2.9,.3,11,'dia'),corral=(50,-48,.8,-2.4,.3,12,'dia'),cruz=(64,4,-.5,-1.2,.25,11,'dia'),casa_a=(50,-29,.3,-2.6,.3,11,'dia'),asent=(33,-12,0,-2.8,.3,10,'dia'),pulpe=(17,-7,-.3,3.1,.3,10,'dia'),
 cal=('h_cal',None,None,0,3.0),pulperia=('h_pulperia',None,None,0,3.0),asentista=('h_asentista',None,None,0,3.0),calero=('h_calero_1',None,None,0,3.0),encasa=('h_casa_a',None,None,0,3.0),noche=(-40,-4,-.5,2.4,.3,12,'noche'),tarde=(0,-6,0,2.2,.3,13,'tarde'),orilla=(14,-2,-.6,-.6,.3,10,'dia'),orilla2=(14,-2,-.6,-.6,.3,10,'tarde'),orilla3=(14,-2,-.6,-.6,.3,10,'noche'),orilla4=(14,-2,-.6,-.6,.3,10,'alba'),mar=(0,69,0,3.14,.35,45,'dia'))
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);t0=time.time()
        g.evaluate("K.red.mundo.m_paso=()=>{};window.N=2;K.al({tipo:'sitio',marco:'p2',x:0,z:20,nivel:'cubierta',y:1.7});0");[g.evaluate('i=>{K.cuadro(.05,400+i*.05);return 0}',i) for i in range(4)];g.wait_for_function('K.pueblos[2].todo',timeout=300000);print('pueblo puesto',round(time.time()-t0,1),'s');t=[500.];g.evaluate("window.N=2;K.red.mundo.m_paso=()=>{};0")
        for q in ([a for a in sys.argv[1:] if a in T] or T):
            v=T[q]
            g.evaluate("""async([v])=>{const P=K.pos;let x=v[0],z=v[1],y=v[2],a=v[3],b=v[4],d=v[5];if(typeof x==='string'){const E=K.pueblos[N].EDI.find(e=>e.c.c===x),c=E.c,s=E.L.salas[0].r,lx=v[1]??(s[0]+s[2])/2,lz=v[2]??(s[1]+s[3])/2;y=v[3];a=v[4];b=.8;d=9;x=c.x+lx*c.co+lz*c.si;z=c.z-lx*c.si+lz*c.co;y+=c.y}else K.luz(v[6]);
             K.al({tipo:'sitio',marco:'p'+N,x:x+2,z,nivel:'cubierta',y:y+1.68});K.al({tipo:'sitio',marco:'p'+N,x,z,nivel:'cubierta',y:y+1.68});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[v])
            def pasa(k):
                for i in range(k):t[0]+=.1;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
            pasa(3)
            for _ in range(60):
                if not g.evaluate("K.pueblos[N].EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?11:20))"):break
                g.wait_for_timeout(300);pasa(1)
            pasa(16);g.wait_for_timeout(100);g.screenshot(path=f'capt/g_{n}_{q}.jpg',quality=88,type='jpeg');print(q,g.evaluate('[K.E.tri,K.E.lla,K.pueblos[N].nombre(t=>t),K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
        b.close()
