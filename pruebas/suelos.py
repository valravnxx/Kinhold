# Compara dos páginas: salas por dentro (las sombras del suelo) y un puerto pequeño visto desde lejos sin su suelo y con él. python3 pruebas/suelos.py <etiqueta> -> capt/su_<etiqueta>_*.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
T=sys.argv[1]
with sync_playwright() as p:
    b,g=abre(p,1280,800,'entra&calidad=media');e=g.evaluate;t=[500.];g.wait_for_function('K.pueblo.todo',timeout=300000);e("K.red.mundo.m_paso=()=>{};0")
    def pasa(k):
        for i in range(k):t[0]+=.1;e('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],i<k-1])
    for n,x,z,y in(('taberna',None,None,None),('casa_e',-166.5,12.5,1.675),('casa_g',-171.5,61.5,2.9)):
        e("""([n,x,z])=>{const c=n==='taberna'?K.pueblo.EDI.find(q=>/tabern/.test(q.c.c)).c:null;if(c){x=c.cx;z=c.cz}window.Q=[x,z];const y=1.68+K.pueblo.P.pueblo.piso(x,z,c?0.3:30);K.al({tipo:'sitio',marco:'p0',x:x+2,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y});K.C.a=K.C.da=.4;K.C.b=K.C.db=.8;K.C.d=7;K.girado(.4);return 0}""",[n,x,z]);pasa(3)
        for _ in range(60):
            if not e("K.pueblo.EDI.some(e=>e.est===1&&e.d<21)"):break
            g.wait_for_timeout(300);pasa(1)
        pasa(14);g.wait_for_timeout(200);pasa(1);g.screenshot(path=f'capt/su_{T}_{n}.jpg',quality=92,type='jpeg');print(n,g.errores[:2],flush=True)
    if T=='v41':sys.exit()
    # El Carenero y Los Hornos desde lejos: sin su suelo (aún sin bajar) y con él
    g.route('**/terreno_[GCK]*',lambda r:r.abort())
    for D in(9000,6000):
        for q in('sin','con'):
            if q=='con':g.unroute('**/terreno_[GCK]*');g.wait_for_timeout(9000)
            e("([D])=>{const P=K.PUERTOS[2];window.CAM=(a,b)=>{const c=Math.cos(P.rumbo),s=Math.sin(P.rumbo);a.set(P.x+D*s,9,P.z+D*c);b.set(P.x,20,P.z)};K.cam.fov=K.cam.fov;return 0}",[D]);pasa(25);g.wait_for_timeout(300);pasa(1);g.screenshot(path=f'capt/su_lejos_{D}_{q}.jpg',quality=92,type='jpeg');print(D,q,e("performance.getEntriesByType('resource').filter(r=>/terreno/.test(r.name)).length"),flush=True)
        if D==9000:break
    b.close()
