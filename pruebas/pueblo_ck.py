# El Carenero y Los Corrales dentro del juego. python3 pruebas/pueblo_ck.py C|K [movil] [toma…] -> capt/<c|k>_<p|m>_<toma>.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: x, z, altura del suelo, giro de la cámara, inclinación, distancia, hora
I='T' if 'T' in sys.argv else 'K' if 'K' in sys.argv else 'C';N=dict(C=3,K=4,T=6)[I]
T=dict(T=dict(muelle=(0,30,0,3.14159,.12,7,'dia'),lejos=(0,62,0,3.14,.25,20,'dia'),plaza=(-2,-20,0,3.0,.35,12,'dia'),pie=(0,-5,0,2.6,.3,11,'dia'),horno_f=(46,-10,0,2.9,.3,13,'dia'),era=(32,-20,0,2.8,.35,12,'dia'),pilas=(60,-56,0,2.9,.35,12,'dia'),barrero=(56,-70,0,2.3,.4,15,'dia'),casas=(-30,-8,0,2.9,.3,13,'dia'),venta=(-60,-46,0,3.4,.35,14,'dia'),lenera_f=(70,-30,0,1.7,.3,11,'dia'),este=(70,-14,0,-1.6,.25,14,'dia'),arriba=(0,-40,0,0,.5,28,'dia'),noche=(40,-10,0,2.6,.3,13,'noche'),tarde=(0,-6,0,2.2,.3,13,'tarde'),mar=(0,69,0,3.14,.35,45,'dia'),almacen=('t_almacen',None,None,0,3.0),obrador=('t_obrador',None,None,0,3.0),tendal=('t_tendal',None,None,0,3.0),taberna=('t_taberna',None,None,0,3.0),maestro=('t_maestro',None,None,0,3.0),casa_1=('t_casa_1',None,None,0,3.0),casa_c=('t_casa_c',None,None,0,3.0)),C=dict(muelle=(0,30,0,3.14159,.12,7,'dia'),lejos=(0,62,0,3.14,.25,20,'dia'),plaza=(3,-16,0,3.0,.35,12,'dia'),pie=(0,-5,0,2.6,.3,11,'dia'),grada=(40,-20,0,2.4,.3,15,'dia'),carena=(60,-12,0,2.9,.3,13,'dia'),sierra_f=(8,-46,0,3.0,.3,11,'dia'),bosque=(-40,-34,0,2.6,.3,12,'dia'),bueyes=(-20,-56,2,2.9,.3,9,'dia'),este=(60,-20,0,-1.6,.25,14,'dia'),arriba=(0,-40,0,0,.5,28,'dia'),noche=(3,-14,0,2.6,.3,13,'noche'),tarde=(0,-6,0,2.2,.3,13,'tarde'),mar=(0,69,0,3.14,.35,45,'dia'),ribera=('c_ribera',None,None,0,3.0),pertrechos=('c_pertrechos',None,None,0,3.0),meson=('c_meson',None,None,0,3.0),maestro=('c_maestro',None,None,0,3.0),sierra=('c_sierra',None,None,0,3.0),brea=('c_brea',None,None,0,3.0),casa_1=('c_casa_1',None,None,0,3.0),casa_a=('c_casa_a',None,None,0,3.0)),K=dict(muelle=(0,30,0,3.14159,.12,7,'dia'),lejos=(0,62,0,3.14,.25,20,'dia'),plaza=(3,-16,0,3.0,.35,12,'dia'),pie=(0,-5,0,2.6,.3,11,'dia'),corral=(-40,-34,0,-2.4,.35,14,'dia'),corral2=(-30,-26,0,-1.9,.3,14,'dia'),tasajo=(35,-24,0,2.4,.3,11,'dia'),teneria_f=(62,-16,0,2.6,.3,12,'dia'),conuco=(30,-60,0,2.8,.3,12,'dia'),casas=(4,-44,0,3.0,.3,12,'dia'),arriba=(0,-40,0,0,.5,28,'dia'),noche=(3,-14,0,2.6,.3,13,'noche'),tarde=(0,-6,0,2.2,.3,13,'tarde'),mar=(0,69,0,3.14,.35,45,'dia'),bodega=('k_bodega',None,None,0,3.0),saladero=('k_saladero',None,None,0,3.0),teneria=('k_teneria',None,None,0,3.0),seberia=('k_seberia',None,None,0,3.0),pulperia=('k_pulperia',None,None,0,3.0),hato=('k_hato',None,None,0,3.0),rancho=('k_rancho',None,None,0,3.0),casa_1=('k_casa_1',None,None,0,3.0),casa_a=('k_casa_a',None,None,0,3.0)))[I]
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);t0=time.time()
        g.evaluate("K.red.mundo.m_paso=()=>{};window.N=%d"%N+";K.al({tipo:'sitio',marco:'p'+N,x:0,z:20,nivel:'cubierta',y:1.7});0");[g.evaluate('i=>{K.cuadro(.05,400+i*.05);return 0}',i) for i in range(4)];g.wait_for_function('K.pueblos[N].todo',timeout=300000);print('pueblo puesto',round(time.time()-t0,1),'s');t=[500.];g.evaluate("window.N=%d"%N+";K.red.mundo.m_paso=()=>{};0")
        for q in ([a for a in sys.argv[1:] if a in T] or T):
            v=T[q]
            g.evaluate("""async([v])=>{const P=K.pos;let x=v[0],z=v[1],y=v[2],a=v[3],b=v[4],d=v[5];if(typeof x==='string'){const E=K.pueblos[N].EDI.find(e=>e.c.c===x),c=E.c,s=E.L.salas[0].r,lx=v[1]??(s[0]+s[2])/2,lz=v[2]??(s[1]+s[3])/2;y=v[3];a=v[4];b=.8;d=9;x=c.x+lx*c.co+lz*c.si;z=c.z-lx*c.si+lz*c.co;y+=c.y}else{K.luz(v[6]);if(z<2)y=K.PUERTOS[N].pueblo.alt(x,z);}
             K.al({tipo:'sitio',marco:'p'+N,x:x+2,z,nivel:'cubierta',y:y+1.68});K.al({tipo:'sitio',marco:'p'+N,x,z,nivel:'cubierta',y:y+1.68});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[v])
            def pasa(k):
                for i in range(k):t[0]+=.1;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
            pasa(3)
            for _ in range(60):
                if not g.evaluate("K.pueblos[N].EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?11:20))"):break
                g.wait_for_timeout(300);pasa(1)
            pasa(16);g.wait_for_timeout(100);g.screenshot(path=f'capt/{I.lower()}_{n}_{q}.jpg',quality=88,type='jpeg');print(q,g.evaluate('[K.E.tri,K.E.lla,K.pueblos[N].nombre(t=>t),K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
        b.close()
