# La luz por puertas, ventanas y escotillas, en los tres puertos y en los cinco barcos. PAGINA=http://… python3 pruebas/luz.py [movil] [toma…] -> capt/lz_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
# toma: puerto, casa o (x, z, y), giro, inclinación, distancia, hora
T=dict(taberna=(0,'taberna',3.0,.8,9,'dia'),taberna_t=(0,'taberna',3.0,.8,9,'tarde'),taberna_n=(0,'taberna',3.0,.8,9,'noche'),herreria=(0,'herreria',3.0,.8,8,'dia'),casa=(0,'casa_a',3.0,.8,8,'alba'),calle_n=(0,(0,-6,0),2.6,.42,11,'noche'),muelle=(0,(0,30,0),3.14,.2,9,'dia'),muelle2=(0,(0,24,0),.4,.10,8,'tarde'),tejados=(0,(0,62,0),3.14,.25,20,'alba'),
 lonja=(1,'lonja',3.0,.8,9,'dia'),gtaberna=(1,'g_taberna',3.0,.8,9,'dia'),iglesia=(1,'g_iglesia',3.0,.8,10,'dia'),gcasa=(1,'g_casa_b',3.0,.8,8,'tarde'),gplaza=(1,(0,-6,0),2.6,.3,12,'dia'),
 cal=(2,'h_cal',3.0,.8,9,'dia'),pulperia=(2,'h_pulperia',3.0,.8,8,'dia'),calero=(2,'h_calero_1',3.0,.8,7,'dia'),hnoche=(2,(17,-7,-.28),3.1,.3,10,'noche'),gnoche=(1,(0,-6,0),2.6,.3,12,'noche'))
B=dict(cuter='f0',balandra='f1',bergantin='f2',urca='f3',fragata='f4')
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a!='movil']
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if 'baja' in q else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate;t=[500.];g.wait_for_function('K.pueblo.todo',timeout=300000);e("K.red.mundo.m_paso=()=>{};0")
        def pasa(k):
            for i in range(k):t[0]+=.1;e('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
        def foto(x):
            for _ in range(5):pasa(5);g.wait_for_timeout(700)
            pasa(8);g.wait_for_timeout(120);g.screenshot(path=f'capt/lz_{n}_{x}.jpg',quality=88,type='jpeg');print(x,e('[K.E.tri,K.E.lla,K.pueblo.nombre(t=>t)]'),g.errores[:3],flush=True)
        for x in [a for a in q if a in T] or ([] if any(a in B for a in q) else T):
            pu,s,a,i,d,h=T[x];e("([p,h])=>{K.luz(h);K.al({tipo:'sitio',marco:'p'+p,x:0,z:20,nivel:'cubierta',y:1.7});return 0}",[pu,h]);pasa(4);g.wait_for_function('p=>K.pueblos[p].todo',arg=pu,timeout=300000)
            e("""([p,s,a,b,d])=>{let x,z,y;if(typeof s==='string'){const E=K.pueblos[p].EDI.find(e=>e.c.c===s),c=E.c,r=E.L.salas[0].r,lx=(r[0]+r[2])/2,lz=(r[1]+r[3])/2;x=c.x+lx*c.co+lz*c.si;z=c.z-lx*c.si+lz*c.co;y=c.y;a+=c.ry}else [x,z,y]=s;for(const q of [2,0])K.al({tipo:'sitio',marco:'p'+p,x:x+q,z,nivel:'cubierta',y:y+1.68});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[pu,s,a,i,d]);pasa(3)
            for _ in range(60):
                if not e("K.pueblo.EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?14:21))"):break
                g.wait_for_timeout(300);pasa(1)
            foto(x)
        for x in [a for a in q if a in B]:
            e("""([f])=>{K.luz('dia');const M=K.red.mundo,j=K.red.yo,n=K.abordoFlota(M,j,f);window.NN=n;K.al({tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});return 0}""",[B[x]]);pasa(6);g.wait_for_function('x=>!!K.PROPIOS[x]',arg=x,timeout=300000);pasa(8)
            e("()=>{const q=K.F.BODEGA||{x:0,z:0},p={x:q.x,z:q.z,nivel:'sollado'};for(const k of [.3,0])K.al({tipo:'sitio',marco:NN.id,...p,x:p.x+k,y:K.F.sueloY({...p,h:0})});K.C.a=K.C.da=1.2;K.C.b=K.C.db=.6;K.C.d=5;K.girado(1.2);return 0}");foto(x)
        print('errores',g.errores[:3]);b.close()
