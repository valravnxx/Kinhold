# La carga pesada cuando la hacen ellos, y de cerca. python3 pruebas/pesada_npc.py [barco=f3] [toma…]
import sys;sys.path.insert(0,'pruebas')
A=sys.argv[1:]
src=open('pruebas/pesada.py').read();JS=src.split('JS="""')[1].split('"""')[0]
from foto import abre
from playwright.sync_api import sync_playwright
B=next((a[6:] for a in A if a.startswith('barco=')),'f3');q=[a for a in A if '=' not in a]
with sync_playwright() as p:
    b,g=abre(p,1200,740,'entra&es&flota&todo&calidad=media',False);e=g.evaluate;e(JS)
    def foto(x):
        if q and x not in q:return
        e("av(2)");g.wait_for_timeout(120);e("K.cuadro(.0001,T)");g.screenshot(path=f'/tmp/gpu/pn_{x}.jpg',quality=88,type='jpeg',timeout=120000);print(x,g.errores[:3],flush=True)
    def espera(f,s=60):
        for _ in range(int(s/.4)):
            e("av(1)");g.wait_for_timeout(400)
            if e(f):return
        print('NO LLEGA',f)
    P=e("B=>{window.N=M.naves.get(B);corre(()=>N.fase==='atraca'&&N.encargo?.pes);window.CR=M.carretas[N.puerto];corre(()=>N.iz&&N.iz.modo==='baja',900);return [N.puerto,N.atraque,CR.est,N.encargo.pes.e]}",B);print(P,flush=True)
    e("pon('p'+N.puerto,1.6*-N.A.lado,40)");e("cam(-.2*N.A.lado,.5,9)");e("av(3)");espera("K.pes.lista&&K.pueblo.todo&&!!K.PROPIOS[N.F.tipo]&&K.act?.id===N.id",100);e("av(10)")
    D="N.A.lado"
    def cerca(o,m):e(f"(()=>{{const l=N.A.lado,o={o},m={m};window.CERCA=1;window.CAM=(P,O,up)=>{{const S=K.S,s=Math.sin(S.rumbo),c=Math.cos(S.rumbo);P.set(S.x+c*o[0]+s*o[2],o[1],S.z-s*o[0]+c*o[2]);O.set(S.x+c*m[0]+s*m[2],m[1],S.z-s*m[0]+c*m[2]);up.set(0,1,0)}};return 0}})()")
    cerca('[-13,7.5,-3.5]','[-3,2.6,1.5]');foto('baja1');e("av(100)");foto('baja2');cerca('[-1.5,5.6,-7]','[.2,3.6,-1.6]');foto('manos');e("corre(()=>CR.est==='vuelve'&&CR.v<-.6,200)");e("av(6)");e("(()=>{window.CAM=(P,O,up)=>{const g=K.pv[K.puerto];P.set(CR.x+3.6,3.9,CR.z+7);g.localToWorld(P);O.set(CR.x,2.5,CR.z+2.6);g.localToWorld(O);up.set(0,1,0)};pon('p'+N.puerto,-1.7,CR.z-6);return 0})()");e("av(6)");foto('vuelve');e("av(12)");foto('vuelve2')
    e("corre(()=>CR.modo==='sube'&&CR.est==='va'&&CR.z>9,900)");e("(()=>{window.CAM=(P,O,up)=>{const g=K.pv[K.puerto];P.set(CR.x+3.4,3.6,CR.z+7.6);g.localToWorld(P);O.set(CR.x,2.6,CR.z+3.6);g.localToWorld(O);up.set(0,1,0)};pon('p'+N.puerto,-1.7,CR.z-6);return 0})()");e("av(20)");foto('va');e("av(9)");foto('va2')
    e("corre(()=>N.iz&&N.iz.modo==='sube'&&T-N.iz.t>N.iz.dur*.45,300)");e("av(8)");cerca('[-13,7.5,-3.5]','[-3,2.6,1.5]');foto('sube');cerca('[-1.5,5.6,-7]','[.2,3.6,-1.6]');foto('manos2')
    e("corre(()=>/^b+$/.test(N.encargo.pes.e),300)");e("window.CAM=null;(()=>{const j=J();N.cuadrilla.add(j.id);pon(N.id,N.F.BODEGA.x,N.F.BODEGA.z,'sollado');cam(1.4,.7,5);return 0})()");e("av(60)");foto('abajo')
    b.close()
